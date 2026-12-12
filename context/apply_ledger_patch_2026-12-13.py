import csv,json,collections
p=json.load(open('context/ledger_patch_2026-12-13.json'));T=p['T']
old=list(csv.reader(open('context/ledger.csv',newline='')));h=old[0];H=h.index
assert len(old)==1555,len(old)
idx={r[0]:i for i,r in enumerate(old)};rec=[list(r) for r in old]
for r in rec[1:]:
    s=r[H('status')]
    if s=='live': r[H('last_seen')]=T;r[H('last_checked')]=T
    elif s=='unverified': r[H('last_checked')]=T
for k,s,why in p['flips']:
    r=rec[idx[k]];r[H('status')]=s;r[H('notes_flag')]+='; '+T+' ->'+s+' ('+why+')';r[H('last_checked')]=T
for k in p['listed']:
    r=rec[idx[k]];r[H('last_listed')]=T;r[H('times_listed')]=str(int(r[H('times_listed')] or 0)+1)
for key,co,ti,ct,dl,notes,l,st in p['NEW']:
    rec.append([key,co,ti,ct,T,T,T if l else '',str(l),st,T,dl,notes,T,'200','','muehlhan' if 'muehlhan' in key else ''])
with open('context/ledger.csv','w',newline='') as f: csv.writer(f,lineterminator='\n').writerows(rec)
print(len(rec),collections.Counter(r[H('status')] for r in rec[1:]))
