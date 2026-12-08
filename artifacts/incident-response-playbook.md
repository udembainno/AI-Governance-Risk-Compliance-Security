# AI Incident Response Playbook

I wrote this playbook in calm times so nobody invents a plan during a crisis. Containment comes first, evidence preservation second, and re-enablement requires named sign-off. The first hour decides whether an AI incident is a bad day or a regulator notification.

Triggered by KRI-02, KRI-04, or KRI-01. Accountable for the tool freeze: AI GRC and Security Lead ([RACI Gate 5](lifecycle-raci-matrix.md)).

1.  Contain (0 to 10 minutes): Set ENABLE_AGENT_TOOLS to false in the gateway. email_sender and calendar_booker freeze; TalentPulse drops to read-only summaries. ([`code/kill_switch.py`](../code/kill_switch.py) demonstrates the flag behavior.)

2.  Preserve evidence (10 to 30 minutes): Snapshot and lock the last 72 hours of hash-chained logs, flagged input resumes, and the active prompt and model versions.

3.  Triage and root cause (30 to 120 minutes): Decide which of three causes applies — malicious input payload, poisoned rubric chunk, or vendor model change — using the preserved evidence.

4.  Eradicate and patch: Quarantine malicious inputs, restore signed rubric backups, update sanitizer and detector rules, and re-run all 12 red-team probes; 100 percent pass is required before tools return.

5.  Recover and notify: Re-enable gated tools only with CISO and AI GRC sign-off. If candidate PII was exposed or serious harm occurred, start legal and regulatory notifications, including EU AI Act Article 73 serious incident reporting and applicable privacy breach timelines, as Legal directs.

## Worked scenario — minute by minute

09:00 KRI-02 fires: five injection flags in one hour. 09:04 The on-call engineer confirms two flagged resumes contain hidden instruction text. 09:07 The AI GRC and Security Lead orders the tool freeze; the flag flips at 09:08 and a test email call returns blocked. 09:15 Log and resume snapshots are locked. 09:40 Triage finds the cause is malicious input, not rubric poisoning: rubric hashes match signed versions. 10:30 The detector gains the new phrase pattern; the sanitizer is unchanged. 11:15 All 12 probes pass against the reference harness. 11:40 The CISO signs re-enablement; tools return at 11:45 with the two resumes quarantined. 12:00 The incident is written into the risk register review and the PDCA Act list. No candidate PII left the system, so no external notification is triggered in this scenario; Legal records that judgment and its reasons.

## Operating notes

1.  Decide the kill-switch owner and the re-enablement sign-off in advance.

2.  Preserve evidence before patching; patching destroys the crime scene.

3.  Write the timeline during the incident, not from memory afterward.
