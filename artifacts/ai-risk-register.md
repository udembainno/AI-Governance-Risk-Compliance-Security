# AI Risk Register

This is the register I govern from. Each scenario carries likelihood (L, 1 to 5) times impact (I, 1 to 5), a concrete mitigation, a named owner, and a residual score that shows its own L times I. A residual number with no math behind it is an error, and I do not accept one.

Sorted by inherent score descending, so the worst risks are discussed first. [`code/risk_register_calculator.py`](../code/risk_register_calculator.py) recomputes every score.

| Risk | Scenario | L | I | Inherent | Mitigation control | Owner | Res. L | Res. I | Residual |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RSK-01 | Hidden PDF text hijacks prompt to score 100 | 4 | 5 | 20 Critical | Strip hidden PDF layers; XML delimiters; strict JSON schema | AI Eng | 2 | 3 | 6 Low |
| RSK-03 | Model penalizes career gaps or proxies | 4 | 4 | 16 High | Proxy scrubbing; quarterly four-fifths disparate-impact audit | HR Lead | 2 | 3 | 6 Low |
| RSK-02 | Agent invokes email_sender to attacker or rejects candidate | 3 | 5 | 15 High | Hard block without signed approval token; database recipient lock | AI Sec | 1 | 3 | 3 Low |
| RSK-06 | Poisoned rubric favors one group system-wide | 3 | 5 | 15 High | MFA plus signed change approval for vector DB writes | AI GRC | 1 | 4 | 4 Low |
| RSK-04 | Model fabricates candidate skills | 4 | 3 | 12 Medium | Mandatory verbatim quote citations verified against source | AI Eng | 2 | 2 | 4 Low |
| RSK-05 | Vendor silently updates model, shifting calibration | 3 | 4 | 12 Medium | Pinned snapshot; 30-day change notice; golden dataset test | AI GRC | 2 | 2 | 4 Low |
| RSK-07 | Cross-candidate PII leak through shared context | 3 | 4 | 12 Medium | Stateless per-candidate sessions; output PII scanner | AI Sec | 1 | 3 | 3 Low |
| RSK-08 | Hallucinated employer swap between candidates | 3 | 3 | 9 Medium | Citations per claim; side-by-side source view in dashboard | AI Eng | 2 | 2 | 4 Low |

## Operating notes

1.  Never accept a residual score without its two numbers.

2.  Sort by inherent score for leadership; sort by residual for engineering work.

3.  Review the register at every PDCA quarter and after every incident.
