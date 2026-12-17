"""Verify the bounded educational Mission 08 handoff; not scientific certification."""
from __future__ import annotations

import argparse
import ast
import collections
import hashlib
import json
import math
import pathlib
import re
import runpy
import sys

ALLOWED_IMPORTS = {"__future__", "math", "cmath", "random", "typing", "collections.abc"}
BLOCKED = {"eval", "exec", "compile", "open", "__import__", "input", "getattr", "setattr", "delattr", "globals", "locals", "breakpoint", "exit", "quit"}
EXCEPTIONS = {"ValueError", "TypeError", "KeyError"}
CONCEPT_FILES = {"concept.json", "theory.md", "learn.id.md", "derivation.md", "examples.py", "test_cases.json", "references.bib", "evidence.md"}
SHARED = {"SOURCE_REGISTRY.json", "REFERENCES.bib", "CONCEPT_DEPENDENCIES.json", "RESEARCH_SUMMARY.md", "MANIFEST.json"}

def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError(f"duplicate JSON key: {k}")
        result[k] = v
    return result

def reject(token):
    raise ValueError(f"non-JSON constant: {token}")

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique, parse_constant=reject)

def bib_keys(path):
    return re.findall(r"(?im)^\s*@\w+\s*[{(]\s*([^,\s]+)\s*,", path.read_text(encoding="utf-8"))

def load_examples(path):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    compile(tree, str(path), "exec")
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            if any(alias.name not in ALLOWED_IMPORTS for alias in node.names):
                raise ValueError("non-allowlisted import")
        elif isinstance(node, ast.ImportFrom):
            if node.level or node.module not in ALLOWED_IMPORTS:
                raise ValueError("non-allowlisted import")
        elif isinstance(node, ast.Name) and node.id in BLOCKED:
            raise ValueError("blocked name")
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr != "__name__":
            raise ValueError("blocked attribute")
    return runpy.run_path(str(path), run_name="mission08_example")

def equal(actual, expected, absolute, relative):
    if isinstance(expected, bool):
        return type(actual) is bool and actual == expected
    if isinstance(expected, int):
        return type(actual) in (int, float) and actual == expected
    if isinstance(expected, float):
        return type(actual) in (int, float) and math.isclose(actual, expected, abs_tol=absolute, rel_tol=relative)
    if isinstance(expected, list):
        return isinstance(actual, (tuple, list)) and len(actual) == len(expected) and all(equal(a, e, absolute, relative) for a, e in zip(actual, expected))
    if isinstance(expected, dict):
        return isinstance(actual, dict) and actual.keys() == expected.keys() and all(equal(actual[k], e, absolute, relative) for k, e in expected.items())
    return type(actual) is type(expected) and actual == expected

def main(root):
    evidence = read_json(root / "evidence/mission-08-integration.json")
    expected_paths = set(evidence["handoff_sha256"])
    concept_dirs = sorted((root / "concepts").iterdir())
    actual_paths = set(SHARED) | {str(f.relative_to(root)) for d in concept_dirs for f in d.iterdir() if f.is_file()}
    if len(concept_dirs) != 6 or actual_paths != expected_paths or len(actual_paths) != 53:
        raise ValueError("handoff inventory mismatch")
    for path in sorted(expected_paths):
        f = root / path
        data = f.read_bytes()
        if not data.decode("utf-8").strip() or hashlib.sha256(data).hexdigest() != evidence["handoff_sha256"][path]:
            raise ValueError(f"handoff integrity mismatch: {path}")
        if f.suffix == ".json":
            read_json(f)
    registry_keys = [s.get("citation_key", s.get("key")) for s in read_json(root / "SOURCE_REGISTRY.json")["sources"]]
    master_keys = bib_keys(root / "REFERENCES.bib")
    if len(set(master_keys)) != len(master_keys) or len(set(registry_keys)) != len(registry_keys) or set(master_keys) != set(registry_keys):
        raise ValueError("master registry/bibliography mismatch")
    all_refs = set()
    cases_seen = set()
    counts = collections.Counter()
    for d in concept_dirs:
        if {f.name for f in d.iterdir()} != CONCEPT_FILES:
            raise ValueError(f"concept file inventory mismatch: {d.name}")
        concept = read_json(d / "concept.json")
        plan = evidence["inventory"][d.name]
        if concept["id"] != plan["id"] or set(concept["prerequisites"]) != set(plan["prerequisites"]):
            raise ValueError(f"canonical inventory mismatch: {d.name}")
        refs = set(concept["references"])
        local_keys = bib_keys(d / "references.bib")
        if len(local_keys) != len(set(local_keys)) or set(local_keys) != refs or not refs <= set(master_keys):
            raise ValueError(f"concept bibliography mismatch: {d.name}")
        all_refs |= refs
        module = load_examples(d / "examples.py")
        manifest = read_json(d / "test_cases.json")
        if manifest["concept_id"] != concept["id"]:
            raise ValueError("test manifest concept mismatch")
        for case in manifest["cases"]:
            label = (concept["id"], case["id"])
            if label in cases_seen:
                raise ValueError(f"duplicate case {label}")
            cases_seen.add(label)
            expected_error = case.get("expected_exception")
            if expected_error is not None and expected_error not in EXCEPTIONS:
                raise ValueError(f"unsupported exception: {label}")
            try:
                actual = module[case["function"]](**case["input"])
            except Exception as error:
                if type(error).__name__ != expected_error:
                    raise AssertionError(f"{label}: unexpected {type(error).__name__}: {error}") from error
            else:
                if expected_error or not equal(actual, case["expected"], case.get("abs_tol", 0), case.get("rel_tol", 0)):
                    raise AssertionError(f"{label}: expected {case.get('expected', expected_error)!r}, got {actual!r}")
            counts["passed"] += 1
    if all_refs != set(master_keys) or counts["passed"] != evidence["expected_test_cases"]:
        raise ValueError("reference coverage or case count mismatch")
    print(json.dumps({"concepts": len(concept_dirs), "handoff_files": len(actual_paths), "test_cases": counts["passed"], "failed": 0, "skipped": 0, "scope": "engineering only"}, indent=2))
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=pathlib.Path)
    sys.exit(main(parser.parse_args().root))
