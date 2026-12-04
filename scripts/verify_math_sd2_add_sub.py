#!/usr/bin/env python3
"""Independent arithmetic and counting checks for the hard questions in topic 2."""

import csv
import itertools
from pathlib import Path

CSV = (Path(__file__).resolve().parents[1] / "docs/kurikulum/kelas-02-sd/bank-soal/matematika"
       / "02-penjumlahan-dan-pengurangan-sampai-100/impor.csv")

with CSV.open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

def answer(row):
    return row[row["kunci"].lower()]

hard = [row for row in rows if row["kesulitan"] == "sulit"]
assert len(hard) == 40

# Second reading of the easier tiers: answer list transcribed from the worked solutions.
easy_medium = [
    37, 47, 50, 73, 48, 62, 20, 76, 60, 9, 30, 70, 47, 50, 58,
    53, 50, 80, 25, 90, 36, 61, 75, 1, 68, 39, 90, 19, 70, 43,
    65, 46, 33, 61, 50, 40, 26, 37, 82, 45, 47, 58, 26, 74, 63,
    33, 53, 70, "Satu bilangan naik 2 dan yang lain turun 2", 73, 39,
    81, 48, 70, 51, 75, 49, "Satu puluhan dari 8 + 7", 17, 35,
]
assert len(easy_medium) == 60
for position, (row, value) in enumerate(zip(rows[:60], easy_medium), 1):
    assert answer(row) == str(value), f"Answer mismatch in row {position}"

expected = [
    (78 + 14) // 2,
    100 // 2 + 12,
    sum(range(1, 14)),
    next(n + 6 for n in range(2, 30, 2) if sum(range(n, n + 8, 2)) == 68),
    (12 + 2) // 2,
    (18 - 4) // 2,
    (94 + 10) // 2,
    next(c for a in range(1, 97) for b in range(1, 97) for c in [b + 18]
         if b == a + 12 and a + b + c == 96),
    10 * (4 + 3) + 2 + 1,
    10 * (2 + 4) + 0 + 6,
    sum(a <= b and a + b == 60 for a in range(10, 51) for b in range(10, 51)),
    sum(a < b and a + b == 100 for a in range(10, 100, 10) for b in range(10, 100, 10)),
    sum(a + b == 30 for a in range(10, 21, 2) for b in range(10, 21, 2)),
    next(x for x in range(100) if 34 + x == 72 - x),
    sum(55 <= 37 + x <= 65 and 55 <= 83 - x <= 65 for x in range(100)),
    24 - 5 - 7,
    next(x for x in range(30) if 34 + x == 56 - x + 6),
    sum(10 <= n < 100 and n - sum(map(int, str(n))) == 54 for n in range(10, 100)),
    sum(n < rev and n + rev == 99 for n in range(10, 100)
        for rev in [10 * (n % 10) + n // 10] if rev >= 10),
    sum(30 < 10 * a + b < 50 and (10 * a + b) % 2 == 0
        for a in range(1, 6) for b in range(1, 6) if a != b),
    (50 - 17) + (60 - (42 - 17)),
    len({sum(group) for group in itertools.combinations((10, 20, 30, 40), 2)}),
    next(n for n in range(20) if sum(range(n, n + 4)) == 82),
    next(a for a in range(81) if 80 - a + 10 == a - 10 + 12),
    100 - (58 - 14 + 9),
    sum(a < b and a + b == 60 for a in range(20, 41, 2) for b in range(20, 41, 2)),
    sum(a < b and a + b == 54 for a in (12, 18, 24, 30, 36, 42)
        for b in (12, 18, 24, 30, 36, 42)),
    sum(sum(group) == 90 for group in itertools.combinations((10, 20, 30, 40, 50), 3)),
    len(((10, 10, 10), (10, 20), (20, 10))),
    sum(10 * a + 20 * b == 50 for a in range(6) for b in range(3)),
    next(n for n in range(10, 100) for rev in [10 * (n % 10) + n // 10]
         if rev >= 10 and n + rev == 88 and n - rev == 18),
    (90 - 18) // 2 + 6 + 7,
    sum(a < b and a + b == 100 and a % 10 == b % 10
        for a in range(10, 100) for b in range(10, 100)),
    65 + 17 - 48,
    90 // 3 + 3,
    next(a for a in range(83) if 82 - a + 9 == a - 9 + 4),
    next(x for x in range(81) if x + 22 == 80 - x),
    60 - (90 - 50),
    sum(a < b and a + b == sum(range(1, 10)) - 35
        for a in range(1, 10) for b in range(1, 10)),
    next(x for x in range(101) if x + 18 > 70 and x - 12 < 45),
]

assert len(expected) == 40
errors = [(i, actual, str(value)) for i, (row, value) in enumerate(zip(hard, expected), 61)
          if (actual := answer(row)) != str(value)]
if errors:
    raise SystemExit(f"Hard-answer mismatches: {errors}")
print("Verified 60 easy/medium answers against worked solutions and 40 hard answers "
      "by independent arithmetic/counting; mismatches: 0")
