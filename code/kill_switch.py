"""Kill switch.

A feature flag freezes privileged agent tools during an incident while
read-only summaries keep working. Standard library only.

Run: python kill_switch.py
"""

FLAGS = {"ENABLE_AGENT_TOOLS": True}
def summarize(text):
    return "Summary: " + text[:40]
def send_email():
    if not FLAGS["ENABLE_AGENT_TOOLS"]:
        return "BLOCKED: tools frozen by kill switch"
    return "sent"
print("before incident:", send_email())
FLAGS["ENABLE_AGENT_TOOLS"] = False
print("after kill switch:", send_email())
print("summaries still work:", summarize("Candidate with Python and SQL experience"))
