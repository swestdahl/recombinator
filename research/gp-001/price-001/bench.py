from run import *
def trial(k,d,free,seed,N=20000):
 rng=random.Random(seed); counts=C()
 lands={n for n in d if 'Land' in o[n]['type_line']}
 art={n for n in lands if 'Artifact' in o[n]['type_line']}
 mv=int(o[d[0]]['cmc'])
 def good(h):return 2<=sum(n in lands for n in h)<=4
 for _ in range(N):
  hand=rng.sample(d[1:],15)
  if free and not good(hand[:7]):hand=rng.sample(d[1:],15);counts['redraw']+=1
  counts['keep_band']+=good(hand[:7])
  for turn in (5,8):
   h=hand[:7+turn];s=set(h);l=min(turn,sum(n in lands for n in h))
   def add(name,b):counts[str(turn)+'_'+name]+=int(b)
   for i in (0,1,2):add('land_threshold_'+str(i),l>=mv+2*i)
   add('four_drops',l>=4);add('wipe_exposure',sum(n in art for n in h))
   aaa={"Ashnod's Altar","Antler Skulkin","Arcbound Prototype"}
   rec=bool(s&{"Ashnod's Altar","Krark-Clan Ironworks"}) and 'Myr Retriever' in s and bool(s&{'Workshop Assistant','Junk Diver'}) and bool(s&{'Foundry Inspector',"Jhoira's Familiar",'Etherium Sculptor'})
   core={'A':bool(s&{'Phyrexian Metamorph','Sculpting Steel'}),'B':{"Ashnod's Altar",'Nim Deathmantle'}<=s,'C':'Myr Retriever' in s and bool(s&{'Ornithopter','Memnite'}) and bool(s&{"Ashnod's Altar","Krark-Clan Ironworks"}),'D':bool(s&{"Executioner's Capsule",'Viridian Longbow','Thornbite Staff'})}[k]
   add('commander_parts',core);add('commander_parts_and_lands',core and l>=mv)
   add('retriever_parts',rec);add('prototype_parts',aaa<=s)
   add('recovery_seen',bool(s&{'Buried Ruin',"Faith's Reward",'Open the Vaults','Scrap Mastery','Eternal Witness','Golgari Findbroker','Recommission'}))
 return dict(counts,N=N,seed=seed)
if __name__=='__main__':
 save('hands',{v+k+str(f):trial(k,d,f,12142026+i) for v,decks in [('v1',base),('v2',new)] for i,(k,d) in enumerate(decks.items()) for f in [0,1]})
