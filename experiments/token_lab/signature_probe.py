"""Synthetic feasibility probe, not production signing or independent custody."""
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

def run(*args, expected=True):
    result = subprocess.run(["openssl", *map(str, args)], capture_output=True, timeout=15)
    if (result.returncode == 0) != expected:
        raise RuntimeError("Unexpected OpenSSL result: " + str(args[0]))
    return result

def main():
    with TemporaryDirectory() as tmp:
        p = Path(tmp)
        key, pub, wrong, wrongpub = [p / n for n in ("key.pem","pub.pem","wrong.pem","wrongpub.pem")]
        msg, sig = p / "message", p / "signature"
        for private, public in ((key,pub),(wrong,wrongpub)):
            run("genpkey","-algorithm","ED25519","-out",private)
            run("pkey","-in",private,"-pubout","-out",public)
        msg.write_bytes(b"synthetic license policy")
        run("pkeyutl","-sign","-rawin","-inkey",key,"-in",msg,"-out",sig)
        def verify(public, expected=True):
            run("pkeyutl","-verify","-rawin","-pubin","-inkey",public,"-in",msg,"-sigfile",sig,expected=expected)
        verify(pub)
        verify(wrongpub,False)
        print("Rejected wrong public key")
        msg.write_bytes(b"altered synthetic policy")
        verify(pub,False)
        print("Rejected altered message")
        msg.write_bytes(b"synthetic license policy")
        data = sig.read_bytes()
        sig.write_bytes(bytes([data[0]^1])+data[1:])
        verify(pub,False)
        print("Rejected altered signature")
        sig.write_bytes(data)
        verify(pub)
        # Synthetic trust registry; not a production revocation mechanism.
        import hashlib
        def fingerprint(public):
            return hashlib.sha256(public.read_bytes()).hexdigest()
        revoked = {fingerprint(pub)}
        def trusted_verify(public):
            if fingerprint(public) in revoked:
                raise ValueError("Revoked key")
            verify(public)
        try:
            trusted_verify(pub)
        except ValueError:
            print("Rejected revoked key")
        else:
            raise RuntimeError("Revoked key accepted")
        # Rotate to a separately generated synthetic replacement key.
        run("pkeyutl","-sign","-rawin","-inkey",wrong,"-in",msg,"-out",sig)
        trusted_verify(wrongpub)
        verify(pub,False)
        print("Synthetic key rotation passed")
        print("Ed25519 synthetic probe passed; no independent custody")
if __name__ == "__main__":
    main()
