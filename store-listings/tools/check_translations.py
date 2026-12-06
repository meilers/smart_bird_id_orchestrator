"""Checks translations/*.json against store limits and the owner's wording rules.
Usage: python3 tools/check_translations.py [files]"""
import json, sys, glob, re

M = json.load(open('drafts/en-masters.json'))
LIM = {'name': 30, 'subtitle': 30, 'promo': 170, 'promo_after': 170, 'keywords': 100, 'description': 4000,
       'title': 30, 'short': 80, 'full': 4000}
BANNED = re.compile(r'ornit|expert|experte|esperti|deskundig|ekspert|odborník|especialista'
                    r'|medal|médaille|medaille|medagli|medalj|medail|medale', re.I)   # no award names: Medal is renamed after 5.10.0 (orchestrator, 2026-12-05)
bad = 0
for f in sys.argv[1:] or sorted(glob.glob('translations/*.json')):
    t = json.load(open(f))
    if 'listing' not in t:   # other batches share the folder (n9-*): not store listings
        continue
    errs = []
    master = M[t['listing']]
    for k in master:
        if k not in t:
            errs.append(f'missing {k}')
    for k, lim in LIM.items():
        if k in t:
            n = len(t[k].encode()) if k == 'keywords' else len(t[k])
            if n > lim:
                errs.append(f'{k} {n}/{lim}')
    body = t.get('description') or t.get('full', '')
    for must in ['Smart Bird ID+', 'https://smartbirdid.com/privacy', 'https://smartbirdid.com/terms']:
        if must not in body:
            errs.append(f'body lacks {must}')
    dump = json.dumps(t, ensure_ascii=False)
    if 'SmartBirdID' in dump:
        errs.append('brand without spaces')
    if BANNED.search(dump):
        errs.append('banned word (expert/ornithologist)')
    mb = master.get('description') or master.get('full')
    if body.count('•') != mb.count('•'):
        errs.append(f'bullets {body.count("•")} vs {mb.count("•")}')
    has_count = re.search(r'2[ .,\u00a0\u202f]?467', body)
    if t['listing'] == 'appstore-na' and has_count:   # owner 2026-12-05: far more birds than 2,467; NA says "Full bird pages"
        errs.append('species count 2,467 must go (NA)')
    elif t['listing'] != 'appstore-na' and not has_count:
        errs.append('species count 2,467 missing')
    kw = t.get('keywords')
    if kw and (', ' in kw or kw.endswith(',')):
        errs.append('keywords: no space after commas')
    caps = t.get('captions', [])
    if len(caps) != len(master['captions']):
        errs.append('caption count')
    for i, c in enumerate(caps):
        for line in c.split('\n'):
            if len(line) > 28:
                errs.append(f'caption {i+1} line >28: {line}')
        if c.count('\n') > 1:
            errs.append(f'caption {i+1} >2 lines')
    print(('OK  ' if not errs else 'FIX ') + f + ('  ' + '; '.join(errs) if errs else ''))
    bad += bool(errs)
sys.exit(1 if bad else 0)
