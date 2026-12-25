import copy
import csv
import json
import unittest
import build as b
import hull as h


def validate(trace):
    # Independent event-ledger checks. Reject forged trigger causes and stale bindings.
    start=trace['start']
    board=trace['initial_instances'].copy()
    seen=set(board.values())
    events={}
    casts=set()
    resolved=set()
    triggered=set()
    tokens={}
    mana=sum(start['mana'].values())
    tapped=set(start['tapped'])
    damage=0
    for e in trace['transitions']:
        i,kind,card,cause=e['id'],e['event'],e['card'],e['cause']
        b.check(i==len(events)+1,'sequence')
        if cause is not None:
            b.check(cause in events,'forward reference')
            parent=events[cause]
        events[i]=e
        if kind=='mana':
            obj=e['source']
            if obj.startswith('land'):
                b.check(start['lands'][int(obj[4:])]==card,'land binding')
            else:
                b.check(board.get(card)==obj,'source instance')
            b.check(obj not in tapped,'double tap')
            tapped.add(obj)
            mana-=e['activation_cost']
            b.check(mana>=0,'activation cost')
            mana+=len(e['produced'])
        if kind=='cast':
            casts.add(i)
            mana-=sum(int(c) if c.isdigit() else 1 for c in e['cost'])
            b.check(mana>=0,'cast cost')
        if kind=='horror_trigger':
            b.check(cause in casts-triggered-resolved and board[h.H]==e['source'],'cast link')
            b.check(e['target'] in board.values(),'target missing')
            triggered.add(cause)
        if kind=='departure':
            b.check(board.pop(card)==e['instance'],'wrong object')
            if parent['event']=='horror_trigger':
                b.check(parent['target']==e['instance'] and parent['cause'] not in resolved,'wrong target')
            else:
                b.check(parent['event']=='entry' and parent['card']==h.Q,'Quickling')
        if kind=='entry':
            b.check(cause in casts-resolved and parent['card']==card,'spell binding')
            b.check(e['instance'] not in seen,'instance reused')
            resolved.add(cause)
            seen.add(e['instance'])
            board[card]=e['instance']
        if kind=='untap':
            b.check(parent['card']==h.F and parent['event']=='entry' and len(e['lands'])<=2,'untap')
            tapped.difference_update(e['lands'])
        if kind=='token_entry':
            b.check(parent['card']==h.W and parent['event']=='entry','goat origin')
            tokens[i]=e['instance']
        if kind=='sacrifice':
            b.check(tokens.pop(cause,None)==e['instance'],'goat binding')
        if kind=='life_loss':
            b.check(parent['event']=='entry','wrong cause')
            if card==h.O:
                b.check(h.O in board and parent['card'] in [h.F,h.U,h.Q] and e['each']==1,'Faerie')
            else:
                b.check(parent['card']==h.D and e['each']==4,'Mangler')
            damage+=e['each']
    b.check(casts==resolved==triggered,'incomplete')
    b.check(mana==sum(trace['end']['mana'].values()),'mana')
    b.check(sorted(board)==trace['end']['board'] and not tokens,'restoration')
    b.check(damage==-trace['life_delta_each'],'life')


class Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.traces={(x['deck'],x['case']):x for x in h.fixtures()}
        cls.files=b.build()

    def test_snapshot(self):
        for name,data in self.files.items():
            self.assertEqual((b.HERE/name).read_bytes(),data.encode(),name)

    def test_ph_occurrences(self):
        for key,x in self.traces.items():
            if x['renewable_core']:
                with self.subTest(key=key):
                    validate(x)

    def test_crossed_references(self):
        for kind,field,value in [('horror_trigger','cause',1),('departure','instance','wrong'),
                                 ('entry','instance','obj1'),('entry','cause',3),('sacrifice','instance','old')]:
            x=copy.deepcopy(self.traces['007','mangler'])
            next(e for e in x['transitions'] if e['event']==kind)[field]=value
            self.assertRaises(ValueError,validate,x)

    def test_crossed_same_card(self):
        trace=copy.deepcopy(self.traces['007','bank'])
        entries=[e for e in trace['transitions'] if e['event']=='entry' and e['card']==h.C]
        entries[1]['cause']=entries[0]['cause']
        self.assertRaises(ValueError,validate,trace)
        trace=copy.deepcopy(self.traces['008','obyra'])
        events=trace['transitions']
        loss=next(e for e in events if e['event']=='life_loss' and e['id']>14)
        loss['cause']=next(e['id'] for e in events if e['event']=='entry' and e['card']==h.R)
        self.assertRaises(ValueError,validate,trace)

    def test_bank(self):
        x=self.traces['007','bank']
        self.assertEqual(x['mana_delta']['C'],3)
        self.assertEqual(x['counts']['cast'],6)
        self.assertEqual(self.traces['007','mill']['end']['library'],[0]*3)
        self.assertEqual(self.traces['007','mill']['life_delta_each'],0)
        self.assertEqual(self.traces['007','removal']['end']['opposing_targets'],0)

    def test_renewable_sacrifice(self):
        x=h.Table([h.R,h.S,h.W,h.D],[h.C]).fixture('007','mangler',10)
        validate(x)
        self.assertEqual(x['counts']['cast'],360)
        self.assertEqual(x['counts']['sacrifice'],10)
        self.assertEqual(x['end']['life'],[0,0,0])
        self.assertTrue(x['roles_restored'])
        self.assertEqual(x['start']['mana'],x['end']['mana'])
        self.assertFalse(self.traces['007','no_goat']['renewable_core'])

    def test_fae(self):
        for name,n,delta in [('bauble',0,0),('cloud',0,3),('one_land',0,0),('obyra',-3,0),('seer',-6,0)]:
            x=self.traces['008',name]
            self.assertEqual((x['life_delta_each'],x['mana_delta']['U']),(n,delta))
        for name in ('no_blue','short','no_color','no_filter_seed'):
            self.assertFalse(self.traces['008',name]['renewable_core'])
        for left,lands,count in [(h.R,[h.I],40),(h.U,[h.I,h.A],20)]:
            x=h.Table([left,h.O],[h.F],lands).fixture('008','win',count)
            validate(x)
            self.assertEqual(x['end']['life'],[0]*3)
        self.assertEqual(self.traces['008','quick']['mana_delta']['U'],-4)

    def test_terrors(self):
        x=self.traces['P.004','signet']
        self.assertEqual(x['start'],x['end'])
        self.assertEqual(x['counts']['cast'],6)
        for name in ('blink','counter','stifle','remove_horror','timepiece'):
            self.assertFalse(self.traces['P.004',name]['renewable_core'])
        self.assertEqual(self.traces['P.004','remove_horror']['counts']['departure'],1)
        self.assertNotIn('entry',self.traces['P.004','counter']['counts'])

    def test_scope(self):
        stock,provisional=b.inventories()
        self.assertEqual((len(stock),len(provisional)),(178,4))
        self.assertEqual(stock['168']['Mossfire Valley'],2)
        self.assertEqual(provisional['P.003'].total(),101)
        for file,text in self.files.items():
            if file.endswith('.csv'):
                self.assertEqual(len(list(csv.DictReader(text.splitlines()))),178 if file.startswith('stock') else 4)
                continue
            for row in map(json.loads,text.splitlines()):
                self.assertEqual(row.get('pc',row.get('deck')).startswith('P.'),file.startswith('provisional'))
        for cohort,review in [('stock',200),('provisional',100)]:
            self.assertEqual(sum(json.loads(l)['quantity'] for l in self.files[cohort+'-review.jsonl'].splitlines()),review)

    def test_ghave(self):
        def growth(g,c,split,rate):
            for i in range(50):
                c-=1
                if split:
                    g-=1
                else:
                    c-=1
                if c<0 or g<=0:
                    return i
                g+=rate
                c+=rate
            return 50
        self.assertEqual(growth(2,1,True,1),50)
        self.assertEqual(growth(1,1,True,1),0)
        self.assertEqual(growth(5,2,False,1),1)
        self.assertEqual(growth(5,2,False,2),50)

    def test_energy(self):
        def horizon(seed,early):
            for i in range(1,60):
                if early and seed<3:
                    return i-1
                seed+=2*(i+1)-8-3*early
                if seed<0:
                    return i-1
            return 59
        self.assertEqual([horizon(s,False) for s in (5,6)],[1,59])
        self.assertEqual([horizon(s,True) for s in (18,19)],[4,59])
        self.assertEqual(6+2-8,0)
        self.assertLess(5+2-8,0)

    def test_nonproductive(self):
        for x in self.traces.values():
            if x['case']=='signet':
                self.assertEqual(x['start'],x['end'])
                self.assertEqual(x['counts']['horror_trigger'],x['counts']['departure'])
                self.assertNotEqual(x['initial_instances'][h.R],x['transitions'][-1]['instance'])
        self.assertEqual(self.traces['007','mill']['life_delta_each'],0)
        self.assertFalse(self.traces['008','quick']['renewable_core'])

    def test_resource_guards(self):
        def haze(m):
            for s in range(20):
                if m<4:
                    return s
                m+=1+s-4
            return 20
        self.assertEqual((haze(9),haze(10)),(3,20))
        goblins=9
        for i in range(20):
            cost=6+2*i
            self.assertGreaterEqual(goblins,cost-1)
            goblins=2*goblins-cost+1
        self.assertEqual([6+gold-7 for gold in (0,1)],[-1,0])
        self.assertEqual([n-3 for n in (2,3,4)],[-1,0,1])
        self.assertEqual([3-2+1+lifelink for lifelink in (0,1)],[2,3])
