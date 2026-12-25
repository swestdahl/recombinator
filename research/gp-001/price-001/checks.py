from pathlib import Path
from run import *
from engines import play
import unittest
class Checks(unittest.TestCase):
 def test_missing(self):
  self.assertIsNone(cost(['missing']))
  self.assertIsNone(quote('Sol Ring','2026-12-13'))
 def test_specific(self):
  for r in prices['Sol Ring']:self.assertEqual(quote(r[0],r[1],r[5]),r)
 def test_totals(self):
  self.assertEqual([cost(d) for d in [*base.values(),*new.values()]],[15924,19455,40164,17111,15167,15438,15489,15029])
 def test_source(self):
  self.assertEqual(hashlib.sha256(Path('AAA Combos.pdf').read_bytes()).hexdigest(),read('payoff-integrated-2026-12-14.json')['source']['pdf_sha256'])
 def test_wipe(self):
  for k,d in new.items():
   survivors=[n for n in d if 'Artifact' not in o[n]['type_line'] or 'Indestructible' in o[n]['keywords']]
   self.assertEqual(play(k,survivors,mana=2)['reason'],'missing')
 def test_members(self):
  self.assertEqual(len({o[n]['oracle_id'] for n in sum(base.values(),[])}),189)
 def test_exports(self):
  for k,d in new.items():
   self.assertEqual(C(d),C({n:int(q) for q,n in [line.split(' ',1) for line in Path(k+'.txt').read_text().splitlines()]}))
