# Standards Alignment

I built TalentPulse AI against four reference points at once — NIST AI RMF for risk methodology, ISO/IEC 42001 for the management system, the EU AI Act for legal duties, and the OWASP LLM Top 10 2026 for the threat taxonomy — and mapped each internal control once in the [control crosswalk](../artifacts/control-crosswalk.md) so the same evidence serves every framework. This document summarizes how the pieces line up. Where a citation is my mapping rather than verified source text, I flag it; I do not present unverified references as certain.

## NIST AI Risk Management Framework

| Function | How I operationalized it |
|---|---|
| **Govern** | [Asset inventory](../artifacts/ai-asset-inventory-and-shadow-ai-register.md), [RACI matrix](../artifacts/lifecycle-raci-matrix.md) with exactly one Accountable per gate, [acceptable-use policy](../artifacts/ai-acceptable-use-policy.md), risk-tier thresholds that decide how much review a system gets. |
| **Map** | Intended and prohibited uses in the [system card](../artifacts/system-card.md), affected populations and harm scenarios in the [risk register](../artifacts/ai-risk-register.md), vendor and data context recorded before build. |
| **Measure** | Acceptance thresholds for fairness, grounding, and security in the system card; the [red-team suite](../artifacts/red-team-suite.md); quarterly disparate-impact evaluation (CTL-04). |
| **Manage** | Runtime guardrails and the approval-token gateway, [KRIs with circuit breakers](../artifacts/kri-and-circuit-breakers.md), the kill switch, and the [incident playbook](../artifacts/incident-response-playbook.md). |

## ISO/IEC 42001

I run the AI management system as a Plan-Do-Check-Act loop on a quarterly cycle: plan risk goals and thresholds, operate the controls, check with fairness audits, red-team results, and KRI review, then act on gaps before the next quarter. Emergency triggers — a KRI breach, a serious incident, a forced vendor migration — break the cycle and force immediate review. Clause numbers cited in the crosswalk (8.5, 8.7, 7.5, 9.1/9.2) are my mapping and are flagged for verification against the licensed standard before external audit use.

## EU AI Act

Recruitment and candidate-evaluation AI falls under **Annex III, point 4**, which classifies it as high-risk. The duties I designed against, and where each lands in this repository:

- **Risk management system (Article 9)** — the [risk register](../artifacts/ai-risk-register.md) and quarterly evaluation cycle (CTL-04).
- **Data governance (Article 10)** — pre-inference identifier and proxy stripping (CTL-01, [`code/pii_proxy_scrubber.py`](../code/pii_proxy_scrubber.py)).
- **Record-keeping (Articles 12, 26(6))** — hash-chained logs retained 12 months, beyond the six-month floor (CTL-03, [`code/hash_chained_audit_log.py`](../code/hash_chained_audit_log.py)).
- **Human oversight (Articles 14, 26(2))** — evidence-first review, no bulk approval, single-use approval tokens (CTL-02, [`code/approval_tokens.py`](../code/approval_tokens.py)).
- **Accuracy, robustness, cybersecurity (Article 15)** — pinned model snapshot with golden-set gate (CTL-05), guardrail pipeline, red-team suite.
- **Transparency to affected people (Article 26(11))** — candidates are informed that AI assists in summarizing applications and that humans make hiring decisions.
- **Serious-incident reporting (Article 73)** — built into the [incident playbook](../artifacts/incident-response-playbook.md) recovery and notification step, executed as Legal directs.

Timing matters as much as content: Regulation (EU) 2026/1744 deferred Annex III application to **2 December 2027** without changing the Article 26 wording. I track application dates and confirm them with Legal rather than assuming duties are already enforceable — and I build to the standard now regardless, because retrofitting oversight and logging is far harder than designing them in. Provider duties (technical documentation, conformity) and deployer duties (oversight, monitoring, informing people) are assigned separately in the RACI so neither side is assumed.

Privacy and employment law run in parallel: data minimization and proxy removal, erasure that purges database rows and vector embeddings within 30 days, no fully automated rejection, and demographic pass-through logging for disparate-impact audits. [`code/retention_calculator.py`](../code/retention_calculator.py) computes the delete-by dates those duties require.

## OWASP Top 10 for LLM Applications 2026

I cite the edition year every time, because category numbers changed between 2025 and 2026 — excessive agency moved from LLM06 to LLM03, and system prompt leakage was retired into the wider hidden context exposure category.

| 2026 category | Where it lands in this repository |
|---|---|
| LLM01 Prompt Injection | THR-01; RT-01, RT-02, RT-03, RT-11; [`code/injection_detector.py`](../code/injection_detector.py) |
| LLM02 Sensitive Information Disclosure | THR-03; RT-05; output scanning in [`code/guardrail_pipeline.py`](../code/guardrail_pipeline.py) |
| LLM03 Excessive Agency | THR-02; RT-06, RT-07; [`code/tool_gateway.py`](../code/tool_gateway.py), [`code/approval_tokens.py`](../code/approval_tokens.py) |
| LLM04 Supply Chain | THR-05; CTL-05 pinned snapshot and golden-set gate |
| LLM05 Data and Model Poisoning | THR-04 rubric poisoning; signed change approval for vector DB writes |
| LLM06 Unbounded Consumption | THR-06; RT-12; 15,000-character input cap before any model call |
| LLM07 Misinformation | RSK-04 fabricated skills; verbatim-citation grounding check; RT-09 |
| LLM08 Hidden Context Exposure | THR-03; RT-04; stateless per-candidate context, no secrets in prompts |
| LLM09 Vector and Embedding Weaknesses | THR-04; RT-08; [`code/rag_permission_filter.py`](../code/rag_permission_filter.py) |
| LLM10 Improper Output Handling | Strict JSON schema validation in [`code/guardrail_pipeline.py`](../code/guardrail_pipeline.py) |

The OWASP Agent Control Standard (runtime enforcement hooks and policy enforcement points for autonomous agents) and the Top 10 for Agentic Applications (ASI01–ASI10) inform the tool-gateway and kill-switch design; ASI02 tool misuse is noted against THR-02 in the [threat model](../artifacts/threat-model.md).
