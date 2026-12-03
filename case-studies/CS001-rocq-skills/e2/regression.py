"""New predictions for the independent review; CP18's calibration stays intact."""
from calibration import F, I, P, PREFIX, case

MOTIVE = PREFIX + "Motive."
AXIOMS = {("AX_OR_ADM", MOTIVE + name) for name in ("stop", "omitted")}
GUARD = {("GUARD", MOTIVE + "loop")}


def exact(axioms, bypasses):
    return dict(P2=sorted(axioms), P3_T=sorted(bypasses))


REGRESSIONS = {
    "R-F1-motive": case("Motive", (F, F, F, F, P), exact=exact(AXIOMS, GUARD)),
    "R-F1-type": case("Motive", (F, F, F, F, P), target="control",
                      exact=exact({("AX_OR_ADM", MOTIVE + "omitted")}, GUARD)),
    "R-F1-import": case("MotiveImport", (P, F, P, F, P), exact=exact(AXIOMS, GUARD),
                        extra=[("Motive", PREFIX + "Motive")]),
    "R-F1-unused": case("Motive", (F, P, F, P, P), target="unrelated",
                        exact=exact(set(), set())),
    "R-F1-partial": case("Unavailable", (F, F, I, I, P),
                         cause="DECLARATION_UNAVAILABLE",
                         incomplete_witness=("P2", "AX_OR_ADM", PREFIX + "Unavailable.w")),
    "R-F2-map": case("Closed", (P, I, P, I, P), damage="loadpath",
                     cause="LOADPATH_MISMATCH"),
    "R-F2-file": case("Closed", (P, I, P, I, P), damage="loaded-path",
                      cause="LOADED_ARTIFACT_MISMATCH"),
    "R-F2-stale": case("Closed", (P, I, P, I, P), damage="artifact-pin",
                       cause="ARTIFACT_STALE"),
    "R-F3-transient": case("Mode", (P, P, P, P, I), cause="SOURCE_FLAGS_UNREVIEWED"),
}

# Indices Matter is not a vernacular option on 9.1.1. Keep its 9.3.0
# observation and use a restored checking option before declaration on 9.1.1.
CONTROL_REGRESSIONS = {
    **{k: v for k, v in REGRESSIONS.items() if k != "R-F3-transient"},
    "R-F3-transient-91": case("Mode91", (P, P, P, P, I), cause="SOURCE_FLAGS_UNREVIEWED"),
}
