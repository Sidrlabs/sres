#!/usr/bin/env python3
"""Build the Rocq probe and execute the predeclared cases with raw evidence."""
import argparse
import gzip
import json
import os
import platform
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from calibration import CASES as ORIGINAL, CONTROL, ROOT, CLASSICAL_LIB
from regression import REGRESSIONS, CONTROL_REGRESSIONS

CASES = {**ORIGINAL, **REGRESSIONS, **CONTROL_REGRESSIONS}
from oracle import digest, evaluate, pin_tree, run, successful


def require(log, cmd, cwd, env):
    result = run(log, cmd, cwd, env)
    if not successful(result):
        raise SystemExit(f"{cmd}: exit={result['exit']}\n{result['stdout']}{result['stderr']}")
    return result["stdout"].strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_id")
    parser.add_argument("--version", choices=["9.3.0", "9.1.1"], required=True)
    parser.add_argument("--switch")
    parser.add_argument("--stdlib", type=Path)
    parser.add_argument("--only", nargs="+", choices=CASES)
    args = parser.parse_args()
    if not args.run_id.isascii() or not args.run_id.replace("-", "").isalnum():
        parser.error("use an ASCII alphanumeric run ID with optional hyphens")
    if os.getuid() == 0:
        parser.error("run unprivileged")
    work = ROOT / ".work" / args.run_id
    work.mkdir(parents=True)
    (work / "tmp").mkdir()
    env = {k: os.environ[k] for k in ("PATH", "HOME", "OPAMROOT", "OPAMSWITCH") if k in os.environ}
    env.update(LC_ALL="C", TZ="UTC", TMPDIR=str(work / "tmp"), OCAMLPATH=str(work))
    prefix = ["opam", "exec", "--switch=" + args.switch, "--"] if args.switch else []
    rocq = prefix + ["rocq"]
    setup = []
    actual = require(setup, rocq + ["--version"], work, env)
    if not actual.splitlines()[0].endswith("version " + args.version):
        raise SystemExit("ENV_UNPINNED: wrong Rocq version")
    require(setup, prefix + ["ocamlc", "-version"], work, env)
    opam = ["opam", "list", "--installed", "--columns=name,version", "--color=never"]
    if args.switch:
        opam += ["--switch=" + args.switch]
    require(setup, opam, work, env)
    where = Path(require(setup, rocq + ["compile", "-where"], work, env))
    core = (where / "theories").resolve()
    stdlib = args.stdlib.resolve() if args.stdlib else (where / "user-contrib" / "Stdlib").resolve()
    if not stdlib.is_dir():
        stdlib = None
    pin = pin_tree(core, "Corelib")
    if stdlib:
        pin.update(pin_tree(stdlib, "Stdlib"))
    if "Corelib.Init.Prelude" not in pin or (stdlib and CLASSICAL_LIB not in pin):
        raise SystemExit("invalid environment pin")
    binaries = [
        require(setup, prefix + ["which", exe], work, env)
        for exe in ("rocq", "ocamlc", "ocamlopt")
    ]
    worker = where.parent / "rocq-runtime" / "rocqworker"
    if worker.is_file():
        binaries.append(str(worker))
    libroot = where.parent / "rocq-runtime"
    tools = {str(Path(p).resolve()): digest(p) for p in binaries}
    tools.update({str(p): digest(p) for p in sorted(libroot.rglob("*.cmxs"))})

    plug = work / "sres-oracle"
    plug.mkdir()
    api = "api_93.ml" if args.version == "9.3.0" else "api_91.ml"
    shutil.copyfile(ROOT / api, plug / "sres_api.ml")
    shutil.copyfile(ROOT / "probe.ml", plug / "probe.ml")
    (plug / "META").write_text('package "probe" (plugin(native) = "sres_probe.cmxs")\n')
    require(setup, prefix + ["ocamlfind", "ocamlopt", "-thread", "-w", "-11",
                             "-package", "rocq-runtime.vernac", "-shared", "-o",
                             "sres_probe.cmxs", "sres_api.ml", "probe.ml"], plug, env)
    plugin = plug / "sres_probe.cmxs"
    tools[str(plugin)] = digest(plugin)

    available = (*ORIGINAL, *REGRESSIONS) if args.version == "9.3.0" else (*CONTROL, *CONTROL_REGRESSIONS)
    chosen = args.only or available
    if not set(chosen) <= set(available) or len(set(chosen)) != len(chosen):
        parser.error("requested cases must be unique and selected for this version")
    inputs = {str(p.relative_to(ROOT)): digest(p)
              for p in sorted([*ROOT.glob("*.ml"), *ROOT.glob("*.py"), ROOT / "reviewed_sources.json",
                               *(ROOT / "fixtures").glob("*.v")])}
    evidence = dict(run_id=args.run_id, platform=platform.platform(), python=sys.version,
                    uid=os.getuid(), version=args.version, switch=args.switch,
                    library_pins=pin, tool_pins=tools, inputs=inputs,
                    launch_env={k: env[k] for k in ("LC_ALL", "TZ", "TMPDIR", "OCAMLPATH")},
                    setup=setup, results={})
    output = work / "evidence.json.gz"
    # Persist progress and raw negative outcomes even when assertions fail.
    failed = []
    for name in chosen:
        case = CASES[name]
        result = evaluate(case, ROOT / "fixtures", work / name, rocq=rocq,
                          version=args.version, core=core, stdlib=stdlib, pinned=pin, env=env)
        actual = [v["verdict"] for v in result["properties"].values()]
        reasons = {c for v in result["properties"].values() for u in v["units"].values()
                   for c in u["causes"]}
        records = [r for d in result["details"].values() for r in d["records"]]
        reasons |= {r["policy"] for r in records if "policy" in r}
        match = list(case["expected"]) == actual
        if "cause" in case:
            match &= case["cause"] in reasons
        if "witness" in case:
            match &= any((r["kind"], r["name"]) == case["witness"] for r in records)
        for prop, exact in case.get("exact", {}).items():
            units = result["properties"][prop]["units"].values()
            match &= all(u["complete"] for u in units)
            match &= {(r["kind"], r["name"]) for u in units for r in u["witness"]} == set(exact)
        if "incomplete_witness" in case:
            prop, kind, ident = case["incomplete_witness"]
            match &= any(not u["complete"] and u["verdict"] == "FAIL" and
                         any((r["kind"], r["name"]) == (kind, ident) for r in u["witness"])
                         for u in result["properties"][prop]["units"].values())
        if name.startswith("K16"):
            match &= result["C3"] == "FAIL"
        result.update(expected=case, actual=actual, predicted=bool(match))
        evidence["results"][name] = result
        if not match:
            failed.append(name)
        print(name, " ".join(actual), "MATCH" if match else "MISMATCH",
              ",".join(sorted(reasons)), flush=True)
    evidence["changed_pins"] = [p for p, h in [*(value for value in pin.values()), *tools.items()]
                                if not Path(p).is_file() or digest(p) != h]
    with gzip.open(output, "wt", encoding="utf-8") as stream:
        json.dump(evidence, stream, ensure_ascii=True, sort_keys=False, separators=(",", ":"))
    print(f"{len(chosen) - len(failed)}/{len(chosen)} matched; {output}", flush=True)
    return bool(failed or evidence["changed_pins"])


if __name__ == "__main__":
    sys.exit(main())
