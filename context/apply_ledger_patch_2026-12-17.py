"""Apply the 2026-12-17 ledger patch to context/ledger.csv (run from repo root).
Result must equal git blob 4972a6bd04c1d555b48516a0024293b394b5a27e (1661 rows, 460702 bytes)."""
import csv, json, collections, hashlib, sys
p = json.load(open('context/ledger_patch_2026-12-17.json', encoding='utf-8'))
T = p['T']
raw = open('context/ledger.csv', 'rb').read()
blob = hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()
assert blob == p['base_blob'], ('base ledger differs', blob)
rows = list(csv.DictReader(open('context/ledger.csv', newline='', encoding='utf-8')))
assert len(rows) == p['base_rows'], len(rows)
fields = p['fields']
c = collections.Counter(); idx = {}
for r in rows:
    c[r['key']] += 1; idx[(r['key'], c[r['key']])] = r
for r in rows:
    if r['status'] in ('live', 'unverified', 'expired-deadline'):
        r['last_checked'] = T
    if r['status'] == 'live':
        r['last_seen'] = T
for k, occ, d in p['changed']:
    idx[(k, occ)].update(d)
for vals in p['new']:
    rows.append(dict(zip(fields, vals)))
with open('context/ledger.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n'); w.writeheader(); w.writerows(rows)
out = open('context/ledger.csv', 'rb').read()
ob = hashlib.sha1(b'blob %d\0' % len(out) + out).hexdigest()
print(len(rows), len(out), ob, 'OK' if ob == p['target_blob'] else 'MISMATCH expected ' + p['target_blob'])
