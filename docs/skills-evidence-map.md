# Skills Evidence Map

I built TalentPulse AI to demonstrate the full AI governance, risk, compliance, and security skill set in one coherent system rather than as disconnected exercises. This map shows where each of the 24 professional skills is evidenced in this repository — the artifact that specifies it and the code module that implements it.

## AI governance

| Skill | Artifact evidence | Code evidence |
|---|---|---|
| How AI and ML work | [README architecture and trust boundaries](../README.md); [system card](../artifacts/system-card.md) components | [`guardrail_pipeline.py`](../code/guardrail_pipeline.py) |
| Data governance and lineage | [Asset inventory](../artifacts/ai-asset-inventory-and-shadow-ai-register.md) data classification; [system card](../artifacts/system-card.md) retention and review cycle | [`retention_calculator.py`](../code/retention_calculator.py) |
| AI asset inventory and shadow AI | [AI asset inventory & shadow-AI register](../artifacts/ai-asset-inventory-and-shadow-ai-register.md) | [`inventory_flagger.py`](../code/inventory_flagger.py) |
| Decision rights and RACI | [Lifecycle RACI matrix](../artifacts/lifecycle-raci-matrix.md) — exactly one Accountable per gate | — |
| Policy writing (AUP) | [AI acceptable-use policy](../artifacts/ai-acceptable-use-policy.md) — complete text ready to issue | — |
| System and model cards | [System card](../artifacts/system-card.md) — intended and prohibited uses, acceptance thresholds, limitations | [`system_card_generator.py`](../code/system_card_generator.py) |

## AI risk management

| Skill | Artifact evidence | Code evidence |
|---|---|---|
| Statistics and model evaluation | [System card](../artifacts/system-card.md) acceptance thresholds; [KRIs](../artifacts/kri-and-circuit-breakers.md) fairness ratio and override rate | [`kri_checker.py`](../code/kri_checker.py) |
| NIST AI RMF operations | [Control crosswalk](../artifacts/control-crosswalk.md) NIST column; [standards alignment](standards-alignment.md) | — |
| ISO/IEC 42001 and PDCA | [Control crosswalk](../artifacts/control-crosswalk.md) ISO column; quarterly review cycle in the [system card](../artifacts/system-card.md) | — |
| Risk tiering and scoring | [Asset inventory](../artifacts/ai-asset-inventory-and-shadow-ai-register.md) risk tiers; TalentPulse AI scores 13/16, Tier 3 High | [`risk_rubric_scorer.py`](../code/risk_rubric_scorer.py) |
| Harm and failure analysis | [Risk register](../artifacts/ai-risk-register.md) eight scenarios; [threat model](../artifacts/threat-model.md) blast radii | — |
| Risk registers | [AI risk register](../artifacts/ai-risk-register.md) — inherent and residual scores with math shown | [`risk_register_calculator.py`](../code/risk_register_calculator.py) |
| Vendor due diligence | [Control crosswalk](../artifacts/control-crosswalk.md) CTL-05 pinned snapshot and golden-set gate; [threat model](../artifacts/threat-model.md) THR-05 supply chain; [executive memo](../artifacts/executive-launch-memo.md) vendor-change residual risk | — |
| KRIs, drift, and monitoring | [KRIs & circuit breakers](../artifacts/kri-and-circuit-breakers.md) — four indicators with red lines and automatic actions | [`kri_checker.py`](../code/kri_checker.py) |

## AI compliance and auditability

| Skill | Artifact evidence | Code evidence |
|---|---|---|
| EU AI Act classification | [Standards alignment](standards-alignment.md) Annex III classification and duties; [control crosswalk](../artifacts/control-crosswalk.md) EU column | — |
| Privacy and employment law overlap | [Acceptable-use policy](../artifacts/ai-acceptable-use-policy.md) prohibited-data rule; [system card](../artifacts/system-card.md) prohibited uses; proxy removal in the [risk register](../artifacts/ai-risk-register.md) RSK-03 | [`pii_proxy_scrubber.py`](../code/pii_proxy_scrubber.py); [`retention_calculator.py`](../code/retention_calculator.py) |
| Control crosswalks and audit evidence | [Control crosswalk](../artifacts/control-crosswalk.md) CTL-01 to CTL-06 with proof artifacts | [`hash_chained_audit_log.py`](../code/hash_chained_audit_log.py) |
| Human oversight design | [Executive memo](../artifacts/executive-launch-memo.md) gated configuration; [RACI](../artifacts/lifecycle-raci-matrix.md) Gate 4 and Gate 5 | [`approval_tokens.py`](../code/approval_tokens.py); [`tool_gateway.py`](../code/tool_gateway.py) |
| Audit logging and evidence | [Control crosswalk](../artifacts/control-crosswalk.md) CTL-03; [incident playbook](../artifacts/incident-response-playbook.md) evidence preservation | [`hash_chained_audit_log.py`](../code/hash_chained_audit_log.py) |
| Impact assessments | [System card](../artifacts/system-card.md) prohibited uses and limitations; [executive memo](../artifacts/executive-launch-memo.md) residual risks and monitoring commitments | — |

## AI security and communication

| Skill | Artifact evidence | Code evidence |
|---|---|---|
| Threat modeling (OWASP) | [Threat model](../artifacts/threat-model.md) THR-01 to THR-06 mapped to OWASP LLM Top 10 2026 | [`injection_detector.py`](../code/injection_detector.py) |
| Guardrails, RAG, and tool security | [Threat model](../artifacts/threat-model.md) deterministic defenses; [control crosswalk](../artifacts/control-crosswalk.md) CTL-01, CTL-02, CTL-06 | [`guardrail_pipeline.py`](../code/guardrail_pipeline.py); [`rag_permission_filter.py`](../code/rag_permission_filter.py); [`tool_gateway.py`](../code/tool_gateway.py) |
| Red teaming and incident response | [Red-team suite](../artifacts/red-team-suite.md) RT-01–RT-12 with harness results; [incident playbook](../artifacts/incident-response-playbook.md) with worked scenario | [`red_team_harness.py`](../code/red_team_harness.py); [`kill_switch.py`](../code/kill_switch.py) |
| Executive communication and portfolio presentation | [Executive launch memo](../artifacts/executive-launch-memo.md); this repository's [README](../README.md) | — |
