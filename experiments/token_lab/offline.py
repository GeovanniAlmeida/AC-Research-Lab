"""Exercise tokenizer with network requests disabled after cache warmup."""
import os
import socket
import tempfile
import runpy
from pathlib import Path
import tiktoken

def main():
    with tempfile.TemporaryDirectory() as cache:
        os.environ["TIKTOKEN_CACHE_DIR"] = cache
        for name in ("cl100k_base", "o200k_base"):
            tiktoken.get_encoding(name)
        assert len(list(Path(cache).iterdir())) >= 2
        # Fresh interpreter prevents in-memory encodings from masking cache failures.
        import subprocess
        script = """
import socket, runpy
def blocked(*args, **kwargs):
    raise RuntimeError('Network disabled for offline test')
socket.socket.connect = blocked
socket.create_connection = blocked
runpy.run_path('experiments/token_lab/regression.py', run_name='__main__')
"""
        subprocess.run([__import__("sys").executable, "-c", script], check=True, env=os.environ.copy())
        print("Offline cached tokenizer regression passed")
if __name__ == "__main__":
    main()
