"""Measure the sampled contribution to a deliberately incomplete score."""
import json
from pathlib import Path
r=json.loads(Path('hands.json').read_text())
out={}
for k in 'ABCD':
 a=r['v2'+k+'1']
 out[k]={}
 for w in [10,20,30]:
  out[k][w]={metric:w*a[metric]/a['N'] for metric in ['8_commander_parts','8_retriever_parts','8_prototype_parts']}
Path('sensitivity.json').write_text(json.dumps(out,indent=2))
