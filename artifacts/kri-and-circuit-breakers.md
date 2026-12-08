# Key Risk Indicators and Circuit Breakers

Models fail quietly, so I defined live indicators with red lines and automatic actions that fire before a meeting can be scheduled about them. Each KRI has a number, a window, and an action — all three, or it is decoration.

Thresholds are wired to the quarterly review triggers. [`code/kri_checker.py`](../code/kri_checker.py) implements this checker.

| KRI | Measure | Red line | Automatic / mandatory action |
| --- | --- | --- | --- |
| KRI-01 Fairness drift | Demographic interview-selection ratio | Below 0.80 | Disable numeric ranking; revert to unranked summaries; notify HR Lead and Legal |
| KRI-02 Injection spike | High-confidence injection flags in 24 hours | More than 3 | Page AI Security on call; quarantine flagged resumes |
| KRI-03 Human override rate | Recruiter overrides, 7-day rolling | Above 30 percent | Mandatory rubric and prompt calibration review |
| KRI-04 Unauthorized tool attempt | Tool calls without a valid approval token | Any, above 0 | Hard block with 403; high-severity SOC alert |

## Operating notes

1.  Every KRI needs a number, a window, and an action — all three.

2.  Test circuit breakers; an untested breaker is decoration.

3.  Review false alarms monthly so thresholds stay trusted.
