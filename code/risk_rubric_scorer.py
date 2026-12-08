"""Risk rubric scorer.

Turns the four 1-to-4 dimension scores (impact, autonomy, data sensitivity,
reversibility) into a total and a risk tier. Sample systems; standard
library only.

Run: python risk_rubric_scorer.py
"""

def score(name, impact, autonomy, data, reversibility):
    total = impact + autonomy + data + reversibility
    tier = 1 if total<=6 else 2 if total<=10 else 3 if total<=13 else 4
    print(name, "total:", total, "Tier:", tier)
    return total, tier
score("TalentPulse AI", 4, 3, 3, 3)
score("Meeting Summarizer", 1, 1, 2, 1)
score("Payment Agent", 4, 4, 4, 4)
