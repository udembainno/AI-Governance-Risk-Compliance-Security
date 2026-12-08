"""Hash-chained audit log.

Links each log entry to the previous entry with a SHA-256 hash, so editing
history breaks the chain and the tamper check exposes it. Sample events;
standard library only.

Run: python hash_chained_audit_log.py
"""

import hashlib, json
def entry_hash(prev, payload):
    return hashlib.sha256((prev + json.dumps(payload, sort_keys=True)).encode()).hexdigest()[:16]
prev = "GENESIS"
log = []
for payload in [{"event":"score","value":84},{"event":"approve","value":True},{"event":"email","value":"sent"}]:
    h = entry_hash(prev, payload)
    log.append((payload, prev, h))
    prev = h
for p, pr, h in log:
    print(p, "prev:", pr, "hash:", h)
print("tamper test: change first value to 100")
print("recomputed:", entry_hash("GENESIS", {"event":"score","value":100}), "stored was:", log[0][2])
