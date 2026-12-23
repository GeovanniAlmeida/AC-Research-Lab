import hashlib,json,re,subprocess,sys
from pathlib import Path

def verify(folder, expected):
    actual={p.name:hashlib.sha1(b'blob '+str(len(b:=p.read_bytes())).encode()+b'\0'+b).hexdigest() for p in folder.glob('*.py')}
    return actual==expected

def approved(code, output, expected):
    counts=re.findall(r'^Ran (\d+) tests? in .*$',output,re.M)
    return code==0 and expected>0 and counts==[str(expected)] and output.rstrip().endswith('\nOK')

def main(root,manifest):
    if set(manifest)!={f'recovery{i:02}' for i in range(1,8)}: raise ValueError('incomplete manifest')
    if not all(verify(root/name,entry['files']) for name,entry in manifest.items()): raise ValueError('integrity mismatch')
    results=[]
    for name,entry in sorted(manifest.items()):
        target={'recovery06':'test_receiver','recovery07':'test_fixed.FixedTests'}.get(name,'test_recovery')
        p=subprocess.run([sys.executable,'-B','-m','unittest','-v',target],cwd=root/name,capture_output=True,text=True,timeout=120)
        results.append(dict(version=name,passed=approved(p.returncode,p.stderr,entry['expected']),output=p.stderr,exit=p.returncode))
    print(json.dumps(results,indent=2))
    return int(not all(r['passed'] for r in results))
if __name__=='__main__':
    sys.exit(main(Path(sys.argv[1]),json.loads(Path(sys.argv[2]).read_text())))
