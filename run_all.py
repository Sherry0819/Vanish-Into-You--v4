from pathlib import Path
import subprocess, sys

def run(cmd):
    print("\n$ " + " ".join(cmd))
    subprocess.check_call(cmd)

def main():
    # 1) Digital profile
    run([sys.executable, "offchain/digital_profile/pipeline.py", "--input", "data/sample/example_texts_en.txt"])
    # 2) Style writer demo
    run([sys.executable, "offchain/digital_profile/style_writer.py", "--profile", "reports/persona_profile.json",
         "--text", "Thank you for remembering me. Please take care of each other"])
    # 3) Encrypt + release + unlock
    run([sys.executable, "offchain/encryption/encrypt_bundle.py", "--in", "data/sample/legacy_bundle.json",
         "--out", "data/sample/legacy_bundle.enc"])
    run([sys.executable, "offchain/integration/simulate_release_event.py", "--out", "reports/release_event.json"])
    run([sys.executable, "offchain/integration/unlock_from_event.py", "--event", "reports/release_event.json",
         "--enc", "data/sample/legacy_bundle.enc", "--out", "reports/legacy_bundle.decrypted.json"])
    print("\nAll done. Check reports/")

if __name__ == "__main__":
    main()
