"""Reproduce BR-001 B in isolation. Python 3.11+, no network."""
import csv
import gzip
import hashlib
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PINS = {
    'stock.csv': '5e93434ba0e73f5c3166dc43a9f1de541f3043a51f060ae11f22545147bf8511',
    'pairs.csv': '21eb7fc904af55a44d494684e1d9ab046e24f0aea6e2d2dc4bd9d1623954fd71',
    'league-overrides.csv': '69c24a8ebb3ae0dcf185bb03d34dded386353a5c28608919050dc88aac6c1235',
    'rules.json': '8ed83a76310ac8a8149c4504a2d418229759d55acdf1679a21940e534ad65d64',
}
LAND = {
    'Ruination': 'B5 explicit mass destruction',
    'Vorinclex, Voice of Hunger': 'B5 inferred recurrent untap suppression',
    'Magus of the Balance': 'review disparity and deliberate sacrifice plan',
    'Wave of Vitriol': 'review basic supply after sacrifices',
    'From the Ashes': 'review basic supply after destruction',
    'Warp World': 'review asymmetric reset and replacement variance',
    'Numot, the Devastator': 'limited two per hit',
    'Tectonic Hellion': 'limited land leaders sacrifice two per attack',
    'Terastodon': 'limited three total per entry',
}
TURNS = {63:'Navigator recycling', 99:'Throng prowl and recursion', 164:'Ral ultimate alone insufficient'}
ORDER = ['B2','B3','B4','B5','Hold']


def require(ok, why):
    if not ok:
        raise ValueError(why)


def pinned(data, digest):
    require(hashlib.sha256(data).hexdigest() == digest, 'unrecognized evidence')
    return data.decode()


def read(name):
    return pinned((ROOT/('br-001-'+name)).read_bytes(), PINS[name])


def restore(counts, override):
    old, new = 'Mossfire Valley', 'Nissa, Voice of Zendikar'
    require((override['id'],override['deck'],override['remove_one'],override['add_one'],
             override['total'],override['list_screen']) ==
            ('PC-001.168','Upgrades Unleashed',old,new,'100','B2'), 'wrong overlay')
    require(counts[old] == 2 and counts[new] == 0, 'factory mismatch')
    copy = counts.copy()
    copy[old] -= 1
    copy[new] += 1
    return copy


def screen(counts, rules):
    require(counts.total()==100 and min(counts.values())>0, 'quantity')
    cats = rules['categories']
    hits = sorted(counts.keys() & set(sum(cats.values(), [])))
    fast = set(hits) & set(cats['Permanent Fast Mana'])
    basics = 'Forest Island Mountain Plains Swamp Wastes'.split()
    issues = sorted(counts.keys() & set(rules['named_bans']))
    issues += [f'{n} x{q}' for n,q in counts.items()
               if q>1 and n.removeprefix('Snow-Covered ') not in basics]
    land = [n+' — '+LAND.get(n,'B5 historical watch') for n in
            sorted(counts.keys() & (set(LAND)|set(rules['land_screen'])))]
    level = 5 if any('— B5' in x for x in land) or len(hits)>6 or len(fast)>3 else (
        4 if fast or len(hits)>3 else 3 if hits else 2)
    return ('Hold' if issues else f'B{level}', ' | '.join(hits), ' | '.join(issues), ' | '.join(land))


def classify(r, counts):
    require(all(r.values()) and None not in r, 'incomplete route')
    cards = r['cards'].split(';')
    require(len(set(cards))==len(cards) and set(cards)<=counts.keys(), 'card identity')
    require(r['intent_evidence']=='unknown', 'new intent needs independent sourcing')
    require(r['repeatability'] in ('finite','renewable'), 'repeatability')
    if r['outside_requirement']!='none':
        kind='assisted'
    elif r['repeatability']=='renewable':
        kind='renewable pair'
    elif r['conversion']=='table win':
        kind='finite win'
    else:
        kind='finite threat'
    return dict(r,named_count=len(cards),classification=kind)


def project(floor, routes, planned):
    if floor in ('Hold','B5'):
        return floor
    levels = [floor]
    for r in routes:
        if r['classification']=='assisted':
            levels.append('B3')
        elif planned and r['classification'] in ('renewable pair','finite win'):
            levels.append('B4')
    return max(levels)


def render(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def build():
    raw = gzip.decompress((ROOT/'pc-001-fp-evid-stock-v3.json.gz').read_bytes())
    decks = json.loads(pinned(raw,'e6b2df9e6381c254b734a27a7c3e1aeb7d9a48f43ae82e8639614723807996b1'))['decks']
    stock = {d['id']:d for d in decks}
    old = list(csv.DictReader(io.StringIO(read('stock.csv'))))
    pairs = {r['id']:r for r in csv.DictReader(io.StringIO(read('pairs.csv')))}
    override, = csv.DictReader(io.StringIO(read('league-overrides.csv')))
    rules = json.loads(read('rules.json'))
    require(len(old)==len(stock)==len(decks)==178 and set(stock)=={r['id'] for r in old},'scope')
    with (HERE/'routes.psv').open(encoding='utf8') as f:
        routes = list(csv.DictReader(f,delimiter='|'))
    require(len({r['route'] for r in routes})==len(routes)==20,'route coverage')
    by_id = defaultdict(list)
    for r in routes:
        key = 'PC-001.'+r['pc']
        require(key in stock,'non-stock cohort')
        by_id[key].append(r)
    rows, details = [], []
    for a in old:
        key = a['id']
        d = stock[key]
        i = int(key[-3:])
        require(d['name']==a['deck'],'identity')
        c = Counter()
        for e in d['entries']:
            c[e['name'].replace('’',"'").split(' //')[0]] += e['quantity']
        floor,gc,issue,land = screen(c,rules)
        require((floor,gc,issue)==(a['list_screen'],a['game_changers'],a['legality_issue']),key)
        local = [classify(r,c) for r in by_id[key]]
        if key in pairs:
            p = pairs[key]
            require(any(r['cards']==p['first']+';'+p['second'] for r in local),'missing dispute')
        details.extend(dict(r,pc_source=a['pc_source']) for r in local)
        historical = pairs[key]['table_if_planned'] if key in pairs else a['starting_table']
        # Preserve independent PC judgements. Recompute route decisions from inputs.
        base = max(floor,'B3') if a['review']=='Engine judgement' else floor
        factory = project(base,local,True)
        league = factory
        if key==override['id']:
            league = screen(restore(c,override),rules)[0]
            require(league=='B2' and factory=='Hold','anomaly')
        rows.append(dict(id=key,deck=d['name'],list_screen=floor,initial=a['starting_table'],
            historical_factory=historical,historical_league=league if i==168 else historical,
            revised_factory=factory,revised_league=league,game_changers=gc,factory_issue=issue,
            land_review=land,turn_review=TURNS.get(i,'unassessed'),routes=' | '.join(
            r['route']+' — '+r['classification'] for r in local),
            assessment=' | '.join(r['setup'] for r in local) or a['assessment'],
            evidence=d['stock_evidence_status'],source=a['pc_source']))
    totals = []
    for field in ('list_screen','initial','historical_factory','historical_league','revised_factory','revised_league','historical_all_eleven'):
        t = Counter(('B4' if r['id'] in pairs else r['initial']) if field=='historical_all_eleven'
                    else r[field] for r in rows)
        totals.append(dict(scenario=field,**{k:t[k] for k in ORDER}))
    return {'decks.csv': render(rows), 'interactions.csv':render(details),'totals.csv':render(totals)}


if __name__=='__main__':
    require(sys.argv[1:] in ([],['--check']), 'use --check or no arguments')
    for name, text in build().items():
        target = HERE/name
        if '--check' in sys.argv:
            require(target.read_bytes()==text.encode(),name+' drift')
        else:
            target.write_bytes(text.encode())
        print(name,hashlib.sha256(text.encode()).hexdigest())
