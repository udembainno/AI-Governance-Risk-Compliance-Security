"""Retention calculator.

Calculates delete-by dates for resumes, audit logs, and erasure requests so
candidate data is not kept indefinitely. Standard library only.

Run: python retention_calculator.py
"""

from datetime import date, timedelta
received = date(2026, 12, 7)
print("resume delete by (90 days):", received + timedelta(days=90))
print("log keep until (12 months, approx 365 days):", received + timedelta(days=365))
print("candidate erasure deadline (30 days):", received + timedelta(days=30))
