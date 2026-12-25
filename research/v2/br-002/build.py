"""Read pinned research inputs. Write only BR-002 fixtures, never prior classifications."""
import csv
import io
import gzip
import hashlib
import json
import sys
from pathlib import Path
from collections import Counter
from hull import fixtures

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
C=ROOT/'br-001c'


def check(x,msg):
    if not x:
        raise ValueError(msg)


def rows(path,sep=','):
    with path.open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f,delimiter=sep))


def inventories():
    raw=gzip.decompress((ROOT/'pc-001-fp-evid-stock-v3.json.gz').read_bytes())
    check(hashlib.sha256(raw).hexdigest()=='e6b2df9e6381c254b734a27a7c3e1aeb7d9a48f43ae82e8639614723807996b1','stock')
    stock={}
    for d in json.loads(raw)['decks']:
        c=Counter()
        for e in d['entries']:
            c[e['name'].split(' //')[0]]+=e['quantity']
        check(c.total()==100,'slot count')
        stock[d['id'][-3:]]=c
    raw=(C/'provisional.json').read_bytes()
    check(hashlib.sha256(raw).hexdigest()=='36b9f13f2d4ebf449619774f35c24dcd67235ca92b4e727406749c4f93db65f9','leak')
    provisional={d['id'][7:]:Counter({n:q for q,n in d['entries']}) for d in json.loads(raw)}
    check(len(stock)==178 and len(provisional)==4 and not stock.keys()&provisional.keys(),'scopes')
    return stock,provisional


def vector(text):
    return {k:int(v) for k,v in (item.split('=') for item in text.split())}


def edges(r):
    key=r['key']
    if key in ('expansion','post','vengeance','cooperate','fury'):
        return ['upper.target == stationary.id','successor.id != upper.id',
                'successor.target == stationary.id','successor.cast == false']
    if key in ('snakes','elves'):
        return ['death.object == counter.recipient','target.bound_before(new_token.entry)',
                'target.id != new_token.id','new_token.entry precedes counter.resolve']
    if key in ('satya','saheeli','baskercopy','peema','basker','idol','charger','helm'):
        return ['attack.source in declared_attackers','each new combat has fresh id',
                'additional combat authorized by prior payment or exert']
    if key in ('ulalek','redeemer'):
        return ['original lower trigger remains pending','successor copied from lower trigger',
                'token creation resolves before payment','copies are not casts']
    if key in ('ghave','scales'):
        return ['payment precedes Saproling entry','Crusade.cause == token.entry','check zero toughness before restoration']
    if key in ('cat','pegasus'):
        return ['Aura trigger linked to enchanted victim death','returned Aura has new id','token creation linked to Aura entry']
    if key in ('arcade','goose','beasts','ballista','turf','haze','reckoner'):
        return {'arcade':['allowance scoped to new instance','token entry != cast'],
                'goose':['grant linked to specific exile','retained new token untapped'],
                'beasts':['two distinct sacrifices','replacement doubles one creation event'],
                'ballista':['damage recipient == shielded object','counter removed before damage'],
                'turf':['Kodama excludes direct placement only','Beast entry distinct from land entry'],
                'haze':['cast increments storm history','copy does not increment history','buyback applies to original'],
                'reckoner':['new damage source == same Reckoner','exit hit uses latest amount only']}[key]
    if key in ('double','lifelink','replicate','krenko','elder','whisper'):
        return ['same physical card across zones','return.instance != departed.instance','readiness rechecked']
    if key=='venser':
        return ['entry.controller captured before donation','target.controller checked after donation',
                'two entry triggers survive legend rule']
    if key in ('cloud','seer','bauble','bank','mill','rocks'):
        return ['trigger.cause == cast.id','bounce.instance == bound.target',
                'bounce precedes associated entry','returned card recast as new instance']
    if key in ('image','mirrorweave','flame'):
        return ['counter recipient differs from observer','next recipient == prior observer']
    return ['step[i] precedes step[i+1]','next iteration consumes restored roles, not spent instances']


def engine(r,inventory,source):
    pc=r['pc']
    core=r['core'].split(';')
    outlets=r['outlets'].split(';') if r['outlets'] else []
    check(len(core)==len(set(core)) and set(core+outlets)<=inventory[pc].keys(),r['key'])
    check(r['balance'] in ('positive','neutral') and r['conversion'] in
          ('deterministic','conditional','none','intrinsic','unresolved'),r['key'])
    return dict(id=r['key'],pc=pc,source=source,core=core,named_count=len(core),
                starting_state=r['start'],expected_transitions=r['steps'].split(' > '),
                first_delta=vector(r['delta']),observed_events=vector(r['events']),
                required_relationships=edges(r),renewal=r['balance'],outlet_candidates=outlets,
                conversion=r['conversion'],witness=r['result'],commander=r['commander'],
                negative=dict(perturbation=r['negative'],expect='reject unchanged witness'),
                evidence='manual transition contract')


def jsonl(items):
    return ''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in items)


def build():
    hist,leaks=inventories()
    base=rows(ROOT/'br-001-stock.csv')
    source={x['id'][-3:]:x['pc_source'] for x in base}
    check(len(source)==178,'historical sources')
    a=rows(HERE/'engines.psv','|')
    with (HERE/'provisional.psv').open() as f:
        p=list(csv.DictReader(f,fieldnames=a[0].keys(),delimiter='|'))
    out={}
    for cohort,inventory,records,old in [('stock',hist,a,'stock_routes.csv'),('provisional',leaks,p,'nauctis_routes.csv')]:
        engines=[engine(r,inventory,source.get(r['pc'],'br-001c/nauctis_routes.csv')) for r in records]
        keys={(e['pc'],e['id']) for e in engines}
        expected={(r['pc'],r['route']) for r in rows(C/old) if r['repeatability']=='renewable'}
        check(expected<=keys and len(keys)==len(engines),'renewable coverage')
        traces=[x for x in fixtures() if x['deck'] in inventory]
        for x in traces:
            start=x['start']
            objects=Counter(start['board']+start['hand']+start['lands'])
            objects.pop('opposing permanent',None)
            check(objects<=inventory[x['deck']],x['case'])
        out[cohort+'.jsonl']=jsonl(engines)
        ledger=io.StringIO()
        w=csv.writer(ledger,lineterminator='\n')
        w.writerow(['pc','name','prior_evidence','prior_C_routes','renewal_witnesses','scope'])
        prior=rows(C/old)
        names={r['id'][-3:]:r['deck'] for r in base} if cohort=='stock' else {
            d['id'][7:]:d['name'] for d in json.loads((C/'provisional.json').read_text())}
        for pc in sorted(inventory):
            relevant=[r['route'] for r in prior if r['pc']==pc]
            assessed=[r['id'] for r in engines if r['pc']==pc]
            w.writerow([pc,names[pc],source.get(pc,'br-001c/nauctis_routes.csv'),
                        ';'.join(relevant),';'.join(assessed),
                        'witnesses' if assessed else 'no retained same-turn witness, not cleared'])
        out[cohort+'-scope.csv']=ledger.getvalue()
        for label in ('positive','negative'):
            out[cohort+'-hull-'+label+'.jsonl']=jsonl([x for x in traces if x['renewable_core']==(label=='positive')])
        outlets=[]
        for pc in (['007','008'] if cohort=='stock' else ['P.004']):
            seen=set()
            for r in rows(HERE/('roles.psv' if cohort=='stock' else 'provisional-roles.psv'),'|'):
                if r['pc']!=pc:
                    continue
                for card in r['names'].split(';'):
                    check(card in inventory[pc] and card not in seen,card)
                    seen.add(card)
                    outlets.append(dict(pc=pc,card=card,quantity=inventory[pc][card],role=r['role'],reason=r['reason']))
            check(seen==inventory[pc].keys(),pc+' missing '+repr(inventory[pc].keys()-seen))
        out[cohort+'-review.jsonl']=jsonl(outlets)
    return out


if __name__=='__main__':
    check(sys.argv[1:] in ([],['--check']),'unknown arguments')
    for name,data in build().items():
        path=HERE/name
        if '--check' in sys.argv:
            check(path.read_bytes()==data.encode(),'drift '+name)
        else:
            path.write_bytes(data.encode())
        print(name,len(data.splitlines()),len(data.encode()))
