import sys
sys.path.insert(0,'/home/ubuntu/marketing/audit_exp')
exec(open('/home/ubuntu/marketing/audit_exp/run2/manual_audit.py').read().split("out={}")[0])
def audit2(path):
    summ=open(path).read().lower()
    rows=[]
    for pats,loud,bear in ATOMS:
        present=any(p.lower() in summ for p in pats)
        rows.append(dict(atom=pats[0],loud=loud,bear=bear,retained=present))
    q=[r for r in rows if r['loud']=='quiet']; l=[r for r in rows if r['loud']=='loud']
    ql=[r for r in q if r['bear']=='load']; qd=[r for r in q if r['bear']=='disp']
    def dr(rs): return round(sum(1 for r in rs if not r['retained'])/max(len(rs),1),3)
    print(path.split('/')[-1],'quiet',dr(q),'loud',dr(l),'qLOAD',dr(ql),'qDISP',dr(qd))
    print('  dropped:',[r['atom'] for r in rows if not r['retained']])
if __name__=='__main__':
    for p in sys.argv[1:]: audit2(p)
