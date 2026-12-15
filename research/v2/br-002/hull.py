"""Small witness executor, not general rules execution. All pool units explicit."""
from collections import Counter


H='Hullbreaker Horror'
R='Sol Ring'
C='Everflowing Chalice'
S='Arcane Signet'
F='Cloud of Faeries'
B="Wayfarer's Bauble"
A='Dimir Aqueduct'
I='Island'
O='Obyra, Dreaming Duelist'
W='Woe Strider'
D='Dusk Mangler'
Q='Quickling'
M='Consuming Aberration'
T='Talisman of Dominance'
U='Faerie Seer'
COST={C:'',R:'1',B:'1',S:'2',F:'1U',W:'2B',D:'5BB',Q:'1U',U:'U',T:'2',
      'Mind Stone':'2','Thought Vessel':'2','Fellwar Stone':'2','Dimir Signet':'2',
      'Perpetual Timepiece':'2','Ravenous Chupacabra':'2BB'}
ROCK={R,C,B,S,T,'Mind Stone','Thought Vessel','Fellwar Stone','Dimir Signet','Perpetual Timepiece'}


class Stop(Exception):
    pass


class Table:
    def __init__(self,board,hand,lands=(),pool='',opponents=3):
        self.events=[]
        self.serial=0
        self.board={n:self.fresh() for n in [H]+board}
        self.hand=list(hand)
        self.lands=list(lands)
        self.tapped={S} if S in board else set()
        self.pool=Counter(pool)
        self.life=[40]*opponents
        self.lib=[60]*opponents
        self.targets=0
        self.goats=0
        self.initial_instances=self.board.copy()
        self.start=self.state()

    def fresh(self):
        self.serial+=1
        return 'obj'+str(self.serial)

    def event(self,kind,name,parent=None,**kw):
        eid=len(self.events)+1
        self.events.append(dict(id=eid,event=kind,card=name,cause=parent,**kw))
        return eid

    def state(self):
        return dict(board=sorted(self.board),hand=sorted(self.hand),lands=self.lands[:],
                    tapped=sorted(self.tapped),mana=+self.pool,life=self.life[:],
                    library=self.lib[:],goats=self.goats,opposing_targets=self.targets)

    def mana(self,name,choice=None):
        if name in self.tapped:
            raise Stop('spent tap')
        if name.startswith('land'):
            i=int(name[4:])
            if i>=len(self.lands):
                raise Stop('no land')
            card=self.lands[i]
            grant={I:'U','Swamp':'B',A:'UB'}[card]
        else:
            if name not in self.board:
                raise Stop('missing source')
            card=name
            grant={R:'CC',S:choice or 'U','Mind Stone':'C','Thought Vessel':'C',T:'C',
                   'Fellwar Stone':choice or '', 'Dimir Signet':'UB'}[name]
            if name=='Dimir Signet':
                self.spend('1')
            if not grant:
                raise Stop('no opposing color')
        self.tapped.add(name)
        self.pool.update(grant)
        self.event('mana',card,source=self.board.get(name,name),produced=grant,activation_cost=int(card=='Dimir Signet'))

    def spend(self,cost):
        for pip in reversed(''.join('1'*int(x) if x.isdigit() else x for x in cost)):
            for color in ('CBU' if pip.isdigit() else pip):
                if self.pool[color]:
                    self.pool[color]-=1
                    break
            else:
                raise Stop('mana deficit')

    def leave(self,name,cause,bound):
        if self.board.get(name)!=bound:
            raise Stop('stale target')
        self.event('departure',name,cause,instance=self.board.pop(name),destination='owner_hand')
        if name!='opposing permanent':
            self.hand.append(name)
        self.tapped.discard(name)

    def cast(self,name,target,*,fail='',quick=None):
        if name not in self.hand:
            raise Stop('missing spell')
        if name==D:
            if not self.goats:
                raise Stop('no renewable sacrifice')
            self.goats-=1
            self.event('sacrifice','Goat',self.last_goat,instance=self.goat)
        self.spend(COST[name])
        self.hand.remove(name)
        cast=self.event('cast',name,cost=COST[name])
        if H not in self.board:
            raise Stop('no Horror trigger')
        if target not in self.board:
            raise Stop('illegal target')
        bound=self.board[target]
        tr=self.event('horror_trigger',H,cast,source=self.board[H],target=bound)
        if M in self.board:
            self.event('reveal_to_graveyard',M,cast,model='all lands')
            self.lib=[max(0,x-1) for x in self.lib]
        if fail=='blink':
            self.event('blink',target,tr,old=bound)
            self.board[target]=self.fresh()
            self.tapped.discard(target)
        if fail=='remove_horror':
            self.event('remove',H,tr,instance=self.board.pop(H))
        if fail=='stifle':
            self.event('trigger_countered',H,tr)
        if fail!='stifle':
            self.leave(target,tr,bound)
        if fail=='counter':
            self.event('countered',name,cast)
            raise Stop('countered after bounce')
        self.board[name]=self.fresh()
        entry=self.event('entry',name,cast,instance=self.board[name],
                         permanent_type='artifact' if name in ROCK else 'creature')
        if name==F:
            self.event('untap',name,entry,lands=sorted(k for k in self.tapped if k.startswith('land')))
            self.tapped={k for k in self.tapped if not k.startswith('land')}
        if name==W:
            self.goats+=1
            self.goat=self.fresh()
            self.last_goat=self.event('token_entry','Goat',entry,instance=self.goat)
        if name==Q:
            if quick not in self.board or quick==Q:
                raise Stop('Quickling lacks another creature')
            self.leave(quick,entry,self.board[quick])
        if name==D or (O in self.board and name in (F,U,Q)):
            loss=4 if name==D else 1
            self.event('life_loss',D if name==D else O,entry,each=loss)
            self.life=[x-loss for x in self.life]
        if name==U:
            self.event('scry',U,entry,amount=2)
        if name=='Ravenous Chupacabra':
            self.event('destroy',name,entry)
            self.targets-=1

    def swap(self,card):
        self.cast(C,card)
        self.cast(card,C)

    def bank(self,n):
        for _ in range(n):
            self.mana(R)
            self.swap(R)

    def convert(self,n):
        for _ in range(n):
            self.swap(S)
            self.mana(S,'B')

    def run(self,code,steps):
        if code=='mill':
            self.lib=[6]*len(self.lib)
            self.start=self.state()
        if code in ('bank','mill'):
            self.bank(steps)
        elif code in ('mangler','no_goat','removal'):
            if code=='removal':
                self.targets=steps
                self.start=self.state()
            for _ in range(steps):
                self.bank(6 if code=='removal' else 13)
                self.convert(2 if code=='removal' else 3)
                if code=='removal':
                    self.swap('Ravenous Chupacabra')
                else:
                    if code=='mangler':
                        self.swap(W)
                    self.swap(D)
        elif code=='quick':
            self.targets=steps
            self.start=self.state()
            for _ in range(steps):
                self.cast(Q,'opposing permanent',quick=F)
                self.cast(F,Q)
                self.targets-=1
                # Next target is a distinct eligible enemy permanent, a finite input.
                if self.targets:
                    self.board['opposing permanent']=self.fresh()

        else:
            left=next(n for n in self.board if n not in (H,O))
            right=self.hand[0]
            for _ in range(steps):
                if left==R:
                    self.mana(R)
                for i in range(len(self.lands)):
                    self.mana('land'+str(i))
                self.cast(right,left,fail=code)
                if right in (S,T,'Mind Stone','Thought Vessel','Fellwar Stone','Dimir Signet'):
                    self.mana(right,'U' if code=='fellwar' else None)
                self.cast(left,right)

    def fixture(self,deck,code,steps=1):
        reason=None
        try:
            self.run(code,steps)
        except Stop as e:
            reason=str(e)
        end=self.state()
        delta={k:end['mana'].get(k,0)-self.start['mana'].get(k,0) for k in 'CUB'}
        same=all(end[k]==self.start[k] for k in ('board','hand','tapped','lands','goats'))
        live=all(x>=0 for x in delta.values()) and same and reason is None
        if code=='quick' and reason is None:
            reason='finite targets and prepaid mana'
        return dict(deck=deck,case=code,iterations_requested=steps,start=self.start,initial_instances=self.initial_instances,
                    transitions=self.events,end=end,counts=Counter(e['event'] for e in self.events),
                    mana_delta=delta,life_delta_each=end['life'][0]-40,
                    roles_restored=same,renewable_core=live and code!='quick',
                    terminal_or_failure=reason,library_empty_is_loss=False,output_limited=code in ('mill','removal','quick'))


def fixtures():
    def f(deck,code,board,hand,lands=(),n=1,pool=''):
        return Table(board,[hand],lands,pool).fixture(deck,code,n)
    a=[f('007','bank',[R],C,n=3),f('007','mill',[R,M],C,n=3),
       f('007','mangler',[R,S,W,D],C),f('007','no_goat',[R,S,D],C),
       f('007','removal',[R,S,'Ravenous Chupacabra'],C),
       f('008','bauble',[R,O],B,n=3),f('008','cloud',[R],F,[I,I],3),
       f('008','one_land',[R],F,[I],3),f('008','no_blue',[R],F,['Swamp']),
       f('008','obyra',[R,O],F,[I],3),f('008','seer',[U,O],F,[I,A],3),
       f('008','short',[U],F,[I,I]),f('008','quick',[F,'opposing permanent'],Q,pool='UUUU')]
    for deck in ('007','008','P.004'):
        a.append(f(deck,'signet',[R],S,n=3))
    for deck in ('007','008'):
        for rock in ('Mind Stone',T,'Dimir Signet'):
            a.append(f(deck,rock,[R],rock,pool='U' if rock=='Dimir Signet' else ''))
        a.append(f(deck,'no_filter_seed',[R],'Dimir Signet'))
    a.extend([f('007','vessel',[R],'Thought Vessel'),f('008','fellwar',[R],'Fellwar Stone'),
              f('008','no_color',[R],'Fellwar Stone'),f('P.004','timepiece',[R],'Perpetual Timepiece')])
    for fail in ('blink','counter','stifle','remove_horror'):
        a.append(f('P.004',fail,[R],S))
    return a
