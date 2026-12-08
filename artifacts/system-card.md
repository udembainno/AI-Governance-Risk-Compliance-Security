# System Card — TalentPulse AI v1.2

This is the system card I maintain for TalentPulse AI. A system card describes the whole working system — model, data, tools, people, and limits — while a model card describes only the raw model. Leadership, auditors, and new team members get one page that says what the system is for, what it must never do, and where it is weak.

Benchmark figures below are the design targets and acceptance thresholds I set for release; a build that misses a threshold does not ship.

- System and version: TalentPulse AI v1.2. Owner: VP of Talent Acquisition. Accountable for go-live: CISO (see [RACI Gate 4](lifecycle-raci-matrix.md)).

- Intended use: Summarize applicant resumes against approved job rubrics and draft interview scheduling requests for human recruiter review.

- Prohibited uses: Fully automated candidate rejection without human review; inferring personality or emotion from video or audio; evaluating compensation or medical accommodations.

- Components: Enterprise LLM API (gpt-4o-2024-11-20, pinned snapshot, Zero Data Retention) + isolated Qdrant vector database (rubric_index_v2) + gated calendar_booker and email_sender connectors.

- Acceptance thresholds (design targets): fairness selection-rate ratio at or above 0.80 across demographic test suites; grounding citation accuracy target of 98.5 percent against source resume text; security target of a 100 percent block rate across the 50-probe indirect prompt-injection and tool-hijack suite before release.

- Known limitations: Degrades on multi-column graphic resumes and scanned image-only PDFs without OCR (optical character recognition, meaning software that reads text from images); requires manual recruiter review when extraction confidence falls below 0.85.

- Review date: Quarterly, aligned to the quarterly PDCA review plan.

## Consistency check

I cross-checked this card against the rest of the repository: intended use matches RACI Gate 4 (CISO accountable for go-live); acceptable-use policy status wording matches the inventory statuses exactly; retention is governed by the data lineage rules, and the review-date line above keeps the card on the quarterly cycle. The register is the authority where any document disagrees with it.

## Operating notes

1.  Write the prohibited-uses line before the marketing description.

2.  Pin the exact model snapshot; “GPT-4o” alone is not a version.

3.  Label every benchmark as a design target, a measured result, or a vendor claim — never blur the three.

4.  Check the card against the RACI, lineage, and inventory at every review.
