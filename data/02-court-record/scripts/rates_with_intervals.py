import csv,math,collections,json,sys
R=list(csv.DictReader(open(str(__import__('pathlib').Path(__file__).resolve().parent.parent/'data')+'/ad-240-mechanism-dept-period.csv')))
for r in R: r['n']=int(r['n'])
def wilson(k,n,z=1.96):
    if n==0: return (None,None)
    p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (round(100*(c-h),1),round(100*(c+h),1))
def agg(key,filt=lambda r:True):
    t=collections.defaultdict(lambda:collections.Counter())
    for r in R:
        if filt(r): t[key(r)][r['action']]+=r['n'];t[key(r)]['_all']+=r['n'];t[key(r)]['o_'+r['outcome240']]+=r['n']
    return t
out=[]
# reversal by dept x period
t=agg(lambda r:(r['court'],r['period']),lambda r:r['court']!='AD-unknown' and r['period']!='unknown')
for k in sorted(t):
    c=t[k];n=c['_all'];rv=c['reversed'];lo,hi=wilson(rv,n)
    out.append(['reversal','department x period',k[0],k[1],n,rv,round(100*rv/n,1),lo,hi])
t=agg(lambda r:(r['court'],'all'),lambda r:r['court']!='AD-unknown')
for k in sorted(t):
    c=t[k];n=c['_all'];rv=c['reversed'];lo,hi=wilson(rv,n);out.append(['reversal','department','%s'%k[0],'all years',n,rv,round(100*rv/n,1),lo,hi])
t=agg(lambda r:('all',r['period']),lambda r:r['period']!='unknown')
for k in sorted(t):
    c=t[k];n=c['_all'];rv=c['reversed'];lo,hi=wilson(rv,n);out.append(['reversal','period','all departments',k[1],n,rv,round(100*rv/n,1),lo,hi])
# outcomes by mechanism
def outc(label,key,filt=lambda r:True):
    t=agg(key,filt)
    for k in sorted(t):
        c=t[k];cl=c['o_L']+c['o_D']+c['o_F']
        if cl==0: continue
        for o in 'LDF':
            lo,hi=wilson(c['o_'+o],cl);out.append(['outcome '+o,label,k[0],k[1],cl,c['o_'+o],round(100*c['o_'+o]/cl,1),lo,hi])
outc('mechanism',lambda r:(r['mechanism'],'all years'))
outc('mechanism x period',lambda r:(r['mechanism'],r['period']),lambda r:r['period']!='unknown')
outc('mechanism x department',lambda r:(r['mechanism'],r['court']),lambda r:r['court']!='AD-unknown')
# reversal by mechanism
t=agg(lambda r:(r['mechanism'],'all years'))
for k in sorted(t):
    c=t[k];n=c['_all'];rv=c['reversed'];lo,hi=wilson(rv,n);out.append(['reversal','mechanism',k[0],k[1],n,rv,round(100*rv/n,1),lo,hi])
w=csv.writer(open(str(__import__('pathlib').Path(__file__).resolve().parent.parent/'data')+'/ad-240-reversal-and-mechanism-rates.csv','w',newline=''))
w.writerow(['measure','breakdown','group','subgroup','denominator','count','pct','ci95_low','ci95_high']);w.writerows(out)
for r in out: print(*r,sep='\t')
