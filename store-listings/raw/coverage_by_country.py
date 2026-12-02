#!/usr/bin/env python3
"""Per-country coverage of Smart Bird ID's bundled bird data (read-only).
Inputs are files extracted with `git show origin/main:<path>` into the scratchpad (see README in the md)."""
import json, os, re, sqlite3, struct, subprocess, sys, zlib, csv
from collections import defaultdict

S = os.path.dirname(os.path.abspath(__file__))
IOS = f"{S}/ios"; AND = f"{S}/and"

# ---------- range pack ----------
def varints(buf, n=None):
    out, v, sh, i = [], 0, 0, 0
    for b in buf:
        v |= (b & 0x7F) << sh
        if b & 0x80: sh += 7
        else:
            out.append(v); v = 0; sh = 0
            if n is not None and len(out) == n: break
    return out

def inflate(b, size=None):
    d = zlib.decompressobj(-15); return d.decompress(b) + d.flush()

def read_str(b, at):
    n = b[at]; return b[at+1:at+1+n].decode(), at+1+n

pack = open(f"{IOS}/pack.bin", "rb").read()
assert pack[:8] == b"BCRPACK\0"
fmt, flags, hsize = struct.unpack_from("<HHI", pack, 8)
n_species, n_tiles, n_codes = struct.unpack_from("<III", pack, 20)
secs = [struct.unpack_from("<QQQ", pack, 144 + 24*i) for i in range(6)]
cat_ver, at = read_str(pack, 288)
vocab = pack[secs[0][0]:secs[0][0]+secs[0][1]]
p = 0; ns = vocab[p]; p += 1; statuses = []
for _ in range(ns): s, p = read_str(vocab, p); statuses.append(s)
no = vocab[p]; p += 1; origins = []
for _ in range(no): s, p = read_str(vocab, p); origins.append(s)
sp_raw = inflate(pack[secs[1][0]:secs[1][0]+secs[1][1]])
species = []; p = 0
for _ in range(n_species): s, p = read_str(sp_raw, p); species.append(s)
tdir = {}
o = secs[2][0]
for i in range(n_tiles):
    tile, off, dl, il = struct.unpack_from("<QIII", pack, o + 20*i); tdir[tile] = (off, dl, il)
tile_base = secs[3][0]
tile_cache = {}
def tile_groups(tile):
    if tile in tile_cache: return tile_cache[tile]
    if tile not in tdir: tile_cache[tile] = []; return []
    off, dl, il = tdir[tile]
    t = inflate(pack[tile_base+off: tile_base+off+dl])
    hdr = struct.unpack_from("<9I", t, 0); gc = hdr[0]; lens = hdr[1:]
    cols = []; q = 36
    for L in lens: cols.append(t[q:q+L]); q += L
    sd = varints(cols[0], gc); cc = varints(cols[1], gc); codes_flat = varints(cols[2], sum(cc))
    groups = []; si = 0; k = 0
    for g in range(gc):
        si += sd[g]; codes = []; c = 0
        for _ in range(cc[g]): c += codes_flat[k]; k += 1; codes.append(c)
        st = cols[6][g]
        groups.append((si, frozenset(codes), statuses[st & 0x7F], origins[cols[7][g]], bool(st & 0x80)))
    tile_cache[tile] = groups; return groups

cc_raw = pack[secs[5][0]:secs[5][0]+secs[5][1]]
nent = struct.unpack_from("<I", cc_raw, 0)[0]; p = 4; code_cells = {}
for _ in range(nent):
    code, p = read_str(cc_raw, p); kind = cc_raw[p]; p += 1
    ncell, dl = struct.unpack_from("<II", cc_raw, p); p += 8
    keys = varints(inflate(cc_raw[p:p+dl]), ncell); p += dl
    acc = 0; ks = []
    for d in keys: acc += d; ks.append(acc)
    code_cells[code] = (kind, ks)

def country_species(code):
    """species idx -> set of origins (any month, any status) over the code's res-4 cells."""
    kind, keys = code_cells[code]
    by_tile = defaultdict(list)
    for key in keys:
        d4 = key % 7; key //= 7; d3 = key % 7; key //= 7; d2 = key % 7; key //= 7; d1 = key % 7; base = key // 7
        tile = (1 << 59) | (1 << 52) | (base << 45) | (d1 << 42) | ((1 << 42) - 1)
        by_tile[tile].append({57 + d2*49 + d3*7 + d4, 8 + d2*7 + d3, 1 + d2, 0})
    out = defaultdict(set)
    for tile, cellsets in by_tile.items():
        allcodes = set().union(*cellsets)
        for (si, codes, st, org, gbif) in tile_groups(tile):
            if codes & allcodes:
                if any(codes & cs for cs in cellsets):
                    out[si].add(org)
    return out

# ---------- catalog / model / media sets ----------
core = sqlite3.connect(f"{IOS}/core.sqlite")
bc_species = {r[0]: (r[1], r[2]) for r in core.execute("select species_code, scientific_name, default_common_name from species")}
media = sqlite3.connect(f"{IOS}/media.sqlite")
hosted_photo = {r[0] for r in media.execute("select distinct species_code from catalog_display_image where image_id is not null")}
bc_samples = {r[0] for r in media.execute("select distinct species_id from media_assets where role='canonical_sample'")}
sticker = {r[0] for r in media.execute("select distinct species_code from sticker_image")}

perch = set(json.load(open(f"{AND}/head_classes_v2b.json")))
alias = {}
for row in csv.reader(l for l in open(f"{AND}/head_code_alias.csv") if not l.startswith("#")):
    if row and row[0] != "model_code" and len(row) >= 4: alias[row[0]] = row[3]
perch_codes = {alias.get(c, c) for c in perch}

def legacy(dbpath):
    db = sqlite3.connect(dbpath); out = {}
    for sci, code, su, fa, wi, sp, songs in db.execute("select sciName, ebird_code, summer, fall, winter, spring, songs from Species"):
        toks = set()
        for col in (su, fa, wi, sp):
            for t in (col or "").split("$"):
                t = t.strip()
                if t: toks.add(t.split("-")[0])
        out[sci] = dict(code=code, countries=toks, songs=bool((songs or "").strip()))
    return out
leg_ios = legacy(f"{IOS}/smartbirdid.sqlite3")
leg_and = legacy(f"{AND}/smartbirdid.sqlite3")
code_to_sci_leg = {v["code"]: k for k, v in leg_ios.items() if v["code"]}

imagesets = set()
for line in open(f"{IOS}/imagesets.txt"):
    m = re.match(r"Birds/([A-Za-z]+)\.xcassets/(.+)\.imageset", line.strip())
    if m and m.group(1) in ("ALL","NA","EU","AU","OR","SA","AF","AN","Extras","Cropped","Remarkable"):
        imagesets.add(re.sub(r"_\d+$", "", m.group(2)))
bundled_songs = {l.strip() for l in open(f"{IOS}/songs.txt") if l.strip()}
clf = {}
for e in ("NA","EU","AU","IN"):
    clf[e] = {re.sub(r"\s*\(.*\)$", "", l.strip()) for l in open(f"{IOS}/clf_{e}.txt")}

# legacy names (smartbirdid.sqlite3 comName* columns) by BirdCore locale
LEGCOL = {"ar":"comNameAr","de":"comNameDe","en":"comNameEn","es":"comNameEs","es_MX":"comNameEsMx","es_ES":"comNameEs","fr":"comNameFr","fr_CA":"comNameFrCa",
  "it":"comNameIt","ja":"comNameJa","nl":"comNameNl","no":"comNameNo","pl":"comNamePl","pt_PT":"comNamePt","pt_BR":"comNamePtBr","ro":"comNameRo","ru":"comNameRu",
  "sk":"comNameSk","sv":"comNameSv","tr":"comNameTr","uk":"comNameUk","zh":"comNameZh","zh_SIM":"comNameZh"}
_ldb = sqlite3.connect(f"{IOS}/smartbirdid.sqlite3"); legacy_names = {}
for loc, col in LEGCOL.items():
    legacy_names[loc] = {r[0] for r in _ldb.execute(f"select ebird_code from Species where ebird_code is not null and trim(coalesce({col},''))<>'' and {col}<>sciName")}
# names per locale
names = {}
for f in os.listdir(f"{IOS}/names"):
    loc = f.replace("birdcore_names_","").replace(".sqlite","")
    db = sqlite3.connect(f"{IOS}/names/{f}")
    names[loc] = {r[0] for r in db.execute("select species_code from species_common_name where common_name is not null and common_name<>''")}

# ---------- countries ----------
# primary language (ISO 639-1) per country, hand-written; "en" where English is the main/official written language
LANG = {}
def setl(lang, codes):
    for c in codes.split(): LANG[c] = lang
setl("en","US CA GB IE AU NZ IN JM BS BB BZ BM KY TC AI VG VI AG DM GD KN LC VC TT GY KE UG TZ NG GH ZA ZW ZM BW NA MW SL LR GM SS SG PH PG FJ SB VU TO WS KI NR TV PW FM MH MT CY GI SH FK IO MS UM AS GU MP PN NF CX CC HM GS BQ SX CW AW LS SZ ER")
setl("es","ES MX GT SV HN NI CR PA CU DO PR CO VE EC PE BO CL AR PY UY GQ")
setl("pt","BR PT AO MZ GW CV ST TL")
setl("fr","FR BE LU MC CH CD CG CM CI SN ML BF NE TD CF GA BJ TG GN MG DJ KM HT GF GP MQ RE YT NC PF WF PM BL MF BI RW SC MU TF")
setl("de","DE AT LI")
setl("it","IT SM VA")
setl("nl","NL SR")
setl("sv","SE AX")
setl("nb","NO SJ BV")
setl("pl","PL")
setl("cs","CZ")
setl("da","DK GL FO"); setl("fi","FI"); setl("is","IS"); setl("et","EE"); setl("lv","LV"); setl("lt","LT")
setl("sk","SK"); setl("hu","HU"); setl("sl","SI"); setl("hr","HR"); setl("bs","BA"); setl("sr","RS ME"); setl("sq","AL XK")
setl("mk","MK"); setl("el","GR"); setl("bg","BG"); setl("ro","RO MD"); setl("uk","UA"); setl("be","BY"); setl("ru","RU KZ KG")
setl("tr","TR"); setl("ka","GE"); setl("hy","AM"); setl("az","AZ")
setl("ar","EG LY TN DZ MA EH SD SA AE QA BH KW OM YE JO LB SY IQ PS MR SO")
setl("he","IL"); setl("fa","IR AF"); setl("ur","PK"); setl("hi","IN_"); setl("ne","NP"); setl("bn","BD"); setl("si","LK"); setl("dv","MV"); setl("dz","BT")
setl("zh-Hans","CN"); setl("zh-Hant","TW HK MO"); setl("ja","JP"); setl("ko","KR KP"); setl("mn","MN")
setl("th","TH"); setl("vi","VN"); setl("km","KH"); setl("lo","LA"); setl("my","MM"); setl("ms","MY BN"); setl("id","ID")
setl("en","GG JE IM CK NU TK"); setl("ca","AD"); setl("-","AQ"); setl("uz","UZ"); setl("tk","TM"); setl("tg","TJ"); setl("am","ET"); setl("mg","MG_")
IOS_UI = {"cs","de","en","es","fr","it","nb","nl","pl","pt","sv","zh-Hans"}
AND_UI = {"en","es","fr"}
# name locale the app would use for a phone in that country's language (BirdCore name_locale_fallback, smartbirdid rows)
NAME_LOC = {"en":"en","es":"es","pt":None,"fr":"fr","de":"de","it":"it","nl":"nl","sv":"sv","nb":"no","pl":"pl","cs":"cs",
            "zh-Hans":"zh_SIM","zh-Hant":"zh","ja":"ja","ru":"ru","tr":"tr","uk":"uk","ro":"ro","sk":"sk","ar":"ar"}
def name_locale(cc, lang):
    if lang == "pt": return "pt_BR" if cc == "BR" else "pt_PT"
    if lang == "es": return "es_MX" if cc == "MX" else ("es_ES" if cc == "ES" else "es")
    if lang == "fr" and cc == "CA": return "fr_CA"
    return NAME_LOC.get(lang)

# territories (owner, territories-2026-11.md)
NA_IOS = set("AI BS BZ BM CA KY CR SV GT HN JM MX NI PA TC US".split())
EU_IOS = set("AL AM AT AZ BY BE BA BG HR CY CZ DK EE FI FR DE GR HU IS IE IT KZ XK LV LT LU MT MD ME NL MK NO PL PT RO RU RS SK SI ES SE CH TR UA GB".split())
AU_IOS = set("AU NZ PG".split())
IN_IOS = set("AF BT BN KH HK IN ID JP KR KG LA MO MY MV FM MN MM NR NP PK PW PH SG SB LK TW TJ TH TO TM UZ VU VN".split())  # China mainland removed 11-07
NA_PLAY = set("CA CU DO SV GT HT HN MX NI US".split())
EU_PLAY = (EU_IOS - {"XK","ME"}) | {"GF","GP","MQ","RE"}   # Play counts FR overseas under France (some listed)
AU_PLAY = set("AU FJ NZ PG WS SB VU".split())

# legacy "range added" countries (SBIConstants.swift:48)
RANGE_ADDED = set("US CA MX AG BS BB AW BQ CW SX MF GP MQ BL DO HT PR VG VI AI KY MS TC CU DM JM GD TT KN LC VC BZ CR SV GT HN NI PA AR BO BR CL CO EC FK GF GY PY PE SR UY VE GB FR IE ES DE PL IT BE PT SE NO DK AT GR RO UA NL CH AU NZ PG IN JP ZA NA BW MG MZ ZM AO TZ KE MA".split())

# Sound ID measured (r738 shipped rule, set B = the pack's local birds), _orchestrator/r738-proofs/sound/candidates_by_country.tsv
SOUND_MEAS = {}
for line in open(f"{IOS}/candidates_by_country.tsv"):
    f = line.rstrip("\n").split("\t")
    if f[0] == "B": SOUND_MEAS[f[1]] = (int(f[2]), float(f[9]))

countries = sorted(c for c, (k, _) in code_cells.items() if k == 0)
cname = dict(l.split("\t", 1) for l in subprocess.run(["osascript","-l","JavaScript",f"{S}/names.js",*countries],capture_output=True,text=True).stdout.strip().split("\n"))

rows = []
for cc in countries:
    sp = country_species(cc)
    allc = {species[i] for i in sp}
    nonvag = {species[i] for i, orgs in sp.items() if orgs - {"vagrant"}}
    nonvag = {c for c in nonvag if c in bc_species}
    n = len(nonvag)
    if n == 0:
        rows.append(dict(cc=cc, name=cname.get(cc, cc), n=0)); continue
    in_perch = nonvag & perch_codes
    in_photo = nonvag & hosted_photo
    legacy_codes = {v["code"] for v in leg_ios.values() if v["code"]}
    in_legacy = nonvag & legacy_codes
    bundled_ph = {c for c in nonvag if c in code_to_sci_leg and code_to_sci_leg[c] in imagesets}
    rec = {c for c in nonvag if (c in code_to_sci_leg and (leg_ios[code_to_sci_leg[c]]["songs"] or code_to_sci_leg[c] in bundled_songs)) or c in bc_samples}
    clf_na = {c for c in nonvag if c in code_to_sci_leg and code_to_sci_leg[c] in clf["NA"]}
    full = in_perch & in_photo
    lang = LANG.get(cc, "?")
    nl = name_locale(cc, lang)
    named = len(nonvag & (names[nl] | legacy_names.get(nl, set()))) if nl and nl in names else None
    leg_tok_ios = sum(1 for v in leg_ios.values() if cc in v["countries"])
    leg_tok_and = sum(1 for v in leg_and.values() if cc in v["countries"])
    store = []
    for lab, st in (("NA-iOS",NA_IOS),("EU-iOS",EU_IOS),("AU-iOS",AU_IOS),("IN-iOS",IN_IOS),("NA-Play",NA_PLAY),("EU-Play",EU_PLAY),("AU-Play",AU_PLAY)):
        if cc in st: store.append(lab)
    sm = SOUND_MEAS.get(cc)
    rows.append(dict(cc=cc, name=cname.get(cc, cc), n=n, n_incl_vagrant=len(allc),
        perch=len(in_perch), hosted_photo=len(in_photo), full=len(full),
        legacy=len(in_legacy), bundled_photo=len(bundled_ph), recordings=len(rec), clf_na=len(clf_na),
        lang=lang, ios_ui=("yes" if lang in IOS_UI else "no"), android_ui=("yes" if lang in AND_UI else "no"),
        name_locale=nl or "", named=named,
        legacy_tokens_ios=leg_tok_ios, legacy_tokens_android=leg_tok_and, range_added=("yes" if cc in RANGE_ADDED else "no"),
        sold_by=" ".join(store), sound_meas_clips=(sm[0] if sm else ""), sound_meas_top1=(sm[1] if sm else "")))

def pct(a, b): return round(100.0*a/b, 1) if b else 0.0
for r in rows:
    if r["n"] == 0: continue
    n = r["n"]
    r["perch_pct"] = pct(r["perch"], n); r["photo_pct"] = pct(r["hosted_photo"], n); r["full_pct"] = pct(r["full"], n)
    r["legacy_pct"] = pct(r["legacy"], n); r["rec_pct"] = pct(r["recordings"], n)
    r["named_pct"] = pct(r["named"], n) if r["named"] is not None else ""
    # composite: Photo ID candidate (pack+catalog: 100% by construction) x Sound ID label x catalog photo; then UI language
    if r["full_pct"] >= 93 and r["legacy_pct"] >= 60 and r["range_added"] == "yes": g = "strong"
    elif r["full_pct"] >= 88 and (r["legacy_pct"] >= 30 or r["range_added"] == "yes"): g = "ok"
    else: g = "weak"
    r["group"] = g

json.dump(dict(meta=dict(pack_format=fmt, catalog=cat_ver, n_species=n_species, n_tiles=n_tiles, n_codes=n_codes,
    countries=len(countries), perch_classes=len(perch), perch_codes_in_catalog=len(perch_codes & set(bc_species)),
    catalog_species=len(bc_species), hosted_photo_species=len(hosted_photo), bc_sample_species=len(bc_samples),
    legacy_species=len(leg_ios), imagesets=len(imagesets), bundled_song_species=len(bundled_songs),
    clf={k: len(v) for k, v in clf.items()}, names={k: len(v) for k, v in names.items()},
    legacy_names={k: len(v) for k, v in legacy_names.items()}, legacy_same=all(leg_ios[k]["countries"] == leg_and.get(k, {}).get("countries") for k in leg_ios)), rows=rows),
    open(f"{S}/coverage.json", "w"), indent=1)
print("done", len(rows))
