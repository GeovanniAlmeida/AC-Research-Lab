import subprocess, sys, json, hashlib, platform, sqlite3
from pathlib import Path
root = Path(__file__).resolve().parent
results = []
for i in range(1,8):
    folder = root / f"recovery{i:02}"
    target = "test_fixed.FixedTests" if i == 7 else "test_receiver" if i == 6 else "test_recovery"
    hashes = {}
    for p in sorted(folder.glob("*.py")):
        data = p.read_bytes()
        hashes[p.name] = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    try:
        run = subprocess.run([sys.executable,"-m","unittest","-v",target],cwd=folder,capture_output=True,text=True,timeout=120)
        results.append(dict(version=i,target=target,hashes=hashes,exit=run.returncode,stdout=run.stdout,stderr=run.stderr))
    except (OSError,subprocess.TimeoutExpired) as exc:
        results.append(dict(version=i,target=target,hashes=hashes,exit=1,error=str(exc)))
print(json.dumps(dict(python=sys.version,platform=platform.platform(),sqlite=sqlite3.sqlite_version,results=results),indent=2))
sys.exit(int(any(r["exit"] for r in results)))
