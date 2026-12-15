#!/usr/bin/env python3
"""Decrypt (or encrypt, for testing) weekly/josh.enc, the file the jukebox writes for Claude's weekly picks.

The jukebox seals {ratings, taste} with AES-256-GCM. The key comes from a passphrase with PBKDF2-SHA256 (200,000 rounds,
16-byte salt); the IV is 12 bytes; everything is base64 in a small JSON wrapper:
  {"v":1,"kdf":"pbkdf2-sha256","iter":200000,"salt":"…","iv":"…","ct":"…"}
WebCrypto's AES-GCM output is the ciphertext with the 16-byte tag on the end, which is what AESGCM here expects.

  WEEKLY_PASS=… python3 scripts/weekly_crypt.py open weekly/josh.enc        # prints the JSON
  WEEKLY_PASS=… python3 scripts/weekly_crypt.py seal in.json > weekly/josh.enc   # for tests
  WEEKLY_PASS=… python3 scripts/weekly_crypt.py open weekly/history.enc     # the lifetime history (gzipped inside: "gz":1)
Needs: pip install cryptography
"""
import base64, gzip, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def key(passphrase, salt, iters):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=iters).derive(passphrase.encode())


def open_file(path, passphrase):
    w = json.load(open(path))
    salt, iv, ct = (base64.b64decode(w[k]) for k in ("salt", "iv", "ct"))
    raw = AESGCM(key(passphrase, salt, int(w.get("iter", 200000)))).decrypt(iv, ct, None)
    return json.loads(gzip.decompress(raw) if w.get("gz") else raw)


def seal_bytes(raw, passphrase, gz=False):
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(key(passphrase, salt, 200000)).encrypt(iv, raw, None)
    b = lambda x: base64.b64encode(x).decode()
    w = {"v": 1, "kdf": "pbkdf2-sha256", "iter": 200000, "salt": b(salt), "iv": b(iv), "ct": b(ct)}
    if gz:
        w["gz"] = 1
    return json.dumps(w)


def seal(obj, passphrase):
    return seal_bytes(json.dumps(obj).encode(), passphrase)


if __name__ == "__main__":
    pw = os.environ.get("WEEKLY_PASS", "")
    if len(sys.argv) != 3 or sys.argv[1] not in ("open", "seal") or not pw:
        sys.exit("usage: WEEKLY_PASS=… weekly_crypt.py open|seal FILE")
    if sys.argv[1] == "open":
        print(json.dumps(open_file(sys.argv[2], pw), indent=1, ensure_ascii=False))
    else:
        print(seal(json.load(open(sys.argv[2])), pw))
