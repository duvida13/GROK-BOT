import csv,json,collections
p=json.load(open('context/ledger_patch_2026-12-15.json'));T=p['T']
rows=list(csv.DictReader(open('context/ledger.csv',newline='')))
assert len(rows)+1==p['base_lines'],len(rows)
fields=list(rows[0].keys());idx={r['key']:r for r in rows}
for r in rows:
    if r['status']=='live': r['last_seen']=r['last_checked']=T
    elif r['status'] in('unverified','expired-deadline'): r['last_checked']=T
for k,s,why in p['flips']:
    r=idx[k];r['notes_flag']=(r['notes_flag']+'; ' if r['notes_flag'] else '')+f"{T} {r['status']}->{s} ({why})";r['status']=s;r['last_checked']=T
for k,d in p['deadlines'].items(): idx[k]['deadline']=d
for k in p['listed']:
    r=idx[k];r['last_listed']=T;r['times_listed']=str(int(r['times_listed'] or 0)+1)
for vals in p['NEW']: rows.append(dict(zip(fields,vals)))
with open('context/ledger.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
print(len(rows),collections.Counter(r['status'] for r in rows))
