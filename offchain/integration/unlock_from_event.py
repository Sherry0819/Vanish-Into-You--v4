from __future__ import annotations

import argparse
import json
from pathlib import Path

from cryptography.fernet import Fernet

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--event", required=True)
    ap.add_argument("--enc", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    ev = json.loads(Path(args.event).read_text(encoding="utf-8"))
    key_path = ev["key_pointer"]
    key = Path(key_path).read_text(encoding="utf-8").strip().encode("utf-8")

    f = Fernet(key)
    dec = f.decrypt(Path(args.enc).read_bytes())
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_bytes(dec)

    print("Unlocked from event:")
    print(f"- beneficiary: {ev.get('beneficiary')}")
    print(f"- out: {args.out}")

if __name__ == "__main__":
    main()
