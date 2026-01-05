from __future__ import annotations

import argparse
from pathlib import Path
from cryptography.fernet import Fernet

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--enc", required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    key = Path(args.key).read_text(encoding="utf-8").strip().encode("utf-8")
    f = Fernet(key)
    dec = f.decrypt(Path(args.enc).read_bytes())
    Path(args.out).write_bytes(dec)
    print(f"Decrypted to: {args.out}")

if __name__ == "__main__":
    main()
