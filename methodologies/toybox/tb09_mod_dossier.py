#!/usr/bin/env python3
"""TOYBOX 09 — Modular Reduction: Word Census, Retraction-Section Triple & Self-Application.

PART A  Lexical & mathematical function census across active repository files.
PART B  The retraction / section-fiber / complement triple on b*x = m*q + y.
PART C  Self-application (x mod m) mod m == x mod m and divisor-refinement nesting.
PART D  Residue-role classification of the (7, 10) structural constants modulo 7, 10, 9, 3.

Architectural invariants:
  - Evaluation Order: Reduce `x mod m1` BEFORE `mod m2` ONLY when `m2 | m1`; otherwise
    `(x mod m1) mod m2` injects a wraparound defect `(m1 mod m2) * floor(x / m1)`.
  - Minimal Interface: `(x mod m)` retains `1` residue in `0..m-1`; full `x` requires
    adjoining quotient `q = floor(x / m)` (`x == m * q + (x mod m)`).
"""
from __future__ import annotations

import collections
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXT = {".md", ".txt", ".tsv", ".py"}
SKIP_PARTS = {"Claude outputs", "_extract", ".director", "notes_v15", "__pycache__"}


def corpus():
    for f in sorted(ROOT.rglob("*")):
        if any(part in SKIP_PARTS for part in f.parts) or f.name == "AGENTS.md":
            continue
        if f.suffix in EXT and f.is_file():
            try:
                yield f, f.read_text(encoding="utf-8", errors="replace")
            except Exception:
                pass


print("=" * 86)
print("PART A - LEXICAL & FUNCTION CENSUS")
print("=" * 86)

MODWORDS = [
    "modulus", "moduli", "modular", "modularity", "module", "modulo", "mod",
    "modify", "modification", "modified", "mode", "modal", "modality",
    "model", "modelling", "moderate", "modulate", "modulation", "demodulat",
    "commodity", "accommodat", "morph", "morphism", "morphology", "mole",
    "modest", "modern", "commode", "remodel",
]
FUNCS = [
    "floor", "ceil", "mod", "gcd", "lcm", "cos", "sin", "tan", "log", "exp", "sqrt",
    "pi", "phi", "zeta", "sigma", "tau", "mu", "nu", "rho", "psi", "chi", "abs",
    "lift", "norm", "deg", "ord", "val", "frac", "round", "trunc",
]

mw = collections.Counter()
mw_files = collections.defaultdict(set)
fn = collections.Counter()
nfiles = 0
for f, t in corpus():
    nfiles += 1
    low = t.lower()
    for w in MODWORDS:
        c = len(re.findall(r"\b" + w, low))
        if c:
            mw[w] += c
            mw_files[w].add(str(f))
    for w in FUNCS:
        c = len(re.findall(r"\b" + w + r"\s*\(|\b" + w + r"\b", low))
        if c:
            fn[w] += c

print(f"active files scanned: {nfiles}\n")
print("mod-rooted words:")
for w, c in mw.most_common(12):
    print(f"   {w:<16}{c:>7}  in {len(mw_files[w]):>3} files")
print("\nfunction / operator constellation (top 15):")
for w, c in fn.most_common(15):
    print(f"   {w:<10}{c:>8}")

print()
print("=" * 86)
print("PART B - RETRACTION, SECTION FIBER & MODULAR COMPLEMENT")
print("=" * 86)
m = 7
print("Three coupled operations on x -> (q, y) with b*x = m*q + y:")
print("   proj  reduce     x |-> x mod m          idempotent retraction onto {0..m-1}")
print("   lift  fiber      y |-> y + k*m          inverse-image coset over representative y")
print("   comp  reflect    y |-> (m - y) mod m    additive negation involution on Z/mZ")
print()
proj = lambda x: x % m
lift = lambda y, k: y + k * m
comp = lambda x: (m - x) % m
xs = list(range(m))
print("   x         ", xs)
print("   proj(x)   ", [proj(x) for x in xs])
print("   lift(x,1) ", [lift(x, 1) for x in xs])
print("   comp(x)   ", [comp(x) for x in xs])
print()
assert all(proj(lift(x, k)) == x for x in xs for k in range(4))
assert any(lift(proj(lift(x, 2)), 0) != lift(x, 2) for x in xs)
assert all(comp(comp(x)) == x for x in xs)
assert all(proj(comp(x)) == comp(proj(x)) for x in xs)
print("   proj o lift == identity on {0..m-1} : True")
print("   lift o proj != identity (forgets k) : True")
print("   comp o comp == identity             : True")
print("   proj o comp == comp o proj          : True")

print()
print("=" * 86)
print("PART C - SELF-APPLICATION (x mod m) mod m & REFINEMENT NESTING")
print("=" * 86)
idem_ok = all((x % m) % m == x % m for x in range(200))
assert idem_ok and (m % m == 0)
print(f"   (x mod m) mod m == x mod m  for all x : {idem_ok}")
print("   -> mod is an idempotent projection whose image equals its fixed-point set.")
print(f"   m mod m = {m % m} -> the modulus maps to zero in its own residue ring.")
print()
print("   nesting two moduli: (x mod m1) mod m2 == x mod m2  iff  m2 | m1")
for m1, m2 in [(70, 7), (70, 10), (70, 14), (70, 3), (21, 7), (21, 5)]:
    ok = all((x % m1) % m2 == x % m2 for x in range(300))
    assert ok == (m1 % m2 == 0)
    print(f"      m1={m1:3d} m2={m2:3d}  divides={m1 % m2 == 0}  identity holds={ok}")

print()
print("=" * 86)
print("PART D - RESIDUE CLASSIFICATION OF (7, 10) CONSTANTS")
print("=" * 86)
CONST = {
    "m": 7, "b": 10, "p": 6, "beta": 3, "b-m": 3, "b-1": 9, "2(b-1)": 18,
    "Q genus": 27, "2Q": 54, "2pQ": 324, "mp": 42, "m^2": 49, "m(m-1)/2": 21,
    "2m-3": 11, "m+1": 8, "2^m": 128, "W": 142857, "b^p-1": 999999,
    "Frobenius": 53, "b^2": 100, "2p": 12, "(m+1)/2": 4, "m-2": 5,
}
print(f"   {'constant':<12}{'value':>9}{'mod 7':>7}{'mod 10':>8}{'mod 9':>7}{'mod 3':>7}")
for k, v in CONST.items():
    print(f"   {k:<12}{v:>9}{v%7:>7}{v%10:>8}{v%9:>7}{v%3:>7}")
print()
byres = collections.defaultdict(list)
for k, v in CONST.items():
    byres[v % 7].append(k)
print("   grouped by residue mod m=7:")
for r in range(7):
    print(f"      {r}: {', '.join(byres[r]) if byres[r] else '-'}")
print()
print("   Residue 0 mod 7 isolates whole-period multiples; residue 3 isolates base-shear quantities.")
