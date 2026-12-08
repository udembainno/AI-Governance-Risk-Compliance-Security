"""Risk register calculator.

Multiplies likelihood by impact for inherent and residual risk, so every
score in the register shows its math. Sample register rows; standard
library only.

Run: python risk_register_calculator.py
"""

risks = [
    ("RSK-01", 4, 5, 2, 3),
    ("RSK-02", 3, 5, 1, 3),
    ("RSK-03", 4, 4, 2, 3),
    ("RSK-04", 4, 3, 2, 2),
    ("RSK-05", 3, 4, 2, 2),
]
for rid, l, i, rl, ri in risks:
    print(rid, "inherent:", l*i, "residual:", rl*ri)
