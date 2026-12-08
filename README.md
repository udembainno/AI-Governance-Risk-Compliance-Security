# TalentPulse AI — AI Governance, Risk, Compliance & Security

**Innocent Eberechukwu Udemba** — AI Governance, Risk & Security Specialist

PhD in Artificial Intelligence in progress, University of the Cumberlands · MS & BS in Cybersecurity and Information Assurance, Western Governors University · Founder, Noster Security · Des Moines, Iowa — open to remote and hybrid roles

- LinkedIn: https://www.linkedin.com/in/innocent-udemba-72356a210
- Newsletter: [AI Risks Solved](https://www.linkedin.com/newsletters/ai-risks-solved-7533254257207152640)

Certifications (10): CompTIA Security+, CySA+, PenTest+, Network+, A+ · (ISC)² SSCP · Linux Essentials · ITIL 4 Foundation · Google IT Support Professional Certificate · Google Project Management Professional Certificate

## What I built

TalentPulse AI is a reference implementation I designed and built for AI hiring-assistant governance. The system reads PDF resumes, retrieves internal hiring rubrics with retrieval-augmented generation (RAG), scores candidates against those rubrics, and can call `calendar_booker` and `email_sender` tools — but only behind a human-approval gate enforced in code outside the model.

This repository contains the complete governance, risk, compliance, and security work around that system: the filled artifacts I govern from, the control code I wrote to enforce the design, and the design decisions and standards mapping behind both. Every artifact is complete and internally consistent — the inventory, RACI, policy, system card, risk register, crosswalk, KRIs, threat model, red-team suite, incident playbook, and executive memo all reference each other and agree.

### Architecture and trust boundaries

```text
[Zone 1: External ingestion]    Candidate uploads PDF resume (UNTRUSTED DATA)
        |
        v  TRUST BOUNDARY 1: PDF sanitization, PII and proxy stripping,
        |                    injection detection
[Zone 2: Knowledge retrieval]   Vector DB of internal HR rubrics
        |                       (TRUSTED, READ-ONLY, permission-filtered)
        v
[Zone 3: Model inference]       Foundation model API + system prompt
        |                       (PROBABILISTIC — never trusted to self-police)
        v  TRUST BOUNDARY 2: Schema validation, grounding check,
        |                    policy gateway, human approval token
[Zone 4: Action tools]          calendar_booker / email_sender
        |                       (PRIVILEGED ACTIONS, least privilege)
        v
[Zone 5: Human oversight]       Recruiter dashboard with verbatim citations
                                and an explicit approve action
```

Two boundaries carry the design. At Boundary 1, a stranger's resume enters the system, so hidden text is stripped, identifiers and bias proxies are removed, and instruction-like content is flagged before inference. At Boundary 2, model output tries to become real-world action, so output must pass a strict schema and citation grounding check, and no tool runs without a single-use, five-minute approval token bound to the recruiter and the candidate, with the email recipient locked to the verified HR database record.

### Design principles

- **Enforce outside the model.** A rule that lives only in a system prompt ("please never leak secrets") is a suggestion. Every critical control here — sanitization, isolation, schema validation, recipient lock, token check, kill switch — is deterministic code the model cannot talk its way around.
- **Human approval for privileged actions.** Summaries run automatically with side-by-side source quotes for fast verification. Sending email or booking interviews requires an explicit human decision that mints a cryptographic token; there is no bulk approval.
- **Evidence by design.** Every decision is written to a hash-chained, tamper-evident audit log recording the model snapshot, rubric version, guardrail status, and human decision, so any outcome can be reconstructed and verified after the fact.
- **Numbers with math behind them.** Risk scores show their likelihood × impact. KRIs carry numeric red lines wired to automatic circuit breakers. Benchmarks are stated as design targets and acceptance thresholds, and a build that misses one does not ship.

## The 24 professional skills this repository demonstrates

**AI governance**
How AI and ML work · Data governance and lineage · AI asset inventory and shadow AI · Decision rights and RACI · Policy writing (AUP) · System and model cards

**AI risk management**
Statistics and model evaluation · NIST AI RMF operations · ISO/IEC 42001 and PDCA · Risk tiering and scoring · Harm and failure analysis · Risk registers · Vendor due diligence · KRIs, drift, and monitoring

**AI compliance and auditability**
EU AI Act classification · Privacy and employment law overlap · Control crosswalks and audit evidence · Human oversight design · Audit logging and evidence · Impact assessments

**AI security and communication**
Threat modeling (OWASP) · Guardrails, RAG, and tool security · Red teaming and incident response · Executive communication and portfolio presentation

[`docs/skills-evidence-map.md`](docs/skills-evidence-map.md) maps each skill to the artifact and code module in this repository that demonstrates it.

## Repository map

```text
talentpulse-ai-grc-security/
├── README.md                  <- you are here
├── artifacts/                 <- the filled governance, risk, compliance,
│                                 and security artifacts I govern from
├── code/                      <- 15 runnable Python control modules with
│                                 verified expected outputs
└── docs/                      <- skills evidence map, design decisions,
                                  standards alignment
```

Start with [`artifacts/`](artifacts/) for the governance work, [`code/`](code/) to run the controls, and [`docs/design-decisions.md`](docs/design-decisions.md) for the reasoning and trade-offs.

## Run the code

Every module uses only the Python standard library — nothing to install.

```bash
cd code
python inventory_flagger.py
python guardrail_pipeline.py
python red_team_harness.py
```

Compare your output with [`code/EXPECTED_OUTPUTS.md`](code/EXPECTED_OUTPUTS.md). All 15 modules run clean, and [`code/README.md`](code/README.md) explains what each one enforces and which artifact it implements.

## Standards alignment

- **NIST AI Risk Management Framework** — Govern, Map, Measure, and Manage operationalized as concrete actions, KRIs, and circuit breakers. See [`docs/standards-alignment.md`](docs/standards-alignment.md).
- **ISO/IEC 42001** — the AI management system run as a Plan-Do-Check-Act loop with a quarterly review cycle. Clause numbers in the crosswalk are my mapping, flagged for verification against the licensed standard before external audit use.
- **EU AI Act** — recruitment AI classified under Annex III, with human oversight, logging, transparency, and serious-incident duties mapped to controls. The mapping accounts for the Regulation (EU) 2026/1744 deferral of Annex III application to 2 December 2027; application dates are confirmed with Legal rather than assumed.
- **OWASP Top 10 for LLM Applications 2026** — LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data and Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling, with the OWASP Agent Control Standard and the Agentic Top 10 (ASI01–ASI10) noted where they apply. I always cite the edition year: category numbers changed between the 2025 and 2026 lists.

Quality checks I hold this work to: every RACI gate has exactly one Accountable owner, every residual risk score shows its likelihood × impact math, and red-team results state exactly what they were run against.

## About me

I specialize in AI governance with agentic AI security as the technical proof: runtime governance controls for AI agents, least-privilege tool access, human oversight that resists rubber-stamping, and tamper-evident audit evidence. My doctoral research designs compliance-aware runtime enforcement for agentic AI, including trajectory-conditioned calibration and hash-chained audit receipts. Through Noster Security I am building an AI governance and risk-monitoring practice for growing businesses — AI visibility, shadow-AI detection, data-risk alerts, AI policies, and compliance evidence.

## License

All rights reserved. This repository is published for portfolio viewing and evaluation. Please do not reuse the documents or code without permission.
