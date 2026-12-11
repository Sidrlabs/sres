# Rocq dependency analysis and agent result assurance

Draft for owner review. The proposal continues CS001 through SRES
Engineering and uses ARM to test whether its assurance methods transfer.
ASA supplies the case evidence and evaluates how agent tools use it.

| Level | Programme and deliverable | Review question |
| --- | --- | --- |
| U1 · Rocq Skills | ASA completes the existing CS001 case. Use its contract, regression cases, review findings and support boundaries once accepted. | Does the repair satisfy its stated guarantees for the selected profile? |
| U2 · Rocq dependency analysis | A new SRES Engineering case develops a standalone analyser of compiled Rocq dependencies. CS001 is the proposed first consumer. | Can the analyser recover the expected dependency paths and identify incomplete coverage on independently checked objects? |
| U3 · Assurance of agent results | ARM tests a proposed method on new tasks. ASA evaluates how tools and agents apply the same checks in practice. | Does the proposed method reduce unwarranted acceptance on tasks beyond CS001 at a comparable cost? |

## U2 scope and evidence

The first prototype would accept exact pinned full `.vo` objects and
explicit targets under a recorded Rocq 9.3.0 runtime and reviewed input
profile. It would report the target and artifact identity, reached
declarations, a stored path for each confirmed assumption, and explicit
gaps that prevent a complete result. Its dependency relation follows
references in stored terms and metadata. Minimal assumption sets
under conversion, additional Rocq versions and additional artifact
generators are separate research questions.
[CS001 case plan](../../case-studies/CS001-rocq-skills/PLAN.md)

Keep dependency extraction and policy evaluation as separate
interfaces. The analyser supplies records with their provenance and
coverage. A caller such as Rocq Skills applies its policy and derives
the verdict. Decide the first output schema and whether inventory is
part of the initial prototype in the case brief. Start with the target
operation.

For a U2 pilot, freeze two evidence sets before execution. Reuse
accepted CS001 cases for regressions and have a separate reviewer
prepare new objects for validation. Score exact assumption identity,
object provenance, reachability paths and coverage on both sets.
Include a reachable assumption, an unrelated assumption, and an
unsupported or unavailable dependency. Keep independently verified
partial findings. Validate the expected paths by native checker and
compiled-object inspection where each is applicable. The independent
checks must establish which claim each source supports.

## U3 transfer hypothesis

Requiring artifact identity and provenance, explicit coverage, and an
independent acceptance check may reduce the fraction of incorrect
results that agents accept. Treat this as a candidate intervention
related to ARM-H03 and ARM-H05. A first transfer test could use
independently adjudicated software change tasks outside Rocq, including
one case with stale or incomplete evidence. Match model, tool access
and effort budget with an ordinary agent workflow. Compare unwarranted
acceptance, missed correct results and review cost under a predeclared
scoring rule. Freeze the task set and comparator before running, and
retain null and adverse outcomes. The pilot would test the combined
intervention. Attributing gains to individual checks would require a
separate comparison.
[ARM charter](../arm/CHARTER.md#initial-candidate-hypotheses) ·
[ASA evaluation scope](CHARTER.md#evidence-and-evaluation)

## Decisions before launch

- **U2 case.** Once the owner accepts a U1 evidence baseline, agree on
  the initial U2 scope, the evidence available for reuse and the
  independent review plan. Assign a case ID and place the case under
  `case-studies/` for its brief, evidence and acceptance record.
- **U3 pilot.** Review the candidate intervention through ARM and select
  an independently judged task set before authorizing a comparison.
  Planning can proceed while the U2 scope is under review.
- **Repository and release.** Keep the proposal and case in SRES.
  Revisit repository boundaries when U2 has independent consumers or
  needs a separate release lifecycle. Start implementation and
  publication under their respective owner authorizations.
