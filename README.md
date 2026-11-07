# Pressure Points — anagram puzzle solver

Python tools for solving a "Pressure Points" puzzle: 75 alphabetized letter banks plus `Ø`, 19 emoji clues, and an answer enumeration of (11 12).

## Approach

1. **Anagram every bank** (`anagram_solver.py`). Each word is indexed by its sorted letters, so a bank looks up instantly. For each bank the script reports exact anagrams, words formed by removing one letter (`+1`) and words needing one more letter (`-1`), ranked by word frequency.
2. **Split long banks into phrases** (`phrase_solver.py`). This is a recursive 1–3 word decomposition with optional ±1 letter slack. It finds entries like `NORTHEAST BOUNDARY`.
3. **Verify the grouping** (`verify.py`). The 76 entries form 19 groups of four, one per emoji, and each group is something arranged in a diamond (compass points, baseball bases, PlayStation buttons…). The script searches every assignment of group items to letter banks and keeps only those where each group has exactly one item with an extra letter and one with a missing letter. Exactly one assignment survives. Read in emoji order:
   - extra letters: `NEWEST ROUGH EXCHANGE`
   - missing letters: `LEUVEN GHENT BRUSSELS`
4. **Test rival themes** (`rival_themes.py`). This checks alternative groupings, such as SATB choir, Four Corners states and card suits, against the banks.

## Status

**Solved — answer accepted: ANTWERPSCHE DIAMANTKRING** (11 12).

Leuven, Ghent and Brussels are three corners of the Flemish Diamond, with Antwerp the missing fourth. "Newest rough exchange" points to Antwerp's youngest bourse (1929), which is also the only one dedicated to rough diamonds. The code checks the anagram and grouping mechanics. The theme and group choices were made by hand.

## Usage

```bash
pip install -r requirements.txt
python3 anagram_solver.py            # all built-in banks -> stdout
python3 anagram_solver.py banks.txt  # one bank per line
python3 phrase_solver.py AABDEHNNOORRSTTUY
python3 verify.py
python3 rival_themes.py
```

`anagram_results.txt` is a saved run of `anagram_solver.py`.
