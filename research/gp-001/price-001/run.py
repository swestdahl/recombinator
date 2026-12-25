from price import *
import random,glob,hashlib,os
C=collections.Counter
def save(f,x):json.dump(x,open(f+'.json','w'),indent=1,sort_keys=True)
swaps={
'A':{'Altar of the Brood':"Hierophant's Chalice",'Meteor Golem':'Vessel of Endless Rest','Palladium Myr':'Fellwar Stone'},
'B':{"Inventors' Fair":'Mountain','Diabolic Intent':'Thopter Foundry','Altar of the Brood':'Sword of the Meek','Meteor Golem':'Fellwar Stone','Palladium Myr':'Ornithopter of Paradise'},
'C':{'Su-Chi':'Myr Kinsmith','Mox Amber':"Tormod's Crypt",'Lotus Petal':'Everflowing Chalice','Enlightened Tutor':"Mishra's Bauble"},
'D':{'Greater Good':'Nim Deathmantle',"Bolas's Citadel":'Mirkwood Bats','Altar of the Brood':'Zulaport Cutthroat','Molder Beast':'Viscera Seer','Evolution Sage':'Iron Apprentice','Hardened Scales':'Arcbound Worker','Winding Constrictor':'Myr Scrapling','Kami of Whispered Hopes':'Ornithopter of Paradise','Rishkar, Peema Renegade':'Arcane Signet','Walking Atlas':'Forest'}}
new={k:[swaps[k].get(n,n) for n in d] for k,d in base.items()}
def audit():
 a=read(glob.glob('GP*json')[0]); t=read('deck-cohort-reconciliation-2026-12-14.json')
 names=set(sum(base.values(),[]));allnames=names|set(sum(new.values(),[]))
 assert len(names)==189 and names==set(a['records'])
 assert all(C(d)==C(a['decks'][k]) for k,d in base.items())
 m=read('price-001-benchmark-manifest.json')['rows']
 assert len(m)==189 and all(r['quantities']=={k:d.count(r['name']) for k,d in base.items()} for r in m)
 atomic={x['name']:x for x in rows('AtomicCards') if x['name'] in allnames and x['identifiers'].get('scryfallOracleId')==o[x['name']]['oracle_id']}
 assert set(atomic)==allnames
 diff={}
 for n,x in a['records'].items():
  for f in ['oracle_text','mana_cost','cmc','type_line','color_identity','power','toughness']:
   if sorted(x[f])!=sorted(o[n][f]) if f=='color_identity' else x[f]!=o[n].get(f):diff.setdefault(n,{})[f]=[x[f],o[n].get(f)]
 save('changes',diff);print('changes',len(diff))
 save('cards',{n:{**{f:o[n].get(f) for f in 'name oracle_id oracle_text mana_cost cmc type_line color_identity colors keywords power toughness loyalty game_changer'.split()},'commander':o[n]['legalities']['commander'],'types':atomic[n]['types'],'subtypes':atomic[n]['subtypes']} for n in allnames})
 result={}
 for v,decks in [('v1',base),('v2',new)]:
  for k,d in decks.items():
   assert len(d)==100 and all(w in o[d[0]]['type_line'] for w in ['Legendary','Creature'])
   assert all(o[n]['legalities']['commander']=='legal' and set(o[n]['color_identity'])<=set(o[d[0]]['color_identity']) and (d.count(n)==1 or 'Basic Land' in o[n]['type_line']) for n in d)
   gc=sorted(set(d)&set(t['game_changer_list']))
   assert gc==sorted(n for n in d if o[n]['game_changer']) and len(gc)<=2
   assert not set(d)&set(t['named_commander_bans'])
   assert cost(d) and (v=='v1' or 13500<=cost(d)<=16500)
   lines=sorted([[quote(n)[2]*q,q,*quote(n)] for n,q in C(d).items()],reverse=True)
   result[v+k]=dict(total=cost(d),gc=gc,top5=sum(r[0] for r in lines[:5]),lines=lines,delta=cost(d)-cost(base[k]),swaps={n:[z,cost([z])-cost([n])] for n,z in swaps[k].items()} if v=='v2' else {})
   print(v+k,cost(d),gc,result[v+k]['top5'])
   if v=='v2':open(k+'.txt','w').write(''.join(f'{q} {n}\n' for n,q in C(d).items()))
 save('valuation',result)
 save('crosscheck',{n:[o[n]['id'],o[n]['prices']['usd'],next((r[2] for r in prices[n] if r[6]==o[n]['id']),None)] for n in sorted(allnames)})
if __name__=='__main__':audit()
