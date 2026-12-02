# ACR — evidence gates

Status: proposed sequence; direction authorized, gate advancement not authorized. ACR proceeds independently of ARM/ASA/Engineering, subject to common SRES governance. No calendar commitments.

| Gate | Work | Required exit evidence |
|---|---|---|
| ACR0 | Prior art and scope | Primary-source register; closest-work comparison by claim; definitions and conflicts; negative results; independent review |
| ACR1 | Mathematical design | Task and transition semantics, acceptance and resource model, model class, limits, countermodels, proof obligations; reviewer-approved scope |
| ACR2 | Formal verification | Machine-checked bounded-profile results where justified, assumptions/dependencies/trusted base, reproduction commands, adverse models and independent semantic review |
| ACR3 | Experimental design | Frozen architecture variants, baselines, independent oracle, telemetry, estimands, power and stopping rules, risk/cost and disclosure authorization |
| ACR4 | Controlled pilot | Isolated trial logs, calibration, measurement feasibility, null/adverse cases, budget accounting; changes versioned and reviewed before confirmation |
| ACR5 | Confirmatory experiment | Repeated resource-matched trials, ablations, uncertainty, interaction analysis and held-out task/model tests |
| ACR6 | Independent replication and synthesis | Replication or documented inability, reviewer findings, limits of transfer, accepted/rejected/narrowed claims |
| ACR7 | Transfer | Owner-approved recommendations to ARM/ASA/Engineering and independent candidate applications; no automatic normative change |

ACR0 is the proposed first work package. It does not close SRES R0 or advance any other gate. ACR1/ACR3 can be iterated after evidence, but no confirmatory protocol may be changed silently. No production skills or runtime implementation in this foundation package.
