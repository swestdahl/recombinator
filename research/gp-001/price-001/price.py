import gzip,json,collections
def read(f):
 with open(f) as file:return json.load(file)
def rows(f):return map(json.loads,open(f+'.jsonl'))
base={k:[d['commander']]+d['cards'] for k,d in read('deck-cohort-v0.1.json')['decks'].items()}
o={x['name']:x for x in rows('oracle') if x['layout']!='art_series'} if __import__('os').path.exists('oracle.jsonl') else read('cards.json')
def build():
 p=json.load(gzip.open('AllPricesToday.gz'))['data']
 ids={x['uuid']:x['identifiers'] for x in rows('AllIdentifiers')}
 offers=[]
 for x in rows('AllPrintings'):
  u=x['uuid']; i=ids[u]; n=x['name']
  if x.get('language')!='English' or 'paper' not in x['availability'] or 'nonfoil' not in x['finishes'] or x.get('isOversized') or x['borderColor'] in ['gold','silver'] or x.get('isFunny') or x.get('isOnlineOnly') or i.get('scryfallOracleId')!=o[n]['oracle_id']:continue
  assert i==x['identifiers']
  v=p.get(u,{}).get('paper',{}).get('tcgplayer',{})
  assert not v or v['currency']=='USD'
  for date,usd in v.get('retail',{}).get('normal',{}).items():
   if usd>0:offers.append([n,date,round(100*usd),x['setCode'],x['number'],u,i['scryfallId'],i.get('tcgplayerProductId'),i['scryfallOracleId']])
 json.dump(offers,open('offers.json','w'))
def quote(n,date='2026-12-14',uuid=None):
 return min((r for r in prices[n] if r[1]==date and (not uuid or r[5]==uuid)),key=lambda r:r[2],default=None)
def cost(deck):
 q=[quote(n) for n in deck];return sum(r[2] for r in q) if all(q) else None
if __name__=='__main__':build()
prices=collections.defaultdict(list)
for r in read('offers.json'):prices[r[0]].append(r)
if __name__=='__main__':
 for k,d in base.items(): print(k,cost(d),[n for n in d if not quote(n)],sorted([(quote(n)[2],n) for n in d if quote(n)],reverse=True)[:12])
