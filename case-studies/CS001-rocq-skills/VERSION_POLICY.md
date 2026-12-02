# CS001.2 — version policy (D021, 2026-12-02)

Owner accepted the optimization proposal and continuation on 2026-12-02. This supersedes the earlier mandatory full three-version matrix before oracle freeze or scored experiments. Historical records and CI results remain unchanged.

- **Primary:** Rocq 9.3.0, latest stable when checked on 2026-12-02. Run all applicable mandatory and approved supplementary cases under frozen policies on this environment. Recheck official releases at freeze; record changes and seek explicit review before substituting a version.
- **Control:** Rocq 9.1.1. Predeclare a reduced comparison matrix covering decisive witnesses for D01–D04 and D05a, including relevant negative/clean controls, lexical versus semantic distinctions, and the independent calibration needed for every property scored on this version. E2 specifies exact cell IDs before scoring. Do not infer coverage for unexecuted cells.
- **Historical optional:** Rocq 9.1.0 only where a specific scientific question requires it (e.g. version-dependent outcome or historical reproduction). The already-started source-build attempt may finish; record its actual result. Do not repeatedly provision it or block E1 solely on it. If used, establish exact image/artifact provenance and calibrate affected properties first; no substitution.
- Rocq 9.2.0 or later releases: additional only with scientific rationale and reviewed protocol extension.

Rationale: separate language/toolchain effects from defects in version-independent shell scanning; use current stable as primary and historical control for transfer, avoid unnecessary full-factorial cost. Core and standard library versions are separate variables; these comparisons are environment-level, not causal isolation of kernel changes. No compatibility claim beyond the actual tested cells. Distinct applicable cells, missing/blocked cells and optional out-of-scope cells must be reported separately.

Automatic public smoke CI now checks 9.1.1 and 9.3.0 only. Existing 9.1.0 provisioning recipe and logs are retained for optional use. No disclosure permission, E1 acceptance, or authorization to start E2 is implied. Restricted evidence custody and independent E1 review remain required.
