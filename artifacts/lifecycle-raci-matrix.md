# Lifecycle RACI Decision Matrix

I designed this matrix so every lifecycle gate has exactly one Accountable owner. When an AI system harms someone, "the team decided" is not an answer; the Accountable owner is the person who can be asked why the gate passed.

Gate 1 assigns the HR Business Lead as both Responsible and Accountable for intake. One person holding both letters is valid and still gives the row exactly one A, which is the audit check that catches a broken matrix.

| Lifecycle gate | HR Business Lead | AI/ML Engineer | AI GRC and Security Lead | Legal and Privacy | CISO |
| --- | --- | --- | --- | --- | --- |
| 1. Use-case intake and scoping | A/R | C | C | I | I |
| 2. Data lineage and privacy review | C | R | C | A | I |
| 3. Red-team and bias testing | I | R | A | I | C |
| 4. Production go-live sign-off | C | C | R | C | A |
| 5. Emergency kill switch / tool freeze | I | R | A | I | I |

The audit check takes 30 seconds: read each row across and count the letter A. Every row must total exactly one. Two As means two people can each believe the other decided. Zero As means nobody can be asked why the gate passed.

## Operating notes

1.  Draft the matrix at intake, not at launch.

2.  Count the As in every row out loud in the review meeting.

3.  Store the signed matrix with the system card.

4.  Revisit the matrix after any incident; incidents reveal the real decision path.
