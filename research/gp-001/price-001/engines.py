"""Small transition ledgers. Triggers resolve without responses per README."""
from run import *
def play(k,deck,mana=0,grave=True,main=True,target=True,ready=True):
 need={'D2':["Ashnod's Altar",'Myr Battlesphere','Nim Deathmantle','Mirkwood Bats'],'A':['Antler Skulkin','Arcbound Prototype',"Ashnod's Altar",'Marionette Apprentice'],
 'B':['Breya, Etherium Shaper',"Ashnod's Altar",'Nim Deathmantle'],
 'C':["Teshar, Ancestor's Apostle",'Ornithopter','Myr Retriever',"Ashnod's Altar",'Glaring Fleshraker'],
 'D':['Glissa, the Traitor','Viridian Longbow','Thornbite Staff']}[k]
 events=[];life=[40]*3;enemies=4
 def emit(action):events.append([action,mana,life[:],enemies])
 def stop(reason):return dict(reason=reason,trace=events)
 if not set(need)<=set(deck):return stop('missing')
 if k=='C' and not main:return stop('timing')
 if k in 'BD' and not target:return stop('no target')
 if k=='D' and not ready:return stop('summoning sickness')
 for i in range(150):
  if k=='D2':
   for _ in range(4):
    mana+=2;life=[x-1 for x in life];emit('sacrifice one Myr, Bats resolves')
    if not any(life):return stop('win')
   mana+=2;emit('sacrifice Battlesphere')
   if not grave:return stop('exiled in response')
   mana-=4;emit('Deathmantle returns new Battlesphere and attaches')
   for _ in range(4):
    life=[x-1 for x in life];emit('one of four simultaneous creations, Bats resolves')
    if not any(life):return stop('win')
  elif k=='A':
   if mana<2:return stop('short')
   mana-=2;emit('grant persist')
   mana+=2;emit('sacrifice Prototype, modular targets Skulkin')
   life=[x-1 for x in life];emit('Apprentice')
   if not any(life):return stop('win')
   if not grave:return stop('exiled in response')
   emit('persist new Prototype, counter cancellation, modular resolves')
  elif k=='B':
   shoot=mana>=4
   if shoot:
    mana-=2;emit('sacrifice both tokens to Breya')
    j=next(j for j,x in enumerate(life) if x>0)
    life[j]=max(0,life[j]-3);emit('damage')
    if not any(life):return stop('win')
   else:mana+=4;emit('sacrifice both tokens to Altar')
   mana+=2;emit('sacrifice Breya, leave in graveyard')
   if not grave:return stop('exiled in response')
   assert mana>=4
   mana-=4;emit('return new Breya, equip, create two tokens')
  elif k=='C':
   emit('cast Ornithopter, Teshar targets Retriever')
   if not grave:return stop('exiled in response')
   for n in ['Retriever','Spawn','Ornithopter']:
    life=[x-1 for x in life];emit(n+' enters, Fleshraker damage')
    if not any(life):return stop('win')
   mana+=2;emit('sacrifice Ornithopter')
   mana+=2;emit('sacrifice Retriever, return Ornithopter to hand')
  else:
   if not enemies:return stop('targets exhausted')
   enemies-=1;emit('tap to ping, lethal deathtouch, Staff untaps, no artifact target')
  if not any(life):return stop('win')
 raise AssertionError
if __name__=='__main__':
 out={}
 for k,d in [*new.items(),("D2",new["D"])]:
  def check(label,expect,deck=d,**kwargs):
   result=play(k,deck,**kwargs);assert result['reason']==expect
   out[k+label]=result
  check('base','targets exhausted' if k=='D' else 'win',mana=2 if k=='A' else 0)
  check('noCommander','win' if k in ['A','D2'] else 'missing',d[1:],mana=2)
  check('remove','missing',[n for n in d if n!=('Viridian Longbow' if k=='D' else "Ashnod's Altar")])
  if k!='D':check('grave','exiled in response',mana=2,grave=False)
  if k in 'BD':check('target','no target',target=False)
  if k=="A":check("short","short",mana=1)
  if k=='C':check('timing','timing',main=False)
  if k=='D':check('sick','summoning sickness',ready=False)
 save('traces',out);print(len(out))
