# SRES — Research workflow

How work is proposed, studied, checked, accepted and published. "§" and "principle" refer to [FOUNDATIONS.md](FOUNDATIONS.md),
which prevails. Rules of a single direction are in its charter.

**Status.** Section 2 is a provisional working norm (D-043, D-050, D-051): its trial, the HDA literature review, is not complete. No
claim is made that this order is more effective than others.

## 1. Before work

1. **Fit.** Answer the five questions of §8.1 separately: fit to the mission, admission and role, authorized actions and
   resources, recognition of the direction, acceptance of the result. Record a doubt and ask; do not decide it yourself.
2. **Authority.** A brief or the owner's instruction authorizes execution. A proposal may be conditional on it.
3. **People.** Before a study of people, settle consent, risk, data protection, withdrawal, protection of minors and
   vulnerable people and any required ethics review (principle 21).
4. **New direction.** It needs a charter that meets §8.6: its own question, the FP and SG it serves, its boundaries and why it
   must be distinct. Work within existing authority may go on before recognition. Recognition before a
   council exists is not regulated yet (§8.6); the owner decides case by case, as with HDA (D-044).

## 2. A study

```text
research/
  FINDINGS.md        accepted findings; CH1–CH3
  <direction>/
    CHARTER.md       question, boundaries, FP and SG, special rules
    <study>/
      PLAN.md        question, prior work, method, criteria
      LOG.md         what was done
      evidence/      what was obtained
      REPORT.md      findings, limits, next steps; check and acceptance
```

1. **Plan.** State the question, prior work (section 3), method, baselines, measures, budget, stopping rule and criteria of
   success and failure. Commit `PLAN.md` before results.
2. **Changes.** Mark and date them. Keep the original criteria and assessment, and report results under both old and new
   criteria. Later criteria are exploratory and are tested separately (principle 5).
3. **Log.** Record inputs, versions, settings, commands, seeds, actual outputs, cost, failures and deviations. Distinguish
   planned from actual runs. Keep raw records so that coding can be repeated.
4. **Evidence.** Each source that supports a conclusion is given with a quotation and its place in the text. A reader must be
   able to check a conclusion from the files. Where rights or privacy forbid a quotation, give the exact place and say so.
5. **Claims.** Each has a type, scope, status and evidence (principle 2), with rival explanations and what would refute it. A
   claim about a system names its composition as far as it can affect the claim: model, version and settings; provider;
   harness with instructions and skills; tools and environment; data; people and roles; methods; checking protocols and
   reviewers; resources.
6. **Comparison.** Compare compatible measurements and budgets. Separate the effect of a method from that of its
   implementation. Report gains, losses and safety. Claims about capability, teams or learning follow §11, items 12–14. When a
   model is retired, record what can no longer be re-run.
7. **Probe.** A short trial of an idea needs only `LOG.md`, within existing authority. Its result is preliminary. To reach
   `FINDINGS.md` it needs a plan and a new test.

The three files are the minimum. A study that needs more stages sets them in its plan.

## 3. Prior work

| Level | Required |
|---|---|
| Any study | A short section in `PLAN.md`, before results: where, when and with which queries the search was made, other terminology included; the closest works, with non-agent and contrary ones; what coincides and what differs; what was read in full; how this changed the plan. No quota of works. Refresh the search before `REPORT.md`. |
| Claim of novelty | Also: the exact claim and kind of novelty; a protocol before the targeted search; a bibliographic database and citation chasing; a record of screening; full reading of the closest works; a separate search by a person outside the authoring group; scientific review before acceptance. |
| Claim of priority | Also: a verified chronology of what was obtained or reported, when and where, with the dates of the first versions of other works. The date of a local commit is not sufficient. |

Below the second level write only "not found in a search of this scope on this date". Failure to find prior work does not
prove novelty (principle 10).

## 4. Check and acceptance

| Step | Who | Purpose |
|---|---|---|
| Author's check | the author | helps the author; counts as no independent check |
| Independent check | someone outside the authoring of the result | required once before every official acceptance |
| Scientific review | a person competent in the field, outside the authoring group | also required for claims of novelty, discovery or scientific significance |
| Acceptance | the owner or a person explicitly assigned | the decision; agents and automated checks never accept |

1. **The checker** states the version checked, what was inspected and rerun, objections by severity, open items and a verdict:
   accept, revise, reject or defer. The checker writes this part.
2. **Independence** is judged by claim and risk: reviewers, context, methods, information, models, tools, organizations and
   control of criteria (principle 8). State shared dependencies and why the rest suffices. Another model or context alone
   establishes little. Look for circular support (principle 18).
3. **Scientific review** also examines the comparison with prior work, rival explanations and whether significance follows from
   the evidence. The reviewer's name or role, interests and objections are recorded. The author answers each objection. The
   owner decides after that.
4. **Stricter rules** of a direction, study or case remain in force. Important or risky claims may need more than one check.
5. **Acceptance.** `REPORT.md` ends with the check and the owner's decision. The register receives one line.
   `FINDINGS.md` receives one row per accepted finding, negative ones included. New evidence can reopen a decision.

## 5. Decisions and changes of documents

| Document | How it changes |
|---|---|
| `FOUNDATIONS.md` | in substance by an owner decision in the register; editorially by a commit with the owner's approval |
| `VISION.md` | the owner edits it directly, with a date and a short reason |
| `AGENTS.md`, `RESEARCH_WORKFLOW.md` | a commit with the owner's approval; a new norm first receives its own decision |
| Charters | a commit with the owner's approval, and a check against §8.6 |

The [register](decisions/REGISTER.md) records only decisions that change norms or the status of results and gates. A record states in English what was
decided, by whom, when, its scope and its source: the conversation record outside the repository, with identifier and hash. A
missing identifier is stated, not reconstructed. Exact words are quoted only where they are the content. Working conversation
is not kept in the repository. Superseded text stays in the history.

## 6. Publication

1. **Official results** need the required checks, acceptance, the owner's approval and applicable gates. Record authorship,
   system composition, version, evidence, check status and licence. Protect privacy.
2. **Participants' own work** may be published before review with authorship, version and check status, within the terms of
   [participation](PARTICIPATION.md). It carries no endorsement by SRES.
3. **Releases** of artefacts and scientific claims are assessed separately (§7(c)).
4. **External repositories.** Nothing is written to them without the owner's permission.

## 7. Branches

1. **One study, one branch.** Each study has its own branch, `research/<direction>/<study>`, started from the current `main`. A
   direction has no permanent branch: its accepted state is on `main`.
2. **Shared documents.** Changes to the programme-wide documents and the register go in a separate small branch,
   `docs/<topic>`. A study branch changes only its own folder, unless the owner approves otherwise.
3. **Entry into `main`.** By a pull request with the owner's approval. Entry raises no status. Negative results enter as well
   (principle 7).
4. **History.** Merge with a merge commit, without squash or rebase, so that the commit of `PLAN.md` stays visible before the
   results and cited commits keep their identifiers.
5. **After the merge.** Delete the branch. A stopped study is first recorded with its reason. A branch whose commits are cited
   and are not on `main` is kept.
