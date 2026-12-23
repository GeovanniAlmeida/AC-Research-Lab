"""Experimental license gate; commercial distribution remains blocked."""
import hashlib
import importlib.metadata as md
import json
from pathlib import Path
import sys
from copy import deepcopy

POLICY = Path(__file__).with_name("license-policy.json")
EXPECTED = {"tiktoken", "regex", "requests", "charset-normalizer", "idna", "urllib3", "certifi"}

def validate(policy, observed, commercial=False):
    if policy["schema"] != 1 or policy["commercial_release"] != "blocked":
        raise ValueError("Unsupported policy")
    packages = policy["packages"]
    if len(packages) != len(EXPECTED) or {p["name"] for p in packages} != EXPECTED:
        raise ValueError("Unexpected policy package set")
    if set(observed) != EXPECTED:
        raise ValueError("Unexpected installed package set")
    for p in packages:
        actual = observed[p["name"]]
        expected = {f["path"]: f["sha256"] for f in p["files"]}
        if not expected or len(expected) != len(p["files"]):
            raise ValueError("Invalid license evidence")
        if actual != (p["version"], p["expression"], expected):
            raise ValueError("License evidence mismatch: " + p["name"])
    if commercial:
        raise ValueError("Commercial distribution blocked")

def inventory():
    result = {}
    for d in md.distributions():
        name = d.metadata["Name"].lower().replace("_", "-")
        if name == "pip":
            continue  # bootstrap tooling, not a product dependency
        if name in result:
            raise ValueError("Duplicate distribution")
        files = {}
        for f in d.files or []:
            if ".dist-info/" in str(f) and any(x in f.name.lower() for x in ("license","licence","copying","notice")):
                p = Path(d.locate_file(f))
                if p.is_file():
                    files[str(f)] = hashlib.sha256(p.read_bytes()).hexdigest()
        result[name] = (d.version, d.metadata.get("License-Expression"), files)
    return result

def load_policy(path):
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    policy = load_policy(POLICY)
    observed = inventory()
    validate(policy, observed)
    for kind in ("unknown", "version", "hash", "missing", "commercial"):
        bad = deepcopy(observed)
        name = "tiktoken"
        v, e, files = bad[name]
        if kind == "unknown": bad["unknown"] = ("1", None, {})
        if kind == "version": bad[name] = ("invalid", e, files)
        if kind == "hash": files[next(iter(files))] = "0" * 64
        if kind == "missing": del bad[name]
        try:
            validate(policy, bad, commercial=kind == "commercial")
        except ValueError:
            print("Rejected:", kind)
        else:
            raise RuntimeError("Unexpected acceptance: " + kind)
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "policy.json"
        for kind in ("absent", "corrupt", "invalid_schema"):
            if kind == "corrupt":
                path.write_text("{", encoding="utf-8")
            if kind == "invalid_schema":
                invalid = deepcopy(policy)
                invalid["schema"] = 999
                path.write_text(json.dumps(invalid), encoding="utf-8")
            try:
                validate(load_policy(path), observed)
            except (OSError, ValueError, KeyError, TypeError):
                print("Rejected policy:", kind)
            else:
                raise RuntimeError("Unexpected policy acceptance: " + kind)
    print("Experimental license gate passed; commercial distribution blocked")

if __name__ == "__main__":
    main()
