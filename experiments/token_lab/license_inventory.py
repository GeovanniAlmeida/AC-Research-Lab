"""Inventory actual installed distribution license metadata and texts."""
import importlib.metadata as md
import hashlib
import json
from pathlib import Path
def main():
    rows=[]
    for name in ("tiktoken","regex","requests","charset-normalizer","idna","urllib3","certifi"):
        d=md.distribution(name)
        files=[]
        for f in d.files or []:
            if ".dist-info/" in str(f) and any(x in f.name.lower() for x in ("license","licence","copying","notice")):
                p=Path(d.locate_file(f))
                if p.is_file():
                    files.append({"path":str(f),"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"text":p.read_text(errors="replace")})
        rows.append({"name":name,"version":d.version,"expression":d.metadata.get("License-Expression"),"license":d.metadata.get("License"),"files":files})
    print(json.dumps(rows,ensure_ascii=False))
    print("License evidence inventory complete; manual qualification required")
if __name__=="__main__":
    main()
