from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
from cryptography.fernet import Fernet

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", dest="out", required=True)
    ap.add_argument("--key_out", default="reports/bundle_key.txt")
    args = ap.parse_args()

    data = Path(args.inp).read_bytes()
    key = Fernet.generate_key()
    f = Fernet(key)
    enc = f.encrypt(data)

    Path(args.out).write_bytes(enc)
    Path(args.key_out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.key_out).write_text(key.decode("utf-8"), encoding="utf-8")

    print("Encrypted bundle written.")
    print(f"- enc: {args.out}")
    print(f"- key: {args.key_out} (DEMO ONLY: store securely in real systems)")

if __name__ == "__main__":
    main()
