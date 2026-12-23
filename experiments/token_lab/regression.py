"""Synthetic regression cases for token compaction safety."""
import json
import tiktoken
from baseline import compact

def safe_compact(text, allow_dedup=False):
    # Only deduplicate when caller explicitly declares unordered, redundant lines.
    return compact(text) if allow_dedup else text

def main():
    encodings = ["cl100k_base", "o200k_base"]
    cases = [
        ("repeated status", "status: ok\nstatus: ok", True),
        ("ordered events", "start\nstop\nstart", False),
        ("indentation", "if ready:\n    run()", False),
        ("repeated quantities", "dose 1\ndose 1", False),
        ("empty", "", False),
        ("Portuguese", "Ação pendente.\nInspeção concluída.", False),
        ("unicode", "⚠️\n安全\n", False),
        ("whitespace", "  a\n\n b ", False),
    ]
    rows = []
    for name in encodings:
        enc = tiktoken.get_encoding(name)
        for label, source, allowed in cases:
            output = safe_compact(source, allowed)
            assert allowed or output == source, label
            assert enc.decode(enc.encode(source)) == source, label
            assert safe_compact(output, allowed) == output, label
            if allowed:
                assert set(source.splitlines()) == set(output.splitlines()), label
            rows.append({"encoding":name,"case":label,"before":len(enc.encode(source)),"after":len(enc.encode(output))})
    print(json.dumps(rows, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
