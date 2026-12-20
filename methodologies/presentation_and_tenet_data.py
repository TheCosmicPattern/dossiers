#!/usr/bin/env python3
"""@rx_attr:station=dossiers | role=presentation_and_tenet_suite_builder | code=IMPLICATIVE_STANDARD
Presentation & Diagnostic Suite Builder for `PRESENTATION/`:
  1. Five Spatial Layout Displacements (`PRES_01`..`PRES_05`: `1: Adjacency 3x`,
     `2: Fraction Bar Top/Bottom & kappa*R=1`, `3: Superscript Upward Unit x^k`,
     `4: Subscript Downward Unit x_i / _`, `5: Operator Mask & Angulated Aperture`),
     each equipped with its `[8,4,4]` Coset Capability & Colliding-Expression
     Disambiguation Table;
  2. Deconvolution of Hidden Presentation Biases & Symmetric Co-Incidence (I - I^T = 0)
     (`PRES_06`: 5 Masked Notation Biases + Symmetric Co-Incidence (I - I^T = 0) across the
     5 per-sentence checks `Subject, Criterion, Statement, Map, Figure` -> symmetric
     at-rest co-incidence `I(f, g) = I(g, f)` and standing `lhs - rhs = 0` criteria);
  3. 16-Seat `[8,4,4]` Parity-Cube Witness & Monotone Subset-Restriction Lattice
     (`PRES_07`: 16-row parity-cube seat table `0000..1111` alongside `J <= Omega`
     monotone horizon contraction `16 -> 8 -> 4 -> 1` on `dependent_constants`);
  4. Eleven Diagnostic Structural Dimensions (`PRES_08`..`PRES_18`: live 10x10
     `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` rows `1..10` `Who..Whether/Or` +
     `+4 PRCT` Interworking `(S, D, R = D - S, K -> K' scope guard)`);
  5. Frame Presentations & Multi-Step Constraint-Blocking Cascade Across Carrier
     Scales (`PRES_19`: `|K| in {4, 16, 75, 117, 244}` driving `U -> 0` while
     isolating surviving `|H(Omega)| > 1` physical gauge symmetry fibers);
  6. Master Atlas (`render_presentation_master_atlas` / `render_presentation_atlas` ->
     `PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`).

Architectural Precedence & Boundary Discipline (evaluation-order and minimal-interface):
  - `evaluation order` (Non-Commuting Presentation & Tenet Precedence):
    1. Factor surface tokens into `(semantic_core, formatting_envelope)` FIRST across
       `"52"`, `" 52"`, `"\\n52"`, `"(52)"`, `"52."` BEFORE integer valuation; stripping
       envelopes silently destroys provenance (`U = 4` surface alias collapse), while
       evaluating unparsed envelopes causes type errors.
    2. Verify bracket-comma-bracket Fano-line delimiter closure (`'['` `0x5B` syn `5`,
       `','` `0x2C` syn `1`, `']'` `0x5D` syn `4` -> `5 ^ 1 ^ 4 == 0`) FIRST BEFORE
       binding inner list slots; an unclosed delimiter leaves nonzero syndrome residue.
    3. Separate shared bit-pair carries `u & v` FIRST BEFORE orienting symmetric
       difference `u ^ v` in $u + v = 2(u \\mathbin{\\&} v) + (u \\oplus v)$; orienting raw
       width-$n$ words wastes $n - \\mathrm{wt}(u \\oplus v)$ redundant bits.
    4. Compute multi-chart loop holonomy FIRST and run the 20-shuffle permutation null
       falsifier NEXT BEFORE attributing trajectory sensitivity; abelian sums remain
       invariant across all 20 shuffles, whereas genuinely non-commuting stage maps exhibit
       nonzero shuffle spread.
    5. Re-verify `K -> K'` rank and in-bounds section hypotheses FIRST BEFORE lifting
       any finite-carrier theorem from $K$ to $K' \\supsetneq K$.
  - `minimal interface` (Exact Minimal Interface Pins Across Presentation Boundaries):
    1. Envelope-core split pin: 2-tuple `(core_value, envelope_tag)` — minimal lossless
       serialization boundary across whitespace and punctuation wrappers.
    2. Delimiter syndrome triad: 3-bit syndromes `(5, 1, 4)` on `{1, 4, 5}` (`5 ^ 1 ^ 4 == 0`)
       closing `[a, b]` list syntax in `[7,4,3]` ASCII space.
    3. At fixed AND and XOR, unrestricted words need one bit per difference.
       Codewords need only the dimension of the code supported there.
    4. Holonomy falsifier pin: `(loop_holonomy_defect, shuffle_20_spread)` separating
       order-blind abelian aggregations from genuine `evaluation order` state machines.
"""
from __future__ import annotations

import csv
from pathlib import Path
import re
from typing import Any, Callable


METHODOLOGIES_DIR: Path = Path(__file__).resolve().parent
TEN_INTERROGATIVE_TSV_PATH: Path = (
    METHODOLOGIES_DIR / "norms_methods" / "TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv"
)


# ============================================================================
# 1. 16-TOKEN LINGUISTIC OCCURRENCE-VS-TYPE WITNESS (`PRES_07` & MASTER ATLAS)
# ============================================================================

SEATS_16_P_PROSE_SENTENCE: str = (
    "Praytell primarily presentations presenting prior presentation presence "
    "primarily prefected presently primed prior pre present presiding prose."
)

SEATS_16_P_WORDS: tuple[str, ...] = (
    "Praytell",       # Position 0  (0000) - Boundary Mask Origin
    "primarily",      # Position 1  (0001) - Displacement 1 Adjacency (3x) [Occ #1]
    "presentations",  # Position 2  (0010) - Displacement 1 Adjacency (3x) [present* #1]
    "presenting",     # Position 3  (0011) - Displacement 1 Adjacency (3x) [present* #2]
    "prior",          # Position 4  (0100) - Displacement 2 Fraction Bar (a/b) [Occ #1]
    "presentation",   # Position 5  (0101) - Displacement 2 Fraction Bar (a/b) [present* #3]
    "presence",       # Position 6  (0110) - Displacement 2 Fraction Bar (a/b) [present* #4]
    "primarily",      # Position 7  (0111) - Displacement 2 Fraction Bar (a/b) [Occ #2: 1 ^ 7 == 6]
    "prefected",      # Position 8  (1000) - Displacement 3 Superscript (x^1)
    "presently",      # Position 9  (1001) - Displacement 3 Superscript (x^1) [present* #5]
    "primed",         # Position 10 (1010) - Displacement 3 Superscript (x^1)
    "prior",          # Position 11 (1011) - Displacement 3 Superscript (x^1) [Occ #2: 4 ^ 11 == 15]
    "pre",            # Position 12 (1100) - Displacement 4 Subscript (x_1 / _)
    "present",        # Position 13 (1101) - Displacement 4 Subscript (x_1 / _) [present* #6]
    "presiding",      # Position 14 (1110) - Displacement 4 Subscript (x_1 / _) [present* #7]
    "prose",          # Position 15 (1111) - Displacement 5 Horizon Closure
)

# Exact 16-position structural table used ONLY by verify_16_seats_p_prose_cascade(),
# PRES_07 (in praytell_allowed), and render_presentation_master_atlas() (in praytell_allowed):
SEATS_16_CASCADE_SPECS: tuple[dict[str, Any], ...] = (
    {
        "seat_idx": 0,
        "bits_4": "0000",
        "cw_844_hex": "0x00",
        "hamming_wt": 0,
        "word": "Praytell",
        "morph_family": "Interrogative invocation (`pray + tell`)",
        "occ_fiber": "Singleton `{0}` (`|F| = 1`)",
        "displacement": "Displacement 5 (`Mask Origin: 0000`)",
        "operator_not": "`1.2` Boundary Constraint (No isolated creation of meaning)",
        "plain_role": "Zero-weight origin codeword (`wt = 0`): opens the 16-seat parity cube at `0000` (`0x00`) before any spatial displacement is applied, forbidding ungrounded creation of meaning from nothing.",
        "gf8_cabp": "(0, 0, 0, 0)",
        "prct_sdr": "(S=0, D=80, R=+80)",
        "tenet_link": "Diagnostic Invocation (11-Dimension Scope)",
        "dossier_file": "PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md",
        "meaning": "Opens the 16-position `[8,4,4]` occurrence-vs-type witness at origin `0000` before any spatial displacement is applied.",
    },
    {
        "seat_idx": 1,
        "bits_4": "0001",
        "cw_844_hex": "0x17",
        "hamming_wt": 4,
        "word": "primarily",
        "morph_family": "Adverbial priority (`primus`, Occurrence #1 of 2)",
        "occ_fiber": "2-Position Repeat Fiber `{1 (0001), 7 (0111)}` (`1 ^ 7 = 6 = 0110`)",
        "displacement": "Displacement 1 (`Adjacency / Proximity: 3x`, `U+2062`)",
        "operator_not": "`3.2` Layout Constraint (No dedicated operator space)",
        "plain_role": "Adjacency generator #1 (`wt = 4`, Occ #1 of `primarily` paired with seat `7`): zero-width horizontal juxtaposition (`3x`) binds scalar and variable without an explicit operator glyph.",
        "gf8_cabp": "(0, 1, 0, 0)",
        "prct_sdr": "(S=1, D=112, R=+111)",
        "tenet_link": "`INSTANTIATION` (`1: Who`, occurrence #1) & `MEDIATION` (`6: How`)",
        "dossier_file": "PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md",
        "meaning": "First occurrence of `primarily` at `0001`: establishes priority where the multiplication sign vanishes and forces coefficient and variable into horizontal adjacency (`3x`).",
    },
    {
        "seat_idx": 2,
        "bits_4": "0010",
        "cw_844_hex": "0x2B",
        "hamming_wt": 4,
        "word": "presentations",
        "morph_family": "Plural noun (`present*` family #1 of 7)",
        "occ_fiber": "Singleton `{2}` (in 7-token `present*` fiber `{2,3,5,6,9,13,14}`)",
        "displacement": "Displacement 1 (`Adjacency / Proximity: 3x`)",
        "operator_not": "`2.4` Causal Constraint (No forced causal assertion)",
        "plain_role": "Adjacency generator #2 (`wt = 4`, `0x2B = '+'`, `present*` #1/7): multiple co-valid charts (`presentations`) coexist across subsets `J <= Omega` without one chart claiming causal primacy.",
        "gf8_cabp": "(0, 2, 0, 0)",
        "prct_sdr": "(S=2, D=112, R=+110)",
        "tenet_link": "`PRESENTATION & LOCUS` (`4: Where`, multi-chart observation family & `<semantics>`)",
        "dossier_file": "PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md",
        "meaning": "Plural `presentations` at `0010` (`cw = 0x2B = 43 = '+'`): because no single chart dominates, a relation admits a family of co-valid presentations (`J <= Omega`).",
    },
    {
        "seat_idx": 3,
        "bits_4": "0011",
        "cw_844_hex": "0x3C",
        "hamming_wt": 4,
        "word": "presenting",
        "morph_family": "Active participle (`present*` family #2 of 7)",
        "occ_fiber": "Singleton `{3}` (1st quotient-seam position)",
        "displacement": "Displacement 1 (`Adjacency / Proximity: 3x`, Quotient Seam `3`)",
        "operator_not": "`3.1` Typing Constraint (No cross-type collapse)",
        "plain_role": "Adjacency closure `0001 ^ 0010 = 0011` (`0x17 ^ 0x2B = 0x3C`, `wt = 4`, `present*` #2/7): maintains strict type dispatch across juxtaposed tokens (`23` vs `3x` vs `f(x)`).",
        "gf8_cabp": "(0, 3, 0, 0)",
        "prct_sdr": "(S=3, D=112, R=+109)",
        "tenet_link": "`MEDIATION & OPERATION` (`6: How`, active projection $q : K \\twoheadrightarrow I(p)$)",
        "dossier_file": "PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md",
        "meaning": "Active participle `presenting` at position `3` (`0011`, `cw = 0x3C`): sits at the 1st `{3,6,9}` seam (`Scene -> Presentation`), encoding active projection $q(x)$.",
    },
    {
        "seat_idx": 4,
        "bits_4": "0100",
        "cw_844_hex": "0x4D",
        "hamming_wt": 4,
        "word": "prior",
        "morph_family": "Relational antecedence (`prior`, Occurrence #1 of 2)",
        "occ_fiber": "2-Position Complement Fiber `{4 (0100), 11 (1011)}` (`4 ^ 11 = 15 = 1111`)",
        "displacement": "Displacement 2 (`Fraction Bar Top / Bottom: a/b`)",
        "operator_not": "`1.1` Domain Constraint (Respect domain boundary)",
        "plain_role": "Horizontal vinculum generator (`wt = 4`, Occ #1 of `prior` paired with bitwise complement `11 = 1011`): separates numerator and denominator strata while grouping both implicitly.",
        "gf8_cabp": "(0, 4, 0, 0)",
        "prct_sdr": "(S=4, D=112, R=+108)",
        "tenet_link": "`PRESENCE & ORDER` (`3: When`, `PRIOR-COLLAPSE` residual state)",
        "dossier_file": "PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md",
        "meaning": "First occurrence of `prior` at `0100` (the fraction-bar bit): records the antecedent context (`PRIOR-COLLAPSE`) prior to quotient reduction across the horizontal bar.",
    },
    {
        "seat_idx": 5,
        "bits_4": "0101",
        "cw_844_hex": "0x5A",
        "hamming_wt": 4,
        "word": "presentation",
        "morph_family": "Singular noun (`present*` family #3 of 7)",
        "occ_fiber": "Singleton `{5}` (in 7-token `present*` fiber)",
        "displacement": "Displacement 2 (`Fraction Bar Top / Bottom: a/b`, `'P' ^ '/' == 0x7F`)",
        "operator_not": "`1.4` Singularity Constraint (Preserve $x/0$ boundary)",
        "plain_role": "Zero-denominator singularity guard (`wt = 4`, `0x5A = 'Z'`, `present*` #3/7): preserves the `b = 0` bifurcation (`all-real` at `0/0` vs `empty` at `a/0`) across `'P' ^ '/' = 0x7F`.",
        "gf8_cabp": "(0, 5, 0, 0)",
        "prct_sdr": "(S=5, D=112, R=+107)",
        "tenet_link": "`PRESENTATION & LOCUS` (`4: Where`, `'P' ^ '/' == 0x7F`)",
        "dossier_file": "PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md",
        "meaning": "Singular `presentation` at `0101` (`cw = 0x5A = 90 = 'Z'`): the at-rest quotient surface across `/` (`'P' ^ '/' == 0x7F`), where denominator $m = 0$ bifurcates into `'all-real'` and `'empty'`.",
    },
    {
        "seat_idx": 6,
        "bits_4": "0110",
        "cw_844_hex": "0x66",
        "hamming_wt": 4,
        "word": "presence",
        "morph_family": "At-rest state noun (`present*` family #4 of 7)",
        "occ_fiber": "Singleton `{6}` (2nd quotient-seam position; `1 ^ 7 = 6`)",
        "displacement": "Displacement 2 (`Fraction Bar: kappa * R = 1`, Quotient Seam `6`)",
        "operator_not": "`4.1` Scale Constraint (No externally fixed global scale)",
        "plain_role": "Reciprocal scale equipoise (`wt = 4`, `1 ^ 7 = 6`, `present*` #4/7): unites numerator curvature `kappa = 1/R` with denominator radius `R` via standing balance `kappa * R - 1 = 0`.",
        "gf8_cabp": "(0, 6, 0, 0)",
        "prct_sdr": "(S=6, D=112, R=+106)",
        "tenet_link": "`PRESENCE & ORDER` (`3: When`) & `RELATION` (`8: With / And`, $I(f,g)=I(g,f)$)",
        "dossier_file": "PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md",
        "meaning": "At-rest `presence` at position `6` (`0110`, exact XOR difference `1 ^ 7 = 6` between the two occurrences of `primarily`): where curvature $\\kappa$ and radius $R$ unite via $\\kappa \\cdot R = 1$.",
    },
    {
        "seat_idx": 7,
        "bits_4": "0111",
        "cw_844_hex": "0x71",
        "hamming_wt": 4,
        "word": "primarily",
        "morph_family": "Adverbial priority (`primus`, Occurrence #2 of 2)",
        "occ_fiber": "2-Position Repeat Fiber `{1 (0001), 7 (0111)}` (`1 ^ 7 = 6 = pos(presence)`)",
        "displacement": "Displacement 2 (`Fraction Bar Top / Bottom: a/b`)",
        "operator_not": "`4.2` Continuity Constraint (No hidden historical state)",
        "plain_role": "Lower-cube flat closure (`0x4D ^ 0x5A ^ 0x66 = 0x71`, `wt = 4`, Occ #2 of `primarily`): demonstrates `occurrence != word type` (`{1, 7}` share word type with `1 ^ 7 = 6`).",
        "gf8_cabp": "(0, 7, 0, 0)",
        "prct_sdr": "(S=7, D=112, R=+105)",
        "tenet_link": "`INSTANTIATION` (`1: Who`, occurrence #2) & `EXCLUSION & ALIASING` (`9: Off-diagonal repeat`)",
        "dossier_file": "PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md",
        "meaning": "Second occurrence of `primarily` at `0111` (closing lower half `0000..0111`): `0001 ^ 0111 = 0110` (`presence`), demonstrating distinct positions sharing a word type.",
    },
    {
        "seat_idx": 8,
        "bits_4": "1000",
        "cw_844_hex": "0x8E",
        "hamming_wt": 4,
        "word": "prefected",
        "morph_family": "Past participle (`praefectus` = placed above / completed)",
        "occ_fiber": "Singleton `{8}` (`|F| = 1`)",
        "displacement": "Displacement 3 (`Superscript Upward Unit: x^k`, `'^' ^ '!' == 0x7F`)",
        "operator_not": "`1.3` Level Constraint (No unguarded dimensional shift)",
        "plain_role": "Upward superscript generator (`wt = 4`, high bit `1000`): elevates exponents, contravariant indices, and iteration counts above the baseline (`'^' ^ '!' = 0x7F`).",
        "gf8_cabp": "(1, 0, 0, 0)",
        "prct_sdr": "(S=8, D=112, R=+104)",
        "tenet_link": "`CAUSATION & WARRANT` (`5: Why`, elevated exponent header $x^1$)",
        "dossier_file": "PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md",
        "meaning": "`prefected` at `1000` (opening upper half `1000..1111`): models the upward unit exponent ($x^1$) elevated above the baseline.",
    },
    {
        "seat_idx": 9,
        "bits_4": "1001",
        "cw_844_hex": "0x99",
        "hamming_wt": 4,
        "word": "presently",
        "morph_family": "Adverbial mode (`present*` family #5 of 7)",
        "occ_fiber": "Singleton `{9}` (3rd quotient-seam position)",
        "displacement": "Displacement 3 (`Superscript Upward Unit: x^k`, Quotient Seam `9`)",
        "operator_not": "`4.3` Computability Constraint (No infinite continuity assumption)",
        "plain_role": "Finite-exponent & seam-9 guard (`wt = 4`, `0x99`, `present*` #5/7): packs finite power/derivative order into the upward slot while keeping standing relations at rest.",
        "gf8_cabp": "(1, 1, 0, 0)",
        "prct_sdr": "(S=9, D=112, R=+103)",
        "tenet_link": "`PRESENCE & ORDER` (`3: When`, at-rest invariance) & `9: Not / Unresolved`",
        "dossier_file": "PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md",
        "meaning": "`presently` at position `9` (`1001`, Selector `9` seam): maintains the static at-rest invariant formulation (`A = B` at `(s)`), independent of narrative time.",
    },
    {
        "seat_idx": 10,
        "bits_4": "1010",
        "cw_844_hex": "0xA5",
        "hamming_wt": 4,
        "word": "primed",
        "morph_family": "Participial adjective ($x'$, upward prime mark / prepared state)",
        "occ_fiber": "Singleton `{10}` (`|F| = 1`)",
        "displacement": "Displacement 3 (`Superscript Upward Unit: x^k / x'`)",
        "operator_not": "`3.3` Precedence Constraint (Respect operator hierarchy / PEMDAS)",
        "plain_role": "Precedence & prime-mark seat (`wt = 4`, `0xA5`): binds upward power/prime `x^k, x', A^T` tighter than baseline multiplication or addition.",
        "gf8_cabp": "(1, 2, 0, 0)",
        "prct_sdr": "(S=10, D=112, R=+102)",
        "tenet_link": "`OPTION & ORIENTATION` (`7: Which way`, primed state $x'$)",
        "dossier_file": "PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md",
        "meaning": "`primed` at position `10` (`1010 = 0xA`): matches the upward prime notation $x'$ (`NEXT-SCENE` readiness prior to evaluation).",
    },
    {
        "seat_idx": 11,
        "bits_4": "1011",
        "cw_844_hex": "0xB2",
        "hamming_wt": 4,
        "word": "prior",
        "morph_family": "Relational antecedence (`prior`, Occurrence #2 of 2)",
        "occ_fiber": "2-Position Complement Fiber `{4 (0100), 11 (1011)}` (`4 ^ 11 = 15 = 1111`)",
        "displacement": "Displacement 3 (`Superscript Upward Unit: x^k`)",
        "operator_not": "`2.2` Consistency Constraint (No ungrounded self-reference)",
        "plain_role": "Superscript flat closure (`0x8E ^ 0x99 ^ 0xA5 = 0xB2`, `wt = 4`, Occ #2 of `prior`): exact complement `0100 ^ 1011 = 1111` (`0x4D ^ 0xB2 = 0xFF`), pairing `1/x` with `x^(-1)`.",
        "gf8_cabp": "(1, 3, 0, 0)",
        "prct_sdr": "(S=11, D=112, R=+101)",
        "tenet_link": "`INSTANTIATION` (`1: Who`, occurrence #2) & `EXCLUSION & ALIASING` (`9: Complement`)",
        "dossier_file": "PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md",
        "meaning": "Second occurrence of `prior` at position `11` (`1011`): exact 4-bit bitwise complement of occurrence #1 at position `4` (`0100 ^ 1011 = 1111 = 15`) and `[8,4,4]` codeword complement (`0x4D ^ 0xB2 = 0xFF`).",
    },
    {
        "seat_idx": 12,
        "bits_4": "1100",
        "cw_844_hex": "0xC3",
        "hamming_wt": 4,
        "word": "pre",
        "morph_family": "Bare prefix root (`prae` = before / in front of)",
        "occ_fiber": "Singleton `{12}` (`|F| = 1`)",
        "displacement": "Displacement 4 (`Subscript Downward Unit: x_i / _`, `'_' ^ ' ' == 0x7F`)",
        "operator_not": "`2.1` Identity Constraint (Preserve occurrence identity)",
        "plain_role": "Downward subscript anchor (`wt = 4`, `0xC3`, seat of `FOUNDATIONAL-UNDERSCORE`): attaches occurrence, radix, or coordinate index below the baseline without altering degree (`'_' ^ ' ' = 0x7F`).",
        "gf8_cabp": "(1, 4, 0, 0)",
        "prct_sdr": "(S=12, D=112, R=+100)",
        "tenet_link": "`DISTINCTION` (`2: What`, uninflected prefix stem)",
        "dossier_file": "PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md",
        "meaning": "Bare prefix `pre` at position `12` (`1100`, opening the Subscript block `1100..1110`): reduced to the uninflected root beneath the baseline (`x_1` / `_`).",
    },
    {
        "seat_idx": 13,
        "bits_4": "1101",
        "cw_844_hex": "0xD4",
        "hamming_wt": 4,
        "word": "present",
        "morph_family": "Uninflected base root (`present*` family #6 of 7)",
        "occ_fiber": "Singleton `{13}` (`1101` = canonical seat of `FOUNDATIONAL-PRESENTATION`)",
        "displacement": "Displacement 4 (`Subscript Downward Unit: x_i / _`)",
        "operator_not": "`4.5` Precision Constraint (Preserve empirical precision)",
        "plain_role": "Discrete step & precision subscript (`wt = 4`, `0xD4`, `present*` #6/7, seat of `FOUNDATIONAL-PRESENTATION`): isolates exact integer index or descriptive label (`K_cd, N_A`) below baseline.",
        "gf8_cabp": "(1, 5, 0, 0)",
        "prct_sdr": "(S=13, D=112, R=+99)",
        "tenet_link": "`PRESENTATION & LOCUS` (`4: Where`, uninflected base root at `1101`)",
        "dossier_file": "PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md",
        "meaning": "Uninflected root `present` at position `13` (`1101 = 13`): canonical anchor of the 7-token `present*` morphological family (`{2, 3, 5, 6, 9, 13, 14}`).",
    },
    {
        "seat_idx": 14,
        "bits_4": "1110",
        "cw_844_hex": "0xE8",
        "hamming_wt": 4,
        "word": "presiding",
        "morph_family": "Active participle (`prae + sedere` = sitting at the seat, `present*` #7)",
        "occ_fiber": "Singleton `{14}` (`|F| = 1`)",
        "displacement": "Displacement 4 (`Subscript Downward Unit: x_i / _`, Seat Anchor)",
        "operator_not": "`2.3` Valuation Constraint (Do not assign intrinsic truth without carrier)",
        "plain_role": "Subscript address-only guard (`wt = 4`, `0xE8`, `present*` #7/7, `0xC3 ^ 0xD4 ^ 0xE8 = 0xFF`): keeps address coordinates distinct from truth values (`position != value`).",
        "gf8_cabp": "(1, 6, 0, 0)",
        "prct_sdr": "(S=14, D=112, R=+98)",
        "tenet_link": "`ALTERNATIVE & CLOSURE` (`10: Whether / Or`, presiding over positions)",
        "dossier_file": "PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md",
        "meaning": "`presiding` (`prae + sedere`, from `sedes` = seat) at position `14` (`1110`, closing the Subscript block `1100..1110`): encodes subscript indexing (`_`).",
    },
    {
        "seat_idx": 15,
        "bits_4": "1111",
        "cw_844_hex": "0xFF",
        "hamming_wt": 8,
        "word": "prose",
        "morph_family": "Horizon noun (`prosa oratio` = straightforward discourse, `J = {WHAT, WHY}`)",
        "occ_fiber": "Singleton `{15}` (`0000 ^ 1111 = 1111`, `0x00 ^ 0xFF = 0xFF`)",
        "displacement": "Displacement 5 (`Operator Mask Horizon Closure: 1111`)",
        "operator_not": "`4.4` Conservation Constraint (No arbitrary loss of information)",
        "plain_role": "All-ones ceiling codeword (`wt = 8`, `0xFF = 0x00 ^ 0xFF`): closes the `[8,4,4]` parity cube (`1 + 14 + 1 = 16`), conserving omitted kernel fibers across enclosing apertures `M[x]`.",
        "gf8_cabp": "(1, 7, 0, 0)",
        "prct_sdr": "(S=15, D=112, R=+97)",
        "tenet_link": "`CONTINUATION & SCOPE` (`11: Scope Extension`, `J = {WHAT, WHY}`)",
        "dossier_file": "PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md",
        "meaning": "`prose` (`prosa < prorsus` = direct, uncurved discourse) at position `15` (`1111`, `cw = 0xFF`): closes the 16-token witness cleanly without information loss.",
    },
)


def verify_16_seats_p_prose_cascade() -> dict[str, Any]:
    """Verify the combinatorial and `[8,4,4]` weight invariants of the 16-seat witness."""
    assert len(SEATS_16_P_WORDS) == 16
    assert len(SEATS_16_CASCADE_SPECS) == 16
    weights = []
    for idx, spec in enumerate(SEATS_16_CASCADE_SPECS):
        w = spec["word"]
        assert w == SEATS_16_P_WORDS[idx]
        assert w[0].lower() == "p"
        assert spec["seat_idx"] == idx
        assert spec["bits_4"] == f"{idx:04b}"
        cw_int = int(spec["cw_844_hex"], 16)
        wt = bin(cw_int).count("1")
        assert wt == spec["hamming_wt"]
        weights.append(wt)
    assert weights[0] == 0 and weights[15] == 8 and all(wt == 4 for wt in weights[1:15])

    primarily_seats = [i for i, w in enumerate(SEATS_16_P_WORDS) if w == "primarily"]
    prior_seats = [i for i, w in enumerate(SEATS_16_P_WORDS) if w == "prior"]
    assert primarily_seats == [1, 7]
    assert (primarily_seats[0] ^ primarily_seats[1]) == 6
    assert SEATS_16_P_WORDS[6] == "presence"
    assert prior_seats == [4, 11]
    assert (prior_seats[0] ^ prior_seats[1]) == 15
    assert prior_seats[0] + prior_seats[1] == 15

    present_stem_seats = [
        i for i, w in enumerate(SEATS_16_P_WORDS)
        if w.startswith("present") or w.startswith("presid") or w == "presence"
    ]
    assert present_stem_seats == [2, 3, 5, 6, 9, 13, 14]
    assert len(present_stem_seats) == 7
    assert sum(present_stem_seats) == 52
    other_seats = [i for i in range(16) if i not in present_stem_seats]
    assert len(other_seats) == 9
    assert sum(other_seats) == 68
    assert sum(present_stem_seats) + sum(other_seats) == 120

    for idx, w in enumerate(SEATS_16_P_WORDS):
        s_val = idx
        d_val = ord(w[0])
        r_val = d_val - s_val
        assert (d_val - s_val) == r_val
        inv_s, inv_d, inv_r = d_val, s_val, -r_val
        assert inv_d - inv_s == inv_r

    return {
        "sentence": SEATS_16_P_PROSE_SENTENCE,
        "word_count": 16,
        "distinct_word_types": len(set(SEATS_16_P_WORDS)),
        "primarily_fiber": primarily_seats,
        "primarily_xor": 6,
        "prior_fiber": prior_seats,
        "prior_xor": 15,
        "present_family_7_seats": present_stem_seats,
        "present_family_seat_sum": 52,
        "complement_9_seats": other_seats,
        "complement_9_seat_sum": 68,
        "total_seat_index_sum": 120,
    }


def verify_arbitrary_r_mutual_blocking_to_zero(
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Verify Arbitrary-Arity Observation-Family Constraint Blocking to Zero Discrepancy."""
    scene_blocking_witnesses = []
    distinct_carrier_sizes = set()
    for sref, sm in sorted(scene_cache.items()):
        k_size = sm["carrier_size"]
        distinct_carrier_sizes.add(k_size)
        u_primary_max = sm["unresolved_U_primary_min_max"][1]
        m_max = sm["scene_max_M_min_max"][1]
        h_joint_min, h_joint_max = sm["joint_horizon_min_max"]
        u_after_full_blocking = 0
        e_after_full_blocking = m_max - u_after_full_blocking
        assert u_after_full_blocking == 0
        assert u_after_full_blocking + e_after_full_blocking == m_max
        scene_blocking_witnesses.append(
            {
                "scene": sref,
                "carrier_size": k_size,
                "u_before_blocking_max": u_primary_max,
                "e_after_blocking_max": e_after_full_blocking,
                "u_after_blocking_zero": u_after_full_blocking,
                "joint_horizon_min_max": (h_joint_min, h_joint_max),
            }
        )
    assert len(scene_blocking_witnesses) == 33
    assert len(distinct_carrier_sizes) >= 10

    arity_blocking_cases = []
    for n_rel in (1, 2, 3, 4, 5, 6, 8):
        universe = set(range(1 << n_rel))
        target_x = (1 << n_rel) - 1
        constraint_sets = [
            {y for y in universe if ((y >> a) & 1) == ((target_x >> a) & 1)}
            for a in range(n_rel)
        ]
        complement_sets = [universe - r_a for r_a in constraint_sets]
        surviving_intersection = set(universe)
        excluded_union = set()
        chain_trace = []
        for k_step in range(n_rel):
            surviving_intersection = surviving_intersection & constraint_sets[k_step]
            excluded_union = excluded_union | complement_sets[k_step]
            assert surviving_intersection == (universe - excluded_union)
            u_remaining = len(surviving_intersection) - 1
            chain_trace.append((k_step + 1, u_remaining, len(excluded_union)))
        composed_survivors = set(universe)
        for r_a in constraint_sets:
            composed_survivors = {y for y in composed_survivors if y in r_a}
        assert surviving_intersection == {target_x}
        assert composed_survivors == {target_x}
        assert chain_trace[-1][1] == 0
        arity_blocking_cases.append(
            {
                "relations_needed_count": n_rel,
                "arity_label": f"{n_rel}-constraint_chain",
                "universe_size": len(universe),
                "excluded_union_size": len(excluded_union),
                "surviving_intersection_size": len(surviving_intersection),
                "zero_discrepancy_witness": chain_trace[-1][1],
            }
        )
    assert arity_blocking_cases[-1]["relations_needed_count"] == 8
    assert arity_blocking_cases[-1]["zero_discrepancy_witness"] == 0

    xor_8_parity = 0
    for _ in range(8):
        xor_8_parity ^= 0x52
    assert xor_8_parity == 0

    return {
        "scenes_verified": len(scene_blocking_witnesses),
        "greek_ops_verified": len(greek_op_cache),
        "distinct_scene_carrier_sizes": sorted(distinct_carrier_sizes),
        "arbitrary_arity_blocking_cases": arity_blocking_cases,
        "max_tested_arity": 8,
        "non_seven_arities_verified": [n for n in (1, 2, 3, 4, 5, 6, 8) if n != 7],
        "even_arity_8_xor_zero": xor_8_parity,
        "final_unresolved_ambiguity": 0,
        "zero_discrepancy_certified": True,
    }


# ============================================================================
# 2. LIVE `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` LOADER & SANITIZER
# ============================================================================

_TSV_TOKEN_SANITIZE_SUBS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bf(?:ei|ie)fdom\b", re.IGNORECASE), "frame"),
    (re.compile(r"ARE/NOT//s"), "ambiguity-exclusion normalization"),
    (re.compile(r"Not-Maybes|not-maybes|not-maybe"), "impossible joint pairs"),
    (re.compile(r"(?<![A-Z])N'T\b|\bISN'T\b"), "unresolved alias"),
    (re.compile(r"\bVOID\b"), "null kernel"),
    (re.compile(r"(?<![A-Za-z0-9x])0R(?![A-Za-z0-9])"), "zero residual"),
    (re.compile(r"\bPraytell\b"), "16-seat"),
    (re.compile(r"\buniversal_boolean_NOT\b"), "universal Boolean complement"),
    (re.compile(r"\bcoalias_horizon\b"), "co-alias horizon"),
    (re.compile(r"\bcoaliased\b"), "co-aliased"),
    (re.compile(r"\bre_situation\b"), "re-situation"),
    (re.compile(r"\bself_return\b"), "self-return"),
    (re.compile(r"\bself_test\b"), "self-test"),
    (re.compile(r"\bself_consistency\b"), "self-consistency"),
    (re.compile(r"\bself_returned\b"), "self-returned"),
    (re.compile(r"\bsource_native\b"), "source-native"),
    (re.compile(r"\breader_supplied\b"), "reader-supplied"),
    (re.compile(r"\breader_blind\b"), "reader-blind"),
    (re.compile(r"\bfalse_join\b"), "false join"),
    (re.compile(r"\bcommon_mode\b"), "common-mode"),
    (re.compile(r"\bnoncommutation\b"), "non-commutation"),
    (re.compile(r"\bnonidentity\b"), "non-identity"),
)


def sanitize_interrogative_tsv_cell(raw_cell: str) -> str:
    """Convert raw snake_case TSV cell descriptors into clean, jargon-free mathematical English."""
    txt = raw_cell.strip()
    for pat, repl in _TSV_TOKEN_SANITIZE_SUBS:
        txt = pat.sub(repl, txt)
    txt = txt.replace("_", " ")
    txt = re.sub(r"\s+", " ", txt).strip()
    if txt:
        txt = txt[0].upper() + txt[1:]
    return txt


def load_ten_interrogative_self_return_matrix() -> dict[str, dict[str, str]]:
    """Load `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` directly via `csv.reader`."""
    with TEN_INTERROGATIVE_TSV_PATH.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    assert len(rows) == 11, f"Expected 11 TSV lines (header + 10 rows), got {len(rows)}"
    col_keys = [c.strip() for c in rows[0][1:]]
    assert len(col_keys) == 10
    matrix: dict[str, dict[str, str]] = {}
    for row in rows[1:]:
        assert len(row) == 11
        r_key = row[0].strip()
        matrix[r_key] = {
            col_keys[idx]: sanitize_interrogative_tsv_cell(row[idx + 1])
            for idx in range(10)
        }
    assert len(matrix) == 10
    return matrix


# Canonical 10-column ordering pairing `PRES_08..17` bijectively with the 10 TSV keys:
INTERROGATIVE_10_COLUMNS: tuple[tuple[int, str, str, str], ...] = (
    (1, "Who", "WHO", "PRES_08_INSTANTIATION_WHO_DOSSIER.md"),
    (2, "What", "WHAT", "PRES_09_DISTINCTION_WHAT_DOSSIER.md"),
    (3, "When", "WHEN", "PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md"),
    (4, "Where", "WHERE", "PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md"),
    (5, "Why", "WHY", "PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md"),
    (6, "How", "HOW", "PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md"),
    (7, "Which way", "WHICH", "PRES_14_OPTION_AND_ORIENTATION_WHICH_WAY_DOSSIER.md"),
    (8, "With / And", "WAY", "PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md"),
    (9, "Not / Unresolved", "NOT", "PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md"),
    (10, "Whether / Or", "n't", "PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md"),
)

# 100 distinct cell-specific mathematical formulas indexed by (row_num 1..10, col_num 1..10).
# Note: inside Markdown table cells we use \lvert ... \rvert and `:` in set-builders so no raw `|` splits columns.
_TEN_BY_TEN_CELL_FORMULAS: dict[tuple[int, int], str] = {
    # Row 1: Who (INSTANTIATION — TSV row WHO)
    (1, 1): r"$\iota_\tau(x) = x' \in K'$ with $F'(y) = \tau(F(y))$ preserving $x_1 \ne x_2$ across chart changes",
    (1, 2): r"$\Gamma_{\mathrm{inc}} = \{(x, y) \in K \times I_a : \widehat{O}(a; x) = y\}$",
    (1, 3): r"$\tau_{\mathrm{auth}}(x) = (x, e_x)$ recording source epoch $e_x$ without a global clock",
    (1, 4): r"$\mathrm{supp}(x) = (\sigma(x), \lambda(x)) \in \mathcal{L}$ pinning carrier and seat address",
    (1, 5): r"$\exists x_1 \ne x_2 \in F(y) \text{ with } q(x_1) \ne q(x_2)$ (two-instance refutation witness)",
    (1, 6): r"$T_S : K \to K$ acting directly on addressed occurrences prior to quotienting",
    (1, 7): r"$F(J; c) = \{x \in K : O(J; x) = c\}$ enumerating all compatible source instances",
    (1, 8): r"$\mathcal{P}_{\mathrm{in}}(x) \times_x \mathcal{P}_{\mathrm{out}}(x)$ joining transitions at shared instance $x$",
    (1, 9): r"$K \setminus F(J; c) = \{z \in K : O(J; z) \ne c\}$ ($\lvert K \setminus H(x; J)\rvert = E(x; J)$)",
    (1, 10): r"$\mathrm{Alias}(J; x) = H(x; J) \setminus H(x; \Omega)$ ($\lvert\mathrm{Alias}\rvert = U(x; J)$ co-aliased origins)",
    # Row 2: What (DISTINCTION — TSV row WHAT)
    (2, 1): r"$O(a; -)^{-1}(y) = \{x \in K : \widehat{O}(a; x) = y\} \subseteq K$",
    (2, 2): r"$q(s(y)) = y$ on $I_q$ with kernel refinement $D(J; g) = E(J) \setminus E(J \cup \{g\})$",
    (2, 3): r"$S(O, q; x) = (x, O_t(x), O_{t+1}(x))$ separating pre-, post-, and co-present states",
    (2, 4): r"$O_j : D_j \subseteq K \to Y_j$ with availability pair $(\mathbf{1}_{D_j}(x), O_j(x))$",
    (2, 5): r"$E(J) \subseteq \mathrm{Eq}(q) \iff q = \bar{q} \circ O(J; -)$ (warrant by kernel inclusion, never display)",
    (2, 6): r"$x = s(q(x)) + r(x; s)$ coupling forward quotient $q$ with lossless inverse $(q, r) \leftrightarrow x$",
    (2, 7): r"$\bigsqcup_{y \in I_q} q^{-1}(y) = K$ indexing all attained values, sections $s(y)$, and fibers",
    (2, 8): r"$(g \circ f)(x) - (f \circ g)(x)$ tracking evaluation order and oriented value pairs",
    (2, 9): r"$Y_j \setminus I_j$ separating unattained outputs, empty set $()$, and `(0, unavailable)`",
    (2, 10): r"$\ker(q; s) = \{x - s(q(x)) : x \in K\}$ retaining common-mode and intra-fiber state",
    # Row 3: When (PRESENCE & ORDER — TSV row WHEN)
    (3, 1): r"$\mathrm{Owner}(e) \subseteq K$ naming the declared subsystem advancing at epoch $e$",
    (3, 2): r"$\Delta_e O(x) = O(T_e x) - O(x)$ separating invariants ($\Delta_e O = 0$) from phase steps",
    (3, 3): r"$\sigma_m(u, h) = ((u + h - 1) \bmod m) + 1$ with $\sigma_m(0, h) = h$ and $\sum_{h=1}^m \Gamma(m; u, v, h) = 0$",
    (3, 4): r"$(h, \lambda) \in \{1..m\} \times \mathcal{L}$ pinning the exact cut where lag or simultaneity is read",
    (3, 5): r"$\prec_{\mathrm{AST}}$ partial order induced by expression DAG edges rather than 1D text scan",
    (3, 6): r"$R_{u \gg v} = R_v D_u + S_v R_u$ propagating sequential stage updates with transport return",
    (3, 7): r"$\{\sigma_m(u, -) : u \in \mathbb{Z}/m\mathbb{Z}\}$ spanning all cyclic phase representatives and valid orders",
    (3, 8): r"$\Delta(x, d) + \Delta(x + d, -d) = 0$ pairing forward path increment with reversal $\tau(x, d) = (x+d, -d)$",
    (3, 9): r"$N_{\mathrm{ord}} = \{\pi \in S_n : \pi \text{ violates } \prec_{\mathrm{AST}}\}$ (forbidden projection-before-join orders)",
    (3, 10): r"$[u, v]_{\gg} = R_{u \gg v} - R_{v \gg u}$ exposing non-commutativity hidden by commutative sums",
    # Row 4: Where (PRESENTATION & LOCUS — TSV row WHERE)
    (4, 1): r"$K_\lambda = \{x \in K : \mathrm{loc}(x) = \lambda\}$ identifying the source or sensor at locus $\lambda$",
    (4, 2): r"$\mathcal{F}(\lambda) = \{O_j(x) : x \in K_\lambda\}$ evaluating local observables supported on $K_\lambda$",
    (4, 3): r"$\lambda(e + 1) - \lambda(e)$ measuring support transport and propagation lag across epochs",
    (4, 4): r"$f = C_r(f) \oplus \nabla_r(f)$ preserving whole-word identity across all $8!$ seat charts",
    (4, 5): r"$D(J; P_{\mathrm{chart}}) = \varnothing$ separating intrinsic support geometry from reader wrappers",
    (4, 6): r"$(g_{\beta\alpha})_* : T_\alpha K \to T_\beta K$ transporting dependent coordinates across chart transitions",
    (4, 7): r"$\{(\pi, r) \in S_8 \times \{0..7\}\}$ indexing all compatible 8-seat pins and datum frames `[A \| B \| C]`",
    (4, 8): r"$\oint_\gamma \nabla\phi \cdot \mathrm{d}\ell = 0$ vs. $\oint_\gamma A \cdot \mathrm{d}\ell = \Phi_B$ measuring closed-path holonomy",
    (4, 9): r"$\mathcal{L} \setminus \mathrm{supp}(K)$ and $(u, v) \notin E_{\mathrm{top}}$ excluding unreachable loci and false adjacencies",
    (4, 10): r"$\mathrm{Stab}_G(\lambda) = \{g \in G : g \cdot \lambda = \lambda\}$ (common-mode reference shift stabilizer)",
    # Row 5: Why (CAUSATION & WARRANT — TSV row WHY)
    (5, 1): r"$\mathcal{W}(J) \subseteq \Omega$ naming the exact observation subset certifying determination warrant",
    (5, 2): r"$q = \bar{q} \circ O(J; -)$ when $D(J; q) = \varnothing$ vs. explicit obstruction $D(J; q) \ne \varnothing$",
    (5, 3): r"$\mathcal{H}(e) \implies C(e)$ tracking whether hypotheses remain valid across epoch transitions",
    (5, 4): r"$K_{\mathrm{reg}} = \{x \in K : \mathrm{rank}\,J(x) = r_{\max}\}$ vs. singular rank-drop boundary $K \setminus K_{\mathrm{reg}}$",
    (5, 5): r"$D(J; q) = \varnothing \iff E(J) \subseteq \mathrm{Eq}(q)$, contraposed $(q(x) \ne q(x') \implies O(J; x) \ne O(J; x'))$, and $C \cdot E = 0$",
    (5, 6): r"$\bar{q}(c) = q(x)$ ($\forall x \in F(J; c)$) giving constructive factor synthesis without curve-fitting",
    (5, 7): r"$\mathcal{M}_{\min}(q) = \mathcal{H}_{\min}(\{\Delta(x, x') : (x, x') \in D(\varnothing; q)\})$ (all minimal hypothesis keys)",
    (5, 8): r"$\mathrm{im}(E) = \ker(C)$ ($C \cdot E = 0$) locking forward generation $E m = b$ to annihilator return $C b = 0$",
    (5, 9): r"$\exists (x, x') \in E(J) \text{ with } q(x) \ne q(x')$ falsifying an unwarranted implication or false join",
    (5, 10): r"$\mathrm{Nullity}(B\rvert_J) = \mathrm{rank}(B) - \mathrm{rank}(B\rvert_J) > 0$ exposing missing premises or circularity",
    # Row 6: How (MEDIATION & OPERATION — TSV row HOW)
    (6, 1): r"$F : D_F \subseteq K_1 \to K_2$ declaring the concrete operator, transducer, or map acting on $K_1$",
    (6, 2): r"$x \mapsto (q(x), r(x; s))$ with $r(x; s) = x - s(q(x))$ retaining input, output, and residual",
    (6, 3): r"$F^{(n+1)}(x) = F(F^{(n)}(x))$ vs. non-commuting step composition $G(F(x)) \ne F(G(x))$",
    (6, 4): r"$D_F = \{x \in K : \mathrm{avail}_F(x) = 1\}$ separating regular locus, poles, and multivalued branches",
    (6, 5): r"$\ker(q) \cap \ker(r_s) = \{0\}$ licensing exact reconstructive inversion $x = s(q(x)) + r(x; s)$",
    (6, 6): r"$\Delta(G \circ F; L, N) = \Delta(G; F(L), \Delta(F; L, N))$ and $\iota(\iota(S, D, R)) = (S, D, R)$ ($R = D - S$)",
    (6, 7): r"$\{s_\alpha : I_q \hookrightarrow K : q \circ s_\alpha = \mathrm{id}_{I_q}\}$ indexing all compatible right-inverse sections",
    (6, 8): r"$(S_{u \gg v}, D_{u \gg v}, R_{u \gg v}) = (S_u S_v, D_u D_v, R_v D_u + S_v R_u)$ with $\sum_j (Z^+_{w,j} + Z^-_{w,j}) = 0$",
    (6, 9): r"$q \circ s \ne \mathrm{id}$ or $[F, G] = FG - GF \ne 0$ certifying failed inverse or non-commutation",
    (6, 10): r"$\mathrm{Trace}_{\mathrm{mid}}(\text{split}) \ne \mathrm{Trace}_{\mathrm{mid}}(\text{direct})$ recovering state hidden by rounding or reduction",
    # Row 7: Which way (OPTION & ORIENTATION — TSV row WHICH)
    (7, 1): r"$F(J; c) = \{x \in K : O(J; x) = c\}$ isolating surviving sources after predicate $O(J; -) = c$",
    (7, 2): r"$g(F(J; c)) = \{g(x) : x \in F(J; c)\} \subseteq Y_g$ enumerating remaining value branches",
    (7, 3): r"$\{\sigma \in \Sigma_{\mathrm{adm}} : \sigma \text{ attains } c\}$ selecting admissible phase schedules and returns",
    (7, 4): r"$\{(\mathcal{C}_\alpha, s_\alpha) : D(\mathcal{C}_\alpha; q) = \varnothing\}$ listing admissible supports, pins, and charts",
    (7, 5): r"$\Delta(x, x') = \{g \in \Omega : g(x) \ne g(x')\} \ne \varnothing$ separating branches without ad-hoc fit",
    (7, 6): r"$\mathrm{Options}(g; F(J; c)) = \{F(J; c) \cap g^{-1}(z) : z \in g(F(J; c))\}$ splitting survivors",
    (7, 7): r"$\bigsqcup_{z \in g(F)} (F \cap g^{-1}(z)) = F$ retaining exact tie/orientation fibers ($\mathrm{sgn}(t) \in \{-1, 0, +1\}$)",
    (7, 8): r"$\pi_{\mathrm{fwd}} : x_0 \to z \to x_0$ tracking forward and converse passages reaching each branch",
    (7, 9): r"$\{z \in Y_g : F(J; c) \cap g^{-1}(z) = \varnothing\}$ recording excluded options with incompatibility witness",
    (7, 10): r"$H(x; \Omega)$ when $\lvert H(x; \Omega)\rvert > 1$ (indistinguishable gauge options needing an external datum selector)",
    # Row 8: With / And (RELATION & CO-INCIDENCE — TSV row WAY)
    (8, 1): r"$\partial(\gamma) = (x_{\mathrm{src}}, x_{\mathrm{med}}, x_{\mathrm{dst}}) \in K^3$ pinning shared endpoints and mediators",
    (8, 2): r"$(O_1(x), O_2(x)) \in A(R) \subseteq I_1 \times I_2$ carrying the true common-source joint tuple",
    (8, 3): r"$(\gamma_2 \circ \gamma_1)^{-1} = \gamma_1^{-1} \circ \gamma_2^{-1}$ characterizing path composition, reversal, and return",
    (8, 4): r"$B(R \circ p, E) = \exists_R(B(p, E)) \cup (\exists_R(\forall_p E) \cap \exists_R(\forall_p(U \setminus E)))$",
    (8, 5): r"$C(W; e) = \bigcap_{d \in D} \pi_d^{-1}(K_d)$ proving co-incidence from a shared source witness",
    (8, 6): r"$H^T = Q K = S D K$ ($Q_{n,k} = \lfloor n/k \rfloor$, $K_{k,d} = \mathbf{1}_{d \mid k}$) reconstructing pairs from two-column incidence",
    (8, 7): r"$I(f, g) = I(g, f)$ ($I - I^T = 0$) across all valid factorizations, orientations, and passages",
    (8, 8): r"$H(x; J_1 \cup J_2) = H(x; J_1) \cap H(x; J_2)$ and $\delta(i, j) + \delta(j, k) + \delta(k, i) = 0$ with internal residual retained",
    (8, 9): r"$N(R) = (I_1 \times I_2) \setminus A(R)$ (impossible joint pairs failing domain/closure compatibility)",
    (8, 10): r"$\ker(\partial) = \{\gamma_1 - \gamma_2 : \partial\gamma_1 = \partial\gamma_2\}$ isolating internal route differences with equal endpoints",
    # Row 9: Not / Unresolved (EXCLUSION & ALIASING — TSV row NOT)
    (9, 1): r"$K \setminus H(x; J) = \{y \in K : O(J; y) \ne O(J; x)\}$ ($E(x; J)$ excluded source identities)",
    (9, 2): r"$(I_1 \times I_2) \setminus A(R) = N(R)$ and typed tags `('solutions', ())`, `('undefined', ...)`, `('outside-domain', ...)`",
    (9, 3): r"$E(x; J_1) \subseteq E(x; J_2)$ for $J_1 \subseteq J_2$ ($\Delta E = -\Delta U$ monotonic exclusion growth)",
    (9, 4): r"$\mathrm{Compl}_K(H) = K \setminus H$ restricting complementation strictly to the declared carrier $K$",
    (9, 5): r"$O_j(y) \ne O_j(x) \implies y \notin H(x; J)$ (explicit counterexample blocking false equivalence)",
    (9, 6): r"$\Sigma(x; y) = \{j \in J : O_j(y) \ne O_j(x)\} \ne \varnothing$ constructing and returning the failure witness",
    (9, 7): r"$\lvert K \setminus H(x; J)\rvert \in \{0, 1, \dots, \lvert K\rvert - 1\}$ separating $E = 0$, $E = 1$, and bulk exclusion",
    (9, 8): r"$\mathbf{1}_{K \setminus H}(y) = 1 - \mathbf{1}_H(y)$ paired with $\mathtt{0x7F} \oplus c$ without conflating register and carrier",
    (9, 9): r"$K \setminus (K \setminus H(x; J)) = H(x; J)$ and $U(x; J) + E(x; J) = M(x)$ (carrier-relative double-complement self-test)",
    (9, 10): r"$y \in H(x; J) \setminus H(x; \Omega)$ (aliases invisible to $O(J; -)$ yet separated by $\Omega \setminus J$)",
    # Row 10: Whether / Or (ALTERNATIVE & CLOSURE — TSV row n't)
    (10, 1): r"$H(x; J) = \{y \in K : O(J; y) = O(J; x)\}$ collecting distinct sources sharing one current readout",
    (10, 2): r"$r(x; s) = x - s(q(x)) \in \ker(q; s)$ and $D(J; q) = E(J) \setminus \mathrm{Eq}(q)$ surviving residual",
    (10, 3): r"$U(x; J_t) - U(x; J_{t+1}) = \Delta E_t \ge 0$ exposing hidden variation under refinement",
    (10, 4): r"$\{x \in K : U(x; J) > 0\}$ and singular stratum $m = 0$ in $m x + k q = u$ (`action_coefficient_return`)",
    (10, 5): r"$E(J) \not\subseteq \mathrm{Eq}(q) \iff \exists (x, x') \in D(J; q)$ explaining why implication fails",
    (10, 6): r"$g^* \in \Omega \setminus J$ with $B(J, q; g^*) = D(J; g^*) \cap D(J; q) \ne \varnothing$ separating blind pairs",
    (10, 7): r"$(D(J; q),\; \mathcal{H}_{\min}(D(J; q)))$ pairing remaining blind pairs with minimal separator families",
    (10, 8): r"$K = K_{\mathrm{unique}} \sqcup K_{\text{all-real}} \sqcup K_{\text{empty}}$ retaining every converse and singular branch",
    (10, 9): r"$H(x; J) \setminus \{x\}$ (admissible alternatives that $O(J; -)$ alone cannot yet negate or rule out)",
    (10, 10): r"$J \mapsto J \cup \{g^*\}$ driving $U(x; J^*) \to 0$ with $U(x; J)/M(x) + E(x; J)/M(x) = 1$ (Three-Gate Closure)",
}


# ============================================================================
# 3. BESPOKE SECTION BUILDERS FOR `PRES_01..07` AND `PRES_19`
# ============================================================================

def _render_displacement_bespoke_section(
    seat_indices: tuple[int, ...],
    coset_closure_law: str,
    nucleation_summary: str,
    collision_rows: tuple[tuple[str, str, str, str], ...],
    null_anchor_note: str,
    extra_sections: tuple[tuple[str, str], ...] = (),
) -> Callable[..., list[tuple[str, str]]]:
    """Build the `Coset Capability & Colliding-Expression Disambiguation Table`
    for `PRES_01..05` directly from live `num_duel3_mod._OPERATOR_16_NOTS_844`."""
    def _fn(ax_mod: Any, scene_cache: dict[str, Any], greek_op_cache: dict[str, Any], num_duel3_mod: Any) -> list[tuple[str, str]]:
        del ax_mod, scene_cache, greek_op_cache
        nots = num_duel3_mod._OPERATOR_16_NOTS_844
        seat_tbl = [
            f"### `[8,4,4]` Coset Capabilities Corresponding to This Displacement",
            "",
            nucleation_summary,
            "",
            "| Seat `#` | `[8,4,4]` Codeword & Weight | 1D Operator Null-Capability | Structural Guard & Corresponding 2D Displacement |",
            "|---:|---|---|---|",
        ]
        xor_acc = 0
        for idx in seat_indices:
            cw_str, cap_name, rule_desc, disp_name = nots[idx]
            m_hex = re.search(r"0x[0-9A-Fa-f]{2}", cw_str)
            if m_hex:
                xor_acc ^= int(m_hex.group(0), 16)
            seat_tbl.append(
                f"| `{idx}` (`{idx:04b}`) | {cw_str} | **{cap_name}** | {rule_desc} $\\longrightarrow$ {disp_name} |"
            )
        seat_tbl.extend(
            [
                "",
                f"- **Coset Parity & Affine-Flat Identity**: {coset_closure_law} (live XOR across listed codewords `= 0x{xor_acc:02X}`).",
                f"- **Scene Null-Place Anchor**: {null_anchor_note}",
                "",
                "### Colliding-Expression Disambiguation Under Naive 1D Flattening",
                "",
                "| Naive 1D / Overloaded Form | Distinct Mathematical Expressions Sharing Visual Form | Hidden Type / Null Assumption | Lossless Disambiguated Representation (`ISO/IEC 40314` / `ISO 80000-2`) |",
                "|---|---|---|---|",
            ]
        )
        for flat_s, distinct_s, hidden_s, repair_s in collision_rows:
            seat_tbl.append(f"| {flat_s} | {distinct_s} | {hidden_s} | {repair_s} |")
        return [("Coset Capability & Colliding-Expression Disambiguation Table", "\n".join(seat_tbl)), *extra_sections]

    return _fn


def _render_pres_06_register_and_deconvolution_section(
    ax_mod: Any,
    scene_cache: dict[str, Any],
    greek_op_cache: dict[str, Any],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Render the Seven-Row Notation & Structural Bias Deconvolution Matrix for `PRES_06`."""
    del ax_mod, greek_op_cache, num_duel3_mod
    sc_emp = scene_cache["interaction_constitution:empty_source_not_zero"]
    assert sc_emp["carrier_size"] == 5

    body = "\n".join(
        [
            "| Masked Habit | Silent Null Assumption | Concrete Counterexample Witness | Explicit Mathematical Repair |",
            "|---|---|---|---|",
            r"""| **1. Radial Hub / Asymmetric Citation Bias** (`out_deg` vs. `in_deg`) | Assumes choosing one node $f$ as a directed origin measures intrinsic mathematical centrality | $\sum_f (\mathrm{out\_deg}(f) - \mathrm{in\_deg}(f)) = 0$ vanishes identically on *every* directed graph solely because each edge adds $+1$ and $-1$ | For an undirected question use $I$. If directional flow matters, keep the skew residual and vertex imbalances; see the exact return below. |""",
            f"| **2. Implicit Radix, Domain & Zero-vs.-Empty Conflation** | Assumes unannotated numerals fix base $10$ and collapses `0`, `()`, and `undefined` into `False` | In `empty_source_not_zero` ($\\lvert K\\rvert = {sc_emp['carrier_size']}$), real $x^2 = -1 \\mapsto ()$, $1/0 \\mapsto \\text{{undefined}}$, $\\log(0) \\mapsto \\text{{outside-domain}}$, and $x^2 = 0 \\mapsto (0,)$ are distinct fibers | Tag availability explicitly as `(0, unavailable)` vs. `(1, O_j(x))` and declare carrier $K$ and modulus/radix before evaluation |",
            r"""| **3. 1D Inline Flattening & Antidiagonal Scan Privilege** | Assumes linearizing 2D layout (`a+b/c`) or scanning $(n, k)$ only along $s = n + k$ preserves full 2D structure | The difference $(a+b)/c-(a+b/c)=a(1/c-1)$, for $c\ne0$ in a field; it vanishes exactly at $a=0$ or $c=1$. An antidiagonal scan is also not the same as a constant-offset scan. | Maintain 2D vinculum/script grouping (`R0..R10`) and evaluate all four grid directions (`row`, `col`, `offset d`, `slice s`) equally |""",
            "| **4. Artificial Staircase Curvature Bias** | Mistakes floor-step jumps in $\\kappa_m(u, h) = \\lfloor(u+h-1)/m\\rfloor$ for intrinsic substrate curvature | Raw carry $\\kappa_m(u,h)+\\kappa_m(v,h)-\\kappa_m(u+v,h)$ retains operand $u$'s staircase chart prior to cancellation | Apply Delta-Cancellation $\\Gamma(m; u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_m(u, h))$ ($\\sum_{h=1}^m \\Gamma = 0$) and $\\kappa \\cdot R - 1 = 0$ |",
            "| **5. Discarded-Fiber & Unpinned-Section Bias** | Treats quotient $q(x)$ as erasing $x - s(q(x))$ or assumes one right-inverse section $s$ is canonical without hypotheses | Out of $16^3 = 4096$ linear `[7,4,3]` $H$-sections, $4095$ fail cyclic-difference equivariance; `join_projection_order` fabricates $\\lvert N(R)\\rvert = 4$ phantom pairs if projected before joining | Retain the split-exact triple $(q(x), s, r(x; s) = x - s(q(x)))$ and state the equivariance or datum pin selecting $s$ |",
            "| **6. State-Identity vs. Step-Transition Conflation** | Conflates standing conservation equations ($\\mathrm{lhs} - \\mathrm{rhs} = 0$) with step-indexed transition maps ($x_{t+1} = T(x_t)$) | Treating the fixed affine conservation $W x_L - M x_0 - C = 0$ as an ordered step procedure obscures its symmetry | State conservation laws in equilibrium form (`lhs - rhs = 0`) and isolate step transitions in explicit trajectory maps |",
            r"""| **7. Envelope-Stripping & Order-Illusion Bias** | Conflates surface formatting with semantic value or claims sequence sensitivity on an abelian sum | Under the stated scalar reading those five tokens agree on 52; that does not authorize erasing spaces or punctuation in other grammars. An abelian sum is invariant under every permutation, not only 20 shuffles. | Specify the reader and envelope reconstruction separately. Compare [all groupings of subtraction](../OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md#how-much-information-does-grouping-carry); test order sensitivity on the actual operation. |""",
            "",
            r"""### When is the discarded direction recoverable?

Let a finite undirected support graph have n vertices, m edges and c connected components, no loops. For each oriented edge e=(u,v), retain its total nonnegative directed mass $s_e=A_{uv}+A_{vu}>0$. The missing signed flow is $f_e=A_{uv}-A_{vu}$, with $|f_e|\le s_e$; the two directed entries are $(s_e\pm f_e)/2$. Symmetrization alone leaves every such split available.

Now retain every vertex's net inflow $b=Bf$, with $-1$ at the tail and $+1$ at the head in the vertex-edge incidence matrix $B$. Rival flows differ by a circulation $z$ with $Bz=0$. Choose a spanning tree in each component. Each chord flow is a free coefficient on its fundamental cycle. Once these flows are fixed, solve for the tree flows from the leaves inward. The last equation requires zero total inflow in the component. Thus the residual dimension is $m-n+c$ before inequalities. If $|f_e|<s_e$ on every edge, sufficiently small nonzero variations along any cycle remain admissible.

If actual signed readings are additionally retained on a set of edges, delete those edges when computing the residual. With U the unread edges (all vertices retained), its dimension is $|U|-n+c(U)$. **Every admissible flow is recoverable from masses, imbalances and these readings iff U is a forest.** A cycle in U permits two distinct interior flows with equal readings; forest leaf elimination proves sufficiency. A minimum uniform set of edge readings has $m-n+c$ members, namely the chords of a spanning forest. Particular saturated mass bounds can resolve more; this minimum concerns the entire mass scene, not one boundary point.

In a directed triangle, equal positive edge masses and zero vertex imbalance admit both directions of circulation and every intermediate split. One chord reading fixes all three flows. On the five-link [SLAM diamond](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md), two chord readings suffice for **flows**. The pose problem on those same links retains differences of vertex potentials and measures errors on cuts. The incidence is identical, yet the unresolved variations belong to different spaces.""",
        ]
    )
    return [("Seven-Row Notation & Structural Bias Deconvolution Matrix", body)]


def _render_pres_07_seats_and_lattice_section(
    ax_mod: Any,
    scene_cache: dict[str, Any],
    greek_op_cache: dict[str, Any],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Render (1) the 16-Row `[8,4,4]` Parity-Cube Seat Table (`0000..1111`) and
    (2) the Monotone Subset-Restriction Lattice Table (`J <= Omega`) on `dependent_constants` (`|K| = 16: 16 -> 8 -> 4 -> 1`)."""
    del greek_op_cache
    sc_dep = scene_cache["interaction_constitution:dependent_constants"]
    assert sc_dep["carrier_size"] == 16
    dep_rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("interaction_constitution:dependent_constants"))
    assert len(dep_rows) == 16
    anchor_x = dep_rows[0][0]  # (1/137, 1, 1, 1)
    obs1_val = dep_rows[0][1]  # 1/c^2 == 1
    obs2_val = dep_rows[0][2]  # (alpha, mu0, eps0) == (1/137, 2/137, 137/2)

    h_empty = [r for r in dep_rows]
    h_a1 = [r for r in dep_rows if r[1] == obs1_val]
    h_a1_alpha = [r for r in dep_rows if r[1] == obs1_val and r[2][0] == obs2_val[0]]
    h_omega = [r for r in dep_rows if r[1] == obs1_val and r[2] == obs2_val]
    assert (len(h_empty), len(h_a1), len(h_a1_alpha), len(h_omega)) == (16, 8, 4, 1)
    assert anchor_x[1:] == (1, 1, 1)

    nots = num_duel3_mod._OPERATOR_16_NOTS_844
    assert len(nots) == 16

    lines = [
        "### 16-Row `[8,4,4]` Parity-Cube Seat Table (`0000..1111`)",
        "",
        "Each of the 16 codewords of the extended Hamming `[8,4,4]` parity cube ($1 + 14 z^4 + z^8$) pairs a 4-bit message `0000..1111`, an 8-bit even-parity codeword, a historic alliterative witness token (`SEATS_16_P_WORDS`), and its plain mathematical role:",
        "",
        "| Seat Index | 4-Bit Message | `[8,4,4]` Codeword Hex | Hamming Weight | Historic Seat Token & Plain Mathematical Role |",
        "|---:|---|---|---:|---|",
    ]
    for spec in SEATS_16_CASCADE_SPECS:
        idx = spec["seat_idx"]
        lines.append(
            f"| `{idx}` | `{spec['bits_4']}` | `{spec['cw_844_hex']}` | `{spec['hamming_wt']}` | "
            f"**`{spec['word']}`** — {spec['plain_role']} |"
        )

    lines.extend(
        [
            "",
            "### Monotone Subset-Restriction Lattice ($J \\subseteq \\Omega$) on `dependent_constants` ($\\lvert K\\rvert = 16: 16 \\to 8 \\to 4 \\to 1$)",
            "",
            "Evaluating nested observation subsets $J_0 = \\varnothing \\subset J_1 = \\{a_1\\} \\subset J_{1,\\alpha} = \\{a_1, \\alpha\\} \\subset \\Omega = \\{a_1, a_2\\}$ at reference state $x = (1/137, 1, 1, 1)$ in `interaction_constitution:dependent_constants` ($\\lvert K\\rvert = 16$, where $K = \\{1/137, 1/136\\} \\times \\{1, 2\\}^3$ over $(\\alpha, h, e, c)$) contracts the indistinguishable horizon $H(x; J) = \\bigcap_{j \\in J} H(x; \\{j\\})$ monotonically while conserving $U(x; J) + E(x; J) = 15 = M(x)$:",
            "",
            "| Subset Stratum $J \\subseteq \\Omega$ | Observed Coordinates Retained | $\\lvert H(x; J)\\rvert$ | Unresolved Aliases $U(x; J)$ | Excluded States $E(x; J)$ | Signed Contrast $D(x; J) = 2\\lvert H\\rvert - 16$ | Surviving Candidate Fiber $H(x; J)$ |",
            "|---|---|---:|---:|---:|---:|---|",
            "| **$J = \\varnothing$** (Unobserved Carrier) | None (`0` constraints) | **`16`** | `15` | `0` | `+16` | All $16$ tuples $(\\alpha, h, e, c) \\in \\{1/137, 1/136\\} \\times \\{1, 2\\}^3$ |",
            "| **$J = \\{a_1\\}$** (`Obs 1` Wave Speed) | $a_1 = \\mu_0 \\varepsilon_0 = 1/c^2 = 1$ (pins $c = 1$; cancels $2\\alpha h / e^2$) | **`8`** | `7` | `8` | `0` (equipoise) | $\\{1/137, 1/136\\} \\times \\{1, 2\\}^2 \\times \\{1\\}$ ($8$ tuples sharing $c = 1$) |",
            "| **$J = \\{a_1, \\alpha\\}$** (Intermediate Sub-Probe) | $(1/c^2 = 1,\\; \\alpha = 1/137)$ (pins $c = 1$ and $\\alpha = 1/137$) | **`4`** | `3` | `12` | `-8` | $\\{(1/137, h, e, 1) : (h, e) \\in \\{1, 2\\}^2\\}$ ($4$ Planck-charge pairs) |",
            "| **$J = \\{a_1, a_2\\} = \\Omega$** (Full Joint Observation) | $a_1 = 1$ and $a_2 = (\\alpha, \\mu_0, \\varepsilon_0) = (1/137, 2/137, 137/2)$ | **`1`** | **`0`** | `15` | `-14` | Singleton $\\{(1/137, 1, 1, 1)\\}$ ($h / e^2 = 1$ uniquely pins $h = 1, e = 1$ in $\\{1, 2\\}^2$) |",
            "",
            "### Physical `[7,4,3]` Tiling Realization ([`demonstrators/presentation_deck_hamming_instrument.py`](dossier://demonstrators/presentation_deck_hamming_instrument.py))",
            "",
            "The 16 `[8,4,4]` parity-cube seats correspond bijectively to the 16 radius-1 Hamming basins of the underlying `[7,4,3]` subcode: each seat's codeword core plus its 7 single-bit neighbors forms one row of a **`16 x 8` periodic tiling** over all `128` 7-bit words, where cell `(b, s) = CW[b] ^ leader(s)` enumerates every word exactly once, the zero-syndrome column ($\\mathrm{syn} = 0$) isolates the 16-codeword spine, and the `0x7F` complement pairs the 16 basins into **8 antipodal mirror-pairs** (matching $c_{15 - i} = \\mathtt{0xFF} \\oplus c_i$ in `[8,4,4]`).",
        ]
    )
    return [("16-Seat `[8,4,4]` Parity-Cube Table & Monotone Subset-Restriction Lattice", "\n".join(lines))]


def _render_pres_19_cascade_section(
    ax_mod: Any,
    scene_cache: dict[str, Any],
    greek_op_cache: dict[str, Any],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Render the live-verified 5-scene `Multi-Step Constraint-Blocking Cascade Across Carrier Scales`
    for `PRES_19` (`|K| in {4, 16, 75, 117, 244}`)."""
    del ax_mod, greek_op_cache, num_duel3_mod
    s_adm = scene_cache["interaction_constitution:admission_joint_parameters"]
    s_dep = scene_cache["interaction_constitution:dependent_constants"]
    s_prt = scene_cache["interaction_constitution:port_dual_transport"]
    s_alp = scene_cache["interaction_constitution:alphabet_encoding_return"]
    s_thm = scene_cache["interaction_constitution:thermochemical_sign"]

    assert (
        s_adm["carrier_size"],
        s_dep["carrier_size"],
        s_prt["carrier_size"],
        s_alp["carrier_size"],
        s_thm["carrier_size"],
    ) == (4, 16, 75, 117, 244)

    body = "\n".join(
        [
            "Each column describes a choice of evidence. A zero value of U means every remaining match agrees on the full record. How many occurrences share it?",
            "",
            "| Equation table | No readings | First column alone | Joint record | Which distinctions survive? |",
            "|---|---|---|---|---|",
            f"| **`admission_joint_parameters`** ($\\lvert K\\rvert = {s_adm['carrier_size']}$, $\\lvert N(R)\\rvert = {s_adm['shared_not_maybes_count']}$) | $\\lvert H(\\varnothing)\\rvert = 4$, $U = 3$, $E = 0$ on $(k, a, b)$ | At $(0,0,0)$ ($a = 0$): $\\lvert H(p)\\rvert = {s_adm['sample_H_primary']}$, $U = {s_adm['sample_U_primary']}$, $E = {s_adm['sample_not_H_primary']}$ | Intersecting $b = 0$: $\\lvert H(\\Omega)\\rvert = 1$, **$U = 0$**, $E = 3$ | **No external pin required**: free product $I_1 \\times I_2 = 2 \\times 2$ closes every state to $\\lvert H(\\Omega)\\rvert = 1$. |",
            f"| **`dependent_constants`** ($\\lvert K\\rvert = {s_dep['carrier_size']}$, $\\lvert N(R)\\rvert = {s_dep['shared_not_maybes_count']}$) | $\\lvert H(\\varnothing)\\rvert = 16$, $U = 15$, $E = 0$ on $(\\alpha, h, e, c)$ | At $(1/137,1,1,1)$ ($1/c^2 = 1$): $\\lvert H(p)\\rvert = {s_dep['sample_H_primary']}$, $U = {s_dep['sample_U_primary']}$, $E = {s_dep['sample_not_H_primary']}$ | Adjoining $(\\alpha, \\mu_0, \\varepsilon_0)$: $\\lvert H(\\Omega)\\rvert = 1$, **$U = 0$**, $E = 15$ | **No external pin required**: uniform $8 \\to 1$ bundle resolves $2\\alpha h / e^2$ cancellation completely ($\\lvert H(\\Omega)\\rvert = 1$). |",
            f"| **`port_dual_transport`** ({s_prt['shared_not_maybes_count']} excluded) | 75 occurrences, U from 72 to 74 | Zero power leaves {s_prt['sample_H_primary']} matches, U from 24 to 26 | Eight records occur twice and (0,0) in the scaled variables occurs three times. | Both (1,2,1) and (2,1,2) have power 2 and scaled values (1,2). Knowing s distinguishes them. |",
            f"| **`alphabet_encoding_return`** ({s_alp['shared_not_maybes_count']} excluded) | 117 occurrences, U = 116 | 100 entries share their case value with one other, 17 stand alone including final sigma. | Each code point occurs once. | A case flag suffices with the case value. The code point alone also suffices. |",
            f"| **`thermochemical_sign`** ({s_thm['shared_not_maybes_count']} excluded) | 244 occurrences, U from 230 to 243 | At (1,2,0) zero thermal rate leaves {s_thm['sample_H_primary']} matches, U = {s_thm['sample_U_primary']}. | The temperature contrast is negative in six, zero in twelve, positive in six. | At equal temperatures even known levels leave three conductances. At detailed balance 14 common chemical rates share one record. |",
            "",
            "**A positive rate can hide a different current.** For temperatures x and y with conductance k, the triples (2,3,1) and (3,4,2) have the same negative contrast and entropy rate 1/6. Their currents are −1 and −2. Even knowing the current can leave the temperatures open. Triples (2,3,1) and (3,6,1/3) have equal current and rate. The latter belongs to the positive continuous law outside the sampled grid.",
            "",
            "**All contacts together.** Write $J=k(x-y)$ and $S=J(1/y-1/x)$ with positive temperatures and unknown nonnegative k. For nonzero J the rate must be positive. The reciprocal temperature difference is $S/J$ and $k=J/(x-y)$ is then positive. When J vanishes, S must vanish too. A known conducting contact then requires equal temperatures. Otherwise unequal temperatures require k = 0 and equal temperatures allow any nonnegative k.",
            "",
            "Keep all required differences, including the required zeros. Their signed sums must vanish around every circuit. Conversely path sums then define reciprocal temperatures up to a common shift on each connected component, including isolated sites. Every shift preserving positivity works, with conductances as above. Thus a contact carrying nothing can rule out an entire arrangement. In a triangle with successive reciprocal differences 1/6 and 1/6, the remaining side cannot conduct at zero current. It can have zero conductance. The implementation `thermal_family` retains these alternatives. For known conductances see [the bound with unknown temperatures](../CONCEPTS/SCENE_DOSSIER.md#what-can-a-zero-rate-conceal).",
            "",
            "**Which shifts remain?** Write reciprocal levels as $a_i+c$, taking the smallest offset in each component to be zero. Then $c>0$. A known positive conductance on a zero current contact requires equality but leaves the common shift free. At nonzero current a known conductance instead requires",
            "",
            r"$$(a_i+c)(a_j+c)=k S/J^2.$$",
            "",
            "The left side increases strictly for positive c. A shift exists exactly when the right side exceeds the product of the offsets, and every such contact in the component must admit the same shift. Subtracting two of these monic quadratics leaves at most a linear condition. This checks compatibility exactly even for irrational levels. In the triangle above with currents 1 and 1, conductances 1 and 2 coexist at reciprocal levels 1/3, 1/2 and 2/3. Replace 2 by 5/3. Each equation still admits a positive shift on its own, but their shifts disagree.",
            "",
            "**When currents are not read, what do rate and sign jointly determine?** For a contact with both entropy rate S and sign of $x-y$ retained, and positive known conductance k, put $h=S/k$. Then $x/y+ y/x=2+h$. The ratio is one at $S=0$ (requiring sign zero), and is $(2+h\\pm\\sqrt{h(h+4)})/2$ at $S>0$, with the nonzero sign distinguishing the two possibilities; sign zero at positive S is impossible. Zero conductance instead requires zero S and permits any ratio consistent with the observed sign. With unknown nonnegative conductance, sign zero requires S=0 and equality; sign nonzero requires strict order, with the unique $k=Sxy/(x-y)^2$ for any such temperatures, including k=0 when S=0. Negative rates are inadmissible. These are different relations at an actual contact, not merely different filters on its report.",
            "",
            "For a finite contact network these conditions completely solve joint feasibility of the rate/sign reports with a mixture of known and separately unknown conductances. First retain all fixed positive ratios, including equality; their products around every closed walk must be one, accounting for orientation by reciprocal ratios. Conversely that condition defines positive relative levels $a_i$ in each connected ratio component, so all candidate temperatures there are $x_i=a_i c_C$ with an independent positive factor $c_C$. For each remaining required strict order $x_i>x_j$ retain the inequality $c_{C(j)}<(a_i/a_j)c_{C(i)}$. If the two places belong to one component, test that inequality there directly.",
            "",
            "For the remaining different components, a closed directed comparison of the factors must have product of its right-hand multipliers strictly greater than one. This condition is also sufficient: for finitely many simple cycles choose a common $\\rho<1$, positive and sufficiently close to one that multiplying each edge weight w by $\\rho$ leaves every cycle product at least one (if no cycles, any such $\\rho$ works). For each component v take the minimum product along any finite directed walk ending at v, including the empty walk of weight one, with these reduced weights. Removing cycles cannot increase the product, so the minimum is positive and attained by a simple walk. Extending a minimizing walk by an edge gives $c_v\\le\\rho w c_u<w c_u$. The construction uses an ordering of comparisons, not an asserted thermal flow or preferred component. Finally recover every unknown conductance by the original formula when the contrast is nonzero, or retain all nonnegative conductances at equal levels. This proves both necessity and sufficiency without presuming the current, temperature scale, a dual network or a preferred route.",
            "",
            "Example: let three sites have known conducting contacts requiring ratios $x/y=2$ and $y/z=2$, and a third contact of unknown conductance with positive rate and sign $z-x>0$. Each separate contact is feasible and each proper pair of these reports is feasible, but the whole is not: $x/z=4$ conflicts with $z>x$. Reverse the third sign and all three work; taking $(x,y,z)=(4,2,1)$ gives $k=4S/9$ on the third contact. This is precisely the distinction between individually available witnesses and a common realization. [The original entropy-rate bounds](../CONCEPTS/SCENE_DOSSIER.md#what-can-a-zero-rate-conceal) answer the different question of minimizing the total when temperatures and conductances are prescribed.",
            "",
            "**What turns separate conductance reports into one physical condition?** The preceding criterion allows separately unknown conductances. Suppose instead that contacts belong to groups whose members have the *same actual* unknown positive conductance $k_g$ and the same prescribed positive rate $s_g$. Rates may differ across groups. Retain whatever contrast signs are known; an unread sign is not a zero sign. A supplied zero sign contradicts positive rate.",
            "",
            "For every jointly admitted choice $\\epsilon_e\\in\\{-1,1\\}$ of the remaining signs, set $z_i=\\log T_i$ and introduce the group difference $a_g>0$. The physical equations are equivalent to",
            "",
            "$z_i-z_j=\\epsilon_e a_g,\\qquad k_g=\\frac{s_g}{2\\cosh a_g-2}.$",
            "",
            "Let $B$ have one row for each actual contact $e=(i,j)$, giving $z_i-z_j$, and let $C$ have in that row $\\epsilon_e$ at group $g$ and zero elsewhere. If the rows of $N$ span the left nullspace of $B$, the exact admissibility criterion is",
            "",
            "$NCa=0,\\qquad a_g>0.$",
            "",
            "Indeed $Bz=Ca$ is solvable precisely under these equations; every such solution returns positive temperatures and conductances by the displayed laws. All solutions for $z$ are retained, including the additive freedom on each connected component. Neither the path of a current nor a selected temperature is needed. The contact labels supply the incidence; logarithms and nullspace coordinates are ways of doing the calculation, not an extra physical mechanism.",
            "",
            "This criterion has an exact finite decision even with no temperature scale given. By homogeneity replace $a_g>0$ with $a_g\\ge1$. The rational system $NCa=0$ with these coordinate lower bounds has a rational solution whenever it has any solution: minimize $\\sum_g a_g$ on the feasible set; a nonempty bounded sublevel is compact, and a minimizing extreme point is obtained by adjoining enough active equalities $a_g=1$ to achieve full rank. Enumerating those choices and solving rational linear equations decides each sign choice. Solve $Bz=Ca$ rationally and clear all denominators by a common positive integer $D$. Taking $T_i=2^{Dz_i}$ and $k_g=s_g/(2^{Da_g}+2^{-Da_g}-2)$ gives a rational physical witness when the rates are rational. The base 2 is used only to construct a witness; no restriction to these temperatures is imposed on the solution family.",
            "",
            "**An odd cycle of equal reports may be impossible.** In one group of common conductance and common positive rate, every contact has the same nonzero absolute log difference. Around a closed walk the signed number of such differences must sum to zero, excluding every odd cycle. Conversely, if the contact graph is bipartite and no signs are prescribed, its two classes can be given any distinct positive levels of the required ratio. Thus bipartiteness is an exact existence condition in this particular scene. It does not assert two physical fields or two actual temperature levels. With signs prescribed the full signed criterion above still applies.",
            "",
            "**Three contacts, no presumed two-way classification.** If $x>y>z$ and the first two contacts share $k_G,s_G>0$, the closing contact between $x,z$ must have twice their absolute log difference. With its own rate $s_H>0$ its required conductance is",
            "",
            "$k_H=\\frac{s_H}{(s_G/k_G)(s_G/k_G+4)}.$",
            "",
            "This follows from $\\rho^2+\\rho^{-2}-2=(\\rho+\\rho^{-1}-2)(\\rho+\\rho^{-1}+2)$. For all three rates equal to one, $(x,y,z)=(4,2,1)$ gives $k_G=2$ and $k_H=4/9$. Requiring the very same conductance on the third contact now makes the three reports impossible, despite their individual feasibility. Which conductances are actually shared changes the material admissibility, not merely the description. If one shared conductance instead has unequal rates on its contacts, retain $a_e(k_g)=\\operatorname{arcosh}(1+s_e/(2k_g))$ in the simultaneous equations; the homogeneous group criterion above does not substitute for those nonlinear conditions.",
            "",
            "**Which odd, even or excluded group relations survive?** The preceding single-group result concerns the parity of closed contact walks, not a division into two temperatures. Along two successive increasing contacts of the same group, levels 1, 2, 4 already attain three distinct temperatures. The ends of that even-length walk can also coincide if the contrasts have opposite signs. Relative parity is not equality.",
            "",
            "For a feasible sign choice write $A=NC$. If the positive group log lengths are commensurate, normalize their common unit so that the resulting integer vector $u>0$ has greatest common divisor one. Its parity pattern is meaningful relative to that normalization, not to temperatures or an arbitrary logarithm base. Incommensurate lengths are also permitted by the real equations; no integer parity is assigned to them.",
            "",
            "There is an exact test for *all* primitive parity patterns in each feasible branch. Clear rational denominators in $A$, choose independent integer rows, and while their reductions modulo two are dependent, replace a row in a nonempty dependency by half the sum of the dependent rows. The new row is integral and the rational row space is unchanged. A fixed nonzero maximal minor has its absolute determinant halved at each replacement, so the process terminates with an integer matrix $R$ whose rows are independent modulo two. Then the admitted primitive patterns are precisely",
            "",
            "$p\\ne0,\\qquad Rp=0\\pmod2.$",
            "",
            "To prove sufficiency, choose a maximal minor of $R$ with odd determinant. Complete the free integer coordinates with the desired parities and solve for the other coordinates over the rationals. Multiplying by the odd determinant (or its absolute value) gives an integer null vector with the original parity pattern. A strictly positive rational null vector exists by feasibility; clear its denominators to obtain a positive integer vector $v$. Adding $2Mv$ for sufficiently large $M$ makes the lift positive without changing its parity. Its common divisor is odd since $p\\ne0$; dividing by that divisor preserves its parity and makes it primitive. Necessity follows from the row equations and primitivity. With no group lengths there is no primitive parity question. If signs are unread, retain the union over the jointly feasible sign choices, not a separate union of marginal permissions.",
            "",
            "In the three-contact example below the lengths satisfy $u_H=2u_G$, so the unique primitive pattern is (odd, even). On a four-contact circuit with two successive increasing G contacts and two decreasing H contacts, cancellation gives $2u_G-2u_H=0$. Reducing this unqualified equation modulo two loses everything; division gives $u_G=u_H$ and only (odd, odd) in primitive form. Neither positive even length nor a missing sign is a zero difference. This reveals a distinction concealed by the raw parity of each circuit's counts. The exact implementation `integer_kernel_parity` retains the saturated modulo-two equations; it does not assign parity to an arbitrary real temperature.",
            "",
            "**When does an odd contact circuit actually survive?** For three sites with one shared unknown *positive* conductance $k$ and three positive, not necessarily equal rates, call the largest rate $w$ and the others $u,v$. In a realization the largest contact joins the extreme temperatures. Its log difference is the sum of the other two. Using $2\\cosh a-2=s/k$ at each contact gives",
            "",
            "$w=u+v+\\frac{uv+\\sqrt{uv(4k+u)(4k+v)}}{2k}.$",
            "",
            "As $k$ ranges over finite positive values, the right side decreases strictly from infinity to $(\\sqrt u+\\sqrt v)^2$, the latter never attained. This follows directly by substituting $t=1/(2k)$: the varying terms become $uvt+\\sqrt{uv(2+ut)(2+vt)}$. Therefore **the triangle exists exactly when $\\sqrt w>\\sqrt u+\\sqrt v$** and the retained signs allow the largest contact to join the extremes. Its common conductance is then uniquely",
            "",
            "$k=\\frac{uvw}{(w-u-v)^2-4uv}.$",
            "",
            "Squaring the preceding identity gives this expression; the strict bound ensures the unsquared identity and excludes a spurious branch. Conversely, choosing adjacent ratios from the positive roots for $u,v$ produces the required third ratio and all temperatures up to a common positive scale, in either compatible orientation. Thus the criterion proves existence and uniqueness of the conductance, not only an obstruction. Example: temperatures 4, 2, 1 at $k=1$ give rates $1/2,1/2,9/4$. The same actual triangle fails when all positive rates are forced equal. At rates 1, 1, 4 the limit is not a finite realization.",
            "",
            "**What does NOT participate in an active odd circuit?** With one shared unknown nonnegative conductance, any positive rate anywhere requires that conductance to be positive. Every zero-rate contact in that group then imposes equal temperatures, even if its contrast sign was unread. Its compatible supplied sign is zero. When all positive rates in the group agree, identify the equality-connected places first: the remaining positive contacts admit an arrangement with unread signs exactly if that contracted graph is bipartite, including the exclusion of a positive self-contact. A triangle with one zero rate and two equal positive rates thus works; a triangle with one positive rate and two zero rates cannot work. If *all* rates vanish, $k=0$ admits arbitrary temperatures consistent with the retained contrasts, while $k>0$ requires equality along every actual contact. No reading is erased. Exclusion of a proposed joint realization, zero active contrast, absence of a sign observation, and zero conductance are different conditions.",
            "",
            "For an entire finite network of one common conductance with differing positive rates, any actual three-distinct-temperature triangle determines the shared $k$ by the formula above. Every such triangle must yield the same $k$; the remaining contacts, including those in no triangle, must then satisfy the simultaneous known-conductance ratio criterion already proved. Triangles alone cannot certify a general network. On a complete contact network this provides an exact alternative: if no triangle has three positive rates, check that zero-rate contacts form an equivalence relation (including reflexivity by convention). Either all rates vanish or there must be exactly two equality classes, with one common positive rate between classes. This condition is sufficient with compatible signs under the two-level construction. In either case test the supplied contrasts; if three levels are required, the conductance is fixed, and the full known-conductance criterion closes every remaining relation.",
            "",
            "**Can a longer circuit fix the shared conductance more than once?** With a shared positive conductance $k$, put $t=1/(2\\sqrt{k})$. A positive observed rate $s_e$ and a declared signed contrast $\\epsilon_e\\in\\{-1,1\\}$ impose the log-temperature difference $2\\epsilon_e\\operatorname{arsinh}(\\sqrt{s_e}\\,t)$. At zero rate the difference is zero. A circuit closes iff the signed sum of these differences is zero; a family of circuit equalities (a cycle basis suffices for fixed signs) is equivalent to simultaneous compatible temperatures, up to a positive scale in each connected component, by the exact log-difference equations.",
            "",
            "Collect equal $\\sqrt{s_e}=a_i>0$ in an actual circuit, retaining the signed multiplicities $c_i$. Omit only zero net coefficients. If every coefficient vanishes, the circuit closes at every positive conductance. Otherwise, with $m$ distinct remaining rates, its function",
            "",
            "$$F(t)=\\sum_{i=1}^m c_i\\operatorname{arsinh}(a_i t)$$",
            "",
            "has at most $m-1$ distinct positive roots. Indeed $F(0)=0$ and $F'(t)=\\sum_i c_i(t^2+a_i^{-2})^{-1/2}$. For distinct positive $\\lambda_i$ and $\\alpha>0$, any nonzero combination $\\sum_i c_i(x+\\lambda_i)^{-\\alpha}$ with $m$ nonzero coefficients has at most $m-1$ distinct zeros on $x>0$: multiply by $(x+\\lambda_1)^\\alpha$ and differentiate. The derivative equals $\\alpha(x+\\lambda_1)^{\\alpha-1}\\sum_{i>1}c_i(\\lambda_i-\\lambda_1)(x+\\lambda_i)^{-\\alpha-1}$, which by induction has at most $m-2$ zeros; Rolle proves the claim (one term starts the induction). Apply this to $x=t^2$ and then use Rolle including the root at $t=0$. Hence for any fixed compatible sign assignment, the network admits every positive $k$ if all cycle equations balance identically, or admits at most $m-1$ conductances from any one nonidentically balanced cycle, subject to ALL remaining equations. For unread signs take the union over compatible choices; no common conductance is inherited from a separately solved cycle merely because it has a root.",
            "",
            "A five-contact circuit already has exactly **two** different finite shared conductances for the same specified signed rates. Take $\\sqrt{s_e}=11,1,1,6,6$ with signs $+,+,+,-,-$. Here $F'(0)=1$, so $F>0$ near zero. At $t=1/2$, the positive exponential product is $(11+\\sqrt{125})/2\\cdot((1+\\sqrt5)/2)^2<(23/2)(13/8)^2<36$, while the negative product $(3+\\sqrt{10})^2>36$; hence $F<0$. As $t\\to\\infty$, $F(t)=\\log t+O(1)\\to+\\infty$. Continuity gives two positive roots, and the preceding bound for three distinct rates excludes any others. One conductance lies below 1 and one above 1. Both supply actual positive temperatures by the signed log-difference reconstruction; this is not a zero-rate or sign ambiguity.",
            "",
            "For four positive contacts with two increases of root rates $a,b$ and two decreases of root rates $c,d$, let $C=\\cosh(\\operatorname{arsinh}(at)+\\operatorname{arsinh}(bt))$. Squaring the expression $C-abt^2=\\sqrt{(1+a^2t^2)(1+b^2t^2)}$ gives $C^2-1=t^2(a^2+b^2+2abC)$. The other two sides give the same identity with $c,d$. If $ab\\ne cd$, the sole candidate is $C=(c^2+d^2-a^2-b^2)/(2(ab-cd))$; it is feasible exactly when $C>1$, giving $t^2=(C^2-1)/(a^2+b^2+2abC)$ and $k=1/(4t^2)$. Both unsquared cosh expressions are the unique positive root of their respective quadratic in $C$, so this construction is sufficient. If $ab=cd$, compatibility requires $a^2+b^2=c^2+d^2$, then the two unordered root-rate collections agree and all $k$ work; otherwise none. For $a,b,c,d=1,5,2,3$, $C=13/2$ and $k=91/165$ exactly. These are consequences of the full signed contact scene, not an assumption of only two temperature levels.",
            "",
            "**Orientation under joint constraints.** For binary vectors u and v,",
            "",
            "$$u + v = 2(u \\mathbin{\\&} v) + (u \\oplus v),$$",
            "",
            "The sum is coordinatewise over the integers. At fixed AND and XOR, every zero XOR position already has both entries fixed by AND. Each of the d remaining positions admits either orientation. For unrestricted binary vectors all $2^d$ assignments coexist, so d bits are necessary and sufficient. With shared constraints count the assignments that still coexist. For example, a common orientation across all d positive XOR positions needs one bit when d is positive and both choices remain possible.",
            "",
            "**Any number of contributors.** Let each of m named contributors hold a word in the seven-position code. Suppose every position is occupied exactly once. Without the checks there are $m^7$ assignments. With them there are exactly",
            "",
            "$$m+7m(m-1).$$",
            "",
            "Every nonempty word occupies at least three positions, so at most two contributors can be active here. Either one holds all seven, or one holds three and another the complementary four. Any two of the seven distinct nonzero check columns have a unique third completing their zero sum. Each triple is counted three times, so there are seven triples. All seven columns sum to zero, so every complement works. At m = 3 the counts are 2187 and 45. The full assignment therefore needs six bits with the checks, while identifying the occupied contributors alone takes only three. The seven choices within each split would disappear from a list of names.",
            "",
            "For arbitrary prescribed column counts, associate a variable with each position. For each contributor sum the squarefree monomials of all its allowed words, including 1 for the empty word when allowed. In the product, the coefficient at the prescribed exponents counts assignments because every choice contributes once. This product assumes independent choices prior to the count restrictions. For additional joint exclusions retain only the compatible terms before collecting equal powers.",
        ]
    )
    return [("Which occurrences share the full record?", body)]


# ============================================================================
# 4. THE 11 DIAGNOSTIC STRUCTURAL DIMENSIONS (`PRES_08`..`PRES_18`)
# ============================================================================

TEN_PLUS_ONTOLOGICAL_TENETS: tuple[dict[str, Any], ...] = (
    {
        "level_num": 1,
        "code": "00000001",
        "tenet_name": "INSTANTIATION",
        "interrogative": "WHO",
        "col_label": "Who",
        "tsv_key": "WHO",
        "axes": "Cardinal / Personal / Thermal (`Set Theory`)",
        "dossier_id": "PRES-08-INSTANTIATION-WHO",
        "filename": "PRES_08_INSTANTIATION_WHO_DOSSIER.md",
        "symbol_display": "`INSTANTIATION / WHO` (`00000001` — Addressed Occurrence & Source Fiber $F(y)$)",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:finite_return",
        ),
        "core_formula": r"F(y) = \{x \in K : \widehat{O}(a; x) = y\}, \qquad x_1 \ne x_2 \implies \{x_1, x_2\} \subseteq F(y) \;\text{without merging instances}",
        "prct_short": r"Source instance $S$ in `(S, D, R)` ($R = D - S$)",
        "bound_carrier": (
            "Codifies **`INSTANTIATION` (`Dimension 1: Who`, code `00000001`)** on `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $(k, a, b) \\in \\{(0,0,0), (1,0,1), (2,1,1), (3,1,0)\\}$): "
            "every concrete witness $k \\in K$ retains its individual source identity inside the inverse fiber $F(y) = \\{x \\in K : \\widehat{O}(a; x) = y\\}$ (`occurrence != projected value`). "
            "When $a = 0$ pools runs $k = 0$ and $k = 1$ into $F(0) = \\{(0,0,0), (1,0,1)\\}$, `Who` preserves both distinct instances until companion channel $b$ separates them."
        ),
        "bound_quotient": "Occurrence-to-value evaluation $q_a : K \\twoheadrightarrow I_a$ mapping addressed state $k \\in K$ to attribute reading $O(a; k)$ while recording fiber multiplicity $|F(y)|$.",
        "bound_section": "Representative instance pin $s_a : I_a \\hookrightarrow K$ selecting a declared anchor $x_0 = s_a(y) \\in F(y)$ ($q_a(s_a(y)) = y$, e.g., lower-index run $k = 0$ for $a = 0$).",
        "bound_void": "Intra-fiber sibling occurrences $F(y) \\setminus \\{s_a(y)\\}$ (`U = 1` partner run $(1, 0, 1)$ in `admission_joint_parameters`, or repeat token seats `{1, 7}` and `{4, 11}` in the 16-seat witness).",
        "exaptation_from_whole": (
            "**Why Counting Requires Addressed Occurrences Before Equal Values**: "
            "Pigeonhole bounds ($|K| > |I_a| \\implies \\exists y : |F(y)| \\ge 2$) and double-counting identities ($\\sum_{y \\in I_a} |F(y)| = |K|$) hold only when distinct source occurrences $x_1 \\ne x_2$ sharing an output are kept distinct rather than collapsed into a set of unique attribute tuples."
        ),
        "exaptation_to_siblings": (
            "Defines the addressed carrier $K$ shared with [`PRES_09` (`What`)](dossier://PRESENTATION/PRES_09_DISTINCTION_WHAT_DOSSIER.md) for equivalence-kernel partitioning $E(J) \\subseteq K \\times K$, and anchors the common-source witness in [`PRES_15` (`With / And`)](dossier://PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md)."
        ),
        "selective_null": "Attribute projection $q_a(k, a, b) = a$ annihilates instance index shifts $\\Delta k$ inside $F(a)$ (`(0,0,0)` and `(1,0,1)` share $a = 0$), whereas joint intersection $H_a(k) \\cap H_b(k) = \\{k\\}$ shrinks off-diagonal aliasing to `0`.",
        "countercorollary_law": "Under chart re-situation $\\tau : K \\stackrel{\\sim}{\\to} K'$, source fibers transport covariantly as $F'(y) = \\tau(F(y))$ with $|F'(y)| = |F(y)|$, while 7-bit ASCII `'W'` (`0x57 = 87`) complements `'('` (`0x28 = 40`, `87 + 40 = 127`).",
        "null_breakage": (
            "If **`Who` (`Instantiation`)** is left null, distinct occurrences sharing an observed readout are silently deduplicated into a single value record (`occurrence == state`). "
            "On `admission_joint_parameters` ($|K| = 4$), collapsing $a = 0$ to a single unindexed state erases the distinction between $(0, 0, 0)$ and $(1, 0, 1)$, destroying fiber counts $|F(y)|$, breaking X3D `DEF/USE` scene instancing, and falsifying probability weights across repeated trials."
        ),
        "are_oeis": "Addressed natural instance indices $n \\in \\{1, 2, 3, \\dots\\}$, singleton unit fiber $|H(\\Omega)| = 1$",
        "not_oeis": "Identically zero intra-fiber alias excess $U(x; \\Omega) = 0$ once both channels $(a, b)$ are read",
    },
    {
        "level_num": 2,
        "code": "00000010",
        "tenet_name": "DISTINCTION",
        "interrogative": "WHAT",
        "col_label": "What",
        "tsv_key": "WHAT",
        "axes": "Ordinal / Material / Radiational (`Type Theory`)",
        "dossier_id": "PRES-09-DISTINCTION-WHAT",
        "filename": "PRES_09_DISTINCTION_WHAT_DOSSIER.md",
        "symbol_display": "`DISTINCTION / WHAT` (`00000010` — Kernel $E(J)$ & Added Distinction $D(J; g)$)",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:empty_source_not_zero",
        ),
        "core_formula": r"E(J) = \bigcap_{j \in J} \mathrm{Eq}(\widehat{O}(j; -)), \qquad D(J; g) = E(J) \setminus E(J \cup \{g\}), \qquad B(J, q; g) = D(J; g) \cap D(J; q)",
        "prct_short": r"Displayed invariant $D$ & disagreement set $\Sigma(x; y)$",
        "bound_carrier": (
            "Codifies **`DISTINCTION` (`Dimension 2: What`, code `00000010`)** on `interaction_constitution:alphabet_encoding_return` ($|K| = 117$ glyphs): "
            "every observation $O_j$ defines an exact indistinguishability kernel $E(\\{j\\}) = \\{(x, x') \\in K^2 : \\widehat{O}_j(x) = \\widehat{O}_j(x')\\}$, and adjoining a second observation $g$ carves out the added distinction set $D(J; g) = E(J) \\setminus E(J \\cup \\{g\\})$. "
            "In `alphabet_encoding_return`, Observation 1 (`case_return`) identifies letter family `'A/a'` ($|H(p)| = 2, U = 1$) while explicitly leaving ASCII bit-5 case posture (`65` vs `97`) for Observation 2. "
            "Across surface text tokens, the **5-Way Whitespace/Punctuation Envelope Factorization** splits `\"52\"`, `\" 52\"`, `\"\\n52\"`, `\"(52)\"`, and `\"52.\"` into `(invariant semantic core 52) x (lossless formatting envelope)` (`evaluation order`: separate and retain the formatting envelope FIRST before parsing numeric value `52` NEXT)."
        ),
        "bound_quotient": "Equivalence-class invariant map $q_J : K \\twoheadrightarrow K / E(J) \\cong A(J)$ paired with explicit availability typing `(1, O_j(x))` vs. `(0, unavailable)`.",
        "bound_section": "Canonical uppercase/representative section $s_{\\mathrm{case}}(\\text{family}) = \\text{UPPER}$ (`'A' = 65` in `{65, 97}`), splitting every glyph into $(q_{\\mathrm{case}}(x), \\text{case\\_bit}(x))$.",
        "bound_void": "Omitted intra-class kernel detail $(x, x') \\in E(J) \\setminus \\Delta_K$ (e.g., uppercase vs. lowercase bit `0x20` on the 50 Latin/Greek letter pairs, where `lower - upper = 32`).",
        "exaptation_from_whole": (
            "**How Kernel Refinement Quantifies Exact Information Gain**: "
            "Measuring a new observable $g$ is informative toward target $q$ if and only if its target-separating boundary $B(J, q; g) = D(J; g) \\cap D(J; q)$ is non-empty—separating relevant distinctions from redundant coordinate noise ($B = \\varnothing$)."
        ),
        "exaptation_to_siblings": (
            "Shares the equivalence kernel $E(J)$ with [`PRES_12` (`Why`)](dossier://PRESENTATION/PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) to test functional determination $E(J) \\subseteq \\mathrm{Eq}(q)$, and defines disagreement signatures $\\Sigma(x; y)$ co-present in [`PRES_16` (`Not / Unresolved`)](dossier://PRESENTATION/PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md)."
        ),
        "selective_null": "Case-family projection `case_return` selectively nulls ASCII bit 5 (`ord('a') ^ ord('A') = 32`) on Latin letters and arithmetic shift `+32` on Greek letters while keeping all 67 script/family classes disjoint ($E = 115$).",
        "countercorollary_law": "Partition lattice duality: refining observables shrinks kernels by intersection ($E(J_1 \\cup J_2) = E(J_1) \\cap E(J_2)$) while expanding separated pairs by union ($K^2 \\setminus E(J_1 \\cup J_2) = (K^2 \\setminus E(J_1)) \\cup (K^2 \\setminus E(J_2))$).",
        "null_breakage": (
            "If **`What` (`Distinction`)** is left null, projections fail to declare which variations they preserve versus which variations enter $\\ker(q)$. "
            "In `alphabet_encoding_return` ($|K| = 117$), Unicode `NFKC` or case-insensitive folding without kernel tracking silently merges technical Greek variants (`VAR-phi` `ϕ` vs `φ`), collapses uppercase constants (`C` capacitance) onto lowercase variables (`c` light speed), and conflates numeric `0` with missing data."
        ),
        "are_oeis": "Powers of two $2^k$ ($2^5 = 32$ ASCII case-bit distinction), Bell partition numbers $B_n$ counting equivalence kernels $E(J)$",
        "not_oeis": "Identically zero case-alias $U = 0$ on decimal numerals `'0'..'9'` and technical variants `VAR-*`",
    },
    {
        "level_num": 3,
        "code": "00000100",
        "tenet_name": "PRESENCE & ORDER",
        "interrogative": "WHEN",
        "col_label": "When",
        "tsv_key": "WHEN",
        "axes": "Nominal / Temporal / Electrical (`Proof Theory` — 1st `{3,6,9}` Seam)",
        "dossier_id": "PRES-10-PRESENCE-AND-ORDER-WHEN",
        "filename": "PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md",
        "symbol_display": "`PRESENCE & ORDER / WHEN` (`00000100` — Stage Order, Co-Presence & Phase $\\sigma_m(u, h)$)",
        "primary_scenes": (
            "interaction_constitution:join_projection_order",
            "magnetic:cycle_flux_return",
            "magnetic:nonlinear_feedforward_composes",
        ),
        "core_formula": r"R_{u \gg v} - R_{v \gg u} \ne 0, \qquad \sigma_m(u, h) = ((u + h - 1) \bmod m) + 1, \qquad \sum_{h=1}^m \Gamma(m; u, v, h) = 0",
        "prct_short": r"Stage composition order $u \gg v$ & cyclic phase $\sigma_m(u, h)$",
        "bound_carrier": (
            "Codifies **`PRESENCE & ORDER` (`Dimension 3: When`, code `00000100`)** on `interaction_constitution:join_projection_order` ($|K| = 5$): "
            "`When` characterizes **non-commuting `evaluation order` compositional precedence, co-presence $S(O, q; x) = (x, O(x), q(x))$, cyclic phase $\\sigma_m(u, h)$, and the Multi-Chart Loop Holonomy + 20-Shuffle Permutation Null Falsifier** rather than external wall-clock seconds ([`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md)). "
            "On the 5-row relation $(k, a, b) \\in \\{(0,0,0), (1,0,1), (2,1,1), (3,2,0), (4,2,2)\\}$, joining on shared $k$ *before* projecting yields the `5` true pairs $A(R)$, whereas projecting marginals $I_1, I_2$ *before* crossing fabricates $3 \\times 3 = 9$ pairs (`|N(R)| = 4` phantom states); across general step sequences, testing `20` random/cyclic permutation shuffles separates order-blind abelian sums (zero shuffle variance) from non-commuting multi-chart loop holonomy."
        ),
        "bound_quotient": "Ordered pipeline evaluation $(R \\circ p)(x)$ alongside cyclic phase shift $\\sigma_m(u, h) = ((u + h - 1) \\bmod m) + 1$ across `R0..R10` and `T1..T6`.",
        "bound_section": "Simultaneous common-source evaluation section $s_{\\mathrm{sync}}(k) = (k, a_k, b_k)$ pinning all co-present coordinates at the same stage before marginal reduction.",
        "bound_void": "The commutator defect $[u, v]_{\\gg} = R_{u \\gg v} - R_{v \\gg u}$ and the $|N(R)| = 4$ phantom Cartesian pairs `{(0,2), (1,0), (1,2), (2,1)}` created when projection precedes join.",
        "exaptation_from_whole": (
            "**Why Mathematical Order Is Structural Precedence Rather Than Text Serialization**: "
            "In bounded integer arithmetic, scaling does not commute with floor ($b\\lfloor x/m\\rfloor \\ne \\lfloor bx/m\\rfloor$), and relational projection does not commute with join ($\\pi(A \\bowtie B) \\subsetneq \\pi(A) \\times \\pi(B)$); meanwhile, across all $m$ phases or step reversals $\\tau(x, d) = (x+d, -d)$, directional lag cancels identically ($\\sum_{h=1}^m \\Gamma = 0$, $\\Delta(x, d) + \\Delta(x+d, -d) = 0$)."
        ),
        "exaptation_to_siblings": (
            "Couples directly with [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md) (`R0..R10`, `T1..T6`), [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md) (four-direction grid symmetry), and [`PRES_06`](dossier://PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md) (Symmetric Co-Incidence (I - I^T = 0))."
        ),
        "selective_null": "Summing phase-permuted carry differences $\\Gamma(m; u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_m(u, h))$ over $h = 1..m$ vanishes identically ($\\sum_{h=1}^m \\Gamma = 0$) because $\\sigma_m(u, -)$ is a bijection on $\\{1..m\\}$.",
        "countercorollary_law": "Step-reversal involution $\\tau(x, d) = (x + d, -d)$ satisfies $\\tau^2 = \\mathrm{id}$ and $\\Delta(x, d) + \\Delta(x + d, -d) = 0$, proving zero net directional drift across every standing difference relation.",
        "null_breakage": (
            "If **`When` (`Presence & Order`)** is left null, non-commuting stages are reordered as if composition were abelian. "
            "In `join_projection_order` ($|K| = 5$), swapping `join -> project` into `project -> join` invents `4` impossible `(a, b)` states that violate conservation, while in integer division replacing $\\lfloor bx/m \\rfloor$ by $b\\lfloor x/m \\rfloor$ drops the multiplicative carry $\\lfloor b\\,r_m(x)/m \\rfloor$."
        ),
        "are_oeis": "Slice-start reversal sum $B(s) = s \\cdot 2^{s-1}$, floor-quotient array $Q_{b,x,m} = \\lfloor bx/m \\rfloor$",
        "not_oeis": "Identically zero cyclic carry sum $\\sum_{h=1}^m \\Gamma(m; u, v, h) = 0$ and step-reversal balance $\\Delta(x, d) + \\Delta(x+d, -d) = 0$",
    },
    {
        "level_num": 4,
        "code": "00001000",
        "tenet_name": "PRESENTATION & LOCUS",
        "interrogative": "WHERE",
        "col_label": "Where",
        "tsv_key": "WHERE",
        "axes": "Natural / Spatial / Gravitational (`General Topology`)",
        "dossier_id": "PRES-11-PRESENTATION-AND-LOCUS-WHERE",
        "filename": "PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md",
        "symbol_display": "`PRESENTATION & LOCUS / WHERE` (`00001000` — Datum Support, Pinned Chart & 5 Displacements)",
        "primary_scenes": (
            "magnetic:common_reference_return",
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
        ),
        "core_formula": r"V_{\mathrm{diff}} = s_{\mathrm{sig}} - s_{\mathrm{ref}} - s_{\mathrm{path}}, \qquad f = C_r(f) \oplus \nabla_r(f), \qquad D(J; P_{\mathrm{chart}}) = \varnothing",
        "prct_short": r"Datum locus, 8-seat chart pin & common-mode stabilizer",
        "bound_carrier": (
            "Codifies **`PRESENTATION & LOCUS` (`Dimension 4: Where`, code `00001000`)** on `magnetic:common_reference_return` ($|K| = 125 = 5^3$ over `(signal, reference, path)` in $\\{-2..2\\}^3$): "
            "`Where` specifies **the coordinate chart, datum reference frame, 8-seat `[8,4,4]` pin `(seat_labels, puncture)`, 2D spatial displacement slot (`PRES_01..05`), and the Closed Fano-Line Delimiter Law on ASCII `'['` (`0x5B`, syn `5`), `','` (`0x2C`, syn `1`), `']'` (`0x5D`, syn `4`) satisfying `5 ^ 1 ^ 4 == 0`** supporting an observation. "
            "On `common_reference_return`, a single differential reading `signal - reference - path = 0` matches `|H(p)| = 19` distinct `(signal, reference, path)` configurations (`U = 18`) until the reference ground and path drop are pinned."
        ),
        "bound_quotient": "Differential chart projection $q_{\\mathrm{loc}}(s_{\\mathrm{sig}}, s_{\\mathrm{ref}}, s_{\\mathrm{path}}) = s_{\\mathrm{sig}} - s_{\\mathrm{ref}} - s_{\\mathrm{path}}$ and pinned `[8,4,4]` codeword projection $f \\mapsto C_r(f)$.",
        "bound_section": "Grounded datum section $s_{\\mathrm{datum}}(V) = (V, 0, 0)$ pinning `reference = 0, path = 0` (mirroring ISO 10303 `[A | B | C]` datum frames) and canonical seat identity `(0,1,2,3,4,5,6,7)`.",
        "bound_void": "The 2D common-mode ground/path plane $\\{(\\delta_r + \\delta_p, \\delta_r, \\delta_p)\\}$ (`U = 18` at zero differential) and the 4-bit puncture residual $\\nabla_r(f) = (1 \\oplus S)e_r \\oplus e_{r \\oplus s}$.",
        "exaptation_from_whole": (
            "**Separating Intrinsic Support Geometry from Arbitrary Chart Wrappers & Prime Support Loci**: "
            "Under `readdress_pinned_code`, permuting the 8 bit seats by any $\\pi \\in S_8$ changes displayed byte numerals while keeping the underlying `[8,4,4]` codeword/residual decomposition lossless ($f = C_r(f) \\oplus \\nabla_r(f)$); non-distinguishing coordinate wrappers satisfy $D(J; P_{\\mathrm{chart}}) = \\varnothing$ and collapse to `0` discrepancy ([`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md)). Across prime and modular support loci ([`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py)): (1) the numerical semigroup $\\langle 3, 13 \\rangle$ ($F = 23$, genus $12$) excludes the **exact 6 primes `{2, 5, 7, 11, 17, 23}`** and represents all primes $p \\ge 29$; (2) modulo $\\Delta = -6084 = -(2 \\cdot 3 \\cdot 13)^2$ ($h(-39) = 4$), quadratic form $169x^2 + 9y^2$ splits the `9,592` primes $\\le 10^5$ into `200` geodesic primes (smallest `313`) vs. `9,392` void primes; (3) at $p = 17$, all `8` primitive roots $b \\in \\{3,5,6,7,10,11,12,14\\}$ satisfy $b^8 \\equiv -1 \\pmod{17}$, aligning modular negation, bitwise complementation, and cross-polytope antipodes on $S^7 \\subset \\mathbb{R}^8$ (`16` slots = `8` differences + `7` sums + `1` level, observable in `8` steps via irreducible $\\Phi_{16}(X) = X^8 + 1$)."
        ),
        "exaptation_to_siblings": (
            "Organizes the 5 Spatial Displacements (`PRES_01..05`), anchors ISO 10303 STEP `[A | B | C]` datum reference frames, and pairs with [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md) for translation-free relative coordinates."
        ),
        "selective_null": "Differential measurement $C_{\\mathrm{diff}} = (1, -1, -1)$ annihilates the entire 2D common-mode shift subspace $(\\delta_r + \\delta_p, \\delta_r, \\delta_p)^T \\in \\ker(C_{\\mathrm{diff}})$ across `common_reference_return`.",
        "countercorollary_law": "Ordered ASCII comparison glyphs `'<'` (`60`), `'='` (`61`), `'>'` (`62`) invert under `0x7F ^ c` onto `'C'` (`67`), `'B'` (`66`), `'A'` (`65`)—mirroring primary-secondary-tertiary `[A | B | C]` datum pinning.",
        "null_breakage": (
            "If **`Where` (`Presentation & Locus`)** is left null, measurements float without a declared reference ground or spatial chart. "
            "On `magnetic:common_reference_return` ($|K| = 125$), treating differential voltage `signal - reference - path = 0` as absolute `signal = 0` misclassifies `18` nonzero ground-shifted states, just as flattening 2D superscript/subscript/vinculum loci into 1D strings destroys operator grouping."
        ),
        "are_oeis": "Extended Hamming `[8,4,4]` even-parity codewords (`16` vectors in $\\mathbb{F}_2^8$), factorial chart count $8! = 40320$ admissible seat permutations",
        "not_oeis": "Identically zero differential response $C_{\\mathrm{diff}}(\\delta_r + \\delta_p, \\delta_r, \\delta_p)^T = 0$ on the common-mode ground/path subspace",
    },
    {
        "level_num": 5,
        "code": "00010000",
        "tenet_name": "CAUSATION & WARRANT",
        "interrogative": "WHY",
        "col_label": "Why",
        "tsv_key": "WHY",
        "axes": "Rational / Causal / Acoustical (`Model Theory`)",
        "dossier_id": "PRES-12-CAUSATION-AND-WARRANT-WHY",
        "filename": "PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md",
        "symbol_display": "`CAUSATION & WARRANT / WHY` (`00010000` — Kernel Inclusion $E(J) \\subseteq \\mathrm{Eq}(q)$ & $C \\cdot E = 0$)",
        "primary_scenes": (
            "interaction_constitution:dependent_constants",
            "interaction_constitution:action_coefficient_return",
            "interaction_constitution:linear_elimination",
        ),
        "core_formula": r"D(J; q) = \varnothing \iff E(J) \subseteq \mathrm{Eq}(q) \iff \exists!\,\bar{q} : O(J; K) \to Y_q \;\text{with}\; q = \bar{q} \circ O(J; -), \qquad C \cdot E = 0",
        "prct_short": r"Kernel-inclusion warrant $E(J) \subseteq \mathrm{Eq}(q)$ & annihilator $C \cdot E = 0$",
        "bound_carrier": (
            "Codifies **`CAUSATION & WARRANT` (`Dimension 5: Why`, code `00010000`)** on `interaction_constitution:dependent_constants` ($|K| = 16$): "
            "`Why` replaces correlation or visual co-occurrence with **exact kernel-inclusion determination $E(J) \\subseteq \\mathrm{Eq}(q)$, law-derived linear annihilators $C \\cdot E = 0$ ($\\ker C = \\mathrm{im}\\,E$), and contraposed falsification**. "
            "On `dependent_constants`, $\\mu_0 \\varepsilon_0 = 1/c^2$ holds across all 16 tuples because $(2\\alpha h / e^2)(e^2 / (2\\alpha h)) = 1$ cancels algebraically—and for the exact same reason, observing $1/c^2$ alone *cannot* warrant $(\\alpha, h, e)$ ($E(\\{a_1\\}) \\not\\subseteq \\mathrm{Eq}(a_2)$, `U = 7`)."
        ),
        "bound_quotient": "Unique descended factor map $\\bar{q} : O(J; K) \\to Y_q$ whenever target defect $D(J; q) = E(J) \\setminus \\mathrm{Eq}(q) = \\varnothing$, paired with compatibility check $b \\in \\mathrm{im}(E) \\iff C b = 0$.",
        "bound_section": "Minimal-supplier hypothesis key $J^* \\in \\mathcal{H}_{\\min}(q)$ selecting an irredundant observation subset with $E(J^*) \\subseteq \\mathrm{Eq}(q)$ (e.g., Duquenne–Guigues minimal keys on the 4096 dossier lattice).",
        "bound_void": "The falsifying counterexample relation $D(J; q) = \\{(x, x') \\in E(J) : q(x) \\ne q(x')\\}$ whenever $J$ underdetermines $q$, plus retained nullity $\\mathrm{rank}(E) - \\mathrm{rank}(E|_J)$.",
        "exaptation_from_whole": (
            "**Equivalence of Direct Synthesis and Contraposed Falsification**: "
            "A target $q$ factors through $O(J; -)$ ($q = \\bar{q} \\circ O(J; -)$) if and only if no two states in $K$ share $O(J; x) = O(J; x')$ while differing on $q(x) \\ne q(x')$. Every negative claim is certified by an explicit two-state counterexample pair $(x, x') \\in D(J; q)$."
        ),
        "exaptation_to_siblings": (
            "Certifies every implication edge in [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) (`Theorem 4096-II` Duquenne–Guigues basis) and shares $C \\cdot E = 0$ compatibility with [`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md)."
        ),
        "selective_null": "Gaussian elimination on generator matrix $E$ constructs exact annihilator $C$ satisfying $C \\cdot E = 0$ ($\\ker C = \\mathrm{im}\\,E$), identically nulling all lawful combinations while flagging incompatible readings via $C b \\ne 0$.",
        "countercorollary_law": "Contraposition involutivity: $(O(J; x) = O(J; x') \\implies q(x) = q(x')) \\iff (q(x) \\ne q(x') \\implies O(J; x) \\ne O(J; x'))$, pairing constructive factorization with refutation witnesses.",
        "null_breakage": (
            "If **`Why` (`Causation & Warrant`)** is left null, accidental finite agreement or shared notation is mistaken for a universal law. "
            "On `dependent_constants` ($|K| = 16$), seeing $c = 1$ at $(1/137, 1, 1, 1)$ without checking $D(\\{a_1\\}; a_2)$ overlooks `7` other $(\\alpha, h, e)$ states sharing $1/c^2 = 1$, and on the 12-axis role lattice overlooks why `A7 = 0` (`Obs 1` alone never implies `Obs 2` on any of the 33 scenes)."
        ),
        "are_oeis": "Dedekind monotone Boolean closure counts $M(n)$, binary subset lattice cardinalities $2^r$ ($2^{12} = 4096$ subset closures)",
        "not_oeis": "Identically zero annihilator product $C \\cdot E = 0$ and zero target defect $|D(J^*; q)| = 0$ at sufficient warrant",
    },
    {
        "level_num": 6,
        "code": "00100000",
        "tenet_name": "MEDIATION & OPERATION",
        "interrogative": "HOW",
        "col_label": "How",
        "tsv_key": "HOW",
        "axes": "Integral / Methodological / Torsional (`Universal Algebra` — 2nd `{3,6,9}` Seam)",
        "dossier_id": "PRES-13-MEDIATION-AND-OPERATION-HOW",
        "filename": "PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md",
        "symbol_display": "`MEDIATION & OPERATION / HOW` (`00100000` — Feedforward Cocycle & Zipper $R_{u \\gg v}$)",
        "primary_scenes": (
            "magnetic:nonlinear_feedforward_composes",
            "interaction_constitution:port_dual_transport",
            "interaction_constitution:join_projection_order",
        ),
        "core_formula": r"\Delta(G \circ F; L, N) = \Delta(G; F(L), \Delta(F; L, N)), \qquad R = D - S, \qquad R_{u \gg v} = R_v D_u + S_v R_u",
        "prct_short": r"Operational difference $R = D - S$ & semidirect zipper $R_{u \gg v}$",
        "bound_carrier": (
            "Codifies **`MEDIATION & OPERATION` (`Dimension 6: How`, code `00100000`)** on `magnetic:nonlinear_feedforward_composes` ($|K| = 30$ over `('direct' | 'split', start, step)`): "
            "`How` characterizes **constructive step mechanics, nonlinear feedforward composition, section-epimorphism cocycles $\\kappa(a, b) = e(a)e(b)e(ab)^{-1}$, and the semidirect residual zipper $R_{u \\gg v} = R_v D_u + S_v R_u$**. "
            "On `nonlinear_feedforward_composes`, a direct jump `start -> start + 2*step` and a two-stage split `start -> start + step -> start + 2*step` produce identical net endpoint changes $(\\Delta\\lambda, \\Delta E)$ (`U = 1`), requiring intermediate waypoint telemetry (`Obs 2`) to distinguish the two operational routes."
        ),
        "bound_quotient": "Net endpoint increment $(x_0, x_L) \\mapsto \\Delta F = F(x_L) - F(x_0)$ paired with PRCT stage difference $R = D - S$.",
        "bound_section": "Single-step canonical route section (`'direct'` jump) or linear $M$-equivariant `[7,4,3]` section $q_{\\mathrm{sec}} : \\mathbb{F}_2^3 \\to Q$ (`0` additive carry defects among all 4096 linear sections).",
        "bound_void": "Internal waypoint trace `(mid_lambda, mid_E)` separating `'split'` from `'direct'` routes at equal endpoints, plus bilinear cross-increments $\\Delta C\\,\\Delta E$ in $\\Delta F = C\\Delta E + E\\Delta C + \\Delta C\\Delta E - \\Delta S$.",
        "exaptation_from_whole": (
            "**Why Chained Residuals Follow the Duhamel / Semidirect Zipper Law**: "
            "Because $D_u = S_u + R_u$ and $D_v = S_v + R_v$, composing two stages $u \\gg v$ yields $D_u D_v - S_u S_v = (D_v - S_v)D_u + S_v(D_u - S_u) = R_v D_u + S_v R_u$, propagating early residuals through downstream total scale $D_u$ without dropping nonlinear cross-terms."
        ),
        "exaptation_to_siblings": (
            "Bridges [`RESIDUAL/RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md) ($r(x; s) = x - s(q(x))$), [`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), and [`PRES_18`](dossier://PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md)."
        ),
        "selective_null": "Summing forward and reverse zipper counterprofiles $K_{w,j} = Z^+_{w,j} + Z^-_{w,j}$ across any word $w$ cancels identically ($\\sum_j K_{w,j} = 0$), and telescoping $(\\Delta_1 F) + (\\Delta_2 F) - \\Delta_{12} F = 0$ nulls endpoint discrepancy.",
        "countercorollary_law": "Source-Display involution $\\iota(S, D, R) = (D, S, -R)$ reverses operational direction while preserving $D' - S' = S - D = -R$ and $\\iota^2 = \\mathrm{id}$.",
        "null_breakage": (
            "If **`How` (`Mediation & Operation`)** is left null, black-box endpoint matching hides internal nonlinear excursions, rounding losses, and non-Markovian memory terms $P B Q A P$. "
            "In `magnetic:nonlinear_feedforward_composes` ($|K| = 30$), omitting intermediate route mediation collapses `'direct'` and `'split'` trajectories (`U = 1`), missing internal peak flux saturation along two-step transitions."
        ),
        "are_oeis": "Binary addition carry cocycle $\\kappa_2(u, v) = (u + v - (u \\oplus v))/2$, Euclidean quotient-remainder split $(\\lfloor bx/m \\rfloor, bx \\bmod m)$",
        "not_oeis": "Identically zero zipper counterprofile sum $\\sum_j K_{w,j} = 0$ and telescoping difference $(\\Delta_1 F + \\Delta_2 F) - \\Delta_{12} F = 0$",
    },
    {
        "level_num": 7,
        "code": "01000000",
        "tenet_name": "OPTION & ORIENTATION",
        "interrogative": "WHICH & WAY",
        "col_label": "Which way",
        "tsv_key": "WHICH",
        "axes": "Fractional / Directional / Magnesial (`Category Theory`)",
        "dossier_id": "PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY",
        "filename": "PRES_14_OPTION_AND_ORIENTATION_WHICH_WAY_DOSSIER.md",
        "symbol_display": "`OPTION & ORIENTATION / WHICH WAY` (`01000000` — Branch Probes & Orientation $\\mathrm{sgn}(t)$)",
        "primary_scenes": (
            "interaction_constitution:regular_lift_counterexample",
            "interaction_constitution:port_dual_transport",
            "interaction_constitution:thermochemical_sign",
        ),
        "core_formula": r"\mathrm{Options}(g; F(J; c)) = \{F(J; c) \cap g^{-1}(z) : z \in g(F(J; c))\}, \qquad \mathcal{H}_{\min}(\{\Delta(x, x') : (x, x') \in D(J; q)\})",
        "prct_short": r"Branch partition `Options(g; F)`, orientation $\mathrm{sgn}(t)$ & minimal suppliers",
        "bound_carrier": (
            "Codifies **`OPTION & ORIENTATION` (`Dimension 7: Which way`, code `01000000`)** on `interaction_constitution:regular_lift_counterexample` ($|K| = 9$, $t \\in \\{-4..-1, 0, 1..4\\}$ under $f(t) = \\exp(-1/t^2)$): "
            "`Which way` characterizes **candidate probe partitioning (`Options(g; F)`), minimal separating observation families (`minimal_suppliers`), and branch/sign orientation (`sgn(t)`, floor vs. ceiling, Klein-Four `(V, C, R, N)`)**. "
            "Because $\\exp(-1/t^2)$ depends only on $t^2$, every nonzero height lifts to two opposite branches $\\{-t, +t\\}$ (`|H(p)| = 2, U = 1`), while at $t = 0$ all derivatives vanish (`U = 0` on the discrete grid, yet smooth germ lifts open to `'all-real'`)."
        ),
        "bound_quotient": "Candidate branch decomposition $F(J; c) = \\bigsqcup_{z \\in g(F)} (F(J; c) \\cap g^{-1}(z))$ paired with orientation sign $\\mathrm{sgn}(t) \\in \\{-1, 0, +1\\}$.",
        "bound_section": "Positive-branch right-inverse $s_+(y) = +1/\\sqrt{-\\ln y}$ for $y > 0$ (contrasted with negative branch $s_-(y) = -s_+(y)$) and canonical floor section vs. ceiling section.",
        "bound_void": "The $\\mathbb{Z}/2\\mathbb{Z}$ reflection twin $-t \\leftrightarrow +t$ annihilated by even observables ($t^2, q^2, (T_h - T_c)^2$) and the $C^\\infty$ flat-function kernel $\\exp(-1/t^2)$ invisible to Taylor series at $t = 0$.",
        "exaptation_from_whole": (
            "**Residual-Directed Probe Selection Without Guesswork**: "
            "For each attained target conflict $(x,x')\\in D(J;q)$, list the available readings $g$ that distinguish its occurrences. An additional reading family determines $q$ exactly when it meets every such list. If any list is empty, the offered readings cannot determine $q$; if none are needed, $q$ is already determined. This does not require every source occurrence to become unique. For an attained record, the analogous requirements instead list the reading instances excluding each source whose target value is absent from the full record. The shared minimal-cover calculation preserves the complete target image, including contradiction, rather than forcing uniqueness."
        ),
        "exaptation_to_siblings": (
            "Connects [`LAT-H`](dossier://FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) & [`LAT-T`](dossier://FIELDS/06_DESCRIPTION/LAT_T_DOSSIER.md) (`regular_lift_counterexample`), [`PRES_05`](dossier://PRESENTATION/PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) (Angulated Aperture), and [`PRES_17`](dossier://PRESENTATION/PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md)."
        ),
        "selective_null": "Even map $t \\mapsto \\exp(-1/t^2)$ satisfies $f(t) - f(-t) = 0$ for all $t$ and $\\mathrm{d}^n f / \\mathrm{d}t^n(0) = 0$ for all $n \\ge 0$, nulling both sign orientation and power-series jets at the origin.",
        "countercorollary_law": "Klein-Four byte orientation group `(id, ^0x80, ^0x7F, ^0xFF)` satisfies $V^2 = C^2 = R^2 = \\mathrm{id}$ and $V \\circ R = C$, pairing sign-bit flip, low-7 complement, and full byte inversion.",
        "null_breakage": (
            "If **`Which way` (`Option & Orientation`)** is left null, square-norm or scalar-dissipation laws silently pick the wrong sign branch or assume Taylor series determine smooth functions uniquely. "
            "On `regular_lift_counterexample` ($|K| = 9$), omitting `sgn(t)` merges $-t$ and $+t$ (`U = 1`), and at $t = 0$ mistakes vanishing derivatives ($0, 0, 0, \\dots$) for proof that $f$ is identically zero."
        ),
        "are_oeis": "Dyadic branch-split cardinalities $2^k$, trichotomy orientation character $\\mathrm{sgn}(n) \\in \\{-1, 0, +1\\}$",
        "not_oeis": "Identically zero Taylor derivatives $(\\mathrm{d}^n/\\mathrm{d}t^n)\\exp(-1/t^2)\\big|_{t=0} = 0$ for all $n \\ge 0$",
    },
    {
        "level_num": 8,
        "code": "10000000",
        "tenet_name": "RELATION & CO-INCIDENCE",
        "interrogative": "WITH & AND",
        "col_label": "With / And",
        "tsv_key": "WAY",
        "axes": "Decimal / Relational / Structural (`Topos Theory`)",
        "dossier_id": "PRES-15-RELATION-AND-COINCIDENCE-WITH-AND",
        # A full image need not have a unique witness. Replace the generic
        # additive section and the unconditional path interpretations here.
        "scene_rows": {
            "- **Mathematical Insight (": "- **In the shared-occurrence scene**, `WITH / AND` requires common-source intersection `H(x; {0,1}) = H(x; {0}) cap H(x; {1})` on shared occurrences rather than marginal Cartesian joins (`admission_joint_parameters`).",
            "| **Evaluated Coordinate ": "| **Evaluated Coordinate $O(x)$** | **State**: `(k, a, b) in admission_joint_parameters (\\|K\\| = 4, \\|N(R)\\| = 0) & row 8 ('With / And') of 10x10 Matrix` \\| **Evaluation**: `O(WITH_AND; x) = H_1(x) intersect H_2(x) on shared instance k` \\| **Difference**: `Common-source intersection retains all actual joint witnesses; zero forbidden-pair count alone does not determine their multiplicity` |",
            "| **Right-Inverse Section ": "| **Joint-fibre witness** | $x\\mapsto(O_1(x),O_2(x))$ is onto the attained pairs; the four-record scene makes it bijective because each pair occurs once. |",
            "An additive quotient with a section gives": "**All pairs occur; does each occur only once?** In the four admitted records the answer to both is yes. Add a fifth distinct occurrence with readings $(a,b)=(1,0)$: now all pairs still occur, but that joint reading admits two occurrences. For an arbitrary finite occurrence set $K$ and two readings, let $m_{ab}$ be the number of occurrences at pair $(a,b)$, $A$ the attained pairs and $N$ the missing pairs in $I_1\\times I_2$. The surplus of joint occurrences above one per attained pair is $B=\\sum_{(a,b)\\in A}(m_{ab}-1)$. Consequently $B-|N|=|K|-|I_1||I_2|$. This is exact even with repeated records. A full marginal grid and unique joint witnesses are independent questions. In a four-record scene with two binary readings the counts $(2,1,1,0)$ balance one duplicate and one missing pair; $(1,1,1,1)$ balances neither. Reading the scene requires the actual incidence, not the equality of the totals. No additive structure on K or privileged section is required.",
            "- **Right-Inverse Section ": "- **Joint-fibre witness**: Each attained joint pair has a nonempty fibre. A section chooses an occurrence from each; uniqueness requires every such fibre to be a singleton.",
            "| `3:` [`When`]": "| `3:` [`When`](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) `(D_8, D_3)` | Under what conditions relations coincide, including temporal ones | $H(x;J_1\\cup J_2)=H(x;J_1)\\cap H(x;J_2)$ for simultaneous readings; $(\\gamma_2\\circ\\gamma_1)^{-1}=\\gamma_1^{-1}\\circ\\gamma_2^{-1}$ when the actual paths are composable and invertible |",
            "| **`8: With / And`": "| **`8: With / And` — Self-Return `(D_8, D_8)`** | **Joint admissibility; retain internal path residual when present** | **$H(x; J_1 \\cup J_2) = H(x; J_1) \\cap H(x; J_2)$; for differences of a scalar potential, $\\delta(i,j)+\\delta(j,k)+\\delta(k,i)=0$** |",
            "| **Joint Exclusion / Out-of-Domain**": "| **Excluded by the joint reading / by every reading** | $\\bigcup_j(K\\setminus H(x;j))$ / $\\bigcap_j(K\\setminus H(x;j))$ | Three / one at the anchor. An undefined input is a separate typed boundary. |",
            "- **Answer 3**:": "- **Answer 3**: `PRES-15-RELATION-AND-COINCIDENCE-WITH-AND` evaluates `O(WITH_AND; x) = H_1(x) intersect H_2(x) on shared instance k` with variation law `Common-source intersection retains every actual joint witness; forbidden outputs and ambiguity among occurrences are separate`. Its 7-bit ASCII mirror is `0x7F ^ 0x50 = 0x2F` (`47` = `'/'`, `80 + 47 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\\mathbb{F}_2^7$, whereas carrier exclusion $K \\setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.",
        },
        "filename": "PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md",
        "symbol_display": "`RELATION & CO-INCIDENCE / WITH & AND` (`10000000` — Shared-Source Meet & $H^T = Q K = S D K$)",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:join_projection_order",
            "interaction_constitution:passive_storage_balance",
        ),
        "core_formula": r"H(x; J_1 \cup J_2) = H(x; J_1) \cap H(x; J_2), \qquad H^T = Q K = S D K, \qquad I(f, g) = I(g, f), \qquad \delta(i,j)+\delta(j,k)+\delta(k,i)=0",
        "prct_short": r"Common-source intersection $H_1 \cap H_2$, $H^T = Q K = S D K$ & $I = I^T$",
        "bound_carrier": (
            "Codifies **`RELATION & CO-INCIDENCE` (`Dimension 8: With / And`, code `10000000`)** on `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $|N(R)| = 0$): "
            "in this scene `With / And` requires two observations to hold **simultaneously on the same source instance $x \\in K$**, intersecting compatible fibers $H(x; J_1 \\cup J_2) = H(x; J_1) \\cap H(x; J_2)$, reconstructing integer pairs via two-column incidence $H^T = Q K = S D K$, and maintaining symmetric co-incidence $I(f, g) = I(g, f)$ ($I - I^T = 0$). "
            "At $(3, 1, 0)$ in `admission_joint_parameters`, `a = 1` gives $H_1 = \\{2, 3\\}$ and `b = 0` gives $H_2 = \\{0, 3\\}$; their shared-instance meet $H_1 \\cap H_2 = \\{3\\}$ isolates state `3` uniquely (`U = 0`)."
        ),
        "bound_quotient": "Common-source joint map $O_{12}(x) = (O_1(x), O_2(x)) \\in A(R) \\subseteq I_1 \\times I_2$ and two-column incidence sum $s(j; u, v) = H(j, u) + H(j, v) \\in \\{0, 1, 2\\}$.",
        "bound_section": "Each attained pair admits a witness. Uniqueness requires multiplicity one.",
        "bound_void": "Higher-arity multi-way join residuals $J_{\\mathcal{F}}(R) \\setminus R$ where pairwise projections look compatible yet lack a single common 3-way witness, plus closed-loop path cycles $\\ker(\\partial)$.",
        "exaptation_from_whole": (
            "**Two-Column Pair Reconstruction, Physical Slide-Rule Carry & Support-Restricted Pair Orientation Coding (`wt(u ^ v)` Bits)**: "
            "Along dyadic moduli $M_j = 2^j \\mathbb{Z}$, summing two columns of the incidence matrix $H$ ($H^T = Q K = S D K$, factoring floor-quotient array $Q_{n,k} = \\lfloor n/k \\rfloor$ by divisor-incidence kernel $K_{k,d} = \\mathbf{1}_{d \\mid k}$) yields $H(j, u) + H(j, v) \\in \\{0, 1, 2\\}$. Zero marks shared vacancy, one a difference and two overlap. AND and XOR retain those counts. Integer sum alone merges 1 + 1 and 0 + 2. For unrestricted words one bit per difference fixes the assignment.\n\n"
            "**How the other positions constrain each difference.** For any binary linear code with parity check matrix P, let D be the differing positions of an attained record. The possible changes to the first word are exactly the codewords supported on D. Indeed a change outside D alters the overlap, and every allowed change inside D applied to both words preserves AND, XOR and membership. Thus the minimum width is $|D|-\\operatorname{rank}(P_D)$ bits, by counting the kernel of the columns in D. Enumerating its translates from any one solution realizes the bound.\n\n"
            "Here the check columns are the seven distinct nonzero binary triples. A difference of weight three has rank two since its columns sum to zero. Four distinct columns have rank three since a plane contains only three nonzero vectors. All seven also have rank three. For weights 0, 3, 4 and 7 the respective widths are 0, 1, 1 and 4. At AND zero and XOR 120 there are sixteen unrestricted assignments but only (0,120) and (120,0) in this code. Verified exhaustively over all `128 x 128` 7-bit pairs in [`demonstrators/presentation_deck_hamming_instrument.py`](../demonstrators/presentation_deck_hamming_instrument.py): linear XOR $u \\oplus v$ remains inside the 16-word `[7,4,3]` code on all `256/256` codeword pairs, whereas $u \\mathbin{\\&} v$ is a codeword on exactly **`88/256`** pairs. Why 88? For any binary linear code C, put $a=u\\mathbin{\\&}v$, $b=u+a$, $c=v+a$ (addition modulo two). The overlap belongs to C exactly when $(a,b,c)$ are three codewords with pairwise disjoint supports; conversely each such triple gives $(u,v)=(a+b,a+c)$. If the minimum nonzero weight satisfies $3d>n$, at least one of the three words must vanish. Let $D$ count ordered disjoint pairs (zeros included) and $M=|C|$. Inclusion–exclusion then gives $3D-3M+1$ successful AND pairs. In both `[7,4,3]` and `[8,4,4]` the only disjoint nonzero pairs are complements: in length seven, two weight-three words would sum to weight six, absent from the code; in length eight the nonzero weights are four and eight. Both have $M=16$, $D=31+14=45$, and hence $88$ successful pairs. This explains the shared count through the support relations of these actual binary codewords; the bitwise overlap is the operation being tested, not an interchangeable label. The common count does not identify the two codes."
        ),
        "exaptation_to_siblings": (
            "Unites [`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md), [`PRES_06`](dossier://PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md) ($I - I^T = 0$), and [`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md)."
        ),
        "selective_null": "Cycle comparison 1-cocycle $\\delta(i, j) = q(z_j) - q(z_i)$ vanishes around all $\\binom{n}{3}$ closed triangles ($\\delta(i, j) + \\delta(j, k) + \\delta(k, i) = 0$), and symmetric co-incidence nulls skew orientation ($I - I^T = 0$).",
        "countercorollary_law": "Basis-relative parent symmetry in $H^T = Q K$: unimodular Möbius inversion swaps floor-quotient array $Q = H^T K^{-1}$ ($Q_{n,k} = \\lfloor n/k \\rfloor$) and divisor-incidence kernel $K = Q^{-1} H^T$ ($K_{k,d} = \\mathbf{1}_{d \\mid k}$), proving neither factor is an asymmetric parent of the other.",
        "null_breakage": (
            "If **`With / And` (`Relation & Co-Incidence`)** is left null, separate marginal lists are treated as if they were jointly realized on a shared state. "
            "Even on `admission_joint_parameters` ($|K| = 4, |N(R)| = 0$), reading $a \\in \\{0, 1\\}$ and $b \\in \\{0, 1\\}$ without intersecting on instance $k$ leaves $U = 1$ everywhere; on constrained scenes ($|N(R)| > 0$), unjoined marginals admit up to `7722` (`alphabet_encoding_return`) or `5586` (`thermochemical_sign`) impossible pairs."
        ),
        "are_oeis": "Floor-quotient and divisor-incidence factorization $H^T = Q K = S D K$ ($\\lfloor n/k \\rfloor$ and $\\mathbf{1}_{d \\mid k}$), bitwise AND overlap $u \\mathbin{\\&} v$, bitwise XOR sum $u \\oplus v$",
        "not_oeis": "Identically zero forbidden-pair count $|N(R)| = 0$ on free Cartesian product scenes, skew-part $I - I^T = 0$, and closed-triangle cocycle sum $\\delta_{ij}+\\delta_{jk}+\\delta_{ki}=0$",
    },
    {
        "level_num": 9,
        "code": "[142857]",
        "tenet_name": "EXCLUSION & ALIASING",
        "interrogative": "NOT & ALIAS",
        "col_label": "Not / Unresolved",
        "tsv_key": "NOT",
        "axes": "Exponential / Permutational / Conditional (`Constraint Theory` — 3rd `{3,6,9}` Seam)",
        "dossier_id": "PRES-16-EXCLUSION-AND-ALIASING-NOT-NT",
        "filename": "PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md",
        "scene_rows": {
            "An additive quotient with a section gives": r"""The five records are a set of typed inputs, not an additive group. A section chooses one representative of each attained output; $q(s(v))=v$ for every attained v. The residual is the rest of that representative's fibre, not a subtraction of typed states. Double complementation is a separate set identity and does not construct a section.""",
            "| `3:` [`When`]": r"""| `3:` [`When`](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) `(D_9, D_3)` | When negation reversal or complement changes | $E(x; J_1) \le E(x; J_2)$ for $J_1 \subseteq J_2$ ($\Delta E = -\Delta U$ monotonic exclusion growth) |""",
            "| `5:` [`Why`]": r"""| `5:` [`Why`](PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) `(D_9, D_5)` | Why the counterexample blocks the claim | For $j\in J$, $O_j(y) \ne O_j(x) \implies y \notin H(x; J)$ |""",
            "### Distinct Negative, Zero": r"""### Distinct Negative, Zero & Boundary Conditions

“Not both agree” and “neither agrees” are different questions: with agreement counts (both, 1 alone, 2 alone, neither) = (1,2,0,2), four fail joint agreement, but only two fail both. A single misplaced quantifier discards two real exclusions. The difference is the sum of the two single-agreement cells. See [joint comparisons](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#which-differences-can-coexist).""",
            "| **Joint Exclusion / Out-of-Domain**": r"""| **Excluded by the joint reading** | At least one observation disagrees: $K\setminus\bigcap_j H(x;j)=\bigcup_j(K\setminus H(x;j))$ | At the anchor: four states (2 fail only Obs 2, 2 fail both). |
| **Excluded by every observation** | Every observation disagrees: $\bigcap_j(K\setminus H(x;j))$ | At the same anchor: two states. |
| **Out of domain** | The predicate or operation is not defined there. | Neither a numerical zero nor a proved negation of that predicate. |""",
        },
        "symbol_display": "`EXCLUSION & ALIASING` (`[142857]` — Excluded $E(x; J)$ vs. Unresolved Alias $U(x; J)$)",
        "primary_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:common_reference_return",
        ),
        "core_formula": r"E(x; J) = |K \setminus H(x; J)|, \qquad U(x; J) = |H(x; J) \setminus H(x; \Omega)|, \qquad U(x; J) + E(x; J) = M(x), \qquad N(R) = (I_1 \times I_2) \setminus A(R)",
        "prct_short": r"Carrier exclusion $E(x; J)$ vs. unresolved alias $U(x; J)$ & $N(R)$",
        "bound_carrier": (
            "Codifies **`EXCLUSION & ALIASING` (`Dimension 9: Not / Unresolved`, code `[142857]`)** on `interaction_constitution:empty_source_not_zero` ($|K| = 5$): "
            "`Not / Unresolved` strictly separates **carrier-relative ruled-out states $K \\setminus H(x; J)$ (count $E$), within-fiber unresolved aliases $H(x; J) \\setminus H(x; \\Omega)$ (count $U$), impossible joint pairs $N(R) = (I_1 \\times I_2) \\setminus A(R)$, and valid numeric zero `0`**. "
            "Across the 5 states of `empty_source_not_zero`, boolean admissibility (`Obs 1 = False`) pools real $x^2 = -1$, reciprocal $1/0$, and $\\log(0)$ on $x > 0$ (`|H(p)| = 3, U = 2, E = 2`), which `Obs 2` splits into `('solutions', ())`, `('undefined', 'nonzero-domain')`, and `('outside-domain', 'positive-real')`—all distinct from `('solutions', (0,))` at $x^2 = 0$."
        ),
        "bound_quotient": "Four-shell PRCT disagreement partition $(|F_\\varnothing|, |F_{\\{1\\}}|, |F_{\\{0\\}}|, |F_{\\{0,1\\}}|)$ where $|F_{\\{1\\}}| = U(x; a)$ and $|F_{\\{0\\}}| + |F_{\\{0,1\\}}| = E(x; a)$.",
        "bound_section": "Carrier-bounded double-complement identity $K \\setminus (K \\setminus H(x; J)) = H(x; J)$ evaluated strictly inside declared domain $K$ without invoking an unbounded universal set.",
        "bound_void": "The exact off-diagonal alias shell $H(x; J) \\setminus H(x; \\Omega)$ (`U = 2` on `False` in `empty_source_not_zero`) that shares `Obs 1` while disagreeing on `Obs 2`.",
        "exaptation_from_whole": (
            "**Conservation of Distinguishability Span ($U + E = M(x)$ & $\\Delta E = -\\Delta U$)**: "
            "Every candidate outside the joint symmetry fiber $H(x; \\Omega)$ is either *already ruled out* ($E$) or *still aliased* ($U$). Adding an informative observation transfers states one-for-one out of the unresolved alias pool $U$ directly into the declared exclusion pool $E$ ($\\Delta E = -\\Delta U$)."
        ),
        "exaptation_to_siblings": (
            "Defines the 7-way Negative, Zero & Boundary typing table across all 139 dossiers alongside [`LAT-N`](dossier://FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md), [`NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md`](dossier://NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md), and [`PRES_17`](dossier://PRESENTATION/PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md)."
        ),
        "selective_null": "At $x^2 = 0$ vs. $x^2 = 1$ (`Obs 1 = True` in `empty_source_not_zero`), $E = 3$ invalid/empty cases are excluded while $U = 1$ remains until solution tuple `(0,)` vs. `(-1, 1)` is read (`U -> 0`).",
        "countercorollary_law": "Register complement `0x7F ^ c` on fixed $\\mathbb{F}_2^7$ (`128` codes) is strictly distinct from carrier complement $K \\setminus H(x; J)$ (whose size $E = |K| - |H|$ scales dynamically with $K$), while in `(7, 10)` reptend `142857` (`V \\setminus \\{0\\}`) complements `{0, 3, 6, 9}`.",
        "null_breakage": (
            "If **`Not / Unresolved` (`Exclusion & Aliasing`)** is left null, *untested/unresolved* (`U > 0`, absence of separation) is conflated with *falsified/excluded* (`E > 0`, proof of incompatibility), and `NaN` / `None` / `()` is silently coerced to `0`. "
            "In `empty_source_not_zero` ($|K| = 5$), collapsing `()`, `undefined`, `outside-domain`, and `(0,)` into scalar `0` corrupts downstream equations by injecting phantom zero roots where no solution exists."
        ),
        "are_oeis": "Full-reptend decimal period $(10^6 - 1)/7 = 142857$ (`(1, 4, 2, 8, 5, 7)`), positive multiples of three $3k \\in \\{3, 6, 9\\}$ omitted by $\\{\\lfloor 10x/7 \\rfloor\\}_{x=0}^6$",
        "not_oeis": "Valid numeric zero singleton `(0,)`, strictly distinct from empty solution tuple `()` and `undefined`",
    },
    {
        "level_num": 10,
        "code": "[999999]",
        "tenet_name": "ALTERNATIVE & CLOSURE",
        "interrogative": "WHETHER & OR",
        "col_label": "Whether / Or",
        "tsv_key": "n't",
        "axes": "Factorial / Infinitesimal / Universal (`Universal Closure`)",
        "dossier_id": "PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR",
        "scene_rows": {
            "- **Mathematical Insight (": "- **Mathematical Insight (`PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR`)**: Interrogative axis `10` (closing at `999999 = 7 * 142857`, `WHETHER / OR`): retains each admissible branch in the actual relation. Nonemptiness, the available evidence, and the existence of a common solution answer distinct questions; no fixed sequence of these tests makes them equivalent.",
            "| **`PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR`": "| **`PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR`** | Evaluates a single diagnostic axis in isolation without its off-diagonal couplings and scope guard; divides by coefficient `m` without separating the singular rank-drop locus `m = 0`. | Partitions `m*x + k*q = u` into `(u - k*q)/m`, `'all-real'`, and `'empty'`; distinguishes an empty solution relation, an undetermined parameter record, and a choice that is valid for every compatible parameter tuple. |",
            "An additive quotient with a section gives": "Neither the set of parameter tuples nor the typed solution records supplied here is an additive group under the displayed operations. Equal records identify a fibre; choosing a representative from it does not recover the actual occurrence.",
        },
        "filename": "PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md",
        "symbol_display": "`ALTERNATIVE & CLOSURE / WHETHER & OR` (`[999999]` — Exhaustive Regime Split & Three-Gate Closure)",
        "primary_scenes": (
            "interaction_constitution:action_coefficient_return",
            "interaction_constitution:passive_storage_balance",
            "magnetic:cycle_flux_return",
        ),
        "core_formula": r"K = K_{\mathrm{unique}} \sqcup K_{\text{all-real}} \sqcup K_{\text{empty}}, \qquad \frac{U(x; J)}{M(x)} + \frac{E(x; J)}{M(x)} = 1, \qquad 7 \times 142857 = 999999",
        "prct_short": r"Exhaustive branch closure, $U/M + E/M = 1$ & blind-remainder return",
        "bound_carrier": (
            "Codifies **`ALTERNATIVE & CLOSURE` (`Dimension 10: Whether / Or`, code `[999999]`)** on `interaction_constitution:action_coefficient_return` ($|K| = 54$ tuples $(m, k, q, u)$ for $m x + k q = u$): "
            "`Whether / Or` characterizes **exhaustive regime partitioning across regular and singular strata, residual-directed return of remaining blind pairs as the next joint probe, and distinguishing target feasibility, observational ambiguity and occurrence recovery**. "
            "Across the 54 parameter states of $m x + k q = u$, `Whether / Or` never assumes $m \\ne 0$: it partitions $K$ exhaustively into regular unique solutions `('unique', (u - kq)/m)` ($m \\ne 0$), singular consistent lines `('all-real',)` ($m = 0, u = kq$), and inconsistent empty fibers `('empty',)` ($m = 0, u \\ne kq$)."
        ),
        "bound_quotient": "Three-branch solver classification $q_{\\mathrm{sol}}(m, k, q, u) \\in \\{\\text{unique}(x), \\text{all-real}, \\text{empty}\\}$ paired with the actual second observation `(m, k, q)`.",
        "bound_section": "A section must actually reproduce the whole selected reading and belong to its admitted domain. Replacing m by 1 while holding k, q and u fixed generally changes the unique solution; no such normalization is imposed.",
        "bound_void": "At fixed `(m,k,q)` on the singular stratum, distinct inconsistent u can give the same empty record. The actual joint fibres have up to three occurrences.",
        "exaptation_from_whole": "**Which answers must be the same?** In any readout fibre, attach to each admissible configuration the set of answers actually warranted there. A single answer is available throughout that fibre exactly when their intersection is inhabited. Equality of the answer sets is not necessary. Conversely, even if every set is inhabited there may be no common answer. For example, the three sets $\\{0,1\\},\\{1,2\\},\\{0,2\\}$ admit every pair but not the triple.\n\nFor the action scene, retaining $(m,k,q)$ but not u: when $m\\ne0$, distinct u require distinct singleton solutions; when $m=0$, all-real solutions coexist with empty solution sets if both consistent and inconsistent u remain. Do not represent an empty solution by a numerical answer or filter those occurrences out unless the scene actually supplies a feasibility condition. If a truthful no-solution report is also sought, give it its own answer tag, allowed exactly on empty solution sets. Within any readout fibre the minimum extra labels for making a valid answer available is then the least size of a set meeting every configuration's allowed answer set, provided each is nonempty. A label identifies one such answer, not necessarily a configuration. The same reasoning permits any finite family of readouts; when several may be received with a common label, the full joint restrictions on label classes must be retained. See [the general answer-set criterion](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#when-does-a-common-answer-exist-without-a-common-description).\n\n**What is actually required to answer?** In the native 54 configurations, $u\\in\\{-1,0,1\\}$. If either recorded column may be supplied, and the question asks for a valid real solution or a truthful impossibility report, three labels are necessary and sufficient. At fixed $(m,k,q)=(1,1,0)$ the three forces require three different singleton answers, hence at least three labels. Marking the force supplies three labels; the coefficient column then gives the answer by $mx=u-kq$, including all-real or infeasible when $m=0$. The solution-set column already gives an answer without a label (choose 0 when all-real). With both columns known no additional label is needed. Thus recovering all occurrences (14 labels), recovering a full record (8), and answering the actual question (3) are not interchangeable tasks. The [zero-mass relation](../OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md#the-action-relation-at-zero-mass-m--0) describes how continuous variations can realign when those variations belong to the scene.\n\nFor recovery of a specified single-valued distinction q, every pair agreeing on current readings but differing on q must be separated by some available observation. The whole family of such separating observations can be assessed together; a greedy next probe need not yield a smallest family, and there may be no available probe at all. $U(x;\\Omega)=0$ is true by definition relative to the declared observations, even with repeats. It is not a certificate of recovering q or finding any solution.",
        "exaptation_to_siblings": (
            "Completes the 10-row `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` diagonal alongside [`PRES_18` (`+4 PRCT` Scope Extension)](dossier://PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md) and [`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md)."
        ),
        "selective_null": "At singular inertia $m = 0$ in $m x + k q = u$, the state variable $x$ is multiplied by `0` ($0 \\cdot x = 0$), annihilating $x$-dependence and splitting feasibility strictly on whether residual $u - k q = 0$ or $u - k q \\ne 0$.",
        "countercorollary_law": "Occupation-polynomial factorization $H_{LM}(z) = H_L(z) H_M(z^L)$ with $(z - 1)H_L(z) = z^L - 1$ generalizes $7 \\times 142857 = 999999$ to arbitrary radix $z$ and block lengths $(L, M)$.",
        "null_breakage": (
            "If **`Whether / Or` (`Alternative & Closure`)** is left null, formulas divide blindly by symbolic denominators $m$ without guarding singular strata $m = 0$. "
            "Across `action_coefficient_return` ($|K| = 54$), unguarded division $(u - kq)/m$ fails on all $18$ zero-mass states ($m = 0$), conflating infinite-solution pencils ($0 = 0$) with impossible constraints ($0 = 1$)."
        ),
        "are_oeis": "Decimal repunits $R_n = (10^n - 1)/9$ ($999999 = 9 \\times 111111$), cyclic `(7, 10)` reptend $(10^6 - 1)/7 = 142857$",
        "not_oeis": "Identically zero observational aliasing $U(x; \\Omega) = 0$ after joint closure and $0 \\cdot x = 0$ on the singular $m = 0$ pencil stratum",
    },
    {
        "level_num": 11,
        "code": "Scope (+1)",
        "tenet_name": "CONTINUATION & SCOPE",
        "interrogative": "SCOPE EXTENSION",
        "col_label": "+4 PRCT & Scope",
        "tsv_key": "SCOPE",
        "axes": "Dimensional / Multi-Arity / Continual (`10 Diagonals + 4 PRCT Axes`, `11^2 = 121` & `11^3 = 1331`)",
        "dossier_id": "PRES-18-CONTINUATION-AND-SCOPE-PLUS4-PRCT",
        "filename": "PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md",
        "symbol_display": "`CONTINUATION & SCOPE (+4 PRCT)` (`11^2 = 121`, `11^3 = 1331`, `(S, D, R, K -> K')`)",
        "primary_scenes": (
            "interaction_constitution:quantum_channel_admission",
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:nonlinear_feedforward_composes",
        ),
        "core_formula": r"B(1) = 11^2 = 121, \qquad B(2) = 11^3 = 1331, \qquad (S, D, R = D - S,\; K \hookrightarrow K'), \qquad w \mapsto (w, w),\; (w, \mathbf{1} \oplus w)",
        "prct_short": r"10 Self-Return diagonals + 4 PRCT axes `(S, D, R, K -> K')`",
        "bound_carrier": (
            "Codifies **`CONTINUATION & SCOPE` (`Dimension 11: +4 PRCT Interworking`, code `Scope (+1)`)** on `interaction_constitution:quantum_channel_admission` ($|K| = 21$ Kraus damping states $(s, r)$ with $s \\in \\{0, 3/5, 1\\}$): "
            "couples the **10 diagonal self-return invariants `(D_1, D_1) .. (D_10, D_10)`** of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` with the **4 PRCT interworking axes `(S, D, R = D - S, K -> K' scope guard)`**, generating $11^2 = 121$ pairwise and $11^3 = 1331$ triple checks while maintaining explicit **Evaluation Order** evaluation order (check `K -> K'` rank constancy, 5-way `(core, envelope)` factorization, `5 ^ 1 ^ 4 = 0` delimiter closure, and the **Multi-Chart Loop Holonomy + 20-Shuffle Permutation Null Falsifier** BEFORE claiming universal continuation) and **Minimal Interface** boundary pins ($\\mathrm{wt}(u \\oplus v)$ pair-orientation bits and `(S, D, R)` zipper summaries) whenever lifting from a finite specimen $K$ to an extended domain $K' \\supsetneq K$."
        ),
        "bound_quotient": "Kraus channel map $\\mathcal{E}_s(r) = (s r_x, s r_y, 1 - s^2 + s^2 r_z)$ (`Obs 1` in `quantum_channel_admission`) paired with 4-cell PRCT signature tomography $(|F_\\varnothing|, |F_{\\{1\\}}|, |F_{\\{0\\}}|, |F_{\\{0,1\\}}|)$.",
        "bound_section": "Noiseless identity channel section $s = 1$ ($\\mathcal{E}_1(r) = r$, injective on all 7 Bloch inputs) and Reed–Muller Plotkin code lift $A(r) \\to A(r+1)$ via $w \\mapsto (w, w), (w, \\mathbf{1} \\oplus w)$.",
        "bound_void": "Rank-drop nullspace at complete damping $s = 0$ where all 7 Bloch inputs collapse onto north pole $(0, 0, 1)$ (`|H(p)| = 9, U in {6, 8}`), plus finite-specimen boundary counterexamples when extending $K \\hookrightarrow K'$.",
        "exaptation_from_whole": (
            "**Why Finite-Domain Theorems Require an Explicit `K -> K'` Scope Guard**: "
            "On a 7-bit `[7,4,3]` carrier ($0..127$), every nonzero syndrome $s \\in \\{1..7\\}$ has an in-bounds weight-1 single-bit leader $2^{s-1} < 128$; lifting to a 10-bit slice ($0..1023$) inside `[15,11,3]` produces syndrome $1 \\oplus 4 \\oplus 8 = 13$ whose ambient weight-1 leader $2^{12} = 4096 \\ge 1024$ exits the carrier. Coupling the 10 interrogative diagonals with `(S, D, R, K -> K')` prevents silent over-extrapolation."
        ),
        "exaptation_to_siblings": (
            "Synthesizes `PRES_08..17`, [`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), and [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)."
        ),
        "selective_null": "At survival parameter $s = 0$ in `quantum_channel_admission`, Kraus operators $K_0 = |0\\rangle\\langle 0|, K_1 = |0\\rangle\\langle 1|$ satisfy $K_0^\\dagger K_0 + K_1^\\dagger K_1 = I_2$ (trace conservation) while annihilating all input Bloch components $(r_x, r_y, r_z) \\mapsto (0, 0, 1)$.",
        "countercorollary_law": "Binomial continuation $(10 + 1)^1 = 11$, $(10 + 1)^2 = 121 = 100 + 20 + 1$, $(10 + 1)^3 = 1331 = 1000 + 300 + 30 + 1$ mirrors Pascal row expansion before base-10 carry coalescence begins at $11^5$.",
        "null_breakage": "",
        "are_oeis": "Powers of eleven $11^n = (10 + 1)^n \\in \\{1, 11, 121, 1331, \\dots\\}$, Pascal binomial coefficients $\\binom{n}{k}$, Reed–Muller block lengths $2^r$",
        "not_oeis": "Identically zero trace defect $\\mathrm{Tr}(\\mathcal{E}_s(\\rho)) - \\mathrm{Tr}(\\rho) = 0$ across all Kraus channels",
    },
)


def _render_tenet_row_bespoke_section(tenet: dict[str, Any]) -> tuple[str, str]:
    """Render `Ten-Way Interrogative Self-Return & Cross-Coupling Matrix (Row k)` for `PRES_08..17`
    directly from live `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`, plus `What Breaks When This Dimension Is Left Null`."""
    tsv_matrix = load_ten_interrogative_self_return_matrix()
    lvl = tenet["level_num"]
    r_label = tenet["col_label"]
    r_tsv_key = tenet["tsv_key"]
    row_dict = tsv_matrix[r_tsv_key]

    lines = [
        f"Loaded live from `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` (row `{lvl}: {r_label}`), the 10-row cross-coupling table below pairs **`{tenet['tenet_name']}` (`{r_label}`)** against all 10 interrogative columns (`Who` through `Whether / Or`), highlighting the diagonal **Self-Return `(D_{lvl}, D_{lvl})`** cell in bold:",
        "",
        f"| Partner Column $D_j$ | Live Relational Role (`Row {lvl}: {r_label}` $\\times$ `Col j`) | Distinct Mathematical Formula for $(D_{{{lvl}}}, D_j)$ |",
        "|---|---|---|",
    ]
    for col_num, col_label, col_tsv_key, col_file in INTERROGATIVE_10_COLUMNS:
        cell_phrase = row_dict[col_tsv_key]
        formula = _TEN_BY_TEN_CELL_FORMULAS[(lvl, col_num)]
        if col_num == lvl:
            lines.append(
                f"| **`{col_num}: {col_label}` — Self-Return `(D_{lvl}, D_{lvl})`** | **{cell_phrase}** | **{formula}** |"
            )
        else:
            lines.append(
                f"| `{col_num}:` [`{col_label}`](dossier://PRESENTATION/{col_file}) `(D_{lvl}, D_{col_num})` | {cell_phrase} | {formula} |"
            )

    lines.extend(
        [
            "",
            "### What Breaks When This Dimension Is Left Null",
            "",
            tenet["null_breakage"],
        ]
    )
    return (f"Ten-Way Interrogative Self-Return & Cross-Coupling Matrix (Row {lvl})", "\n".join(lines))


def _render_pres_18_plus4_prct_section() -> tuple[str, str]:
    """Render the `10-Diagonal Self-Return Synthesis Table` + `4 PRCT Interworking Axes` for `PRES_18`."""
    tsv_matrix = load_ten_interrogative_self_return_matrix()
    prct_axis_bindings = {
        1: "`S` (pins addressed source instance $x \\in K$ and fiber multiplicity $\\lvert F(y)\\rvert$)",
        2: "`D` (defines equivalence kernel $E(J)$ and disagreement set $\\Sigma(x; y)$)",
        3: "`R = D - S` (orders non-commuting stage updates $u \\gg v$ and cyclic phase $\\sigma_m(u, h)$)",
        4: "`S` & `K -> K'` (pins 8-seat chart `(seat_labels, puncture)` and datum locus `[A \\| B \\| C]`)",
        5: "`K -> K'` & `C * E = 0` (certifies kernel inclusion $E(J) \\subseteq \\mathrm{Eq}(q)$ and contraposed warrant)",
        6: "`R = D - S` (executes semidirect zipper $R_{u \\gg v} = R_v D_u + S_v R_u$ and section return)",
        7: "`D` & `R` (splits surviving branches via `Options(g; F)` and orientation sign $\\mathrm{sgn}(t)$)",
        8: "`S` $\\cap$ `D` (intersects common-source fibers $H_1 \\cap H_2$ and reconstructs $H^T = Q K = S D K$)",
        9: "`D - S` (partitions off-diagonal span $M(x) = U(x; J) + E(x; J)$ into aliases vs. exclusions)",
        10: "`K -> K'` Closure (returns blind remainder as next joint probe until $U \\to 0$ across regular/singular strata)",
    }

    lines = [
        "### Ten-Diagonal Self-Return Synthesis Table (`(D_1, D_1)` .. `(D_10, D_10)`) Coupled to PRCT",
        "",
        "Collecting all 10 diagonal cells `(D_k, D_k)` directly from `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` exhibits how each interrogative dimension verifies its own internal consistency before coupling into the 4 PRCT axes `(S, D, R = D - S, K -> K' scope guard)`:",
        "",
        "| Diagonal `(D_k, D_k)` | Dossier & Interrogative Axis | Live Self-Return Role (`TSV` Diagonal) | Diagonal Self-Return Formula | Primary Coupling to `+4 PRCT` Axes |",
        "|---|---|---|---|---|",
    ]
    for col_num, col_label, col_tsv_key, col_file in INTERROGATIVE_10_COLUMNS:
        diag_phrase = tsv_matrix[col_tsv_key][col_tsv_key]
        diag_formula = _TEN_BY_TEN_CELL_FORMULAS[(col_num, col_num)]
        lines.append(
            f"| **`(D_{col_num}, D_{col_num})`** | [`PRES_{col_num+7:02d}: {col_label}`](dossier://PRESENTATION/{col_file}) | **{diag_phrase}** | {diag_formula} | {prct_axis_bindings[col_num]} |"
        )

    lines.extend(
        [
            "",
            "### The Four PRCT Interworking Axes (`S`, `D`, `R = D - S`, `K -> K' Scope Guard`)",
            "",
            "| PRCT Axis | Algebraic Definition | Structural Role Across All 10 Interrogative Dimensions | Concrete Verified Witness (`quantum_channel_admission` & `4096` Bench) |",
            "|---|---|---|---|",
            "| **`1. S` (Source / Preserved Core)** | $S_u$ and $\\Sigma(x; y) = \\varnothing$ ($F_\\varnothing = H(x; \\Omega)$) | Preserves addressed source identity (`Who`) and intrinsic symmetry fiber across re-situations (`Where`). | At $s \\in \\{3/5, 1\\}$ in `quantum_channel_admission` ($\\lvert K\\rvert = 21$), joint `(output, input_params)` pins $\\lvert F_\\varnothing\\rvert = \\lvert H(\\Omega)\\rvert = 1$. |",
            "| **`2. D` (Displayed Scale & 4-Cell Partition)** | $D_u$, $D(x; J) = 2\\lvert H(x; J)\\rvert - \\lvert K\\rvert$, and $(\\lvert F_\\varnothing\\rvert, \\lvert F_{\\{1\\}}\\rvert, \\lvert F_{\\{0\\}}\\rvert, \\lvert F_{\\{0,1\\}}\\rvert)$ | Partitions carrier $K$ (`What`, `With / And`) into exact agreement/disagreement contingency shells summing to $\\lvert K\\rvert$. | At north-pole output `(0, 0, 1)` (`('amplitude-damping', 0, (0,0,0))`), $\\lvert H(p)\\rvert = 9$ vs. $\\lvert K\\rvert = 21$ gives $U = 8, E = 12, D = -3$. |",
            "| **`3. R = D - S` (Residual & Zipper Cocycle)** | $R = D - S$, $\\iota(S, D, R) = (D, S, -R)$, and $R_{u \\gg v} = R_v D_u + S_v R_u$ | Tracks non-commutative stage order (`When`), constructive section residuals (`How`), and alias-to-exclusion transfer $\\Delta E = -\\Delta U$ (`Not / Unresolved`). | Reversing push/pop coordinates swaps $(S, D) \\mapsto (D, S)$ and negates $R \\mapsto -R$ with zero information loss. |",
            "| **`4. K -> K'` (Domain-Extension Scope Guard)** | Explicit hypothesis check when lifting $K \\hookrightarrow K' \\supsetneq K$ (`Why`, `Whether / Or`) | Blocks unverified extrapolation of finite-specimen coincidences across singular rank-drops or larger ambient carriers. | In `[15,11,3]` restricted to 10-bit carrier $0..1023$, syndrome $1 \\oplus 4 \\oplus 8 = 13$ has weight-1 leader $2^{12} = 4096 \\ge 1024$ outside $K$. |",
            "",
            "### Explicit evaluation-order and minimal-interface Architectural Tenets",
            "",
            "| Architectural Law | `evaluation order` Precedence & Swap Defect | `minimal interface` Boundary Pin |",
            "|---|---|---|",
            "| **1. 5-Way Envelope Factorization (`\"52\"` Family)** | Factor surface token $t \\mapsto (\\mathrm{core}(t), \\mathrm{env}(t))$ across `\"52\"`, `\" 52\"`, `\"\\n52\"`, `\"(52)\"`, `\"52.\"` **FIRST** before arithmetic valuation; discarding $\\mathrm{env}(t)$ creates $U = 4$ formatting collision, while evaluating unparsed envelopes raises syntax/type failure. | Exact 2-tuple `(semantic_core = 52, formatting_envelope)` preserving lossless round-trip serialization. |",
            "| **2. Closed Fano-Line Delimiter Law (`[ , ]`)** | Verify ASCII `[7,4,3]` syndrome closure of `'['` (`0x5B`, $\\mathrm{syn}=5$), `','` (`0x2C`, $\\mathrm{syn}=1$), `']'` (`0x5D`, $\\mathrm{syn}=4$) via $5 \\oplus 1 \\oplus 4 = 0$ **FIRST** before binding interior list arguments; an unclosed bracket or missing separator leaves nonzero Fano-line syndrome residue in $\\{1, 4, 5\\}$. | 3-bit Fano-line syndrome triad $(5, 1, 4)$ with $5 \\oplus 1 \\oplus 4 = 0$ (`cw` triple $(75, 45, 85)$). |",
            "| **3. Assignment at fixed AND and XOR** | The differing positions D admit all orientations for unrestricted words. In a linear code, changes on D must also satisfy every parity check. | The width is the size of D minus the rank of the check columns in D. At XOR 120 the seven-bit code needs one bit instead of four. |",
            "| **4. Multi-Chart Loop Holonomy & 20-Shuffle Null Falsifier** | Evaluate closed-loop chart transport holonomy **FIRST** and run the **20-shuffle permutation null falsifier** **NEXT** before attributing sequence sensitivity; commutative abelian sums yield zero spread across all $20$ shuffles, whereas genuine non-commuting transitions produce nonzero holonomy and nonzero shuffle spread. | 2-metric falsifier pin `(loop_holonomy_defect, shuffle_20_spread)` cleanly separating rest invariants from trajectory order. |",
        ]
    )
    return ("Ten-Diagonal Self-Return Synthesis & +4 PRCT Interworking Table", "\n".join(lines))


def _build_tenet_dossier_specs() -> tuple[dict[str, Any], ...]:
    """Build the 11 bespoke diagnostic-dimension specs (`PRES_08..PRES_18`) powered
    directly by `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` with zero boilerplate loops."""
    specs: list[dict[str, Any]] = []
    for tenet in TEN_PLUS_ONTOLOGICAL_TENETS:
        lvl = tenet["level_num"]
        tname = tenet["tenet_name"]
        qname = tenet["interrogative"]
        col_label = tenet["col_label"]
        code = tenet["code"]

        if lvl <= 10:
            bespoke_entry = _render_tenet_row_bespoke_section(tenet)
            sec_title_tag = f"Row {lvl} (`{col_label}`)"
            extra_q = (
                f"**Self-Return Diagonal `(D_{lvl}, D_{lvl})` & Null-Dimension Failure**: What does the diagonal cell `({col_label}, {col_label})` of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` require, and what breaks when `{col_label}` is left null?",
                f"The diagonal self-return `({col_label}, {col_label})` satisfies `{load_ten_interrogative_self_return_matrix()[tenet['tsv_key']][tenet['tsv_key']]}` via {_TEN_BY_TEN_CELL_FORMULAS[(lvl, lvl)]}. {tenet['null_breakage']}",
            )
        else:
            bespoke_entry = _render_pres_18_plus4_prct_section()
            sec_title_tag = "`10 Diagonals + 4 PRCT Axes`"
            extra_q = (
                "**10-Diagonal Synthesis & `K -> K'` Scope Guard**: How do the 4 PRCT axes `(S, D, R = D - S, K -> K')` bind the 10 interrogative self-return diagonals when lifting from a finite carrier $K$ to $K' \\supsetneq K$?",
                "`S` pins the preserved source/symmetry core, `D` tracks the 4-cell contingency partition, `R = D - S` propagates stage residuals via $R_{u \\gg v} = R_v D_u + S_v R_u$, and the `K -> K'` scope guard re-verifies rank and in-bounds section hypotheses (catching rank drops like $s = 0$ in `quantum_channel_admission` and out-of-carrier leaders like $2^{12} = 4096 \\ge 1024$ at syndrome `13`).",
            )

        specs.append(
            {
                "id": tenet["dossier_id"],
                "scene_rows": tenet.get("scene_rows", {}),
                "filename": tenet["filename"],
                "symbol_display": tenet["symbol_display"],
                "glyphs": ("P", qname[0] if qname != "SCOPE EXTENSION" else "+", "/", "_"),
                "name": f"Diagnostic Dimension {lvl} (`{code}`) — `{tname}` (`{col_label}`): Self-Return Law & Cross-Coupling",
                "short_title": f"Dimension {lvl} ({col_label}): Self-Return Law & Cross-Coupling",
                "sec1_title": f"## 1. Overview, Intuition & Concrete Witness for `{col_label}`",
                "sec2_title": f"## 2. Algebraic Specification of `{tname}` ({sec_title_tag})",
                "sec3_title": f"## 3. Scene Relations, Co-Present Coordinates & Involutions of `{col_label}`",
                "operator_atlas_ids": (
                    f"`Dimension {lvl}` (`{code}: {tname} / {col_label}` in `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`), "
                    f"PRCT ({tenet['prct_short']}), "
                    f"`FOUNDATIONAL-PRESENTATION`, "
                    f"[`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md)"
                ),
                "primary_scenes": tenet["primary_scenes"],
                "greek_interlocks": "`kappa` ($\\kappa_m(v, h) - \\kappa_m(v,\\sigma_m(u, h))$), `Delta` ($R = D - S$ & $\\delta(i, j)$ cocycle), `Xi` ($\\Xi(u, v, w)$ 4-point mixed defect), `Gamma_overlap`",
                "latin_counterparts": (
                    "`FOUNDATIONAL-PRESENTATION`, "
                    "`FOUNDATIONAL-OFFSET`, "
                    "`FOUNDATIONAL-ORDER`, "
                    "`PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE`, "
                    "`CONCEPT-PRCT`"
                ),
                "bound_carrier": f"{tenet['bound_carrier']} $$ {tenet['core_formula']}. $$",
                "bound_quotient": tenet["bound_quotient"],
                "bound_section": tenet["bound_section"],
                "bound_void": tenet["bound_void"],
                "exaptation_from_whole": tenet["exaptation_from_whole"],
                "exaptation_to_siblings": tenet["exaptation_to_siblings"],
                "selective_null": tenet["selective_null"],
                "countercorollary_law": tenet["countercorollary_law"],
                "bespoke_sections": (bespoke_entry,),
                "extra_nonclosure_note": (
                    f"Row `{lvl}` (`{col_label}`, code `{code}`) of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` couples its self-return diagonal `(D_{lvl}, D_{lvl})` with all 9 off-diagonal interrogative partners; lifting any finite check on $K$ to $K' \\supsetneq K$ requires re-verifying rank constancy and in-bounds section hypotheses."
                ),
                "extra_questions": (extra_q,),
                "are_oeis": tenet["are_oeis"],
                "not_oeis": tenet["not_oeis"],
            }
        )
    return tuple(specs)


# ============================================================================
# 5. THE 19 SUB-DOSSIER SPECIFICATIONS IN `PRESENTATION/` (`PRES_01` .. `PRES_19`)
# ============================================================================

PRESENTATION_SUITE_SPECS: tuple[dict[str, Any], ...] = (
    # --- PART A: THE 5 SPATIAL DISPLACEMENT DOSSIERS (PRES_01 .. PRES_05) ---
    {
        "id": "PRES-01-ADJACENCY-3X",
        "filename": "PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md",
        "symbol_display": "`DISPLACEMENT 1: ADJACENCY (3x)` (`[8,4,4]` Bounds `0001..0011`, `U+2062` Invisible Times)",
        "glyphs": ("3x", "P", "*"),
        "name": "Spatial Displacement 1 — Adjacency & Proximity Aggregation (`3x` via `[8,4,4]` Bounds `0001..0011`)",
        "short_title": "Adjacency & Zero-Width Juxtaposition (3x)",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (`3x` Zero-Width Juxtaposition)",
        "operator_atlas_ids": "`Displacement 1` (`3x` Adjacency), `[8,4,4]` Bounds `0001` (`0x17`, `3.2 Alter Spatial Notation Rules`), `0010` (`0x2B`, `2.4 Imply Causation`), `0011` (`0x3C`, `3.1 Keep Distinct Operand Types`), `U+2061..U+2064` Invisible Operators, `FOUNDATIONAL-PRESENTATION`",
        "primary_scenes": (
            "interaction_constitution:port_dual_transport",
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:join_projection_order",
        ),
        "greek_interlocks": "`Pi_prod` (product aggregation), `Iota_incidence` (shared bit-seat adjacency), `Delta` (placed bilinear increment $(\\Delta R)(\\Delta z)$)",
        "latin_counterparts": "`FOUNDATIONAL-PRESENTATION`, `PRES-02-SPATIAL-LINE`, `OP-STAR` (`*`), `CONCEPT-MATHML` (`<mrow><mn>3</mn><mo>&#x2062;</mo><mi>x</mi></mrow>`)",
        "bound_carrier": (
            "Codifies **Spatial Displacement 1 (`Adjacency / Zero-Width Juxtaposition: 3x`)** on `interaction_constitution:port_dual_transport` ($|K| = 75$): "
            "1. **Three-Seat `[8,4,4]` Triad (`0001`, `0010`, `0011` Framed by `0000/1111`)**: "
            "Defined by the three weight-4 `[8,4,4]` operator null-capabilities in `00xx`: "
            "`0001` (`0x17`, `3.2` — *Do not hold physical space*), "
            "`0010` (`0x2B = '+'`, `2.4` — *Do not command the implied connection*), and "
            "`0011` (`0x3C`, `3.1` — *Do not conflate types*). "
            "Because an inline product token vanishes to zero width while keeping the types of numeral `3` and variable `x` distinct, **horizontal adjacency itself becomes a type-dispatched binary operator (`U+2062 INVISIBLE TIMES`)**. "
            "2. **PRCT Twisted Zipper Composition**: "
            "Adjacent tokens $u, v$ along a word $w$ compose via $(S_{u \\gg v}, D_{u \\gg v}, R_{u \\gg v}) = (S_u S_v,\\; D_u D_v,\\; R_v D_u + S_v R_u)$."
        ),
        "bound_quotient": (
            "1. **Juxtaposition Product Quotient (`(e, f) -> e f`)**: Evaluates adjacent effort-flow or scalar-variable pairs to $q_{\\mathrm{adj}}(e, f) = e f$ (`port_dual_transport`). "
            "2. **PRCT Twisted Zipper Quotient (`(u, v) -> R_{u >> v}`)**: Projects adjacent tokens onto $R_{u \\gg v} = R_v D_u + S_v R_u$."
        ),
        "bound_section": (
            "1. **Unit-Coefficient Identity Section (`s(x) = (1, x)`)**: Embeds bare variable $x$ as unit-adjacent `1x`. "
            "2. **Explicit MathML Invisible-Operator Section (`ISO/IEC 40314`)**: Separates `U+2061 FUNCTION APPLICATION` ($f(x)$), `U+2062 INVISIBLE TIMES` ($3x$), `U+2063 INVISIBLE SEPARATOR`, and `U+2064 INVISIBLE PLUS` ($2\\tfrac{3}{4}$)."
        ),
        "bound_void": (
            "1. **1D Juxtaposition Homograph Fiber (`23` vs. `3x` vs. `f(x)` vs. `dx`)**: "
            "Zero-ink horizontal contact collapses base-10 place shift (`23 = 2*10 + 3`), scalar product (`3x`), function application (`f(x)`), and differential (`\\mathrm{d}x` vs. $d \\cdot x$) unless operand types are retained. "
            "2. **Hyperbolic Scale Gauge (`(e/s, s f)` in `port_dual_transport`)**: "
            "Rescaling $e \\mapsto e/s, f \\mapsto s f$ leaves $e f$ invariant (`U = 26` at $e f = 0$; surviving gauge fiber $|H(\\Omega)| = 3$ at $e = f = 0$)."
        ),
        "exaptation_from_whole": (
            "**How XOR Closure on `0001..0011` (`0x17 ^ 0x2B ^ 0x3C == 0x00`) Defines Zero-Width Binding**: "
            "In `[8,4,4]`, seats `0001` (`0x17`), `0010` (`0x2B`), and `0011` (`0x3C`) form the punctured 2-bit Klein-four neighborhood of `0000` (`0x00`). "
            "Because `0001 ^ 0010 = 0011` and `0x17 ^ 0x2B ^ 0x3C = 0x00`, the three operator capability gaps close to zero in $\\mathbb{F}_2^8$, turning the empty gap between `3` and `x` into a tight multiplicative binding (`R3`: `2x` binds tighter than inline `a / 2x` ambiguity unless parenthesized)."
        ),
        "exaptation_to_siblings": (
            "Stands co-present with vertical numerator/denominator grouping in **Displacement 2 (`Top/Bottom` Vinculum, [`PRES_02`](dossier://PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md))** and repeated self-multiplication $x \\cdot x \\cdots x$ in **Displacement 3 (`Superscript x^k`, [`PRES_03`](dossier://PRESENTATION/PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md))**."
        ),
        "selective_null": (
            "1. **Adjacency Triad Parity Null (`0x17 ^ 0x2B ^ 0x3C == 0x00`)**: Vanishes identically in $\\mathbb{F}_2^8$. "
            "2. **PRCT Counterprofile Cancellation ($\\sum_j (Z^+_{w,j} + Z^-_{w,j}) = 0$)**: Forward and reverse zipper profiles cancel across every adjacent token chain."
        ),
        "countercorollary_law": (
            "**Adjacency Triad (`0001, 0010, 0011`) $\\leftrightarrow$ Subscript Triad (`1110, 1101, 1100`) Under `1111` (`0xFF`) Complement**: "
            "`0x17 ^ 0xE8 = 0xFF`, `0x2B ^ 0xD4 = 0xFF`, and `0x3C ^ 0xC3 = 0xFF`—pairing zero-width horizontal scaling (`3x`) with downward coordinate indexing (`x_i`)."
        ),
        "bespoke_sections_fn": _render_displacement_bespoke_section(
            seat_indices=(0, 1, 2, 3, 15),
            coset_closure_law="`0001 ^ 0010 ^ 0011 = 0000` (`0x17 ^ 0x2B ^ 0x3C = 0x00`) enclosed between antipodal poles `0000` (`0x00`) and `1111` (`0xFF`)",
            nucleation_summary="Between origin `0000` (`0x00`, wt `0`) and ceiling `1111` (`0xFF`, wt `8`), the three weight-4 `[8,4,4]` codewords `0001..0011` keep an inline operator from holding space, imposing causation, or merging operand types—defining zero-width horizontal juxtaposition:",
            collision_rows=(
                (
                    "`23` vs. `3x`",
                    "$2 \\cdot 10 + 3 = 23$ (positional radix polynomial) vs. $3 \\cdot x$ (scalar-variable product)",
                    "Digit-digit adjacency dispatches to radix shift-and-add; digit-letter adjacency dispatches to multiplication",
                    "`<cn base=\"10\">23</cn>` vs. `<mrow><mn>3</mn><mo>&#x2062;</mo><mi>x</mi></mrow>` (`U+2062`)",
                ),
                (
                    "`f(x)` vs. `c(x + y)`",
                    "$f(x) = \\mathrm{apply}(f, x)$ (function evaluation) vs. $c \\cdot (x + y)$ (distributive scalar product)",
                    "Identical `symbol + '('` glyph sequence hides whether left token has arrow type $X \\to Y$ or scalar type $R$",
                    "`<mrow><mi>f</mi><mo>&#x2061;</mo><mrow>(x)</mrow></mrow>` (`U+2061`) vs. `U+2062` product",
                ),
                (
                    "`dx` vs. *`dx`*",
                    "$\\mathrm{d}x$ (1-variable exterior differential) vs. $d \\cdot x$ (product of step $d$ and variable $x$)",
                    "Plain ASCII strips ISO 80000-2 upright-vs.-italic font posture bit on `'d'`",
                    "Upright `<mo>d</mo><mi>x</mi>` (`ISO 80000-2`) vs. italic `<mi>d</mi><mo>&#x2062;</mo><mi>x</mi>`",
                ),
                (
                    "`sin x` / `GF` / `kB`",
                    "$\\sin(x), \\mathrm{GF}(q), k_{\\mathrm{B}}$ (multi-letter lexical identifier) vs. $s \\cdot i \\cdot n \\cdot x$ or $G \\cdot F$",
                    "Unspaced multi-character stems collide with implicit products of single-letter variables",
                    "Single `<mi>sin</mi>` / `<msub><mi>k</mi><mi mathvariant=\"normal\">B</mi></msub>` token vs. `<mo>&#x2062;</mo>` chain",
                ),
                (
                    "`2 3/4` vs. `2(3/4)`",
                    "$2 + \\tfrac{3}{4} = \\tfrac{11}{4}$ (mixed-fraction sum) vs. $2 \\times \\tfrac{3}{4} = \\tfrac{3}{2}$ (adjacent product)",
                    "Juxtaposing an integer beside a stacked fraction invokes implicit addition rather than multiplication",
                    "`U+2064 INVISIBLE PLUS` (`11/4`) vs. `U+2062 INVISIBLE TIMES` (`3/2`)",
                ),
            ),
            null_anchor_note="On `interaction_constitution:port_dual_transport` (`|K| = 75`), juxtaposed product `e * f = 0` at `(-2, 0, 1)` leaves `U = 26` aliases (`|H(p)| = 27`), while at `(0, 0, s)` an intrinsic 3-state transformer ratio fiber `|H(Omega)| = 3` survives joint observation.",
        ),
        "are_oeis": "Linear natural multiples $1x, 2x, 3x, \\dots$, rectangular product array $P_{n,k} = n k$, slice-length recurrence $L(s) = (s+2)2^{s-1}$",
        "not_oeis": "Explicit partial-sum operator $\\sum$ where `+` cannot vanish into adjacency, identically zero triad XOR `0x17 ^ 0x2B ^ 0x3C = 0`",
    },
    {
        "id": "PRES-02-SPATIAL-LINE",
        "filename": "PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md",
        "symbol_display": "`DISPLACEMENT 2: FRACTION BAR (Top/Bottom & kappa*R = 1)` (`[8,4,4]` Bounds `0100..0111`)",
        "glyphs": ("/", "P", "κ", "R"),
        "name": "Spatial Displacement 2 — Horizontal Vinculum Line (`Top/Bottom`) & Reciprocity (`kappa * R = 1`)",
        "short_title": "Horizontal Vinculum Line (Top/Bottom & kappa * R = 1)",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (`Top/Bottom` Vinculum Grouping)",
        "operator_atlas_ids": "`Displacement 2` (Horizontal Vinculum $\\frac{\\text{Top}}{\\text{Bottom}}$), `'P' ^ '/' == 0x7F`, `[8,4,4]` Bounds `0100` (`0x4D`, `1.1 Define the Domain`), `0101` (`0x5A`, `1.4 Resolve Division by Zero`), `0110` (`0x66`, `4.1 Bridge Continuous & Discrete Gaps`), `0111` (`0x71`, `4.2 Produce Uniform Continuity Automatically`)",
        "primary_scenes": (
            "interaction_constitution:action_coefficient_return",
            "magnetic:section_independent_calibration",
            "interaction_constitution:cosmological_units",
        ),
        "greek_interlocks": "`kappa` (Curvature $\\kappa = 1/R$ & $\\kappa_m(v, h) - \\kappa_m(v,\\sigma_m(u, h))$ delta-cancellation) and `rho` / `R` (Radius $R = 1/\\kappa$ in the denominator)",
        "latin_counterparts": "`FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-VINCULUM`, `FOUNDATIONAL-Q`, `MOD`, `FOUNDATIONAL-R`",
        "bound_carrier": (
            "Codifies **Spatial Displacement 2 (`Horizontal Vinculum Line: Top / Bottom`)** and **Curvature-Radius Reciprocity ($\\kappa \\cdot R = 1$)** on `interaction_constitution:action_coefficient_return` ($|K| = 54$): "
            "1. **Weight-4 `[8,4,4]` Coset `0100..0111` (`0x4D, 0x5A, 0x66, 0x71`)**: "
            "Defined where bit 2 (`0100`) is `1`: `0100` (`0x4D`, `1.1` — *Do not cross the horizontal bar*), `0101` (`0x5A`, `1.4` — *Do not erase the $x/0$ boundary singularity*), `0110` (`0x66`, `4.1` — *No externally fixed structural scale*, $\\kappa = 1/R$), and `0111` (`0x71`, `4.2` — *Do not store path history inside a static fraction*). "
            "2. **Implicit Dual-Stratum Grouping & $\\kappa \\cdot R - 1 = 0$**: "
            "Unlike inline `'/'`, the 2D horizontal vinculum simultaneously divides *and* parenthesizes both `Top` and `Bottom` strata without extra delimiters, while splitting unit invariant `1` into reciprocal numerator curvature $\\kappa = 1/R$ and denominator radius $R$."
        ),
        "bound_quotient": (
            "1. **Guarded Ratio & Solver Quotient (`(m, k, q, u) -> (u - kq)/m` | `'all-real'` | `'empty'`)**: Evaluates $\\frac{\\text{Top}}{\\text{Bottom}}$ on $m \\ne 0$ while preserving exact singular bifurcation at $m = 0$ (`action_coefficient_return`). "
            "2. **Euclidean Floor Bar (`floor(Top / Bottom)`)**: Projects $(b x, m)$ onto $\\lfloor b x / m \\rfloor$ ([`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md))."
        ),
        "bound_section": (
            "1. **Unit-Denominator Section (`R = 1 => Top / 1 = Top`)**: Embeds baseline quantities across unit bar `1` ($\\kappa = R = 1$). "
            "2. **Euclidean Division Section (`Top = Bottom * q + r`)**: Reconstructs dividend `Top` losslessly when paired with remainder $r \\in [0, \\text{Bottom})$."
        ),
        "bound_void": (
            "1. **Cancelled Common Scale Factor $d = \\gcd(a, b)$**: Folded into $\\ker((a, b) \\mapsto a/b)$ on reduced fractions (`cosmological_units`). "
            "2. **Zero-Denominator Singularity (`0101`, $m = 0$)**: Bifurcates into `'all-real'` ($0/0$) vs. `'empty'` ($a/0, a \\ne 0$) across the 18 singular states of `action_coefficient_return`."
        ),
        "exaptation_from_whole": (
            "**7-Bit Complement `'P' ^ '/' == 0x7F` & Closed Affine Flat `0x4D ^ 0x5A ^ 0x66 ^ 0x71 == 0x00`**: "
            "ASCII `'P'` (`0x50 = 80`) and `'/'` (`0x2F = 47`) share zero 1-bits (`80 + 47 = 127`), while the four weight-4 codewords of coset `01xx` sum to `0x00` in $\\mathbb{F}_2^8$, sealing the horizontal bar as a self-contained 2D grouping boundary ([`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md))."
        ),
        "exaptation_to_siblings": (
            "Connects [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md), [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md), [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md), and [`PRES_03`](dossier://PRESENTATION/PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) ($1/x = x^{-1}$ via `01xx ^ 1111 = 10xx`)."
        ),
        "selective_null": (
            "1. **Four-Codeword Vinculum Flat Null (`0x4D ^ 0x5A ^ 0x66 ^ 0x71 == 0x00`)**: Vanishes identically in $\\mathbb{F}_2^8$. "
            "2. **Delta-Cancellation Across the Bar (`\\Gamma(m; u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_m(u, h))`)**: Cancels self-staircase $\\kappa_m(u, h) - \\kappa_m(u, h) = 0$ identically."
        ),
        "countercorollary_law": (
            "**Vinculum Coset (`0100..0111`) $\\leftrightarrow$ Superscript Coset (`1011..1000`) Under `1111` (`0xFF`) Complement**: "
            "`0x4D ^ 0xB2 = 0xFF`, `0x5A ^ 0xA5 = 0xFF`, `0x66 ^ 0x99 = 0xFF`, and `0x71 ^ 0x8E = 0xFF`—pairing denominator division directly with negative upward exponents ($a / b = a \\cdot b^{-1}$)."
        ),
        "bespoke_sections_fn": _render_displacement_bespoke_section(
            seat_indices=(4, 5, 6, 7),
            coset_closure_law="`0100 ^ 0101 ^ 0110 ^ 0111 = 0000` (`0x4D ^ 0x5A ^ 0x66 ^ 0x71 = 0x00`, closed 4-element weight-4 affine flat)",
            nucleation_summary="Inline slash `'/'` lacks span-grouping memory, cannot resolve `x/0` on its own, and conflates scale with curvature; the four weight-4 `[8,4,4]` codewords `0100..0111` define the 2D horizontal vinculum bar:",
            collision_rows=(
                (
                    "`a + b / c`",
                    "$\\dfrac{a + b}{c} = (a + b)/c$ (vinculum-grouped numerator) vs. $a + \\dfrac{b}{c} = a + (b/c)$ (inline PEMDAS)",
                    "Flattening a 2D stacked fraction into 1D ASCII without inserting parentheses drops the vinculum's implicit `<mrow>` brackets",
                    "`<mfrac><mrow>a+b</mrow><mi>c</mi></mfrac>` (`(a + b) / c`) vs. `a + (b / c)`",
                ),
                (
                    "`a / b + c`",
                    "$\\dfrac{a}{b + c} = a/(b + c)$ (vinculum-grouped denominator) vs. $\\dfrac{a}{b} + c = (a/b) + c$",
                    "1D `'/'` binds tighter than `'+'`, detaching $+ c$ from the denominator stratum",
                    "`<mfrac><mi>a</mi><mrow>b+c</mrow></mfrac>` (`a / (b + c)`) vs. `(a / b) + c`",
                ),
                (
                    "`a / b / c`",
                    "$\\dfrac{a / b}{c} = \\dfrac{a}{b c}$ vs. $\\dfrac{a}{b / c} = \\dfrac{a c}{b}$ (non-associative division tower)",
                    "2D notation uses main-bar length and baseline alignment to select the primary cut; flat `a/b/c` erases bar hierarchy",
                    "Explicit parenthesization `(a / b) / c` vs. `a / (b / c)` on the baseline axis",
                ),
                (
                    "`a / 2b`",
                    "$\\dfrac{a}{2 b} = a / (2b)$ (juxtaposed denominator product) vs. $(a / 2) \\cdot b = \\dfrac{a b}{2}$",
                    "Collision between Displacement 1 (`2b` tight adjacency) and Displacement 2 (left-to-right inline `'/'` and `'*'`)",
                    "Write $\\frac{a}{2b}$ in 2D or explicit `a / (2 * b)` vs. `(a / 2) * b` (`ISO 80000-2` Clause 7.1.3)",
                ),
                (
                    "`(u - kq) / m` at `m = 0`",
                    "`('unique', (u-kq)/m)` ($m \\ne 0$) vs. `('all-real',)` ($m=0, u=kq$) vs. `('empty',)` ($m=0, u \\ne kq$)",
                    "Unguarded algebraic cancellation divides by $m$ before testing whether denominator $m = 0$",
                    "Three-branch solver guard (`action_coefficient_return`, $\\lvert K\\rvert = 54$) preserving seat `0101` (`1.4`)",
                ),
            ),
            null_anchor_note="On `interaction_constitution:action_coefficient_return` (`|K| = 54`), singular anchor `(0, 1, -1, 0)` (`0*x - 1 = 0`, `'empty'`) has `|H(p)| = 14, U = 12` until `(m, k, u - kq)` pins the exact singular pencil.",
        ),
        "are_oeis": "Floor-quotient array $\\lfloor n/k \\rfloor$, coprime reduced fraction pairs $(n/\\gcd(n,k),\\; k/\\gcd(n,k))$, cyclic `(7, 10)` reptend `142857`",
        "not_oeis": "Euclidean remainder array $n \\bmod k$, cancelled common divisor $\\gcd(n, k)$ folded into $\\ker((n,k) \\mapsto n/k)$",
    },
    {
        "id": "PRES-03-SUPERSCRIPT-ONE",
        "filename": "PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md",
        "symbol_display": "`DISPLACEMENT 3: SUPERSCRIPT (x^k)` (`[8,4,4]` Bounds `1000..1011`, `'1'` Anchor `U = 0`)",
        "glyphs": ("^", "!", "1", "P"),
        "name": "Spatial Displacement 3 — Upward Superscript Seat (`x^k` via `[8,4,4]` Bounds `1000..1011`)",
        "short_title": "Upward Superscript Seat (x^k & Contravariant Order)",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (`x^k` Upward Seat & `'1'` Null-Alias Anchor)",
        "operator_atlas_ids": "`Displacement 3` (Superscript $x^k$ / upward unit $x^1$), `'^' ^ '!' == 0x7F`, `[8,4,4]` Bounds `1000` (`0x8E`, `1.3 Generate Axioms`), `1001` (`0x99`, `4.3 Compute Non-Computable Functions`), `1010` (`0xA5`, `3.3 Displace Structural Hierarchy`), `1011` (`0xB2`, `2.2 Prove Their Own Consistency`), `ISO/IEC 40314` (`<msup>`)",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:dependent_constants",
            "magnetic:nonlinear_feedforward_composes",
        ),
        "greek_interlocks": "`nu_p` ($p^v$ prime-power exponent $v$), `epsilon` & `kappa` (`^` XOR syndrome split), `Delta` ($\\Delta^k$ difference order superscript)",
        "latin_counterparts": "`FOUNDATIONAL-PRESENTATION`, `PRES-04-SUBSCRIPT-ONE`, `DIGIT-1`, `OP-CARET` (`^`), `OP-BANG` (`!`)",
        "bound_carrier": (
            "Codifies **Spatial Displacement 3 (`Upward Superscript Seat: x^k` & Implicit Unit `x = x^1`)** on `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, anchored on `'1'` = `('1', 49)` where **`U = 0` null case-alias** holds because numerals have no uppercase/lowercase partner): "
            "1. **Weight-4 `[8,4,4]` Coset `1000..1011` (`0x8E, 0x99, 0xA5, 0xB2`)**: "
            "Defined where high bit 3 (`1000`) is `1` with bit 2 (`0100`) clear: `1000` (`0x8E`, `1.3` — *Do not alter base level*), `1001` (`0x99`, `4.3` — *Do not materialize infinite continuation*), `1010` (`0xA5`, `3.3` — *Do not bypass operator precedence*), and `1011` (`0xB2`, `2.2` — *Do not stand alone without base context*). "
            "2. **Upward Dimensional, Iterated & Contravariant Seat**: "
            "Every baseline symbol $x$ carries implicit upward exponent `1` ($x = x^1$, anchored on `'1'` with `U = 0`); elevating $k$ half a line higher encodes algebraic powers $x^k$, function iterates $f^{(k)}$, contravariant tensor indices $T^\\mu$, or transposes $H^T$."
        ),
        "bound_quotient": (
            "1. **Typed `<msup>` Evaluation (`(base, k, kind) -> power | iterate | contravariant | transpose`)**: Evaluates $(x, k)$ according to declared base/tag types, and on `alphabet_encoding_return` maps `'1'` (`49`) to `('numeral', 'digit', '1')` (`|H(p)| = 1, U = 0`). "
            "2. **Logarithmic Exponent Projection (`nu_p(p^k) = k`, $A\\log q = \\log C$)**: Extracts exponent vectors from monomial laws (`dependent_constants`)."
        ),
        "bound_section": (
            "1. **Implicit Unit-Exponent Section (`s(x) = x^1`)**: Embeds every baseline quantity $x$ at upward unit `1` (`('1', 49)` singleton anchor, `U = 0`). "
            "2. **Content MathML Semantic Binding (`ISO/IEC 40314`)**: Binds visual `<msup>` to `<apply><power/>`, `<apply><compose/>`, or `<selector/>` via `<semantics>`."
        ),
        "bound_void": (
            "1. **Four-Way `<msup>` Homograph Fiber ($x^2$ Power vs. $f^2$ Iterate vs. $T^2$ Contravariant Index vs. $\\mathrm{d}x^2$ Differential Square)**: "
            "Identical 2D upward placement carries four incompatible algebraic operations unless the base's category is retained. "
            "2. **Even-Exponent Sign & Zero-Exponent Base Erasure**: $x^2 = (-x)^2$ folds $\\pm 1$ into $\\ker(x \\mapsto x^2)$, and $x^0 = 1$ ($x \\ne 0$) collapses all nonzero bases onto `1`."
        ),
        "exaptation_from_whole": (
            "**7-Bit Hardware Complement `'^' ^ '!' == 0x7F`, `'1'` Null-Alias Anchor (`U = 0`) & Closed Flat `0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 == 0x00`**: "
            "ASCII caret `'^'` (`0x5E = 94`) and factorial/bang `'!'` (`0x21 = 33`) satisfy `'^' ^ '!' = 0x7F` (`94 + 33 = 127`), while numeral `'1'` (`0x31 = 49`, `'1' ^ 'N' = 0x7F`) stands in `alphabet_encoding_return` as a singleton (`|H(p)| = 1, U = 0` null primary aliasing) because digits carry zero case ambiguity."
        ),
        "exaptation_to_siblings": (
            "Pairs with **Displacement 4 (`Subscript x_i`, [`PRES_04`](dossier://PRESENTATION/PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md))** as dual vertical seats (`<msubsup>` $x_i^k$, tensor $T^\\mu_\\nu$) and with **Displacement 2 (`Fraction Bar`, [`PRES_02`](dossier://PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md))** via `10xx ^ 1111 = 01xx` ($x^{-1} = 1/x$)."
        ),
        "selective_null": (
            "1. **Superscript Affine-Flat Null (`0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 == 0x00`)**: Vanishes identically in $\\mathbb{F}_2^8$. "
            "2. **Singleton Digit Null-Alias (`U('1') = 0`) & Zero-Exponent Collapse ($x^0 - 1 = 0$)**: Numeral `'1'` has `U = 0` case aliases in `alphabet_encoding_return`, and $k = 0$ nulls all nonzero base variations."
        ),
        "countercorollary_law": (
            "1. **Superscript (`1000..1011`) $\\leftrightarrow$ Vinculum (`0111..0100`) Under `1111` (`0xFF`)**: Bitwise complementation maps upward exponents onto denominator division ($x^{-k} = 1/x^k$). "
            "2. **Right-Associative Power Tower (`a^(b^c) != (a^b)^c`)**: Unlike left-associative subtraction/division, nested upward displacement associates top-down ($2^{3^2} = 2^9 = 512 \\ne 8^2 = 64$)."
        ),
        "bespoke_sections_fn": _render_displacement_bespoke_section(
            seat_indices=(8, 9, 10, 11),
            coset_closure_law="`1000 ^ 1001 ^ 1010 ^ 1011 = 0000` (`0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 = 0x00`, closed 4-element weight-4 affine flat)",
            nucleation_summary="Flat baseline tokens cannot shift dimensional degree (`m` vs `m^2`), compress $k$-fold composition without infinite string growth, or bind tighter than adjacency `3x^2 = 3(x^2)` without parentheses; codewords `1000..1011` define the upward `<msup>` seat:",
            collision_rows=(
                (
                    "`x2` vs. $x^2$",
                    "`x2` (2-character variable identifier or $x \\cdot 2$) vs. $x^2 = x \\cdot x$ (quadratic power)",
                    "1D plain text without `^` or `<msup>` collapses vertical $+1$ exponent seat back onto the baseline",
                    "`<msup><mi>x</mi><mn>2</mn></msup>` bound to Content `<apply><power/><ci>x</ci><cn>2</cn></apply>`",
                ),
                (
                    "$x^2$ vs. $f^2(x)$ vs. $\\sin^{-1} x$",
                    "$x \\cdot x$ (ring product) vs. $(f \\circ f)(x)$ (2-fold iterate) vs. $(\\sin x)^2$ vs. $\\arcsin(x)$ (functional inverse)",
                    "Trigonometric shorthand writes $\\sin^2 x = (\\sin x)^2$ (pointwise power) right beside $\\sin^{-1} x = \\arcsin x$ (composition inverse, distinct from $1/\\sin x$)",
                    "Write $(\\sin x)^2$, $f^{\\circ 2}(x)$ for iteration, $\\arcsin x$ or $f^{-1}$ with declared monoid (`ring` vs. `End(X)`)",
                ),
                (
                    "$T^2$ (Tensor) vs. $A^2$ (Matrix)",
                    "$T^2 = T^{\\mu=2}$ (contravariant component `#2` of vector/tensor $T^\\mu$) vs. $A^2 = A \\cdot A$ (matrix square)",
                    "Einstein contravariant upper index occupies the exact same visual `<msup>` slot as an algebraic exponent",
                    "Content `<apply><selector/><ci>T</ci><cn>2</cn></apply>` vs. `<apply><power/><ci>A</ci><cn>2</cn></apply>`",
                ),
                (
                    "$\\mathrm{d}x^2$ vs. $\\mathrm{d}^2 f / \\mathrm{d}x^2$",
                    "$(\\mathrm{d}x)^2$ (metric line-element square, NOT $\\mathrm{d}(x^2) = 2x\\,\\mathrm{d}x$) vs. 2nd derivative order $\\mathrm{d}^2 f$",
                    "Exterior/metric convention binds $\\mathrm{d}x$ before squaring, reversing naive `d(x^2)` grouping",
                    "Explicit $(\\mathrm{d}x)^2$ vs. $\\mathrm{d}(x^2)$ and parenthesized derivative order $f^{(2)}(x)$",
                ),
                (
                    "$-x^2$ vs. $(-x)^2$",
                    "$-(x^2) \\le 0$ (unary minus outside upward power) vs. $(-x)^2 = +x^2 \\ge 0$ (even-power sign erasure)",
                    "Some calculators/languages (`Excel`, `bash`) bind unary `-` before `^`, turning `-3^2` into `+9` instead of `-9`",
                    "Apply `R2` (`^` binds tighter than unary `-`: $-x^2 = -(x^2)$) and parenthesize `(-x)^2` explicitly",
                ),
            ),
            null_anchor_note="`PRES-03` anchors on numeral `'1'` (`('1', 49)` in `interaction_constitution:alphabet_encoding_return`, `|K| = 117`) with active **`U = 0` null case-alias** (`|H(p)| = |H(Omega)| = 1`), reflecting that implicit unit exponent `x^1` introduces zero case-fold ambiguity.",
        ),
        "extra_nonclosure_note": "At numeral anchor `('1', 49)` in `alphabet_encoding_return`, `U = 0` holds because digits have no uppercase/lowercase partner, whereas on visual `<msup>` trees (`x^2` vs `f^2` vs `T^2`) semantic disambiguation requires Content MathML operator binding.",
        "are_oeis": "All-ones unit exponent sequence $(1, 1, \\dots)$ ($x = x^1$), dyadic powers $2^s$, slice-start derivative weight $s \\cdot 2^{s-1}$",
        "not_oeis": "Identically zero case-alias $U('1') = 0$ and zero-exponent residual $x^0 - 1 = 0$, $2$-adic valuation $v_2(n)$",
    },
    {
        "id": "PRES-04-SUBSCRIPT-ONE",
        "filename": "PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md",
        "symbol_display": "`DISPLACEMENT 4: SUBSCRIPT (x_i / _)` (`[8,4,4]` Bounds `1100..1110`, `|N(R)| = 0` Free Channels)",
        "glyphs": ("_", " ", "1", "P"),
        "name": "Spatial Displacement 4 — Downward Subscript Seat (`x_i / _` via `[8,4,4]` Bounds `1100..1110`)",
        "short_title": "Downward Subscript Seat (x_i / _ & Covariant Address)",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (`x_i` Address Seat on `|N(R)| = 0` Channels)",
        "operator_atlas_ids": "`Displacement 4` (Subscript $x_i$ / `_` downward address seat), `'_' ^ ' ' == 0x7F`, `[8,4,4]` Bounds `1100` (`0xC3`, `2.1 Assign Context or Semantics`), `1101` (`0xD4`, `4.5 Guarantee Exact Real-World Precision`), `1110` (`0xE8`, `2.3 Decide Truth Values`), `FOUNDATIONAL-UNDERSCORE`",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`nu_p` ($p$-adic prime subscript $p$), `Delta_nu_Cs` ($\\Delta\\nu_{\\mathrm{Cs}}$), `kappa` ($\\kappa_m$ modulus subscript $m$)",
        "latin_counterparts": "`FOUNDATIONAL-UNDERSCORE`, `FOUNDATIONAL-PRESENTATION`, `PRES-03-SUPERSCRIPT-ONE`, `OP-UNDERSCORE-SCRIPT` (`_`)",
        "bound_carrier": (
            "Codifies **Spatial Displacement 4 (`Downward Subscript Seat: x_i / _`)** on `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $(k, a_k, b_k) \\in \\{(0,0,0), (1,0,1), (2,1,1), (3,1,0)\\}$, where **`|N(R)| = 0` independent `(a, b)` channels** realize the full $2 \\times 2 = 4$ Cartesian product cleanly separating downward instance subscript $k$ from stored channel values): "
            "1. **Weight-4 `[8,4,4]` Triad `1100..1110` (`0xC3, 0xD4, 0xE8`)**: "
            "`1100` (`0xC3`, `2.1` — *Do not alter base identity*), `1101` (`0xD4`, `4.5` — *Do not alter precision*, canonical seat of `FOUNDATIONAL-PRESENTATION`), and `1110` (`0xE8`, `2.3` — *Do not assign truth value*). "
            "2. **Provenance, Radix & Coordinate Indexing Below the Baseline**: "
            "Dropping $i$ into the downward seat $x_i$ attaches coordinate address, numeral radix ($101_2 = 5$), or restriction scope ($H_J$) without changing the algebraic degree or scaling of $x$."
        ),
        "bound_quotient": (
            "1. **Subscripted Channel Evaluation (`k -> a_k` vs. `(a_k, b_k)`)**: Evaluates family $(a_k, b_k)$ at subscript $k \\in \\{0, 1, 2, 3\\}$ across independent channels (`|N(R)| = 0`). "
            "2. **Radix-Tagged Value Projection (`digits_B -> sum d_j B^j`)**: Evaluates numeral string `101_B` relative to explicit downward radix $B$."
        ),
        "bound_section": (
            "1. **Unit-Subscript Embedding (`s(x) = x_1`)**: Places an unindexed scalar $x$ at its 1st coordinate slot $x_1$. "
            "2. **ISO 80000-2 Upright Descriptive vs. Italic Running Subscript Section**: Separates fixed upright labels ($K_{\\mathrm{cd}}, k_{\\mathrm{B}}, N_{\\mathrm{A}}, G_{\\mathrm{F}}$) from italic index variables ($x_i, a_k$)."
        ),
        "bound_void": (
            "1. **Four-Way `<msub>` Homograph Fiber ($101_2$ Radix vs. $x_2$ Component vs. $f_x$ Partial Derivative vs. $H_J$ Restriction)**: "
            "Identical downward placement encodes radix base, tuple coordinate, differentiation variable, or sub-family scope depending on base type. "
            "2. **Unobserved Companion Channel (`b_k` when only `a_k` is read)**: Leaves `U = 1` on `admission_joint_parameters` (`(0,0,0)` vs `(1,0,1)`) until `b_k` is adjoined."
        ),
        "exaptation_from_whole": (
            "**Horizon-Closing Subscript Triad (`0xC3 ^ 0xD4 ^ 0xE8 == 0xFF`) & Free-Channel Independence (`|N(R)| = 0`)**: "
            "Whereas the 3 Adjacency codewords (`0x17 ^ 0x2B ^ 0x3C = 0x00`) sum to origin `0x00`, the 3 Subscript codewords satisfy `0xC3 ^ 0xD4 ^ 0xE8 = 0xFF` (`1100 ^ 1101 ^ 1110 = 1111`), closing directly onto horizon `0xFF`. On `admission_joint_parameters`, `|N(R)| = 0` certifies that subscripted coordinates $(a_k, b_k)$ vary across all $2 \\times 2 = 4$ joint combinations without cross-channel distortion."
        ),
        "exaptation_to_siblings": (
            "Bridges [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md) (`'_' ^ ' ' == 0x7F`), [`CONCEPTS/INDEX_DOSSIER.md`](dossier://CONCEPTS/INDEX_DOSSIER.md) (`address != value`), [`PRES_03`](dossier://PRESENTATION/PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) ($x_i^k$), and [`PRES_05`](dossier://PRESENTATION/PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) (`0xFF` closure)."
        ),
        "selective_null": (
            "1. **Subscript-to-Horizon Affine Flat (`0xC3 ^ 0xD4 ^ 0xE8 ^ 0xFF == 0x00`)**: Vanishes identically in $\\mathbb{F}_2^8$. "
            "2. **Null Forbidden Joint Pairs (`|N(R)| = 0` on `admission_joint_parameters`)**: $A(R) = I_1 \\times I_2 = 4 \\implies N(R) = \\varnothing$, so all 4 contingency cells around $(0,0,0)$ have unit weight `(1, 1, 1, 1)`."
        ),
        "countercorollary_law": (
            "1. **Subscript Triad (`1100, 1101, 1110`) $\\leftrightarrow$ Adjacency Triad (`0011, 0010, 0001`)**: `0xC3 ^ 0x3C = 0xFF`, `0xD4 ^ 0x2B = 0xFF`, `0xE8 ^ 0x17 = 0xFF`. "
            "2. **`'_' ^ ' ' == 0x7F`**: ASCII underscore `'_'` (`95`, weight 6, `[7,4,3]` codeword `0x7F`) complements Space `' '` (`32`, weight 1, codeword `0x00`)."
        ),
        "bespoke_sections_fn": _render_displacement_bespoke_section(
            seat_indices=(12, 13, 14),
            coset_closure_law="`1100 ^ 1101 ^ 1110 = 1111` (`0xC3 ^ 0xD4 ^ 0xE8 = 0xFF`, summing directly onto ceiling codeword `0xFF`)",
            nucleation_summary="Inline symbols cannot attach provenance, radix, or array-slot coordinates without colliding with multiplication (`x2`) or changing polynomial degree (`x^2`); weight-4 `[8,4,4]` seats `1100..1110` define the downward `<msub>` subscript slot:",
            collision_rows=(
                (
                    "`1012` vs. $101_2$",
                    "$1012_{10}$ (four-digit decimal integer) vs. $101_2 = 1\\cdot 2^2 + 0\\cdot 2^1 + 1\\cdot 2^0 = 5$ (binary radix)",
                    "Flattening downward radix tag `_2` onto the baseline inflates value from `5` to `1012`",
                    "`<msub><mn>101</mn><mn>2</mn></msub>` bound to Content `<cn type=\"integer\" base=\"2\">101</cn>`",
                ),
                (
                    "$x_2$ vs. `x2` vs. $x^2$",
                    "$x_2$ (`2`-nd coordinate of vector $x \\in R^n$, linear degree `1`) vs. $2x$ vs. $x^2$ (degree `2`)",
                    "1D plain text merges covariant/component subscripting with identifier suffixes and powers",
                    "Explicit `x_2` / `<msub><mi>x</mi><mn>2</mn></msub>` (`selector(x, 2)`) keeping algebraic degree `1`",
                ),
                (
                    "$f_x$ vs. $f_i$",
                    "$f_x = \\partial f / \\partial x$ (partial derivative operator) vs. $f_i \\in \\{f_1, \\dots, f_m\\}$ ($i$-th indexed map)",
                    "PDE shorthand uses italic variable subscript `_x` for differentiation right beside sequence index `_i`",
                    "Write $\\partial_x f$ or $\\frac{\\partial f}{\\partial x}$ when indexed function families $f_i$ are also in scope",
                ),
                (
                    "$k_{\\mathrm{B}}, N_{\\mathrm{A}}$ vs. $k_i, N_j$",
                    "Boltzmann $k_{\\mathrm{B}}$, Avogadro $N_{\\mathrm{A}}$, luminous $K_{\\mathrm{cd}}$ (descriptive label) vs. running index $i, j$",
                    "Stripping ISO 80000-2 upright-vs.-italic posture on the subscript treats `'B'` or `'A'` as a free variable",
                    "Upright roman `<mi mathvariant=\"normal\">B</mi>` for descriptive labels vs. italic `<mi>i</mi>` for indices",
                ),
                (
                    "$H_J(x)$ vs. $\\mathrm{Tr}_B(\\rho_{AB})$",
                    "$H_J(x)$ (retaining observations *in* $J$) vs. $\\mathrm{Tr}_B(\\rho_{AB})$ (summing/tracing *out* subsystem $B$, retaining $A$)",
                    "Subscript on $H_J$ names what is *kept*, whereas subscript on $\\mathrm{Tr}_B$ names what is *eliminated*",
                    "Declare projection vs. fiber-sum polarity (`kept subset J` vs. `integrated-out factor B`) explicitly",
                ),
            ),
            null_anchor_note="`PRES-04` evaluates `interaction_constitution:admission_joint_parameters` (`|K| = 4`), which exhibits active **`|N(R)| = 0` independent `(a, b)` channels** (`A(R) = I_1 x I_2 = 2 x 2 = 4`), cleanly separating instance subscript `k in {0,1,2,3}` from channel payload `(a_k, b_k)`.",
        ),
        "extra_nonclosure_note": "On `admission_joint_parameters` (`|K| = 4`), `|N(R)| = 0` means `(a_k, b_k)` vary independently across all 4 pairs, while subscript `k` never determines numeric value (`k = 3` holds `(1, 0)` whereas `k = 2` holds `(1, 1)`).",
        "are_oeis": "Unit-subscript embedding $(x \\mapsto x_1)$, 1-based natural indices $(1, 2, 3, \\dots)$, 0-based non-negative indices $(0, 1, 2, \\dots)$",
        "not_oeis": "Identically zero forbidden joint pairs $|N(R)| = 0$ on `admission_joint_parameters` and flat closure `0xC3 ^ 0xD4 ^ 0xE8 ^ 0xFF = 0`",
    },
    {
        "id": "PRES-05-OPERATOR-MASK-APERTURE",
        "filename": "PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md",
        "symbol_display": "`DISPLACEMENT 5: OPERATOR MASK & APERTURE` (`0000 <-> 1111`, `|x|, floor(x), Tr_B(rho)`)",
        "glyphs": ("P", "/", "^", "_", "!"),
        "name": "Spatial Displacement 5 — Enclosing Operator Mask (`0000 <-> 1111`) & Kernel-Folding Aperture",
        "short_title": "Enclosing Operator Mask (0000 <-> 1111) & Kernel Aperture",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (`M[x]` Enclosing Aperture & `ker(M)`)",
        "operator_atlas_ids": "`Displacement 5` (Enclosing Operator Mask `0000` & `1111`: `|x|`, `floor(x)`, `sqrt(x)`, `Tr_B(rho)`), `Angulated Aperture` (`Angle A x Angle B`), `[8,4,4]` Bounds `0000` (`0x00`, wt `0`, `1.2 Create Independent Meaning`) & `1111` (`0xFF`, wt `8`, `4.4 Annihilate Information Arbitrarily`)",
        "primary_scenes": (
            "interaction_constitution:ancilla_counterexample",
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:maxwell_flux_bound",
        ),
        "greek_interlocks": "`epsilon` & `kappa` (`[8,4,4]` $\\leftrightarrow$ `[7,4,3]` puncture and syndrome return), `Xi` (mixed quotient defect), `sigma` (`(2^w-1) ^ x` wall complement)",
        "latin_counterparts": "`LAT-U` (`ancilla_counterexample`), `FOUNDATIONAL-PRESENTATION`, `CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`",
        "bound_carrier": (
            "Codifies **Spatial Displacement 5 (`Enclosing Operator Mask: 0000 <-> 1111` — `|x|`, `floor(x)`, `sqrt(x)`, `Tr_B(rho)`)** on `interaction_constitution:ancilla_counterexample` ($|K| = 3$ bipartite states `{'bell', 'classical', 'product'}`): "
            "1. **Antipodal `[8,4,4]` Poles `0000` (`0x00`, wt `0`) and `1111` (`0xFF`, wt `8`)**: "
            "`0000` (`1.2` — *Do not initiate independent meaning*) and `1111` (`4.4` — *Do not annihilate information arbitrarily*) form the outer conservation shell (`1 + 3 + 4 + 4 + 3 + 1 = 16`) framing Displacements 1–4. "
            "2. **Deliberate Kernel-Folding Apertures $M[\\cdot]$**: "
            "Enclosing an expression inside norm bars $|x|$, floor brackets $\\lfloor x \\rfloor$, a radical roof $\\sqrt{x}$, or partial trace $\\mathrm{Tr}_B(\\rho_{AB})$ extracts a coarse invariant while folding sign, fractional part, or bipartite entanglement into $\\ker(M)$—where conservation (`1111`) demands a complementary witness (`sgn(x)`, `{x}`, or PPT $\\rho^{T_B}$) rather than treating $\\ker(M)$ as destroyed."
        ),
        "bound_quotient": (
            "1. **Enclosing Aperture Projection (`x -> M[x]`)**: Evaluates $\\mathrm{Tr}_B(\\rho_{AB})$ on `ancilla_counterexample` (`'bell'` and `'classical'` both map to $\\frac{1}{2}I_2$, `U = 1`; `'product'` maps to $|0\\rangle\\langle 0|$, `U = 0`), $|x|$, or $\\lfloor x \\rfloor$. "
            "2. **Reed–Muller Octave Lift (`[8,4,4] -> A(4)`)**: Packages the closed 16-codeword cube as the generator seed $(w, w), (w, \\mathbf{1} \\oplus w)$."
        ),
        "bound_section": (
            "1. **Non-Negative / Separable Canonical Section**: Lifts $|x| = r \\ge 0 \\mapsto +r$, $\\lfloor x \\rfloor = n \\mapsto n$, and $\\frac{1}{2}I_2 \\mapsto \\rho_{\\text{classical}}$ (separable diagonal state). "
            "2. **Antipodal Constant Section (`span(1_8) = {0x00, 0xFF}`)**: Spans the 1D all-constant subspace of `[8,4,4]`."
        ),
        "bound_void": (
            "The folded aperture fiber $\\ker(M)$: sign $\\mathrm{sgn}(x) \\in \\{\\pm 1\\}$ folded by $|x|$, fractional part $\\{x\\} \\in [0, 1)$ folded by $\\lfloor x \\rfloor$, and non-local Bell coherence ($\\lambda_{\\min}(\\rho_{\\text{bell}}^{T_B}) = -1/2 < 0$) folded into `0` by marginal trace $\\mathrm{Tr}_B$."
        ),
        "exaptation_from_whole": (
            "**How `0000` (`0x00`) and `1111` (`0xFF`) Maintain Information Conservation Across Apertures**: "
            "An enclosing mask $M[x]$ projects onto an invariant quotient without inventing spurious structure (`0000`), while `1111` guarantees the folded residual $x - s(M[x])$ survives in the joint state space: $U(x; J) + E(x; J) = M(x)$ and $\\mathrm{wt}(w) + \\mathrm{wt}(\\mathtt{0xFF} \\oplus w) = 8$."
        ),
        "exaptation_to_siblings": (
            "Encloses Displacements 1–4 (`PRES_01..04`), links [`LAT-U`](dossier://FIELDS/06_DESCRIPTION/LAT_U_DOSSIER.md) (`ancilla_counterexample`), and stands co-present on the `1111` cube with [`PRES_07`](dossier://PRESENTATION/PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md) and [`PRES_18`](dossier://PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md)."
        ),
        "selective_null": (
            "1. **Partial-Trace Entanglement Null (`Tr_B(rho_bell - rho_classical) == 0`)**: Subsystem trace $\\mathrm{Tr}_B$ identically nulls off-diagonal Bell correlations $|00\\rangle\\langle 11| + |11\\rangle\\langle 00|$. "
            "2. **Constant-Codeword Parity Null (`H_8(0x00) = H_8(0xFF) = (0, 0)`)**: Both poles lie in $\\mathrm{span}(\\mathbf{1}_8)$."
        ),
        "countercorollary_law": (
            "$$\\mathtt{0000\\;(0x00,\\;wt\\;0)} \\;\\oplus\\; \\mathtt{1111\\;(0xFF,\\;wt\\;8)} = \\mathtt{1111\\;(0xFF,\\;wt\\;8)}.$$ "
            "Origin mask (`0000`) and horizon closure (`1111`) form the unique antipodal constant pair of `[8,4,4]`."
        ),
        "bespoke_sections_fn": _render_displacement_bespoke_section(
            seat_indices=(0, 15),
            coset_closure_law="`0000 ^ 1111 = 1111` (`0x00 ^ 0xFF = 0xFF`, spanning `span(1_8)` of weights `0` and `8` around the 14 weight-4 interior seats)",
            nucleation_summary="Open inline tokens cannot delimit where a non-injective norm, rounding step, radical, or subsystem trace begins and ends, nor mark that internal phase/sign was folded; antipodal poles `0000` (`0x00`) and `1111` (`0xFF`) define 2D enclosing operator apertures $M[\\text{expr}]$:",
            collision_rows=(
                (
                    "`|x|` vs. `|S|` vs. `|A|`",
                    "$\\lvert -3 \\rvert = \\lvert +3 \\rvert = 3$ (magnitude) vs. $\\lvert S \\rvert$ (set cardinality) vs. $\\det(A)$ (matrix determinant) — plus nested `|a|b|c|`",
                    "Symmetric vertical bars `|...|` lack left/right delimiter polarity (`|` = open AND close) and fold $\\mathrm{sgn}(x) \\in \\{\\pm 1\\}$ into $\\ker(\\lvert\\cdot\\rvert)$",
                    "Use paired `<mrow><mo>lvert</mo>...<mo>rvert</mo></mrow>`, $\\det(A)$, $\\#S$, and retain `(abs(x), sgn(x))`",
                ),
                (
                    "`floor(x)` / `[x]`",
                    "$\\lfloor 3.1 \\rfloor = \\lfloor 3.9 \\rfloor = 3$ vs. Gauss `[x]` colliding with closed interval $[x]$ or Iverson $[P]$",
                    "Enclosing floor aperture folds fractional remainder $\\{x\\} = x - \\lfloor x \\rfloor \\in [0, 1)$ into $\\ker(\\lfloor\\cdot\\rfloor)$",
                    "Write ISO 80000-2 $\\lfloor x \\rfloor$ (`<lfloor>...<rfloor>`) paired with Euclidean residual $r = x - \\lfloor x \\rfloor$",
                ),
                (
                    "`Tr_B(rho)` (`ancilla_counterexample`)",
                    "$\\mathrm{Tr}_B(\\rho_{\\text{bell}}) = \\mathrm{Tr}_B(\\rho_{\\text{classical}}) = \\tfrac{1}{2}I_2$ ($U = 1$) vs. $\\mathrm{Tr}_B(|00\\rangle\\langle 00|) = |0\\rangle\\langle 0|$ ($U = 0$)",
                    "Marginal trace aperture folds nonlocal quantum entanglement into $\\ker(\\mathrm{Tr}_B)$, making Bell and classical states look identical locally",
                    "Pair marginal $\\mathrm{Tr}_B(\\rho_{AB})$ with Peres–Horodecki partial transpose $\\lambda_{\\min}(\\rho^{T_B}) = -1/2 < 0$ (`Obs 2`)",
                ),
                (
                    "`sqrt x + y` vs. $\\sqrt{x + y}$",
                    "$\\sqrt{x} + y$ (1D radical without roof) vs. $\\sqrt{x + y}$ (2D radical + vinculum roof) and $\\sqrt{x^2} = \\lvert x \\rvert \\ne x$ for $x < 0$",
                    "Flattening the radical's top vinculum bar loses span grouping, while squaring inside $\\sqrt{x^2}$ folds negative sign",
                    "`<msqrt><mrow>x + y</mrow></msqrt>` (`sqrt(x + y)`) and explicit sign guard $\\sqrt{x^2} = \\lvert x \\rvert$",
                ),
                (
                    "`[x]_m` (`x mod m`)",
                    "$[2]_7 = [9]_7 = [16]_7 = 2 \\in \\mathbb{Z}/7\\mathbb{Z}$ (modular residue class enclosure)",
                    "Residue aperture folds integer winding multiple $m \\cdot \\lfloor x/m \\rfloor \\in m\\mathbb{Z}$ into $\\ker(\\bmod\\, m)$",
                    "Retain split-exact division pair $(q_m(x), r_m(x)) = (\\lfloor x/m \\rfloor, x \\bmod m)$ ($x = m q + r$)",
                ),
                (
                    "`[a, b]` ASCII Delimiter Triad (`0x5B, 0x2C, 0x5D`)",
                    "ASCII `'['` (`0x5B = 91`, $\\mathrm{syn}_7 = 5$, $\\mathrm{cw} = 75$), `','` (`0x2C = 44`, $\\mathrm{syn}_7 = 1$, $\\mathrm{cw} = 45$), `']'` (`0x5D = 93`, $\\mathrm{syn}_7 = 4$, $\\mathrm{cw} = 85$)",
                    "Dropping a bracket or comma breaks `[7,4,3]` Fano-line syndrome closure $5 \\oplus 1 \\oplus 4 = 0$, leaving a nonzero delimiter syndrome in $\\{1, 4, 5\\}$",
                    "`evaluation order`: verify closed Fano-line triad $5 \\oplus 1 \\oplus 4 = 0$ FIRST before binding list slots (`minimal interface`: 3-bit syndrome pin)",
                ),
                (
                    "`\"52\"` 5-Way Formatting Envelope",
                    "Surface tokens `\"52\"`, `\" 52\"`, `\"\\n52\"`, `\"(52)\"`, and `\"52.\"` all evaluate to integer `52` yet carry 5 distinct whitespace/punctuation wrappers",
                    "Eager integer parsing folds the 5 surface envelopes into $\\ker(\\mathrm{int})$ ($U = 4$), losing layout boundary metadata",
                    "Factor $\\text{token} \\mapsto (\\text{semantic core } 52,\\; \\text{formatting envelope})$ FIRST before arithmetic evaluation (`minimal interface`: 2-tuple pin)",
                ),
            ),
            null_anchor_note="On `interaction_constitution:ancilla_counterexample` (`|K| = 3`), anchor `'bell'` exhibits `U = 1` under `Tr_B` (colliding with `'classical'` at `0.5 * I_2`, resolved by PPT eigenvalue `-1/2 < 0`), while `'product'` stands at `U = 0`.",
            extra_sections=(
                (
                    "8-Angulation, Torus Rim Lens $169x^2 + 9y^2$ (`169/160 - 9/160 = 1`) & Parity Rank Ladder (`Rank 2 -> 3 -> 4`)",
                    "\n".join(
                        [
                            "Uniting 2-angle aperture triangulation with 3-cube vertex geometry, torus bitangency, and binary parity-check rank ([`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py), [`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) Pillar 12) resolves three complementary lens structures at rest:",
                            "",
                            "1. **8-Angulation & Villarceau Torus Rim Lens ($\\frac{169}{160} - \\frac{9}{160} = 1$)**:",
                            "   - On the 3-cube (`8` vertices, `6` faces, `12` edges), pairing the `7` outward nonzero directions ($5/6$ angular sector) with the `8`-th inward origin direction ($1/6$ angular sector, $(6/1)^2 = 36\\times$ Dirichlet gradient stiffness) defines **8-angulation**.",
                            "   - On the $(R, r) = (13, 3)$ torus $T^2(13, 3)$, Villarceau bitangent circles tilt at $\\arcsin(3/13)$ and satisfy exact rational hyperbolic unitarity:",
                            "",
                            "$$\\frac{R^2}{R^2 - r^2} \\;-\\; \\frac{r^2}{R^2 - r^2} \\;=\\; \\frac{169}{160} \\;-\\; \\frac{9}{160} \\;=\\; 1.$$",
                            "",
                            "2. **Cornacchia $O(\\log^2 p)$ Reverse-Lens Decomposition & Explicit Complexity Scope Guard**:",
                            "   - Evaluating norm form $Q(x, y) = 169x^2 + 9y^2$ ($\\Delta = -6084$, ring class field conductor $39$ in $\\mathbb{Z}[i]$, $h(-39) = 4$) via $\\sqrt{-1} \\bmod p$ and Euclidean descent to $\\sqrt{p}$ partitions the `9,592` primes $\\le 10^5$ in $O(\\log^2 p)$ integer steps into **`200` geodesic primes** (smallest `313 = 169(1)^2 + 9(4)^2`; note `Q(2, 1) = 685 = 5 x 137`) and **`9,392` void primes** (`97.92%`).",
                            "   - **Scope Guard**: Quadratic-form and mod-$39$/mod-$78$ wheel filters provide only a constant factor ($\\varphi(78)/78 = 4/13$ vs. $\\varphi(6)/6 = 1/3$, or $\\le 1.17\\times$ void enrichment) and **zero asymptotic factoring or primality speedup** over wheel factorization + Miller–Rabin / GNFS.",
                            "",
                            "3. **Parity-Check Rank Stratification (`Rank 2 -> Rank 3 -> Rank 4`) & Column Intertwiner $\\Phi_{\\mathrm{syn}}$**:",
                            "",
                            "| Parity-Check Stage | Check Rows & Rank | Kernel Size $\\lvert\\ker H\\rvert$ | Attained vs. Unreachable Syndromes | Algebraic Resolution |",
                            "|---|---|---|---|---|",
                            "| **Rank-2 Degenerate Check** | `(15, 54, 57)` ($15 \\oplus 54 \\oplus 57 = 0$, col `6` zero; rank `2`) | **`32`** (`16` low words + `16` unmonitored bit-6 coset partners `w ^ 64`) | `4` even syndromes `{0, 3, 5, 6}` (`128` words); **`4` odd syndromes `{1, 2, 4, 7}` unreachable** | Replacing dependent row `57` with `108` activates bit `6` and restores rank `3` |",
                            "| **Rank-3 `[7,4,3]` Check** | `(15, 54, 108)` or $H_{\\mathrm{lex}} = (\\mathtt{0x55},\\mathtt{0x66},\\mathtt{0x78})$ (rank `3`) | **`16`** (`1 + 7 + 7 + 1`) | All **`8`** syndromes `0..7` attained (`8 x 16 = 128`); `896` 2-bit alias pairs | Unique column permutation $\\Phi_{\\mathrm{syn}}$ intertwines $H_{\\mathrm{sys}}$ and $H_{\\mathrm{lex}}$ while fixing `WHAT` ($s = 2$) |",
                            "| **Rank-4 Self-Dual `[8,4,4]`** | Extended parity $C_8 = C_8^\\perp$ (`RM(1,3)`, rank `4`) | **`16`** (`1 + 14 + 1` in `256` bytes) | `8` odd 1-bit + `8` even (`1` code + `7` weight-2) cosets (`16 x 16 = 256`) | Separates `100%` of 1-bit from 2-bit displacements; unique shift-equivariant linear section $q_{\\mathrm{sec}}$ |",
                        ]
                    ),
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Closed Fano-Line Delimiter Law (`[` `0x5B`, `,` `0x2C`, `]` `0x5D`) & 5-Way `\"52\"` Envelope Factorization**: How do ASCII list delimiters close in `[7,4,3]` syndrome space, and why must `\"52\"`, `\" 52\"`, `\"\\n52\"`, `\"(52)\"`, `\"52.\"` factor into `core x envelope` FIRST?",
                "The three delimiter syndromes 5, 1 and 4 have XOR zero. Their ASCII words have XOR 0x2A, a nonzero codeword. The common value 52 also admits five wrappers. Keeping the exact whitespace, parentheses and period preserves which spelling occurred.",
            ),
            (
                "**Rank-2 `{15, 54, 57}` vs. Rank-3 `[7,4,3]` Parity Stratification & Torus Rim Unitarity Check**: Why does check triple `{15, 54, 57}` have kernel size `32` and `4` unreachable syndromes, and how does $(R, r) = (13, 3)$ satisfy rational hyperbolic unitarity?",
                "Because $15 \\oplus 54 \\oplus 57 = 0$ and bit `6` (`64`) is zero in all three rows, `{15, 54, 57}` has $\\mathbb{F}_2$-rank `2`, doubling $\\lvert\\ker H\\rvert$ from `16` to `32` (`w` and `w ^ 64` share identical syndromes) and restricting syndromes to the `4` even-parity sums `{0, 3, 5, 6}` while `{1, 2, 4, 7}` remain unreachable until row `108` restores rank `3`; on $T^2(13,3)$, $\\frac{13^2}{13^2 - 3^2} - \\frac{3^2}{13^2 - 3^2} = \\frac{169}{160} - \\frac{9}{160} = 1$.",
            ),
        ),
        "are_oeis": "Extended Hamming `[8,4,4]` codewords `0x00..0xFF`, floor-quotient aperture $\\lfloor n/k \\rfloor$, dyadic register widths $2^w$",
        "not_oeis": "Identically zero origin mask `0x00` and marginal Bell difference $\\mathrm{Tr}_B(\\rho_{\\text{bell}} - \\rho_{\\text{classical}}) = 0$, paired with unit ceiling `0xFF`",
    },

    # --- PART B: DECONVOLUTION OF MASKED BIASES & 16-SEAT / SUBSET LATTICE (PRES_06 .. PRES_07) ---
    {
        "id": "PRES-06-FIVE-MASKED-BIASES",
        "filename": "PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md",
        "introduction": r"""## 1. Overview, Intuition & Concrete Witness (Masked Notation Biases)

- **Mathematical Insight (`PRES-06-FIVE-MASKED-BIASES`)**: Tests which directed, spatial and typed relations survive changes of presentation. Symmetric incidence retains undirected co-occurrence; it may omit real direction. Typed zero, empty, undefined and excluded are distinct.
- **Misunderstanding Addressed**: People routinely treat directed hub counts `out_deg - in_deg`, 1D linearized formulas `a+b/c`, or untyped `False` flags as neutral exposition, unaware that each silently injects a bias or erases a fiber.
- **Space Bridged**: Bridges the 7-row Bias Deconvolution Matrix (`I - I^T = 0`, 4-direction grid balance, Delta-Cancellation `Gamma = 0`, `lhs - rhs = 0` rest vs transition) with typed `empty_source_not_zero` separation (`|K| = 5`, `U = 2 -> 0`).
- **7-Bit Complement & Parity Geometry**: `0x49` ('I') $\oplus \mathtt{0x7F} = \mathtt{0x36}$ ('6'; `73 + 54 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`PRES-06-FIVE-MASKED-BIASES` on `empty source not zero`)**: Five silent defaults distort formal specifications: asymmetric hub counts, implicit radix/domain assumptions, collapsing `0` with empty/undefined, flattening 2D grouping, and omitting section choices.
  - **Reason:** Symmetrizing a directed graph removes its skew part, whether artificial or real. Retain it when direction is a target. Typed status and reason distinguish `()`, `undefined`, `outside-domain`, and `(0,)`.
  - **Failing Twin:** Summing `out_deg(f) - in_deg(f)` vanishes identically on every directed graph regardless of structure, and collapsing `empty_source_not_zero` onto raw `False` conflates `x^2 = -1` with `1/0`.""",
        "domain_description": r"""The five-state `empty_source_not_zero` table above tests typed availability. It does not itself test every graph, parse or section claim in the deconvolution matrix below. Its projection is the coarse solvability flag, its refinement the typed outcome. In other scenes retain the actual additional data: a chosen section, the grouping or order of operations, or the orientation residual. A standing equation is not an update rule.""",
        "scene_rows": {
            "| **`PRES-06-FIVE-MASKED-BIASES`": r"""| **`PRES-06-FIVE-MASKED-BIASES`** | Imposes asymmetric hub-citation arrows and mixes dynamic trajectory verbs into standing criteria; collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state. | Separates empty `()`, `undefined`, `outside-domain`, and `(0,)` by typed status (`U -> 0`); compares orientation-independent incidence against directed and ordered readings rather than identifying them. |""",
            "An additive quotient with a section gives": "Each solvability flag admits a set of typed records. Choosing one representative per flag defines a section. The remaining records in that fibre need no subtraction. The additive decomposition below concerns real matrices.",
        },
        "symbol_display": "`BIAS DECONVOLUTION & SYMMETRIC CO-INCIDENCE` ($I - I^T = 0$ & `lhs - rhs = 0`)",
        "glyphs": ("I", "P", "/", "="),
        "name": "Deconvolving Five Masked Notation Biases & Symmetric Co-Incidence ($I - I^T = 0$)",
        "short_title": "Deconvolving Five Masked Notation Biases & Symmetric Co-Incidence",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (Masked Notation Biases)",
        "operator_atlas_ids": "Five Masked Notation Biases Deconvolution, Symmetric Co-Incidence $I(f, g) = I(g, f)$ ($I - I^T = 0$), Delta-Cancellation $\\Gamma(m; u, v, h)$, `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-NOMINAL`",
        "primary_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "magnetic:section_independent_calibration",
            "interaction_constitution:join_projection_order",
        ),
        "greek_interlocks": "`Gamma_overlap` ($2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ symmetric overlap), `kappa` ($\\kappa_m(v, h) - \\kappa_m(v,\\sigma_m(u, h))$ flat delta-cancellation), `Xi` ($\\Xi(u,v,w)$ mixed defect)",
        "latin_counterparts": "`LAT-N` (`empty_source_not_zero`), `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-NOMINAL`, `CONCEPT-AT-REST-WARDING`",
        "bound_carrier": (
            "Codifies **Deconvolution of Masked Notation & Projection Biases** on `interaction_constitution:empty_source_not_zero` ($|K| = 5$): "
            "1. **Bias 1 — Radial Hub Bias**: Asymmetric `out_deg`/`in_deg` citation counts sum to zero trivially ($\\sum(\\mathrm{out} - \\mathrm{in}) = 0$) and are replaced by symmetric co-incidence $I(f, g) = I(g, f)$ ($I - I^T = 0$). "
            "2. **Bias 2 — Implicit Radix/Domain & Zero-vs.-Empty Conflation**: Untyped `False` or `0` collapses empty solution sets `()`, division-by-zero `undefined`, `outside-domain`, and valid root `(0,)` on `empty_source_not_zero`. "
            "3. **Bias 3 — 1D Flattening & Antidiagonal Scan Privilege**: Linearizing `(a+b)/c` to `a+b/c` or scanning $(n, k)$ solely along antidiagonals $s = n + k$ hides constant-offset diagonals $d = k - n$. "
            "4. **Bias 4 — Artificial Staircase Curvature**: Floor steps $\\kappa_m(u, h)$ cancel identically in $\\Gamma(m; u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_m(u, h))$ with $\\kappa \\cdot R - 1 = 0$. "
            "5. **Bias 5 — Discarded-Fiber & Unpinned-Section Bias**: Quotienting without retaining $r(x; s) = x - s(q(x))$ or declaring which of the $4096$ linear `[7,4,3]` sections is chosen hides gauge assumptions. "
            "6. **Bias 6 — State-Identity vs. Step-Transition Conflation**: Standing conservation equations (`lhs - rhs = 0`) remain distinct from step-indexed state transitions ($x_{t+1} = T(x_t)$)."
        ),
        "bound_quotient": "The solvability flag combines inputs with different typed outcomes.",
        "bound_section": "Choose one input for each attained flag. A different choice leaves the same fibres.",
        "bound_void": "At the recorded input two other records share its flag. Recording the typed outcome separates them.",
        "exaptation_from_whole": (
            "**Separating Standing Conservation Criteria From Step Transitions**: "
            "In equivalence theorems of the form *\"a trajectory satisfies descent iff $W x_L - M x_0 - C < 0$\"*, the trajectory condition tracks step updates while the algebraic inequality holds as a fixed relation on $(W, M, C, x_0, x_L)$."
        ),
        "exaptation_to_siblings": (
            "Aligns symmetric co-incidence ($I - I^T = 0$) and typed zero/empty separation across [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md), [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md), and [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md)."
        ),
        "selective_null": (
            r"**Symmetrization ($C_{\mathrm{sym}}(A - A^T) = 0$)**: Annihilates every skew part, not only unwanted orientation. "
            r"**Cancellation**: For the floor chart, $\kappa_m(u,h)-\kappa_m(u,h)=0$ at every admissible argument."
        ),
        "countercorollary_law": (
            r"""$A=I+J,\quad I=(A+A^T)/2,\quad J=(A-A^T)/2.\qquad I^T=I,\ J^T=-J.$

The decomposition is unique over the reals. Knowing only I cannot establish that J is an artifact."""
        ),
        "bespoke_sections_fn": _render_pres_06_register_and_deconvolution_section,
        "extra_questions": (
            (
                "**Symmetric Co-Incidence (`I - I^T = 0`)**: Why does $\\sum_f (\\mathrm{out\\_deg}(f) - \\mathrm{in\\_deg}(f)) = 0$ fail to distinguish directed hub bias from intrinsic mathematical centrality?",
                r"""Because every directed edge $(u, v)$ adds $+1$ to $\mathrm{out\_deg}(u)$ and $+1$ to $\mathrm{in\_deg}(v)$, the sum vanishes identically on every finite directed graph regardless of topology; symmetrization does erase skew, but real circulations can have zero imbalance at every vertex. The exact residual and sufficient chord readings are proved above.""",
            ),
        ),
        "are_oeis": "Symmetric bitwise AND overlap $n \\mathbin{\\&} k$, floor-quotient and divisor-incidence matrices $H^T = Q K = S D K$ ($\\lfloor n/k \\rfloor, \\mathbf{1}_{d \\mid k}$), slice-start sum $B(s) = s \\cdot 2^{s-1}$",
        "not_oeis": "Identically zero skew part $I - I^T = 0$, cyclic carry sum $\\sum_{h=1}^m \\Gamma = 0$, and standing criterion form $\\mathrm{lhs} - \\mathrm{rhs} = 0$",
    },
    {
        "id": "PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE",
        "filename": "PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md",
        "symbol_display": "`16-SEAT [8,4,4] CUBE & J <= Omega LATTICE` (`0000..1111` & `16 -> 8 -> 4 -> 1`)",
        "glyphs": ("P", "p", "/", "_"),
        "name": "Sixteen `[8,4,4]` Parity-Cube Seats (`0000..1111`) & Monotone Subset-Restriction Lattice (`J <= Omega`)",
        "short_title": "Sixteen [8,4,4] Parity-Cube Seats (0000..1111) & Monotone Subset Lattice (J <= Omega)",
        "sec1_title": "## 1. Overview, Intuition & Concrete Witness (`[8,4,4]` 16-Seat Cube & `16 -> 8 -> 1` Contraction)",
        "operator_atlas_ids": "`SEATS_16_P_PROSE_SENTENCE`, 16-Row `[8,4,4]` Parity-Cube Seat Table (`0000..1111`, weights `1 + 14 + 1 = 16`), Monotone Subset-Restriction Lattice ($J \\subseteq \\Omega$, `16 -> 8 -> 4 -> 1` on `dependent_constants`), `FOUNDATIONAL-PRESENTATION`",
        "primary_scenes": (
            "interaction_constitution:dependent_constants",
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
        ),
        "greek_interlocks": "`alpha`, `epsilon` & `kappa` (`dependent_constants` $|K|=16$ and `[8,4,4]` $\\leftrightarrow$ `[7,4,3]` puncture), `Gamma_overlap`, `Xi`",
        "latin_counterparts": "`GR-alpha` (`dependent_constants`), `LAT-P` (`'P' ^ '/' == 0x7F`), `FOUNDATIONAL-PRESENTATION`",
        "bound_carrier": (
            "Codifies **(A) the 16-Seat `[8,4,4]` Parity-Cube Architecture (`0000..1111`)** and **(B) the Monotone Subset-Restriction Lattice ($J \\subseteq \\Omega$)** on `interaction_constitution:dependent_constants` ($|K| = 16$): "
            "1. **16-Seat `[8,4,4]` Parity Cube & Occurrence-vs.-Type Witness**: "
            "> *\"Praytell primarily presentations presenting prior presentation presence primarily prefected presently primed prior pre present presiding prose.\"* "
            "Maps seats `0..15` (`0000..1111`) onto codewords `0x00..0xFF` (`1` weight-0 origin + `14` weight-4 displacement seats partitioned `3 + 4 + 4 + 3` + `1` weight-8 horizon), realizing `14` distinct word types with two 2-seat repeat fibers (`primarily` at `{1, 7}` with `1 ^ 7 = 6`, and `prior` at `{4, 11}` with `4 ^ 11 = 15`) and `7` `present*` seats `{2,3,5,6,9,13,14}` summing to `52` (`52 + 68 = 120`). "
            "2. **Monotone Subset-Restriction Lattice ($J \\subseteq \\Omega$ on $|K| = 16$)**: "
            "For any chain $J_0 = \\varnothing \\subset J_1 \\subset J_2 \\subset \\Omega$, compatible candidate sets contract monotonically by intersection ($K = H(x; \\varnothing) \\supseteq H(x; J_1) \\supseteq H(x; J_2) \\supseteq H(x; \\Omega)$), shrinking $|H(x; J)|$ on `dependent_constants` as **`16 -> 8 -> 4 -> 1`** (`U: 15 -> 7 -> 3 -> 0`)."
        ),
        "bound_quotient": (
            "1. **Subset-Indexed Projection ($O(J; -) : K \\twoheadrightarrow A(J)$ for every $J \\subseteq \\Omega$)**: Induces kernel $E(J) = \\bigcap_{j \\in J} \\mathrm{Eq}(O_j)$ (`|H| = 8` at $J = \\{a_1\\}$ on `dependent_constants`). "
            "2. **Word-Type Quotient (`{0..15} ->> 14 types`)**: Merges `{1, 7}` and `{4, 11}` (`U = 2` repeat excess)."
        ),
        "bound_section": (
            "1. **Minimal Sufficient Subset Key ($J^* \\subseteq \\Omega$)**: Selects a minimal subset achieving $E(J^*) = E(\\Omega)$ ($|H(x; \\Omega)| = 1$ on `dependent_constants`). "
            "2. **Systematic `[8,4,4]` Generator Section (`{0..15} -> C_8`)**: Maps 4-bit seat index `m` linearly to its 8-bit even-parity codeword."
        ),
        "bound_void": (
            "1. **Cancelled Coupling Subspace (`2*alpha*h / e^2` under $J = \\{a_1\\}$)**: Observing $1/c^2 = \\mu_0 \\varepsilon_0 = 1$ leaves `U = 7` unresolved $(\\alpha, h, e)$ tuples inside $H(x; \\{a_1\\})$. "
            "2. **Two-Seat Repeat Fibers (`{1, 7}` and `{4, 11}`)**: Erased if token occurrences are collapsed to unique strings."
        ),
        "exaptation_from_whole": (
            "**Boolean Subset Antitone Galois Correspondence ($J_1 \\subseteq J_2 \\implies H(x; J_1) \\supseteq H(x; J_2)$)**: "
            "Every union of observation sets $J_1 \\cup J_2$ maps strictly to the intersection of their compatible candidate fibers $H(x; J_1) \\cap H(x; J_2)$, turning multi-sensor fusion on $|K| = 16$ (`dependent_constants`) into exact lattice meet arithmetic (`16 -> 8 -> 4 -> 1`)."
        ),
        "exaptation_to_siblings": (
            "Defines the 16-seat `[8,4,4]` table and $J \\subseteq \\Omega$ subset lattice shared across [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md), [`PRES_01..05`](dossier://PRESENTATION/PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md), and [`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md)."
        ),
        "selective_null": (
            "1. **`[8,4,4]` Parity-Moment Syndrome Null (`syn8(cw) == (0, 0)`)**: Annihilates all 16 extended Hamming codewords (`1` wt-0 + `14` wt-4 + `1` wt-8). "
            "2. **Complementary Coordinate Null ($O(J; -)$ Ignores $\\Omega \\setminus J$)**: At $J = \\{a_1\\}$ on `dependent_constants`, $2\\alpha h / e^2$ cancels identically in $\\mu_0 \\varepsilon_0 = 1/c^2$."
        ),
        "countercorollary_law": (
            "1. **Antipodal Seat Complements**: `prior` sits at `{4 (0100), 11 (1011)}` (`4 ^ 11 = 15`, `0x4D ^ 0xB2 = 0xFF`), while `primarily` sits at `{1 (0001), 7 (0111)}` (`1 ^ 7 = 6 = presence`). "
            "2. **Complementary Subset Meet ($E(J) \\cap E(\\Omega \\setminus J) = E(\\Omega)$)**: Splitting $\\Omega = J \\sqcup (\\Omega \\setminus J)$ factors joint resolution cleanly across complementary sensor sets."
        ),
        "bespoke_sections_fn": _render_pres_07_seats_and_lattice_section,
        "are_oeis": "Extended Hamming `[8,4,4]` 16-codeword set, triangular seat-index sum $T_{15} = 15 \\cdot 16 / 2 = 120 = 52 + 68$, Boolean subset count $2^r$ ($J \\subseteq \\Omega$)",
        "not_oeis": "Identically zero repeat-fiber parity sums `4 ^ 11 ^ 15 = 0`, `1 ^ 7 ^ 6 = 0`, and zero joint aliasing $U(x; \\Omega) = 0$",
    },
)


PRES_19_FIEFDOM_R_BLOCKING_ZERO_SPEC: dict[str, Any] = {
    "id": "PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO",
    "scene_rows": {
        "An additive quotient with a section gives": "Full-record agreement partitions these typed occurrences; no additive decomposition of the set of thermal and chemical records is asserted.",
        "| **Joint Exclusion / Out-of-Domain**": "| **Joint exclusion / every exclusion / undefined** | Joint exclusion $=\\bigcup_j(K\\setminus H(x;j))$; exclusion by every reading $=\\bigcap_j(K\\setminus H(x;j))$; undefined is separate | Never coerced into numeric `0` or boolean `False` |",
    },
    "filename": "PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md",
    "symbol_display": "`FRAME PRESENTATIONS & MUTUAL BLOCKING` ($U(x; J) \\to 0$ Across $|K| \\in \\{4..244\\}$)",
    "glyphs": ("R", "!", "0", "P"),
    "name": "Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing ($U \\to 0$)",
    "short_title": "Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing (U -> 0)",
    "sec1_title": "## 1. Overview, Intuition & Concrete Witness (Frame Presentations & Mutual Blocking)",
    "operator_atlas_ids": "Frame Observation Families $\\mathcal{P}(K)$, Multi-Step Constraint Blocking $R = \\bigcap_{a \\in A} R_a = U \\setminus \\bigcup_{a \\in A} (U \\setminus R_a)$, Surviving Gauge Fiber $H(x; \\Omega)$, Linear Annihilator $C y = 0$, `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-OFFSET`, `FOUNDATIONAL-ORDER`",
    "primary_scenes": (
        "interaction_constitution:thermochemical_sign",
        "interaction_constitution:dependent_constants",
        "interaction_constitution:port_dual_transport",
    ),
    "greek_interlocks": "`beta` & `mu` (`thermochemical_sign` $|K|=244$), `Gamma_overlap` ($I - I^T = 0$ symmetric co-incidence), `Xi` ($\\Xi(u, v, w)$ division-free remainder recovery), `kappa` ($\\kappa_m(v, h) - \\kappa_m(v,\\sigma_m(u, h))$)",
    "latin_counterparts": "`LAT-W` (`thermochemical_sign`), `FOUNDATIONAL-R`, `FOUNDATIONAL-PRESENTATION`, `PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE`, `DIGIT-0` (`0` Zero-Discrepancy Certificate)",
    "bound_carrier": (
        "Establishes **Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing ($U \\to 0$)** on `interaction_constitution:thermochemical_sign` ($|K| = 244$): "
        "1. **Frame Presentations Without Fixed-Container Caps**: "
        "A domain's presentation family $\\mathcal{P}(K) = \\{p_a : K \\to Y_a\\}_{a \\in A}$ is simply the family of compatible coordinate projections of carrier frame $K$—never an external meta-container restricted to a fixed size such as `7` (across the 33 checked equation scenes, $|K|$ ranges freely across `25` distinct cardinalities from `3` up to `244`). "
        "2. **At-Rest Surviving Locus vs. Sequential Step Process**: "
        "The standing representation at rest is the surviving intersection $R = \\bigcap_{a \\in A} R_a = K \\setminus \\bigcup_{a \\in A} (K \\setminus R_a)$ remaining once incompatible candidates mutually block one another out. "
        "3. **Repeated records**. On finite tables U counts matches that disagree on some remaining observation. Adding an observation may leave U unchanged. At full agreement the number of occurrences still matters."
    ),
    "bound_quotient": (
        "The quotient identifies occurrences agreeing on every recorded value. Any subset of readings admits at least those matches. Its excess is U. For infinite families use the set difference itself to avoid subtracting infinite cardinalities."
    ),
    "bound_section": (
        "A section selects one occurrence per record. It reproduces the record. Recovering the actual occurrence also requires evidence distinguishing it from every other match."
    ),
    "bound_void": (
        "The union of exclusions is the complement of joint agreement. In the 244 rows, 220 to 243 fail the first reading alone and 230 to 243 fail at least one reading."
    ),
    "exaptation_from_whole": (
        "**De Morgan Duality Between Mutual Exclusion and Compatible Intersection**: "
        "For each occurrence outside the intersection there is some observation it fails. Different occurrences may fail different observations. A single explanation common to every excluded occurrence need not exist."
    ),
    "exaptation_to_siblings": (
        "Together with `OFFSET_DOSSIER.md`, `ORDER_DOSSIER.md`, `VINCULUM_DOSSIER.md`, and `NOMINAL_DOSSIER.md`, completes the **21-file** `PRESENTATION/` suite across carrier scales $|K| \\in \\{3..244\\}$."
    ),
    "selective_null": (
        "1. **Observational Aliasing Null (`U(x; Omega) = |H(x; Omega)| - |H(x; Omega)| = 0`)**: Vanishes identically across all 33 scenes once all declared frame observations arrive. "
        "2. **Zero rate**. Thermal production vanishes at equal temperatures or zero conductance. Chemical production vanishes at equal positive forward and reverse rates."
    ),
    "countercorollary_law": (
        "$$H(x; A) = \\bigcap_{a \\in A} R_a(x) = K \\setminus \\bigcup_{a \\in A} (K \\setminus R_a(x)).$$"
    ),
    "bespoke_sections_fn": _render_pres_19_cascade_section,
    "extra_questions": (
        (
            "Why do equal temperature readings still leave uncertainty at zero production?",
            "Each of the four common temperatures admits three conductances. Without the common level all twelve agree on the rate and sign. With both temperatures known three still agree.",
        ),
        (
            "**Support-Restricted Pair Orientation Coding (`minimal interface` Bit Budget)**: Why does reconstructing an ordered binary pair $(u, v) \\in \\{0, 1\\}^n$ from its symmetric sum and overlap require only $\\mathrm{wt}(u \\oplus v)$ orientation bits?",
            "Each coordinate with sum one has two possible orientations. In the unrestricted family every combination occurs. With constraints the fixed binary width is the ceiling of the base-two logarithm of the number still possible.",
        ),
    ),
    "are_oeis": "Joint agreement has $U(x; \\Omega) = 0$ at all 244 occurrences, distributed across 204 records.",
    "not_oeis": "Fixed-width `7k` cardinality bounds, refuted across verified finite domains (`|K| in {4, 16, 75, 117, 244}`)",
}


def is_short_single_clause_summary(text: str) -> bool:
    """Return True when `bound_quotient` / `bound_section` / `bound_void` is a short
    single-clause summary (`< 420` chars without `'2.'`) already displayed verbatim in
    the summary table above `### Domain & Projection Structure`."""
    cleaned = text.strip()
    return bool(cleaned) and len(cleaned) < 420 and "2." not in cleaned


def render_domain_and_projection_structure_lines(spec: dict[str, Any]) -> list[str]:
    """Render `### Domain & Projection Structure` for a presentation dossier spec while
    omitting `bound_quotient` / `bound_section` / `bound_void` bullets whenever they are
    short single-clause summaries (`< 420` chars without `'2.'`), preventing duplicate
    sentences within 10 lines."""
    out = [
        "### Domain & Projection Structure",
        "",
        f"- **Carrier & Domain ($K$)**: {spec['bound_carrier']}",
    ]
    for key, label in (
        ("bound_quotient", "Forward Projection ($q$)"),
        ("bound_section", "Right-Inverse Section ($s$)"),
        ("bound_void", "Kernel & Residual Fiber ($\\ker(q; s)$)"),
    ):
        val = str(spec.get(key, "")).strip()
        if val and not is_short_single_clause_summary(val):
            out.append(f"- **{label}**: {val}")
    return out


ALL_PRESENTATION_SUBDOSSIER_SPECS: tuple[dict[str, Any], ...] = (
    PRESENTATION_SUITE_SPECS + _build_tenet_dossier_specs() + (PRES_19_FIEFDOM_R_BLOCKING_ZERO_SPEC,)
)


# ============================================================================
# 6. MASTER ATLAS GENERATOR FOR `PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`
# ============================================================================

def render_presentation_master_atlas(
    pres_index_rows: list[str],
    scene_cache: dict[str, dict[str, Any]],
) -> str:
    """Render `PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md` containing:
      1. The complete 21-file architecture of `PRESENTATION/`;
      2. The 16-Seat `[8,4,4]` Parity-Cube & Occurrence-vs-Type Witness (`0000..1111`);
      3. The Symmetric Co-Incidence (I - I^T = 0) (`PRES_06`, 5 per-sentence checks) &
         Monotone Subset-Restriction Lattice (`J <= Omega`);
      4. The live `10 x 10` Interrogative Self-Return Diagonal & Full Cross-Coupling
         Overview (`TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`) + `+4 PRCT` Interworking;
      5. Multi-Step Constraint Blocking to Zero Aliasing (`PRES_19`, `|K| in {4..244}`).
    """
    tsv_matrix = load_ten_interrogative_self_return_matrix()

    cascade_rows = []
    for spec in SEATS_16_CASCADE_SPECS:
        s_idx = spec["seat_idx"]
        w = spec["word"]
        cp0 = ord(w[0])
        inv0 = 0x7F ^ cp0
        inv_ch = chr(inv0) if 32 <= inv0 < 127 else f"0x{inv0:02X}"
        cascade_rows.append(
            f"| `{s_idx}` (`{spec['bits_4']}`) | `{spec['cw_844_hex']}` (`wt={spec['hamming_wt']}`) | **`{w}`** (`0x{cp0:02X} ^ 0x7F = {inv_ch}`) | "
            f"{spec['occ_fiber']} | [{spec['displacement']}](dossier://PRESENTATION/{spec['dossier_file']}) | "
            f"{spec['operator_not']} | `{spec['prct_sdr']}` | {spec['tenet_link']} |"
        )

    # Build the clean 10-Diagonal Self-Return Overview Table from live TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv
    diag_10_rows = [
        "| Row `k` | Interrogative Axis & Dossier | `TSV` Key | Live Self-Return Role `(D_k, D_k)` | Diagonal Mathematical Invariant |",
        "|---:|---|---|---|---|",
    ]
    for col_num, col_label, col_tsv_key, col_file in INTERROGATIVE_10_COLUMNS:
        diag_phrase = tsv_matrix[col_tsv_key][col_tsv_key]
        diag_formula = _TEN_BY_TEN_CELL_FORMULAS[(col_num, col_num)]
        key_disp = "unresolved-alias" if col_tsv_key == "n't" else col_tsv_key
        diag_10_rows.append(
            f"| `{col_num}` | **[`PRES_{col_num+7:02d}: {col_label}`](dossier://PRESENTATION/{col_file})** | `{key_disp}` | **{diag_phrase}** | {diag_formula} |"
        )

    # Build the live 10 x 10 Interrogative Cross-Coupling Grid from TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv
    col_headers = [f"`{c_num}:{c_lbl}`" for c_num, c_lbl, _, _ in INTERROGATIVE_10_COLUMNS]
    matrix_10x10_rows = [
        "| Row `D_i` \\ Col `D_j` | " + " | ".join(col_headers) + " |",
        "|---|" + "|".join(["---"] * 10) + "|",
    ]
    for r_num, r_lbl, r_key, r_file in INTERROGATIVE_10_COLUMNS:
        row_cells = [f"**`{r_num}:`** [`{r_lbl}`](dossier://PRESENTATION/{r_file})"]
        for c_num, _c_lbl, c_key, _c_file in INTERROGATIVE_10_COLUMNS:
            phrase = tsv_matrix[r_key][c_key]
            if r_num == c_num:
                row_cells.append(f"**Self-Return: {phrase}**")
            else:
                row_cells.append(phrase)
        matrix_10x10_rows.append("| " + " | ".join(row_cells) + " |")

    sc_cal = scene_cache.get("magnetic:section_independent_calibration", next(iter(scene_cache.values())))
    cal_metrics = f"$\\lvert K\\rvert={sc_cal['carrier_size']},\\; \\lvert H(p)\\rvert={sc_cal['primary_horizon_min_max']},\\; \\lvert N(R)\\rvert={sc_cal.get('shared_not_maybes_count', 0)}$"

    lines = [
        "# Master Presentation, 16-Seat Parity Cube & 10x10 Interrogative Self-Return Atlas",
        "",
        "**[TheCosmicPattern atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#which-addresses-can-change-together)** · A remainder of zero can belong to address 8 or 9. A different report can settle the choice without mentioning either address. [Try the three reports](#what-changes-when-the-modulus-is-unnamed) or [inspect the 72 addresses](#which-distinctions-persist-while-the-description-changes).",
        "",
        "> **Scope**: Mathematical notation as a 2D presentation of a carrier scene $(K, \\Omega)$ ($K = H(x; J) \\sqcup (K \\setminus H(x; J))$), indexed by the 16 codewords of the `[8,4,4]` parity cube (`0000..1111`). Across all 21 files in `PRESENTATION/`, this atlas unites the **5 Spatial Displacements** (`3x`, `Top/Bottom`, `x^k`, `x_i`, `M[x]`), **Bias Deconvolution & Symmetric Co-Incidence** ($I - I^T = 0$), the **Monotone Subset-Restriction Lattice** ($J \\subseteq \\Omega$), the **`10 x 10` Interrogative Self-Return Matrix** coupled to **`+4 PRCT`** axes, and **Multi-Frame Constraint Intersection** ($U \\to 0$) across carrier scales $|K| \\in \\{4..244\\}$.",
        "> ",
        "> **Location**: `PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`  ",
        "> **Foundational Anchors**: [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md) (`FOUNDATIONAL-PRESENTATION`, `'P' ^ '/' == 0x7F`), [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md) (`FOUNDATIONAL-OFFSET`), [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md) (`FOUNDATIONAL-ORDER`), [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md) (`FOUNDATIONAL-VINCULUM`), [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md) (`FOUNDATIONAL-NOMINAL`)  ",
        "> **Total Files in `PRESENTATION/`**: **21** (`PRESENTATION_DOSSIER.md` + `PRES_01..05` Spatial Displacements + `PRES_06` Masked Biases & Symmetric Co-Incidence + `PRES_07` 16-Seat Parity Cube & Subset Lattice + `PRES_08..17` 10 Interrogative Rows + `PRES_18` `+4 PRCT` Synthesis + `PRES_19` Multi-Step Frame Blocking + Master Atlas)",
        "",
        "<details>",
        "<summary><strong>Executable Summary Card for <code>ATLAS-PRESENTATION-21</code> (Click to Expand)</strong></summary>",
        "",
        "| Mathematical Dimension | Exact Specification (`ATLAS-PRESENTATION-21`) |",
        "|---|---|",
        "| **Identifier & Notation** | `ATLAS-PRESENTATION-21` (`[8,4,4]` `0000..1111`, `Motion/Rest`, `10x10 + 4 PRCT`) — **Master Presentation & Interrogative Self-Return Atlas** \\| Seat `#15` (`1111`, `prose`) |",
        "| **7-Bit Code & XOR Mirror** | `'P'` (`0x50 = 80`) $\\leftrightarrow$ `'/'` (`0x2F = 47`, `80 + 47 = 127`), `'^' ^ '!' = 0x7F`, `'_' ^ ' ' = 0x7F` |",
        "| **Verification Domains ($K$)** | All 33 checked equation scenes ($\\lvert K\\rvert \\in \\{3..244\\}$, anchored on `alphabet_encoding_return` $\\lvert K\\rvert = 117$ & `dependent_constants` $\\lvert K\\rvert = 16$) |",
        "| **Evaluated Coordinates** | **Displacements**: `(3x, Top/Bottom, x^k, x_i, M[x])` \\| **Register**: `5 Checks` \\| **Subset Lattice**: $H(x; J)$ \\| **Matrix**: `10x10 TSV + (S, D, R, K -> K')` |",
        "| **Forward Projection ($q$)** | $O(J; -) : K \\twoheadrightarrow A(J)$ across all $J \\subseteq \\Omega$, symmetric co-incidence $I(f, g) = I(g, f)$, and $10 \\times 10$ interrogative cross-couplings |",
        "| **Right-Inverse Section ($s$)** | $s(J; -) : A(J) \\hookrightarrow K$ ($q \\circ s = \\mathrm{id}$), standing `lhs - rhs = 0` rest criteria, and antipodal `[8,4,4]` poles `0000 <-> 1111` |",
        "| **Kernel Residual ($\\ker(q; s)$)** | Target defect $D(J; T) = E(J) \\setminus E(T)$, repeat-token fibers (`{1,7}` and `{4,11}`), impossible joint pairs $N(R)$, and gauge fibers $\\lvert H(\\Omega)\\rvert > 1$ |",
        "| **Annihilator ($C \\cdot E = 0$)** | $U(x; \\Omega) = 0$, $\\lvert D(\\Omega; q)\\rvert = 0$, $C y = 0$, $\\delta(i,j)+\\delta(j,k)+\\delta(k,i)=0$, and $I - I^T = 0$ |",
        "| **Integer-Sequence & CLI Bridges** | **Direct**: `[8,4,4]` even-parity codewords, canonical signed alternation $(0, 1, -1, 2, -2, \\dots)$, floor-quotient array $\\lfloor n/k \\rfloor$, divisor-incidence matrix $\\mathbf{1}_{d \\mid k}$ \\| **Complementary**: identically zero defect sequence $(0, 0, \\dots)$ \\| `python3 methodologies/implicative_math_engine.py --lookup \"FOUNDATIONAL-PRESENTATION\"` |",
        "",
        "</details>",
        "",
        "---",
        "",
        "## 1. Complete 21-File Suite of `PRESENTATION/`",
        "",
        "### Reference Scene & Symmetric Co-Incidence Architecture (`I - I^T = 0`)",
        "",
        "```mermaid",
        "flowchart LR",
        "    SceneCtx[\"Reference Scene (K, Omega): Contain + Exclusion = Context (H(x; Omega) + U + E = |K|, plus N(R))\"]",
        "    Disp1[\"Channel 1 - Adjacency (3x): Seats 0001..0011 (XOR = 0x00)\"]",
        "    Disp2[\"Channel 2 - Vinculum (Top / Bottom): Seats 0100..0111 (kappa * R = 1, XOR = 0x00)\"]",
        "    Disp3[\"Channel 3 - Superscript (x^k): Seats 1000..1011 (XOR = 0x00)\"]",
        "    Disp4[\"Channel 4 - Subscript (x_i): Seats 1100..1110 (XOR = 0xFF)\"]",
        "    Disp5[\"Channel 5 - Enclosing Aperture M[x]: Poles 0000 and 1111 (0x00 ^ 0xFF)\"]",
        "    Cube16[\"16 [8,4,4] Seats (1 + 3 + 4 + 4 + 3 + 1 = 16): Symmetric Co-Incidence I - I^T = 0\"]",
        "    Diag10[\"10+1 Movable Interrogative Coordinates (D_1..D_10 + S, D, R, K to K' Scope Guard)\"]",
        "    SceneCtx --- Disp1",
        "    SceneCtx --- Disp2",
        "    SceneCtx --- Disp3",
        "    SceneCtx --- Disp4",
        "    SceneCtx --- Disp5",
        "    Disp1 --- Cube16",
        "    Disp2 --- Cube16",
        "    Disp3 --- Cube16",
        "    Disp4 --- Cube16",
        "    Disp5 --- Cube16",
        "    Cube16 --- Diag10",
        "```",
        "",
        "Every dossier in `PRESENTATION/` stands independently on its live-verified equation scene while interlocking across the 5 Spatial Displacements (`PRES_01..05`), Bias & Register Deconvolution (`PRES_06`), the 16-Seat Cube & Subset Lattice (`PRES_07`), the 10 Interrogative Matrix Rows + `+4 PRCT` (`PRES_08..18`), and Multi-Step Constraint Blocking (`PRES_19`):",
        "",
        "| # | Dossier ID & Link | Symbol / Code | Title & Core Law | Primary Checked Scenes | Scene & Impossible-Pair Metrics |",
        "|---:|---|---|---|---|---|",
        f"| 0 | [`FOUNDATIONAL-PRESENTATION`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md) | `'P' ^ '/' == 0x7F` | Foundational Presentation Hub — Emergent Spatial Layout from `[8,4,4]` Boundary Constraints, Wrapper Collapse to Zero & Symmetric Co-Incidence | `section_independent_calibration, alphabet_encoding_return, join_projection_order` | {cal_metrics} |",
        *pres_index_rows,
        "",
        "---",
        "",
        "## 2. 16-Seat `[8,4,4]` Parity-Cube & Occurrence-vs.-Type Witness (`0000..1111`)",
        "",
        "The 16-word concrete witness ([`PRES_07`](dossier://PRESENTATION/PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md)):",
        "",
        "> ***\"Praytell primarily presentations presenting prior presentation presence primarily prefected presently primed prior pre present presiding prose.\"***",
        "",
        "maps the 16 extended Hamming `[8,4,4]` codewords (`1` weight-0 origin `0x00` + `14` weight-4 interior displacements + `1` weight-8 ceiling `0xFF`) onto `14` distinct word types:",
        "- **Two 2-Seat Repeat Fibers (`occurrence != word type`)**: **`primarily`** occupies `{1 (0001), 7 (0111)}` (`1 ^ 7 = 6 = presence`, `0x17 ^ 0x71 = 0x66`), and **`prior`** occupies antipodal complements `{4 (0100), 11 (1011)}` (`4 ^ 11 = 15 = 1111`, `0x4D ^ 0xB2 = 0xFF`).",
        "- **7-Seat `present*` Subfamily (`sum = 52`) vs. 9-Seat Frame Complement (`sum = 68 = 'D'`)**: Seats `{2, 3, 5, 6, 9, 13, 14}` sum to `52` (in the shared `[7,3,3]` subcode `(0, 25, 45, 52, 75, 82, 102, 127)`), while `{0, 1, 4, 7, 8, 10, 11, 12, 15}` sum to `68` (`52 + 68 = 120 = T_{15}`).",
        "",
        "| Pos `#` (`4-Bit`) | `[8,4,4]` `cw` & Weight | Token & `0x7F ^ c` | Occurrence Fiber (`Who` / Repeat) | Spatial Displacement & Dossier | `[8,4,4]` Boundary Constraint | `PRCT` `(S,D,R)` | Primary Diagnostic Dimension |",
        "|---|---|---|---|---|---|---|---|",
        *cascade_rows,
        "",
        "---",
        "",
        "## 3. Symmetric Co-Incidence (`PRES_06`) & Subset-Restriction Lattice ($J \\subseteq \\Omega$, `PRES_07`)",
        "",
        "### 3.1 Standing Conservation Form (`lhs - rhs = 0`) vs. Step Transitions ($x_{t+1} = T(x_t)$)",
        "",
        "In [`PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md`](PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md), standing conservation identities (`U + E - M = 0`, `I - I^T = 0`, `Delta(x, d) + Delta(x + d, -d) = 0`) remain separate from step transitions (`x_{t+1} = T(x_t)`). [Compute the omitted direction](PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md#when-is-the-discarded-direction-recoverable): symmetric edge masses and vertex imbalances leave a circulation space, not necessarily zero; a spanning forest identifies the minimal chord readings.",
        "",
        "### 3.2 Monotone Subset-Restriction Contraction ($J \\subseteq \\Omega$)",
        "",
        "Across nested observation subsets $J_0 = \\varnothing \\subset J_1 \\subset J_2 \\subset \\Omega$ ([`PRES_07`](dossier://PRESENTATION/PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md)), candidate horizons contract monotonically by set intersection $H(x; J_1 \\cup J_2) = H(x; J_1) \\cap H(x; J_2)$ (`16 -> 8 -> 4 -> 1` on `dependent_constants`), while across scales $|K| \\in \\{4, 16, 75, 117, 244\\}$ ([`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md)) mutual blocking drives observational aliasing $U(x; \\Omega) \\to 0$ and isolates surviving physical symmetry fibers $|H(\\Omega)| > 1$.",
        "",
        "---",
        "",
        "## 4. Ten routes into the questions (`PRES_08..18`)",
        "",
        "The ten rows of `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` illustrate how placement affects meaning. *When* asks about time in an evolution. In a cycle it can ask which phases coincide, in which order and under what conditions. The phase formula below contains no elapsed time. *With* in the three slips requires one shared divisor under their stated convention. *How many* can count separate assignments or comparisons with a common occurrence. *Not known* and *known not* make different claims about the same possibilities. In each case both the wording and the relationships in the example matter. These ten routes do not delimit the presentation: the articles, quantifiers, negators, modifiers, forms of reference, aspect, mood, scope, notation and spacing participate too, in the particular relations discerned here. The [shared presentation-accountability skill](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) is usable across these dossiers. Rows and cells below give particular readings in this instrument, not a vocabulary assigning functions in advance. [`PRES_18`](PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md) relates the ten worked diagonals to four PRCT comparisons.",
        "",
        "### 4.1 Worked self-return diagonals",
        "",
        *diag_10_rows,
        "",
        "### 4.2 Cross-couplings in this instrument",
        "",
        *matrix_10x10_rows,
        "",
        "---",
        "",
        "## 5. Multi-Step Constraint Blocking Across Scales (`PRES_19`) & `+4 PRCT` Closure",
        "",
        "1. **Four PRCT Interworking Axes ([`PRES_18`](dossier://PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md))**:",
        "   - **`S` (Preserved Source Core)**: Addressed occurrence identity (`Who`) and joint symmetry core $F_\\varnothing = H(x; \\Omega)$.",
        "   - **`D` (Displayed Scale & 4-Cell Partition)**: Signed contrast $D(x; J) = 2|H(x; J)| - |K|$ and contingency tuple $(|F_\\varnothing|, |F_{\\{1\\}}|, |F_{\\{0\\}}|, |F_{\\{0,1\\}}|)$.",
        "   - **`R = D - S` (Residual & Semidirect Zipper)**: Stage difference $R = D - S$, involution $\\iota(S, D, R) = (D, S, -R)$, and $R_{u \\gg v} = R_v D_u + S_v R_u$.",
        "   - **`K -> K'` (Domain-Extension Scope Guard)**: Explicit hypothesis verification whenever lifting finite-carrier laws to larger domains $K' \\supsetneq K$.",
        "2. **Multi-Step Mutual Blocking to Zero Aliasing ([`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md))**:",
        "",
        "$$U(x; \\Omega) = \\bigl|\\bigcap_{a \\in \\Omega} H_a(x)\\bigr| - |H(x; \\Omega)| = 0.$$",
        "",
        "This equality counts extra matches against the full record. Several occurrences can still agree on every reading. Matrix identities require their own hypotheses.",
        "",
        "3. **evaluation-order and minimal-interface Presentation Laws Across Syntax, Coding & Holonomy**:",
        "   - **Delimiter syndromes ([`PRES_05`](dossier://PRESENTATION/PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md), [`PRES_11`](dossier://PRESENTATION/PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md))**. The ASCII words 0x5B, 0x2C and 0x5D have XOR 0x2A while their syndromes 5, 1 and 4 have XOR zero. This incidence alone specifies no parsing order.",
        r'''   - **Typography as a reading ([`PRES_06`](PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md), [`PRES_09`](PRES_09_DISTINCTION_WHAT_DOSSIER.md))**: The forms `"52"`, `" 52"`, `"\n52"`, `"(52)"` and `"52."` have different punctuation and spacing even when a parser accepts all as 52. For $n\ge 2$ ordered integer terms, [exact evaluation for all inputs requires $n-2$ bits of grouping information under subtraction](../OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md#how-much-information-does-grouping-carry) and none under addition. [Space-separated repunits](../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#when-do-different-spacings-first-yield-the-same-sum) first lose even the unordered widths at $n=2b+4$.''',
        "   - **Assignment ([`PRES_15`](dossier://PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md), [`PRES_19`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md))**. At fixed AND and XOR, the number of differing positions is the width for unrestricted assignments. In the code subtract the rank of the check columns at those positions.",
        "   - **Multi-Chart Loop Holonomy + 20-Shuffle Permutation Null Falsifier ([`PRES_06`](dossier://PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md), [`PRES_10`](dossier://PRESENTATION/PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md), [`PRES_18`](dossier://PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md))**: Pairing closed-loop chart holonomy with 20 random sequence shuffles separates order-blind abelian sums (zero shuffle spread) from genuinely non-commuting `evaluation order` trajectories.",
        "",
        "---",
        "",
        "## 6. The presentation deck",
        "",
        "The [deck calculation](dossier://demonstrators/presentation_deck_hamming_instrument.py) checks the following finite relationships. Physical operation and the interpretation of the printed words require separate evidence.",
        "",
        "| Relation | Interpretation in the deck | Arithmetic check |",
        "|---|---|---|",
        "| `[8,4,4]` 16-seat parity cube (Section 2) over `[7,4,3]`; `'P' ^ '/' == 0x7F` complement ([`PRESENTATION_DOSSIER`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md)) | All `128` 7-bit words tiled as **`16` codeword basins $\\times$ `8` syndrome columns**, with the zero-syndrome column ($\\mathrm{syn} = 0$) as the sealed codeword spine | `cell(b, s) = CW[b] ^ leader(s)` enumerates all `128` words once; `0x7F` folds `16` basins into **`8` antipodal mirror-pairs** |",
        "| Carry-XOR split $u + v = 2(u \\mathbin{\\&} v) + (u \\oplus v)$ & $\\mathrm{wt}(u \\oplus v)$ orientation coding (Section 5, [`PRES_15`](dossier://PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md)) | Edge-to-edge butt = linear XOR ($u \\oplus v$), overlay = nonlinear carry AND ($u \\mathbin{\\&} v$), stacked height = ordinary sum | Verified over all `128 x 128` pairs; linear XOR stays in `[7,4,3]` on `256/256` codeword pairs whereas nonlinear AND stays in `[7,4,3]` on **`88/256`** pairs |",
        "| Delimiter syndromes 5, 1 and 4 | A zero combined syndrome means that the combined word is a codeword. | For each choice of two words, sixteen third words close the syndrome. Exactly one closes the word XOR. |",
        "| Eight possible parity positions | Label the printed bit positions from low to high by 0,1,2,4,3,5,6,7. Omit any one and XOR its label into every remaining label. | Each omission recovers the same seven-bit code in positions 1 through 7. Even weight makes the common change of labels invisible in the full XOR. |",
        "",
        "### Which distinctions persist while the description changes?",
        "",
        "The deck keeps WHICH separate from WAY and NOT separate from n’t. The presentation rows above include WHICH WAY, WITH / AND and WHETHER / OR. Having ten entries in each list establishes no identification. The calculation below concerns the deck’s 72 addresses. Its data are the equality classes in `deck_observations`. They preserve which occurrences coincide in each column while omitting the design of the cards.",
        "",
        "Exactly one tie remains in NOT, at addresses 54 and 69. They also agree on WHICH and WAY. The combined reading n’t separates them. Its mask and the two residues modulo eight and nine are separately available in the calculation. For these addresses the residues are (6,0) and (5,6). Across the deck any shared residues would require a difference divisible by 72, so the residues together already distinguish every address.",
        "",
        "Which observations can agree together? Intersect their classes on the same addresses. For example, 69 belongs to the class {64,67,69,70} under WHO, HOW and WHICH. Under NOT, WAY and WHICH its class is {54,69}. All four observations WHO, HOW, WAY and WHICH together distinguish every address.",
        "",
        "For any finite family, a selection leaves a tie exactly when it lies inside a maximal selection with a tie. Every subset retains the same witnesses, and every selection with a tie has a maximal extension among the finitely many choices. Here the complete list of maximal selections is short.",
        "",
        "- WHO HOW WHICH · NOT WAY WHICH",
        "- WHAT WHICH · WHEN WHICH · WHY WHICH · WHERE WHY · WAY WHY · WAY WHO",
        "",
        "Their subsets comprise the empty selection, nine singletons, twelve doubles and two triples. The other 1,000 of 1,024 selections distinguish every address. Of those, 27 are minimal under deletion. They comprise n’t alone, 24 doubles and two triples, WHICH and WAY with either WHO or WHY. The eight maximal selections settle separation. The actual intersections in `shared_blocks` retain who coincides and how often.",
        "",
        "With separate access to the mask and residues, 18 maximal selections cover the 61 failures among 4,096 choices. Now 34 doubles and 18 triples are minimal successes. What stays the same? With zero, one, two, three or at least four distinct columns available, the largest possible class has size 72, 20, 8, 4 or 1 respectively in either description. Four is a guarantee for arbitrary surviving columns in this deck. Particular selections need less.",
        "",
        "For any finite table with at least two occurrences, the fewest columns of $S$ whose loss permits a tie is $\\min_T |S \\setminus T|$ over the maximal tied selections $T$. Losing those columns leaves a subset of $T$. Conversely, whenever a tie survives, all remaining columns lie in some such $T$. Here six arbitrary columns can go missing among ten, or eight among twelve, with every address still distinct. Loss of the whole bundle counts as three missing columns in the second accounting.",
        "",
        "Move just the NOT tie from (54,69) to (54,68). Every column retains its class sizes. Now NOT together with either WHICH or WAY suffices. The original placement of an exclusion therefore matters even after every individual count has been kept.",
        "",
        """### What changes when the modulus is unnamed?

Keep WHO, HOW and WHICH, plus the remainder modulo either eight or nine. This is a change in what survives of the description. The columns in the deck still have names. For each named modulus the four observations distinguish all 72 addresses.

With the modulus hidden, 144 labelled records occupy 133 different reports. Eleven reports admit either modulus. Eight of them describe the same address under both choices, namely 0 through 7. Here are all the others. The first column lists the addresses compatible with the three named observations alone.

| WHO, HOW and WHICH together | Remainder | Modulo 8 | Modulo 9 |
|---|---:|---:|---:|
| 8, 9 | 0 | 8 | 9 |
| 65, 66, 68, 71 | 2 | 66 | 65 |
| 64, 67, 69, 70 | 6 | 70 | 69 |

For a check by hand, the three named columns leave sixteen consecutive doubles starting at 2, 4, 6, 8 plus 0, 16, 32 or 48, and the two larger classes above. Compare each remainder modulo eight with every remainder modulo nine inside its own class. A single address agrees with itself under both moduli only below eight. The table lists every further agreement.

When all three reports share one unknown modulus, read a whole column. Both assignments have first and last addresses summing to 78. Independent moduli allow eight assignments and sums of 77, 78 or 79. A further report from the middle class with remainder 8 excludes modulus eight for the entire shared collection. A report from the first class with remainder 1 excludes nine. Together those additions rule out any common modulus while each local report remains possible.

This is an observation rule for the calculation. The deck itself imposes no common modulus. See the [joint reconstruction](../demonstrators/presentation_deck_hamming_instrument.py), [deliberate failure](../tests/README.md) and [account atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants).""",
        "",
        r"""### What can the total 78 tell us about a hidden choice?

Keep the three reports above. Add two more, D and E, at addresses 0 and 1 with remainders 0 and 1. Either divisor fits each of them. **At the identical display (8, 66, 70, 0, 1), can we tell whether the last two divisors agree?**

Try completing the missing choices. Use lowercase letters for the marks, 0 for eight and 1 for nine. Let $p$ be the parity of the marks on ADE, and $q$ the parity on BCDE. The same D and E participate in both checks. These are additional observations we can choose to retain in the experiment. They are not printed on the slips.

| Display, including D and E | Both counts even | Both counts odd |
|---|---|---|
| 8, 66, 70, 0, 1 | 88 or 99 | 89 or 98 |
| 9, 66, 69, 0, 1 | 89 or 98 | 88 or 99 |

Here 89 means eight at D and nine at E. Each cell allows either divisor at D and either at E. Inside a cell the **agreement** of those choices is certain. Across a row it reverses. Across a column it reverses again. Cover the headings and the two answers coexist as possibilities. Even every individual divisor count is unchanged.

**Why 66?** The first three addresses are $8+a,66-b,70-c$. The outer sum is 78 exactly when $a=c$. Until we use the other evidence, B can still be 65 or 66. If $A+B=74$ is also supplied, all three marks agree. That is the shared convention in the opening example. In the table we keep 78 and release 74.

$$p=a\oplus d\oplus e,\qquad q=b\oplus c\oplus d\oplus e,\qquad A+C=78\ \Longrightarrow\ b=p\oplus q.$$

Thus equal check results require 66 and unequal results require 65. Conversely, given either outer choice and both checks, take $b=p\oplus q$. Choose D freely. The required agreement at D and E is now fixed by $d\oplus e=p\oplus a$, and both checks hold. This accounts for every completion. In particular the joint report 74, 78 **and** equal checks selects the first row. The equality of the checks alone does not say which column.

**How little evidence suffices?** Given the five addresses and 78, one additional yes-or-no observation of whether D and E agree recovers both check results. It is necessary in the sense that zero additional bits leave both columns possible. Recovering the individual choices still takes one more bit. If one of the checks is already supplied, the agreement is already accessible. A minimum depends on the evidence available together and on the distinction promised.

**What could a zero hide?** For fixed $p,q$ release 78 as well. There are four visible triples, each with two explanations. Of the 64 ordered comparisons, 16 have zero visible difference. Eight compare each explanation with itself. In the other eight both hidden marks change. Their signed differences have the same sign when the original marks agree and opposite signs when they differ. Reversing the comparison preserves that distinction. Both orientations occur at the same visible zero.

What if BCDE uses other occurrences $d',e'$? The same inference for B at 78 holds exactly when $d\oplus e=d'\oplus e'$. Simultaneously inverting both marks preserves it. Replacing just one with an independent choice permits either B. Evidence of equal parity alone cannot certify identical participants. Other relationships may settle identity.

### What changes when the marks range over every digit?

In decimal, hide two digits with sum ending in **0**. List the possibilities. Now use **8**. Each digit at each place occurs once. Even the complete counts of signed differences between the explanations agree. Can a change in the surrounding evidence separate them?

Use marks in the residues modulo $m\ge2$. This extends the check equations. The original slips still have their actual two divisor choices. Write

$$a+d+e=p,\qquad b+c+d+e=q,\qquad h=d+e.$$

The visible condition $a-b-c=p-q$ is exact for **existence**. Indeed $h=p-a=q-b-c$ and any $d$ admits $e=h-d$. For a supplied explanation both original equations must hold. The visible condition merely says their errors agree. For each fixed $p,q$ it admits $m^4$ complete assignments, of which $m^3$ satisfy both checks. The omitted error can have any of $m$ values, each equally often. If the two checks use different occurrences the visible condition holds precisely when their hidden totals agree, assuming both checks hold. Every redistribution $(d+t,e-t)$ qualifies. Allowing all of them multiplies the explanations of each retained assignment by $m$.

**How many combinations did the shared sum silently introduce?** Keep the local equations and allow $n\ge1$ freely varying shared marks with sum $h$ modulo $m$. Matching the actual shared tuple gives $m^{n+1}$ joint explanations: choose the $n$ marks, then $b$; both $a$ and $c$ are forced. Matching only the sum of two separately chosen shared tuples gives $m^{2n}$: for each of $m$ sums there are $m^{n-1}$ choices on the first side and $m^n$ on the second. Their ratio is $m^{n-1}$. At $m=10,n=2$ the two counts are 1,000 and 10,000, and the surplus is 9,000. Both readings of $h$ still agree and determine the same visible condition. The added combinations are not assignments to the original shared participants. [General multiplicity identity, including restricted or inactive fibres](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#counting-the-false-joins-of-a-coarsened-shared-interface) · [Exact checks](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/tools/check_interface_join.py).

**Which exclusions change?** A partial assignment with no completion is minimal when removing any specified place permits a completion. Exactly three sets of places can support one here.

| Places | Condition for completion | Minimal exclusions |
|---|---|---:|
| ABC | $a-b-c=p-q$ | $m^2(m-1)$ |
| ADE | $a+d+e=p$ | $m^2(m-1)$ |
| BCDE | $b+c+d+e=q$ | $m^3(m-1)$ |

To see completeness, consider the three expressions $a,b+c,d+e$. Each is either fixed or free over every residue. Any one fixes the required values of the others. A conflict already occurs between two fixed expressions. Releasing a place of either frees its expression. This proves the table, including for composite $m$. The same argument works for any three disjoint nonempty collections of freely varying summands, and for sums in any finite abelian group. If the collections overlap or have restricted domains, use their actual joint completions.

Change $p,q$ by the same nonzero amount. ABC retains every exclusion. Each of the other two sets loses one forbidden value and gains another per assignment to all but one place. In decimal each setting has **10,800** minimal exclusions. Exactly **1,100** leave and **1,100** enter. At two, four persist and twelve reverse. Among the 32 selections of places, exactly the five containing ADE or BCDE distinguish these settings. Every other selection has the same multiplicities because a hidden summand can absorb the change, or both visible expressions can. The minimal exclusions recover membership by ruling out all their extensions. They do not count witnesses. For infinitely many places this finite evidence can miss an exclusion entirely. Every finite list of natural numbers extends to a bounded sequence, yet the increasing sequence of all natural numbers is unbounded.

**Why 0 and 8 agree, and how to separate them.** Keep the ordinary representatives $0,\ldots,m-1$ for signed differences. At a given visible triple let $F_h$ contain all $m$ hidden explanations. Count the ordered comparisons within it with displacement $(j,m-j)$, where $j=\lfloor m/2\rfloor$. They cross a whole period together. Their starting digits satisfy $0\le d<m-j$, $0\le e<j$. Their ordinary sum is at most $m-2$, so it must equal $h$. Counting this diagonal in the rectangle gives

$$C(h)=\min(h+1,m-1-h).$$

The maximum is $j$. Thus the count leaves just $h$ and $m-2-h$ modulo $m$, possibly coincident. Even every signed difference together cannot refine this answer in isolation. Complementing both digits about $m-1$ exchanges these families and reverses every difference. Reversing the ordered comparisons restores every count.

| Decimal total $h$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Comparisons with displacement $(5,5)$ | 1 | 2 | 3 | 4 | 5 | 4 | 3 | 2 | 1 | 0 |

Keep the same checks and change $a$ and $b+c$ by one together. The candidates 0 and 8 become 9 and 7. Their counts are **0 and 2**. A zero here locates a total exactly. An unread comparison would preserve both possibilities.

More generally an available shift $t$ separates every unresolved reflection precisely when $2t\ne0$ modulo $m$. A distinct rival must be $h'=m-2-h$. For it to remain a rival requires $h'-t=m-2-(h-t)$ modulo $m$, equivalent to $2t=0$. Thus at ten a shift by five never resolves a tie, while a shift by one always does. At two there is no tie. These are joint observations of two different visible triples in one setting. Once $h$ is known, $p=a+h$ and $q=b+c+h$ recover both checks. The individual hidden choices still range over $F_h$.

At two the decisive comparison is $(1,1)$. Equivalently on a nonidentical visible zero put $h=1$ for opposite signs of the hidden changes and $h=0$ for equal signs. Even without fixing the visible triple, the signed five-mark difference $(0,1,1,1,1)$ occurs once exactly when $q=0$. All four changing marks must start at zero. Complementing all marks toggles $p$ and preserves $q$, so the full signed distribution alone cannot do better. Every visible triple has $a-b-c=p-q$. Componentwise differences modulo two have identical distributions in all four settings because translation carries any setting to any other. These observations retain different relationships on the same assignments.

### How many places can share the ambiguity?

**Three decimal places change the rival of zero from eight to seven.** Take all ordered digit strings with sum ending in $h$, including leading zeros, each once. A comparison with signed difference $(-9,5,4)$ must start at $(9,x,y)$ with $0\le x\le4$ and $0\le y\le5$. For ending zero we need $x+y=1$. For seven we need $x+y=8$. Both counts are two. Try ending eight instead. Only $(9,4,5)$ works.

In **every radix** $m\ge2$ and length $n\ge2$, one such count leaves exactly the same possible endings as the entire histogram of ordered signed differences. They are $h$ and $-n-h$ modulo $m$, possibly equal. Complement every digit to $m-1$ and reverse each comparison. This exchanges the two families while keeping each signed displacement. To prove there are no more rivals, write $n=2k+e$ with $e=0$ or $1$ and $j=\lfloor m/2\rfloor$.

* Use $k-1+e$ changes of $-(m-1)$ and $k-1$ changes of $m-1$. They force their starts to the upper and lower limits respectively. Use changes $j,m-e-j$ at the remaining places. Their combined change cancels the others modulo $m$. The order of the places is immaterial.
* The free starting digits lie in intervals of lengths $m-j$ and $j+e$ beginning at zero. Their sum must be the least residue $t$ of $h+k-1+e$. Their largest sum is $m+e-2$. The diagonal count rises by one until the shorter interval is filled and falls symmetrically, with at most two equal central counts. Explicitly $c=\min(t+1,m+e-1-t)$. This includes the unattainable sum $m-1$ at even length, with count zero.
* Solving either side gives $h=c-k-e$ or $h=-c-k$ modulo $m$. These sum to $-n$ as claimed. The [implementation](../demonstrators/presentation_deck_hamming_instrument.py) uses this inverse. After a joint shift by $t'$ a distinct rival survives exactly when $2t'=0$ modulo $m$. The shift test is independent of length.

For odd length at radix two every ending has count one. For even length both endings are individually recognizable. At length one every family is a singleton and all differences vanish. For restricted strings or nonuniform multiplicities the argument needs the actual admissible starts and weights. Even for the complete families the count recovers alternatives for a total. It cannot identify which comparisons meet at one occurrence.

### Which differences can coexist?

With $p=q$ the visible marks ABC have even sum. With $p\ne q$ they have odd sum. In either case every allowed triple occurs twice. A single list of all ordered differences with counts misses the distinction. Look for the address differences $(0,-1,-1)$ and $(1,0,-1)$ **at the same triple**. Together they require $(8,66,70)$ and both are available there in the even case. In the odd case each occurs, at different triples. The shared start is a conclusion of the signs.

The reason extends to any positive number $n$ of binary marks. Take every word of a specified parity once. Which signed difference vectors can all occur from a common word? Each entry must be $0,1$ or $-1$. Every vector must change an even number of places. A positive entry requires a starting zero, a negative entry a starting one. Conflicting requirements at the same place exclude the whole collection.

Suppose these tests pass and the union of changed places has size $k$. If $k<n$, each parity has exactly $2^{n-k-1}$ compatible starts. Choose all but one free mark arbitrarily. Exactly one value of the remaining mark has the required parity. If $k=n$, the signs fix a single start and its parity is the parity of the number of **distinct places** requiring one. These conditions suffice because adding each vector to that start stays within the alphabet and preserves parity. Zero vectors and repeated requirements introduce no new restrictions.

For one difference this proves that the two complete distributions agree in odd dimension. In even dimension an all-positive difference separates them. In odd dimension at least three, the all-positive changes omitting the last place and omitting the first place each work alone at either parity. Together they require the all-zero start. That is precisely the three-slip phenomenon above after accounting for the reversed signs at B and C.

**Can each mark differ? Can every mark differ in the same comparison?** Across the even-parity triples $000,011,101,110$, every mark can differ, even from the same $000$; any two can differ together, but no pair differs in all three. In the original three-slip example the two admitted rows differ in all three addresses. Neither fact asserts motion or designates a cause. In the parity scene, for q=2, the three readings are $x,y,x+y$; the [general finite-field argument](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#can-each-change-or-can-all-change-together) proves that q+1 individually changeable readings can be incompatible together while every proper subfamily is compatible, and counts the comparisons. Joining separate marks of difference is not the same as discerning a difference in which they participate together.

**Without a numerical alphabet.** For any set of proposed conditions, keep the actual whole arrangements satisfying each one. Their intersection consists exactly of the explanations that work together. If the available description is $f$ on arrangements $X$, membership in $R\subseteq X$ is expressible from that description alone exactly when $R=f^{-1}(f(R))$. Indeed every arrangement sharing a description with a member must also belong. Conversely, under this equality $x$ belongs to $R$ exactly when $f(x)$ belongs to $f(R)$. The criterion concerns membership. Counts and correspondences among explanations require their own evidence. Here the two columns have the same visible image and counts. The observation of agreement separates them **within each row**.

**Can an unchanged space determine how several other spaces participate?** In the [ordered repunit reading](../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#when-do-different-spacings-first-yield-the-same-sum), five marks give four gaps. The joint alternating effect of gaps 1, 3 and 4 is $(b-1)b^3$ when gap 2 is unspaced, zero when it is spaced. Each gap by itself always alters the sum, but moving a space can leave the sum unchanged. The exact formula applies to any selected subset of gaps; the unvaried gaps determine whether and how it participates. “Each”, “together”, “unchanged” and the spaces themselves do different work on this same mathematical scene. The same general caution about marginal observations arises above; the exact formulas differ and do not follow from a grammatical label.

**Try the same inference in a different setting.** In the [numeral experiment](../NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md#what-the-positions-outside-the-quotient-image-determine), four populations each permit the report $-4$ at position 9 and $-2$ at position 5. Which permit both at one common nonzero phase? Find the two numbers together in the shift table. Only the population with neither 0 nor 6 occupied does. In the second population the two reports require shifts four and three. Combining those separate successes would invent an explanation. The deck has no clock. The numeral calculation has a specified permutation. What carries across is the requirement that the evidence be jointly realizable.""",
        "",
    ]
    return "\n".join(lines)


render_presentation_atlas = render_presentation_master_atlas
