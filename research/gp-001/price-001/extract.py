import gzip,json,ijson
names={r['name'] for r in json.load(open('price-001-benchmark-manifest.json'))['rows']}
names.update(open('extra').read().splitlines())
for file in ['oracle','AllIdentifiers','AtomicCards','AllPrintings']:
 with gzip.open(file+'.gz') as f,open(file+'.jsonl','w') as out:
  if file=='oracle': it=map(json.loads,f)
  elif file=='AllPrintings':it=(x for k,s in ijson.kvitems(f,'data',use_float=True) for x in s['cards'])
  elif file=='AtomicCards':it=(x for k,v in ijson.kvitems(f,'data',use_float=True) for x in v)
  else:it=(v for k,v in ijson.kvitems(f,'data',use_float=True))
  for x in it:
   if x['name'] in names:print(json.dumps(x),file=out)
