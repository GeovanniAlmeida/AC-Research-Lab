"""Compare pinned wheel digests with PyPI release metadata and query OSV."""
import json
import pathlib
import urllib.request

def request(url, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type":"application/json","User-Agent":"AC-Research-Lab/1"})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.load(response)

def main():
    lock = pathlib.Path(__file__).with_name("requirements-linux-cp312.lock")
    findings = []
    for line in lock.read_text().splitlines():
        spec, digest = line.split(" --hash=sha256:")
        name, version = spec.split("==")
        metadata = request(f"https://pypi.org/pypi/{name}/{version}/json")
        matches = [x["filename"] for x in metadata["urls"] if x["digests"]["sha256"] == digest]
        if not matches:
            raise RuntimeError(f"PyPI digest mismatch: {name}")
        result = request("https://api.osv.dev/v1/query", {"package":{"name":name,"ecosystem":"PyPI"},"version":version})
        findings.append({"package":name,"version":version,"pypi_digest_match":True,"files":matches,"osv_ids":[v["id"] for v in result.get("vulns",[])],"license_expression":metadata["info"].get("license_expression"),"license_classifiers":[c for c in metadata["info"].get("classifiers",[]) if c.startswith("License ::")]})
    print(json.dumps(findings, indent=2))
    if any(row["osv_ids"] for row in findings):
        raise SystemExit("Known vulnerabilities reported; review required")

if __name__ == "__main__":
    main()
