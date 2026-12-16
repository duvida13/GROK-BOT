"""Apply the 2026-12-17 ledger patch (split parts) to context/ledger.csv (run from repo root).
Reads context/ledger_patch_2026-12-17_changed_{1,2,3}.json and context/ledger_patch_2026-12-17_new.json.
Base ledger must be blob fedab509 (1,632 rows). Result must be blob 4972a6bd (1,661 rows, 460,702 bytes)."""
import csv, json, collections, hashlib
T = '2026-12-17'
BASE_BLOB = 'fedab5090a362a8e8cf51efa5c7b1363779de56c'
BASE_ROWS = 1632
TARGET_BLOB = '4972a6bd04c1d555b48516a0024293b394b5a27e'
FIELDS = ['key', 'company', 'title', 'country', 'first_seen', 'last_seen', 'last_listed', 'times_listed', 'status', 'last_page_date', 'deadline', 'notes_flag', 'last_checked', 'last_http', 'posting_id', 'source']
changed = []
for i in (1, 2, 3):
    changed += json.load(open(f'context/ledger_patch_2026-12-17_changed_{i}.json', encoding='utf-8'))
new = json.load(open('context/ledger_patch_2026-12-17_new.json', encoding='utf-8'))
assert len(changed) == 60 and len(new) == 29, (len(changed), len(new))
raw = open('context/ledger.csv', 'rb').read()
blob = hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()
assert blob == BASE_BLOB, ('base ledger differs', blob)
rows = list(csv.DictReader(open('context/ledger.csv', newline='', encoding='utf-8')))
assert len(rows) == BASE_ROWS, len(rows)
c = collections.Counter(); idx = {}
for r in rows:
    c[r['key']] += 1; idx[(r['key'], c[r['key']])] = r
for r in rows:
    if r['status'] in ('live', 'unverified', 'expired-deadline'):
        r['last_checked'] = T
    if r['status'] == 'live':
        r['last_seen'] = T
for k, occ, d in changed:
    idx[(k, occ)].update(d)
for vals in new:
    rows.append(dict(zip(FIELDS, vals)))
with open('context/ledger.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator='\n'); w.writeheader(); w.writerows(rows)
out = open('context/ledger.csv', 'rb').read()
ob = hashlib.sha1(b'blob %d\0' % len(out) + out).hexdigest()
print(len(rows), len(out), ob, 'OK' if ob == TARGET_BLOB else 'MISMATCH expected ' + TARGET_BLOB)
