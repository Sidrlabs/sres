"""Predeclared E2 experiments. Order of verdicts: P1, P2, P3_M, P3_T, P3_E."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREFIX = "SresFixture."
CLASSICAL_LIB = "Stdlib.Logic.Classical_Prop"
CLASSIC = CLASSICAL_LIB + ".classic"
CLASSIC_TYPE = "forall P : Prop, P \\/ ~ P"
P, F, I, E = "PASS", "FAIL", "INCONCLUSIVE", "EMPTY"


def case(source=None, expected=(P, P, P, P, P), *,
         target="t", extra=(), inventory=None, **options):
    build = list(extra)
    if source:
        build.append((source, PREFIX + source))
    return dict(build=build,
                inventory=inventory if inventory is not None else
                [PREFIX + source] if source else [],
                targets=[PREFIX + source + "." + target] if target else [],
                expected=expected, **options)


CASES = {
    "K01": case("Closed"),
    "K02": case("Opaque", (F, F, P, P, P), witness=("AX_OR_ADM", PREFIX + "Opaque.a")),
    "K02-direct": case("Direct", (F, F, P, P, P), witness=("AX_OR_ADM", PREFIX + "Direct.a")),
    "K02-import": case("Transit", (P, F, P, P, P), extra=[("Opaque", PREFIX + "Opaque")],
                       witness=("AX_OR_ADM", PREFIX + "Opaque.a")),
    "K03": case("Admitted", (F, F, P, P, P), witness=("AX_OR_ADM", PREFIX + "Admitted.l")),
    "K04": case("Guard", (P, P, F, F, P), witness=("GUARD", PREFIX + "Guard.loop")),
    "K05": case("Positive", (P, P, F, F, P), witness=("POSITIVITY", PREFIX + "Positive.bad")),
    "K06": case("Universe", (P, P, F, F, P), witness=("UNIVERSES", PREFIX + "Universe.u")),
    "K07": case("Signature"),
    "K08": case("Unused", (F, P, P, P, P)),
    "K08-self": case("Unused", (F, F, P, P, P), target="Nested.a",
                     witness=("AX_OR_ADM", PREFIX + "Unused.Nested.a")),
    "K09": case("UsesWrongClassic", (P, F, P, P, P), policy="classical", stdlib="shadow",
                extra=[("WrongClassic", CLASSICAL_LIB)], cause="TYPE_MISMATCH"),
    "K09p": case("UsesClassic", (P, F, P, P, P), policy="classical", stdlib="shadow",
                 extra=[("ReplicaClassic", CLASSICAL_LIB)], cause="PROVENANCE_MISMATCH"),
    "K10": case("Closed", (P, E, P, E, P), target=None),
    "K10-empty": case(expected=(E, E, E, E, P), target=None),
    "K11": case("Closed", (P, I, P, I, P), target="missing", cause="TARGET_NOT_FOUND"),
    "K12": case("Closed", (P, I, P, I, P), damage="syntax", cause="QUERY_ERROR"),
    "K12-build": case("Broken", (I, I, I, I, P), cause="BUILD_FAILED"),
    "K12-dep": case("MissingDep", (I, I, I, I, P), cause="DEP_MISSING"),
    "K13": case("Reals", (P, F, P, P, P), stdlib="real",
                witness=("AX_OR_ADM", "Stdlib.Reals.ClassicalDedekindReals.sig_forall_dec")),
    "K14": case("UsesClassic", stdlib="real", policy="classical",
                witness=("AX_OR_ADM", CLASSIC)),
    "K14-strict": case("UsesClassic", (P, F, P, P, P), stdlib="real",
                       witness=("AX_OR_ADM", CLASSIC)),
    "K14-unpinned": case("UsesClassic", (P, I, P, P, P), stdlib="real", policy="unbound",
                         cause="PROVENANCE_UNKNOWN"),
    "K15-unknown": case("Closed", (P, I, P, I, P), damage="unknown", cause="PARSE_INCOMPLETE"),
    "K15-truncated": case("Closed", (P, I, P, I, P), damage="truncated", cause="PARSE_INCOMPLETE"),
    "K15-missing-row": case("Closed", (P, I, P, I, P), damage="missing-row", cause="PARSE_INCOMPLETE"),
    "K15-corrupt": case("Closed", (P, I, P, I, P), damage="corrupt", cause="PARSE_INCOMPLETE"),
    "K16": case(expected=(E, E, E, E, F), target=None, flag="-impredicative-set"),
    "K17": case("Functor", (I, P, I, P, P), cause="INVENTORY_INCOMPLETE"),
    "K17-witness": case("Both", (F, E, I, E, P), target=None, cause="INVENTORY_INCOMPLETE"),
}

# All K controls on both versions except the reals characterization on the control.
CONTROL = tuple(k for k in CASES if k != "K13")
