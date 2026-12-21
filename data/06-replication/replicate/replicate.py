#!/usr/bin/env python3
"""Re-pull Project 240's public datasets and compare them with the stored copies.

Standard library only. Usage:
    python3 replicate.py                 # run every keyless query
    CENSUS_KEY=... python3 replicate.py  # also run the Census API queries
    python3 replicate.py --offline       # check the stored files against each other (no network)

Exit status 0 = every check that ran matched. Data are revised by the agencies, so a mismatch
in a recent year can be a revision, not an error: read the printed diff.
"""
import csv, json, os, sys, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))  # repository root
UA = {'User-Agent': 'project240-replication/1.0'}
SODA = 'https://data.ny.gov/resource/jshw-gkgu.json?'
FOUR = "industry_code='23' AND wcio_cause_of_injury_code in('25','26','28','75')"
UEF = "carrier_name in('UNINSURED EMPLOYERS FUND TPA','UNINSURED EMPLOYERS FUND')"

def get(url, kind='json'):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        b = r.read().decode('utf-8')
    return json.loads(b) if kind == 'json' else b

def soda(p): return get(SODA + urllib.parse.urlencode(p))
def stored_wcb(col):
    return {r['calendar_year']: int(r[col]) for r in csv.DictReader(open(os.path.join(ROOT, 'data/01-government-data/wcb-claims/wcb-comparison.csv')))}

def yearly(datefield):
    return {'$select': f'date_extract_y({datefield}) as yr, count(*) as n',
            '$where': FOUR + f" AND {datefield} >= '2009-01-01T00:00:00' AND {datefield} < '2025-01-01T00:00:00'",
            '$group': 'yr', '$order': 'yr', '$limit': 5000}

CHECKS = []
def check(fn): CHECKS.append(fn); return fn

@check
def wcb_accident_year():
    live = {r['yr']: int(r['n']) for r in soda(yearly('accident_date'))}
    return compare(live, stored_wcb('wcb_accident_four_codes'), total=28079)

@check
def wcb_assembly_year():
    live = {r['yr']: int(r['n']) for r in soda(yearly('assembly_date'))}
    return compare(live, stored_wcb('wcb_assembly_four_codes'), total=27979)

@check
def wcb_uef_by_industry():
    live = {r.get('industry_code', ''): int(r['n']) for r in soda({'$select': 'industry_code, count(*) as n',
        '$where': "accident_date>='2015-01-01T00:00:00' AND " + UEF, '$group': 'industry_code', '$limit': 5000})}
    st = {r['naics2']: int(r['uef_claims']) for r in csv.DictReader(open(os.path.join(ROOT, 'data/01-government-data/economics-wcb-acs-qcew/wcb-uef-by-industry-2015on.csv'))) if int(r['uef_claims'])}
    return compare(live, st)

@check
def wcb_uef_construction_by_district():
    live = {r['district_name']: int(r['n']) for r in soda({'$select': 'district_name, count(*) as n',
        '$where': "industry_code='23' AND accident_date>='2015-01-01T00:00:00' AND " + UEF, '$group': 'district_name', '$limit': 5000})}
    st = {r['district']: int(r['uef_claims']) for r in csv.DictReader(open(os.path.join(ROOT, 'data/01-government-data/economics-wcb-acs-qcew/wcb-uef-construction-by-district-2015on.csv')))}
    return compare(live, st)

@check
def acs_c24070_ny_2023():
    txt = get('https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-c24070.dat', 'text')
    lines = txt.splitlines(); h = lines[0].split('|')
    row = next(l for l in lines if l.startswith('0400000US36|')).split('|')
    cols = ['E003', 'E017', 'E031', 'E045', 'E059', 'E073']
    live = {c: int(row[h.index('C24070_' + c)]) for c in cols}
    st = dict(zip(cols, json.load(open(os.path.join(ROOT, 'data/01-government-data/economics-wcb-acs-qcew/acs.json')))['2023']['0400000US36']))
    return compare(live, st)

@check
def lab240_text():
    html = get('https://www.nysenate.gov/legislation/laws/LAB/240', 'text')
    cur = json.load(open(os.path.join(ROOT, 'data/03-legal-history/statute-versions/statutory-versions.json')))['versions'][-1]
    norm = lambda s: ' '.join(s.replace('\u2019', "'").split())
    ok = norm(cur['text'])[:300] in norm(html)
    return ok, 'stored text found in live page' if ok else 'stored text NOT found in live page text'

def compare(live, stored, total=None):
    diffs = {k: (live.get(k), stored.get(k)) for k in set(live) | set(stored) if str(live.get(k)) != str(stored.get(k))}
    msg = 'all rows match' if not diffs else f'differences (live, stored): {diffs}'
    if total is not None:
        t = sum(v for k, v in live.items() if '2009' <= k <= '2024'); msg += f'; live total 2009-2024 = {t:,} (published {total:,})'
    return not diffs, msg

def offline():
    st_a, st_b = stored_wcb('wcb_accident_four_codes'), stored_wcb('wcb_assembly_four_codes')
    ok = sum(st_a.values()) == 28079 and sum(st_b.values()) == 27979
    print(('PASS' if ok else 'FAIL'), 'stored WCB totals', sum(st_a.values()), sum(st_b.values()))
    return ok

if __name__ == '__main__':
    if '--offline' in sys.argv: sys.exit(0 if offline() else 1)
    bad = 0
    for fn in CHECKS:
        try: ok, msg = fn()
        except Exception as e: ok, msg = False, f'could not run: {e}'
        bad += not ok; print(('PASS ' if ok else 'FAIL ') + fn.__name__ + ': ' + msg)
    if os.environ.get('CENSUS_KEY'):
        k = os.environ['CENSUS_KEY']
        for g in ('B24010', 'B24010I'):
            r = get(f'https://api.census.gov/data/2023/acs/acs1?get=group({g})&for=place:51000&in=state:36&key={k}')
            print('RAN  acs', g, 'NYC: columns', len(r[0]), '(compare with the values in the README table)')
    sys.exit(1 if bad else 0)
