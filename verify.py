#!/usr/bin/env python3
"""Verify the Pressure Points solution step by step and test alternative readings."""
from collections import Counter
from itertools import product

LINES = """Ø AAAABBIRRST AAACDEGHHHILMPRS AABCIILPTY AABDEHNNOORRSTTUY AABDORRST
AADEILPSS AADERRSUVY AADIMNTU AADMNNOT AAEEEHLNOOPRRSSTTTT AAGJRTU AAKNSS
ABBDEELOSSSU ABEEGLNSTW ABIIILNSTTY ABOW ACCGRUX ACDENO ACEILP
ACFINRRRSTTUU ACRX AEEFGIKNPRRR AEEHNV AEGHRT AEGILNRST AEHHLT AEIINST
AEILLNPSU AEQRSU AGIJLOOT AHTU AIIIIJJLNSSTTUV AIIM AIINSSSTTUX AIMMOS AIX
AMNY AORTY AST BEQSSTUU CCDNOOTU CCILR CDENOOS CEIMNOWX CEINOPRSSUX CEMRRUY
CIIMTV CORSS DIRT DNOW EEFIR EEHLTVW EEHRT EEIMSS EFL EHMO EHNORT EINN ENRT
ESTW FIRST GHIRT GIMNNOWY GO HOSTU HPU IILNOSV IPTTU IX MOO NSU OPRT SW T V""".split()
LINES = ["" if x == "Ø" else x for x in LINES]

EMOJIS = "👸 🧭 🐷 ⚽ 🎮 🖼️ 🧐 ⚾ 💻 🐉 🕹️ 🏛️ 🎶 ⭐ 🕓 ⛵ 🏜️ 🪷 ⚠️".split()

GROUPS = {
    "👸": ["MERCURY", "MAY", "TAYLOR", "DEACON"],
    "🧭": ["NORTH", "EAST", "SOUTH", "WEST"],
    "🐷": ["S", "T", "U", "V"],
    "⚽": ["BUSQUETS", "INIESTA", "XAVI", "MESSI"],
    "🎮": ["CROSS", "CIRCLE", "SQUARE", "TRIANGLE"],
    "🖼️": ["MADONNA", "SAINTSIXTUS", "SAINTBARBARA", "PUTTI"],
    "🧐": ["GO", "GOTOJAIL", "FREEPARKING", "JUSTVISITINGJAIL"],
    "⚾": ["FIRST", "SECOND", "THIRD", "HOME"],
    "💻": ["ADVERSARY", "CAPABILITY", "INFRASTRUCTURE", "VICTIM"],
    "🐉": ["HEAVEN", "EARTH", "SUN", "MOON"],
    "🕹️": ["UP", "DOWN", "LEFT", "RIGHT"],
    "🏛️": ["NORTHPORTALESTATES", "BLUEPLAINS", "PALISADES", "NORTHEASTBOUNDARY"],
    "🎶": ["VIOLINS", "DOUBLEBASSES", "PERCUSSION", "CONDUCTOR"],
    "⭐": ["ACRUX", "GACRUX", "MIMOSA", "IMAI"],
    "🕓": ["TWELVE", "THREE", "SIX", "NINE"],
    "⛵": ["BOW", "STERN", "PORT", "STARBOARD"],
    "🏜️": ["WYOMING", "KANSAS", "NEWMEXICO", "UTAH"],
    "🪷": ["HIMACHALPRADESH", "GUJARAT", "WESTBENGAL", "TAMILNADU"],
    "⚠️": ["HEALTH", "FIRE", "INSTABILITY", "SPECIAL"],
}


def diff(word, bank):
    """Return ('=',''), ('+',x) or ('-',x) if bank is word with one letter added/removed."""
    w, b = Counter(word), Counter(bank)
    if w == b:
        return ("=", "")
    extra, missing = b - w, w - b
    if sum(extra.values()) == 1 and not missing:
        return ("+", next(iter(extra)))
    if sum(missing.values()) == 1 and not extra:
        return ("-", next(iter(missing)))
    return None


def candidates(word):
    return [(i, d) for i, bank in enumerate(LINES) if (d := diff(word, bank))]


print("STEP 1  entries:", len(LINES), "(75 printed + Ø)")
print("STEP 2  emoji clues:", len(EMOJIS))
print("STEP 3  76 / 19 =", len(LINES) / len(EMOJIS))

# Step 3/4: find every valid assignment of items to distinct lines
options = {g: [candidates(w) for w in ws] for g, ws in GROUPS.items()}
for g, opts in options.items():
    for w, o in zip(GROUPS[g], opts):
        if not o:
            print("  NO MATCH:", g, w)

solutions = []


def search(gi, used, acc):
    if gi == len(EMOJIS):
        solutions.append(dict(acc))
        return
    g = EMOJIS[gi]
    for combo in product(*options[g]):
        idx = [c[0] for c in combo]
        if len(set(idx)) < 4 or used & set(idx):
            continue
        tags = [c[1][0] for c in combo]
        if sorted(tags) != ["+", "-", "=", "="]:   # step 4 rule
            continue
        acc[g] = combo
        search(gi + 1, used | set(idx), acc)
        del acc[g]


search(0, set(), {})
print("STEP 3  lines used by groups: all 76 covered" if solutions and
      len({c[0] for s in solutions[:1] for g in s.values() for c in g}) == 76 else "")
print("STEP 4  valid assignments (one +, one -, two exact per group):", len(solutions))

reads = set()
for s in solutions:
    plus = "".join(next(c[1][1] for c in s[g] if c[1][0] == "+") for g in EMOJIS)
    minus = "".join(next(c[1][1] for c in s[g] if c[1][0] == "-") for g in EMOJIS)
    reads.add((plus, minus))
for p, m in reads:
    print("  added  :", p)
    print("  removed:", m)
