import sys,json,random; import os; sys.path.insert(0, os.environ.get('UC_CLIENT', '.')); from uc import call  # needs your own UniCourt API client module 'uc' (not included)
LL='(SourceCaseData:(sourceCaseType:"LABOR LAW" AND sourceCaseType:"TORTS"))'
A='(SourceCaseData:(sourceCaseType:"LABOR LAW" AND sourceCaseType:"TORTS" AND sourceCourt:"COUNTY")) AND (Court:(courtSystemId:"COSYGzMRVkZDPLotfw"))'
random.seed(5)
for y in [int(a) for a in sys.argv[1].split(',')]:
    yq=f'filedDate:[{y}-01-01T00:00:00 TO {y}-12-31T23:59:59]'
    d=call('/caseSearch',{'q':f'{A} AND {yq}'}); tp=d['totalPages']
    recs=[]
    for p in sorted(random.sample(range(1,tp+1),4)): recs+=call('/caseSearch',{'q':f'{A} AND {yq}','pageNumber':p}).get('caseSearchResultArray',[])
    dup=0; other=0
    for i in range(0,len(recs),10):
        b=recs[i:i+10]; q='(SourceCaseData:(sourceCourt:"COUNTY")) AND ('+' OR '.join(f'caseNumber:"{r["caseNumber"]}"' for r in b)+')'
        h=call('/caseSearch',{'q':q}); hits=h.get('caseSearchResultArray',[])
        for p in range(2,h.get('totalPages',1)+1): hits+=call('/caseSearch',{'q':q,'pageNumber':p}).get('caseSearchResultArray',[])
        for r in b:
            tw=[x['caseId'] for x in hits if x['caseNumber']==r['caseNumber'] and x['court']['courtId']==r['court']['courtId'] and x['caseId']!=r['caseId']]
            dup+=bool(tw)
    print(y,len(recs),'nyscef records with a second nyscef copy:',dup,flush=True)
