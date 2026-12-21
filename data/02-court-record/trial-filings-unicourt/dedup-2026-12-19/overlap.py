import sys,json,random; import os; sys.path.insert(0, os.environ.get('UC_CLIENT', '.')); from uc import call  # needs your own UniCourt API client module 'uc' (not included)
C=json.load(open('./courts.json'))
NYC='(Court:('+' OR '.join(f'courtId:"{v}"' for v in C.values())+'))'
LL='(SourceCaseData:(sourceCaseType:"LABOR LAW" AND sourceCaseType:"TORTS"))'
EC=LL+' AND NOT (SourceCaseData:(sourceCourt:"COUNTY")) AND '+NYC
def yr(y): return f'filedDate:[{y}-01-01T00:00:00 TO {y}-12-31T23:59:59]'
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
res=json.load(open('./overlap.json')) if len(sys.argv)>3 else {}
for y in [int(a) for a in sys.argv[1].split(',')]:
    d=call('/caseSearch',{'q':f'{EC} AND {yr(y)}'}); tp=d['totalPages']
    pages=sorted(random.sample(range(1,tp+1),min(5,tp)))
    recs=[]
    for p in pages: recs+=(d if p==1 else call('/caseSearch',{'q':f'{EC} AND {yr(y)}','pageNumber':p})).get('caseSearchResultArray',[])
    det=[]
    for i in range(0,len(recs),10):
        b=recs[i:i+10]
        q=LL+' AND ('+' OR '.join(f'caseNumber:"{r["caseNumber"]}"' for r in b)+')'
        h=call('/caseSearch',{'q':q}); (print('ERR',h.get('details')) if 'HTTP' in h else None); hits=h.get('caseSearchResultArray',[])
        for p in range(2,h.get('totalPages',1)+1): hits+=call('/caseSearch',{'q':q,'pageNumber':p}).get('caseSearchResultArray',[])
        for r in b:
            tw=[x['caseId'] for x in hits if x['caseNumber']==r['caseNumber'] and x['court']['courtId']==r['court']['courtId'] and x['caseId']!=r['caseId']]
            det.append({'id':r['caseId'],'num':r['caseNumber'],'filed':r['filedDate'][:10],'twins':tw})
    ny=sum(any(t.startswith('CASEgg') for t in x['twins']) for x in det)
    ec=sum(any(not t.startswith('CASEgg') for t in x['twins']) for x in det)
    res[str(y)]={'sampled':len(det),'with_nyscef_twin':ny,'with_other_ecourts_twin':ec,'detail':det}
    print(y,len(det),'nyscef twin',ny,'ecourts twin',ec,flush=True)
    json.dump(res,open('./overlap.json','w'),indent=1)
