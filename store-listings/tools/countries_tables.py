"""Builds the country tables for countries.md from raw/ (App Store sweep + coverage CSV + Play console lists)."""
import csv, sys
R='raw/'
sold={}
for e in ['na','eu','au','in']:
    for r in csv.DictReader(open(f'{R}appstore/countries-{e}.csv')):
        if r['available']=='yes': sold.setdefault(r['country_code'].upper(),[]).append(e.upper())
apple=[r['country_code'].upper() for r in csv.DictReader(open(f'{R}appstore/countries-na.csv'))]
cov={r['cc']:r for r in csv.DictReader(open(f'{R}coverage-by-country.csv'))}
# Play today, from the owner's Play Console lists 2026-11-07 (smart_bird_id_cloud/_orchestrator/territories-2026-11.md)
PLAY_NA='CA CU DO SV GT HT HN MX NI US'.split()
PLAY_EU=('AL AM AT AZ BY BE BA BG HR CY CZ DK EE FI FR DE GR HU IS IE IT KZ LV LT LU MT MD NL MK NO PL PT RO RU RS SK SI ES SE CH TR UA GB'
         ' GF GP MQ RE NC PF').split()   # EU iOS minus XK, ME; plus French overseas departments sold under France
PLAY_AU='AU FJ NZ PG WS SB VU'.split()
NO_PLAY={'CN'}  # Google Play has no store in China mainland
NOT_YET={'CN':'China mainland: needs an ICP filing; Google/Firebase services are blocked there (territories-2026-11.md)'}
def langfit(r,store):
    ui = r['ios_ui'] if store=='ios' else r['android_ui']
    lang=r['lang']
    if ui=='yes': return f'yes ({lang})'
    return f'no ({lang}; English UI)'
def verdict(c,r,store,extra=''):
    if c in NOT_YET: return 'WAIT: '+NOT_YET[c]
    g=r['group']
    if g=='weak': return f'WAIT (recommended): weak data, {100-float(r["photo_pct"]):.0f}% of local species have no photo'
    if extra: return extra
    return 'open'
def row(c,store,extra=''):
    r=cov.get(c)
    if not r: return f'| {c} | (no coverage row) | | | | | | check |'
    return (f'| {c} | {r["name"]} | {r["group"]} | {r["n"]} | {r["full_pct"]} | {r["photo_pct"]} | {r["legacy_pct"]} | '
            f'{langfit(r,store)} | {r["sound_meas_top1"] or "–"} | {verdict(c,r,store,extra)} |')
H=('| Code | Country | Data | Species | Coverage % | Photo % | Full pages % | UI language fits? | Sound ID measured top-1 % | Recommendation |\n'
   '|---|---|---|---|---|---|---|---|---|---|')
order=lambda c:(-float(cov[c]['full_pct']) if c in cov else 0)
# Owner 2026-12-02: exclude every storefront a regional app sells in, on EITHER store.
REGIONAL=set(c for c,eds in sold.items() if set(eds)-{'NA'})|set(PLAY_EU)|set(PLAY_AU)
ios_free=sorted([c for c in apple if c not in sold and c not in REGIONAL],key=order)
out=[]
out.append(f'IOS_FREE {len(ios_free)}')
out.append(H)
out += [row(c,'ios') for c in ios_free]
# Play free zone: every country code we have coverage for, minus Play sales today, minus no-Play
play_sold=set(PLAY_NA+PLAY_EU+PLAY_AU)
# limit to codes that are App Store storefronts or real Play markets: use Apple's list + Asian IN-iOS markets + French-overseas are excluded already
universe=set(apple)|{'CU','HT'}
play_free=sorted([c for c in universe if c not in play_sold and c not in NO_PLAY and c not in REGIONAL],key=order)
AMERICAS_NORTH={'BZ','CR','PA','JM','BS','BM','AI','KY','TC','VG','MS','KN','AG','DM','LC','VC','BB','GD','TT'}
def play_extra(c):
    if c in AMERICAS_NORTH: return 'open (Wave 1: North/Central America & Caribbean)'
    if c in ('ME','XK'): return 'ASK: sold by EU on iOS; on Play no app sells here (add to EU Play instead?)'
    return 'open after the Android world check (not yet done on Android)'
out.append(f'PLAY_FREE {len(play_free)}')
out.append(H)
out += [row(c,'android',play_extra(c)) for c in play_free]
open('raw/_tables.md','w').write('\n'.join(out)+'\n')
