"""System card generator.

Builds a readable system card from structured fields so documentation stays
consistent across reviews. Standard library only.

Run: python system_card_generator.py
"""

card = {
 "name":"TalentPulse AI v1.2","use":"Summarize resumes against approved rubrics for recruiter review",
 "banned":"Automated rejection; personality inference; compensation decisions",
 "model":"gpt-4o-2024-11-20 (pinned, Zero Data Retention)",
 "fairness":"acceptance target: selection ratio at or above 0.80","grounding":"acceptance target: 98.5% citation accuracy",
 "limit":"Multi-column graphic resumes may extract poorly"}
for k,v in card.items():
    print(f"{k.upper()}: {v}")
