# -*- coding: utf-8 -*-
"""Pam3uk Stream - veri paketi kodlama araci (AES-256-CBC, SHA-256 turetilmis anahtar).

Kullanim:
  python tools/encrypt.py --in data.json --out channel/channels.enc
  python tools/encrypt.py --decrypt --in channel/channels.enc --out data.json

Anahtar: PAM3UK_KEY ortam degiskeni veya _private/key.txt (depoya girmez).
Cikti bicimi: PAM3UK_ENC_V1: + Base64(16 bayt rastgele IV || AES-256-CBC(PKCS5, SHA-256(anahtar)))
"""
import argparse, base64, hashlib, os, secrets
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

PREFIX = "PAM3UK_ENC_V1:"
HERE = os.path.dirname(os.path.abspath(__file__))
KEYFILE = os.path.join(HERE, "..", "_private", "key.txt")


def get_key():
    env = os.environ.get("PAM3UK_KEY")
    if env:
        return env.strip()
    return open(KEYFILE, encoding="utf-8").read().strip()


def encrypt(plaintext: str, key: str) -> str:
    iv = secrets.token_bytes(16)
    k = hashlib.sha256(key.encode("utf-8")).digest()
    ct = AES.new(k, AES.MODE_CBC, iv).encrypt(pad(plaintext.encode("utf-8"), 16))
    return PREFIX + base64.b64encode(iv + ct).decode("ascii")


def decrypt(blob: str, key: str) -> str:
    if not blob.strip().startswith(PREFIX):
        return blob
    raw = base64.b64decode(blob.strip()[len(PREFIX):].strip())
    k = hashlib.sha256(key.encode("utf-8")).digest()
    return unpad(AES.new(k, AES.MODE_CBC, raw[:16]).decrypt(raw[16:]), 16).decode("utf-8")


def main():
    ap = argparse.ArgumentParser(description="Pam3uk Stream veri paketi kodlayici/cozucu")
    ap.add_argument("--in", dest="src", required=True, help="girdi dosyasi")
    ap.add_argument("--out", dest="dst", required=True, help="cikti dosyasi")
    ap.add_argument("--decrypt", action="store_true", help="kodlanmis dosyayi coz")
    a = ap.parse_args()
    data = open(a.src, encoding="utf-8").read()
    key = get_key()
    result = decrypt(data, key) if a.decrypt else encrypt(data, key)
    os.makedirs(os.path.dirname(os.path.abspath(a.dst)), exist_ok=True)
    open(a.dst, "w", encoding="utf-8").write(result)
    print("OK:", a.dst, len(result), "karakter")


if __name__ == "__main__":
    main()
