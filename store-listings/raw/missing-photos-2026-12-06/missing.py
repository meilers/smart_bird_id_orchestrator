"""Species with no catalog photo, per country (non-vagrant range), from the iOS release/5.10.0 range pack and BirdCore split
catalog: the same rule as store-listings/raw/coverage_by_country.py (Dec 2 countries review)."""
import csv, sqlite3
src = open('/Users/omegatai/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/raw/coverage_by_country.py').read()
src = src[:src.index('perch = set(')].replace('S = os.path.dirname(os.path.abspath(__file__))', "S = '/private/tmp/claude-501/s/857296309121/scratchpad/cov'")
exec(src)
pt = sqlite3.connect(f'{IOS}/names_pt_BR.sqlite')
ptn = dict(pt.execute("select species_code, common_name from species_common_name"))
OUT = '/private/tmp/claude-501/s/857296309121/scratchpad/cov/'
for cc in ('BR', 'PE', 'KE'):
    sp = country_species(cc)
    nonvag = {species[i] for i, orgs in sp.items() if orgs - {'vagrant'}} & set(bc_species)
    miss = sorted(nonvag - hosted_photo, key=lambda c: bc_species[c][0])
    print(cc, len(nonvag), 'with photo', len(nonvag & hosted_photo), f'{100*len(nonvag & hosted_photo)/len(nonvag):.1f}%', 'missing', len(miss))
    with open(f'{OUT}missing-photos-{cc}.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['species_code', 'scientific_name', 'english_name'] + (['pt_BR_name'] if cc == 'BR' else []))
        for c in miss:
            w.writerow([c, bc_species[c][0], bc_species[c][1]] + ([ptn.get(c, '')] if cc == 'BR' else []))
