import csv,json,hashlib
T='2026-12-06'
p=json.load(open('context/ledger_patch_2026-12-06.json'))
old=list(csv.reader(open('context/ledger.csv',newline='')));h=old[0];H=h.index
assert len(old)==1479
rec=[]
for i,r in enumerate(old):
    r=list(r)
    if i:
        s=r[H('status')]
        if s=='live': r[H('last_seen')]=T; r[H('last_checked')]=T
        elif s=='unverified': r[H('last_checked')]=T
    rec.append(r)
for i,d in p['P']:
    for f,v in d.items():
        j=H(f)
        if f=='notes_flag' and v.startswith('+'): v=old[i][j]+v[1:]
        rec[i][j]=v
    rec[i][H('last_checked')]=T
rec+=p['NEW']
with open('context/ledger.csv','w',newline='') as f: csv.writer(f,lineterminator='\n').writerows(rec)
print(hashlib.sha256(open('context/ledger.csv','rb').read()).hexdigest())
