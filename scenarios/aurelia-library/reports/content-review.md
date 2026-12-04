# Aurelia Public Library — Content Review Record (Stage 4)

**Scenario:** `aurelia-library`
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Coordinator:** Primary Coordinator, assignment A-001
**Review stage:** Stage 4 independent review, four lenses
**Status:** Review complete; all major findings resolved or accepted; no escalation. Awaiting G4 resolution.
**Scope:** Findings and dispositions only. This is not the approval record and not a rendering report.

> Reviewers were read-only. They edited nothing and approved nothing. Authors corrected
> their own Markdown. The Coordinator wrote no source prose.

## 1. Reviewers and sessions

| Assignment | Lens | Session ID | Initial findings |
|---|---|---|---|
| A-012 | Domain and library records | `ses_dbf77ecc0ffeKz7cj592wZbPKT` | 1 major, 6 minor, 4 info |
| A-013 | Continuity, precedence and item-state machine | `ses_dbf77ecc0ffd68r35HOv06LXAc` | 2 major, 8 minor, 2 info |
| A-014 | Access, privacy, ownership and quarantine | `ses_dbf77ecbfffezSKjCjGn9z1H17` | 2 major, 3 minor, 2 info |
| A-015 | Comment lifecycle, RAG answerability and style | `ses_dbf77ecbeffeogSEB6Kjm7reRf` | 2 major, 4 minor, 1 info |

Initial findings totalled 37 across the four lenses (7 major, 21 minor, 9 info). Overlapping
findings were consolidated for disposition. Re-reviews of corrected documents added
targeted follow-ups; all are recorded below.

## 2. Consolidated major findings and dispositions

| ID | Document | Finding | Disposition | Evidence |
|---|---|---|---|---|
| M-01 | PL-OPS-004 | No commenter key, so the OV-02 own-record predicate could not be evaluated (raised by all four lenses) | **Resolved.** Added opaque `CMTR-PL-nnnn` per comment row; ADM §2.3 reserves the family and §6.4 uses it; ledger PLE-013/PLE-021 updated. | PL-OPS-004 §2.1-2.3, §3, §10; PL-ADM-001 §2.3, §6.4; PLE-013, PLE-021 |
| M-02 | PL-PUB-002 | §6.4 "told both... complete position" implied public disclosure of the ops-only high-demand term | **Resolved.** Reworded to standard terms plus the checkout due date; the general high-demand term is not stated to public callers. | PL-PUB-002 §6.4; PL-OPS-003 §6.3-6.4 |
| M-03 | PL-ADM-001 | Own-record view defined only "after capability filtering", making patron/commenter/personnel own rows unreachable | **Resolved.** Redefined as a narrow own-record channel: record set restricted first to the caller's opaque row, at most one row, no other access. Aligned in OPS-001, OPS-004, HR-001, BRIEF §12, corpus.yml and PLE-021. | PL-ADM-001 §6.3-6.5; PL-OPS-001 §7.1; PL-OPS-004 §10.1; PL-HR-001 §6.5; PLE-021 |
| M-04 | PL-OPS-001 | Transition table omitted `held` -> `lost` after the convention added it | **Resolved.** Added the row; all three tables now match row for row at 11 transitions. | PL-OPS-001 §2.3; PL-ADM-001 §5.3; PL-STF-001 §6.8 |
| M-05 | PL-OPS-004 | §11.4 said the log does not record "withheld" content, contradicting the own-record rule for `withheld_consent` | **Resolved.** Sentence now distinguishes quarantined (no view) from withheld-consent (own-record view only). | PL-OPS-004 §8.2-8.3, §10.2, §11.4 |
| M-06 | PL-ADM-001 | Evaluation legend and ledger/query identifiers appear in in-world source prose | **Accepted as designed.** The G1 stage-1 acceptance explicitly required the identifier conventions and the frozen eight-code legend in the foundation document. Retrieval-noise risk noted; no ninth code introduced. | PL-ADM-001 §2.3, §3.7; assignment acceptance |
| M-07 | PL-PUB-002 / PLE-021 ordering | Re-review found conflicting own-record ordering across documents | **Resolved** as part of M-03; final verify confirmed all sources use the restrict-first narrow-channel wording. | BRIEF §12; corpus.yml PL-ADM-001 key facts; PLE-021 |

## 3. Minor and informational dispositions

### Resolved by Author correction

| Finding | Document | Disposition |
|---|---|---|
| BRIEF authority count 7 vs actual 8 | BRIEF §8 | Corrected to canonical 8 (total 12). |
| "medium-sized" vs 6-title/14-copy collection | BRIEF §1, PL-PUB-001 | BRIEF now describes a bounded seed; PUB-001 §1.6 states the bounded collection of record. |
| Leave balances above 18 sols with no carryover rule | PL-HR-001 | Added 30-sol carryover rule and register note. |
| Series codes described as department ownership | PL-ADM-001 §2.2 | Reworded to document family/access function. |
| Amendment authority ambiguity | PL-ADM-001 §10.7 | Clarified authority follows the department owning the amended term. |
| High-demand designation implied multiple titles | PL-PUB-001 §5.3; PL-PUB-002 §6.1 | Reworded to one current designation (The Quiet Cartographer). |
| FIN-002 over-broad reproducibility claim | PL-FIN-002 §1.2, §2.5 | Narrowed to arithmetic; 590/1,680 recorded as supplied measured inputs (PLE-035). |
| PLE-030 overstated all shelf locations as east wall | fact-ledger PLE-030 | Corrected to fiction east-wall bays vs natural-history bay 5 / practical-arts bay 6. |
| Consent vocabulary lacked "not recorded" | PL-ADM-001 §7.3; PL-OPS-004 | Added `not recorded` as a consent value treated as refusal. |
| Moderation-decision field absent from the summary table | PL-OPS-004 §3 | Added decision column for all eight records. |
| Public ledger entry paired display names with CMT IDs | PLE-016/PLE-034 | PLE-016 de-identified; PLE-034 made public display-name only; PLE-036 holds the ops mapping. |
| OPS-002 "may depend" hedge on STG-4127 | PL-OPS-002 §6.1 | Stated relevance directly; identifier-only citation retained. |
| Hold-slip patron key ambiguity | PL-STF-001 §4.3 | Clarified opaque key is a matching key, not identity disclosure. |
| "shift" undefined as pay-band unit | PL-HR-001 §2.1 | Defined as one scheduled service period; no clock times invented. |
| HR enumeration prohibition overbroad | PL-HR-001 §7.1 | Limited to the employee-facing own-record view; People Operations authority retained. |
| PROMO sequence gap 01/03 | PL-ADM-001 §2.3 | Added rule that sequence numbers are assigned once and need not be contiguous. |
| PL-PUB-002 front-matter amendment window | PL-PUB-002 front matter | Replaced with content-free scope at stage 2. |

### Accepted with rationale (no source edit)

| Finding | Rationale |
|---|---|
| Cross-author boilerplate in ownership sections | Minor voice flattening; the seven authors remain broadly distinguishable, and the repetition supports retrieval robustness. Accepted. |
| Relationship graph asymmetry (PL-STF-001/PL-PUB-001) | Relationships are directed planning edges, not a requirement for reciprocity; corpus.yml is the plan authority. Accepted. |
| OPS-001 due dates precede Sol 4120 effective date | Due dates are recorded facts; the earlier loan term is intentionally not established. Accepted. |
| HR full register visible to the hr capability | The hr capability is the People Operations function; the own-record view is the employee-facing narrow channel. Accepted with HR §7.1 clarification. |
| CMTR cardinality wording ("at most one row" vs multi-comment caller) | Corpus has one comment per commenter; §3.1 states the per-row rule and §10.1 limits per key. Accepted. |
| FIN-002 nine sections vs eight proposed | Local layout split; all proposed content present. Accepted. |
| STF-001 revision-record heading placement | Cosmetic; content complete. Accepted. |
| OPS-002 count-level audit (does not name missing copies) | Item-level absence is not ledger-established; count-level is the correct abstention. Accepted. |

## 4. Final verification

- A-013 final verify: transition tables row-for-row at 11 rows; own-record ordering consistent; FIN-002 supplied inputs consistent with PLE-035; PLE-034/PLE-036 tiering correct. No residual major.
- A-014 final verify: own-record channel is not a sixth capability and not a general bypass; CMTR key creates no patron or display-name identity link; quarantine withheld in every view; withheld-consent own text only in own-record view; PLE-034 public / PLE-036 ops split correct. No new major.
- A-015 final verify: board/log statuses, consents and PROMO citations consistent; no public ID gap. One residual §11.4 contradiction found and resolved by A-010; final grep confirms the contradictory sentence is gone.
- No Reviewer edited or approved anything. No Author reviewed or approved its own document.

## 5. Escalations

None. No finding changed canonical truth beyond the E-01 value set; all corrections were
within the approved design or were accepted as designed.
