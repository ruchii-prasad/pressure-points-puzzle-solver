#!/usr/bin/env python3
"""Multi-word anagram search (1-3 words) with optional +/-1 letter slack.

Usage: python3 phrase_solver.py BANK [BANK ...]
"""
import sys
from collections import Counter, defaultdict
from string import ascii_lowercase
from wordfreq import top_n_list, zipf_frequency

MIN_Z = 2.5
words = [w for w in top_n_list("en", 300_000) if w.isalpha() and w.isascii() and len(w) >= 2]
by_key = defaultdict(list)
for w in words:
    by_key["".join(sorted(w))].append(w)
keys = list(by_key)
zf = {w: zipf_frequency(w, "en") for w in words}


def best(k):
    ws = sorted(by_key[k], key=lambda w: -zf[w])
    return ws[0] if ws and zf[ws[0]] >= MIN_Z else None


def fits(c, total):
    return not (c - total)


def decompose(key, max_words=3):
    total = Counter(key)
    cands = [k for k in keys if len(k) <= len(key) and fits(Counter(k), total) and best(k)]
    cands.sort(key=len, reverse=True)
    out = []

    def rec(rem, start, picked):
        rk = "".join(sorted(rem.elements()))
        if not rk:
            out.append(picked)
            return
        if len(picked) == max_words - 1:
            if rk in by_key and best(rk):
                out.append(picked + [rk])
            return
        for i in range(start, len(cands)):
            k = cands[i]
            ck = Counter(k)
            if fits(ck, rem):
                rec(rem - ck, i, picked + [k])

    rec(total, 0, [])
    scored = []
    for p in out:
        ws = [best(k) for k in p]
        scored.append((min(zf[w] for w in ws) + 0.3 * sum(len(k) for k in p) / len(p), " ".join(ws)))
    return [s for _, s in sorted(scored, reverse=True)]


def variants(key):
    yield key, ""
    for ch in sorted(set(key)):
        yield key.replace(ch, "", 1), f"+{ch}"
    for ch in ascii_lowercase:
        yield "".join(sorted(key + ch)), f"-{ch}"


if __name__ == "__main__":
    for bank in sys.argv[1:]:
        key = "".join(sorted(bank.lower()))
        print(f"\n== {bank}")
        res = []
        for k, tag in variants(key):
            for p in decompose(k, 3 if len(k) <= 12 else 2)[:5]:
                res.append((tag, p))
        exact = [p for t, p in res if not t][:10]
        print("  exact:", exact)
        print("  off-by-one:", [f"{p} ({t})" for t, p in res if t and len(p.split()) == 1][:15])
