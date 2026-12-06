import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__)); from texts import T
OUT = sys.argv[1]
LOCS = ['cs','de','en','en-AU','en-GB','en-IN','es','es-419','es-US','fr','fr-CA','it','nb','nl','pl','pt-BR','pt-PT','sv','zh-Hans']
KEYS = ['label','alt','help','ntitle','nbody','ok','link','terms','privacy','p7','p10','p11']
assert sorted(T) == sorted(LOCS), set(LOCS) ^ set(T)
for l in LOCS:
    t = T[l]; assert sorted(t) == sorted(KEYS), (l, set(KEYS) ^ set(t))
    for k in ('terms', 'privacy'):
        assert t['label'] in t[k], (l, k, 'setting label not quoted verbatim')
        assert '[30]' in t[k] and '[DATE]' in t[k], (l, k)
    assert t['terms'].count('[DATE]') == 2, l
    assert len(t['label']) <= 50 and len(t['ntitle']) <= 52, (l, len(t['label']), len(t['ntitle']))
NAMES = {'cs':'Czech','de':'German','en':'English (also en-AU, en-GB, en-IN)','es':'Spanish (Spain)','es-419':'Spanish (Latin America; also es-US)',
 'fr':'French (also fr-CA)','it':'Italian','nb':'Norwegian','nl':'Dutch','pl':'Polish','pt-BR':'Portuguese (Brazil)','pt-PT':'Portuguese (Portugal)',
 'sv':'Swedish','zh-Hans':'Chinese (Simplified)'}
SHOW = ['en','cs','de','es','es-419','fr','it','nb','nl','pl','pt-BR','pt-PT','sv','zh-Hans']
md = ["# Terms of Use and Privacy Policy: members' photos in the bird catalog", '',
 "Store, 2026-12-06. AI-written translations; English is the reference. Not legal advice. `[DATE]` = the effective date; `[30]` = the",
 "removal time, to confirm (see README §3). Same text on every edition's pages (NA, EU, AU, IN): one site, smartbirdid.com/terms and /privacy.", '',
 "Where each piece goes:", '',
 "- **Terms of Use, §4 User Content:** new paragraph right after “This includes displaying your User Content within the app, …”. Update “Effective date”.",
 "- **Privacy Policy, §3 User-Generated Content:** new paragraph after “When appropriate, we may credit the contributor …”.",
 "- **Privacy Policy, §7 Data Retention:** add the §7 sentence at the end of the first paragraph about deleting an account.",
 "- **Privacy Policy, §10 International Users:** add the §10 sentence at the end of the second paragraph.",
 "- **Privacy Policy, §11 Your Choices:** add the §11 line as a new bullet.", '']
for l in SHOW:
    t = T[l]
    md += [f"## {l}: {NAMES[l]}", '', "**Terms §4**", '', t['terms'], '', "**Privacy §3**", '', t['privacy'], '',
           f"**Privacy §7:** {t['p7']}", '', f"**Privacy §10:** {t['p10']}", '', f"**Privacy §11:** {t['p11']}", '']
open(f'{OUT}/terms-and-privacy.md', 'w').write('\n'.join(md))
md = ["# In-app text: the one-time notice and the Profile setting", '',
 "Store, 2026-12-06. AI-written. iOS keys go to `LocalizableNew.xcstrings`; Android keys are in `android/`. The button reuses the",
 "app's existing “Got it” (`whatsNew.gotIt` on iOS). “Read the terms” opens https://smartbirdid.com/terms.", '',
 "| Piece | iOS key | Android key |", "|---|---|---|",
 "| Notice title | `termsNotice.catalogPhotos.title` | `catalog_photos_notice_title` |",
 "| Notice sentence | `termsNotice.catalogPhotos.body` | `catalog_photos_notice_body` |",
 "| Button | `whatsNew.gotIt` (existing) | `catalog_photos_notice_ok` |",
 "| Link | `termsNotice.catalogPhotos.link` | `catalog_photos_notice_link` |",
 "| Setting label (as decided) | `settings.catalogPhotos.label` | `catalog_photos_setting_label` |",
 "| Setting label (Store's alternative, README §2.1) | `settings.catalogPhotos.labelAlt` | `catalog_photos_setting_label_alt` |",
 "| Setting help | `settings.catalogPhotos.help` | `catalog_photos_setting_help` |", '']
for l in SHOW:
    t = T[l]
    md += [f"## {l}: {NAMES[l]}", '', f"- **Notice:** {t['ntitle']}", f"  - {t['nbody']}", f"  - [ {t['ok']} ]   {t['link']}",
           f"- **Setting:** {t['label']}", f"  - Alternative label: {t['alt']}", f"  - Help: {t['help']}", '']
open(f'{OUT}/in-app-text.md', 'w').write('\n'.join(md))
IOS = {'termsNotice.catalogPhotos.title':'ntitle','termsNotice.catalogPhotos.body':'nbody','termsNotice.catalogPhotos.link':'link',
       'settings.catalogPhotos.label':'label','settings.catalogPhotos.labelAlt':'alt','settings.catalogPhotos.help':'help'}
CMT = {'ntitle':"One-time notice after the terms update: title", 'nbody':"One-time notice: the one sentence",
       'link':"One-time notice: link to smartbirdid.com/terms", 'label':"Profile setting (toggle), on by default",
       'alt':"Alternative label for the same toggle (Store's recommendation)", 'help':"Profile setting: one-line help under the toggle"}
j = {'batch': 'members-photos-2026-12 (Store, AI-written)', 'strings': {k: {'comment': CMT[v], 'values': {l: T[l][v] for l in LOCS}} for k, v in IOS.items()}}
json.dump(j, open(f'{OUT}/ios-strings.json', 'w'), ensure_ascii=False, indent=1)
AND = {'catalog_photos_notice_title':'ntitle','catalog_photos_notice_body':'nbody','catalog_photos_notice_ok':'ok','catalog_photos_notice_link':'link',
       'catalog_photos_setting_label':'label','catalog_photos_setting_label_alt':'alt','catalog_photos_setting_help':'help'}
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace("'", "\\'").replace('"','\\"')
for d, l in (('values','en'),('values-es','es'),('values-fr','fr')):
    os.makedirs(f'{OUT}/android/{d}', exist_ok=True)
    x = ['<?xml version="1.0" encoding="utf-8"?>', '<resources>'] + [f'    <string name="{k}">{esc(T[l][v])}</string>' for k, v in AND.items()] + ['</resources>', '']
    open(f'{OUT}/android/{d}/strings.xml', 'w').write('\n'.join(x))
print('ok', len(LOCS), 'locales')
