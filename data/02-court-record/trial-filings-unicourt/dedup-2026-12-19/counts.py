import sys,json; import os; sys.path.insert(0, os.environ.get('UC_CLIENT', '.')); from uc import call  # needs your own UniCourt API client module 'uc' (not included)
C=json.load(open('./courts.json'))
SYS='(Court:(courtSystemId:"COSYGzMRVkZDPLotfw"))'
NYC='(Court:('+' OR '.join(f'courtId:"{v}"' for v in C.values())+'))'
LLb='sourceCaseType:"LABOR LAW" AND sourceCaseType:"TORTS"'
def yr(y): return f'filedDate:[{y}-01-01T00:00:00 TO {y}-12-31T23:59:59]'
def n(q):
    d=call('/caseSearch',{'q':q}); return d.get('totalCount',d)
out={}
for y in range(2012,2027):
    r={}
    for reg,cf in [('state',SYS),('nyc',NYC)]:
        r[reg+'_nyscef']=n(f'(SourceCaseData:({LLb} AND sourceCourt:"COUNTY")) AND {cf} AND {yr(y)}')
        r[reg+'_ecourts']=n(f'(SourceCaseData:({LLb})) AND NOT (SourceCaseData:(sourceCourt:"COUNTY")) AND {cf} AND {yr(y)}')
    out[y]=r; print(y,r,flush=True)
json.dump(out,open('./counts.json','w'),indent=1)
