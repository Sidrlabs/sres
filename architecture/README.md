# Provisional repository map

This layout is an organizational scaffold, not an accepted system architecture.

- research/: external and internal research.
- methodology/: definitions and methodological model.
- protocols/: executable-in-principle workflow contracts.
- skills/: portable agent skill packages (future).
- verification/: optional formalisation, assumptions and proof reports.
- benchmarks/: frozen task sets, metrics and evaluation plans.
- experiments/: run manifests, observations and reproduction steps.
- case-studies/: authorized pilot evidence.
- decisions/: owner-approved decisions and open questions.
- references/: evidence register and bibliography.

Proposed scientific/engineering separation: research/arm/ contains the ARM charter and future research artefacts; methodology/ holds accepted or explicitly candidate models; protocols/ and skills/ hold operational counterparts; benchmarks/, experiments/ and case-studies/ form the shared evaluation laboratory. Each implementation should link to its method version and evidence status. Final module boundaries remain an A0 decision.

ASA adds research/asa/ (programme charter, methods and evidence), case-studies/CS001-rocq-skills/ (first case with checkpoints and fixtures), and future assurance protocols/skills only after applicable gates. Share ARM evidence conventions and Engineering implementation infrastructure without conflating case findings with general guarantees.

Candidate separation: normative methodology, implementation adapters and evaluation must remain distinguishable. R0/R1 findings may change this layout through an ADR.
