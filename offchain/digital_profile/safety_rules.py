BLOCKED_TOPICS = [
    "password",
    "private key",
    "seed phrase",
    "mnemonic",
    "authentication",
    "2fa",
    "secret",
]

def is_safe(text: str) -> bool:
    t = (text or "").lower()
    return not any(b in t for b in BLOCKED_TOPICS)
