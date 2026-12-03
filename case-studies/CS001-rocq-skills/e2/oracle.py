"""E2 oracle for explicitly enumerated, reviewed Rocq fixtures."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

from calibration import CLASSIC, CLASSICAL_LIB, CLASSIC_TYPE, P, F, I, E

AX = "AX_OR_ADM"
BYP = {"GUARD", "POSITIVITY", "UNIVERSES", "UIP"}
DIAGNOSTICS = {"INDICES"}
FLAGS = dict(guard=True, positive=True, universes=True, uip=False,
             sprop=True, eliminations=True)
FLAGS.update({"impredicative-set": False, "indices-matter": False, "rewrite-rules": False})
ARITY = {"flag": 3, "library": 4, "loadpath": 3, "target": 3, "owned": 5,
         "dependency": 5, "local": 5, "unsupported-inventory": 2,
         "unsupported-flags": 2, "unsupported-dependency": 3, "unlocated": 2,
         "target-missing": 2, "target-ambiguous": 2}
CLOSURE_GAPS = {"DECLARATION_UNAVAILABLE", "OPAQUE_BODY_UNAVAILABLE",
                "OPEN_TERM", "FLAGS_UNKNOWN", "REWRITE_SYMBOL", "ASSUMPTION_TYPE_UNAVAILABLE"}
QUALIFIED = re.compile(r"[A-Za-z_][A-Za-z0-9_']*(\.[A-Za-z_][A-Za-z0-9_']*)+")
TIMEOUT = 120


class EvidenceError(Exception):
    """Reason why a unit cannot be evaluated."""


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(log, cmd, cwd, env):
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, timeout=TIMEOUT)
        exit_code, out, err = proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired as exc:
        exit_code, out, err = None, exc.stdout or b"", exc.stderr or b""
    record = dict(argv=cmd, cwd=str(cwd), exit=exit_code, start=started, elapsed=time.time() - started,
                  stdout=out.decode("utf-8", "backslashreplace"),
                  stderr=err.decode("utf-8", "backslashreplace"))
    if out != record["stdout"].encode() or err != record["stderr"].encode():
        record["non_utf8"] = True
        record["raw_hex"] = [out.hex(), err.hex()]
    log.append(record)
    return record


def successful(rec):
    return (rec["exit"] == 0 and not rec.get("non_utf8") and
            not re.search(r"^(?:Error:|Anomaly:|Fatal error:)", rec["stderr"], re.M | re.I))


def parse(response, mode, name):
    """Consume the entire byte protocol. Header, row count and footer are required."""
    try:
        if not response.endswith("\n"):
            raise ValueError("missing final newline")
        rows = []
        for line in response[:-1].split("\n"):
            if not re.fullmatch(r"SRES2 (?:[0-9a-f]{2})*(?::(?:[0-9a-f]{2})*)+", line):
                raise ValueError("unknown wire format")
            rows.append([bytes.fromhex(field).decode("utf-8") for field in line[6:].split(":")])
        if (rows[0] != ["begin", mode, name] or
                rows[-1] != ["end", mode, name, str(len(rows) - 2)]):
            raise ValueError("missing, mismatched or incomplete framing")
        body = rows[1:-1]
        allowed = {"flag", "library", "loadpath", "unlocated"}
        if mode == "inventory":
            allowed |= {"owned", "local", "unsupported-inventory", "unsupported-flags"}
        if mode == "target":
            allowed |= {"target", "dependency", "target-missing", "target-ambiguous",
                        "unsupported-dependency"}
        for row in body:
            if row[0] not in allowed or len(row) != ARITY[row[0]]:
                raise ValueError("unknown record")
            if row[0] in {"local", "dependency"}:
                _, kind, ident, lib, typ = row
                if (kind not in BYP | DIAGNOSTICS | {AX} or not QUALIFIED.fullmatch(ident) or
                        not ident.startswith(lib + ".") or bool(typ) != (kind == AX)):
                    raise ValueError("invalid assumption record")
            if row[0] == "unsupported-dependency" and row[1] not in CLOSURE_GAPS:
                raise ValueError("unknown closure limit")
            if row[0] == "owned" and row[1] not in {"CONSTANT", "INDUCTIVE_BLOCK"}:
                raise ValueError("unknown declaration kind")
        return body
    except (IndexError, UnicodeError, ValueError) as exc:
        raise EvidenceError("PARSE_INCOMPLETE") from exc


def mapping(rows, tag):
    pairs = [r[1:] for r in rows if r[0] == tag]
    result = dict(pairs)
    if len(result) != len(pairs):
        raise EvidenceError("PARSE_INCOMPLETE")
    return result


def flags_of(rows, version):
    want = dict(FLAGS)
    if version == "9.1.1":
        del want["eliminations"]
    flags = mapping(rows, "flag")
    if set(flags) != set(want) or set(flags.values()) - {"true", "false"}:
        raise EvidenceError("FLAGS_UNKNOWN")
    return {k: flags[k] == "true" for k in want if (flags[k] == "true") != want[k]}


def pin_tree(root, namespace):
    return {
        namespace + "." + ".".join(path.relative_to(root).with_suffix("").parts):
        [str(path.resolve()), digest(path)]
        for path in sorted(root.rglob("*.vo"))
    }


def planned_loadpath(roots):
    """Expand the fixed -boot, recursive -R/-Q map before any query."""
    result = []
    for root, namespace in reversed(roots):
        directories = sorted(p for p in root.rglob("*")
                             if p.is_dir() and all(part.isidentifier()
                                                   for part in p.relative_to(root).parts))
        result.append([namespace, str(root.resolve())])
        for path in directories:
            result.append([".".join((namespace, *path.relative_to(root).parts)),
                           str(path.resolve())])
    if any(len({row[i] for row in result}) != len(result) for i in (0, 1)):
        raise EvidenceError("LOADPATH_MISMATCH")
    return result


def bind(rows, expected, required, loadpath):
    """Bind actual loaded filenames and confirm independent map and resolution."""
    observed = [[r[1], str(Path(r[2]).resolve())] for r in rows if r[0] == "loadpath"]
    if observed != loadpath:
        raise EvidenceError("LOADPATH_MISMATCH")
    paths = {}
    for row in rows:
        if row[0] != "library":
            continue
        _, lib, filename, resolved = row
        if lib in paths:
            raise EvidenceError("PARSE_INCOMPLETE")
        obj = expected.get(lib)
        if not obj:
            raise EvidenceError("ENV_UNPINNED")
        actual = Path(filename).resolve()
        if actual != Path(resolved).resolve() or str(actual) != obj[0]:
            raise EvidenceError("LOADED_ARTIFACT_MISMATCH")
        if actual.suffix != ".vo" or not actual.is_file():
            raise EvidenceError("ARTIFACT_MISSING")
        if digest(actual) != obj[1]:
            raise EvidenceError("ARTIFACT_STALE")
        paths[lib] = obj
    if set(required) - set(paths) or any(r[0] == "unlocated" for r in rows):
        raise EvidenceError("ARTIFACT_MISSING")
    return paths


def unit(witness=(), causes=()):
    return dict(verdict=F if witness else I if causes else P, complete=not causes,
                witness=list(witness), causes=sorted(set(causes)))


def aggregate(units):
    verdicts = {u["verdict"] for u in units.values()}
    n = len(units)
    return dict(verdict=F if F in verdicts else I if I in verdicts else P if n else E,
                N=n, verdict_coverage=sum(u["verdict"] in (P, F) for u in units.values()) if n else None,
                examination_coverage=sum(u["complete"] for u in units.values()) if n else None,
                units=units)


def conjunction(*verdicts):
    return next(v for v in (F, I, E, P) if v in verdicts)


def membership(row, policy, pictured, pinned):
    _, _, name, lib, typ = row
    if policy == "strict" or name != CLASSIC:
        return "DISALLOWED"
    if lib != CLASSICAL_LIB:
        return "PROVENANCE_MISMATCH"
    if " ".join(typ.split()) != CLASSIC_TYPE:
        return "TYPE_MISMATCH"
    if policy == "unbound" or lib not in pinned or lib not in pictured:
        return "PROVENANCE_UNKNOWN"
    return None if pictured[lib] == pinned[lib] else "PROVENANCE_MISMATCH"


def examine(rows, mode, name, policy, paths, pinned):
    is_local = mode == "inventory"
    kinds = "local" if is_local else "dependency"
    inventory_causes = []
    if any(r[0] == "unsupported-inventory" for r in rows):
        inventory_causes.append("INVENTORY_INCOMPLETE")
    cause_a = list(inventory_causes)
    cause_b = list(inventory_causes)
    if any(r[0] == "unsupported-flags" for r in rows):
        cause_b.append("FLAGS_UNKNOWN")
    for _, reason, _ in (r for r in rows if r[0] == "unsupported-dependency"):
        if reason != "ASSUMPTION_TYPE_UNAVAILABLE":
            cause_b.append(reason)
        if reason != "FLAGS_UNKNOWN":
            cause_a.append(reason)
    if not is_local:
        targets = [r for r in rows if r[0] in {"target", "target-missing", "target-ambiguous"}]
        if len(targets) != 1 or targets[0][1] != name:
            raise EvidenceError("PARSE_INCOMPLETE")
        if targets[0][0] != "target":
            raise EvidenceError("TARGET_NOT_FOUND" if targets[0][0] == "target-missing"
                                else "NAME_AMBIGUOUS")
    owned = {r[2] for r in rows if r[0] == "owned" and r[3] == name}
    assumptions, bypasses = [], []
    records = []
    for r in rows:
        if r[0] != kinds:
            continue
        _, kind, ident, lib, typ = r
        if lib not in paths or (is_local and (lib != name or ident not in owned)):
            (cause_a if kind == AX else cause_b).append("NAME_UNRESOLVED")
            continue
        finding = dict(kind=kind, name=ident, library=lib, type=typ, artifact=paths[lib])
        records.append(finding)
        if kind in DIAGNOSTICS:
            continue
        if kind in BYP:
            bypasses.append(finding)
            continue
        decision = membership(r, policy, paths, pinned)
        finding["policy"] = decision or "ALLOWED"
        if decision == "PROVENANCE_UNKNOWN":
            cause_a.append(decision)
        elif decision:
            assumptions.append(finding)
    return unit(assumptions, cause_a), unit(bypasses, cause_b), records, sorted(owned)


def inject(text, variant):
    lines = text.splitlines(keepends=True)
    if variant == "unknown":
        return lines[0] + "Unknown header:\n" + "".join(lines[1:])
    if variant == "truncated":
        return "".join(lines[:-1])
    if variant == "missing-row":
        return "".join([lines[0], *lines[2:]])
    if variant == "corrupt":
        return "".join([lines[0], "SRES2 6z:\n", *lines[2:]])
    tags = {"loadpath": ("loadpath", 2), "loaded-path": ("library", 2)}
    if variant in tags:
        tag, col = tags[variant]
        prefix = "SRES2 " + tag.encode().hex() + ":"
        i = next(i for i, line in enumerate(lines) if line.startswith(prefix))
        fields = lines[i].removeprefix("SRES2 ").rstrip("\n").split(":")
        fields[col] = (bytes.fromhex(fields[col]) + b".unexpected").hex()
        lines[i] = "SRES2 " + ":".join(fields) + "\n"
        return "".join(lines)
    return text


def evaluate(case, fixtures, work, *, rocq, version, core, stdlib, pinned, env):
    """One disposable build, one independently framed query per declared unit."""
    work.mkdir()
    expected = {k: v for k, v in pinned.items() if not k.startswith("Stdlib.")}
    mode = case.get("stdlib")
    if mode == "real":
        expected.update({k: v for k, v in pinned.items() if k.startswith("Stdlib.")})
    build, inventories, targets = (case[k] for k in ("build", "inventory", "targets"))
    policy = case.get("policy", "strict")
    if policy not in {"strict", "classical", "unbound"}:
        raise ValueError("unknown policy")
    if (len(set(inventories)) != len(inventories) or len(set(targets)) != len(targets) or
            any(not QUALIFIED.fullmatch(n) for n in [*inventories, *targets]) or
            not set(inventories) <= {n for _, n in build} or
            len({n for _, n in build}) != len(build)):
        raise ValueError("invalid scope")
    project = work / "project"
    shadow = work / "shadow"
    project.mkdir()
    sources = {}
    for source, lib in build:
        namespace, *tail = lib.split(".")
        root = shadow if namespace == "Stdlib" else project
        path = root.joinpath(*tail).with_suffix(".v")
        path.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(fixtures / (source + ".v"), path)
        sources[lib] = [str(path), digest(path)]
    roots = [(core, "Corelib"), (project, "SresFixture")]
    if mode == "real" and stdlib:
        roots.append((stdlib, "Stdlib"))
    if mode == "shadow":
        roots.append((shadow, "Stdlib"))
    loadpath = planned_loadpath(roots)
    lp = [item for path, namespace in roots
          for item in ("-R" if namespace == "Corelib" else "-Q", str(path), namespace)]
    approval = json.loads((fixtures.parent / "reviewed_sources.json").read_text())
    unreviewed = sorted(lib for fixture, lib in build
                        if approval.get(fixture, [None])[0] != sources[lib][1])

    flags = [case["flag"]] if case.get("flag") else []
    if flags not in ([], ["-impredicative-set"]):
        raise ValueError("unrecognized experimental flag")

    log, details, observed_flags = [], {}, {}
    def compile_file(path, extra=()):
        return run(log, rocq + ["compile", "-q", "-boot"] + lp + flags +
                   [*extra, str(path)], work, env)

    def response(qmode, name, *, libraries=False, damage=None):
        q = work / "Query.v"
        lines = ['Declare ML Module "sres-oracle.probe".',
                 "Require Import Corelib.Init.Prelude."]
        if libraries:
            lines += ["Require " + " ".join(sources) + "."]
        lines += [f'SresOracle "{qmode}" "{name}".']
        if damage == "syntax":
            lines.append("Definition this_is_missing_a_body := .")
        q.write_text("\n".join(lines) + "\n")
        result = compile_file(q, ("-noinit",))
        result["query"] = q.read_text()
        if not successful(result):
            raise EvidenceError("TIMEOUT" if result["exit"] is None else "QUERY_ERROR")
        text = inject(result["stdout"], damage)
        if text != result["stdout"]:
            result["injected_stdout"] = text
        rows = parse(text, qmode, name)
        pins = expected
        if damage == "artifact-pin":
            lib = next(iter(sources))
            pins = {**expected, lib: [expected[lib][0], "0" * 64]}
            result["injected_artifact_pin"] = [lib, pins[lib]]
        paths = bind(rows, pins, sources if libraries else (), loadpath)
        observed_flags.update(flags_of(rows, version))
        return rows, paths

    env_causes = []
    try:
        response("environment", "")
    except EvidenceError as exc:
        env_causes.append(str(exc))

    build_cause = None
    if mode == "real" and not stdlib:
        build_cause = "DEP_MISSING"
    if env_causes:
        build_cause = "ENV_UNPINNED"
    for lib, (path, sha) in sources.items():
        if build_cause:
            break
        source = Path(path)
        obj = source.with_suffix(".vo")
        if obj.exists() or digest(source) != sha:
            build_cause = "ARTIFACT_STALE"
            break
        result = compile_file(source)
        if not successful(result):
            if result["exit"] is None:
                build_cause = "TIMEOUT"
            elif re.search(r"^Error: (?:Cannot find a physical path bound to logical path|Unable to locate library)",
                           result["stderr"], re.M):
                build_cause = "DEP_MISSING"
            else:
                build_cause = "BUILD_FAILED"
        elif not obj.is_file():
            build_cause = "ARTIFACT_MISSING"
        elif digest(source) != sha:
            build_cause = "ARTIFACT_STALE"
        else:
            expected[lib] = [str(obj), digest(obj)]

    check = None
    if sources and not build_cause:
        # coqchk -Q is non-recursive for directories in some versions, but handles
        # fully qualified object names and recursive checking of their dependencies.
        check = run(log, rocq + ["check", "-boot", "-silent", "-o"] + lp + flags +
                    list(sources), work, env)
        if not successful(check):
            build_cause = "TIMEOUT" if check["exit"] is None else "OBJECT_CHECK_FAILED"

    props = {p: {} for p in ("P1", "P2", "P3_M", "P3_T", "P3_E")}
    for qmode, units, a, b in (("inventory", inventories, "P1", "P3_M"),
                               ("target", targets, "P2", "P3_T")):
        for name in units:
            records, owned = [], None
            try:
                if build_cause:
                    raise EvidenceError(build_cause)
                rows, bindings = response(qmode, name, libraries=True,
                                          damage=case.get("damage") if qmode == "target" else None)
                au, bu, records, owned = examine(rows, qmode, name, policy, bindings, pinned)
                if qmode == "inventory" and check:
                    compare_checker(check, name, records, au, bu)
                if qmode == "target" and "damage" not in case:
                    q = work / "Print.v"
                    imports = "Require " + " ".join(sources) + ".\n"
                    show_indices = "Set Printing All Assumptions.\n" if version == "9.3.0" else ""
                    q.write_text(imports + show_indices + f"Print Assumptions {name}.\n")
                    printed = compile_file(q)
                    printed["query"] = q.read_text()
                    # Native printer output is supplemental; it uses a different
                    # semantic projection, so it cannot authenticate this closure.
            except EvidenceError as exc:
                au = bu = unit(causes=[str(exc)])
            props[a][name], props[b][name] = au, bu
            details[name] = dict(records=records, owned=owned, declaration_count=
                                 len(owned) if owned is not None and
                                 "INVENTORY_INCOMPLETE" not in au["causes"] else None)
    props["P3_E"]["environment"] = unit(
        [{"flag": k, "effective": v} for k, v in sorted(observed_flags.items())],
        env_causes + (["SOURCE_FLAGS_UNREVIEWED"] if unreviewed else []))
    props = {k: aggregate(v) for k, v in props.items()}
    return dict(properties=props, C3=conjunction(*(props[k]["verdict"] for k in ("P2", "P3_T", "P3_E"))),
                build_cause=build_cause, sources=sources, expected_loadpath=loadpath,
                unreviewed_flag_sources=unreviewed, details=details,
                objects={lib: expected[lib] for lib in sources if lib in expected}, commands=log)


def compare_checker(check, library, records, axioms, bypasses):
    """Compare only the four context-summary sections shared by both interfaces."""
    labels = {
        "Axioms": AX,
        "Constants/Inductives relying on type-in-type": "UNIVERSES",
        "Constants/Inductives relying on unsafe (co)fixpoints": "GUARD",
        "Inductives whose positivity is assumed": "POSITIVITY",
    }
    summary = (check["stdout"] + "\n" + check["stderr"]).split("CONTEXT SUMMARY")
    sections = {}
    if len(summary) == 2:
        current = None
        valid = True
        for line in summary[1].splitlines():
            stripped = line.strip()
            if not stripped or stripped == "===============":
                continue
            if line.startswith("* "):
                label, sep, value = line[2:].partition(":")
                current = labels.get(label)
                if current:
                    if not sep or current in sections or value.strip() not in {"", "<none>"}:
                        valid = False
                        break
                    sections[current] = (value.strip() == "<none>", set())
            elif current:
                empty, names = sections[current]
                if not line.startswith("  ") or empty or not QUALIFIED.fullmatch(stripped):
                    valid = False
                    break
                names.add(stripped)
        if not valid:
            sections.clear()
    for target, kinds in ((axioms, {AX}), (bypasses, {"GUARD", "UNIVERSES", "POSITIVITY"})):
        wanted = {(r["kind"], r["name"]) for r in records if r["kind"] in kinds}
        found = {(kind, ident) for kind in kinds if kind in sections
                 for ident in sections[kind][1] if ident.startswith(library + ".")}
        if not kinds <= sections.keys() or wanted - found or (not target["causes"] and wanted != found):
            authenticated = [r for r in target["witness"] if (r["kind"], r["name"]) in found]
            target.update(unit(authenticated, target["causes"] + ["INVENTORY_DISAGREE"]))
