import json
import unittest
from collections import Counter

import harden as h


class Mechanics(unittest.TestCase):
    def route(self,n=2,dependency='none',source='',**changes):
        cards=[f'card {i}' for i in range(n)]
        r=dict(cards=';'.join(cards),outside_requirement='none',repeatability='renewable',
               conversion='value',intent_evidence='unknown')
        r.update(changes)
        return h.classify(r,Counter(cards),dependency=dependency,intent_source=source)

    def test_reproduce_B(self):
        r=h.parse((h.BASE/'routes.psv').read_text(encoding='utf8'),'|')[0]
        for n in (1,2,3):
            cards=list('abc')[:n]
            self.assertEqual(h.b.classify(dict(r,cards=';'.join(cards)),Counter(cards))['classification'],
                             'renewable pair')
            self.assertEqual(self.route(n)['planned_pair'],n==2)

    def test_single_pair_multi_renewable(self):
        for n in (1,2,3,4,12):
            with self.subTest(n=n):
                x=self.route(n)
                self.assertTrue(x['mechanically_self_sufficient'])
                self.assertEqual(x['named_count'],n)
                self.assertEqual(x['classification']=='renewable pair',n==2)
                self.assertEqual(h.project('B2',[x],assume_planned=True),'B4' if n==2 else 'B3')

    def test_finite(self):
        for n in (1,2,3,6):
            win=self.route(n,repeatability='finite',conversion='table win')
            self.assertEqual(win['planned_pair'],n==2)
            self.assertFalse(self.route(n,repeatability='finite',conversion='threat')['planned_pair'])
            self.assertFalse(self.route(n,repeatability='scheduled',conversion='table win')['planned_pair'])

    def test_interchangeable(self):
        for req in ('any spell','any expendable body','any counter source','unspecified'):
            x=self.route(outside_requirement=req)
            self.assertEqual(x['named_count'],2)
            self.assertTrue(x['additional_function'])
            self.assertFalse(x['mechanically_self_sufficient'])
            self.assertFalse(x['planned_pair'])

    def test_opponent(self):
        for dep in ('recipient','combat','target','none'):
            self.assertTrue(self.route(dependency=dep)['planned_pair'])
        x=self.route(dependency='opponent resource',intent_evidence='demonstrated',source='PC-D99999')
        self.assertFalse(x['evidenced_pair'])
        self.assertFalse(x['mechanically_self_sufficient'])
        self.assertRaises(ValueError,self.route,dependency='other')

    def test_intent(self):
        for n in (1,2,3):
            known=self.route(n,intent_evidence='demonstrated',source='https://example.org/synthetic')
            unknown=self.route(n)
            self.assertEqual(unknown['planned_pair'],known['planned_pair'])
            self.assertFalse(unknown['evidenced_pair'])
            self.assertEqual(known['evidenced_pair'],n==2)
            self.assertEqual(h.project('B2',[known],assume_planned=False)=='B4',n==2)
        self.assertRaises(ValueError,self.route,intent_evidence='demonstrated')
        self.assertRaises(ValueError,self.route,intent_evidence='inferred')
        self.assertRaises(ValueError,self.route,source='https://example.org/synthetic')

    def test_identity(self):
        for cards in ('card 0;card 0',';card 0','card 0;missing','card 0;card 1;'):
            self.assertRaises(ValueError,self.route,cards=cards)
        self.assertRaises(ValueError,self.route,0)
        self.assertRaises(ValueError,self.route,outside_requirement=' ')
        self.assertRaises(ValueError,self.route,repeatability='maybe')

    def test_precedence(self):
        for floor in ('B5','Hold'):
            self.assertEqual(h.project(floor,[self.route()],assume_planned=True),floor)


class Cohorts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.output=h.build()
        cls.stock=h.parse(cls.output['stock.csv'])
        cls.leaks=h.parse(cls.output['nauctis.csv'])
        cls.data=json.loads((h.HERE/'provisional.json').read_text())
        cls.routes={r['route']:r for name in ('stock_routes.csv','nauctis_routes.csv')
                    for r in h.parse(cls.output[name])}

    def test_reproduction(self):
        for name,text in self.output.items():
            self.assertEqual((h.HERE/name).read_bytes(),text.encode())

    def test_stock(self):
        self.assertEqual({r['id'] for r in self.stock},{f'PC-001.{i:03}' for i in range(1,179)})
        for r in self.stock:
            self.assertEqual(r['B_factory'],r['C_factory'])
            self.assertEqual(r['B_league'],r['C_league'])
        self.assertEqual([r['id'] for r in self.stock if r['C_league']!=r['C_factory']],['PC-001.168'])
        self.assertEqual(Counter(r['C_league'] for r in self.stock),dict(B2=135,B3=33,B4=6,B5=2,Hold=2))

    def test_tracker(self):
        self.assertEqual(Counter(r['tracker'] for r in self.stock),
                         {'full ban':9,'alternate required':3,'listed unrestricted':166})
        self.assertEqual([r['deck'] for r in self.stock if r['tracker']=='full ban' and r['C_league']=='B4'],
                         ['Goblin Storm'])
        self.assertTrue(all(r['league']=='unlisted' for r in self.leaks))

    def test_isolation(self):
        self.assertEqual([r['discussion'] for r in self.leaks],['B2','B2','Hold','B3'])
        self.assertEqual([r['observed'] for r in self.leaks],['100','100','101','100'])
        self.assertTrue(all(r['planned_pairs']=='0' for r in self.leaks))
        self.assertRaises(ValueError,h.provisional,self.data[:3]+[self.stock[0]],{},{})

    def test_alias_sensitivity(self):
        d=self.data[2]
        alt=dict(d,entries=[[1,h.JAWS],[1,h.SPAWN]]+[x for x in d['entries'] if x[1]!=h.SPAWN])
        self.assertEqual(h.shark_scenario(d),h.shark_scenario(alt))
        self.assertEqual(h.shark_scenario(d).total(),100)
        self.assertEqual(self.leaks[2]['alias_100_scenario'],'B2')
        self.assertEqual(sum(q for q,_ in d['entries']),101)
        self.assertRaises(ValueError,h.shark_scenario,self.data[0])
        r=dict(cards=h.SPAWN+';'+h.JAWS,repeatability='renewable',outside_requirement='none',
               conversion='value',intent_evidence='unknown')
        self.assertRaises(ValueError,h.classify,r,Counter([h.SPAWN,h.JAWS]),dependency='none')

    def test_witnesses(self):
        self.assertEqual(len(self.routes),30)
        for name,n,mechanical,planned in [('rocks',3,True,False),('forge',3,True,False),
                ('fury',1,False,False),('venser',2,True,True),('expansion',2,False,False),
                ('vision',2,True,True),('stage',2,True,False),('tyrant',2,False,False)]:
            r=self.routes[name]
            self.assertEqual((r['named_count'],r['mechanically_self_sufficient'],r['planned_pair']),
                             (str(n),str(mechanical),str(planned)))
        self.assertTrue(all(r['evidenced_pair']=='False' for r in self.routes.values()))

    def test_rocks(self):
        # Each trigger returns the tapped rock before the newly cast rock resolves.
        def cycle(rocks):
            pool=0
            for source,amount,spell,cost in [('Ring',2,'Signet',2),('Signet',1,'Ring',1)]:
                if not {'Horror',source,spell}<=rocks:
                    return None
                pool+=amount-cost
                self.assertGreaterEqual(pool,0)
            return pool
        full={'Ring','Signet','Horror'}
        self.assertEqual(cycle(full),0)
        for n in full:
            self.assertIsNone(cycle(full-{n}))
