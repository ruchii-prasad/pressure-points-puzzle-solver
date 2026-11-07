#!/usr/bin/env python3
"""Anagram solver for the 'Pressure Points' letter banks.

For each sorted letter bank it reports:
  exact  - words using exactly those letters
  +1     - words formed after REMOVING one letter (bank has an extra letter)
  -1     - words that need ONE MORE letter (bank is missing a letter)
  2-word - two-word phrases using exactly the letters (for long banks)

Usage:
  python3 anagram_solver.py              # solve the built-in list
  python3 anagram_solver.py banks.txt    # one letter bank per line
"""
import sys
from collections import Counter, defaultdict
from string import ascii_lowercase

from english_words import get_english_words_set
from wordfreq import top_n_list, zipf_frequency

BANKS = """AAAABBIRRST AAACDEGHHHILMPRS AABCIILPTY AABDEHNNOORRSTTUY AABDORRST
AADEILPSS AADERRSUVY AADIMNTU AADMNNOT AAEEEHLNOOPRRSSTTTT AAGJRTU AAKNSS
ABBDEELOSSSU ABEEGLNSTW ABIIILNSTTY ABOW ACCGRUX ACDENO ACEILP
ACFINRRRSTTUU ACRX AEEFGIKNPRRR AEEHNV AEGHRT AEGILNRST AEHHLT AEIINST
AEILLNPSU AEQRSU AGIJLOOT AHTU AIIIIJJLNSSTTUV AIIM AIINSSSTTUX AIMMOS AIX
AMNY AORTY AST BEQSSTUU CCDNOOTU CCILR CDENOOS CEIMNOWX CEINOPRSSUX CEMRRUY
CIIMTV CORSS DIRT DNOW EEFIR EEHLTVW EEHRT EEIMSS EFL EHMO EHNORT EINN ENRT
ESTW FIRST GHIRT GIMNNOWY GO HOSTU HPU IILNOSV IPTTU IX MOO NSU OPRT SW T V""".split()

MIN_ZIPF = 2.0      # word-frequency floor; lower it to see rarer words
MAX_SHOW = 8        # results shown per category


def build_dictionary():
    words = set(get_english_words_set(["web2", "gcide"], lower=True))
    words |= set(top_n_list("en", 200_000))
    words = {w for w in words if w.isalpha() and w.isascii()}
    index = defaultdict(set)
    for w in words:
        index["".join(sorted(w))].add(w)
    return index


def rank(words):
    scored = [(zipf_frequency(w, "en"), w) for w in words]
    scored = [s for s in scored if s[0] >= MIN_ZIPF or len(s[1]) >= 8]
    return [w for _, w in sorted(scored, reverse=True)][:MAX_SHOW]


def solve(bank, index):
    key = "".join(sorted(bank.lower()))
    out = {"exact": rank(index.get(key, []))}

    plus = []                      # bank has one extra letter
    for ch in set(key):
        k = key.replace(ch, "", 1)
        plus += [f"{w}(+{ch})" for w in index.get(k, [])]
    out["+1"] = rank_tagged(plus)

    minus = []                     # bank is missing one letter
    for ch in ascii_lowercase:
        k = "".join(sorted(key + ch))
        minus += [f"{w}(-{ch})" for w in index.get(k, [])]
    out["-1"] = rank_tagged(minus)

    if len(key) >= 8 and not out["exact"]:
        out["2-word"] = two_words(key, index)
    return out


def rank_tagged(items):
    scored = sorted(items, key=lambda s: -zipf_frequency(s.split("(")[0], "en"))
    return [s for s in scored if zipf_frequency(s.split("(")[0], "en") >= MIN_ZIPF][:MAX_SHOW]


def two_words(key, index):
    total = Counter(key)
    common = [k for k in index if len(k) >= 3 and not Counter(k) - total]
    found = []
    for k in common:
        rest = total - Counter(k)
        rk = "".join(sorted(rest.elements()))
        if len(rk) >= 3 and rk in index and k <= rk:
            a = rank(index[k])
            b = rank(index[rk])
            if a and b:
                score = zipf_frequency(a[0], "en") + zipf_frequency(b[0], "en")
                found.append((score, f"{a[0]} {b[0]}"))
    return [p for _, p in sorted(found, reverse=True)[:MAX_SHOW]]


def main():
    banks = BANKS
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            banks = [ln.strip() for ln in f if ln.strip()]
    index = build_dictionary()
    for bank in banks:
        res = solve(bank, index)
        print(f"\n{bank}")
        for cat, words in res.items():
            if words:
                print(f"  {cat:7}: {', '.join(words)}")


if __name__ == "__main__":
    main()
