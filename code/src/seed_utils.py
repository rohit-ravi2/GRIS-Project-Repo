"""Stable seeds for deterministic research rebuilds."""

import hashlib

def stable_seed(label, modulus=9999):
    """Map a label to a process-independent integer seed in [0, modulus)."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    payload = repr(label).encode("utf-8")
    return int.from_bytes(hashlib.sha256(payload).digest()[:8], "big") % modulus
