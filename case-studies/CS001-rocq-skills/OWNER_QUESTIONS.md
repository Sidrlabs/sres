# CS001.1: questions requiring an owner decision (revision RV1)

The researcher cannot decide these. None is decided or presumed here. Each lists the options the researcher sees and the current default behaviour, which is the most conservative option. The owner may choose differently.

| ID | Question | Origin | Options seen by the researcher | Current conservative default |
|---|---|---|---|---|
| OQ-01 | **Ratify the predecessor.** Should the ASA setup at `16da44cc0aac1971ab7a648a32fab05fd8026093` (PR #3, open, no review on record as of 2026-12-02) be accepted as the predecessor of CS001.1? | RV01 | (a) accept PR #3 / record a decision in `decisions/REGISTER.md`; (b) ratify `16da44c` for CS001 only; (c) require changes first | CS001.1 is treated as **not acceptable** until this is decided. The researcher does not self-approve |
| OQ-02 | **Disclosure classification.** PR #4 already publishes defect findings. What class applies to the findings, and to any *future* concrete reproduction material (fixtures, run logs)? Is upstream notification required later, and when? | RV01 | (a) public research record, as now; (b) restrict concrete reproduction artefacts until a disclosure step; (c) other policy | No further concrete material is published: fixtures are kept at the design-notation level (CASE_MATRIX), and no runs exist. No upstream contact |
| OQ-03 | **Reference policy Π.** Which allowed-assumption profiles (ORACLE_SPEC §4: `Π_strict`, `Π_classical`, `Π_ext`, `Π_reals`) and which allowed theory flags `Π_flags` should CS001.2 use? | RV02 | adopt the proposed profiles; adjust; add others | Results to be reported under every proposed profile and under each documented target list. No profile is treated as "the" truth |
| OQ-04 | **Agent-route behavioural experiment** (D05b, D10 G5 component). Should it run, be deferred to a later stage, or be waived? Under what budget, hosts and data-handling rules? | RV03 | (a) bounded experiment in CS001.2; (b) a separate later stage; (c) waive, keeping D05b open and D10 G5 unclaimed | Deferred. D05b stays OPEN. D10 makes no G5 claim |
| OQ-05 | **Branch naming deviation.** The requested `research/cs001-rocq-skills` was not used; work is on `arena/506506c8-sres`. The review marked this nonblocking | RV (nonblocking) | (a) accept as is; (b) owner renames or re-points after review | Unchanged |
| OQ-06 | **Licensing / attribution question** (D16a context). Is legal assessment of the Apache-2.0 relicensing of an MIT-derived translation, and of attribution, in scope at all? | v1 open question | (a) out of scope; (b) refer to a qualified reviewer | Recorded as an open question only. No legal claim |
| OQ-07 | **Independence of review.** The supervisory review notes prior exposure to R0 and unknown author model. Is a further independent reviewer required before acceptance? | review preamble | (a) not required; (b) a second reviewer | No action by the researcher |
| OQ-08 | **Gate wording for CS001.2.** Should "reproducible witness or reasoned refutation/blocked status for every D01–D05" (tasks/02) be read with D05 split (D05a deterministic, D05b behavioural), so that D05b can be "blocked/deferred" without failing the gate? | RV03 | (a) yes; (b) no, D05b must be resolved in CS001.2 | Not assumed |

## Owner direction and operational interpretation — 2026-12-02

The owner replied to control review 6142769409 and its eight recommendations: “давай устраним недостатки, и переходим к следующему шагу” (“let us remove the shortcomings and proceed to the next step”). The supervisory assistant interprets this as approval to apply the recommended case-level dispositions and transition after CR correction; the owner did not separately vote on each item. The following are bounded operational decisions under that instruction, open to owner correction, not invented individual approvals.

| ID | Disposition |
|---|---|
| OQ-01 | Ratify setup `16da44cc0aac1971ab7a648a32fab05fd8026093` as ASA0/CS001 predecessor, not R0 acceptance or authorization to merge PR #3. |
| OQ-02 | Existing high-level public research record may remain. Before any new runnable fixture, raw experimental log or potentially sensitive evidence is published, classify it and obtain disclosure review; hold restricted material in a separately owner-authorized nonpublic location. No upstream contact, fork, Issue or PR before explicit CS001.6 publication authorization. If no permitted evidence location exists, stop before producing restricted artifacts. |
| OQ-03 | Strict profile, separately documented upstream lists and explicit proposed alternatives; freeze exact membership, trusted artifacts and flag policy before scoring. No bypass allowed by default. Calibration does not enlarge allowlists automatically. |
| OQ-04 | Defer behavioral experiment to separately authorized bounded study. No G5 result or claim. |
| OQ-05 | Accept Arena branch-name deviation for CS001.1; use named child for CS001.2. |
| OQ-06 | Legal interpretation out of scope; preserve license discrepancy, seek qualified assessment before any relevant external contribution. |
| OQ-07 | No additional reviewer required for original static audit; preserve review limitations; author of CR amendment cannot independently review own edits. Independent repair review mandatory in CS001.5. |
| OQ-08 | D05a remains mandatory for deterministic gate; D05b may be explicitly deferred/blocked with rationale, remains OPEN, not resolved. |

Research principle (owner agreed in preceding discussion): human-directed, AI-assisted, evidence-based research. Disclose AI assistance and provenance; human acceptance is distinct from automated or agent review. No assertion of upstream acceptance.
