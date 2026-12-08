# Code

Fifteen Python modules that implement the TalentPulse AI controls specified in [`../artifacts/`](../artifacts/). Each uses only the Python standard library, so there is nothing to install, and each runs on sample data so the control logic can be inspected end to end.

## How to run

1. Check Python 3 is available: `python --version`
2. Open a terminal in this `code/` folder.
3. Run any module, for example: `python inventory_flagger.py`
4. Compare your output with [EXPECTED_OUTPUTS.md](EXPECTED_OUTPUTS.md).

## The modules

| Module | Control it implements |
|---|---|
| `inventory_flagger.py` | Flags shadow AI and high-risk systems in the asset inventory so a reviewer sees what to block first. Implements the register in `artifacts/ai-asset-inventory-and-shadow-ai-register.md`. |
| `risk_rubric_scorer.py` | Turns the four 1-to-4 dimension scores into a total and a risk tier — TalentPulse AI scores 13, Tier 3 High. |
| `risk_register_calculator.py` | Multiplies likelihood by impact for inherent and residual risk, so every score in the register shows its math. |
| `kri_checker.py` | Checks indicator values against the red-line thresholds and prints the circuit-breaker action for each KRI. |
| `pii_proxy_scrubber.py` | Removes direct identifiers and bias proxies from resume text before it reaches the model (control CTL-01). |
| `approval_tokens.py` | Mints a short-lived signed approval token bound to recruiter and candidate, and rejects expired or altered tokens. |
| `hash_chained_audit_log.py` | Links each audit entry to the previous entry with a SHA-256 hash, so editing history breaks the chain (control CTL-03). |
| `injection_detector.py` | Flags instruction-like text hidden in untrusted resumes before inference. |
| `guardrail_pipeline.py` | Runs sanitization, structural isolation, schema validation, and output scanning in order, in deterministic code outside the model. |
| `rag_permission_filter.py` | Filters rubric chunks by department and role before any vector search, so unauthorized chunks are never retrieved. |
| `tool_gateway.py` | Enforces the approval-token requirement and database recipient lock at the gateway, even if the model is fully tricked (control CTL-02). |
| `red_team_harness.py` | Runs all 12 probes from `artifacts/red-team-suite.md` against the local reference implementation and reports pass or fail per probe. |
| `kill_switch.py` | A feature flag freezes privileged agent tools during an incident while read-only summaries keep working (control CTL-06). |
| `retention_calculator.py` | Calculates delete-by dates for resumes, audit logs, and erasure requests. |
| `system_card_generator.py` | Builds a readable system card from structured fields so documentation stays consistent across reviews. |

Design principle across all fifteen: the model is never the enforcement point. Sanitization, isolation, validation, authorization, and logging live in ordinary deterministic code around the model, where an attacker cannot argue with them. The reasoning is in [`../docs/design-decisions.md`](../docs/design-decisions.md).
