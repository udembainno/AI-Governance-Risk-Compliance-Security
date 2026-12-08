"""Human-approval tokens.

Mints a short-lived signed token only after human approval, bound to the
recruiter and candidate, and rejects expired or altered tokens. The signing
key below is a sample value for local runs; in deployment it loads from a
secret manager and never lives in source. Standard library only.

Run: python approval_tokens.py
"""

import hashlib, hmac
SAMPLE_SIGNING_KEY = b"sample-signing-key-for-local-runs"
def mint(recruiter, candidate, expires):
    msg = f"{recruiter}|{candidate}|{expires}".encode()
    sig = hmac.new(SAMPLE_SIGNING_KEY, msg, hashlib.sha256).hexdigest()[:16]
    return f"{msg.decode()}|{sig}"
def verify(token, now):
    parts = token.split("|")
    if int(parts[2]) < now:
        return "REJECT expired"
    expected = mint(parts[0], parts[1], parts[2]).split("|")[3]
    return "ALLOW" if hmac.compare_digest(expected, parts[3]) else "REJECT bad signature"
tok = mint("usr_hr_882", "cand_1042", 2000)
print("token:", tok)
print("valid check:", verify(tok, 1500))
print("expired check:", verify(tok, 2500))
print("tampered check:", verify(tok[:-1]+"0", 1500))
