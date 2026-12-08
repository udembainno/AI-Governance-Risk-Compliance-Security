"""KRI checker.

Checks live indicator values against red-line thresholds and prints the
circuit-breaker action for each. Sample readings; standard library only.

Run: python kri_checker.py
"""

kris = {"fairness_ratio": 0.94, "injections_today": 2, "override_rate": 0.18, "unauthorized_tools": 0}
print("KRI-01 fairness:", "BREACH" if kris["fairness_ratio"]<0.80 else "OK")
print("KRI-02 injections:", "PAGE SECURITY" if kris["injections_today"]>3 else "OK")
print("KRI-03 overrides:", "REVIEW" if kris["override_rate"]>0.30 else "OK")
print("KRI-04 tool attempts:", "ALERT" if kris["unauthorized_tools"]>0 else "OK")
