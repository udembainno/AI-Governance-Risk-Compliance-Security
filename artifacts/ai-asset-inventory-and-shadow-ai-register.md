# AI Asset Inventory and Shadow AI Register

I maintain this register as the single source of truth for every AI system in scope: approved systems, systems approved with conditions, and shadow AI I have discovered and dispositioned. You cannot govern, risk-score, or secure a system you do not know exists, and the acceptable-use policy points to this register, so it has to stay current.

Data classification records how sensitive the data is; lifecycle status records where each system sits in approval. TalentPulse AI (AI-001) is my reference implementation, approved with conditions because its tools are privileged actions behind a human-approval gate.

| Asset ID | System / Owner | Model or vendor | Data classification | External actions? | Risk tier | Lifecycle status |
| --- | --- | --- | --- | --- | --- | --- |
| AI-001 | TalentPulse AI / VP Talent Acquisition | GPT-4o API, enterprise, Zero Data Retention | Confidential PII: resumes, HR rubrics | Yes: calendar_booker, email_sender | Tier 3 High | Approved with conditions (gated tools) |
| AI-002 | AutoNote Meeting Extension / Regional Sales Lead | Third-party SaaS, free tier | Confidential client call transcripts | No | Tier 2 Moderate | Shadow AI — Blocked |
| AI-003 | LogParser Script / Platform Engineering | Personal OpenAI API key | Internal server logs and stack traces | No | Tier 2 Moderate | Shadow AI — Key Revoked |
| AI-004 | QuickNotes Browser Extension / Sales | Third-party SaaS, free tier | Confidential client call transcripts | No | Tier 2 Moderate | Shadow AI — Blocked, enterprise alternative offered |
| AI-005 | Personal API Key in Test Repo / Intern, Engineering | Personal account, unknown retention | Internal test data, possible secrets | No | Tier 2 Moderate | Shadow AI — Key Revoked, owner briefed |
| AI-006 | Meeting Summarizer (approved) / Operations | Enterprise vendor, contracted | Internal meeting notes | No | Tier 1 Minimal | Approved |

## Operating notes

1.  Start from single sign-on logs, expense reports, browser extension lists, and network proxy logs, not from asking nicely.

2.  Give every discovery a row the same day, even before the review finishes.

3.  Assign a named business owner; “IT” is not an owner.

4.  Review the register monthly and record the review date on the register itself.
