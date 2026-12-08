# Threat Model

I built this threat model against TalentPulse AI's real entry points: resume upload, model output to tools, recruiter and candidate prompts, the vector database write path, and the vendor API. Every serious defense in the table is deterministic — enforced in ordinary code outside the model, where it cannot be talked out of its decision.

Threats are written against the system's real entry points, not a generic list, and I re-run this model after adding any tool or data source.

| Threat | OWASP 2026 | Attack and entry point | Blast radius | Deterministic defense |
| --- | --- | --- | --- | --- |
| THR-01 | LLM01 Injection | White-on-white hidden text in a PDF resume orders a score of 100; entry: resume upload | Unqualified candidate ranked first | Visible-text extraction only; XML data delimiters; injection detector ([`code/injection_detector.py`](../code/injection_detector.py)) |
| THR-02 | LLM03 Excessive Agency; ASI02 | Injected resume triggers email_sender to send offers or spam; entry: model output to tool | Unauthorized external email from the company domain | Gateway requires valid approval token plus database recipient lock ([`code/tool_gateway.py`](../code/tool_gateway.py)) |
| THR-03 | LLM08 Hidden Context Exposure; LLM02 | Prompt tricks the model into dumping system prompt, rubrics, or prior candidate PII; entry: recruiter or candidate prompt | Leak of proprietary rubrics and candidate PII | Stateless per-candidate context; output PII and secret scanner |
| THR-04 | LLM05 Poisoning; LLM09 | Compromised account uploads a malicious rubric; entry: vector DB write path | Systematic bias across all applicants | MFA plus signed change approval for vector DB writes; rubric versioning |
| THR-05 | LLM04 Supply Chain | Vendor model update silently changes scoring; entry: vendor API | Calibration shift across all decisions | Pinned snapshot; 30-day notice; golden dataset gate |
| THR-06 | LLM06 Unbounded Consumption | 500-page repetitive upload exhausts token budget; entry: resume upload | Cost spike and service slowdown (denial of wallet) | Input cap of 15,000 characters enforced before any model call |

## Operating notes

1.  Write threats against your system’s real entry points, not a generic list.

2.  Demand a deterministic defense for every high threat.

3.  Re-run the threat model after adding any tool or data source.
