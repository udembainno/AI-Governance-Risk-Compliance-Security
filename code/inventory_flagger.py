"""Inventory flagger.

Flags shadow AI and high-risk systems in the asset inventory so a reviewer
sees what to block first. Sample register data; standard library only.

Run: python inventory_flagger.py
"""

import csv, io
data = """id,name,status,tier
AI-001,TalentPulse,Conditional Production,3
AI-002,AutoNote,Shadow AI - Blocked,2
AI-003,LogParser,Shadow AI - Key Revoked,2"""
rows = list(csv.DictReader(io.StringIO(data)))
for r in rows:
    flag = "REVIEW" if "Shadow" in r["status"] or int(r["tier"])>=3 else "OK"
    print(r["id"], r["name"], "->", flag)
print("total systems:", len(rows))
