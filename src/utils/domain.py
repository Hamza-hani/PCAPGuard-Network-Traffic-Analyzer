
import math
import re

DOMAIN_RE = re.compile(r"^[a-z0-9.-]+$", re.I)

def shannon_entropy(s: str) -> float:
    if not s:
        return 0.0
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    n = len(s)
    ent = 0.0
    for c in freq.values():
        p = c / n
        ent -= p * math.log2(p)
    return ent

def normalize_domain(d: str) -> str:
    return (d or "").strip().lower().rstrip(".")

def looks_like_domain(d: str) -> bool:
    d = normalize_domain(d)
    return bool(d) and DOMAIN_RE.match(d) is not None and "." in d
