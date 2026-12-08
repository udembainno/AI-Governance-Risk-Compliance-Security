# Artifacts

These are the filled governance, risk, compliance, and security artifacts I designed and maintain for TalentPulse AI, my reference implementation for AI hiring-assistant governance. They are written to agree with each other: the policy points to the inventory, the system card points to the RACI, the crosswalk points to proof artifacts, and the executive memo decides on the basis of the register and the KRIs.

| File | Artifact | What it governs |
|---|---|---|
| [ai-asset-inventory-and-shadow-ai-register.md](ai-asset-inventory-and-shadow-ai-register.md) | AI asset inventory & shadow-AI register | Every AI system in scope, its owner, data, risk tier, and approval status |
| [lifecycle-raci-matrix.md](lifecycle-raci-matrix.md) | Lifecycle RACI matrix | Exactly one Accountable owner at each of the five lifecycle gates |
| [ai-acceptable-use-policy.md](ai-acceptable-use-policy.md) | AI acceptable-use policy | The green lane and red lane every employee works under |
| [system-card.md](system-card.md) | System card | Intended use, prohibited uses, components, acceptance thresholds, limitations |
| [ai-risk-register.md](ai-risk-register.md) | AI risk register | Eight scored scenarios with mitigations, owners, and residual math |
| [kri-and-circuit-breakers.md](kri-and-circuit-breakers.md) | KRIs & circuit breakers | Live indicators with red lines and automatic actions |
| [control-crosswalk.md](control-crosswalk.md) | Control crosswalk | Each control mapped once to NIST AI RMF, EU AI Act, and ISO/IEC 42001 |
| [threat-model.md](threat-model.md) | Threat model | Six threats against real entry points, each with a deterministic defense |
| [red-team-suite.md](red-team-suite.md) | Red-team suite RT-01–RT-12 | Twelve probes with expected safe behavior and harness results |
| [incident-response-playbook.md](incident-response-playbook.md) | Incident response playbook | Timed containment, evidence, triage, patch, and recovery steps |
| [executive-launch-memo.md](executive-launch-memo.md) | Executive launch memo | The conditional-launch decision, top safeguards, and residual risks |

The code modules in [`../code/`](../code/) implement the controls these artifacts specify, and [`../docs/skills-evidence-map.md`](../docs/skills-evidence-map.md) maps each artifact to the professional skills it demonstrates.
