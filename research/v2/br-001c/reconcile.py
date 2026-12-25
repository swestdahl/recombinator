"""Optional check against copied DeckCheck and MTG Oracle deck text in source order."""
import json
import re
import sys
from collections import Counter
from pathlib import Path
from harden import identity, require, HERE, JAWS, SPAWN


def parse(text):
    data=Counter()
    for entry in re.split(r' (?=\d+ )',' '.join(text.split()).replace(' (Commander)','')):
        quantity, name=entry.split(' ',1)
        data[name]+=int(quantity)
    return data


def verify(sources):
    decks=json.loads((HERE/'provisional.json').read_text())
    require(len(sources)==7,'expected four DeckCheck and three MTG Oracle texts')
    for i,d in enumerate(decks):
        primary=parse(sources[i])
        require(primary==Counter(dict((name,q) for q,name in d['entries'])),d['name'])
        if i<3:
            other=parse(sources[4+i])
            if i==2:
                require(primary-other==Counter({SPAWN:1}) and other-primary==Counter({JAWS:1}),'alias delta')
            def normalized(raw):
                c=Counter()
                for name,q in raw.items():
                    c[identity(name)]+=q
                return c
            require(normalized(primary)==normalized(other),'secondary mismatch')
        print(d['name'],primary.total())


if __name__=='__main__':
    verify([Path(x).read_text(encoding='utf8') for x in sys.argv[1:]])
