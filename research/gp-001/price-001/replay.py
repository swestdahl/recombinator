"""Offline reproduction using the frozen projection, without refreshing feeds."""
from pathlib import Path
import json,sys
def load(name):return json.loads(Path(name+'.json').read_text())
cards=load('cards')
for x in cards.values():x['legalities']={'commander':x['commander']}
import price
price.o=cards
from run import *
import engines,bench,runpy
for k,d in [*base.items(),*new.items()]:
 assert all(o[n]['legalities']['commander']=='legal' and set(o[n]['color_identity'])<=set(o[d[0]]['color_identity']) for n in d)
for v,decks in [('v1',base),('v2',new)]:
 for k,d in decks.items():
  r=load('valuation')[v+k]
  assert cost(d)==r['total']
  assert sorted([[quote(n)[2]*q,q,*quote(n)] for n,q in C(d).items()],reverse=True)==r['lines']
for name,out in [('engines','traces'),('bench','hands')]:
 expected=load(out)
 runpy.run_module(name,run_name='__main__')
 assert expected==load(out)
print('8 valuations, 24 traces and 16 sampling cells reproduced')
