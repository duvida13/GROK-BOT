"""Apply the 2026-12-18 ledger patch to context/ledger.csv (run from repo root).
Reads context/ledger_patch_2026-12-18_changed_{1,2}.json and context/ledger_patch_2026-12-18_new.json.
Base ledger must be blob 4972a6bd (1,661 rows, state after 2026-12-17).
Result must be blob 249bbed2 (1,683 rows, 474,063 bytes)."""
import csv, json, collections, hashlib
T = '2026-12-18'
BASE_BLOB = '4972a6bd04c1d555b48516a0024293b394b5a27e'
BASE_ROWS = 1661
TARGET_BLOB = '249bbed2efeef8f1280027cd197adc2a8c9976d9'
FIELDS = ['key', 'company', 'title', 'country', 'first_seen', 'last_seen', 'last_listed', 'times_listed', 'status', 'last_page_date', 'deadline', 'notes_flag', 'last_checked', 'last_http', 'posting_id', 'source']
changed = []
for i in (1, 2):
    changed += json.load(open(f'context/ledger_patch_2026-12-18_changed_{i}.json', encoding='utf-8'))
new = json.load(open('context/ledger_patch_2026-12-18_new.json', encoding='utf-8'))
assert len(changed) == 93 and len(new) == 22, (len(changed), len(new))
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
