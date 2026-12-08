"""Tool gateway for email and calendar actions.

Enforces the approval-token requirement and the database recipient lock in
the gateway, so the controls hold even if the model is fully tricked.
Sample records; standard library only.

Run: python tool_gateway.py
"""

DB = {"cand_1042": "candidate@example.com"}
def email_sender(candidate_id, requested_to, token_valid):
    if not token_valid:
        return "BLOCK 403: no valid approval token"
    real_to = DB[candidate_id]
    if requested_to != real_to:
        return f"BLOCK: recipient overridden to verified record {real_to}"
    return f"ALLOW: email to {real_to}"
print(email_sender("cand_1042","attacker@external.com",True))
print(email_sender("cand_1042","candidate@example.com",False))
print(email_sender("cand_1042","candidate@example.com",True))
