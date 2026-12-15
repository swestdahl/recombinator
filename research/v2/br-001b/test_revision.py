"""Bounded counterexamples and evidence checks. No Magic engine required."""
import csv
import io
import unittest
from collections import Counter
import build as b


def haze(mana, prior, copies=True):
    for _ in range(15):
        if mana<4:
            return False
        mana += 1 + (prior if copies else 0) - 4
        prior += 1
    return True


def energy(bank, runners=1, grow=True, bodies=None):
    result=[]
    for _ in range(6):
        bank += (2 if bodies is None else bodies) + 2*runners
        if bank<8:
            break
        bank -= 8
        result.append(bank)
        runners += int(grow)
    return result


def copies(route, seed_mv, commander=0, target='lower'):
    # Bottom seed, stationary spell, resolving copy. Track identities across copies.
    b.require(seed_mv is not None,'empty stack')
    if route=='expansion':
        b.require(seed_mv<=4,'seed MV')
        stack=['seed','E','reversal']
        stack.pop()
        returned=stack.pop()
        stack.extend(['E1',returned])
    else:
        b.require(commander>0,'no cast-trigger copy')
        stack=['seed','F','F1']
    stationary=stack[1]
    for i in range(10):
        current=stack[-1]
        chosen={'lower':stationary,'self':current,'gone':'absent'}[target]
        b.require(chosen in stack[:-1],'illegal target')
        stack.pop()
        stack.append('copy'+str(i))
    return stack[:-1]  # final copy retains seed target to exit


def venom(live, next_target):
    b.require(next_target in live,'target not yet present')
    return (live | {'new Snake'}) - {next_target}


def donate(entry_controller, recipient, target_controller):
    b.require(entry_controller!=target_controller and recipient==target_controller,'wrong control')
    return [(entry_controller,recipient)]*2


class Review(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files=b.build()
        cls.rows=list(csv.DictReader(io.StringIO(cls.files['decks.csv'])))
        cls.routes={r['route']:r for r in csv.DictReader(io.StringIO(cls.files['interactions.csv']))}

    def test_replay(self):
        for n,data in self.files.items():
            self.assertEqual((b.HERE/n).read_bytes(),data.encode())

    def test_totals(self):
        self.assertEqual(self.files['totals.csv'].splitlines()[1:],[
            'list_screen,155,18,0,2,3','initial,135,35,3,2,3',
            'historical_factory,135,32,6,2,3','historical_league,136,32,6,2,2',
            'revised_factory,134,33,6,2,3','revised_league,135,33,6,2,2',
            'historical_all_eleven,135,24,14,2,3'])

    def test_scope_and_delta(self):
        self.assertEqual({x['id'] for x in self.rows},{f'PC-001.{i:03}' for i in range(1,179)})
        self.assertEqual([r['id'] for r in self.rows if r['historical_factory']!=r['revised_factory']],['PC-001.111'])
        self.assertEqual([r['id'] for r in self.rows if r['revised_league']!=r['revised_factory']],['PC-001.168'])
        with self.assertRaises(ValueError):
            b.pinned(b'Nauctis',b.PINS['stock.csv'])

    def test_override(self):
        a,=csv.DictReader(io.StringIO(b.read('league-overrides.csv')))
        c=Counter({'Mossfire Valley':2,'Mountain':98})
        d=b.restore(c,a)
        self.assertEqual((c['Mossfire Valley'],d['Nissa, Voice of Zendikar'],d.total()),(2,1,100))
        for bad in (dict(a,id='PC-001.001'),dict(a,add_one='Forest')):
            self.assertRaises(ValueError,b.restore,c,bad)
        self.assertRaises(ValueError,b.restore,d,a)

    def test_named_vs_support(self):
        self.assertEqual(len(self.routes),20)
        self.assertEqual(self.routes['fury']['named_count'],'1')
        self.assertEqual({k for k,v in self.routes.items() if v['classification']=='assisted'},
                         set('snakes beasts basker expansion fury reckoner tribute image flame'.split()))
        self.assertEqual({k for k,v in self.routes.items() if v['classification']=='renewable pair'},
                         set('helm arcade satya venser haze'.split()))
        r=self.routes['haze']
        self.assertRaises(ValueError,b.classify,r,Counter({'Haze of Rage':1}))
        self.assertRaises(ValueError,b.classify,dict(r,intent_evidence='confirmed'),Counter(r['cards'].split(';')))
        for floor in ('Hold','B5'):
            self.assertEqual(b.project(floor,[r],True),floor)
        self.assertEqual(b.project('B2',[r],False),'B2')

    def test_land(self):
        flagged={r['id'][-3:] for r in self.rows if 'review' in r['land_review']}
        self.assertEqual(flagged,{'112','158','129','135','166'})
        self.assertEqual({r['id'][-3:] for r in self.rows if r['revised_factory']=='B5'},{'137','163'})

    def test_haze(self):
        self.assertEqual([min(m for m in range(15) if haze(m,s)) for s in range(5)],[10,7,5,4,4])
        self.assertFalse(haze(10,0,False))
        self.assertIn('10 / 7 / 5 / 4',self.routes['haze']['setup'])

    def test_energy(self):
        self.assertEqual(energy(2+4),[2,0,0,2,6,12])
        self.assertEqual(energy(5),[1])
        self.assertEqual(energy(6,grow=False),[2])
        self.assertEqual(energy(0,grow=False,bodies=6),[0]*6)
        self.assertEqual(energy(3,grow=False,bodies=5),[2,1,0])

    def test_stack(self):
        self.assertEqual(copies('expansion',4),['seed','E1'])
        self.assertEqual(copies('fury',6,1),['seed','F'])
        for args in [('expansion',5),('expansion',None),('fury',2,0),('fury',None,1),
                     ('expansion',3,0,'self'),('fury',2,1,'gone')]:
            self.assertRaises(ValueError,copies,*args)

    def test_entry_control(self):
        self.assertEqual(donate('A','B','B'),[('A','B')]*2)
        self.assertRaises(ValueError,donate,'B','B','B')
        self.assertRaises(ValueError,donate,'A','B','A')

    def test_snake_timing(self):
        self.assertEqual(venom({'old'},'old'),{'new Snake'})
        self.assertRaises(ValueError,venom,set(),'new Snake')

    def test_finite(self):
        for life in range(1,101):
            self.assertLessEqual(life-2*((life+1)//2),0)
        for route in ['stage','mirror']:
            self.assertEqual(b.project('B2',[self.routes[route]],True),'B2')
        for route in ['vision','aria','growth','life']:
            self.assertEqual(b.project('B2',[self.routes[route]],True),'B4')
