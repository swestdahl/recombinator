"""Extract only public catalog and ban fields from the pinned PreCon index.html."""
import json
import re
import sys
from pathlib import Path

COMMIT='09c0a70011ba8ab4f8597617bf7f66659cd81cde'


def extract(html):
    rows=json.loads(re.search(r'const PRECONS = (.*);',html)[1])
    return dict(commit=COMMIT,catalog=[r['name'] for r in rows],
        full=[r['name'] for r in rows if r.get('status')=='Banned'],
        alternate=[[r['name'],r['commander']] for r in rows
                   if r.get('status')!='Banned' and r.get('commander_status')=='Banned'],
        restricted=json.loads(re.search(r'const BANNED_COMMANDERS = (\[[\s\S]*?\]);',html)[1]))


if __name__=='__main__':
    actual=extract(Path(sys.argv[1]).read_text(encoding='utf8'))
    if actual!=json.loads(Path(__file__).with_name('tracker.json').read_text(encoding='utf8')):
        raise ValueError('catalog drift')
    print('Pinned catalog and ban fields match')
