# Unified Control Crosswalk

I map each internal control once to every framework it satisfies, so the team builds once and proves many times. Auditors for different standards ask for the same controls in different vocabularies; the crosswalk names a proof artifact an auditor can hold for each control.

ISO/IEC 42001 clause numbers are my mapping and are flagged for verification against the licensed standard before external audit use; I flag any framework citation I have not verified against the source text rather than presenting it as certain.

| Control | What we actually do | NIST AI RMF | EU AI Act | ISO/IEC 42001 | Proof artifact |
| --- | --- | --- | --- | --- | --- |
| CTL-01 | Pre-inference PII and proxy stripping | MAP 2.3 / MEASURE 2.11 | Article 10 | Clause 8.5 (unverified) | Scrubber code and results ([`code/pii_proxy_scrubber.py`](../code/pii_proxy_scrubber.py)) |
| CTL-02 | Signed approval token required before any tool runs | MANAGE 2.2 | Articles 14, 26(2) | Clause 8.7 (unverified) | Gateway policy and signed approval logs ([`code/tool_gateway.py`](../code/tool_gateway.py)) |
| CTL-03 | Hash-chained logs in WORM storage, 12 months | GOVERN 1.5 / MANAGE 4.1 | Articles 12, 26(6) | Clause 7.5 (unverified) | Log export and chain verification ([`code/hash_chained_audit_log.py`](../code/hash_chained_audit_log.py)) |
| CTL-04 | Quarterly disparate-impact and red-team evaluation | MEASURE 2.5 / 2.6 | Articles 9, 15 | Clauses 9.1 / 9.2 (unverified) | Quarterly audit and [red-team report](red-team-suite.md) |
| CTL-05 | Pinned model snapshot with golden dataset re-test | MEASURE 2.7 / MANAGE 2.3 | Article 15 | Clause 8.6 (unverified) | Vendor assessment and golden-set results |
| CTL-06 | Kill switch freezing tools, tested quarterly | MANAGE 4.1 | Article 14 | Clause 8.7 (unverified) | Kill-switch test log ([`code/kill_switch.py`](../code/kill_switch.py)) |

## Operating notes

1.  Map the control once, at design time.

2.  Name a proof artifact an auditor can hold, not a process description.

3.  Flag any framework citation you have not verified against the source text.
