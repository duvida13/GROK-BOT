import csv,json,hashlib
T='2026-12-07'
p=json.load(open('context/ledger_patch_2026-12-07.json'))
old=list(csv.reader(open('context/ledger.csv',newline='')));h=old[0];H=h.index
assert len(old)==1490
idx={r[0]:i for i,r in enumerate(old)}
rec=[list(r) for r in old]
for i,r in enumerate(rec):
    if i:
        s=r[H('status')]
        if s=='live': r[H('last_seen')]=T; r[H('last_checked')]=T
        elif s=='unverified': r[H('last_checked')]=T
for k,d in p['P'].items():
    i=idx[k]
    for f,v in d.items():
        j=H(f)
        if f=='times_listed' and v.startswith('+'): v=str(int(old[i][j] or 0)+int(v[1:]))
        if f=='notes_flag' and v.startswith('+'): v=old[i][j]+v[1:]
        rec[i][j]=v
    rec[i][H('last_checked')]=T
rec+=p['NEW']
with open('context/ledger.csv','w',newline='') as f: csv.writer(f,lineterminator='\n').writerows(rec)
import collections
print(len(rec),collections.Counter(r[H('status')] for r in rec[1:]))
print(hashlib.sha256(open('context/ledger.csv','rb').read()).hexdigest())
