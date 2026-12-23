"""Synthetic token benchmark; no API calls or user data."""
import json
import tiktoken

def compact(text):
    return "\n".join(dict.fromkeys(line.strip() for line in text.splitlines() if line.strip()))

def main():
    samples = ["status: ok\nstatus: ok\nstatus: ok", "Inspeção concluída.\nAção pendente.", ""]
    enc = tiktoken.get_encoding("cl100k_base")
    assert compact("") == ""
    assert compact("a\na\nb") == "a\nb"
    rows = []
    for text in samples:
        output = compact(text)
        before, after = len(enc.encode(text)), len(enc.encode(output))
        assert enc.decode(enc.encode(text)) == text
        rows.append(dict(before=before, after=after))
    print(json.dumps({"encoding":"cl100k_base","synthetic":True,"method":"line deduplication","results":rows}, indent=2))

if __name__ == "__main__":
    main()
