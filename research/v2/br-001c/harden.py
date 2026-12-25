"""BR-001C. Isolated stock and provisional projections. Python 3.11+."""
import gzip
import csv
import importlib.util
import io
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent/'br-001b'
spec = importlib.util.spec_from_file_location('checkpoint_b', BASE/'build.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
require = b.require
# Describe dependency of the selected outcome, separate from incidental combat access.
CONTEXT = {
    'venser':'recipient', 'snakes':'combat', 'satya':'combat','basker':'combat',
    'helm':'combat','tribute':'target','tyrant':'opponent resource','blood':'combat',
}
PINS = {
    'tracker.json':'8a53e287ef5dc80a38d2abffe9aaafe193063c103f0486be9677b8afebfec65d',
    'provisional.json':'36b9f13f2d4ebf449619774f35c24dcd67235ca92b4e727406749c4f93db65f9',
}


SPAWN='Spawn of Kalekao'
JAWS='Jaws, Relentless Predator'


def identity(name):
    name=name.strip().replace('’',"'").split(' //')[0]
    return SPAWN if name==JAWS else name


def classify(r, counts, *, dependency, intent_source=''):
    """Classify a stated route. Explicit dependencies are annotations, never inferred from prose."""
    require(dependency in {'none','combat','target','recipient','opponent resource'},'dependency')
    require(None not in r and all(isinstance(x,str) and x.strip() for x in r.values()),'missing field')
    names = r['cards'].split(';')
    keys = [identity(n).casefold() for n in names]
    require(len(set(keys))==len(names) and all(n.strip()==n and n and counts.get(n,0)>0
                                               for n in names),'identity')
    intent = r['intent_evidence']
    require(intent in {'unknown','demonstrated'},'intent')
    require((intent=='unknown' and intent_source=='') or
            (intent=='demonstrated' and intent_source.startswith(('https://','PC-D'))
             and len(intent_source.strip())>8),'intent citation')
    cadence = r['repeatability']
    require(cadence in {'renewable','finite','scheduled','bounded'},'cadence')
    external = r['outside_requirement'].strip().casefold()!='none'
    borrowed = dependency=='opponent resource'
    sufficient = not external and not borrowed
    n = len(names)
    size = 'single' if n==1 else 'pair' if n==2 else 'multi'
    result = 'finite win' if cadence=='finite' and r['conversion']=='table win' else cadence
    candidate = n==2 and sufficient and result in {'renewable','finite win'}
    return dict(r,named_count=n,cardinality=size,mechanically_self_sufficient=sufficient,
                additional_function=external,opponent_dependency=dependency,
                classification=('assisted ' if not sufficient else '')+result+' '+size,planned_pair=candidate,
                intent_source=intent_source,evidenced_pair=candidate and intent=='demonstrated')


def project(floor, rows, *, assume_planned):
    if floor in ('Hold','B5'):
        return floor
    levels=[floor]
    for r in rows:
        if r['planned_pair' if assume_planned else 'evidenced_pair']:
            levels.append('B4')
        elif r['repeatability']=='renewable' or (r['repeatability']=='finite' and
                r['conversion'] in {'table win','one opponent loses twice rounded-up half'}):
            levels.append('B3')
    return max(levels)


def parse(s, delimiter=','):
    return list(csv.DictReader(io.StringIO(s),delimiter=delimiter))


def annotated(rows, counts, source):
    return [dict(classify(r,counts,dependency=CONTEXT.get(r['route'],'none')),
                 evidence=source) for r in rows]


def status(name, tracker):
    if name not in tracker['catalog']:
        return 'unlisted'
    if name in tracker['full']:
        return 'full ban'
    if name in dict(tracker['alternate']):
        return 'alternate required'
    return 'listed unrestricted'


def shark_scenario(deck):
    require(deck['id']=='PC-001-P.003','wrong deck')
    counts=Counter()
    for qty,name in deck['entries']:
        counts[identity(name)]+=qty
    require(counts.total()==101 and counts[SPAWN]==2,'unexpected Shark inventory')
    counts[SPAWN]-=1
    return counts


def provisional(data, tracker, rules):
    expected = {f'PC-001-P.{i:03}':n for i,n in enumerate(
        ['Seal the Deal','Merfolk Regiment','Blood in the Water','Terrors of the Abyss'],1)}
    require(len(data)==4 and {d.get('id'):d.get('name') for d in data}==expected,'provisional scope')
    routes=parse((HERE/'candidates.psv').read_text(encoding='utf8'),'|')
    require({r['pc'] for r in routes}=={k[7:] for k in expected} and
            len({r['route'] for r in routes})==len(routes)==10,'provisional routes')
    output, details=[],[]
    for d in data:
        c=Counter()
        for q,name in d['entries']:
            require(type(q)==int and q>0,'quantity')
            c[identity(name)]+=q
        local=annotated([r for r in routes if r['pc']==d['id'][7:]],c,'DeckCheck + MTG Oracle / unverified')
        details.extend(local)
        # Never truncate the anomalous list. Screen names separately even on a hold.
        categories=rules['categories']
        hits=sorted(c.keys() & set(sum(categories.values(),[])))
        banned=sorted(c.keys() & set(rules['named_bans']))
        lands=sorted(c.keys() & (set(b.LAND)|set(rules['land_screen'])))
        if c.total()==100:
            floor,_,issue,_=b.screen(c,rules)
        else:
            floor,issue='Hold','unresolved quantity'
        scenario=''
        if d['id']=='PC-001-P.003':
            issue+=' and duplicate Spawn of Kalekao / Jaws'
            alt=shark_scenario(d)
            alt_routes=annotated([r for r in routes if r['pc']=='P.003'],alt,'alias sensitivity')
            scenario=project(b.screen(alt,rules)[0],alt_routes,assume_planned=True)
        output.append(dict(id=d['id'],deck=d['name'],reported_before=d['prior_report'],
            observed=c.total(),status='PROVISIONAL_LEAK',league=status(d['name'],tracker),
            game_changers=';'.join(hits),named_bans=';'.join(banned),land_watch=';'.join(lands),
            issue=issue,alias_100_scenario=scenario,floor=floor,discussion=project(floor,local,assume_planned=True),
            planned_pairs=sum(r['planned_pair'] for r in local),routes=';'.join(r['route'] for r in local)))
    return output,details


def build():
    inputs={n:json.loads(b.pinned((HERE/n).read_bytes(),sha)) for n,sha in PINS.items()}
    tracker=inputs['tracker.json']
    # B is an immutable evidence dependency. Never invoke its output writer.
    for name,text in b.build().items():
        require((BASE/name).read_bytes()==text.encode(),'B drift '+name)
    stock=parse((BASE/'decks.csv').read_text(encoding='utf8'))
    require(len(stock)==178 and {r['deck'] for r in stock}==set(tracker['catalog']),'catalog')
    routes=parse((BASE/'routes.psv').read_text(encoding='utf8'),'|')
    old={r['id']:r for r in parse(b.read('stock.csv'))}
    decks=json.loads(gzip.decompress((b.ROOT/'pc-001-fp-evid-stock-v3.json.gz').read_bytes()))['decks']
    counts={d['id']:Counter(e['name'].replace('’',"'").split(' //')[0] for e in d['entries']) for d in decks}
    rows,details=[],[]
    for d in stock:
        key=d['id']
        selected=[r for r in routes if r['pc']==key[-3:]]
        local=annotated(selected,counts[key],d['source'])
        details.extend(local)
        floor=d['list_screen']
        if old[key]['review']=='Engine judgement' and floor=='B2':
            floor='B3'
        league='B2' if key=='PC-001.168' else floor
        rows.append(dict(id=key,deck=d['deck'],tracker=status(d['deck'],tracker),
            B_factory=d['revised_factory'],B_league=d['revised_league'],
            C_factory=project(floor,local,assume_planned=True),
            C_league=project(league,local,assume_planned=True),
            C_league_evidence_only=project(league,local,assume_planned=False),
            routes=';'.join(r['route'] for r in local)))
    require(len(details)==20,'stock routes')
    totals=[]
    for field in ['B_factory','B_league','C_factory','C_league','C_league_evidence_only']:
        for subset in ['all','full ban','alternate required','listed unrestricted']:
            t=Counter(r[field] for r in rows if subset=='all' or r['tracker']==subset)
            totals.append(dict(scenario=field,tracker=subset,**{k:t[k] for k in b.ORDER}))
    leaks,leak_routes=provisional(inputs['provisional.json'],tracker,json.loads(b.read('rules.json')))
    return {k+'.csv':b.render(v) for k,v in [('stock',rows),('stock_routes',details),
            ('stock_totals',totals),('nauctis',leaks),('nauctis_routes',leak_routes)]}


if __name__=='__main__':
    require(sys.argv[1:] in ([],['--check']),'usage')
    for name,text in build().items():
        if '--check' in sys.argv:
            require((HERE/name).read_bytes()==text.encode(),name+' drift')
        else:
            (HERE/name).write_bytes(text.encode())
        print(name,len(parse(text)))
