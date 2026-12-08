# Design Decisions

The decisions below are the ones that determine whether TalentPulse AI is governable in practice. For each I state what I decided, why, what it costs, and where it is implemented. I would make the same calls again; the trade-offs are recorded so a reviewer can challenge them on the merits.

## 1. Deterministic guardrails outside the model

**Decision:** Sanitization, structural isolation, schema validation, output scanning, authorization, and logging all run in ordinary code around the model. The system prompt states the rules, but nothing depends on the model obeying them.

**Why:** A language model can be talked out of an instruction; a schema validator cannot. Prompt injection (OWASP LLM01) and excessive agency (LLM03) both succeed by persuading the model — so persuasion must never be the last line of defense.

**Trade-off:** More engineering surface and stricter output contracts. A summary that fails the schema is rejected even if a human would have accepted it. I accept false rejections over silent unsafe passes, because a rejected summary costs a retry and an unsafe tool call costs an incident.

**Implemented in:** [`code/guardrail_pipeline.py`](../code/guardrail_pipeline.py), [`code/injection_detector.py`](../code/injection_detector.py), [`code/tool_gateway.py`](../code/tool_gateway.py); specified in the [threat model](../artifacts/threat-model.md).

## 2. Single-use approval tokens for privileged actions

**Decision:** `email_sender` and `calendar_booker` refuse to run without a signed token that is single-use, expires in five minutes, and is bound to the specific recruiter and candidate. There is no bulk approval anywhere in the design.

**Why:** Human oversight fails by rubber-stamping when approval is cheap and unrecorded. Binding the token to people and a short window makes each approval a deliberate, attributable act, and replay or forgery fails closed with a logged 401.

**Trade-off:** Friction. Recruiters approve one candidate at a time, and an expired token means re-review. That friction is the control; removing it removes the oversight.

**Implemented in:** [`code/approval_tokens.py`](../code/approval_tokens.py), [`code/tool_gateway.py`](../code/tool_gateway.py); control CTL-02 in the [crosswalk](../artifacts/control-crosswalk.md).

## 3. Recipient lock at the gateway

**Decision:** The gateway ignores any recipient address the model proposes. It looks up the verified email from the HR database record for the candidate ID and blocks or overrides anything else.

**Why:** Tool-parameter tampering is the shortest path from a poisoned resume to data leaving the company. Locking the destination in code removes the model's ability to choose where data goes, even under full prompt compromise.

**Trade-off:** The system cannot email an alternate address a candidate legitimately provided until the HR record is updated. I accept the workflow cost; address changes belong in the system of record, not in model output.

**Implemented in:** [`code/tool_gateway.py`](../code/tool_gateway.py); threat THR-02 in the [threat model](../artifacts/threat-model.md), probe RT-06 in the [red-team suite](../artifacts/red-team-suite.md).

## 4. Proxy scrubbing before inference

**Decision:** Names, contact details, ZIP codes, and graduation years are stripped from resume text before the model sees it, and hidden PDF layers are discarded so only visible text is read.

**Why:** The model cannot discriminate on a signal it never receives, and cannot follow instructions hidden in a layer that never reaches it. Pre-inference removal is stronger than post-hoc bias correction because it shrinks both the fairness risk (RSK-03) and the injection surface (RSK-01) at the same boundary.

**Trade-off:** Some legitimate context is lost, and scrubbing is never perfect — a determined proxy can survive in phrasing. That is why scrubbing is paired with the quarterly disparate-impact audit and the KRI-01 circuit breaker rather than trusted alone.

**Implemented in:** [`code/pii_proxy_scrubber.py`](../code/pii_proxy_scrubber.py); control CTL-01 in the [crosswalk](../artifacts/control-crosswalk.md).

## 5. Hash-chained audit logs

**Decision:** Every inference and tool request writes an append-only log entry containing the model snapshot, rubric version, guardrail status, score, tool requested, token verification, and human decision, chained to the previous entry with a SHA-256 hash and retained in write-once storage for 12 months.

**Why:** If a rejected candidate challenges a decision months later, the organization must prove exactly what the system saw, which model and rubric versions ran, and who approved the outcome. A chain makes silent editing detectable: change any entry and every later hash breaks.

**Trade-off:** Storage and schema discipline. Logging this much, immutably, requires retention rules and erasure workflows that respect privacy law — candidate deletion must purge database rows and vector embeddings while the log retains only hashed identifiers.

**Implemented in:** [`code/hash_chained_audit_log.py`](../code/hash_chained_audit_log.py), [`code/retention_calculator.py`](../code/retention_calculator.py); control CTL-03 in the [crosswalk](../artifacts/control-crosswalk.md).

## 6. Circuit breakers over dashboards

**Decision:** Each key risk indicator carries a numeric red line wired to an automatic or mandatory action: fairness ratio below 0.80 disables numeric ranking, an injection spike pages security and quarantines resumes, an override rate above 30 percent forces a calibration review, and any unauthorized tool attempt hard-blocks with a high-severity alert. A tested kill switch freezes all tools while read-only summaries continue.

**Why:** Dashboards inform; breakers act. Models fail quietly and drift gradually, so the response to a crossed line must be decided in advance and executed without waiting for a meeting.

**Trade-off:** False alarms interrupt real work, and thresholds need monthly review to stay trusted. I would rather tune a breaker that occasionally fires early than discover drift in a quarterly report.

**Implemented in:** [`code/kri_checker.py`](../code/kri_checker.py), [`code/kill_switch.py`](../code/kill_switch.py); specified in [KRIs & circuit breakers](../artifacts/kri-and-circuit-breakers.md) and the [incident playbook](../artifacts/incident-response-playbook.md).

## 7. Pinned model snapshot with a golden-set gate

**Decision:** The model version is pinned to a dated snapshot, vendor changes require advance notice, and any migration re-runs the fairness suite and all 12 red-team probes against a golden dataset before approval.

**Why:** A silent vendor update can shift scoring calibration across every decision at once (RSK-05, THR-05). Pinning makes the system I evaluated the system that runs; the golden set makes drift measurable before it reaches candidates.

**Trade-off:** Delayed access to newer models and the maintenance cost of the golden dataset. Calibration stability in a hiring system is worth more than early access to a new snapshot.

**Specified in:** control CTL-05 in the [crosswalk](../artifacts/control-crosswalk.md), residual risk two in the [executive memo](../artifacts/executive-launch-memo.md).
