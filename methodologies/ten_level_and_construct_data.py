#!/usr/bin/env python3
"""@rx_attr:station=dossiers | role=ten_level_and_construct_data | code=EXAPTATION_V5_STANDARD
Ten-Aspect Diagnostic Coordinates, Extended Symbolic Operators (`<`, `>`, `|`, `=`, `.`, `;`, `_`),
Foundational Relational Specifications (`MOD`, `Q`, `R`, `RESIDUAL`, `UNDERSCORE`, `PRESENTATION`,
`OFFSET`, `ORDER`, `VINCULUM`, `NOMINAL`), and Emergent Mathematical Construct Specifications for `dossiers/`.

Architectural Discipline (evaluation-order and minimal-interface):
  1. `evaluation order` (Non-Commuting Evaluation Precedence & Exact Defect Cocycles):
     - Section Coboundary Before Scaling (`MOD` / `RESIDUAL`): Fix the section coboundary
       `kappa_s = s - s_can` BEFORE scaling by `a` in
       `O_s(m, a*u, p*h) = a * O_can(m, u, h) + (kappa_s(p*h + a*u) - kappa_s(p*h)) / m`
       (`22,638` primary and `67,914` extended verified instances); reversing order introduces the
       coboundary commutator `((kappa_s(p*h + a*u) - kappa_s(p*h)) - a*(kappa_s(h + u) - kappa_s(h))) / m`.
     - Affine Record Centering Before Multiplication (`R` / `OFFSET`): Subtract the affine ground
       `beta` (`R(x) - beta`) BEFORE scaling by `a`; multiplying before centering (`a*R(x) - beta`)
       leaves residual bias `(a - 1)*beta`, failing on `880 / 1,023` non-trivial test instances.
     - Five-Domain Non-Commuting Precedence Ledger (`ORDER`): Unifies (i) `EpochInverse` stream pin
       update (`whole ^= b -> y = whole ^ pin -> (info4, syn4) -> pin = whole iff syn4 == 0`),
       (ii) Curved-chart 2-jet connection residual subtraction BEFORE Jacobian inversion
       (`a = J^-1(b - K[J^-1 w, J^-1 w])` vs. naive `J^-1 b` omitting `J^-1 K[v, v]`),
       (iii) Two-plane gravitational-lens tidal shear commutator `A - A^T = b * [U_2, U_1]`,
       (iv) Predecessor-relative MIDI `AutoTimingWindow` + inhabited-null vs. uninitialized-empty
       weight-4 slip guard BEFORE syndrome gating, and (v) Triangle-wave conjugate `WAY`-bit folding
       BEFORE rotary position angle (`RoPE`) evaluation.
  2. `minimal interface` (Minimal Boundary Pins Across Split-Exact Sequences):
     - Constructive Joint Inverse (`Q` / `R`): Nonunit source circulation and phase-jump operators
       are individually singular for `gcd(m, b) > 1`, yet stack to exact joint rank
       `m - m // gcd(m, b) + 1` via transverse kernel intersection.
     - Demultiplexed Bank Controllability (`PRCT` / `ISO`): `0` cross-syndrome leakage on the
       codeword kernel, `7` nonzero `[7,4,3]` syndrome tracks, `1/8 = 12.5%` quiescent kernel
       density, and `7 x 7 = 49`-bit independent `(bank, syndrome)` actuation controllability.
     - Single-Scalar & Single-Bit Boundary Pins: One scalar pin `z_w` closes `S_n`-equivariant
       zero-sum pressure `p_i = n*z_i - sum_k z_k`; one 1-bit pin resolves `{0_7, 1_7}` across all
       `30` `[7,4,3]` kernels; and `w_for ^ w_aft ^ w_un = w_whole` closes all `2^20 = 1,048,576`
       triadic states from any three components.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

# ============================================================================
# 1. EXTENDED SYMBOLIC OPERATOR SPECIFICATIONS (`<`, `>`, `|`, `=`, `.`, `;`, `_`)
#    Evaluation Order: Fix section representative `s` (`R0`) before evaluating `< = >`;
#    separate integer floor `Q` before radix point `.` (`'.' ^ 'Q' == 0x7F`); and place
#    basepoint `F(L)` to the left of `;` before evaluating nonlinear step `Delta_G(F(L); d)`.
#    Minimal Interface: Each punctuation operator exchanges exactly one 7-bit complement
#    partner (`0x7F ^ c`) and one typed boundary scalar/tuple across adjacent strata.
# ============================================================================

ADDITIONAL_OPERATOR_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "OP-LT",
        "filename": "OP_14_LT_ORDER_BRA_DOSSIER.md",
        "symbol_display": "`<` (`<=`, `<<`, $\\langle$)",
        "glyphs": ("<",),
        "name": "Strict Inward Order Comparator `<`, Prefix Threshold $r < m - h$, Bitwise Left-Shift `<<`, Subgroup $\\langle g \\rangle$ & Bra $\\langle u|$",
        "short_title": "Strict Inward Order Comparator <, Prefix Threshold, Left-Shift << & Bra <u|",
        "operator_atlas_ids": "order comparison (`<, <=, >, >=`), balanced modular representative, ordered section lift, bitwise left shift (`<<`)",
        "primary_scenes": (
            "interaction_constitution:thermochemical_sign",
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration"),
        "greek_interlocks": "`beta` (`beta_{m,B}(x) = #{h in H(m, B) : h < V(m, B; x)}`), `sigma` (`(1 << w) - 1`), `psi` (`(x << 1) | b`), `omega` (`p * p <= remaining` in `prime_support(n)`)",
        "latin_counterparts": "`LAT-C` (Exact 7-bit complement `'<' ^ 'C' = 0x7F`), `LAT-B` ($\\beta(m, B)$ strict lower-bound count), `LAT-W` (`hot < cold` thermal sign)",
        "bound_carrier": (
            "Ordered pairs $(a, b)$ on a declared totally or partially ordered carrier $K$ (`thermochemical_sign`, $|K|=244$, where `(hot > cold) - (hot < cold)` drives heat-flow sign; "
            "the paired reading relation where $r < m - h$ selects the excluded prefix $\\sum_{r < m-h} \\nu(r)$; "
            "and `complement_section(m, B)` where $h < V(m, B; x)$ counts omitted slots below $V(m, B; x)$)."
        ),
        "bound_quotient": (
            "Strict lower-half indicator $q_<(a, b) = [a < b] \\in \\{\\mathrm{False}, \\mathrm{True}\\}$, "
            "prefix slice selector $\\{r \\in \\{0..m-1\\} : r < m - h\\}$, or dyadic left-shift $x \\ll k = 2^k x$."
        ),
        "bound_section": "Unit-gap predecessor section $s(\\mathrm{True}) = (0, 1)$ and $s(\\mathrm{False}) = (0, 0)$ (or dyadic right-shift section $y \\mapsto y \\gg k$).",
        "bound_void": (
            "1. **For order comparison `[a < b]`**: The quantitative gap $b - a > 0$ when $a < b$, and the **two-branch trichotomy complement** $[a = b] \\lor [a > b]$ (`=` and `>`) when $a \\not< b$. "
            "Strict domain guard: order is defined on an integer representative after choosing a section $s : \\mathbb{Z}/m\\mathbb{Z} \\hookrightarrow \\mathbb{Z}$, rather than intrinsically on the cyclic ring $\\mathbb{Z}/m\\mathbb{Z}$. "
            "2. **For left-shift `x << k`**: The $k$ low-order zero bits injected at the right and any high-order bits truncated by a fixed word width $w$."
        ),
        "exaptation_from_whole": (
            "`<` acts as an exact prefix and byproduct boundary selector: "
            "\n  1. **Selecting the Excluded Prefix in Signed Profiles**: "
            "In $D(h) = \\sum_{r \\ge m-h} \\nu(r) - \\sum_{r < m-h} \\nu(r)$, the strict inequality $r < m - h$ carves out the prefix `nu[:m-h]` whose subtraction from `nu[m-h:]` defines the signed balance $D(h)$. "
            "\n  2. **Counting Omitted Slots Below an Attained Floor Value (`complement_section`)**: "
            "In $V(m, B; x) = x + \\beta(m, B; x)$, the positional shift $\\beta(m, B; x)$ is defined by the strict `<` filter: "
            "$$\\beta(m, B; x) = \\sum_{h \\in H(m, B)} [h < V(m, B; x)] = \\left\\lfloor \\frac{(B - m)x}{m} \\right\\rfloor.$$ "
            "Every omitted slot $h$ satisfying $h < V(m, B; x)$ shifts the $x$-th attained slot upward by $+1$. "
            "\n  3. **Dyadic Wall Generation (`1 << width`)**: In `sigma` and `Eta_unit`, left-shifting `1 << width` generates $2^w$, whose predecessor `(1 << width) - 1` is the all-ones bitmask complement boundary."
        ),
        "exaptation_to_siblings": (
            "Because `[a < b]` is asymmetric and irreflexive ($a \\not< a$), its negation $\\neg(a < b) \\iff (a \\ge b)$ splits into the exact union of its two sibling comparators in the trichotomy triad: "
            "`=` (`OP-EQUAL`, $[a = b]$) and `>` (`OP-GT`, $[a > b]$). "
            "In `thermochemical_sign` ($|K|=244$), combining `(hot > cold)` and `(hot < cold)` as `(hot > cold) - (hot < cold)` (`further_reading`) resolves the heat-flow direction that the symmetric quadratic entropy production $k(T_h - T_c)^2/(T_h T_c)$ (`primary_reading`) collapses."
        ),
        "selective_null": (
            "On any ordered pair $(a, b)$, the boolean comparator $q_<(a, b) = [a < b]$ annihilates magnitude differences $\\Delta = b - a \\in (0, \\infty)$ on the `True` branch, "
            "and merges the diagonal $a = b$ (`=`) with the opposite half-space $a > b$ (`>`) on the `False` branch. "
            "In `thermochemical_sign` ($|K|=244$), `primary_reading` merges $(T_h, T_c, k)$ and $(T_c, T_h, k)$ ($|H(p)| \\in [1, 24], U(x; J) \\in [0, 18]$); adjoining `further_reading` `(hot > cold) - (hot < cold)` separates every $T_h < T_c$ state from $T_h > T_c$."
        ),
        "countercorollary_law": (
            "**The Consecutive Trichotomy 7-Bit Complement Triad (`< = >` $\\leftrightarrow$ `C B A`)**: "
            "In 7-bit ASCII, `'<'` (`0x3C` = `60` = `0b0111100`), `'='` (`0x3D` = `61` = `0b0111101`), and `'>'` (`0x3E` = `62` = `0b0111110`) occupy three consecutive codes immediately below `'?'` (`0x3F = 63`). "
            "Under the 7-bit bitwise complement `0x7F ^ c`, they map in exact reverse order onto **`'C'` (`0x43 = 67`), `'B'` (`0x42 = 66`), and `'A'` (`0x41 = 65`)**: "
            "$$\\mathtt{'<'} \\oplus \\mathtt{'C'} = \\mathtt{0x3C} \\oplus \\mathtt{0x43} = \\mathtt{0x7F} \\;(60 + 67 = 127),$$ "
            "$$\\mathtt{'='} \\oplus \\mathtt{'B'} = \\mathtt{0x3D} \\oplus \\mathtt{0x42} = \\mathtt{0x7F} \\;(61 + 66 = 127),$$ "
            "$$\\mathtt{'>'} \\oplus \\mathtt{'A'} = \\mathtt{0x3E} \\oplus \\mathtt{0x41} = \\mathtt{0x7F} \\;(62 + 65 = 127).$$ "
            "Furthermore, `'<'` (`0x3C`) and `'>'` (`0x3E`) differ by the single bit-1 flip `0x3C ^ 0x3E = 0x02`, and on every distinct pair $a \\ne b$, $[a < b] \\oplus [a > b] = 1$."
        ),
        "are_oeis": "Strict-pair triangular counts $\\binom{n}{2} = \\frac{n(n-1)}{2}$ ($0 \\le i < j < n$), dyadic left-shift powers $1 \\ll n = 2^n$, strict lower-bound step indicators $[a < b]$",
        "not_oeis": "Weak-pair counts $\\binom{n}{2} + 1$ adjoining diagonal $i = j$, cyclic residue table $n \\bmod k$ (where `<` requires an explicit section lift $s : \\mathbb{Z}/k\\mathbb{Z} \\hookrightarrow \\mathbb{Z}$)",
    },
    {
        "id": "OP-GT",
        "filename": "OP_15_GT_ORDER_KET_DOSSIER.md",
        "symbol_display": "`>` (`>=`, `>>`, $\\rangle$, `->`)",
        "glyphs": (">",),
        "name": "Strict Outward Order Comparator `>`, Suffix Threshold $r \\ge m - h$, Bitwise Right-Shift `>>`, Ket $|v\\rangle$ & Directed Arrow `->`",
        "short_title": "Strict Outward Order Comparator >, Suffix Threshold, Right-Shift >>, Ket |v> & Arrow ->",
        "operator_atlas_ids": "order comparison (`<, <=, >, >=`), directed map arrow (`->` / `|->`), bitwise right shift (`>>`), floor via right shift",
        "primary_scenes": (
            "interaction_constitution:thermochemical_sign",
            "interaction_constitution:quantum_gram_bound",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`psi` (`(2*x + b) >> 1 = x`), `kappa` (`kappa_m(u,h)` threshold step), `chi` (`2*kappa - 1`), `Delta` (forward difference increment)",
        "latin_counterparts": "`LAT-A` (Exact 7-bit complement `'>' ^ 'A' = 0x7F`), `LAT-W` (`hot > cold`), `LAT-Q` (`x >> k = floor(x / 2^k)`)",
        "bound_carrier": (
            "Ordered pairs $(a, b)$ in `thermochemical_sign` ($|K|=244$, `(hot > cold) - (hot < cold)`), "
            "suffix cells $r \\ge m - h$ in $D(h) = \\sum_{r \\ge m-h} \\nu(r) - \\sum_{r < m-h} \\nu(r)$, "
            "Gram inner-product kets $|v\\rangle$ in `quantum_gram_bound` ($|K|=36$), and dyadic right-shifts `x >> k`."
        ),
        "bound_quotient": (
            "Strict upper-half indicator $q_>(a, b) = [a > b] = [b < a] \\in \\{\\mathrm{False}, \\mathrm{True}\\}$, "
            "dyadic floor quotient $q_{\\gg}(x, k) = x \\gg k = \\lfloor x / 2^k \\rfloor$, or ket vector $|v\\rangle$ in $\\langle u | v \\rangle$."
        ),
        "bound_section": "Successor section $s(\\mathrm{True}) = (1, 0)$ and $s(\\mathrm{False}) = (0, 0)$ (or dyadic left-shift section $q \\mapsto q \\ll k$).",
        "bound_void": (
            "1. **For order comparison `[a > b]`**: The excess magnitude $a - b > 0$ when $a > b$, and the complementary `[a = b] \\lor [a < b]` (`=` and `<`) when $a \\not> b$. "
            "2. **For right-shift `x >> k` (`psi`)**: The discarded low-order $k$-bit remainder $x \\mathbin{\\&} (2^k - 1) = x - 2^k(x \\gg k)$. "
            "3. **For directed arrow `->`**: The inverse preimage fiber $f^{-1}(y)$ (arrow notation does not certify totality, single-valuedness, or invertibility)."
        ),
        "exaptation_from_whole": (
            "`>` pairs with `'A'` (`LAT-A`) under `0x7F ^ '>' == 'A'` and defines upper-boundary thresholding: "
            "\n  1. **Selecting the Attained Suffix ($r \\ge m - h$)**: "
            "In every histogram row $\\nu = (\\nu(0), \\dots, \\nu_{m-1})$, the upper suffix mass $A(h) = \\sum_{r \\ge m-h} \\nu(r)$ (`suffix_profile`) is selected by `>=` (`>` union `=`), "
            "while the excluded prefix mass is selected by `<` (`r < m - h`). "
            "\n  2. **Non-Singleton Unresolved Alias Excess (`|H(x; J)| > |H(Omega; x)|` $\\iff U(x; J) > 0$)**: "
            "Across all 33 checked scenes, incomplete determination is detected by the strict inequality $U(x; J) = |H(x; J)| - |H(\\Omega; x)| > 0$: "
            "whenever $U(x; J) > 0$, multiple indistinguishable states remain inside the agreement fiber. "
            "\n  3. **Dyadic Branch Return (`psi`: `(2*x + b) >> 1 = x`)**: "
            "Right-shifting `w >> 1` strips the least-significant branch bit $b = w \\mathbin{\\&} 1$ (discarded remainder) to return the parent node $x$ in the binary tree."
        ),
        "exaptation_to_siblings": (
            "What right-shift `x >> k` discards—the $k$ low-order bits $x \\mathbin{\\&} (2^k - 1)$—is captured directly by `&` (`OP-AMPERSAND`) and `%` (`OP-PERCENT` $\\bmod 2^k$). "
            "When `>` joins `-` to form the directed transition arrow `->`, it binds domain $X$ to codomain $Y$ while leaving the preimage fiber $f^{-1}(y)$ to `?` (`OP-QUESTION`) and `<`."
        ),
        "selective_null": (
            "On $\\mathbb{Z}$, the right-shift operator $C_{\\gg k}(x) = x \\gg k = \\lfloor x / 2^k \\rfloor$ collapses the $2^k$-element remainder fiber $B_k = \\{0, 1, \\dots, 2^k - 1\\}$. "
            "On ordered pairs $(a, b)$, $[a > b]$ suppresses positive magnitude differences $a - b > 0$ on the `True` branch and merges $a = b$ with $a < b$ on the `False` branch."
        ),
        "countercorollary_law": (
            "In 7-bit ASCII, `'<'` (`60 = 0x3C`), `'='` (`61 = 0x3D`), and `'>'` (`62 = 0x3E`) mirror `'C'` (`67 = 0x43`), `'B'` (`66 = 0x42`), and `'A'` (`65 = 0x41`) in exact reverse order under `0x7F ^ c` (`60 + 67 = 61 + 66 = 62 + 65 = 127`, with bit weights `4 + 3 = 5 + 2 = 5 + 2 = 7`). "
            "Specifically, **`'>'` (`62 = 0b0111110`, `hamming7_return(62) = (0x1E, syn=6, lead=0x20)`) and `'A'` (`65 = 0b1000001`, `hamming7_return(65) = (0x61, syn=6, lead=0x20)`) are exact bit-flipped complements (`62 + 65 = 127`, `popcount(62) + popcount(65) = 5 + 2 = 7`) sharing `[7,4,3]` syndrome `6` and error leader `0x20`**."
        ),
        "are_oeis": "Strict upper-triangular pair counts $\\binom{n}{2}$ ($i > j$), dyadic right-shift floor quotients $n \\gg k = \\lfloor n/2^k \\rfloor$, suffix threshold counts $\\sum_{r \\ge m-h} \\nu(r)$",
        "not_oeis": "Discarded low-order bit remainders $n \\bmod 2^k = n \\mathbin{\\&} (2^k - 1)$, unit diagonal $i = j$ ($[i = j] = 1$, excluded by strict `>`)",
    },
    {
        "id": "OP-PIPE",
        "filename": "OP_16_PIPE_OR_DIVIDES_CONDITION_DOSSIER.md",
        "symbol_display": "`|` ($d \\mid n$, $x \\mathbin{|} y$, $\\{x \\mid P(x)\\}$, $\\langle u \\mid v \\rangle$, $|x|$)",
        "glyphs": ("|",),
        "name": "Bitwise OR `|`, Exact Divisibility $d \\mid n$, Set-Builder / Conditional Bar $\\{x \\mid P(x)\\}$, Inner-Product Divider $\\langle u \\mid v \\rangle$ & Absolute/Cardinal Norm $|x|$",
        "short_title": "Bitwise OR |, Exact Divisibility d | n, Set-Builder Bar, Inner-Product Seam & Norm |x|",
        "operator_atlas_ids": "bitwise OR, absolute value / cardinal norm (`|x|`), divisibility (`d | n`), set union, fiber comprehension `{x | q(x)=y}`",
        "primary_scenes": (
            "interaction_constitution:quantum_gram_bound",
            "interaction_constitution:thermochemical_sign",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`Iota_incidence` (`wt(left | right)` in `further_reading` alongside `wt(left & right)` in `primary_reading`), `Phi` & `phi` (`length % k == 0` $\\iff k \\mid \\text{length}$), `psi` (`(x << 1) | b`), `tau` / `zeta` / `mu` ($\\sum_{d \\mid n}$)",
        "latin_counterparts": "`LAT-I` (`Iota_incidence` union/intersection), `LAT-O` (`OR` / union), `LAT-D` (Divisibility matrix $D(n,k) = [k \\mid n]$)",
        "bound_carrier": (
            "Unites the **four realizations of `|`** across the checked scenes: "
            "the 256 bitset pairs `(left, right)` in `Iota_incidence` (where `further_reading = wt(left | right)`), "
            "the 72 divisibility pairs `(length, k)` in `phi` and 34 lengths in `Phi` ($k \\mid \\text{length}$), "
            "the 36 vector pairs `(u, v)` in `quantum_gram_bound` ($\\langle u \\mid v \\rangle$), and every agreement fiber $H(x; J) = \\{y \\in K \\mid q(J; y) = q(J; x)\\}$."
        ),
        "bound_quotient": (
            "1. **Bitwise OR**: $q_|(x, y) = x \\mathbin{|} y = (x \\oplus y) + (x \\mathbin{\\&} y)$, with union weight $\\mathrm{wt}(x \\mathbin{|} y) = \\mathrm{wt}(x) + \\mathrm{wt}(y) - \\mathrm{wt}(x \\mathbin{\\&} y)$ (`Iota_incidence`). "
            "2. **Divisibility**: $q_{\\mid}(d, n) = [d \\mid n] = [n \\bmod d == 0]$. "
            "3. **Absolute / Cardinal Norm**: $|x| = \\mathrm{abs}(x)$ or $|H(x; J)|$."
        ),
        "bound_section": (
            "For bitwise `|`: diagonal section $s(z) = (z, z)$ ($z \\mathbin{|} z = z$) or disjoint-bit injection $s(z) = (z, 0)$. "
            "For divisibility $d \\mid n$: unit-cofactor reflexive section $s(d) = (d, d)$. "
            "For $|x|$: non-negative branch section $s(r) = +r$ ($r \\ge 0$)."
        ),
        "bound_void": (
            "1. **For Bitwise OR `x | y`**: Drops which input (`left`, `right`, or both) supplied each `1` bit, i.e., the overlap $x \\mathbin{\\&} y$ (`primary_reading` in `Iota_incidence`) and asymmetric differences $(x \\setminus y, y \\setminus x)$. "
            "2. **For Divisibility $d \\mid n$**: The exact integer cofactor $q = n // d$ when $d \\mid n$, and the non-zero remainder $r = n \\bmod d \\in \\{1, \\dots, d-1\\}$ when $d \\nmid n$. "
            "3. **For Norm $|x|$**: The discarded sign/phase orientation $\\mathrm{sgn}(x) \\in \\{-1, 0, +1\\}$ (or unit phase $e^{i\\theta}$ in $\\langle u \\mid v \\rangle$)."
        ),
        "exaptation_from_whole": (
            "The vertical bar `|` unites **five standard mathematical notations** as instances of conditioning and union across a partition boundary: "
            "\n  1. **Bitwise OR & Inclusion-Exclusion (`Iota_incidence`)**: "
            "`primary_reading` is the intersection weight $\\mathrm{wt}(\\text{left} \\mathbin{\\&} \\text{right})$ and `further_reading` is the union weight $\\mathrm{wt}(\\text{left} \\mathbin{|} \\text{right})$, coupled via $x \\mathbin{|} y = (x \\oplus y) + (x \\mathbin{\\&} y) = x + y - (x \\mathbin{\\&} y)$. "
            "\n  2. **Exact Divisibility $d \\mid n$ (`Phi`, `phi`, `tau`, `zeta`, `mu`)**: "
            "When `n % d == 0`, the zero-remainder wrap event defines the divisor poset $d \\mid n$ ($D(n, k) = [k \\mid n]$) on which `zeta` ($\\sum_{d \\mid n}$) and `mu` ($\\sum_{d \\mid n} \\mu(n/d) f(d)$) operate. "
            "\n  3. **Comprehension & Conditional Bar $\\{y \\in K \\mid q(J; y) = q(J; x)\\}$**: "
            "Separates the carrier declaration ($y \\in K$) on the left from the equivalence constraint ($q(J; y) = q(J; x)$) on the right. "
            "\n  4. **Bra-Ket Inner-Product Seam $\\langle u \\mid v \\rangle$ (`quantum_gram_bound`)**: "
            "Contracts dual covector and state vector ($\\langle u \\mid v \\rangle = \\sum u_i v_i$, bounded by Cauchy–Schwarz $|\\langle u \\mid v \\rangle|^2 \\le \\langle u \\mid u \\rangle \\langle v \\mid v \\rangle$). "
            "\n  5. **Paired Magnitude Bars $|x|$ and Cardinality $|H(x; J)|$**: "
            "Projects away sign or element labels to emit non-negative magnitude or cardinality."
        ),
        "exaptation_to_siblings": (
            "1. In `Iota_incidence` ($|K(\\mathrm{op})|=256$), $\\mathrm{wt}(x \\mathbin{\\&} y)$ alone has fibers up to size $81$ ($U(x; J) \\le 80$); adjoining $\\mathrm{wt}(x \\mathbin{|} y)$ via `|` determines the symmetric-difference weight $\\mathrm{wt}(x \\oplus y) = \\mathrm{wt}(x \\mathbin{|} y) - \\mathrm{wt}(x \\mathbin{\\&} y)$ (`OP-CARET`) and the sum of weights $\\mathrm{wt}(x) + \\mathrm{wt}(y) = \\mathrm{wt}(x \\mathbin{|} y) + \\mathrm{wt}(x \\mathbin{\\&} y)$ (`OP-PLUS`), reducing the joint fiber to size $\\le 32$. "
            "2. In `psi`, `(x << 1) | bit` uses `|` to splice the remainder bit `bit` (`0` or `1`) into the vacated LSB of `x << 1`."
        ),
        "selective_null": (
            "1. **Bitwise OR Saturation**: For a fixed mask $m$, $x \\mapsto x \\mathbin{|} m$ is an idempotent projection clamping bit positions with $m_i = 1$ to `1`, the exact De Morgan dual of `x & (~m)`. "
            "2. **Absolute Value $|x|$**: Collapses sign reflection $x \\leftrightarrow -x$ ($|-x| - |x| = 0$), requiring `sgn(x)` to separate $\\{-r, +r\\}$ for $r > 0$."
        ),
        "countercorollary_law": (
            "**De Morgan Complement Duality Between `|` (`OR`) and `&` (`AND`)**: "
            "For all $w$-bit words $x, y$ with complement $\\sigma_w(z) = (2^w - 1) \\oplus z$: "
            "$$\\sigma_w(x \\mathbin{|} y) = \\sigma_w(x) \\mathbin{\\&} \\sigma_w(y), \\qquad \\sigma_w(x \\mathbin{\\&} y) = \\sigma_w(x) \\mathbin{|} \\sigma_w(y),$$ "
            "and under signed characters $\\chi_1, \\chi_2 \\in \\{-1, +1\\}$: "
            "$$\\chi_{H_1 \\cup H_2} = \\frac{-\\chi_1 \\chi_2 + \\chi_1 + \\chi_2 + 1}{2} = -\\,\\mathrm{multiplex\\_signed\\_character}(-\\chi_1, -\\chi_2).$$ "
            "In 7-bit ASCII, `'|'` (`0x7C` = `124` = `0b1111100`, weight 5) has complement `0x7F ^ 0x7C = 0x03` (`ETX`, End-of-Text control `0b0000011`, weight 2; `124 + 3 = 127`, `popcount = 5 + 2 = 7`), sitting 2 codes below `'~'` (`0x7E`)."
        ),
        "are_oeis": "Bitwise OR table $n \\mathbin{|} k = (n \\oplus k) + (n \\mathbin{\\&} k)$, divisibility incidence matrix $D(n, k) = [k \\mid n]$, divisor-count function $\\tau(n) = \\sum_{d \\mid n} 1$",
        "not_oeis": "Bitwise AND overlap $n \\mathbin{\\&} k = (n + k) - (n \\mathbin{|} k)$, non-divisor count $n - \\tau(n) = \\#\\{1 \\le d \\le n : d \\nmid n\\}$",
    },
    {
        "id": "OP-EQUAL",
        "filename": "OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md",
        "symbol_display": "`=` (`==`, $\\equiv$, $\\mathrm{Eq}(q)$)",
        "glyphs": ("=",),
        "name": "Relational Equality `=`, Kernel Equivalence Pair $\\mathrm{Eq}(q(J))$, Section Law $q \\circ s = \\mathrm{id}$ & Joint Agreement Fiber $H(\\Omega; x)$",
        "short_title": "Relational Equality =, Kernel Equivalence Eq(q(J)), Section Law & Joint Fiber H(Omega; x)",
        "operator_atlas_ids": "reading-relative equality (`=`), inequality complement (`!=`), kernel equivalence pair (`Eq(q)`), right-inverse section (`q(s(y)) = y`), Kernel Inclusion Law",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`kappa` (`word == codeword ^ leader`), `epsilon` (`syndrome == 0` on codewords), `Phi` (`sum_{d|n} phi(d) == n`), `zeta` & `mu` ($P \\cdot P^{-1} = I$)",
        "latin_counterparts": "`LAT-B` (Exact 7-bit complement `'=' ^ 'B' = 0x7F`), `LAT-E` (`Eq(q)` equivalence relation), `LAT-K` (Kernel pair $\\ker(C)$)",
        "bound_carrier": (
            "Pairs of occurrences $(x, y) \\in K \\times K$ under a declared reading family $q(J)$, "
            "where $\\mathrm{Eq}(q(J)) = \\{(x, y) \\in K \\times K : q(J; x) = q(J; y)\\}$ and $H(x; J) = \\{y \\in K : q(J; y) = q(J; x)\\}$."
        ),
        "bound_quotient": (
            "Reading-relative equality indicator $q_{=, J}(x, y) = [q(J; x) == q(J; y)] \\in \\{\\mathrm{False}, \\mathrm{True}\\}$, "
            "or the equivalence class $H(x; J) = [x]_{\\mathrm{Eq}(q(J))} \\subseteq K$."
        ),
        "bound_section": "Diagonal reflexive section $s_{\\Delta}(x) = (x, x) \\in \\Delta(K) \\subseteq \\mathrm{Eq}(q(J))$ (since $q(J; x) = q(J; x)$ for every $x \\in K$).",
        "bound_void": (
            "**Off-Diagonal Kernel Pair vs. Excluded Inequality**: "
            "\n  1. **Off-Diagonal Kernel Aliasing**: $\\mathrm{Eq}(q(J)) \\setminus \\Delta(K) = \\{(x, y) \\in K \\times K : x \\ne y \\text{ and } q(J; x) = q(J; y)\\}$. "
            "Whenever $|H(x; J)| > 1$, `q(J; x) = q(J; y)` holds on **distinct source occurrences** $x \\ne y$ because $q(J)$ omits the fiber coordinate $x - s(q(J; x))$ (never conflate equality of a projected reading with identity of the source occurrence). "
            "\n  2. **Excluded Inequality Complement (`!=`)**: $(K \\times K) \\setminus \\mathrm{Eq}(q(J)) = \\{(x, y) : q(J; x) \\ne q(J; y)\\}$."
        ),
        "exaptation_from_whole": (
            "1. **Equality Under a Reading Family $J$**: "
            "Two occurrences $x, y \\in K$ are equivalent under $J$ ($q(J; x) = q(J; y)$) precisely when their disagreement set $\\Sigma(x; y) = \\{j \\in J_{\\text{avail}} : q(j; y) \\ne q(j; x)\\}$ has empty intersection with $J$ (`signatures[y] & J == frozenset()`), ignoring attributes outside $J$. "
            "\n  2. **The Kernel-Inclusion Factorization Theorem**: "
            "An observable $q$ factors through a transform $F$ ($q = \\bar{q} \\circ F$) **if and only if** every pair of states equated by $F$ is also equated by $q$: "
            "$$K_F \\subseteq K_q \\iff \\mathrm{Eq}(F) \\subseteq \\mathrm{Eq}(q) \\iff \\exists!\\,\\bar{q} : \\mathrm{im}(F) \\to Y \\text{ with } q = \\bar{q} \\circ F.$$ "
            "\n  3. **Section Law ($q \\circ s = \\mathrm{id}$ alongside $s \\circ q \\ne \\mathrm{id}$)**: "
            "A section $s : Y \\hookrightarrow X$ satisfies $q(s(y)) = y$ (`=` on the quotient $Y$), while on $X$ the difference $x - s(q(x))$ is the exact section residual."
        ),
        "exaptation_to_siblings": (
            "1. On a totally ordered carrier, `=` ($a = b$, where $a - b = 0$) is the zero-difference boundary between `<` (`OP-LT`, $a - b < 0$) and `>` (`OP-GT`, $a - b > 0$). "
            "2. Its complement is `!=` (`OP-BANG` `!`), defining the excluded horizon $!H(x; J) = \\{y \\in K : q(J; y) \\ne q(J; x)\\}$. "
            "3. In `attained_value_questions(rows, position)`, `==` generates each boolean query `reading_key(readings[position]) == reading_key(label)` (`OP-QUESTION` `?`)."
        ),
        "selective_null": (
            "For any observation $C_J : K \\to Y_J$, equivalence $x \\sim_J y \\iff C_J(x) = C_J(y)$ annihilates the kernel fiber $\\ker(C_J) = \\mathrm{im}(B_J)$ ($C_J B_J = 0$). "
            "In `section_independent_calibration` ($|K|=32$), Observation 1 $\\Delta(s(0), s(2)) = s(2) - s(0)$ equates 2-element fibers across intermediate calibration sections ($|H(p)| = 2, U(x; J) = 1, E(x; J) = 30, M(x) = 31$), "
            "and adjoining Observation 2 $(\\Delta(s(0), s(1)), \\Delta(s(1), s(2)))$ resolves all 32 states to singletons ($|H(\\Omega)| = 1, U(x; J) = 0$)."
        ),
        "countercorollary_law": (
            "At the center of the `< = >` $\\leftrightarrow$ `C B A` triad, ASCII `'='` (`0x3D` = `61` = `0b0111101`, `hamming7_return(61)`: `cw = 0x2D = 45 ('-'), syn = 5, lead = 0x10 = 16`, midpoint `(60 + 62)/2`) "
            "has 7-bit complement `0x7F ^ 0x3D = 0x42` (`66` = `'B'`, midpoint `(65 + 67)/2` between `'A' = 65` and `'C' = 67`): "
            "$$\\mathtt{'='} \\;(61) \\;\\oplus\\; \\mathtt{'B'} \\;(66) = \\mathtt{0x7F} \\;(127), \\qquad \\mathrm{popcount}(61) + \\mathrm{popcount}(66) = 5 + 2 = 7.$$ "
            "On every scene $K$, $[q(J; y) == q(J; x)] \\oplus [q(J; y) != q(J; x)] = 1$."
        ),
        "are_oeis": "Identity Kronecker diagonal $\\delta_{n,k} = [n = k]$, constant reflexive diagonal $1$ per element, Bell numbers $B_n = \\sum_{k=0}^n \\left\\{n \\atop k\\right\\}$ counting equivalence relations $\\mathrm{Eq}(q)$ on $n$ elements",
        "not_oeis": "Off-diagonal unequal pair count $n(n-1)$ ($x \\ne y$ where `!=` holds on singletons), Stirling numbers of the second kind $\\left\\{n \\atop k\\right\\}$ counting $k$-fiber quotients",
    },
    {
        "id": "OP-DOT",
        "filename": "OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md",
        "symbol_display": "`.` (`U+002E` radix point & selector, $\\cdot$ inner product, `U+2062`)",
        "glyphs": (".", "⋅"),
        "name": "Radix/Decimal Point `.` (`10` Occurrences in `numeral_character_rows()`), Inner/Scalar Dot Product $\\langle u \\cdot v \\rangle$, Attribute Selector `.` & Complement `'.' ^ 'Q' == 0x7F`",
        "short_title": "Radix Point ., Bilinear Dot Product u . v, Attribute Selector & Complement '.' ^ 'Q' = 0x7F",
        "operator_atlas_ids": "scalar and inner product, positional radix decomposition, index vs. value distinction, `ISO/IEC 40314` (`<mn>` decimal separator & `U+2062`), `ISO 80000-2` (radix marker & $\\mathbf{a} \\cdot \\mathbf{b}$)",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:quantum_gram_bound",
            "interaction_constitution:maxwell_flux_bound"),
        "greek_interlocks": "`Iota_incidence` ($\\mathrm{wt}(u \\mathbin{\\&} v)$ inner overlap over $\\mathbb{F}_2$), `Gamma_overlap`, `rho` (`(b*r) // m` & `(b*r) % m` fractional radix expansion)",
        "latin_counterparts": "`LAT-Q`, `FOUNDATIONAL-Q` (7-bit complement `'.' ^ 'Q' = 0x7F`, `46 + 81 = 127`), `LAT-D` (inner dot product), `DIGIT-0`..`DIGIT-9` (`numeral_character_rows()`)",
        "bound_carrier": (
            "Unites the **four realizations of `.` / $\\cdot$**: "
            "\n  1. **The Radix / Decimal Point `.` (`0x2E = 46`, 10 occurrences in `numeral_character_rows()`)**: "
            "Separates the non-negative integer power stratum ($B^i, i \\ge 0$, floor quotient `Q`) from the negative fractional power stratum ($B^{-j}, j \\ge 1$, scaled remainder sequence $q_r = \\lfloor B^j r / m \\rfloor$) across physical constant serializations (`h`, `e`, `k`, `N_A`, `G`, `alpha`, `m_p_over_m_e`, `R_inf`, `mu_0`, `G_F`), where `numeral_character_rows()` types `'.'` as `digit_value = ('undefined', 'not-a-decimal-digit')` while retaining its 0-based string position; "
            "\n  2. **The Bilinear Inner / Scalar Dot Product `dot(u, v)` (`quantum_gram_bound` $|K|=36$, `maxwell_flux_bound` $|K|=81$, `linear_response_reading` $|K|=81$)**: "
            "Contracts two vectors $u, v$ into $u \\cdot v = \\sum_i u_i v_i$ (or Hermitian $\\langle u, v \\rangle = \\sum_i \\overline{u_i} v_i$), bounded by the Gram determinant $\\det G = (u \\cdot u)(v \\cdot v) - (u \\cdot v)^2 \\ge 0$; "
            "\n  3. **The Object / Record Attribute Selector `obj.attr`**: "
            "Selects a named projection coordinate from a structured record (`row.primary_reading`); "
            "\n  4. **ISO/IEC 40314 MathML `<mn>` Decimal Point Alongside `<mo>&#x22C5;</mo>` Center Dot & `U+2062 INVISIBLE TIMES`**: "
            "Separates `.` inside `<mn>6.62607015e-34</mn>` from an infix contraction operator `<mo>&#x22C5;</mo>`."
        ),
        "bound_quotient": (
            "1. **For Radix Point `.` (`numeral_character_rows()`)**: Splits a decimal string $s = s_{\\text{int}} \\mathbin{\\mathtt{.}} s_{\\text{frac}}$ into integer part $\\lfloor x \\rfloor$ and fractional part $\\{x\\} = x - \\lfloor x \\rfloor \\in [0, 1)$. "
            "2. **For Inner Dot Product $u \\cdot v$ (`quantum_gram_bound`, $|K|=36$)**: `primary_reading` is the Gram invariant triple `(u . u, v . v, (u . v)^2)` (or scalar work $E \\cdot J$ in `maxwell_flux_bound`)."
        ),
        "bound_section": (
            "1. **For Radix Point `.`**: Terminating canonical decimal section with no trailing redundant zeros (`'1.5'`, not `'1.500'`). "
            "2. **For Inner Dot Product $u \\cdot v$**: Collinear positive-aligned section $v = \\lambda u$ ($\\lambda \\ge 0$), where the Gram defect $(u \\cdot u)(v \\cdot v) - (u \\cdot v)^2 = 0$ vanishes identically."
        ),
        "bound_void": (
            "1. **For Radix Point `.` in `numeral_character_rows()`**: "
            "First, `'.'` has no isolated digit value (`('undefined', 'not-a-decimal-digit')`), yet dropping its index $p_{\\mathtt{.}}$ scales the significand by $10^{\\text{frac\\_len}}$. "
            "Second, a finite decimal prefix after `'.'` omits the unwritten tail remainder $r_k / m \\cdot 10^{-k}$ unless closed by a periodic reptend cycle (`142857` for $m=7$). "
            "\n  2. **For Inner Dot Product $u \\cdot v$ (`quantum_gram_bound` $|K|=36$ & `maxwell_flux_bound` $|K|=81$)**: "
            "The **transverse exterior wedge component** $u \\wedge v$ (whose squared norm is $\\det G = (u \\cdot u)(v \\cdot v) - (u \\cdot v)^2$ in `quantum_gram_bound` and Poynting cross flux $E \\times B$ in `maxwell_flux_bound`) and orthogonal rotation/sign gauge $(u, v) \\mapsto (O u, O v)$ ($|H(p)| \\in [1, 9], |H(\\Omega)| \\in [1, 4], U(x; J) \\in [0, 7]$)."
        ),
        "exaptation_from_whole": (
            "1. **7-Bit Complement Between Radix Point `.` (`0x2E = 46`) and Floor Quotient `'Q'` (`0x51 = 81`)**: "
            "`'.'` is `46 = 0b0101110` (`hamming7_return(46)`: `cw = 0x2A = 42 = '*', syn = 3, lead = 4`) and `'Q'` is `81 = 0b1010001` (`hamming7_return(81)`: `cw = 0x55 = 85 = 'U', syn = 3, lead = 4`): "
            "$$\\mathtt{'.'} \\;(46) \\;\\oplus\\; \\mathtt{'Q'} \\;(81) = \\mathtt{0x7F} \\;(127), \\qquad 46 + 81 = 127, \\qquad \\mathrm{popcount}(46) + \\mathrm{popcount}(81) = 4 + 3 = 7.$$ "
            "`Q(x) = b x // m` extracts the integer quotient before the radix point, while `.` opens the fractional remainder expansion ($b x / m = Q(x) \\mathbin{\\mathtt{.}} d_1 d_2 d_3 \\dots$). "
            "Moreover, `'.'` (`46`) sits one bit-2 flip from `'*'` (`42 = 0b0101010`), placing both in the same `[7,4,3]` Hamming coset (`cw = 0x2A`). "
            "\n  2. **Lagrange–Gram Identity ($u \\cdot v$ Alongside $u \\wedge v$)**: "
            "In `quantum_gram_bound` ($|K|=36$), $(u \\cdot u)(v \\cdot v) = (u \\cdot v)^2 + |u \\wedge v|^2$, where the transverse defect $|u \\wedge v|^2 = \\det G$ is returned in `further_reading` (`(u . v, det_G, u, v)`). "
            "\n  3. **Float-Free Golden-Ratio Beatty–Wythoff Partition & Spine-$\\times$-Midy Reptend Quadrature Across `.`**: "
            "Evaluating the irrational slope $\\varphi = (1 + \\sqrt{5})/2$ across the radix point requires zero floating-point arithmetic: the lower Wythoff floor $\\lfloor n\\varphi \\rfloor$ equals the greatest integer $k \\ge n$ satisfying $(2k - n)^2 < 5n^2$, paired with $\\lfloor n\\varphi^2 \\rfloor - \\lfloor n\\varphi \\rfloor = n$. "
            "For rational composite reptends across `.`, at $(m = 57 = 3 \\times 19,\\, b = 10)$ the period-$18$ remainder orbit $r_s = 10^s \\bmod 57$ holds a constant $\\bmod\\,3$ spine $r_s \\equiv 1 \\pmod 3$ alongside a $\\bmod\\,19$ Midy half-turn $(r_s \\bmod 19) + (r_{s+9} \\bmod 19) = 19$ ($F = 503$, $g_{\\mathrm{NOT}} = 252$ unattained gaps)."
        ),
        "exaptation_to_siblings": (
            "1. In `numeral_character_rows()` (165 rows), the 10 occurrences of `'.'` partition each decimal string into integer digits ($10^k, k \\ge 0$) and fractional digits ($10^{-k}, k \\ge 1$), working alongside `'e'` (exponent shift) and `'-'` (sign) so the exact rational value is reconstructed without floating-point rounding. "
            "2. In `maxwell_flux_bound` ($|K|=81$), `primary_reading` `(E . J, E^2 + B^2)` pairs with `further_reading` `(E x B, E, B)`."
        ),
        "selective_null": (
            "1. **Orthogonal Null (`u . v = 0`)**: For fixed nonzero $u$, $v \\mapsto u \\cdot v$ annihilates the $(n-1)$-dimensional orthogonal complement $u^\\perp = \\{v : u \\cdot v = 0\\}$. In `maxwell_flux_bound`, when $J \\perp E$ or $J = 0$, ohmic work $E \\cdot J = 0$ vanishes while transverse Poynting flux $E \\times B \\ne 0$ propagates. "
            "2. **Integer-Lattice Null**: Taking the fractional part $\\{x\\} = x - \\lfloor x \\rfloor = x \\bmod 1$ annihilates the integer lattice $\\mathbb{Z}$."
        ),
        "countercorollary_law": (
            "$$\\mathtt{'.'} \\;(\\mathtt{0x2E} = 46 = \\mathtt{0b0101110}) \\;\\oplus\\; \\mathtt{'Q'} \\;(\\mathtt{0x51} = 81 = \\mathtt{0b1010001}) = \\mathtt{0x7F} \\;(127),$$ "
            "with `hamming7_return(46) = (0x2A '*', syn=3, lead=4)` and `hamming7_return(81) = (0x55 'U', syn=3, lead=4)`, so their `[7,4,3]` codewords also flip (`'*' ^ 'U' = 0x7F`) with shared syndrome `3`."
        ),
        "are_oeis": "Multiplicative order $\\mathrm{ord}_p(10)$ giving the decimal period after `.` for $1/p$ ($\\gcd(p, 10) = 1$), cyclic 6-digit reptend $142857$ after `0.` in $1/7 = 0.\\overline{142857}$",
        "not_oeis": "Regular $10$-smooth denominators $2^a 5^b$ where the decimal tail after `.` terminates to `0`, transverse wedge defect $\\lvert u \\wedge v\\rvert^2 = \\det G$ nulled by collinear $u \\cdot v$",
    },
    {
        "id": "OP-SEMICOLON",
        "filename": "OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md",
        "symbol_display": "`;` (`U+003B` stratum separator $U(x; J)$, $\\Delta_F(L; N)$, STEP `;`)",
        "glyphs": (";",),
        "name": "Semicolon `;` — Scene Header Seam, Conditioning Stratum Separator $U(x; J)$ / $\\Delta_F(L; N)$, Sequential Composition & Complement `';' ^ 'D' == 0x7F`",
        "short_title": "Scene Header Seam, Conditioning Stratum Separator U(x; J), Stage Composition & ';' ^ 'D' = 0x7F",
        "operator_atlas_ids": "parameter/stratum conditioning separator $f(x; \\theta)$, sequential statement composition $S_1 ; S_2$, placed difference separator $\\Delta_F(L; N)$, `ISO/IEC 40314` (`<mfenced separators=\";\">`), `ISO 10303-21` (STEP `;` record terminator)",
        "primary_scenes": (
            "magnetic:nonlinear_feedforward_composes",
            "interaction_constitution:join_projection_order",
            "magnetic:section_independent_calibration"),
        "greek_interlocks": "`Delta` ($\\Delta_F(L; N)$ basepoint-increment stratum split), 9-slot code-matrix scene projection, `kappa` ($\\kappa(s; y(1); y(2))$)",
        "latin_counterparts": "`LAT-D` (7-bit complement `';' ^ 'D' = 0x7F`, `59 + 68 = 127`), `OP-COMMA` (`,`, intra-stratum separator), `OP-COLON` (`:`, key-value / ratio binder)",
        "bound_carrier": (
            "Unites the **four realizations of `;` (`0x3B = 59`)**: "
            "\n  1. **Scene Header Boundary**: Separates the ambient scene declaration (`Slot 0: SCENE = K`) from internal coordinates in the 9-slot scene grammar; "
            "\n  2. **Argument-from-Parameter Stratum Separator in $U(x; J)$, $E(x; J)$, and $\\Delta_F(L; N)$**: "
            "Separates the state/basepoint ($x \\in K$ or $L$) on the left from the reading subset ($J \\subseteq I$) or perturbation direction ($\\Delta L = N$) on the right—preventing a comma from conflating a point with a tangent step or attribute subset; "
            "\n  3. **Sequential Composition & Block-Matrix Row Break (`S_1 ; S_2` and `[A, B; C, D]`)**: "
            "In `nonlinear_feedforward_composes` ($|K|=30$) and `join_projection_order` ($|K|=5$, $3 \\times 3 = 9$ marginal grid, $|N(\\mathfrak R)| = 4$ forbidden pairs), encodes ordered stage composition $F_2 \\circ F_1$ where $S_1$'s output feeds $S_2$'s basepoint; "
            "\n  4. **ISO 10303-21 (STEP `#id = ENTITY(...);`) & ISO/IEC 40314 (MathML `&entity;` / `<mfenced separators=\";\">`)**: "
            "Terminates entity records in STEP and separates stratified tuple fields in MathML."
        ),
        "bound_quotient": (
            "1. **In `nonlinear_feedforward_composes` ($|K|=30$)**: `primary_reading` is the composite two-stage increment $\\Delta(g \\circ f)(x; dx) = g(f(x + dx)) - g(f(x))$ across the `;` stage boundary. "
            "2. **In `join_projection_order` ($|K|=5$)**: `primary_reading` is the ordered two-step operation output (`project_then_join` alongside `join_then_project`, with $|N(\\mathfrak R)| = 4$ forbidden pairs on the $3 \\times 3 = 9$ marginal grid)."
        ),
        "bound_section": (
            "1. **In `nonlinear_feedforward_composes`**: Zero-increment section $dx = 0$ ($\\Delta_F(x; 0) = 0$) or affine stage section where $\\Delta^2 g = 0$. "
            "2. **In `join_projection_order`**: Commuting zero-defect section where `project_then_join == join_then_project` (`defect == 0`)."
        ),
        "bound_void": (
            "1. **For Composite Stage Evaluation across `;` (`nonlinear_feedforward_composes`, $|K|=30$)**: "
            "The **intermediate interface state and first-stage increment** $(f(x), \\Delta_f(x; dx))$ at the `;` seam (`further_reading`, resolving $|H(p)| \\in [1, 2], U(x; J) \\in [0, 1]$ to singletons $|H(\\Omega)| = 1, U(x; J) = 0$). "
            "\n  2. **For Stratum Flattenings (Replacing `;` with `,`)**: "
            "Flattening $U(x; J)$ or $\\Delta_F(L; N)$ into a flat tuple $(x, J)$ or $(L, N)$ drops the tangent-bundle / conditioning stratification (that $N$ is anchored at basepoint $L$, and $J$ acts on $K$)."
        ),
        "exaptation_from_whole": (
            "1. **Punctuation Hierarchy `,` (`0x2C`) < `:` (`0x3A`) < `;` (`0x3B`) & 7-Bit Complement**: "
            "Under `0x7F ^ c`, the five consecutive ASCII operators `':', ';', '<', '=', '>'` (`58..62`) map in reverse order onto `'E', 'D', 'C', 'B', 'A'` (`69..65`). "
            "Specifically, `';'` (`59 = 0b0111011`, `hamming7_return(59) = (0x33 = 51 = '3', syn=4, lead=8)`) satisfies: "
            "$$\\mathtt{';'} \\;(59) \\;\\oplus\\; \\mathtt{'D'} \\;(68) = \\mathtt{0x7F} \\;(127), \\qquad 59 + 68 = 127, \\qquad \\mathrm{popcount}(59) + \\mathrm{popcount}(68) = 5 + 2 = 7.$$ "
            "\n  2. **Why Placed-Difference Composition Requires `;` (`nonlinear_feedforward_composes`)**: "
            "In $\\Delta(G \\circ F)(L; N) = \\Delta_G\\bigl(F(L);\\, \\Delta_F(L; N)\\bigr)$, when $G$ is nonlinear, $\\Delta_G$ cannot be evaluated on $\\Delta_F(L; N)$ alone: it requires basepoint $F(L)$ to the left of `;` and step $\\Delta_F(L; N)$ to the right of `;`."
        ),
        "exaptation_to_siblings": (
            "Separating strata with `;` allows `,` (`OP-COMMA`) to remain unambiguous as the intra-stratum tuple builder $(x(1), x(2))$ on the left of `;` and the reading-set builder $(j_1, j_2)$ on the right of `;`, while key-value binding `k: v` stands on `:` (`OP-COLON`)."
        ),
        "selective_null": (
            "In `nonlinear_feedforward_composes` ($|K|=30$), when the outer stage $g$ is purely linear ($g(y) = a y$), basepoint dependence on $F(L)$ to the left of `;` in $\\Delta_g(F(L); \\Delta_f(L; N)) = a\\,\\Delta_f(L; N)$ vanishes ($\\partial_{F(L)} \\Delta_g = 0$); "
            "when $g(y) = y^2$ is quadratic, the bilinear cross-term $2\\,F(L)\\,\\Delta_f(L; N)$ couples both sides of `;` non-trivially."
        ),
        "countercorollary_law": (
            "**The Extended 6-Element Consecutive ASCII Complement Ladder (`'9' : ; < = >` $\\leftrightarrow$ `F E D C B A`)**: "
            "$$\\begin{aligned} "
            "\\mathtt{'9'}\\;(57) \\oplus \\mathtt{'F'}\\;(70) &= 127, & "
            "\\mathtt{':'}\\;(58) \\oplus \\mathtt{'E'}\\;(69) &= 127, & "
            "\\mathtt{';'}\\;(59) \\oplus \\mathtt{'D'}\\;(68) &= 127, \\\\ "
            "\\mathtt{'<'}\\;(60) \\oplus \\mathtt{'C'}\\;(67) &= 127, & "
            "\\mathtt{'='}\\;(61) \\oplus \\mathtt{'B'}\\;(66) &= 127, & "
            "\\mathtt{'>'}\\;(62) \\oplus \\mathtt{'A'}\\;(65) &= 127. "
            "\\end{aligned}$$ "
            "Every code in `57..62` (`'9', ':', ';', '<', '=', '>'`) is the exact 7-bit bitwise complement of `70..65` (`'F', 'E', 'D', 'C', 'B', 'A'`)."
        ),
        "are_oeis": "Catalan numbers $C_n = \\frac{1}{n+1}\\binom{2n}{n}$ counting multi-stage composition bracketings across `;`, dyadic slice lengths $L(s) = (s+2)2^{s-1}$ separated by `;`",
        "not_oeis": "Ordered Bell (Fubini) numbers $F_n = \\sum_{k=0}^n k! \\left\\{n \\atop k\\right\\}$ counting stratified weak orderings separated by `;` alongside intra-stratum ties `,`",
    },
    {
        "id": "OP-UNDERSCORE-SCRIPT",
        "filename": "OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md",
        "scene_rows": {
            "An additive quotient with a section gives": "Distinct strings can share a case label. A section selects a spelling for each attained label. That choice leaves the other spellings in its fibre, just as decoding a codeword leaves the role of the underscore unresolved.",
            "- **Mathematical Insight (": r"""- **Mathematical Insight (`OP-UNDERSCORE-SCRIPT`)**: `'_'` (`95`, weight 6, decoding to `0x7F`) complements `' '` (`32`, weight 1, decoding to `0x00`), a code-level complement. Indexing, exponentiation, a placeholder and a token boundary are distinct grammatical roles; covariance or contravariance requires a transformation law, not simply placement above or below.""",
            "| **`OP-UNDERSCORE-SCRIPT`": r"""| **`OP-UNDERSCORE-SCRIPT`** | Conflates unfilled template slot `____` with numeric `0` and strips upright-vs.-italic subscript posture; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); separates index roles (`x_i`), exponents (`x^n`), and placeholders in the declared grammar. |""",
        },
        "domain_description": r"""The codeword identifies a row. The use of the mark in each expression distinguishes the six roles below.

- Subscripts locate elements or qualify a symbol; superscripts can indicate indices, exponents or other roles. In tensor notation the transformation law determines covariance and contravariance.
- The template `____` marks an available argument slot. In the displayed equilibrium record $Q^*=(1,5,\text{\_\_\_\_},4,1/2,0,(4,8),0.5)$ the separate balance $E(h)=my(h)-d=0$ does not make the slot the number zero. In a numeral record it can name an as-yet-unsupplied relational description.
- A MathML `<msub>` tree retains scope and the index. Removing it can identify different parses. Upright descriptive qualifiers and italic indices are distinct conventions; see [Presentation](../PRESENTATION/PRESENTATION_DOSSIER.md).
- In a declared programming grammar `passive_storage_balance` can be one identifier, while spaces can separate tokens. This role is not derived from the two ASCII codes being complements. The [notation linter](https://github.com/TheCosmicPattern/mathlint) keeps code points, source positions and normalized identifiers separately.

The actual 117-state alphabet table tests case-family versus inscription. Its refinement is not a test of all the subscript or tensor roles above. The passive-storage and calibration scenes illustrate genuine balance and reference differences.
""",
        "symbol_display": "`_` (`U+005F`, Subscript $x(1)$, Template Slot `____`, `'_' ^ ' ' == 0x7F`)",
        "glyphs": ("_",),
        "name": "Underscore `_` — Subscript Coordinate $x(1)$, Unfilled Template Slot `____` vs. Numeric Zero `0`, Identifier Connector & Complement `'_' ^ ' ' == 0x7F`",
        "short_title": "Subscript x(1), Unfilled Template Slot ____, Identifier Binder & '_' ^ ' ' = 0x7F",
        "operator_atlas_ids": "index vs. value distinction (`x_i`), occurrence vs. state distinction, `FOUNDATIONAL-UNDERSCORE`, `[8,4,4]` script constraints (`1100, 1101, 1110`), `ISO/IEC 40314` (`<msub>`, `<msup>`, `<msubsup>`), `ISO 80000-2` (upright descriptive subscripts vs. italic index subscripts)",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:passive_storage_balance",
            "magnetic:section_independent_calibration"),
        "greek_interlocks": "`nu_p` ($p$-adic valuation subscript $p$), `Gamma_overlap`, `Iota_incidence`, `Delta_nu_Cs` ($\\Delta\\nu_{\\mathrm{Cs}}$)",
        "latin_counterparts": "`FOUNDATIONAL-UNDERSCORE`, `CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`, `CONCEPT-EQUIPOISE`, `CONCEPT-INDEX` ($x_i$ subscript indexing), `LAT-K` (`K_cd`), `LAT-G` (`G_F`), `LAT-M` (`m_p_over_m_e`), ASCII Space `' '` (`0x20 = 32`, `'_' ^ ' ' = 0x7F`)",
        "bound_carrier": (
            "Unites the **six primary realizations of `_` (`0x5F = 95`)** (cross-linked with [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md)): "
            "\n  1. **Spatial Syntax Displacement 4 — Subscript Index `x(1)` as Covariant Occurrence Coordinate**: "
            "In 2D mathematical notation, vertical subscripts (`_`) are pushed downward from the horizontal baseline by three `[8,4,4]` syntactic constraints: `1100` (indexing does not alter the entity's identity), `1101` (preserves exact discrete step precision), and `1110` (acts as a coordinate/witness slot rather than a truth assertion), pairing orthogonally with upward superscripts `^` (`1000..1011`, order/scale/exponent); "
            "\n  2. **Unfilled Template Slot `____` vs. Numeric Zero `0`**: "
            "At equilibrium $Q^* = (1, 5, \\text{'\\_\\_\\_\\_'}, 4, 1/2, 0, (4, 8), 0.5)$, the 4-underscore token `'____'` explicitly marks an **unfilled template slot** (holding centered zero discrepancy $E(h) = m y(h) - d = 0$) rather than an unrecorded whitespace `' '` or the scalar number `0`, mirroring the 4 open extension bits in higher-width code lift ($A(r) \\to A(r+1)$); "
            "\n  3. **Relational Description Slot `____` in Numeral Typing**: "
            "In `(Cardinal Quantity, Ordinal Position, Relational Description Slot ____)`, `'____'` holds the open argument slot where a numeral's descriptive target is explicitly supplied; "
            "\n  4. **Mathematical Subscript / Index Binder (`x_i`, `H(x; J)`, `U(x; J)`, `nu_p`, `K_cd`, `G_F`, `Delta_nu_Cs`, `R_inf`, `mu_0`)**: "
            "Binds a symbol stem on the left of `_` to its scene index, prime modulus, or descriptive qualifier on the right (`<msub>` in MathML); "
            "\n  5. **ISO 80000-2 Upright Descriptive Subscripts vs. Italic Index Subscripts**: "
            "Separates upright descriptive qualifiers ($k_{\\mathrm{B}}, N_{\\mathrm{A}}, K_{\\mathrm{cd}}, G_{\\mathrm{F}}, \\Delta\\nu_{\\mathrm{Cs}}, m_{\\mathrm{e}}, m_{\\mathrm{p}}$) from italic running indices ($x_i, y(h), c_j, \\nu_k$), preventing `K_cd` from being read as $K \\cdot c \\cdot d$; "
            "\n  6. **Identifier & File-Substrate Connector**: "
            "Joins multi-word operational identifiers (`passive_storage_balance`, `UNDERSCORE_DOSSIER.md`) across token boundaries without breaking at ASCII space `' '` (`0x20`)."
        ),
        "bound_quotient": (
            "1. **For Subscript Binding `stem_sub` (`<msub>`)**: Projects `(stem, sub)` onto the indexed coordinate $q_{\\text{sub}}(\\text{stem})$ at seat `sub`. "
            "2. **For Unfilled Template Slot `____` at $Q^*$**: Evaluates to the centered zero-discrepancy balance $E(h) = m y(h) - d = 0$ without collapsing the open slot to scalar `0`."
        ),
        "bound_section": (
            "1. **For Subscript Binding `stem_sub`**: Principal/ground-index section (`sub = 0` or `s(0)` in `section_independent_calibration`). "
            "2. **For Unfilled Template Slot `____`**: Balanced midpoint section $Q^* = (1, 5, \\text{'\\_\\_\\_\\_'}, 4, 1/2, 0, (4, 8), 0.5)$."
        ),
        "bound_void": (
            "1. **When Subscripts Are Stripped or Flattened (`stem_sub -> stem + sub`)**: "
            "Collapsing `x_i` to `xi` or `K_cd` to `Kcd` destroys the two-level AST depth (`<msub>`), causing homograph collisions (`nu_p` $p$-adic valuation vs. $\\nu \\cdot p$; `m_e` electron mass vs. $m \\cdot e$). "
            "\n  2. **For Unfilled Template Slot `____` at $Q^*$**: "
            "The internal balanced circulation modes (`cycle_flux_return`: $(1,1,1)$ loop flux whose vertex boundary sums to zero) that remain unseparated until `further_reading` is queried."
        ),
        "exaptation_from_whole": (
            "1. **7-Bit Hardware All-Ones vs. All-Zeros Involution (`'_' ^ ' ' == 0x7F`)**: "
            "In 7-bit ASCII, `' '` (Space, `0x20 = 32 = 0b0100000`, Hamming weight 1) and `'_'` (Underscore, `0x5F = 95 = 0b1011111`, Hamming weight 6) are exact bitwise complements under `0x7F`: "
            "$$\\mathtt{'\\_'} \\;(95 = \\mathtt{0b1011111}) \\;\\oplus\\; \\mathtt{'\\ '} \\;(32 = \\mathtt{0b0100000}) = \\mathtt{0x7F} \\;(127 = \\mathtt{0b1111111}), \\qquad \\mathrm{popcount}(95) + \\mathrm{popcount}(32) = 6 + 1 = 7.$$ "
            r"""   Under some grammars a space separates tokens, while an underscore binds them or marks a slot. An exact complement of the character codes does not prove a corresponding operation on parsed values.
  2. **Orthogonal Vertical Units (Superscript `x^1` vs. Subscript `x_1`)**: Under the `[8,4,4]` syntactic partition, horizontal adjacency (`0001..0011`) and the fraction bar (`0100..0111`) occupy the baseline and its horizontal split, leaving vertical displacements (`+1` superscript `1000..1011`; `-1` subscript `1100..1110`) to mark distinct syntactic roles in the declared chart; the chart itself does not prove a tensor transformation law."""
        ),
        "exaptation_to_siblings": (
            "Works in tandem with [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md) (`FOUNDATIONAL-UNDERSCORE`), `^` (`OP-CARET`, superscript `<msup>` and XOR) to form `<msubsup>` ($x_i^k$, $H(x; J)$, $V(m; d, x, h)$), and `CONCEPT-INDEX` (`[]` indexing) to distinguish subscripted family parameters $H(x)$ from bracketed reading arguments $[J]$."
        ),
        "selective_null": (
            "In `passive_storage_balance` ($|K|=25$) and `section_independent_calibration` ($|K|=32$), shifting the reference subscript $s(0) \\mapsto s(1)$ adds a constant gauge offset that is canceled by the difference coboundary $\\Delta(s(0), s(2)) - (\\Delta(s(0), s(1)) + \\Delta(s(1), s(2))) = 0$."
        ),
        "countercorollary_law": (
            "$$\\mathtt{'\\_'} \\;(\\mathtt{0x5F} = 95) \\;\\oplus\\; \\mathtt{'\\ '} \\;(\\mathtt{0x20} = 32) = \\mathtt{0x7F} \\;(127), \\qquad "
            "\\mathrm{hamming7\\_return}(95) = (\\mathtt{0x7F} = 127,\\, \\mathrm{syn}=6,\\, \\mathrm{lead}=32), \\qquad "
            "\\mathrm{hamming7\\_return}(32) = (\\mathtt{0x00} = 0,\\, \\mathrm{syn}=6,\\, \\mathrm{lead}=32).$$ "
            "`'_'` (`95`) decodes to the all-ones `[7,4,3]` codeword `0x7F = 127`, while `' '` (`32`) decodes to the all-zeros `[7,4,3]` codeword `0x00 = 0`, sharing the single-bit error leader `32 = 0x20`."
            "\n\n"
            r"""### When do different spacings first yield the same sum?

In radix b≥2 take n copies of the digit 1. At each internal gap choose whether to put a space. Read each maximal block as a base-b integer, then add the block values. There are $2^{n-1}$ ordered ways to place spaces for n≥1. For example `1 111` and `111 1` have equal sums, while `11 11` has a different sum. Does the sum determine at least the unordered multiset of block lengths?

Let $c_i$ be the number of blocks longer than i, i≥0. Then c is a finite nonincreasing sequence of nonnegative integers, $\sum c_i=n$, and the sum is $\sum c_i b^i$. Every such sequence corresponds to one multiset: the number of blocks of length j is $c_{j-1}-c_j$.

For two multisets with equal n, put $e_i=c_i-d_i$. Their sums agree iff the integer polynomial $E(X)=\sum e_i X^i$ has the factor $b-X$. Writing $E(X)=(b-X)Q(X)$ gives $e_i=bq_i-q_{i-1}$ with $q_{-1}=0$ and finitely many nonzero integer q's; equal n is exactly $\sum q_i=0$. This describes every rival, subject to the actual nonincreasing count sequences.

**The first collision between different multisets occurs at n=2b+4, and is unique there up to exchanging the two multisets.** For the lower bound, orient a nonzero Q so its first nonzero coefficient is positive. Let j be its first negative coefficient. Since q eventually ceases to be negative, there is a later k with $e_k\ge1$; hence $c_j\ge c_k\ge1$. As $q_{j-1}\ge0$, $d_j=c_j-bq_j+q_{j-1}\ge b+1$. If j≥2, then n≥3(b+1)>2b+4. If j=1, $q_0\ge1$ gives $d_1\ge b+2$, so n≥2(b+2).

At equality we must have $d_0=d_1=b+2$ and all later d's zero. The bound then forces $q_0=1, q_1=-1, c_1=1$; $c_0=2b+2$ and the remaining digit requires $c_2=1$ and all later c's zero. Thus the two multisets are b+2 blocks of length 2, or one length-3 block and 2b+1 length-1 blocks. Their sums agree at $(b+1)(b+2)$, proving existence and uniqueness.

Before this threshold the partition number p(n) counts distinct sums; at the threshold the count is p(n)−1. At radix ten, 24 ones are needed for the first multiset collision: twelve `11` blocks versus one `111` and twenty-one single ones, each summing to 132. Moving the same blocks had already lost spatial order at smaller n. Thus exact recovery of the **sum**, of the lengths, and of actual space positions are three different tasks. Changing reader, alphabet or block constraints changes the question.

**What if the reader retains the first r width counts as well as the sum?** For r≥0 let the reading be $(n,\sum c_i b^i,c_0,\ldots,c_{r-1})$. Its first multiset collision is exactly

$N_b(r)=\min\{r(2b+2)+2b+4,\ r(2b+1)+3(b+1)\}.$

To prove this, equal retained counts force $q_i=0$ for i<r. Orient Q as above; let k≥r be its first nonzero index and j>k its first negative index. Again $c_j\ge1$ and $d_j\ge b+1$. If j=k+1 then $d_j\ge b+2$, $d_k\ge b+2$ and $c_k=d_k+bq_k\ge2b+2$. Thus each of the k common prefix counts is at least 2b+2 and the remaining d-counts sum to at least 2b+4. If j≥k+2 the first three d-counts from k onwards are at least b+1, and $c_k\ge2b+1$; the lower bound is then $k(2b+1)+3(b+1)$. Both bounds increase with k.

Both are attained at k=r: prepend r common counts of 2b+2 to the tails $(2b+2,1,1)$ and $(b+2,b+2)$, or r common counts of 2b+1 to the tails $(2b+1,b,1,1)$ and $(b+1,b+1,b+1)$. The respective differences arise from $Q=X^r(1-X)$ and $Q=X^r(1-X^2)$, so each pair agrees on n, the sum and every retained count.

The mechanisms exchange precedence at r=b−1. At radix ten, retaining the block count delays the first collision from 24 to 46 ones; the two mechanisms meet at nine retained counts (222 ones). The effect of an additional observation is therefore not a fixed increment: the first r width counts change which rival construction can emerge earliest. This is an exact recovery threshold for unordered widths, not for the order of the blocks.


### What can the spaces and digits discern together?

Let $d_1,\ldots,d_n$ be **any** digit occurrences in an integer radix $b\ge2$, with $0\le d_i<b$. Reading each maximal unspaced block as an integer and adding, put $g_i=1$ for the unspaced gap between $d_i,d_{i+1}$ and zero for a space. The entire sum is

$$S(g)=\sum_{i=1}^n d_i+(b-1)\sum_{1\le i\le j<n}d_i b^{j-i}\prod_{h=i}^{j}g_h.$$

A digit with $t$ further marks in the same block contributes $d_i b^t=d_i[1+(b-1)\sum_{k=0}^{t-1}b^k]$; every term occurs exactly when its intervening gaps are unspaced. Thus the actual digit weights, the contiguous stretches and the evaluation rule determine every coefficient jointly. The earlier equal-one scene is the case $d_i=1$.

For a nonempty set $A$ of varied gaps, keep all other gaps fixed. Write $a=\min A$, $z=\max A$, and let $L,M$ count the consecutive fixed unspaced gaps just before $a$ and after $z$. The alternating difference $D_A S$ (sign $(-1)^{|A|-\sum_{i\in A}g_i}$ over the $2^{|A|}$ assignments to $A$) is zero if there is a fixed space strictly between $a,z$. Otherwise it equals

$$D_A S=(b-1)b^{z-a}\left(\sum_{i=a-L}^{a}d_i b^{a-i}\right)(1+b+\cdots+b^M).$$

Indeed only monomials containing every varied gap survive, and their contiguous intervals must cover $[a,z]$. Their endpoint extensions are independent exactly within the two indicated unspaced runs. For five ones, varying gaps 1, 3 and 4 gives $(b-1)b^3$ if gap 2 is unspaced and zero if it is spaced. For arbitrary digits, even with every intervening gap unspaced, the left weighted sum can vanish. Thus neither unchanged positions nor a zero joint effect can be interpreted without the actual marks. Moving a space in `1 111` to obtain `111 1` still preserves the sum, even though each individual toggle changes it.

**Can changes of spaces reveal an unknown radix and the hidden digits?** Read the all-spaced sum $T$ and the sums after opening each individual gap. Write $A_i=S(\{i\})-T$. For adjacent gaps $i,i+1$ also read their joint opening and subtract the two separate effects, obtaining $B_i=S(\{i,i+1\})-S(\{i\})-S(\{i+1\})+T$. The polynomial gives

$$A_i=(b-1)d_i,\qquad B_i=b A_i.$$

If even one $A_i\ne0$ with $i\le n-2$, its adjacent joint reading identifies $b=B_i/A_i$. The other single-gap readings recover every $d_i$ except the last by division by $b-1$; the all-spaced sum recovers the last. Check that these are actual admissible digits in the recovered radix. No longer stretches need be observed. For example, three hidden digits give $T=8$, separate gap changes $4,6$, and a combined increase of $22$; the induced joint effect is $12$, giving radix $3$ and digits $(2,3,3)$ **which are not admitted** at radix three. By contrast $T=5$, changes $4,2$ and combined increase $18$ give joint effect $12$, radix three, digits $(2,1,2)$ and a genuine realization.

If every $A_i$ with $i\le n-2$ vanishes, the early digits are all zero. The *entire* family of spacings then gives only $T+A_{n-1}g_{n-1}$. All remaining admissible radices are exactly the integers $b\ge2$ such that $d_{n-1}=A_{n-1}/(b-1)$ and $d_n=T-d_{n-1}$ are integers in $[0,b-1]$. When there is only one digit, only its value $T$ is read and every radix $b>T$, $b\ge2$, is admitted. Thus full reading of all spacings sometimes identifies the reader as well as the marks, and sometimes cannot. Leading zeroes are doing mathematical work here. This is an exact contextual grammar calculation, not a law of all natural-language spaces. See [the presentation review skill](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) for its participation in assessing other presentations.

### Can irregular spacing observations discern the radix itself?

Suppose only selected gap configurations are recorded, each on the same unknown digit occurrences. Let $\ell_{ji}$ count the consecutive unspaced gaps immediately after occurrence $i$ in record $j$. Write $S_j=\sum_i b^{\ell_{ji}}d_i$. No all-spaced reading, isolated gap, consecutive record order or known radix is required.

If some recorded sums differ, every admissible radix has $b-1$ dividing the positive greatest common divisor $D$ of the recorded differences: every place weight equals 1 modulo $b-1$. For each divisor $e\mid D$, set $b=e+1$ and retain exactly the simultaneous digit assignments $0\le d_i<b$ satisfying the actual equations for all records. The number at that radix is the coefficient of $\prod_j z_j^{S_j}$ in
$$\prod_{i=1}^{n}\left(\sum_{d=0}^{b-1}\prod_j z_j^{d b^{\ell_{ji}}}\right).$$
Expansion chooses one digit for each occurrence across every record, so the coefficient counts precisely the joint realizations, not independent choices in different records.

For three unknown digits, joining the first gap alone gives 9 and joining the last alone gives 7. The difference 2 allows only radices 2 and 3. Radix 2 cannot produce 9 (its largest possible reading here is 4). At radix 3, $3d_1+d_2+d_3=9$ and $d_1+3d_2+d_3=7$ imply $d_1=d_2+1$; the digit bounds give exactly $(2,1,2)$. These two partial readings discern both the radix and every digit.

If every sum equals $T$, the admissible scene is different. For any $b>T$, a digit with a nonzero exponent in even one record must be zero, since a positive such digit contributes at least $b$. Let $f$ count occurrences whose exponents are zero in every record (the final occurrence ensures $f\ge1$). Every sufficiently large radix admits exactly $\binom{T+f-1}{f-1}$ assignments: the remaining digits freely compose $T$. Thus equality of all records cannot discern the radix, even from many spacings. Every smaller radix can still be examined by the same coefficient. The actual distribution of gaps determines which occurrences remain discernible, not just the quantity of observations."""
        ),
        "are_oeis": "Positive integer subscript indices $n \\in \\mathbb{Z}_{>0} = \\{1, 2, 3, \\dots\\}$, non-negative subscript indices $n \\in \\mathbb{N} = \\{0, 1, 2, \\dots\\}$ including ground index $0$",
        "not_oeis": "Constant zero sequence $0, 0, 0, \\dots$ (distinct from the unfilled template slot `____`)",
    })


# ============================================================================
# 1b. BESPOKE `[8,4,4]` 16-ROW OPERATOR NULL-CAPABILITY & 2D SYNTAX RENDERER
# ============================================================================

_CLEAN_16_OPERATOR_NULL_ROWS: tuple[tuple[int, str, str], ...] = (
    (
        0x00,
        "Cannot originate operand payload independently (`1.2`: an unapplied operator carries zero autonomous state)",
        "**Channel 5 (Lower Frame)**: Ground-zero unapplied operator mask (`0000`, wt `0`)",
    ),
    (
        0x17,
        "Cannot occupy horizontal glyph width under direct juxtaposition (`3.2`: zero-ink gap between `3` and `x`)",
        "**Channel 1 (Adjacency `3x`)**: Implicit product `U+2062` (`0x17 ^ 0x2B ^ 0x3C = 0x00`)",
    ),
    (
        0x2B,
        "Cannot distinguish function application from scalar multiplication by adjacency alone (`2.4`: `f(x)` vs. `3x`)",
        "**Channel 1 (Adjacency `3x`)**: Type-dispatched juxtaposition (`U+2061` vs. `U+2062`)",
    ),
    (
        0x3C,
        "Cannot merge distinct operand types across implicit product (`3.1`: coefficient `3` and variable `x` stay typed)",
        "**Channel 1 (Adjacency `3x`)**: Typed monomial binding (`<mn>3</mn><mo>&#x2062;</mo><mi>x</mi>`)",
    ),
    (
        0x4D,
        "Cannot self-declare carrier domain across dividend and divisor (`1.1`: separates upper numerator from lower modulus)",
        "**Channel 2 (Horizontal Vinculum)**: Stacked fraction $\\frac{\\text{Top}}{\\text{Bottom}}$ (`0x4D ^ 0x5A ^ 0x66 ^ 0x71 = 0x00`)",
    ),
    (
        0x5A,
        "Cannot erase the zero-divisor boundary singularity $a / 0$ (`1.4`: preserves explicit `Den != 0` domain guard)",
        "**Channel 2 (Horizontal Vinculum)**: Singular denominator fence (`0/0` vs. `a/0` vs. regular ratio)",
    ),
    (
        0x66,
        "Cannot fix absolute scale between reciprocal curvature $\\kappa$ and radius $R$ (`4.1`: $\\kappa \\cdot R = 1$)",
        "**Channel 2 (Horizontal Bar)**: Curvature-radius reciprocal split ($\\kappa = 1/R$)",
    ),
    (
        0x71,
        "Cannot store multi-step trajectory history inside a static ratio (`4.2`: evaluates simultaneous quotient state)",
        "**Channel 2 (Horizontal Vinculum)**: Simultaneous ratio grouping `(Top) / (Bottom)` without inline parens",
    ),
    (
        0x8E,
        "Cannot generate base-level axioms inline (`1.3`: lifts degree, scale, or derivation order above baseline)",
        "**Channel 3 (Superscript $x^k$)**: Contravariant scale/degree slot (`0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 = 0x00`)",
    ),
    (
        0x99,
        "Cannot expand unbounded self-products inline (`4.3`: compresses $k$-fold product or iterate $f^{(k)}$ upward)",
        "**Channel 3 (Superscript $x^k$)**: Compact power / iteration index (`<msup>`)",
    ),
    (
        0xA5,
        "Cannot bypass binding hierarchy (`3.3`: evaluates exponentiation $x^k$ prior to baseline `*`, `/`, `+`, `-`)",
        "**Channel 3 (Superscript $x^k$)**: Elevated precedence tier (`1010` hierarchy seat)",
    ),
    (
        0xB2,
        "Cannot stand as an isolated expression without a base anchor (`2.2`: exponent requires base operand $x$)",
        "**Channel 3 (Superscript $x^k$)**: Base-anchored contravariant modifier ($x^k$, $A^T$, $\\hat{f}$)",
    ),
    (
        0xC3,
        "Cannot assign context by mutating symbol identity (`2.1`: attaches provenance/occurrence coordinate $i$ below)",
        "**Channel 4 (Subscript $x_i$ / `_`)**: Covariant locus/occurrence coordinate (`<msub>`)",
    ),
    (
        0xD4,
        "Cannot guarantee continuous physical precision automatically (`4.5`: isolates exact discrete step index $n$ in $a_n$)",
        "**Channel 4 (Subscript $x_i$ / `_`)**: Discrete step, radix ($101_2$), or modulus ($\\nu_p$) tag",
    ),
    (
        0xE8,
        "Cannot decide truth values via indexing (`2.3`: subscript addresses a witness slot while equations test `lhs - rhs = 0`)",
        "**Channel 4 (Subscript $x_i$ / `_`)**: Pure coordinate selector (`0xC3 ^ 0xD4 ^ 0xE8 = 0xFF`)",
    ),
    (
        0xFF,
        "Cannot destroy kernel information arbitrarily (`4.4`: wraps omitted fibers in explicit aperture masks or width lifts)",
        "**Channel 5 (Upper Mask & Lift)**: Enclosing masks ($\\lvert x\\rvert, \\lfloor x\\rfloor, \\sqrt{x}, (\\dots)$) & $A(r) \\to A(r+1)$ (`1111`, wt `8`)",
    ),
)


def _make_operator_16_nots_bespoke_fn(include_open_paren_anchor: bool = False):
    """Build a `bespoke_sections_fn` rendering the 16-row `[8,4,4]` operator null-capability
    and 5-channel spatial-displacement table verified against `num_duel3_mod._OPERATOR_16_NOTS_844`."""
    def _render_fn(ax_mod, scene_cache, greek_op_cache, num_duel3_mod):
        src_rows = getattr(num_duel3_mod, "_OPERATOR_16_NOTS_844", ())
        assert len(src_rows) == 16 == len(_CLEAN_16_OPERATOR_NULL_ROWS)
        tbl_lines = [
            "Flat 1D operator tokens (`+`, `-`, `*`, `/`) have **16 exact structural capability limits** indexed by the 16 codewords of the extended Hamming `[8, 4, 4]` code (`0000..1111`, partitioning as **`1 + 3 + 4 + 4 + 3 + 1 = 16`**). Each missing 1D capability—what a bare inline 1D operator token *cannot* accomplish on its own—corresponds to one of the **5 two-dimensional spatial displacements** of mathematical notation:",
            "",
            "| Seat | `[8,4,4]` Codeword (`Payload`, `Hex`, `8-Bit`, `wt`) | What Inline 1D Operator Tokens Lack (Null Capability) | Corresponding 2D Spatial Displacement |",
            "|---:|---|---|---|",
        ]
        for idx, ((code_hex, null_cap, spatial_disp), raw_row) in enumerate(
            zip(_CLEAN_16_OPERATOR_NULL_ROWS, src_rows)
        ):
            wt = bin(code_hex).count("1")
            payload_bits = f"{idx:04b}"
            assert payload_bits in raw_row[0] and f"0x{code_hex:02X}" in raw_row[0]
            code_cell = f"`{payload_bits}` · `0x{code_hex:02X}` (`0b{code_hex:08b}`, wt `{wt}`)"
            tbl_lines.append(
                f"| `{idx:02d}` | {code_cell} | {null_cap} | {spatial_disp} |"
            )
        tbl_lines.extend(
            [
                "",
                "- **Exact `[8,4,4]` Coset-Block Parity Conservation**: Every 4-seat block sums under bitwise XOR to `0x00` (`0x00 ^ 0x17 ^ 0x2B ^ 0x3C = 0x00`, `0x4D ^ 0x5A ^ 0x66 ^ 0x71 = 0x00`, `0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 = 0x00`, `0xC3 ^ 0xD4 ^ 0xE8 ^ 0xFF = 0x00`), and antipodal seats satisfy $c_{15 - i} = \\mathtt{0xFF} \\oplus c_i$ (`wt` $w \\leftrightarrow 8 - w$).",
            ]
        )
        if include_open_paren_anchor:
            tbl_lines.extend(
                [
                    "- **Why Enclosure Anchor `'('` (`0x28 = 40`) Has `U = 0` Null Case-Aliasing While Pairing via `0x7F` With `'W'` (`87`)**: In `alphabet_encoding_return`, alphabetic letters inhabit 2-state uppercase/lowercase families (`\\lvert H(p)\\rvert = 2`, leaving $U = 1$ unresolved case alias until codepoint disambiguation). By contrast, open-parenthesis delimiter `'('` (`0x28 = 40 = 0b0101000`, `[7,4,3]` codeword `0x2A = '*'`, syndrome `2`, leader `0x02` — just like numeral `'3'` at `0x33 = 51`) has **no uppercase/lowercase partner**, forming a singleton **$U = 0$ null case-aliasing** locus. Under the 7-bit ASCII involution `0x7F ^ c`, `'('` (`40`, weight `2`) pairs directly with uppercase **`'W'` (`0x57 = 87 = 0b1010111`, weight `5`)**:",
                    "  $$\\mathtt{'('}\\;(40) \\oplus \\mathtt{'W'}\\;(87) = \\mathtt{0x7F}\\;(127), \\qquad 40 + 87 = 127, \\qquad \\mathrm{popcount}(40) + \\mathrm{popcount}(87) = 2 + 5 = 7,$$",
                    "  while `')'` (`41`) pairs with `'V'` (`86`, vinculum), contrasting the $U = 0$ case-invariant syntactic enclosure `'('` against the $U = 1$ case-aliased Latin pair `'W'/'w'` (`('W', 87)` vs. `('w', 119)`).",
                ]
            )
        return (
            (
                "16-Row `[8,4,4]` Operator Null-Capability & Spatial-Displacement Table (`1 + 3 + 4 + 4 + 3 + 1 = 16`)",
                "\n".join(tbl_lines),
            ),
        )

    return _render_fn


# ============================================================================
# 2. FOUNDATIONAL RELATIONAL SPECIFICATIONS (`MOD/`, `Q/`, `R/`, `RESIDUAL/`,
#    `UNDERSCORE/`, `PRESENTATION/`, `OFFSET/`, `ORDER/`, `VINCULUM/`, `NOMINAL/`)
#
#    Evaluation Order:
#      - `MOD` / `RESIDUAL`: Fix section coboundary `kappa_s = s - s_can` BEFORE scaling `a`
#        in `O_s(m, a*u, p*h) = a*O_can(m, u, h) + (kappa_s(p*h + a*u) - kappa_s(p*h))/m`
#        (`22,638` & `67,914` verified instances).
#      - `R` / `OFFSET`: Center affine records `R(x) - beta` BEFORE multiplication (`880/1,023`
#        uncentered failure); apply linear Romer null-fiber projection BEFORE `1/r^3` tidal sieving.
#    Minimal Interface:
#      - `MOD_DOSSIER_SPEC` and `Q_DOSSIER_SPEC` stand as companion specs alongside the 8-element
#        `FOUNDATIONAL_R_AND_RESIDUAL_SPECS` tuple so `implicative_math_engine.py`'s explicit
#        139-role census (`8 + 2 = 10` foundational dossiers) remains invariant while exposing
#        full structured specifications for `MOD` and `Q`.
# ============================================================================

MOD_DOSSIER_SPEC: dict[str, Any] = {
    "id": "FOUNDATIONAL-MOD",
    "subpath": "MOD/MOD_DOSSIER.md",
    "symbol_display": "`MOD` (`%`, $r(m, b; x) = (bx) \\bmod m$, $g_{\\mathrm{NOT}}$, $O_s(m, au, ph)$)",
    "glyphs": ("%",),
    "name": "Foundational MOD Dossier — 5-Field Sylvester/Frobenius Auto-Namer Resolution, `(57 = 3 x 19, 10)` Spine-x-Midy Quadrature, Odd-$m$ Alternating Carry Telescoping & Transported Section Cocycle $O_s(m, au, ph)$",
    "short_title": "Remainder Coset Folding, 5-Field Auto-Namer, Spine-x-Midy Quadrature & Section Cocycle",
    "primary_scenes": (
        "interaction_constitution:alphabet_encoding_return",
        "interaction_constitution:finite_return",
        "interaction_constitution:action_coefficient_return"),
    "first_before_next_law": (
        "Fix section coboundary $\\kappa_s = s - s_{\\mathrm{can}}$ FIRST before scaling by $a$ NEXT in "
        "$O_s(m, au, ph) = a\\,O_{\\mathrm{can}}(m, u, h) + (\\kappa_s(ph + au) - \\kappa_s(ph))/m$ "
        "(`22,638` primary & `67,914` extended verified instances); reversing order introduces the "
        "coboundary commutator $((\\kappa_s(ph + au) - \\kappa_s(ph)) - a(\\kappa_s(h + u) - \\kappa_s(h)))/m$."
    ),
    "minimal_interaction_pins": (
        "5-field Sylvester/Frobenius invariant tuple `(gcd(m,b), ord_{m'}(b), g_NOT, Midy_half_turn, spine_residues)` "
        "with $g_{\\mathrm{NOT}} = ((m-1)(b-1) - (\\gcd(m,b)-1))/2$, resolving all `30 -> 0` decade-prime collision "
        "groups across $m \\in \\{2, \\dots, 128\\}$ at $b = 10$."
    ),
    "cross_applied_theorems": (
        "1. **5-Field Sylvester/Frobenius Auto-Namer Resolution**: $g_{\\mathrm{NOT}} = \\frac{(m-1)(b-1) - (\\gcd(m,b)-1)}{2}$ paired with multiplicative period, $\\gcd(m,b)$ torsion factor, Midy antipodal sum, and fixed-prime spine residues resolves `30 -> 0` collision groups on $m \\in \\{2..128\\}$ at $b = 10$.",
        "2. **`(m = 57 = 3 x 19, b = 10)` Spine-$\\times$-Midy Composite Quadrature**: Period $\\mathrm{ord}_{57}(10) = 18$, $\\bmod\\,3$ fixed spine $r_s \\equiv 1 \\pmod 3$, $\\bmod\\,19$ Midy half-turn $(r_s \\bmod 19) + (r_{s+9} \\bmod 19) = 19$, Frobenius bound $F = 503$, and $g_{\\mathrm{NOT}} = 252$ unattained gaps.",
        "3. **Odd-$m$ Alternating Carry-Row Telescoping**: $\\sum_{i=0}^{m-1} (-1)^i (q(u_{r+i,s}) + q(u_{r+i+1,s})) = q(u_{r,s}) + (-1)^{m-1} q(u_{r+m,s}) = 2\\,q(u_{r,s})$ for odd $m$ with $u_{r+m,s} \\equiv u_{r,s} \\pmod m$.",
        "4. **Transported Section Correction Cocycle**: $O_s(m, au, ph) = a\\,O_{\\mathrm{can}}(m, u, h) + (\\kappa_s(ph + au) - \\kappa_s(ph))/m$ (`22,638` & `67,914` verified instances; `evaluation order`: fix $\\kappa_s$ before scaling).",
        "5. **Unit-Group Order Census $T(n,k)$, Prime-Delta Bridge $D(p,k)$ & `OMNI_MOD = 904,356,180`**: Forbidden `(0, 1)` transition for $k \\ge 2$, $\\bigoplus_k T(n,k) = 0 \\iff v_2(\\varphi(n)) = 1$, $D(p,k) = (p-k) - \\varphi(k)[k\\mid p-1]$ (`D(5,.) = (3,2,2,-1)`), and $\\varphi(904{,}356{,}180) = 183{,}306{,}240$.",
    ),
}

Q_DOSSIER_SPEC: dict[str, Any] = {
    "id": "FOUNDATIONAL-Q",
    "subpath": "Q/Q_DOSSIER.md",
    "symbol_display": "`Q` ($q(m, b; x) = \\lfloor bx/m \\rfloor$, Equipoise $\\Delta$, $(P, \\bar{P})$, Beatty–Wythoff, $169x^2+9y^2$, $Q_o(T)$)",
    "glyphs": ("Q",),
    "name": "Foundational Q Dossier — Scale-Symmetric Floor-Difference Equipoise, Dual-Face Bend Ratios $(P, \\bar{P})$ & $S(L+1,k)$, Constructive Joint Inverse (`rank = m - m/gcd(m,b) + 1`), Float-Free Beatty–Wythoff, Quadratic Torus Form $169x^2+9y^2$ & Centered Fold $Q_o(T)$",
    "short_title": "Scale-Symmetric Floor Equipoise, Dual-Face Staircase, Joint Inverse & Beatty-Wythoff",
    "primary_scenes": (
        "interaction_constitution:passive_storage_balance",
        "interaction_constitution:alphabet_encoding_return",
        "magnetic:section_independent_calibration"),
    "first_before_next_law": (
        "Evaluate integer quadratic discriminant $(2k - n)^2 < 5n^2$ FIRST before extracting $\\lfloor n\\varphi \\rfloor$ "
        "and $\\lfloor n\\varphi^2 \\rfloor = \\lfloor n\\varphi \\rfloor + n$ NEXT (zero floating-point rounding); "
        "stack nonunit circulation and phase-jump operators FIRST before pseudoinversion NEXT."
    ),
    "minimal_interaction_pins": (
        "Joint rank $m - m/\\gcd(m, b) + 1$ across nonunit source circulation and phase-jump indicator operators, "
        "proving constructive joint invertibility via transverse kernel intersection on the observable subspace."
    ),
    "cross_applied_theorems": (
        "1. **Scale-Symmetric Floor-Difference Equipoise**: $\\Delta = \\lfloor\\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor\\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$ across $W x_L - M x_0 = C$ ($\\mu = W - M$).",
        "2. **Dual-Face Bend Ratios $(P, \\bar{P})$ & Negative-Face Staircase $S(L+1, k)$**: Couples positive-face bend ratio $P$ with ones'-complement ratio $\\bar{P}$ on $\\neg x = -1 - x$ and negative-face staircase $S(L+1, k)$ ($Z = C + \\mu$, $\\Delta + \\bar{\\Delta} = \\mu$).",
        "3. **Nonunit Source Circulation + Phase-Jump Constructive Joint Inverse**: $\\mathrm{rank} = m - m/\\gcd(m, b) + 1$, proving why two individually singular operators invert jointly.",
        "4. **Float-Free Golden-Ratio Beatty–Wythoff Partition**: $\\lfloor n\\varphi \\rfloor = \\max\\{k \\ge n : (2k - n)^2 < 5n^2\\}$ with $\\lfloor n\\varphi^2 \\rfloor - \\lfloor n\\varphi \\rfloor = n$.",
        "5. **Quadratic Torus Lens $169x^2+9y^2$, Centered Fold $Q_o(T)$ & Rational GLS Whitening**: Cornacchia $O(\\log^2 p)$ splits `9,592` primes $\\le 10^5$ into `200` geodesic vs. `9,392` void primes, centered $Q_o(T)$ preserves odd-prime valuations while collapsing $p \\mid N$, and $\\Sigma^{-1} = \\frac{1}{3}\\begin{smallmatrix}2&1\\\\1&2\\end{smallmatrix}$ whitens adjacent-gap covariance.",
    ),
}

MOD_AND_Q_COMPANION_SPECS: tuple[dict[str, Any], ...] = (MOD_DOSSIER_SPEC, Q_DOSSIER_SPEC)

FOUNDATIONAL_R_AND_RESIDUAL_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "FOUNDATIONAL-R",
        "subpath": "R/R_DOSSIER.md",
        "symbol_display": "`R` ($\\mathcal{R}$, $V(m; d, x, h) = \\lfloor(dx+h)/m\\rfloor$, $R_{(O,q)}$, `℞` `U+211E`)",
        "glyphs": ("R", "r", "℞", "ρ"),
        "name": "The Foundational Relational Dossier `R` — Surviving Relational Substrate, Affine Division Sheet $V(m; d, x, h)$ & Curvature-Radius Identity $\\kappa R = 1$",
        "short_title": "Surviving Relational Substrate, Affine Division Sheet & Curvature-Radius Identity",
        "operator_atlas_ids": "remainder (`rem`), quotient-remainder pair (`divmod`), equivalence kernel (`Eq`), section (`s`), quotient (`q`), rank, squarefree radical (`rad`), rotation, reflection, operation residual",
        "primary_scenes": (
            "interaction_constitution:finite_return",
            "magnetic:section_independent_calibration",
            "magnetic:nonlinear_feedforward_composes"),
        "greek_interlocks": "`rho` (`(b*r) % m` and `(b*r) // m` on 112 triples), `Delta` (coboundary difference), `chi` ($\\chi_m = 2\\kappa_m - 1$), `Phi` & `phi` (unit stratification $\\gcd(d,m)=1$)",
        "latin_counterparts": "`LAT-R`, `OP-MINUS` (7-bit complement `'R' ^ '-' = 0x7F` in `SHARED_733_CORE`), `MOD`, `FOUNDATIONAL-Q`, `RESIDUAL`, `UNDERSCORE`",
        "bound_carrier": (
            "Unites the **six primary realizations of `R`**: "
            "\n  1. **The Surviving Relational Substrate**: "
            "For any source carrier $X$, reading family $Q = (q_a)_{a \\in A}$, and chosen section $s$, the full tuple $\\mathcal{R}_Q(x) = \\bigl((q_a(x))_{a \\in A},\\, x - s(q(x)),\\, \\Sigma_x\\bigr)$ is the invariant incidence structure that survives after stripping incomplete closures; "
            "\n  2. **The $m \\times m \\times m$ Affine Division Relation & Constructive Joint Inverse (`rank = m - m/gcd(m,b) + 1`)**: "
            "On the discrete cube $K_m = \\{(d, x, h) \\in \\mathbb{Z}^3 : 0 \\le d, x, h < m\\}$ of size $|K_m| = m^3$, $N(d,x,h) = d x + h$ splits into the **floor-quotient sheet** $V(m; d, x, h) = \\lfloor(d x + h)/m\\rfloor$ and the **phase-residue sheet** $P(m; d, x, h) = (d x + h) \\bmod m$, with phase sum $T_m(d,x) = \\sum_{h=0}^{m-1} V(m; d, x, h) = d x$ (independent of $m$) and centered phase discrepancy $\\Omega(m; d, x, h) = m V(m; d, x, h) - d x = h - P(m; d, x, h) \\in [-(m-1), m-1]$. For nonunit multiplier $b$ ($g = \\gcd(m, b) > 1$), neither nonunit source circulation nor phase-jump step indicators invert alone, yet stacking both yields exact joint rank $m - m/\\gcd(m, b) + 1$ (`minimal interface` transverse kernel intersection); "
            "\n  3. **The 3 Checked `LAT-R` Equation Scenes**: `finite_return` ($|K|=5$), `section_independent_calibration` ($|K|=32$), and `nonlinear_feedforward_composes` ($|K|=30$), plus `R_inf` and `R_gas` in coupled constant laws; "
            "\n  4. **Case-Bit Distinction (`'r'` vs. `'R'`) & Reciprocal Scale ($\\kappa = 1/R$)**: "
            "In `pinned_code_description`, `'r'` (`0x72 = 114`) and `'R'` (`0x52 = 82`, or `℞ = U+211E = 8478`) are separated at index 4 by the case bit `0x20` (`82 ^ 114 = 32`) or block quotient `8478 // 128 = 66`, while across the fraction bar $\\frac{\\kappa}{1} = \\frac{1}{R}$, curvature $\\kappa$ and radius $R$ satisfy the reciprocal identity $\\kappa \\cdot R = 1$; "
            "\n  5. **Affine Record Centering Before Multiplication (`evaluation order` Precedence)**: "
            "For any affine-biased record $R(x) = R_0(x) + \\beta$ carrying ground datum $\\beta \\ne 0$, subtracting $\\beta$ FIRST ($R(x) - \\beta$) and multiplying by $a$ NEXT preserves linear equivariance $a(R(x) - \\beta) = a R_0(x)$, whereas multiplying before centering ($a R(x) - \\beta$) leaves the non-zero defect $(a - 1)\\beta$, failing on **`880 / 1,023`** bounded non-zero test instances; "
            "\n  6. **Exact Rational Barycentric Eviction Return & 3-Body Rømer vs. $1/r^3$ Tidal Sieve**: "
            "Evicting member $j$ (weight $b_j$, value $V_j$) from weighted mean $\\mu = \\frac{1}{B}\\sum_i b_i V_i$ ($B = \\sum_i b_i$) shifts the complementary barycenter by $D_j = \\frac{b_j}{B - b_j}(\\mu - V_j)$ with exact rest balance $\\sum_j (B - b_j) D_j = 0$, while in 3-body timing observations a linear Rømer null-fiber projector annihilates uniform barycentric light-time delay shifts prior to isolating the $1/r^3$ tidal quadrupole residual."
        ),
        "bound_quotient": (
            "1. On the affine division cube $K_m$: the quotient sheet $V(m; d, x, h) = \\lfloor(d x + h)/m\\rfloor$ (with total $T_m = \\sum_{d,x,h} V(m; d, x, h) = \\frac{m^2(m-1)^2}{4} = \\left(\\frac{m(m-1)}{2}\\right)^2 = \\sum_{k=1}^{m-1} k^3$). "
            "2. On any scene $K$: the return projection $q_R(x)$ (`primary_reading` in `finite_return`, `section_independent_calibration`, and `nonlinear_feedforward_composes`)."
        ),
        "bound_section": (
            "1. On $K_m$: the Hermite phase-averaging section $\\sum_{h=0}^{m-1} V(m; d, x, h) = d x$, which reconstructs $d x$ from the $m$ floor sheets without knowing individual $P(m; d, x, h)$. "
            "2. On `section_independent_calibration` ($|K|=32$): the reference calibration section $s(0)$ in $\\Delta(s(0), s(2)) = \\Delta(s(0), s(1)) + \\Delta(s(1), s(2))$."
        ),
        "bound_void": (
            "1. **On $K_m$**: For a single phase $h$, $V(m; d, x, h)$ drops the remainder $P(m; d, x, h) = (d x + h) \\bmod m = d x + h - m V(m; d, x, h)$, leaving the centered phase discrepancy $\\Omega(m; d, x, h) = h - P(m; d, x, h)$ (which sums to zero over $h = 0..m-1$). "
            "Under unit/non-unit stratification $\\gcd(d, m) = g$: when $g = 1$ ($d \\in (\\mathbb{Z}/m\\mathbb{Z})^\\times$, count $\\varphi(m)$), $x \\mapsto (d x + h) \\bmod m$ is a bijection with fiber size $1$; when $g > 1$, the fiber size is $g = \\gcd(d, m) > 1$ and only residues $r \\equiv h \\pmod g$ occur. "
            "2. **On `nonlinear_feedforward_composes` ($|K|=30$)**: The intermediate split-step waypoint `(endpoint(start, step), endpoint(start+step, step))` omitted by the direct 2-step increment $(\\Delta\\lambda, \\Delta E)$."
        ),
        "exaptation_from_whole": (
            "1. **Surviving Incidence Under Falsification**: "
            "When candidate single-coordinate closures (mod-only, quotient-only, marginal product, unpinned chart) fail on omitted fibers, the full incidence tuple `(source, primary_reading, further_reading)` with its section residual is the exact structure that survives every counterexample test. "
            "\n  2. **Hermite's Phase-Discrepancy Cancellation**: "
            "At any single phase $h \\in \\{0, \\dots, m-1\\}$, $m V(m; d, x, h) = d x + \\Omega(m; d, x, h)$ differs from $d x$ by $\\Omega(m; d, x, h) = h - ((d x + h) \\bmod m)$. "
            "By Hermite's identity $\\sum_{h=0}^{m-1} \\lfloor y + h/m \\rfloor = \\lfloor m y \\rfloor$ applied to $y = d x / m$ where $m y = d x \\in \\mathbb{Z}$, the phase discrepancies sum to zero identically for every $(d, x)$ regardless of $\\gcd(d, m)$: "
            "$$\\sum_{h=0}^{m-1} V(m; d, x, h) = d x, \\qquad \\sum_{h=0}^{m-1} \\Omega(m; d, x, h) = \\sum_{h=0}^{m-1} \\bigl(h - ((d x + h) \\bmod m)\\bigr) = 0.$$ "
            "\n  3. **Endpoint Reversal Involution**: "
            "Reflecting $d \\mapsto (m - 1) - d$ and $h \\mapsto (m - 1) - h$ pairs sheets across $x$: "
            "$$V(m; d, x, h) + V(m; m - 1 - d,\\, x,\\, m - 1 - h) = x \\qquad (x, d, h \\in \\{0..m-1\\}).$$"
        ),
        "exaptation_to_siblings": (
            "1. On $K_m$, $V(m; d, x, h)$ (`Q`) and $P(m; d, x, h)$ (`MOD`) satisfy $m V(m; d, x, h) + P(m; d, x, h) = d x + h$, while the phase step $V(m; d, x, h) - V(m; d, x, h-1) \\in \\{0, 1\\}$ is the carry-jump indicator $J_h$. "
            "2. In 7-bit ASCII (`SHARED_733_CORE`), uppercase `'R'` (`0x52 = 82 = 0b1010010`) is the exact 7-bit complement of `'-'` (`0x2D = 45 = 0b0101101`): `'R' ^ '-' == 0x7F` (`82 + 45 = 127`)."
        ),
        "selective_null": (
            "1. **Phase-Sum Annihilator ($\\sum_h V_m = d x$)**: Summing $V(m; d, x, h)$ over $h = 0..m-1$ annihilates the zero-sum discrepancy vector $(\\Omega(m; d,x,0), \\dots, \\Omega(m; d,x,m-1))^T$. "
            "2. **Section-Independent Calibration (`section_independent_calibration`, $|K|=32$)**: Observation 1 $\\Delta(s(0), s(2)) = s(2) - s(0)$ cancels the intermediate calibration section $s(1)$, leaving 2-element fibers ($|H(p)| = 2, U(x; J) = 1, E(x; J) = 30, M(x) = 31$), while adjoining Observation 2 $(\\Delta(s(0), s(1)), \\Delta(s(1), s(2)))$ resolves all 32 states to singletons ($|H(\\Omega)| = 1, U(x; J) = 0$)."
        ),
        "countercorollary_law": (
            "1. **Cube Sheet Reflection Symmetry**: On $K_m$, $V(m; d, x, h)$ and $V(m; m-1-d, x, m-1-h)$ sum to $x$, while their remainders sum to $m - 1 - x$: "
            "$$V(m; d, x, h) + V(m; m - 1 - d,\\, x,\\, m - 1 - h) = x, \\qquad P(m; d, x, h) + P(m; m - 1 - d,\\, x,\\, m - 1 - h) = m - 1 - x.$$ "
            "2. **7-Bit Hardware Complements**: `'R'` (`0x52 = 82`) $\\oplus$ `'-'` (`0x2D = 45`) $= \\mathtt{0x7F}$ (`127`), and lowercase `'r'` (`0x72 = 114`) $\\oplus$ `'\\r'` (`0x0D = 13`, Carriage Return `CR`) $= \\mathtt{0x7F}$ (`114 + 13 = 127`)."
        ),
        "are_oeis": "Squared triangular cube-sheet sums $\\sum_{d,x,h} V(m; d, x, h) = (m(m-1)/2)^2 = \\sum_{k=1}^{m-1} k^3$, Euclidean quotient staircase $\\lfloor n/k \\rfloor$, modular residue table $n \\bmod k$, squarefree radical $\\mathrm{rad}(n) = \\prod_{p \\mid n} p$",
        "not_oeis": "Triangular root $m(m-1)/2$ of the cube-sheet sum, ceiling transition locus $\\lceil m y / b \\rceil$, reflected remainder $(k - 1) - (n \\bmod k)$",
        "bespoke_sections": (
            (
                "Free Cartesian Product (`|N(R)| = 0`) vs. Coupled Relation (`|N(R)| > 0`) & PRCT Semidirect Defect `R = D - S`",
                "\n".join(
                    [
                        "Every two-observation system $x \\mapsto (O_1(x), O_2(x))$ inside marginal grid $U(\\mathfrak{R}) = I_1 \\times I_2$ splits into attained joint pairs $A(\\mathfrak{R})$ and impossible joint pairs $N(\\mathfrak{R}) = U(\\mathfrak{R}) \\setminus A(\\mathfrak{R})$, while stage composition $u \\gg v$ tracks the operator defect $R = D - S$:",
                        "",
                        "| Relational Regime | Defining Criterion | Canonical Verified Witness | Structural Meaning |",
                        "|---|---|---|---|",
                        "| **Free Cartesian Product** | $\\lvert N(\\mathfrak{R})\\rvert = 0 \\iff A(\\mathfrak{R}) = I_1 \\times I_2$ | `admission_joint_parameters` ($\\lvert K\\rvert = 4, 2 \\times 2 = 4$); `epsilon` $\\times$ `kappa` ($8 \\times 16 = 128$) | Channels vary independently with zero cross-channel constraints |",
                        "| **Coupled Incidence Relation** | $\\lvert N(\\mathfrak{R})\\rvert > 0 \\iff A(\\mathfrak{R}) \\subsetneq I_1 \\times I_2$ | `finite_return` ($\\lvert K\\rvert = 5$, $3 \\times 3 = 9$, $\\lvert N(\\mathfrak{R})\\rvert = 4$); `section_independent_calibration` ($\\lvert N(\\mathfrak{R})\\rvert = 480$) | Shared physical/algebraic law forbids off-locus marginal combinations |",
                        "| **PRCT Defect `R = D - S`** | $R_{u \\gg v} = R_v D_u + S_v R_u = D_v R_u + R_v S_u$ | Noncommuting $2 \\times 2$ Duhamel zipper (`general_mathematics_continuum.py` Pillar 3) | Preserves interior excursion $S_v R_u \\ne 0$ even when endpoint $R_{u \\gg v} = 0$ |",
                    ]
                ),
            ),
            (
                "Affine Centering Precedence (`880/1,023`), Constructive Joint Inverse (`m - m/gcd(m,b) + 1`) & Barycentric Eviction Return",
                "\n".join(
                    [
                        "Three cross-domain laws characterize `evaluation order` centering and `minimal interface` joint inversion on `R`:",
                        "",
                        "1. **Affine Record Centering Before Multiplication (`evaluation order`)**: Given an affine-referenced record $R(x) = R_0(x) + \\beta$ with ground datum $\\beta$, centering FIRST and scaling NEXT yields $a(R(x) - \\beta) = a R_0(x)$, whereas scaling before centering yields $a R(x) - \\beta = a R_0(x) + (a - 1)\\beta$ (commutator defect $(a - 1)\\beta$, failing on **`880 / 1,023`** bounded non-zero test triples).",
                        "2. **Nonunit Source Circulation + Phase-Jump Constructive Joint Inverse**: For general $(m, b)$ with $g = \\gcd(m, b) \\ge 1$, nonunit source circulation $\\mathcal{C}_{m,b}$ collapses $g$-periodic cosets while phase-jump step indicators $\\mathcal{J}_{m,b}$ annihilate constant baselines; stacked together, $(\\mathcal{C}_{m,b}, \\mathcal{J}_{m,b})$ achieves exact joint rank:",
                        "   $$\\mathrm{rank}(\\mathcal{C}_{m,b};\\, \\mathcal{J}_{m,b}) = m - \\frac{m}{\\gcd(m, b)} + 1,$$",
                        "   proving why two individually singular operators invert constructively on their $m - m/g + 1$ joint quotient.",
                        "3. **Exact Rational Barycentric Eviction Return & 3-Body Rømer vs. $1/r^3$ Tidal Sieve**: Removing member $j$ (weight $b_j$, value $V_j$) from a pool of total weight $B = \\sum_i b_i > b_j$ and mean $\\mu = \\frac{1}{B}\\sum_i b_i V_i$ shifts the remaining barycenter by an exact rational return satisfying weighted zero-sum conservation:",
                        "   $$D_j = \\frac{b_j}{B - b_j}(\\mu - V_j), \\qquad \\sum_j (B - b_j) D_j = \\sum_j b_j(\\mu - V_j) = 0,$$",
                        "   while in hierarchical 3-body timing streams, projecting out the linear Rømer light-time null fiber FIRST isolates the genuine $1/r^3$ third-body tidal curvature residual NEXT without kinematic contamination.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Free Product vs. Coupled Relation (`|N(R)|`) & `R = D - S`**: How does `|N(R)|` distinguish an independent Cartesian product from a coupled relation in `finite_return`, and how does `R = D - S` compose across two stages `u >> v`?",
                "When `|N(R)| = 0` (`A(R) = I_1 x I_2`, as in `admission_joint_parameters`), every marginal pair is realizable; in `finite_return` (`|K| = 5`, marginal grid `3 x 3 = 9`), `|N(R)| = 9 - 5 = 4 > 0` proves genuine cross-channel coupling. Under stage composition `u >> v`, `S_{u>>v} = S_v S_u`, `D_{u>>v} = D_v D_u`, and `R = D - S` obeys the exact Duhamel zipper `R_{u>>v} = R_v D_u + S_v R_u`.",
            ),
            (
                "**Affine Centering Precedence (`880/1,023`) & Constructive Joint Rank (`m - m/gcd(m,b) + 1`)**: What defect arises when $R(x) = R_0(x) + \\beta$ is scaled by $a$ before subtracting $\\beta$, and what joint rank do nonunit circulation and phase-jump operators achieve?",
                "Scaling before centering yields $(a R(x) - \\beta) - a(R(x) - \\beta) = (a - 1)\\beta \\ne 0$ whenever $a \\ne 1$ and $\\beta \\ne 0$ (failing on `880 / 1,023` non-zero bounded instances). Stacking nonunit source circulation with phase-jump step indicators intersects their kernels transversely to achieve exact joint rank $m - m/\\gcd(m, b) + 1$.",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-RESIDUAL",
        "subpath": "RESIDUAL/RESIDUAL_DOSSIER.md",
        "symbol_display": "`RESIDUAL` ($\\varepsilon$, $R_{(O,q)}(a,x)$, $x - s(q(x))$, $\\kappa(s; y,z)$, $\\nabla_r f$)",
        "glyphs": ("ε", "ϵ", "R", "κ"),
        "name": "The Foundational Residual Dossier — Section Fiber $x - s(q(x))$, Addition Cocycle $\\kappa_s$, Pinned Code Residual $\\nabla_r f$ & Coboundary Cancellation",
        "short_title": "Section Fiber x - s(q(x)), Addition Cocycle & Coboundary Cancellation",
        "operator_atlas_ids": "operation commutator residual, remainder (`rem`), section (`s`), Hamming syndrome, coboundary operator, Placed Difference & Section Cocycle Law",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
            "interaction_constitution:action_coefficient_return"),
        "greek_interlocks": "`epsilon` (`word ^ codeword = leader` in `hamming7_return`), `Gamma_overlap` (`wt(x)+wt(y)-wt(x^y) = 2*wt(x&y)`), `Delta` (`(b-a, c-b, a-c)` coboundary with sum `0`), `rho` (`(b*r) % m`)",
        "latin_counterparts": "`LAT-E` (`GR-epsilon` / `VAR-epsilon`, `ε` retained-distinction field in `methodologies/alphabet_return_registry.json`), `LAT-R`, `FOUNDATIONAL-R`, `UNDERSCORE`, `OP-MINUS` (`-`), `OP-CARET` (`^`)",
        "bound_carrier": (
            "Unites the **eight explicit mathematical residual structures** (with archival preimages under `RESIDUAL/`): "
            "\n  1. **The Section Fiber & Cocycle Residual**: "
            "For a surjective homomorphism of abelian groups $\\pi : X \\twoheadrightarrow Y$ and any section $s$ ($\\pi \\circ s = \\mathrm{id}_Y$), the change of coordinates is the bijection "
            "$$D_s : X \\stackrel{\\sim}{\\longrightarrow} Y \\times \\ker(\\pi), \\qquad D_s(x) = \\bigl(\\pi(x),\\, r(x; s)\\bigr), \\qquad r(x; s) := x - s(\\pi(x)) \\in \\ker(\\pi),$$ "
            "with exact inverse $D_s^{-1}(y, k) = s(y) + k$, and section addition cocycle $\\kappa(y(1), y(2); s) = s(y(1)) + s(y(2)) - s(y(1) + y(2)) \\in \\ker(\\pi)$ (`Gamma_overlap` carry indicator $[r(y_1) + r(y_2) \\ge m]$); "
            "\n  2. **Transported Section Correction Cocycle $O_s(m, au, ph)$ (`evaluation order` Precedence)**: "
            "Under an arbitrary section $s = s_{\\mathrm{can}} + \\kappa_s$ of $\\mathbb{Z} \\twoheadrightarrow \\mathbb{Z}/m\\mathbb{Z}$, fixing the section coboundary $\\kappa_s$ FIRST before scaling step $u$ by $a$ NEXT gives the exact transported step operator (`22,638` primary and `67,914` extended verified instances): "
            "$O_s(m, au, ph) = a\\,O_{\\mathrm{can}}(m, u, h) + \\frac{\\kappa_s(ph + au) - \\kappa_s(ph)}{m}$; "
            "\n  3. **The Operation Commutator Residual**: "
            "For an operation $O_a(x)$ and reading $q$, $R_{(O,q)}(a, x) = q(O_a(x)) - \\widehat{O}_a(q(x))$ (or the retained fiber pair $(q(O_a(x)), r(s; O_a(x)))$), which vanishes if and only if $q$ intertwines $O_a$ with $\\widehat{O}_a$; "
            "\n  4. **The Pinned Code Description Residual & Minimal Mirror Asymmetry (`wt = 2`)**: "
            "On an 8-seat pin `(seat_labels, puncture)`, every word $f \\in \\mathbb{F}_2^8$ decomposes as $f = c_f \\oplus r_f$, where $c_f$ is the nearest extended `[8,4,4]` codeword and $r_f$ is the residual, satisfying directional difference $\\nabla_r f = (1 + S)e_r + e_{r+s}$, while non-central single-bit `[7,4,3]` syndrome healing exhibits minimal bit-reversal mirror asymmetry $\\mathrm{wt}(v \\oplus \\mathrm{mirror}_7(v)) = 2$; "
            "\n  5. **20-Bit Forward–Backward–Unresolved State Triad (`1,048,576` States)**: "
            "Across the 20-bit state register, forward projection $w_{\\mathrm{for}}$, backward return $w_{\\mathrm{aft}}$, and unresolved residual $w_{\\mathrm{un}}$ satisfy the exact involutive closure $w_{\\mathrm{for}} \\oplus w_{\\mathrm{aft}} \\oplus w_{\\mathrm{un}} = w_{\\mathrm{whole}}$ across all $2^{20} = 1{,}048{,}576$ states (`minimal interface`: any three words determine the fourth without carry); "
            "\n  6. **Mahalanobis Pythagorean `retained_split` Decomposition**: "
            "For block covariance $C = \\begin{smallmatrix} C_{II} & C_{IJ} \\\\ C_{JI} & C_{JJ} \\end{smallmatrix} \\succ 0$ and error $e = (e_I, e_J)$, total quadratic distance splits orthogonally into visible marginal distance plus Schur-complement retained residual $e^T C^{-1} e = e_I^T C_{II}^{-1} e_I + (e_J - C_{JI} C_{II}^{-1} e_I)^T (C / C_{II})^{-1} (e_J - C_{JI} C_{II}^{-1} e_I)$; "
            "\n  7. **Carrier-Touch Coboundary Cancellation**: "
            "Under the `[8,4,4]` parity split $\\mathbb{F}_2^8 = E_8 \\oplus O_8$ ($|E_8| = |O_8| = 128$, $E_8 = C_8 \\oplus Q_8$ with $|C_8| = 16$ codewords), unreferenced transitions across the 54-step walk leave $42$ steps in odd-parity $O_8$ alongside $12$ in $E_8$. "
            "Re-referencing via the coboundary $\\Delta w_t = w_t \\oplus w_{t-1}$ cancels intermediate excursions around closed cycles (`\\bigoplus \\Delta w_t = 0`), placing $42/54$ steps in $E_8$ and isolating only the 12 genuine branch-entry punctures in $O_8$; "
            "\n  8. **Retained Distinction Column (`ε` in `methodologies/alphabet_return_registry.json`)**: "
            "Every one of the 56 alphabet/variant entries records the exact mathematical distinction `ε` that would be lost if its fiber were collapsed."
        ),
        "bound_quotient": (
            "For an additive quotient $q$, the residual $r(x;s)=x-s(q(x))$ belongs to $\\ker q$. With syndrome as quotient, the selected representative is the error leader and the residual is the codeword. For an operation, the separate comparison is $R_{(O,q)}(a,x)=q(O_a(x))-\\widehat O_a(q(x))$."
        ),
        "bound_section": "Zero-quotient fiber inclusion $\\iota : \\ker(\\pi) \\hookrightarrow X$ (setting $\\pi(x) = 0$ so $r(s; \\iota(k)) = k - s(0) = k$ when $s(0) = 0$).",
        "bound_void": (
            "In the full product $Y\\times\\ker q$, omitting the quotient leaves all of $Y$ free. Omitting the residual leaves all of $\\ker q$ free. On a restricted relation retain just the combinations present there."
        ),
        "exaptation_from_whole": (
            "**A Residual Is Not Noise—It Is the Exact Coordinate Enabling the Next Stratum**: "
            "\n  1. **Section Residual Connects `Q` and `MOD`**: "
            "When $\\pi(x) = \\lfloor x / m \\rfloor$ (`Q`) with section $s(q) = m q$, the residual $r(x; s) = x - m\\lfloor x / m \\rfloor = x \\bmod m$ is `MOD`. Conversely, when $\\pi(x) = x \\bmod m$ (`MOD`) with section $s(r) = r$, the residual $r(x; s) = x - (x \\bmod m) = m\\lfloor x / m \\rfloor$ is $m \\cdot \\mathrm{Q}$. "
            "\n  2. **Section Addition Cocycle $\\kappa(y(1), y(2); s)$ Generates Carry Arithmetic (`Gamma_overlap`, Kummer Carry Count)**: "
            "Adding representatives $s(y(1))$ and $s(y(2))$ in $X$ deviates from $s(y(1) + y(2))$ by the cocycle residual: "
            "$$\\bigl(\\pi(x(1) + x(2)),\\, r(s; x(1) + x(2))\\bigr) = \\bigl(y(1) + y(2),\\; r(s; x(1)) + r(s; x(2)) + \\kappa(y(1), y(2); s)\\bigr), \\qquad \\kappa(y(1), y(2); s) = s(y(1)) + s(y(2)) - s(y(1) + y(2)).$$ "
            "\n  3. **Coboundary Cancellation**: "
            "An unreferenced stream appears to spend $77.8\\%$ of its steps ($42/54$) in odd-weight states $O_8$; once referenced via $\\Delta w_t = w_t \\oplus w_{t-1}$ (`section_independent_calibration`), $\\Delta(s(0), s(2)) = \\Delta(s(0), s(1)) \\oplus \\Delta(s(1), s(2))$ telescopes intermediate excursions to zero."
        ),
        "exaptation_to_siblings": (
            "1. In `hamming7_return(word)`, the error leader $\\epsilon(w)$ (`greek_operation_rows('epsilon')`, $|K(\\mathrm{op})|=128$) has fiber size $16$, while codeword center $\\kappa(w)$ (`greek_operation_rows('kappa')`) has fiber size $8$. Paired together as $(\\kappa(w), \\epsilon(w))$, every word $w \\in \\{0..127\\}$ has a singleton fiber ($|H(\\Omega)| = 1, U(x; J) = 0$). "
            "2. When two syndrome leaders $\\epsilon(s(1))$ and $\\epsilon(s(2))$ are XORed, the second-order residual $\\epsilon(s(1)) \\oplus \\epsilon(s(2)) \\oplus \\epsilon(s(1) \\oplus s(2))$ is either $0$ (when $s(1)=0, s(2)=0,$ or $s(1)=s(2)$) or a weight-3 Fano-line codeword in $\\ker(H)$."
        ),
        "selective_null": (
            "For $P=s\\circ q$ and $Q=I-P$, $Q(P(x))=0$ and $P(Q(x))=s(0)$ in the additive setting. The two compositions agree exactly for a normalized section. See section 3."
        ),
        "countercorollary_law": r"""#### Three distinct complements

* In a window of size $n$, the complement of $h$ is $n-1-h$. Examples include $9-h$ and `0x7F ^ h` on seven bits. With $\rho(d,h)=(dh)\bmod n$, the complement of the **output** is $n-1-\rho(d,h)$.
* In a period, $-h\bmod n$ differs by one modulo $n$ from the window complement. At zero this is the wrap of the two's-complement carry. Relative to $r$ the corresponding position is $(r-h)\bmod n$.
* In a set $K$ of admissible occurrences the complement of the compatible set $H$ is $K\setminus H$. At the epsilon inscription $|H|=2$, so the 116 other occurrences include one unresolved alternative and 115 exclusions. Intersect the constraints on those same occurrences. A combination of separate margins may never occur.

The same distinction occurs in a balanced row. Write $u(t)=t(n-t)$ on one period,

$$C_{rh}=h-((r+h)\bmod n),\qquad T_{rh}=u(h)-u((r-h)\bmod n).$$

Each row of $T$ sums to zero by permutation. Any omitted entry is the negative sum of the rest and also the negative of the entry at $(r-h)\bmod n$. The [carry calculation](../demonstrators/dirichlet_greens_carry_and_schur_memory.py) has $2C^2=nT$. Transposition exposes different displacements at the two orders

$$C_{rh}-C_{hr}=h-r,\qquad T_{rh}-T_{hr}=u(h)-u(r).$$

Indeed the wrapped sum is common in $C$ and $u((r-h)\bmod n)=u(|r-h|)$ in $T$. At $n=5,r=1,h=4$ the differences are 3 and 0. The latter zero records equal heights at distinct places. More generally $E(y)_h=ny_h-\sum_k y_k=\sum_k(y_h-y_k)$ records differences to the entire family. Over the rationals, $E(y)_h-E(y)_j=n(y_h-y_j)$, so exactly the common translation remains free. In characteristic dividing $n$ that recovery fails.

#### A moving reference and the displacements it excludes

Which distinctions remain available as the reference itself varies? For an arbitrary relation retain the full set of compatible occurrences. A proposed quantity is common exactly where all its values on that set agree. Include which occurrences can coexist even when the representation has a familiar name.

For additive coordinates let $H$ now denote the **allowed changes** between compatible records. A linear functional $L$ has the same value throughout exactly when $L(h)=0$ for every such change. This follows from $L(x')-L(x)=L(x'-x)$. The admissible changes need not fill a plane. For an arbitrary common shift all coefficients must sum to zero. For [three incompletely recorded waves](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-recording-reference-moves) the changes of force coordinates are $(-h,-h,h)$ and the weights $1,2,3$ cancel them. No individual coordinate is fixed.

For an additive quotient $q$ and a section $s$, put $P=s\circ q$ and $Q(x)=x-P(x)$. The relations $qP=q$ and $qQ=0$ imply

$$P+Q=I,\quad P^2=P,\quad Q\circ P=0,\quad P\circ Q=s(0),\quad Q^2(x)=Q(x)-s(0).$$

Here $s(0)$ in a composition denotes a constant map. Normalization $s(0)=0$ suffices for complementary idempotents even when the section is nonlinear. Modulo three choose representatives $(3,1,2)$. At $x=4$ the representative is 1 and the residual is 3. Its own representative is 3 and its residual is zero. Reconstruction holds throughout. Changing the section by $\eta$ shifts the residual by $-\eta(q(x))$. Section 4 exhibits the same change in the addition law. Its cocycle representative varies while its cohomology class persists.

Exact reconstruction does not imply an additive splitting. Let $q:\mathbb Z\to\mathbb Z/m\mathbb Z$ with $m>1$. Any additive section would satisfy $m s([1])=s([0])=0$, hence $s([1])=0$, contradicting $q(s([1]))=[1]$. A set section still gives the bijection $x\leftrightarrow(q(x),x-s(q(x)))$ with its actual kernel. The addition law in these coordinates contains $\kappa_s(u,v)=s(u)+s(v)-s(u+v)$; it is ordinary componentwise addition exactly when $\kappa_s=0$ (the section is additive). For a general set of typed observations the attained fibres require no group operation at all.

In `hamming7_return` the syndrome section selects the leader $\epsilon$ and the residual is the codeword $\kappa=w\oplus\epsilon$. Alternatively, for the set partition by **decoded codeword**, the representative is the codeword itself and the displacement is the leader. Since `0x7F` has zero syndrome, complementing all seven bits preserves the leader and complements the codeword for every word. The parity of the word reverses.

#### Which zero is present?

On the section itself the residual really is zero. It still identifies the chosen occurrence within its fiber. In the circle comparison the offset is strictly positive for a different reason

$$\varepsilon_{\rm arc}=\frac{22}{7}-\pi=\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx>0.$$

Polynomial division leaves the remainder $-4/(1+x^2)$ whose integral is $-4\arctan(1)$. The recurring digits 142857 belong to the rational approximation. See [the circle calculation](../CONCEPTS/PI_DOSSIER.md). The comparison requires neither rounding nor a rule that every residual be nonzero.

In the [directional calculation](../demonstrators/prime_constants_lenses_and_ideal_splitting.py), $\Sigma=(J+J^\top)/2$ can agree while $\Pi=(J-J^\top)/2$ differs. Together they retain $J=\Sigma+\Pi$. A zero skew part asserts symmetry on the measured entries. A missing reverse entry leaves that assertion undecided unless the rest already forces it.""",
        "are_oeis": "Euclidean remainder $x - k\\lfloor x/k \\rfloor = x \\bmod k$, section addition cocycle $\\kappa_s(y_1, y_2) = s(y_1) + s(y_2) - s(y_1 + y_2)$, Hamming coset-distance weight enumerator",
        "not_oeis": "Section floor quotient $\\lfloor x/k \\rfloor$ nulled by $r_s$, identically zero residual $0$ on the section image $\\mathrm{im}(s)$",
        "bespoke_sections": (
            (
                "Section-Change Coboundary Law `r(x; s') - r(x; s) = s(q(x)) - s'(q(x))`",
                "\n".join(
                    [
                        "For a surjective homomorphism of abelian groups $q:K\\twoheadrightarrow I_p$ with sections $s,s'$, the residual and addition law depend on the chosen representatives. Reconstruction $s(q(x))+r(x;s)=x$ is independent of that choice.",
                        "",
                        "$$r(x; s') - r(x; s) = s(q(x)) - s'(q(x)) \\in \\ker(q), \\qquad \\kappa(y_1, y_2; s') - \\kappa(y_1, y_2; s) = \\eta(y_1) + \\eta(y_2) - \\eta(y_1 + y_2) \\quad (\\eta = s' - s).$$",
                        "",
                        "| Quotient $q : K \\twoheadrightarrow I_p$ | First Section $s$ | Second Section $s'$ | Coboundary Shift $r(x; s') - r(x; s) = s(q(x)) - s'(q(x))$ |",
                        "|---|---|---|---|",
                        "| **Euclidean Mod** $\\mathbb{Z} \\twoheadrightarrow \\mathbb{Z}/m\\mathbb{Z}$ | Standard $s(y) \\in [0, m)$ | Centered $s'(y) = s(y) - m[2s(y) \\ge m]$ | $+m\\,[2(x \\bmod m) \\ge m] \\in m\\mathbb{Z}$ (shifts upper half-period by $+m$) |",
                        "| **`[7,4,3]` Syndrome** $\\mathbb{F}_2^7 \\twoheadrightarrow \\mathbb{F}_2^3$ | Weight-1 leader $e_{\\min}(u)$ | Unique linear $M$-equivariant $q_{\\mathrm{sec}}(u)$ | $e_{\\min}(H(w)) \\oplus q_{\\mathrm{sec}}(H(w)) \\in K_{\\mathrm{cyclic}}$ (eliminates 21 Fano carry defects) |",
                        "| **Calibration Datum** (`section_independent_calibration`) | Ground reference $s(0)$ | Intermediate datum $s(1)$ | Constant shift $s(0) - s(1)$ (cancels in two-point $(x - s(1)) - (y - s(1)) = x - y$) |",
                        "| **2-Cocycle Class** $[\\kappa_s] \\in H^2(I_p; \\ker q)$ | Section $s$ with carry $\\kappa_s$ | Perturbed $s' = s + \\eta$ | Coboundary $(d\\eta)(y_1, y_2)$ leaving cohomology class $[\\kappa_{s'}] = [\\kappa_s]$ invariant |",
                    ]
                ),
            ),
            (
                "Transported Section Cocycle (`22,638` & `67,914`), 20-Bit Triad (`1,048,576` States), Mahalanobis `retained_split` & Mirror Asymmetry",
                "\n".join(
                    [
                        "Four exact residual decompositions link modular section transport, bitwise state closure, Gaussian Schur complements, and `[7,4,3]` syndrome healing:",
                        "",
                        "1. **Transported Section Correction Cocycle (`evaluation order`: Fix $\\kappa_s$ Before Scaling)**: For any modulus $m \\ge 1$ and arbitrary right-inverse section $s(y) = s_{\\mathrm{can}}(y) + \\kappa_s(y)$ ($\\kappa_s(y + m) = \\kappa_s(y) \\in m\\mathbb{Z}$ or integer residue lift), fixing $\\kappa_s$ FIRST and scaling step $u$ by $a$ at phase $ph$ NEXT obeys (`22,638` primary and `67,914` extended verified instances):",
                        "   $$O_s(m, a u, p h) = a\\,O_{\\mathrm{can}}(m, u, h) + \\frac{\\kappa_s(p h + a u) - \\kappa_s(p h)}{m}.$$",
                        "   Reversing the order (`scale-then-fix`: $a\\,O_s(m, u, h)$) omits the multi-step coboundary discrepancy $\\frac{(\\kappa_s(ph + au) - \\kappa_s(ph)) - a(\\kappa_s(h + u) - \\kappa_s(h))}{m}$.",
                        "2. **20-Bit Forward–Backward–Unresolved Involutive Triad (`1,048,576` States)**: Across all $2^{20} = 1{,}048{,}576$ 20-bit state words, forward projection $w_{\\mathrm{for}}$, backward return $w_{\\mathrm{aft}}$, and unresolved residual $w_{\\mathrm{un}}$ satisfy:",
                        "   $$w_{\\mathrm{for}} \\oplus w_{\\mathrm{aft}} \\oplus w_{\\mathrm{un}} = w_{\\mathrm{whole}} \\iff w_{\\mathrm{un}} = w_{\\mathrm{whole}} \\oplus w_{\\mathrm{for}} \\oplus w_{\\mathrm{aft}}.$$",
                        "3. **Mahalanobis Pythagorean `retained_split` Identity**: Under positive-definite block covariance $C = \\begin{pmatrix} C_{II} & C_{IJ} \\\\ C_{JI} & C_{JJ} \\end{pmatrix}$ with Schur complement $S = C / C_{II} = C_{JJ} - C_{JI} C_{II}^{-1} C_{IJ}$, quadratic residual energy splits without cross-term leakage into visible marginal energy plus conditional retained residual energy:",
                        "   $$e^T C^{-1} e = \\underbrace{e_I^T C_{II}^{-1} e_I}_{\\text{visible}} + \\underbrace{(e_J - C_{JI} C_{II}^{-1} e_I)^T S^{-1} (e_J - C_{JI} C_{II}^{-1} e_I)}_{\\text{retained}}.$$",
                        "4. **Minimal Mirror Asymmetry in Single-Bit `[7,4,3]` Syndrome Healing**: Under 7-bit coordinate reversal $\\mathrm{mirror}_7(v)_i = v_{6-i}$, every non-central ($i \\ne 3$) single-bit error perturbation away from a palindromic codeword satisfies $\\mathrm{wt}\\bigl(v \\oplus \\mathrm{mirror}_7(v)\\bigr) = 2$, providing the minimal two-bit mirror-asymmetry signature that guides single-step syndrome healing.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Section-Change Coboundary Law**: When a right-inverse section changes from $s$ to $s'$ ($q \\circ s = q \\circ s' = \\mathrm{id}$), how does the section residual $r(x; s) = x - s(q(x))$ transform?",
                "Subtracting $r(x; s) = x - s(q(x))$ from $r(x; s') = x - s'(q(x))$ cancels $x$ identically and leaves the exact kernel coboundary $r(x; s') - r(x; s) = s(q(x)) - s'(q(x)) \\in \\ker(q)$, preserving lossless reconstruction $s'(q(x)) + r(x; s') = x$ and the cohomology class $[\\kappa_s] \\in H^2(I_p; \\ker q)$.",
            ),
            (
                "**Transported Section Cocycle $O_s(m, au, ph)$ & Mahalanobis `retained_split`**: Why must $\\kappa_s$ be fixed before scaling in $O_s(m, au, ph)$, and how does $e^T C^{-1} e$ decompose across visible $I$ and retained $J$?",
                "Because $\\kappa_s(ph + au) - \\kappa_s(ph)$ telescopes across $a$ transported phases rather than $a$ copies of $\\kappa_s(h + u) - \\kappa_s(h)$, $O_s(m, au, ph) = a\\,O_{\\mathrm{can}}(m, u, h) + (\\kappa_s(ph + au) - \\kappa_s(ph))/m$ (`22,638` & `67,914` verified instances). Block LDU inversion of $C$ splits $e^T C^{-1} e$ orthogonally into $e_I^T C_{II}^{-1} e_I$ (`visible`) plus $(e_J - C_{JI} C_{II}^{-1} e_I)^T (C / C_{II})^{-1} (e_J - C_{JI} C_{II}^{-1} e_I)$ (`retained`).",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-UNDERSCORE",
        "subpath": "UNDERSCORE/UNDERSCORE_DOSSIER.md",
        "symbol_display": "`_` (`U+005F = 0x5F = 95`, Subscript Index `x(1)`, Unfilled Slot `____`, `'_' ^ ' ' == 0x7F`)",
        "glyphs": ("_",),
        "name": "The 5th Foundational Dossier `_` (`UNDERSCORE`) — Subscript Index `x(1)` as Covariant Occurrence Coordinate, Unfilled Template Slot `____` vs. Numeric Zero `0`, 4 Open Extension Bits in $A(r) \\to A(r+1)$ & 7-Bit Complement `'_' ^ ' ' == 0x7F`",
        "short_title": "Covariant Subscript Seat, Unfilled Template Slot & Space Complement",
        "operator_atlas_ids": "`OP-UNDERSCORE-SCRIPT`, index vs. value distinction, occurrence vs. state distinction, `[8,4,4]` subscript syntax constraints (`1100, 1101, 1110`), higher-width code lift ($A(r) \\to A(r+1)$), `ISO/IEC 40314` (`<msub>`, `<msubsup>`), `ISO 80000-2`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:passive_storage_balance",
            "magnetic:section_independent_calibration"),
        "greek_interlocks": "`nu_p` ($p$-adic valuation subscript $p$), `Gamma_overlap` (carry cocycle across subscripted steps), `Iota_incidence` (seat inclusion), `Delta` (coboundary $\\Delta x_n = x_{n+1} - x_n$ between subscripted seats)",
        "latin_counterparts": "`MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`, `OP-UNDERSCORE-SCRIPT`, `CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`, `CONCEPT-EQUIPOISE`, ASCII Space `' '` (`0x20 = 32`, `'_' ^ ' ' = 0x7F`)",
        "bound_carrier": (
            "Establishes `_` (`U+005F = 0x5F = 95 = 0b1011111`) as the **5th Foundational Pillar** alongside `MOD`, `Q`, `R`, and `RESIDUAL`, uniting seven mathematical and substrate roles: "
            "\n  1. **Spatial Syntax Class 4 — Subscript Index `x(1)` as Covariant Occurrence Coordinate**: "
            "When the `[8,4,4]` code space punctures into `[7,4,3]` locality, superscript (`x^1`, contravariant order/exponent `1000..1011`) and subscript (`x(1)`, covariant occurrence coordinate `1100..1110`) separate vertically from horizontal adjacency (`3x`, `0001..0011`) and the horizontal fraction bar (`a/b`, `0100..0111`). Subscript `_` is localized downward by three syntactic constraints: "
            "\n     - **`1100` (`0xC3`, weight `4`)**: Context/semantics assignment does not alter individual entity identity (forces the state index downward into `x_i`); "
            "\n     - **`1101` (`0xD4`, weight `4`)**: Guarantees exact discrete step counting via the lower index `a_n`; "
            "\n     - **`1110` (`0xE8`, weight `4`)**: Separates coordinate indexing from truth evaluation (a subscript records a witness slot while truth is decided by invariant equations such as $\\Delta = 0$); "
            "\n  2. **Unfilled Template Slot `____` vs. Numeric Zero `0` in Numeral Typing**: "
            "Every numeral `0..9` is typed across `(Cardinal Quantity, Ordinal Position, Unfilled Template Slot ____)`, distinguishing an open relational argument slot from scalar zero `0`; "
            "\n  3. **9-Slot Balanced Template Seat `____` at Midpoint $Q^*$**: "
            "At the equilibrium configuration $Q^* = (1, 5, \\text{'\\_\\_\\_\\_'}, 4, 1/2, 0, (4, 8), 0.5)$, the 4-underscore token `'____'` explicitly designates an unfilled template slot holding centered zero-discrepancy balance ($E(h) = m y(h) - d = 0$), preventing an open slot from being coerced into whitespace `' '` or numeric zero `0`; "
            "\n  4. **4 Open Extension Bits in Higher-Width Code Lift ($A(r) \\to A(r+1)$)**: "
            "When all 16 `[8,4,4]` codewords (`0000..1111`) complete the rank-$r$ lattice and lift to the next Hamming width $A(r) \\to A(r+1)$, the prefix bit doubles the space while leaving **4 open extension bits** (`____`) ready to bind new coordinate slots; "
            "\n  5. **7-Bit Hardware All-Ones Codeword & Complement of ASCII Space (`'_' ^ ' ' == 0x7F`)**: "
            "In `hamming7_return`, `'_'` (`95 = 0b1011111`, popcount 6) decodes to the all-ones `[7,4,3]` codeword `0x7F = 127` with syndrome `6` and error leader `0x20 = 32`, while ASCII Space `' '` (`32 = 0b0100000`, popcount 1) decodes to the all-zeros `[7,4,3]` codeword `0x00 = 0` with the same syndrome `6` and leader `0x20 = 32` (`95 + 32 = 127`, `'_' ^ ' ' = 0x7F`); "
            "\n  6. **Explicit Functional Argument Discipline**: "
            "In general parameter-free laws, fixed numeral subscripts and exponents (`x(1), x(2), g^2`) expand into explicit functional arguments and self-products (`C(M; u, h)`, `e(0)`, `w(i)w(j)`, `g * g`), showing that `_` denotes an explicit relational argument binding rather than typographical ornament; "
            "\n  7. **Identifier & File-Substrate Boundary Connector**: "
            "Across module filenames (`UNDERSCORE_DOSSIER.md`, `MOD_DOSSIER.md`) and identifiers (`hamming7_return`, `passive_storage_balance`), `_` binds multi-word tokens into a single addressable unit."
        ),
        "bound_quotient": (
            "1. **Seat / Index Projection (`stem_sub -> q_sub(stem)`)**: Projects a family `stem` onto its local coordinate at index `sub` under constraint `1100`. "
            "2. **Unfilled-Slot Equilibrium Projection**: Maps the balanced 9-slot configuration onto the centered zero-discrepancy state $E(h) = 0$ without conflating `____` with numeric zero `0`. "
            "3. **7-Bit Hamming Codeword Projection**: $\\kappa(\\mathtt{'\\_'}) = \\mathtt{0x7F} = 127$ (the all-ones `[7,4,3]` codeword)."
        ),
        "bound_section": (
            "1. **Ground-Index Section (`sub = 0`)**: Anchors a translation-invariant difference family $\\Delta^k x = 0$ at its ground coordinate $x_0$. "
            "2. **Balanced Midpoint Section ($Q^*$)**: $Q^* = (1, 5, \\text{'\\_\\_\\_\\_'}, 4, 1/2, 0, (4, 8), 0.5)$."
        ),
        "bound_void": (
            "1. **Local-vs-Global Boundary Observability**: "
            "Locally at a single subscripted coordinate $x_i$, first differences $\\Delta x_i = x_{i+1} - x_i$ ($m=2$) and second differences $\\Delta^2 x_i$ ($m=3$) are invisible; conversely, an unindexed aggregate sum $S = \\sum x_i$ erases individual indices `_i` unless paired with centered residuals $p_i = N x_i - S$. "
            "\n  2. **Error Leader Residual ($\\epsilon(\\mathtt{'\\_'}) = \\mathtt{0x20}$)**: "
            "The single bit `0x20 = 32` (ASCII Space `' '`) separating `'_'` (`0x5F`) from the all-ones `[7,4,3]` codeword `0x7F`."
        ),
        "exaptation_from_whole": (
            "1. **Syntactic Isolation of Covariant Subscript `x(1)` (`1100, 1101, 1110`)**: "
            "Because bare symbolic operators do not carry entity identity (`1100`), cannot independently guarantee discrete counting precision (`1101`), and do not evaluate external truth (`1110`), 2D mathematical notation places the covariant occurrence index below the baseline as subscript `_`. "
            "\n  2. **Why `'_'` (`0x5F`) Decodes to `0x7F` (`1111111_2`)**: "
            "In 7-bit ASCII, `'_'` (`0b1011111`) lights every bit of `0x7F` except bit 5 (`0x20`, Space `' '`). Syndrome decoding identifies bit 5 as the single-bit erasure and restores `'_'` directly to the complete 7-bit codeword `0x7F = 1111111_2`."
        ),
        "exaptation_to_siblings": (
            "1. **Completes the Core Foundational Quintet (`MOD`, `Q`, `R`, `RESIDUAL`, `UNDERSCORE`)**: "
            "`MOD` and `Q` partition Euclidean division across the horizontal bar, `R` holds surviving incidence, `RESIDUAL` holds section fibers $x - s(q(x))$, and `UNDERSCORE` (`_`) holds covariant indexing, unfilled template slots `____`, and 4 open extension bits in $A(r) \\to A(r+1)$. "
            "\n  2. **Pairs Vertically with Superscript `^` (`OP-CARET`)**: "
            "Together, contravariant superscript $x^1$ (`1000..1011`) and covariant subscript $x(1)$ (`1100..1110`) form the mixed tensor/cotensor slot pair $x_i^k$ (`<msubsup>`)."
        ),
        "selective_null": (
            "1. **Coboundary Anchor Cancellation ($\\Delta(s(0), s(2)) = \\Delta(s(0), s(1)) + \\Delta(s(1), s(2))$)**: Shifting the ground subscript anchor $s(0)$ by a constant offset cancels under first differences $\\Delta$. "
            "2. **Centered Zero-Discrepancy Balance at `____` ($Q^*$)**: At the unfilled template slot `'____'`, the centered discrepancy $E(h) = m y(h) - d = 2(1) - 2 = 0$ vanishes identically."
        ),
        "countercorollary_law": (
            "**Three Complement Laws of `_` (`UNDERSCORE`)**: "
            "\n  1. **7-Bit Hardware Complement (`'_' ^ ' ' == 0x7F`)**: "
            "$$\\mathtt{'\\_'} \\;(\\mathtt{0x5F} = 95) \\;\\oplus\\; \\mathtt{'\\ '} \\;(\\mathtt{0x20} = 32) = \\mathtt{0x7F} \\;(127), \\qquad \\kappa(\\mathtt{'\\_'}) = \\mathtt{0x7F}, \\qquad \\kappa(\\mathtt{'\\ '}) = \\mathtt{0x00}, \\qquad \\epsilon(\\mathtt{'\\_'}) = \\epsilon(\\mathtt{'\\ '}) = \\mathtt{0x20}.$$ "
            "\n  2. **Vertical Index/Exponent Symmetry ($x(1)$ vs. $x^1$)**: "
            "In `[8,4,4]`, the subscript constraint block `1100..1110` (high bits `11`) and superscript block `1000..1011` (high bits `10`) are adjacent 4-codeword cosets separated by bit 2 (`0100`, the horizontal fraction bar), pairing covariant seat identity below with contravariant scale/power above. "
            "\n  3. **ASCII Shift Identities (`'_' ^ '-' == 0x72 = 'r'` and `'_' ^ 'R' == 0x0D = '\\r'`)**: "
            "XORing `'_'` (`95`) with `'-'` (`45`) yields `'r'` (`114`, index-4 letter of `'description'`), and XORing `'_'` (`95`) with `'R'` (`82`) yields `0x0D = 13` (Carriage Return `\\r`)."
        ),
        "are_oeis": "Positive integer subscript indices $1, 2, 3, \\dots$, non-negative subscript indices $0, 1, 2, \\dots$, constant unit step indices $1, 1, 1, \\dots$",
        "not_oeis": "Constant zero sequence $0, 0, 0, \\dots$ (distinct from the unfilled template slot `____` and space codeword $\\kappa(\\mathtt{'\\ '}) = 0$)",
        "bespoke_sections": (
            (
                "Four Syntactic & Algebraic Roles of `'_'` Under `'_' ^ ' ' = 0x7F`",
                "\n".join(
                    [
                        "In 7-bit ASCII, underscore `'_'` (`0x5F = 95 = 0b1011111`, weight `6`, decoding to `[7,4,3]` codeword `0x7F = 127`) and space `' '` (`0x20 = 32 = 0b0100000`, weight `1`, decoding to `0x00 = 0`) are exact bitwise complements (`95 + 32 = 127`, shared error leader `0x20`), partitioning four distinct structural roles:",
                        "",
                        "| Role | Notation / Syntax | Mathematical Action | What Collapses If Stripped to `' '` or `0` |",
                        "|---|---|---|---|",
                        "| **1. Open Functor Slot** | `f(_)` and `'____'` at $Q^*$ | Marks an explicit typed argument placeholder $f(-) : X \\to Y$ or balanced equilibrium slot ($E(h) = m y(h) - d = 0$) | Coerces an unapplied functor or open slot into numeric zero `0` or syntax error |",
                        "| **2. Covariant Subscript** | `x_i`, `nu_p`, `101_2`, `H_J` | Binds occurrence address, prime modulus, radix, or restriction below baseline (`[8,4,4]` seats `1100..1110`, `<msub>`) | Flattens `x_2` and `x^2` into `x2` and merges `nu_p` with product $\\nu \\cdot p$ |",
                        "| **3. Identifier Binder** | `a_b` (`passive_storage_balance`, `K_cd`) | Joins multi-word tokens across lexical boundaries into one atomic symbol | Splits one identifier at `' '` (`0x20`) or misparses `K_cd` as $K \\cdot c \\cdot d$ |",
                        "| **4. Blank Separator & Lift** | `'_' ^ ' ' = 0x7F` & `____` in $A(r) \\to A(r+1)$ | Makes silent whitespace visible in 1D streams and represents the `4` open extension bits when lifting code rank | Drops field boundaries and loses the 4-bit extension width |",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Four Roles of `'_'` & `'_' ^ ' ' = 0x7F`**: Why does `'_'` (`0x5F = 95`) decode to the all-ones `[7,4,3]` codeword `0x7F`, and how do its four syntactic roles prevent collisions?",
                "Because `0x5F = 0b1011111` differs from `0x7F = 0b1111111` only at bit 5 (`0x20`, ASCII space `' '`), `[7,4,3]` decoding maps `'_'` to `0x7F` and `' '` to `0x00` with shared leader `0x20`. Across 1D/2D syntax, `'_'` separates open functor slots `f(_)`, covariant subscripts `x_i`, atomic identifiers `a_b`, and visible blank/extension slots from silent whitespace `' '` and numeric `0`.",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-PRESENTATION",
        "subpath": "PRESENTATION/PRESENTATION_DOSSIER.md",
        "symbol_display": "`PRESENTATION` (`P` `0x50` $\\oplus$ `/` `0x2F` $= \\mathtt{0x7F}$, 5 Spatial Syntactic Displacements, $I - I^T = 0$)",
        "glyphs": ("P", "/", "^", "_", "3x"),
        "name": "The 6th Foundational Dossier `PRESENTATION` — Intrinsic Spatial Representation Across 5 Syntactic Displacements, Bias Deconvolution & Undirected Symmetric Co-Incidence ($I - I^T = 0$)",
        "short_title": "Five 2D Spatial Displacements, Bias Deconvolution & Symmetric Co-Incidence",
        "operator_atlas_ids": "`FOUNDATIONAL-PRESENTATION`, [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md), `PRES_01..PRES_19` (`5` spatial displacements, bias deconvolution, `16`-codeword partition, diagnostic tenets), `CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`, `CONCEPT-AT-REST-WARDING`, `ISO/IEC 40314`, `ISO 80000-2`, `ISO/IEC 19775`, `ISO 10303`",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:join_projection_order"),
        "greek_interlocks": "`kappa` ($\\kappa(m; v, h) - \\kappa(m; v,\\sigma(u, h))$ flat delta-cancellation & $\\kappa R = 1$ presentation split), `sigma` ($\\sigma(u, h)$ cyclic phase permutation), `Xi` (3-point mixed defect $\\Xi(u,v,w)$), `Gamma_overlap` ($2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ symmetric co-presence)",
        "latin_counterparts": "`MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`, `FOUNDATIONAL-UNDERSCORE`, `LAT-P`, `OP-SLASH` (`/`, `'P' ^ '/' == 0x7F`)",
        "bound_carrier": (
            "Establishes **`PRESENTATION`** (`FOUNDATIONAL-PRESENTATION`, [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md)) as the **6th Foundational Pillar** alongside `MOD`, `Q`, `R`, `RESIDUAL`, and `UNDERSCORE` (`_`), defining intrinsic spatial representation after stripping coordinate, hub, and traversal-order biases: "
            "\n  1. **Intrinsic Spatial Representation Across the 5 Spatial Syntactic Displacements**: "
            "Two-dimensional mathematical notation arises systematically from the **16 `[8,4,4]` structural boundary constraints (`0000..1111`)** mapped into **5 Spatial Syntactic Displacements**: "
            "(i) `1: Adjacency (3x)` (`0001..0011`, implicit multiplication `U+2062`), (ii) `2: Horizontal Fraction Bar` $\\frac{\\text{Top}}{\\text{Bottom}}$ (`0100..0111`, with $\\kappa R = 1$), (iii) `3: Superscript` $x^k$ (`1000..1011`, contravariant scale/exponent), (iv) `4: Subscript` $x_i$ / `_` (`1100..1110`, covariant occurrence coordinate), and (v) `5: Boundary Mask & Higher-Width Extension` (`0000` & `1111` $\\to A(r) \\to A(r+1)$ with 4 open extension bits). "
            "Hardware complement: `'P'` (`0x50 = 80`) and `'/'` (`0x2F = 47`) satisfy `'P' ^ '/' == 0x7F` (`80 + 47 = 127`). "
            "\n  2. **Undirected Symmetric Co-Incidence (`I(f, g) = I(g, f)`, `I - I^T = 0`)**: "
            "Keep both directions of each inline link first. A missing reverse link and a missing pair are different observations. Taking the union with the transpose then gives **undirected symmetric co-incidence** $I(f, g) = I(g, f) \\in \\{0, 1\\}$ (`I - I^T = 0`) and symmetric two-column incidence $s_j(x, y) = H(j, x) + H(j, y) \\in \\{0, 1, 2\\}$ (`2` = shared agreement, `1` = boundary contrast, `0` = joint exclusion)."
            "\n  3. **Dimensional Orientation Across Orthogonal Strata**: "
            "Stepping vertically into superscript ($x^k$), downward into subscript ($x_i$), across the fraction line ($\\frac{\\kappa}{1} = \\frac{1}{R}$), or into juxtaposition (`3x`) changes dimensional stratum across an angulated aperture rather than traversing a 1D origin-to-destination arrow. "
            "\n  4. **Deconvolution of the Five Representation Biases (`PRES-06-FIVE-MASKED-BIASES`)**: "
            "\n     - **(a) Hub / Origin Bias**: Choosing an arbitrary reference vertex to define directional spokes is removed by uncentered symmetric co-incidence $I(f, g) = I(g, f)$ and pairwise variance $\\sum_{h<k}(y(h) - y(k))^2 = r(m-r) + 2m\\,k(y)$; "
            "\n     - **(b) Directed-Arrow Bias**: Convolving static identity $A = B \\text{ at } (s)$ with a 1D arrow $A \\to B$ is removed by static incidence and placed composition $\\Delta_p(G \\circ F)(d) = \\Delta_{F(p)} G(\\Delta_p F(d))$; "
            "\n     - **(c) Curvature-Chart Bias**: Mistaking the fraction-bar split $\\kappa = 1/R$ for intrinsic substrate curvature is removed by the flat difference identity $\\Gamma(m; u, v, h) = \\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$ and $\\kappa R = 1$; "
            "\n     - **(d) Traversal-Order Bias**: Conflating text serialization order (`left-to-right` or loop order) with mathematical dependence is removed by simultaneous constraints and reversal symmetry $D_{\\mathrm{rev}(\\nu)}(m-h) = -D(\\nu; h)$; "
            "\n     - **(e) Omitted-Coordinate Bias**: Treating an omitted kernel coordinate as lost rather than co-present is removed by explicit residual placement (`PRIOR-COLLAPSE`, `NEXT-SCENE`, or `PHASE-NUMERAL`), while the **Three Presentation Forms of One State** (`E(n)` element form, `Dl(n)` width-`m` delimited tuple, `T(n)` multi-index grid) and the **Typographic Spacing Hierarchy** (`zero-space` = subset, `word-space` = set, `line-break` = superset, `page-break` = supraset) organize the reference scene context (`Contain + Exclusion = Scene Context`) without partitioning the underlying state. "
            "\n  5. **Representation Closure by Arbitrary-Arity Constraint Blocking & the `PRESENTATION/` Suite (`PRES_01..PRES_19`)**: "
            "For any family of observations a target is constant on each joint fiber precisely when every difference in target value is visible in some observation. Inputs agreeing on the generators agree on every Boolean combination by induction on complements, unions and intersections. For example, parity and its complement both leave 1 and 3 tied. The second binary digit differs. On an infinite set, separation alone need not imply a finite Boolean expression. For example, singleton predicates distinguish all integers, yet finite combinations describe only finite or cofinite subsets. Check $U(x; A)$, $D(A; q)$, $C(y)$, $H(E)$ and $I-I^T$ separately. Symmetric incidence alone allows the parity tie. "
            "The 16 `[8,4,4]` codewords partition across the 5 syntactic displacements as `1 + 3 + 4 + 4 + 3 + 1 = 16` (`0000` ground identity, `0001..0011` adjacency, `0100..0111` fraction bar, `1000..1011` superscript, `1100..1110` subscript, `1111` upper boundary), and every component is detailed in [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) and `PRES_01..PRES_19`. "
            "Executable physical-instrument verification in [`demonstrators/presentation_deck_hamming_instrument.py`](dossier://demonstrators/presentation_deck_hamming_instrument.py) confirms the identical `[7,4,3]` decomposition (`'P' 0x50 -> cw 0x52 syn 2`, `'^' 0x5E -> cw 0x1E syn 7`, `'_' 0x5F -> cw 0x7F syn 6`, `'/' 0x2F -> cw 0x2D syn 2`), the `16 x 8` periodic tiling over all `128` words with `0x7F` folding `16` basins into `8` mirror-pairs, the carry-XOR identity $u + v = (u \\oplus v) + 2(u \\mathbin{\\&} v)$ (`256/256` linear XOR vs. `88/256` nonlinear AND codeword closure), and Fano-line delimiter closure `'[' (5), ',' (1), ']' (4)` ($5 \\oplus 1 \\oplus 4 = 0$)."
        ),
        "bound_quotient": (
            "1. **Spatial Syntax Projection**: Maps the 16 `[8,4,4]` syntactic limits (`0000..1111`) onto the 5 two-dimensional syntactic displacements (`Adjacency 3x`, `Fraction Bar a/b`, `Superscript x^k`, `Subscript x_i`, `Boundary Mask`). "
            "2. **View / Restriction Projection**: Restricts the full relation onto a sub-family $J \\subseteq \\Omega$ (`two-coordinate`, `eight-coordinate`, `complementary-subset`, `full-carrier`) without altering underlying incidence."
        ),
        "bound_section": (
            "1. **Bias-Deconvolved Static Section**: Lifts any rendered expression back to its uncentered simultaneous incidence relation $(K, A(\\mathfrak R), N(\\mathfrak R))$ with $\\kappa R = 1$ and $I(f, g) = I(g, f)$. "
            "2. **ISO `<semantics>` Parallel-Markup Section (`ISO/IEC 40314`)**: Binds Presentation markup (`<mrow>/<mfrac>/<msup>/<msub>`) to Content markup (`<apply>/<csymbol>`) on the same occurrence."
        ),
        "bound_void": (
            "**Deconvolved Chart Artifact vs. Intrinsic Relation**: "
            "Rendering onto a 1D byte stream or 2D page introduces layout coordinates (reading order, fraction-bar split of $\\kappa$ and $R$, basepoint choice $p$). "
            "Isolating the presentation chart deconvolves chart artifacts (hub bias, directed-arrow bias, curvature-chart bias, traversal order) from the invariant relation."
        ),
        "exaptation_from_whole": (
            "1. **From Biased Directed Counts to Symmetric Co-Incidence (`I - I^T = 0`)**: "
            "Imposing directed arrows $f \\to g$ on an undirected incidence relation introduces artificial skew-symmetric edge counts whose global sum vanishes trivially ($\\kappa(m; u, h) - \\kappa(m; u, h) = 0$). Stripping those injected directional biases reveals the invariant symmetric two-column incidence $H(j, f) + H(j, g) \\in \\{0, 1, 2\\}$ and unattained joint pairs $N(\\mathfrak R) = U(\\mathfrak R) \\cap !A(\\mathfrak R)$. "
            "\n  2. **Dimensional Displacement Instead of 1D Traversal**: "
            "Moving between baseline $x$, superscript $x^k$, subscript $x_i$, and fraction bar $\\frac{a}{b}$ transitions between orthogonal syntactic dimensions determined by the 16 `[8,4,4]` structural constraints."
        ),
        "exaptation_to_siblings": (
            "Completes the **Foundational Sextet (`MOD`, `Q`, `R`, `RESIDUAL`, `UNDERSCORE`, `PRESENTATION`)**: "
            "`MOD` and `Q` occupy the fraction-bar split; `R` holds the surviving incidence; `RESIDUAL` holds the co-present section fiber; `UNDERSCORE` holds the covariant subscript slot; and `PRESENTATION` defines the bias-deconvolved spatial framework uniting all 5 displacements."
        ),
        "selective_null": (
            "1. **Skew-Symmetric Arrow Annihilation (`I - I^T = 0`)**: Symmetrizing co-incidence $I(f, g) = I(g, f)$ and applying delta-cancellation $\\Gamma(m; u, v, h) = \\kappa(m; v, h) - \\kappa(m; v,\\sigma(u, h))$ eliminates artificial origin terms $\\kappa(m; u, h) - \\kappa(m; u, h) = 0$. "
            "2. **Scale-Product Identity ($\\kappa \\cdot R - 1 = 0$)**: Dissolves the fraction-bar split between Curvature $\\kappa$ (numerator) and Radius $R$ (denominator)."
        ),
        "countercorollary_law": (
            "**Complement Laws of `PRESENTATION`**: "
            "\n  1. **7-Bit Hardware Complement (`'P' ^ '/' == 0x7F`)**: "
            "$$\\mathtt{'P'} \\;(\\mathtt{0x50} = 80 = \\mathtt{0b1010000}) \\;\\oplus\\; \\mathtt{'/'} \\;(\\mathtt{0x2F} = 47 = \\mathtt{0b0101111}) = \\mathtt{0x7F} \\;(127), \\qquad 80 + 47 = 127, \\qquad \\mathrm{popcount}(80) + \\mathrm{popcount}(47) = 2 + 5 = 7.$$ "
            "\n  2. **Constraint-and-Syntax Partition (`1 + 3 + 4 + 4 + 3 + 1 = 16`)**: "
            "The 16 `[8,4,4]` boundary limits partition symmetrically across the 5 spatial displacements (`0000`, `0001..0011`, `0100..0111`, `1000..1011`, `1100..1110`, `1111`), matching the binomial profile `(1, 4, 6, 4, 1)` upon pairing interior widths. "
            "\n  3. **Dimensional Orientation vs. 1D Linearity**: "
            "At-rest co-presence across an angulated aperture replaces 1D source-to-destination arrows while maintaining `I - I^T = 0`."
        ),
        "are_oeis": "Dyadic slice self-sum $B(s) = s\\cdot 2^{s-1}$ under reversal symmetry, floor-quotient and divisibility tables $(\\lfloor n/k \\rfloor,\\, [k \\mid n])$ in $H^T = Q K = S D K$, constant unit vertical displacements $1$",
        "not_oeis": "Identically zero skew-symmetric bias $I - I^T = 0$ and zero self-canceling delta terms $\\kappa(m; u, h) - \\kappa(m; u, h) = 0$",
        "bespoke_sections_fn": _make_operator_16_nots_bespoke_fn(include_open_paren_anchor=False),
        "extra_questions": (
            (
                "**`1 + 3 + 4 + 4 + 3 + 1 = 16` Operator Null-Capability Partition**: How do the 16 `[8,4,4]` codewords (`0000..1111`) generate the 5 spatial displacements of 2D mathematical notation?",
                "Each `[8,4,4]` codeword indexes an exact capability absent from inline 1D operator tokens: `0000` (`1`) is the unapplied lower mask, `0001..0011` (`3`, XOR `0x00`) define horizontal adjacency `3x`, `0100..0111` (`4`, XOR `0x00`) define the horizontal vinculum bar `Top/Bottom` ($\\kappa R = 1$), `1000..1011` (`4`, XOR `0x00`) define contravariant superscripts $x^k$, `1100..1110` (`3`) define covariant subscripts $x_i$, and `1111` (`1`) closes the upper aperture/extension mask.",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-OFFSET",
        "subpath": "OFFSET/OFFSET_DOSSIER.md",
        "symbol_display": "`OFFSET` ($R_{\\mathrm{set}}(m,b)$, $\\Xi(u,v,w)$, $\\tau(x,d)=(x+d,-d)$, $P \\circ P = P$)",
        "glyphs": ("O", "Δ", "Ξ", "0"),
        "name": "The 7th Foundational Dossier `OFFSET` — Second-Order Step Difference $\\Xi(u,v,w)$, Discrete Pair-Relation Set $R_{\\mathrm{set}}(m,b)$, Step-Reversal Symmetry $\\tau(x,d)=(x+d,-d)$, Idempotent Representation Reduction ($P \\circ P = P$) & Zero-Sum Phase Balance",
        "short_title": "Affine Run Levers, Complement-Transfer, Horizon Bit & Scope Re-Centering",
        "operator_atlas_ids": "`FOUNDATIONAL-OFFSET`, `FOUNDATIONAL-ORDER`, `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-R`, `FOUNDATIONAL-RESIDUAL`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-MOD`, subtraction (`-`), finite difference (`Delta`), coboundary, translation/shift, operation residual",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "magnetic:common_reference_return",
            "magnetic:grounded_harmonic_offset"),
        "greek_interlocks": "`Delta` (coboundary composition $\\Delta(s(0), s(2)) = \\Delta(s(0), s(1)) + \\Delta(s(1), s(2))$), `Xi` (second-order step/parallelogram difference $\\Xi(u, v, w) = (F(u) - F(v)) - (F(u - v + w) - F(w))$), `Gamma_overlap` (delta-cancellation $\\Gamma(m; u, v)(h) = \\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$), `rho` (remainder difference $-\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(m; u, h) - \\rho(m; v, h)$)",
        "latin_counterparts": "`LAT-O`, `DIGIT-0` (`'O' ^ '0' == 0x7F`), `FOUNDATIONAL-R`, `FOUNDATIONAL-RESIDUAL`, `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-ORDER`, `FOUNDATIONAL-Q`, `MOD`",
        "bound_carrier": (
            "Establishes **`OFFSET`** (`FOUNDATIONAL-OFFSET`, [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md)) as the **7th Foundational Pillar**, uniting six exact laws: "
            "\n  1. **Full Discrete Pair-Relation Set $R_{\\mathrm{set}}(m, b)$ & Second-Order Step/Parallelogram Difference $\\Xi(u, v, w)$**: "
            "A single translation $x \\mapsto x + d$ shifts the origin without closing a relation; evaluating relative shifts $(x, x+d)$ across base $x \\in \\{0..m-1\\}$ and nonzero step $d \\in \\{1..m-1\\}$ generates the full discrete pair-relation set: "
            "$$R_{\\mathrm{set}}(m, b) = \\Bigl\\{\\bigl(x,\\; d,\\; \\Sigma(m, b; x, d),\\; \\Delta(m, b; x, d)\\bigr) : x \\in \\{0..m-1\\},\\; d \\in \\{1..m-1\\}\\Bigr\\},$$ "
            "where $\\Sigma(m, b; x, d) = q(m, b; x) + q(m, b; x+d)$ and $\\Delta(m, b; x, d) = q(m, b; x+d) - q(m, b; x) = q(m, b; d) + c(m, b; x, d)$. "
            "Across three calibration sections $(s(0), s(1), s(2))$ in `section_independent_calibration`, $\\Delta(s(0), s(2)) = \\Delta(s(0), s(1)) + \\Delta(s(1), s(2))$ cancels $s(1)$, while the 4-point **second-order step/parallelogram difference**: "
            "$$\\Xi(u, v, w) = \\bigl(F(u) - F(v)\\bigr) - \\bigl(F(u - v + w) - F(w)\\bigr) \\in \\{-1, 0, +1\\}$$ "
            "cancels linear drift identically and recovers exact remainder differences without division or `mod`: "
            "$$-\\sum_{j \\in (\\mathbb{Z}/m\\mathbb{Z})\\setminus\\{0\\}} \\Xi(u, v, v + j) = \\rho(m; u, h) - \\rho(m; v, h).$$ "
            "\n  2. **Step-Reversal Symmetry $\\tau(x, d) = (x+d, -d)$**: "
            "Under the involution $\\tau(x, d) = (x + d, -d)$ ($\\tau \\circ \\tau = \\mathrm{id}$), the symmetric sum is invariant ($\\Sigma(x+d, -d) = \\Sigma(x, d)$) while the antisymmetric difference negates ($\\Delta(x+d, -d) = -\\Delta(x, d)$), yielding exact cancellation $\\Delta(x, d) + \\Delta(x+d, -d) = 0$ (and $\\Delta(m, b; x, m-d) + \\Delta(m, b; x+m-d, d) = b$ on the cyclic window). "
            "\n  3. **Idempotent Representation Reduction ($D(J; P) = \\varnothing \\implies P \\circ P = P$)**: "
            "Whenever a representation layer $P$ adds zero distinguishing power relative to $J$ ($D(J; P) = \\varnothing$, so $E(J \\cup \\{P\\}) = E(J)$), it satisfies the idempotent reduction $P \\circ P = P$ and collapses redundant presentation wrappers without changing any implication $J \\Longrightarrow q$. "
            "\n  4. **Zero-Sum Centered Phase Balance on Non-Integer Rational Slopes ($bd/m \\notin \\mathbb{Z}$)**: "
            "Whenever the rational slope $p(m, b; d) = b d / m = q(m, b; d) + r(m, b; d)/m \\notin \\mathbb{Z}$ ($m \\nmid b d$) is non-integer, floor quantization produces local carry steps $c(m, b; x, d) \\in \\{0, 1\\}$ and phase discrepancies $\\Omega(m; d, x, h) = m V(m; d, x, h) - d x$, yet their centered phase and step sums cancel identically to zero: "
            "$$\\sum_{h=0}^{m-1} \\Omega(m; d, x, h) = 0, \\qquad \\sum_{x=0}^{m-1}\\bigl(m\\,\\Delta(m, b; x, d) - b d\\bigr) = 0, \\qquad U(x; A) = 0, \\qquad I - I^T = 0,$$ "
            "paired in 7-bit ASCII via **`'O'` (`0x4F = 79`) $\\oplus$ `'0'` (`0x30 = 48`) $= \\mathtt{0x7F}$ (`127`)**. "
            "\n  5. **Operational Transform Intertwining & Static Parallel Grid Invariance**: "
            "Given carrier $K$, reading $O(J; -)$, and transform $T : K \\to K'$, an induced map $\\widehat{T} : O(J; K) \\to O(J'; K')$ exists if and only if the operation residual vanishes: "
            "$$R(T, O; x) := O(J'; T(x)) - \\widehat{T}\\bigl(O(J; x)\\bigr) = 0 \\iff \\mathrm{Eq}(O, J) \\subseteq \\mathrm{Eq}(O(J'; -) \\circ T) \\iff D(J; O(J'; -) \\circ T) = \\varnothing.$$ "
            "When $D(J; O(J'; -) \\circ T) \\ne \\varnothing$, the nonzero residual identifies the missing fiber coordinate $J' \\setminus J$. In static form (free of traversal-order artifacts), pointwise centered zero sum holds for every step $d$ and global reversal cancellation holds across all steps $\\{d\\}$ across all four grid directions (rows, columns, main diagonals, antidiagonals). "
            "\n  6. **Seven-Row Complement Balance ($Z - C = \\mu$), Horizon-Bit Alias Selection ($3^k \\Delta \\equiv \\mu\\delta - C \\pmod{2\\mu}$), Three-Word XOR Balance & `10 -> 01` Exchange Law**: "
            "Along any length-$m$ parity run ($W = 2^m, M = 3^k, \\mu = W - M$), forward offset $C = W v - M u$ on $-1$ and complement offset $Z = M \\bar{u} - W \\bar{v}$ on $0$ satisfy $Z - C = \\mu$ and $\\Delta + \\bar{\\Delta} = \\mu$ ($W\\Delta = \\mu u - C$ vs. $W\\bar{\\Delta} = \\mu\\bar{u} + Z$). The horizon bit $\\delta = ((C + 3^k u) \\gg m) \\mathbin{\\&} 1 = v \\bmod 2$ selects the unique window alias via $3^k \\Delta \\equiv \\mu\\delta - C \\pmod{2\\mu}$; placewise bits satisfy $\\mathrm{bits}(u) \\oplus r \\oplus \\delta_{\\mathrm{word}} = \\mathbf{0}_m$; and each `10 -> 01` step exchange translates $(u, v)$ by a fixed vector $(a_{j,i}, b_{j,i}) \\in \\mathbb{Z}/2^m\\mathbb{Z} \\times \\mathbb{Z}/3^k\\mathbb{Z}$ (with uniform positivity of $\\Delta$ above $2^{40}$ / $m > 28$ remaining open)."
        ),
        "bound_quotient": (
            "1. **Discrete Pair-Relation Quotient**: Maps $(x, d) \\in \\{0..m-1\\} \\times \\{1..m-1\\}$ to $(x, d, \\Sigma(m, b; x, d), \\Delta(m, b; x, d))$ where $\\Sigma = q(m, b; x) + q(m, b; x+d)$ and $\\Delta = q(m, b; x+d) - q(m, b; x)$. "
            "2. **Second-Order Parallelogram Difference $\\Xi$**: Maps $(u, v, w)$ to $\\Xi(u, v, w) = (F(u) - F(v)) - (F(u - v + w) - F(w)) \\in \\{-1, 0, +1\\}$. "
            "3. **Operational Intertwiner Quotient**: Factors $O(J'; -) \\circ T = \\widehat{T} \\circ O(J; -)$ whenever $D(J; O(J'; -) \\circ T) = \\varnothing$."
        ),
        "bound_section": (
            "1. **Zero-Origin Calibration Section ($s(0) = 0$)**: Anchors relative offsets $\\Delta(s(0), s(k)) = s(k) - s(0)$ in `section_independent_calibration` and `grounded_harmonic_offset`. "
            "2. **Idempotent Representation Section ($P \\circ P = P$)**: Identifies any non-distinguishing wrappers $P(1), P(2)$ with $D(J; P(1)) = D(J; P(2)) = \\varnothing$ onto their common canonical representative."
        ),
        "bound_void": (
            "1. **For a Single First-Order Offset $\\Delta(s(0), s(2))$**: The intermediate waypoint $s(1)$ in $\\Delta(s(0), s(2)) = \\Delta(s(0), s(1)) + \\Delta(s(1), s(2))$ (`section_independent_calibration`, $|K|=32$, where $|H(p)| = 2, U(x; J) = 1$ resolves to singletons $|H(\\Omega)| = 1, U(x; J) = 0$ upon adjoining $(\\Delta(s(0), s(1)), \\Delta(s(1), s(2)))$). "
            "2. **For Quantized Floor Offset $q(m, b; d)$**: The non-integer rational slope fractional remainder $r(m, b; d)/m = b d/m - q(m, b; d) \\in [0, 1)$, which drives the binary carry $c(m, b; x, d) \\in \\{0, 1\\}$ whenever $r(m, b; x) + r(m, b; d) \\ge m$."
        ),
        "exaptation_from_whole": (
            "1. **Discrete Pair-Relation Set $R_{\\mathrm{set}}(m, b)$**: "
            "In `OneObjectWindow(m, b)`, the $m(m-1)$ off-diagonal pairs $(n, k)$ ($n \\ne k$) biject onto base-step pairs $(x, d)$ via $d = (k - n) \\bmod m \\in \\{1..m-1\\}$. Since $\\Sigma(x, d) + \\Delta(x, d) = 2\\,q(m, b; x+d)$ and $\\Sigma(x, d) - \\Delta(x, d) = 2\\,q(m, b; x)$, $(\\Sigma(x, d), \\Delta(x, d))$ reconstructs the relation in set form without division. "
            "\n  2. **Step-Reversal Symmetry & Idempotent Reduction**: "
            "Paired under $\\tau(x, d) = (x+d, -d)$, directional offsets satisfy $\\Delta(x, d) + \\Delta(x+d, -d) = 0$. Redundant representations $P$ with $D(J; P) = \\varnothing$ reduce idempotently ($P \\circ P = P$). "
            "\n  3. **Zero-Sum Phase Balance on Non-Integer Slopes ($bd/m \\notin \\mathbb{Z}$)**: "
            "Before integer quantization, $bd/m \\notin \\mathbb{Z}$ is uniform across phases; quantizing against the integer lattice induces carry steps $c(m, b; x, d) \\in \\{0, 1\\}$ whose centered discrepancy $\\sum_{h=0}^{m-1} \\Omega(m; d, x, h) = 0$ sums identically to zero."
        ),
        "exaptation_to_siblings": (
            "1. **Reduces `FOUNDATIONAL-PRESENTATION` (`P`)**: Applies idempotent representation reduction ($D(J; P) = \\varnothing \\implies P \\circ P = P$) across representation layers. "
            "2. **Establishes the Intertwining Criterion Across `ORDER`, `Q`, and `MOD`**: Proves that transforms $T$ induce well-defined maps on quotient readings if and only if their operation residual $R(T, O; x)$ vanishes or is absorbed via explicit cocycles $\\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$."
        ),
        "selective_null": (
            "1. **Step-Reversal Antisymmetric Cancellation (`Delta(x, d) + Delta(x+d, -d) = 0`)**: Summing forward and reverse steps under $\\tau(x, d) = (x+d, -d)$ cancels $\\Delta$ identically and isolates $2\\,\\Sigma(x, d)$. "
            "2. **Translation Gauge Null (`C_offset(s(0), s(1), s(2)) = (s(1)-s(0), s(2)-s(1))`)**: Annihilates the uniform shift vector $(1, 1, 1)^T$ in `section_independent_calibration` and `common_reference_return`. "
            "3. **Linear Slope Cancellation in $\\Xi(u, v, w)$**: The parallelogram difference $(F(u)-F(v)) - (F(u-v+w)-F(w))$ cancels the rational linear slope $b(u-v)/m$, isolating the pure remainder coboundary."
        ),
        "countercorollary_law": (
            "**Complement Laws of `OFFSET`**: "
            "\n  1. **7-Bit Hardware Complement (`'O' ^ '0' == 0x7F`)**: "
            "$$\\mathtt{'O'} \\;(\\mathtt{0x4F} = 79 = \\mathtt{0b1001111}) \\;\\oplus\\; \\mathtt{'0'} \\;(\\mathtt{0x30} = 48 = \\mathtt{0b0110000}) = \\mathtt{0x7F} \\;(127), \\qquad 79 + 48 = 127, \\qquad \\mathrm{popcount}(79) + \\mathrm{popcount}(48) = 5 + 2 = 7.$$ "
            "\n  2. **Complementary Step-Offset Identity (`d` and `m - d`)**: "
            "For every base $x \\in \\{0..m-1\\}$ and step $d \\in \\{1..m-1\\}$: "
            "$$\\Delta(m, b; x, d) + \\Delta(m, b; x + d, m - d) = q(m, b; x + m) - q(m, b; x) = b, \\qquad c(m, b; x, d) + c(m, b; d, m - d) = b - q(m, b; d) - q(m, b; m - d) = 1 \\;(\\text{when } m \\nmid b d).$$ "
            "\n  3. **Operational Transform Intertwining Criterion**: "
            "Direct intertwining ($R(T, O; x) = 0 \\iff D(J; O \\circ T) = \\varnothing$) and cocycle-extended intertwining ($R(T, O; x) = \\kappa(T; x) \\ne 0 \\iff D(J \\cup \\{\\kappa\\}; O \\circ T) = \\varnothing$) partition all operational transforms on $K$."
        ),
        "are_oeis": "Scaled Euclidean quotient staircase $q(m, b; x) = \\lfloor b x / m \\rfloor$, first-difference divisibility indicator $D(n, k) = q(k, 1; n) - q(k, 1; n-1) = [k \\mid n]$, binary step-carry cocycle $c(m, b; x, d) \\in \\{0, 1\\}$, signed suffix-prefix balance sequence $a(n) = D(\\nu; h)$",
        "not_oeis": "Identically zero centered phase/step sum $\\sum_x (m\\Delta - bd) = 0$ and zero linear slope in $\\Xi(u, v, w)$, remainder difference $\\rho(m; u, h) - \\rho(m; v, h)$ recovered via $-\\sum_{j \\ne 0} \\Xi(u, v, v+j)$",
        "bespoke_sections": (
            (
                "Affine Run Lever, Zero-Mass Couple & Three-Rulers Identity",
                "\n".join(
                    [
                        "Verified in [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) (Pillar 8), every binary parity vector $\\vec{b} \\in \\{0, 1\\}^L$ of length $L$ with $k = \\mathrm{wt}(\\vec{b})$ odd steps defines an affine run $W x_L = M x_0 + C$ on its admissible residue class $x_0 = u + W q \\mapsto x_L = v + M q$ ($0 \\le u < W$), with binary scale $W = 2^L$, ternary gain $M = 3^k$, carry offset $C = C(\\vec{b})$, complementary offset $Z = C + W - M$ (under $n(z) = -1 - z$), and signed lever mass $\\mu = W - M = 2^L - 3^k$:",
                        "",
                        "1. **Exact Dilation About Barycenter $c = C / (W - M)$**: For $\\mu = W - M \\ne 0$, the run is an exact dilation of ratio $M / W$ centered at rational barycenter $c = C / (W - M)$, while its 2-adic complement $-1 - c$ has offset $Z = C + W - M$:",
                        "   $$x_L - c = \\frac{M}{W}(x_0 - c) \\quad \\left(c = \\frac{C}{W - M}\\right), \\qquad -1 - c = -\\frac{C + W - M}{W - M} = -\\frac{Z}{W - M}.$$",
                        "2. **Pure Couple Law (Zero Total Mass, Strictly Positive Total Moment)**: Summing across all $2^L$ parity runs of length $L$, total lever mass vanishes identically while total carry moment is strictly positive:",
                        "   $$\\sum_{\\vec{b} \\in \\{0,1\\}^L} \\bigl(2^L - 3^{\\mathrm{wt}(\\vec{b})}\\bigr) = \\sum_{k=0}^L \\binom{L}{k}(2^L - 3^k) = 4^L - (1 + 3)^L = 0, \\qquad \\sum_{\\vec{b} \\in \\{0,1\\}^L} C(\\vec{b}) = L \\cdot 4^{L-1} > 0.$$",
                        "3. **Three-Rulers Identity & Length-7 Witness ($x_0 = 7$)**: Writing $\\Delta = u - v$ for the canonical step drop ($0 \\le u < W$), the carry offset $C$ satisfies three simultaneous exact-integer decompositions across rulers $(W, M, \\mu)$:",
                        "   $$C = W v - M u = \\mu u - W \\Delta = \\mu v - M \\Delta \\qquad (\\mu = W - M,\\; \\Delta = u - v).$$",
                        "   For $x_0 = 7$ along its length-$7$ parity run $\\vec{b} = (1, 1, 1, 0, 1, 0, 0)$ ($L = 7, k = 4$), $(W, M, u, v, C) = (128, 81, 7, 5, 73)$, $\\mu = 128 - 81 = 47$, $\\Delta = 7 - 5 = 2$, and $Z = 73 + 47 = 120$:",
                        "   $$73 = 128 \\cdot 5 - 81 \\cdot 7 = 47 \\cdot 7 - 128 \\cdot 2 = 47 \\cdot 5 - 81 \\cdot 2, \\qquad 5 - \\frac{73}{47} = \\frac{162}{47} = \\frac{81}{128}\\left(7 - \\frac{73}{47}\\right).$$",
                        "",
                        "| Run Length $L$ | Run Count $2^L$ | Total Lever Mass $\\sum \\mu(\\vec{b}) = 4^L - (1+3)^L$ | Total Carry Moment $\\sum C(\\vec{b}) = L \\cdot 4^{L-1}$ | Witness Identity |",
                        "|---:|---:|---:|---:|---|",
                        "| `1` | `2` | `0` (`(2-1) + (2-3) = 0`) | `1` (`0 + 1`) | Even `C=0, mu=+1`; Odd `C=1, mu=-1` |",
                        "| `2` | `4` | `0` (`16 - 16 = 0`) | `8` (`2 * 4^1`) | Pure zero-mass couple on `{0,1}^2` |",
                        "| `3` | `8` | `0` (`64 - 64 = 0`) | `48` (`3 * 4^2`) | Exact cancellation across $k \\in \\{0,1,2,3\\}$ |",
                        "| `7` | `128` | `0` (`16384 - 16384 = 0`) | `28672` (`7 * 4^6`) | Witness `(1,1,1,0,1,0,0)`: `(W,M,u,v,C)=(128,81,7,5,73)` |",
                    ]
                ),
            ),
            (
                "All-Splits Return Equation, Three-Way Equipoise & Odd-Step Logarithmic Product Upper Bound",
                "\n".join(
                    [
                        "Cutting a binary/ternary parity run $r = a b$ of length $m$ at **any** of its $m - 1$ interior seams ($a$ of length $m_a$, $b$ of length $m_b = m - m_a$, $C_r = M_b C_a + W_a C_b$) reads the canonical start $u_r$ in **base $2$ from the low end** and the canonical arrival $v_r$ in **base $3$ from the low end**:",
                        "",
                        "$$u_r = u_a + W_a \\eta \\quad \\left(\\eta = \\left\\lfloor \\frac{u_r}{W_a} \\right\\rfloor\\right), \\qquad v_r = v_b + M_b \\xi \\quad \\left(\\xi = \\left\\lfloor \\frac{v_r}{M_b} \\right\\rfloor\\right), \\qquad v_a + M_a \\eta = u_b + W_b \\xi,$$",
                        "",
                        "yielding the exact **All-Splits Return Equation** across every bracketing $r = a b$:",
                        "",
                        "$$\\Delta_r = u_r - v_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi \\qquad (\\mu_a = W_a - M_a,\\; \\mu_b = W_b - M_b).$$",
                        "",
                        "- **Three-Way Equipoise Unification**: (i) **Endpoint equipoise** holds on periodic cycles ($x_L = x_0 \\iff \\Delta_r = 0$ at $u_r$, i.e., $C_r = \\mu_r x_0$); (ii) **Route equipoise** holds because all $m - 1$ interior cuts $r = a b$ telescope across the seam $v_a + M_a \\eta = u_b + W_b \\xi$ to the **exact same** whole drop $\\Delta_r$ (no single cut is the mathematical parent of the others); and (iii) **Three-ruler reader equipoise** holds across $\\langle W_r, M_r \\rangle$, $\\langle M_r, \\mu_r \\rangle$, and $\\langle W_r, \\mu_r \\rangle$ ($\\Delta_r \\ge 1 \\iff C_r \\notin \\langle M_r, \\mu_r \\rangle \\iff C_r \\notin \\langle W_r, \\mu_r \\rangle$).",
                        "- **Verified Seam-Carry Census ($3 \\le m \\le 16$)**: Across all **`11,098` interior cuts** of the **`789` positive-mass first crossings** ($W_r > M_r$ with $2^t < 3^{\\mathrm{wt}(r[:t])}$ for $1 \\le t < m$), the prefix's own least start never descends (**`0`** cuts with $\\Delta_a > 0$), in **`2,115` cuts** neither part's own least start descends ($\\Delta_a \\le 0$ and $\\Delta_b \\le 0$) while the whole descends ($\\Delta_r \\ge 1$), and in **`10,701 / 11,098` cuts (`96.4%`)** the largest positive contributor is the **suffix carry $\\mu_b \\xi$ across the cut**.",
                        "- **Odd-Step Logarithmic Product Upper Bound ($x_0 \\ge 3$)**: Along any cycle-free excursion above odd $x_0 \\ge 3$ with $k$ odd steps $x_{j_0}, \\dots, x_{j_{k-1}}$ ($x_{j_0} = x_0$), every subsequent odd iterate satisfies $3 \\nmid x_{j_r}$ ($x_{j_r} \\equiv 1, 5 \\pmod 6$), forcing the sorted distinct odd iterates above $x_0$ to satisfy $y_{(r)} \\ge x_0 + 3 r - 2$ ($1 \\le r \\le k - 1$) and giving the explicit elementary bound:",
                        "  $$\\ln \\prod_{\\text{odd}} \\left(1 + \\frac{1}{3 x_j}\\right) \\le \\frac{1}{3 x_0} + \\frac{1}{9}\\ln\\frac{x_0 + 3 k - 5}{x_0 - 2} \\qquad (x_0 \\ge 3).$$",
                        "- **Scope Boundary**: The All-Splits Return Equation and Odd-Step Logarithmic Product Upper Bound (on cycle-free excursions above $x_0 \\ge 3$) hold algebraically at every length; finite sweeps verify $\\sigma = \\tau$ through $\\lvert x\\rvert \\le 2^{40}$ and first-crossing descent through $m \\le 28$, whereas uniform positivity of $\\Delta_r$ above $2^{40}$ ($m > 28$) remains open.",
                    ]
                ),
            ),
            (
                "Seven-Row Complement Balance, Horizon-Bit Alias Selection, Three-Word XOR Balance & Adjacent Exchange Law",
                "\n".join(
                    [
                        "On any parity run $r = (r_0, \\dots, r_{m-1}) \\in \\{0, 1\\}^m$ of length $m$ with $k = \\mathrm{wt}(r)$ odd steps, binary scale $W = 2^m$, ternary scale $M = 3^k$, signed mass $\\mu = W - M$, least start $u \\in \\{0, \\dots, W-1\\}$, canonical arrival $v \\in \\{0, \\dots, M-1\\}$ ($u + W q \\mapsto v + M q$), carry offset $C = W v - M u$, and Frobenius bound $F = W M - W - M$:",
                        "",
                        "| Quantity | Complement | Sum / Difference |",
                        "|---|---|---|",
                        "| Integer state $x \\in \\mathbb{Z}$ | Ones'-complement $\\neg x = -1 - x$ | $x + \\neg x = -1$ |",
                        "| Least start $u \\in \\{0, \\dots, W-1\\}$ | Reflected start $\\bar{u} = W - 1 - u$ | $u + \\bar{u} = W - 1$ |",
                        "| Canonical arrival $v \\in \\{0, \\dots, M-1\\}$ | Reflected arrival $\\bar{v} = M - 1 - v$ | $v + \\bar{v} = M - 1$ |",
                        "| Step remainder $r_j \\in \\{0, 1\\}$ | Complementary face bit $1 - r_j$ | $r_j + (1 - r_j) = 1$ |",
                        "| Canonical descent $\\Delta = u - v$ | Complementary descent $\\bar{\\Delta} = \\bar{u} - \\bar{v}$ | $\\Delta + \\bar{\\Delta} = (W - 1) - (M - 1) = \\mu$ |",
                        "| Forward offset $C$ (referenced to $-1$) | Complement offset $Z = M \\bar{u} - W \\bar{v}$ (referenced to $0$) | $Z - C = \\mu$ |",
                        "| Semigroup gap $g \\notin \\langle W, M \\rangle$ | Attained Frobenius partner $F - g \\in \\langle W, M \\rangle$ | $g + (F - g) = F = W M - W - M$ |",
                        "",
                        "1. **Shared-Mass Sign Asymmetry**: Reading the run on $x$ versus $\\neg x$ reverses the sign of the offset contribution:",
                        "   $$W \\Delta = \\mu u - C \\quad (\\text{offset subtracts on } x), \\qquad W \\bar{\\Delta} = \\mu \\bar{u} + Z \\quad (\\text{offset adds on } \\neg x), \\qquad \\Delta + \\bar{\\Delta} = \\mu,$$",
                        "   so $\\bar{\\Delta} > 0$ holds unconditionally on every run of positive mass $\\mu > 0$, whereas $\\Delta > 0$ holds if and only if $C < \\mu u$.",
                        "2. **Horizon-Bit Alias Selection ($3^k \\Delta \\equiv \\mu \\delta - C \\pmod{2\\mu}$)**: Since $W \\equiv M \\pmod{\\mu}$, $\\Delta \\equiv D \\pmod{\\mu}$ where $D = (-C \\cdot W^{-1}) \\bmod \\mu \\in \\{0, \\dots, \\mu - 1\\}$ and $\\Delta(u + W q) = \\Delta_u + \\mu q$. On any first crossing with $\\mu > 1$ ($m \\ge 2$), $\\Delta$ lies in $(-k/3, \\mu)$ (width $< 2\\mu$), containing at most two $\\bmod\\,\\mu$ candidates $D$ and $D - \\mu$ of opposite parity ($\\mu$ odd). Let $\\delta = v \\bmod 2 = ((C + 3^k u) \\gg m) \\mathbin{\\&} 1$ be the **horizon bit** (the bit of $C + 3^k u = 2^m v$ immediately past $2^m$). Then:",
                        "   $$3^k \\Delta \\equiv \\mu \\delta - C \\pmod{2\\mu}.$$",
                        "   Because $u$ is odd for $m \\ge 2$, $\\Delta = u - v$ is odd iff $\\delta = 0$: thus **$\\Delta = D$ when $D + \\delta$ is odd** and **$\\Delta = D - \\mu \\le 0$ when $D + \\delta$ is even** (possible only in the narrow sliver $D > \\mu - k/3$ or $D = 0$; verified across all $502{,}522$ first crossings for $3 \\le m \\le 27$ and horizon-bit selection through $m \\le 28$, with zero first crossings in the sliver).",
                        "3. **Three-Word Placewise XOR Balance ($\\mathrm{bits}(u) \\oplus r \\oplus \\delta_{\\mathrm{word}} = \\mathbf{0}_m$)**: Writing $\\mathrm{bits}(u) = ((u \\gg j) \\mathbin{\\&} 1)_{j=0}^{m-1}$ and $\\delta_{\\mathrm{word}} = (\\delta_0, \\dots, \\delta_{m-1})$ ($\\delta_0 = 0$, $\\delta_j = v_j \\bmod 2$ the parity of the prefix arrival before step $j$), the three $m$-bit words balance at every coordinate $0 \\le j < m$, closing their linear extended-Hamming labels $H_8(w) = (\\bigoplus_j w_j,\\; \\bigoplus_{w_j = 1} j)$:",
                        "   $$\\mathrm{bits}(u) \\oplus r \\oplus \\delta_{\\mathrm{word}} = \\mathbf{0}_m, \\qquad H_8(\\mathrm{bits}(u)) \\oplus H_8(r) \\oplus H_8(\\delta_{\\mathrm{word}}) = (0, 0).$$",
                        "   At $m = 16, k = 10$, the $476$ first crossings factor across midpoint splits $6\\vert 4: 12 \\times 23 = 276$, $7\\vert 3: 6 \\times 30 = 180$, and $8\\vert 2: 1 \\times 20 = 20$ as exact XOR-convolutions of admissible half-word address distributions.",
                        "4. **Adjacent `10 -> 01` Exchange Translation on $\\mathbb{Z}/2^m\\mathbb{Z} \\times \\mathbb{Z}/3^k\\mathbb{Z}$**: Moving the $i$-th odd step ($0 \\le i < k$) from place $j$ to $j + 1$ (`10 -> 01`) adds $2^j 3^{k - 1 - i}$ to $C$. Because $(u, v) = (-C \\cdot 3^{-k} \\bmod 2^m,\\; C \\cdot 2^{-m} \\bmod 3^k)$ is additive in $C$, every such exchange translates $(u, v)$ by one fixed record-independent vector $(a_{j,i}, b_{j,i}) \\in \\mathbb{Z}/2^m\\mathbb{Z} \\times \\mathbb{Z}/3^k\\mathbb{Z}$:",
                        "   $$a_{j,i} \\equiv -2^j 3^{k - 1 - i} (3^k)^{-1} \\pmod{2^m}, \\qquad b_{j,i} \\equiv 2^j 3^{k - 1 - i} (2^m)^{-1} \\pmod{3^k}.$$",
                        "   With ternary wrap-carry $\\chi = [v + b_{j,i} \\ge 3^k] \\in \\{0, 1\\}$, $v' = v + b_{j,i} - 3^k \\chi$, and the horizon bit toggles by $(v \\oplus v') \\mathbin{\\&} 1 = (b_{j,i} + \\chi) \\bmod 2$ (verified across every exchange between first crossings through $m = 18$).",
                        "5. **Explicit Scope Boundary**: While the 7-row duality, Horizon-Bit congruence, three-word XOR balance, and `10 -> 01` exchange law hold algebraically at every length (and sweeps verify $\\sigma = \\tau$ for $\\lvert x\\rvert \\le 2^{40}$ and first-crossing alias selection through $m \\le 28$), **uniform positivity of $\\Delta > 0$ at first crossings above $2^{40}$ ($m > 28$)—and finiteness of the odd-step count $k$—remains open**.",
                    ]
                ),
            ),
            (
                "Scope-Relative Offset Re-Centering, Half-Period Shuttle & Four-Channel Chromatic Separation",
                "\n".join(
                    [
                        "Also verified in [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) (Pillar 8), an element's offset valuation is never fixed in isolation—it transforms deterministically as elements enter or leave the active scope $S \\subseteq K$ and across chromatic sub-channel projections:",
                        "",
                        "1. **Scope-Entry / Scope-Exit Offset Shift Law ($p_{S \\cup \\{w\\}}(x) - p_S(x) = z(x) - z(w)$)**: On any non-empty active scope $S \\subseteq K$ ($1 \\le \\lvert S\\rvert < \\lvert K\\rvert$) with valuation $z : K \\to \\mathbb{Z}$, the scope-centered zero-sum offset is $p_S(x) = \\lvert S\\rvert\\,z(x) - \\sum_{y \\in S} z(y) = \\sum_{y \\in S}(z(x) - z(y))$ ($\\sum_{x \\in S} p_S(x) = 0$). Adjoining an out-of-scope element $w \\in K \\setminus S$ shifts *every* already-present element $x \\in S$ by its exact pairwise offset from $w$, while partitioning $K = S \\sqcup \\bar{S}$ couples in-scope and out-of-scope sums with opposite signs:",
                        "   $$p_{S \\cup \\{w\\}}(x) - p_S(x) = z(x) - z(w), \\qquad p_K(x) = p_S(x) + \\lvert\\bar{S}\\rvert\\,z(x) - \\sum_{w \\in \\bar{S}} z(w), \\qquad \\sum_{x \\in S} p_K(x) = -\\sum_{w \\in \\bar{S}} p_K(w).$$",
                        "2. **Half-Period Hamming–Arithmetic Offset Shuttle ($d \\in \\{0, 2^{k-1}\\}$)**: Across any dyadic register $\\{0..2^k - 1\\}$ ($k \\ge 1$), modular step addition coincides with carry-free bitwise XOR across all $2^k$ states if and only if the offset $d$ lies at the zero identity or the exact half-period:",
                        "   $$(u + d) \\bmod 2^k = u \\oplus d \\quad \\forall u \\in \\{0..2^k - 1\\} \\iff d \\in \\{0,\\; 2^{k-1}\\}.$$",
                        "3. **Four-Channel Chromatic Scope Cube & Self-Dual `0x20..0x5F` Orthogonal Latin Bijection**: Over $\\mathbb{F}_2^3 = \\{(b_R, b_G, b_B)\\}$, the zero vector `(0, 0, 0)` (achromatic black rest) remains invariant across all 7 non-empty channel restrictions $\\varnothing \\ne J \\subseteq \\{R, G, B\\}$, whereas the 7 nonzero vectors $\\mathbb{F}_2^3 \\setminus \\{000\\}$ form the projective Fano spectrum (`R, O, Y, G, B, I, V` with $u \\oplus v \\oplus w = 0$). On the 64-element self-dual printable ASCII affine 6-subspace $b(p, r) = ((2 + p) \\ll 4) \\mid r \\in \\mathtt{0x20..0x5F}$ ($b \\oplus \\mathtt{0x7F} = b(3 - p, 15 - r)$), pairing `[7,4,3]` syndrome $s(p, r) \\in \\{0..7\\}$ with the linear shift $j(p, r) = p \\oplus (r \\gg 1) \\in \\{0..7\\}$ forms an exact $64$-state orthogonal Latin bijection onto $\\{0..7\\} \\times \\{0..7\\}$ (extended by a 9th scope-complement column to $8 \\times 9 = 72$).",
                        "4. **$2 \\times 2$ Quadrant Spin-Basis Adjacency & Prime-$7$ Non-Symmetric Contour Interlock**: Pairing each syndrome $s \\in \\{0..7\\}$ with $c_- = s \\oplus (j + 1)$ across $j \\in \\{0..6\\}$ bijectively enumerates all $8 \\times 7 = 56$ ordered distinct spectral pairs $(c_+, c_-)$. Placing $(c_+, c_-)$ on $2 \\times 2$ card quadrants in **Horizontal $Z$-split** $Q_H = (c_+, c_+;\\, c_-, c_-)$ ($\\sigma_z \\otimes I$) versus **Diagonal $X$-split** $Q_D = (c_+, c_-;\\, c_-, c_+)$ ($\\sigma_z \\otimes \\sigma_z$) yields full coherence $(0, 0)$ along horizontal contact while producing exact `(1/2, 1/2)` Bloch superposition $(c_+ \\oplus c_-,\\; 0)$ along vertical contact ([`GR-psi`](dossier://FIELDS/04_NUMERALS_AND_CODES/GR_23_PSI_DOSSIER.md)). Moreover, because every $b \\in \\mathtt{0x20..0x5F}$ satisfies $1 \\le \\mathrm{wt}(b) \\le 6$ and $7$ is prime, cyclic boundary contours $L_h(b) = \\mathrm{bit}_{(h + m)\\bmod 7}(b)$ and $R_h(b) = \\mathrm{bit}_{(h + m + 1)\\bmod 7}(b)$ are strictly non-symmetric ($L(b) \\ne R(b)$ across all $64$ bytes) while achieving an exact $7/7$ complementary interlock $R_h(b) \\oplus L_{(h + \\Delta y)\\bmod 7}(b \\oplus \\mathtt{0x7F}) = 1$ with their `0x7F` mirror at offset $\\Delta y \\equiv (m_a + 1 - m_b) \\pmod 7$.",
                        "5. **Dual $(p = n - 1)$ Base-Lens Carry Elimination, Mean-Stripped `142857` Residual Cross-Correlation & `[8,4,4]` Pinned Nabla Decomposition**: In decimal ($n = 10$), dividing by $p = 7 \\ne n - 1$ generates the cyclic `6`-digit carry wave $1/7 = 0.\\overline{142857}_{10}$, whereas switching to the natural $(p = n - 1)$ base lenses—base $n_1 = 8$ ($p = 8 - 1 = 7 \\implies r/7 = 0.\\overline{r}_8$) and base $n_2 = 10$ ($q = 10 - 1 = 9 \\implies j/9 = 0.\\overline{j}_{10}$)—eliminates all interior division carries while $(z \\bmod 8,\\; z \\bmod 9)$ forms an exact $72$-state Chinese Remainder bijection ([`NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md`](dossier://NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md)). Mean-stripping the decimal `142857` wave via $w_k = 2 d_k - 9 = (-7, -1, -5, +7, +1, +5)$ ($\\sum_k w_k = 0$) recovers exact non-local phase shift $\\tau^*$ at cross-correlation peak $+150$ and exact Midy antipodal cancellation $-150$ at $\\tau^* + 3 \\pmod 6$, while on the $10$-step `{3,6,9}` support indicator $c = (1,1,1,0,1,1,0,1,1,0)$ foreground autocorrelation reduces directly to void coincidence $C(d) - 4 = N_2(d)$. Simultaneously, across all $256 \\times 8 = 2{,}048$ pinned $[8,4,4]$ states $(w, r)$ with puncture-relative syndrome $s_r(w) = M(w) \\oplus \\mathrm{parity}(w) r$, $w = C_r(w) \\oplus \\nabla_r(w)$ with $\\nabla_r(w) = (1 \\oplus \\mathrm{parity}(w))e_r \\oplus e_{r \\oplus s_r(w)}$ isolates an exact even-weight laminar codeword $C_r(w) \\in \\mathcal{C}_{[8,4,4]}$ plus a residual $\\mathrm{wt}(\\nabla_r(w)) \\in \\{0, 1, 2\\}$ whose bit-2 XOR difference $r \\oplus (r \\oplus s_r) = s_r$ recovers the pinned syndrome ([`methodologies/norms_methods/interrogative_return.py`](dossier://methodologies/norms_methods/interrogative_return.py)).",
                        "6. **Scale-Symmetric Floor-Difference Equipoise, Dual-Face Bend Ratios $(P, \\bar{P})$ & Negative-Face Staircase $S(L+1, k)$**: Along any affine parity run $W x_L - M x_0 = C$ ($W = 2^L, M = 3^k, \\mu = W - M$), the canonical drop $\\Delta = x_0 - x_L$ stands in exact scale-symmetric floor-difference equipoise across both rulers simultaneously:",
                        "   $$\\Delta = \\left\\lfloor \\frac{\\mu x_0}{W} \\right\\rfloor - \\left\\lfloor \\frac{C}{W} \\right\\rfloor = \\left\\lfloor \\frac{\\mu x_L}{M} \\right\\rfloor - \\left\\lfloor \\frac{C}{M} \\right\\rfloor,$$",
                        "   while pairing positive-face bend ratio $P$ on $x \\ge 0$ with ones'-complement negative-face bend ratio $\\bar{P}$ on $\\neg x = -1 - x$ embeds the run into the negative-face staircase $S(L + 1, k)$ ($Z = C + \\mu$, $\\Delta + \\bar{\\Delta} = \\mu$). Under member eviction, rational barycentric return $D_j = \\frac{b_j}{B - b_j}(\\mu_{\\mathrm{bar}} - V_j)$ satisfies $\\sum_j (B - b_j)D_j = 0$, and affine centering $R(x) - \\beta$ BEFORE scaling prevents the $(a - 1)\\beta$ bias (`880 / 1,023` uncentered failures).",
                        "7. **Dual-Scale Slide-Rule Alignment (`0..16` Linear $\\oplus$ `1..16` Log$_2$) & `0x20..0x5F` Operator–Variable Involution**: Across the 64-character self-dual block `0x20..0x5F`, `b ^ 0x7F` pairs punctuation/arithmetic operators (`+ - * / % ^ = < > ! ? ( ) [ ] . , : ; ␣`) bijectively with uppercase variables (`T R U P Z ! B C A ^ @ W V $ # Q S E D _`) satisfying $b + (b \\oplus \\mathtt{0x7F}) = 127$ and $\\mathrm{wt}(b) + \\mathrm{wt}(b \\oplus \\mathtt{0x7F}) = 7$, while coupling linear slide-rule addition $a + b = (a \\oplus b) + 2(a \\mathbin{\\&} b)$, dyadic logarithmic addition $\\log_2(ab) = \\log_2(a) + \\log_2(b)$, Euclidean division $a = \\lfloor a/b\\rfloor b + (a \\bmod b)$, and the `ORDER` `R5` parenthetical floor-scaling commutator $\\lfloor b x / m \\rfloor - b\\lfloor x / m \\rfloor = \\lfloor b(x \\bmod m) / m \\rfloor$.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Pure Couple & Three-Rulers Verification (`x_0 = 7`, `L = 7`)**: Verify the Three-Rulers Identity on $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ and state the global sum of lever masses $\\mu = 2^L - 3^{\\mathrm{wt}(\\vec{b})}$ and moments $C(\\vec{b})$ across $\\{0, 1\\}^7$.",
                "With $\\mu = 128 - 81 = 47$ and $\\Delta = 7 - 5 = 2$, all three rulers yield $C = 73$: $128 \\cdot 5 - 81 \\cdot 7 = 640 - 567 = 73$, $47 \\cdot 7 - 128 \\cdot 2 = 329 - 256 = 73$, and $47 \\cdot 5 - 81 \\cdot 2 = 235 - 162 = 73$, with barycenter $c = 73/47$ and $-1 - c = -120/47 = -Z/\\mu$. Across all $2^7 = 128$ runs, $\\sum \\mu = 4^7 - (1+3)^7 = 0$ and $\\sum C = 7 \\cdot 4^6 = 28672$.",
            ),
            (
                "**All-Splits Seam-Carry Law & Odd-Step Logarithmic Product Bound**: Why can a run $r = a b$ satisfy $\\Delta_r \\ge 1$ even when $\\Delta_a \\le 0$ and $\\Delta_b \\le 0$, and how is $\\ln \\prod_{\\text{odd}}(1 + \\frac{1}{3x_j})$ bounded for $x_0 \\ge 3$?",
                "Because $u_r = u_a + W_a \\eta$ (base 2 from low end) and $v_r = v_b + M_b \\xi$ (base 3 from low end) join across $v_a + M_a \\eta = u_b + W_b \\xi$, $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$: across all `11,098` cuts of the `789` first crossings ($3 \\le m \\le 16$), `2,115` cuts have $\\Delta_a \\le 0$ and $\\Delta_b \\le 0$ yet achieve $\\Delta_r \\ge 1$ via seam carry (`10,701 / 11,098` = `96.4%` led by $\\mu_b \\xi$). On any cycle-free excursion above odd $x_0 \\ge 3$, subsequent odd iterates avoid multiples of $3$ ($y_{(r)} \\ge x_0 + 3r - 2$), giving $\\ln \\prod_{\\text{odd}}(1 + \\frac{1}{3x_j}) \\le \\frac{1}{3x_0} + \\frac{1}{9}\\ln\\frac{x_0 + 3k - 5}{x_0 - 2}$ (verified through $m \\le 28$ and $\\lvert x\\rvert \\le 2^{40}$; uniform positivity above $2^{40}$ remains open).",
            ),
            (
                "**Horizon-Bit Alias Selection, Three-Word XOR Balance & `10 -> 01` Exchange Law**: How does $\\delta = ((C + 3^k u) \\gg m) \\mathbin{\\&} 1$ select $\\Delta$ inside $(-k/3, \\mu)$, how do $\\mathrm{bits}(u)$, $r$, and $\\delta_{\\mathrm{word}}$ balance, and how does a `10 -> 01` exchange act on $(u, v)$?",
                "Because $C + 3^k u = 2^m v$, $\\delta = v \\bmod 2 = ((C + 3^k u) \\gg m) \\mathbin{\\&} 1$ satisfies $3^k \\Delta \\equiv \\mu \\delta - C \\pmod{2\\mu}$, uniquely pinning $\\Delta \\in (-k/3, \\mu)$ ($\\Delta = D$ when $D + \\delta$ is odd, $D - \\mu$ when $D + \\delta$ is even). Place by place, $\\mathrm{bits}(u) \\oplus r \\oplus \\delta_{\\mathrm{word}} = \\mathbf{0}_m$, and advancing the $i$-th odd step from $j$ to $j+1$ (`10 -> 01`) translates $(u, v)$ on $\\mathbb{Z}/2^m\\mathbb{Z} \\times \\mathbb{Z}/3^k\\mathbb{Z}$ by $(a_{j,i}, b_{j,i}) = (-2^j 3^{k-1-i} 3^{-k} \\bmod 2^m,\\; 2^j 3^{k-1-i} 2^{-m} \\bmod 3^k)$, flipping $\\delta$ by $(b_{j,i} + [v + b_{j,i} \\ge 3^k]) \\bmod 2$ (with uniform positivity of $\\Delta$ above $2^{40}$ / $m > 28$ open).",
            ),
            (
                "**Scope-Entry Offset Shift & Half-Period Shuttle**: By how much does $p_S(x) = \\lvert S\\rvert\\,z(x) - \\sum_{y \\in S} z(y)$ change for $x \\in S$ when $w \\in K \\setminus S$ enters scope, and for which offsets $d \\in \\{0..2^k - 1\\}$ does $(u + d) \\bmod 2^k = u \\oplus d$ hold for every $u$?",
                "Adjoining $w \\in K \\setminus S$ yields $p_{S \\cup \\{w\\}}(x) - p_S(x) = (\\lvert S\\rvert + 1)z(x) - (\\sum_{y \\in S} z(y) + z(w)) - (\\lvert S\\rvert z(x) - \\sum_{y \\in S} z(y)) = z(x) - z(w)$, shifting every in-scope element by its exact pairwise offset from $w$ while preserving $\\sum_{x \\in S \\cup \\{w\\}} p_{S \\cup \\{w\\}}(x) = 0$. Across $\\{0..2^k - 1\\}$ ($k \\ge 1$), $(u + d) \\bmod 2^k = u \\oplus d$ holds for all $u$ if and only if $d \\in \\{0, 2^{k-1}\\}$ (where no lower bit can propagate a carry beyond MSB $k-1$).",
            ),
            (
                "**Scale-Symmetric Floor-Difference Equipoise & Barycentric Eviction Balance**: Verify $\\lfloor\\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor\\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$ on $(W, M, x_0, x_L, C) = (128, 81, 7, 5, 73)$ and verify $\\sum_j (B - b_j) D_j = 0$.",
                "With $\\mu = 47$, $\\lfloor 47 \\cdot 7 / 128 \\rfloor - \\lfloor 73 / 128 \\rfloor = \\lfloor 329/128 \\rfloor - 0 = 2 - 0 = 2$ and $\\lfloor 47 \\cdot 5 / 81 \\rfloor - \\lfloor 73 / 81 \\rfloor = \\lfloor 235/81 \\rfloor - 0 = 2 - 0 = 2 = 7 - 5 = \\Delta$. For $D_j = \\frac{b_j}{B - b_j}(\\mu_{\\mathrm{bar}} - V_j)$, multiplying by $(B - b_j)$ cancels the denominator and leaves $\\sum_j b_j(\\mu_{\\mathrm{bar}} - V_j) = B\\mu_{\\mathrm{bar}} - \\sum_j b_j V_j = 0$.",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-ORDER",
        "subpath": "ORDER/ORDER_DOSSIER.md",
        "symbol_display": "`ORDER` (Extended Precedence Rules `R0..R10`, Timing/Phase Laws `T1..T6`, `< = >` $\\leftrightarrow$ `C B A`)",
        "glyphs": ("<", "=", ">", ";", ")("),
        "name": "The 8th Foundational Dossier `ORDER` — Extended Precedence Rules (`R0..R10`), Phase-Timing & Memory Laws (`T1..T6`), Where Classical `PEMDAS` Reaches Its Boundary & Multi-Bound Joint Governance",
        "short_title": "Extended Precedence Rules (R0..R10), Phase-Timing & Memory Laws (T1..T6)",
        "operator_atlas_ids": "`FOUNDATIONAL-ORDER`, `FOUNDATIONAL-OFFSET`, `FOUNDATIONAL-PRESENTATION`, `PRES-10-PRESENCE-AND-ORDER-WHEN`, `OP-PAREN`, `OP-LT` (`<`), `OP-EQUAL` (`=`), `OP-GT` (`>`), `OP-SEMICOLON` (`;`), `[8,4,4]` hierarchy limit `1010`",
        "primary_scenes": (
            "interaction_constitution:join_projection_order",
            "magnetic:nonlinear_feedforward_composes",
            "interaction_constitution:linear_elimination"),
        "greek_interlocks": "`Delta` (placed nonlinear feedforward composition $\\Delta(G \\circ F; p, d) = \\Delta(G; F(p), \\Delta(F; p, d))$), `Gamma_overlap` (carry cocycle $c(m, b; u, v)$ & $\\Gamma(m; u, v, h) = \\kappa(m; v, h) - \\kappa(m; v, \\sigma(m; u, h))$), `sigma` (at-rest phase-timing permutation $\\sigma(m; u, h) = ((u+h-1)\\bmod m)+1$), `Xi` (4-point mixed defect)",
        "latin_counterparts": "`LAT-C`, `LAT-B`, `LAT-A` (7-bit complement trichotomy `'<' (60) ^ 'C' (67) = 0x7F`, `'=' (61) ^ 'B' (66) = 0x7F`, `'>' (62) ^ 'A' (65) = 0x7F`), `LAT-O` (`ORDER`), `FOUNDATIONAL-OFFSET`, `FOUNDATIONAL-PRESENTATION`, `MOD`, `FOUNDATIONAL-Q`",
        "bound_carrier": (
            "Establishes **`ORDER`** (`FOUNDATIONAL-ORDER`, [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md)) as the **8th Foundational Pillar**, deriving the extended precedence rules (`R0..R10`), timing/phase laws (`T1..T6`), and the multi-bound requirement showing why syntax precedence (`PEMDAS`) cannot self-close without domain, representation, and offset bounds: "
            "\n  1. **Where Classical `PEMDAS` Hits a Domain Boundary**: "
            "Classical `PEMDAS` assumes unconstrained commutative ring/field arithmetic on a 1D stream (`[8,4,4]` hierarchy limit `1010 = 0xA5`). As soon as an expression involves floor quotients $q(m, b; x) = \\lfloor b x / m \\rfloor$, modular residues $r(m, b; x) = (b x) \\bmod m$, relational join/projection order, eliminated interior boundary memory, or nonlinear stage composition $G \\circ F$, syntactic precedence alone fails unless augmented by explicit relational rules and phase-timing laws. "
            "\n  2. **The Extended Relational Precedence Rules (`R0` through `R10`)**: "
            "\n     - **`R0` (Carrier, Section & 8-Seat Pin Before Evaluation)**: Fix carrier $K$, representative section $s : I(p) \\hookrightarrow K$ ($0 \\le r < m$), and 8-seat pin `(S_8, r)`. On $\\mathbb{Z}/m\\mathbb{Z}$, order `< = >` exists only after fixing $s$, and changing sections shifts readings by $\\kappa(s(1), s(2); y) = s(2)(y) - s(1)(y) \\in \\ker(q)$; "
            "\n     - **`R1 / P` (Enclosure, Layer Breaks `{3, 6, 9}` & Stratum Seam `;`)**: Grouping tokens `()`, `)(`, `][][][`, and `;` emit explicit boundary cocycles across non-associative or nonlinear seams: $(a \\star b) \\star c - a \\star (b \\star c) = \\mathcal{A}(a, b, c)$ and $\\Delta(G \\circ F; p, d) = \\Delta(G; F(p), \\Delta(F; p, d)) \\ne \\Delta G(\\Delta F)$; "
            "\n     - **`R2 / E` (Paired Vertical Script Precedence `_` / `^` & Functional Slot Discipline)**: Superscript `^` (`1000..1011`, `'^' ^ '!' = 0x7F`) and subscript `_` (`1100..1110`, `'_' ^ ' ' = 0x7F`) bind before horizontal operations, separating exponentiation $x^n$, function iteration $f^{(n)}$, bitwise XOR `x ^ y`, and Fourier duals $\\hat{f}$, while expanding literal numeral indices in general laws into functional arguments $C(M; u, h)$ and self-products $g \\cdot g$; "
            "\n     - **`R3 / M-Adj` (Implicit Juxtaposition Binding)**: Implicit multiplication (`3x`, `U+2062`, `0001..0011` summing via XOR to `0x00`) binds tighter than inline `/` and infix `*`: $1 / 2x = \\frac{1}{2x} \\ne (\\frac{1}{2})x$, with noncommuting matrix zipper $(S(u \\gg v), D(u \\gg v), R(u \\gg v)) = (S(u)S(v), D(u)D(v), R(v)D(u) + S(v)R(u))$; "
            "\n     - **`R4 / D-Bar` (2D Horizontal Fraction Bar & $\\kappa \\cdot R = 1$)**: The horizontal fraction bar (`0100..0111` summing via XOR to `0x00`, `'/' ^ 'P' = 0x7F`) groups numerator and denominator strata separately prior to division, satisfying $\\kappa \\cdot R = 1$ and the $b = 0$ domain guard (`0/0 -> all-real`, `a/0 -> empty`); "
            "\n     - **`R5 / MD-Carry` (Non-Commutativity of Scaling and Floor Division)**: Under bounded integer arithmetic, multiplying after floor division does not equal multiplying before floor division ($b \\cdot q(m, 1; x) = b \\lfloor x/m \\rfloor \\ne \\lfloor bx/m \\rfloor = q(m, b; x)$), with exact commutator equal to the floor quotient of the remainder: "
            "$$q(m, b; x) - b \\cdot q(m, 1; x) = q\\bigl(m, b;\\, r(m, 1; x)\\bigr) \\in \\{0, 1, \\dots, b - 1\\}, \\qquad q(m, b^2; x) = b \\cdot q(m, b; x) + q\\bigl(m, b;\\, r(m, b; x)\\bigr);$$ "
            "\n     - **`R6 / AS-Split` (Addition `+` & Subtraction `-` Carry and Coboundary Decomposition)**: Subtraction (`'-' ^ 'R' = 0x7F`) acts as section difference $r(x; s) = x - s(q(x))$ and $\\Xi(u, v, w)$, while addition (`'+' ^ 'T' = 0x7F`) splits into carry-free symmetric difference $\\oplus$ plus overlap carry $2(x \\mathbin{\\&} y)$, emitting binary carry $c(m, b; u, v) \\in \\{0, 1\\}$ and $\\Gamma(m; u, v, h) = \\kappa(m; v, h) - \\kappa(m; v, \\sigma(m; u, h))$; "
            "\n     - **`R7 / R-Join` (Non-Commutativity of Projection and Relational Join)**: In `join_projection_order` ($|K|=5$), `project_then_join(x) != join_then_project(x)` on 2 of 5 states, characterized by composed ambiguity boundary $B(R \\circ p, E) = \\exists_R(B(p, E)) \\cup (\\exists_R(\\forall_p(E)) \\cap \\exists_R(\\forall_p(!E)))$; "
            "\n     - **`R8 / R-Trichotomy` (Sectioned Order & `[C | B | A]` Datum Correspondence)**: Once section $s$ is fixed, `< = >` (`60, 61, 62`) complements `[C | B | A]` (`67, 66, 65`) via `0x7F ^ c` and partitions $K \\times K$ via $[s(a) < s(b)] + [s(a) = s(b)] + [s(a) > s(b)] = 1$; "
            "\n     - **`R9 / R-Mutual-Blocking` (Arbitrary-Arity Constraint Intersection)**: Adjoining compatible constraints (`R(a)`, `!R(a)`, `R(a) \\cap R(b)`, `\\bigcup !R(a)`, `R^{(n)}`) eliminates spurious candidates until $U(x; A) = 0$, $|D(A; q)| = 0$, $C(y) = 0$, $H(E) = 0$, $I - I^T = 0$; "
            "\n     - **`R10 / R-Intertwining` (Transform Residual Closure & Idempotent Reduction)**: Transform $T$ descends along $O(J; -)$ iff $R(T, O; x) = 0 \\iff D(J; O(J'; -) \\circ T) = \\varnothing$, while any non-distinguishing presentation ($D(J; P) = \\varnothing$) reduces idempotently ($P \\circ P = P$). "
            "\n  3. **The Six Phase-Timing & Memory Laws (`T1` through `T6`)**: "
            "\n     - **`T1` (Punctuation Delimiters & 7-Bit Complements)**: `' '` (`32`) $\\leftrightarrow$ `'_'` (`95`), `','` (`44`) $\\leftrightarrow$ `'S'` (`83`), `'.'` (`46`) $\\leftrightarrow$ `'Q'` (`81`), `':'` (`58`) $\\leftrightarrow$ `'E'` (`69`), `';'` (`59`) $\\leftrightarrow$ `'D'` (`68`), `'<' '=' '>'` (`60..62`) $\\leftrightarrow$ `'C' 'B' 'A'` (`67..65`), `'(' ')'` (`40, 41`) $\\leftrightarrow$ `'W' 'V'` (`87, 86`) encode parallel grouping, radix separation, ratio binding, stage separation, and trichotomy phase; "
            "\n     - **`T2` (At-Rest Phase Permutation $\\sigma(m; u, h)$)**: $\\sigma(m; u, h) = ((u + h - 1) \\bmod m) + 1$ satisfies $\\sigma(m; u, \\sigma(m; v, h)) = \\sigma(m; u + v, h)$ and $\\sum_{h=1}^m \\Gamma(m; u, v, h) = 0$; "
            "\n     - **`T3` (Placed Nonlinear Feedforward Composition, `nonlinear_feedforward_composes`, $|K|=30$)**: $\\Delta(G \\circ F; p, d) = \\Delta(G; F(p), \\Delta(F; p, d))$ and $\\Delta(G \\circ F; p, 2d) = \\Delta(G \\circ F; p, d) + \\Delta(G \\circ F; p + d, d)$ hold on all 30/30 states; "
            "\n     - **`T4` (Eliminated-Interior Boundary Memory, $K_6$ Cut–Cycle Hodge Split & Block Schur Kernel Isomorphism)**: Eliminating interior coordinates leaves causal boundary memory $M(t) = C \\exp(-D t) C^T$ satisfying $\\int_0^\\infty M(t)\\,\\mathrm{d}t = C D^{-1} C^T = A - E$ (`boundary_memory_relation`, $|K|=12$). On the complete graph $K_6$, coboundary $D : \\mathbb{R}^6 \\to \\mathbb{R}^{15}$ satisfies $D^* D = 6 I_6 - J_6$, splitting the `15` edges orthogonally into `5` cut-gradient dimensions ($P_{\\mathrm{cut}} = \\frac{1}{6} D D^*$) + `10` cycle-circulation dimensions ($P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^*$), where **cycle circulation $c \\in \\ker D^*$ is preserved as $f - D\\hat{p} = c$ rather than erased by endpoint potential reconstruction $\\hat{p} = \\frac{1}{6} D^* f$**; across any block operator $B = \\begin{smallmatrix} B_{II} & B_{IJ} \\\\ B_{JI} & B_{JJ} \\end{smallmatrix}$ with invertible $B_{JJ}$, $u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ is an exact kernel isomorphism $\\ker(B / B_{JJ}) \\xrightarrow{\\sim} \\ker(B)$ (while singular $B_{JJ}$ requires the generalized Schur relation); "
            "\n     - **`T5` (Four-Direction Static Window Invariance)**: Deconvolving antidiagonal serialization order shows rows, columns, main diagonals ($d = k - n$), and antidiagonals ($s = n + k$) satisfy pointwise zero centered sum $\\sum_{x=0}^{m-1}(m\\,\\Delta(m,b;x,d)-bd)=0$ for every $d$ and reversal cancellation $\\Delta(x,d)+\\Delta(x+d,-d)=0$ across all $\\{d\\}$; "
            "\n     - **`T6` (Reversal Interior Co-Annihilation)**: Reversal $\\nu \\mapsto \\mathrm{rev}(\\nu)$ reflects interior cuts $D(\\mathrm{rev}(\\nu); m - h) = -D(\\nu; h)$, canceling interior terms across slice $s$ so terminal cuts sum to $\\sum_{j=B(s)}^{B(s+1)-1} a(j) = B(s) = s \\cdot 2^{s-1}$. "
            "\n  4. **Why `ORDER` Requires Multi-Bound Joint Governance**: "
            "`PRESENTATION` alone cannot resolve implicit grouping or non-commutativity; `ORDER` alone cannot close without truncation bounds (`MOD`, `Q`), offset basepoints (`OFFSET`), vinculum apex/bar continuity (`VINCULUM`), eliminated interior variables (`WHO`), or static grid symmetry (`NOMINAL`). Only joint determination across representation, order, domain bounds, and compatibility relations closes a mathematical specification."
        ),
        "bound_quotient": (
            "1. **Join-Projection Order Quotient (`join_projection_order`, $|K|=5$)**: Maps each state to `(project_then_join, join_then_project, defect)` (`R7`). "
            "2. **Extended Precedence & Phase Quotient (`R0..R10`, `T1..T6`)**: Maps expressions to `(Section/Pin, Grouping Cocycle, Vertical Script, Adjacency, Fraction Bar, Floor-Mult Carry, Difference Split, Join Order, Trichotomy, Mutual Constraints, Transform Intertwining)`. "
            "3. **Feedforward & Boundary-Memory Quotient (`nonlinear_feedforward_composes` $|K|=30$, `linear_elimination` $|K|=25$)**: Maps stage compositions to $\\Delta(G \\circ F; p, d)$ and memory kernels to $\\int_0^\\infty M(t)\\,\\mathrm{d}t = A - E$."
        ),
        "bound_section": (
            "1. **Commuting / Zero-Defect Section**: Locus where `project_then_join == join_then_project` (`defect = 0`), $\\Delta^2 G = 0$, $C = 0$ ($A = E$), and $m \\mid x$ so $q(m, b; r(m, 1; x)) = 0$. "
            "2. **Canonical Half-Open Section ($0 \\le r < m$)**: Equips $\\mathbb{Z}/m\\mathbb{Z}$ with total order $0 < 1 < \\dots < m-1$ (`R0, R8`)."
        ),
        "bound_void": (
            "1. **Order & Timing Commutator Defects**: "
            "(i) `join_then_project - project_then_join` ($B(R \\circ p, E)$, `R7`); "
            "(ii) unshifted-basepoint error $\\Delta(G; F(p), \\Delta(F; p, d)) - \\Delta(G; 0, \\Delta(F; p, d))$ (`R1, T3`); "
            "(iii) eliminated interior lag $C D^{-1} C^T = A - E$ (`T4`); "
            "(iv) floor-multiplication carry $q(m, b; r(m, 1; x)) = q(m, b; x) - b\\,q(m, 1; x)$ (`R5`); and "
            "(v) associahedral bracketing cocycle $\\mathcal{A}(a, b, c)$ (`R1`). "
            "\n  2. **Multi-Bound Dependency**: Constraints that `ORDER` alone cannot determine without domain bounds (`MOD`/`Q`), spatial representation (`PRESENTATION`), `OFFSET`, `VINCULUM`, `NOMINAL`, and compatibility checks."
        ),
        "exaptation_from_whole": (
            "1. **How Reaching the Bound of `PEMDAS` Motivates `R0..R10` and `T1..T6`**: "
            "Classical `PEMDAS` works inside an unconstrained commutative field without floor/mod truncation, relational projections, or eliminated interior state. Once bounded integer arithmetic (`//`, `%`), projections, or coupled interior variables enter, `b*(x//m) != (bx)//m`, `project_then_join != join_then_project`, and $A \\ne E$, proving that syntactic ordering must partner with truncation bounds, offset basepoints, and representation invariants. "
            "\n  2. **7-Bit Punctuation-Delimiter Complement Ladder (`' ' , . : ; < = >` $\\leftrightarrow$ `'_' S Q E D C B A`)**: "
            "Every order and timing punctuation symbol flips under `0x7F ^ c` directly onto its companion uppercase parameter symbol."
        ),
        "exaptation_to_siblings": (
            "Interlocks across all 10 foundational dossiers (`MOD`, `Q`, `R`, `RESIDUAL`, `UNDERSCORE`, `PRESENTATION`, `OFFSET`, `ORDER`, `VINCULUM`, `NOMINAL`): "
            "`MOD` and `Q` hold truncation bounds (`R5`); `R` and `RESIDUAL` hold incidence and fibers (`R9, R10`); `UNDERSCORE` and `PRESENTATION` hold 2D syntactic displacements (`R2..R4`); `OFFSET` holds pair-relation sets and intertwining (`R10, T2, T5`); `VINCULUM` holds apex/bar continuity; and `NOMINAL` holds static grid invariance."
        ),
        "selective_null": (
            "1. **Commutator & Lag Cancellation on Linear Exact Strata**: When $r(m, 1; x) = 0$, $B(R \\circ p, E) = \\varnothing$, and $C = 0$, all order/timing commutators vanish (`project_then_join - join_then_project = 0`, $q(m, b; x) - b\\,q(m, 1; x) = 0$, $A - E = 0$). "
            "2. **Phase-Cycle Sum Cancellation**: $\\sum_{h=1}^m \\Gamma(m; u, v, h) = 0$. "
            "3. **Trichotomy Partition**: $[s(a) < s(b)] + [s(a) = s(b)] + [s(a) > s(b)] - 1 = 0$ on every sectioned carrier."
        ),
        "countercorollary_law": (
            "**Four Complement Laws of `ORDER`**: "
            "\n  1. **7-Bit Delimiter-Parameter Ladder**: "
            "$$\\mathtt{' '}\\oplus\\mathtt{'\\_'} = \\mathtt{','}\\oplus\\mathtt{'S'} = \\mathtt{'.'}\\oplus\\mathtt{'Q'} = \\mathtt{':'}\\oplus\\mathtt{'E'} = \\mathtt{';'}\\oplus\\mathtt{'D'} = \\mathtt{'<'}\\oplus\\mathtt{'C'} = \\mathtt{'='}\\oplus\\mathtt{'B'} = \\mathtt{'>'}\\oplus\\mathtt{'A'} = \\mathtt{0x7F}.$$ "
            "\n  2. **Reversal Cut Symmetry ($D(\\mathrm{rev}(\\nu); m - h) = -D(\\nu; h)$)**: "
            "Reversing composition order negates every interior cut so interior terms co-annihilate across slice $s$ while terminal cuts sum to $\\sum_{j=B(s)}^{B(s+1)-1} a(j) = B(s) = s\\cdot 2^{s-1}$. "
            "\n  3. **Floor-Scaling Commutator (`R5`)**: "
            "$$q(m, b; x) - b \\cdot q(m, 1; x) = q\\bigl(m, b;\\, r(m, 1; x)\\bigr) \\in \\{0, 1, \\dots, b - 1\\}.$$ "
            "\n  4. **Boundary Stiffness, $K_6$ Hodge Split & Schur Kernel Lift (`T4`)**: "
            "$$A - E = C D^{-1} C^T = \\int_0^\\infty C e^{-D t} C^T\\,\\mathrm{d}t, \\qquad D^* D = 6 I_6 - J_6 \\;\\;(\\mathbb{R}^{15} = \\mathbb{R}^5_{\\mathrm{cut}} \\oplus \\mathbb{R}^{10}_{\\mathrm{cyc}}), \\qquad u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I).$$"
        ),
        "are_oeis": "Catalan numbers $C_n = \\frac{1}{n+1}\\binom{2n}{n}$ counting parse-tree bracketings, ordered Bell (Fubini) numbers counting weak total orders with ties, dyadic reversal slice sum $B(s) = s\\cdot 2^{s-1}$, floor-quotient staircase $\\lfloor bx/m \\rfloor$, divisibility incidence $[k \\mid n]$",
        "not_oeis": "Identically zero order-commutator defect on linear/unbounded strata and zero phase-cycle sum $\\sum_h \\Gamma = 0$, inner remainder $r(m, 1; x) = x \\bmod m$ driving the floor-scaling carry defect $q(m, b; r(m, 1; x))$",
        "bespoke_sections": (
            (
                "Order Commutators: Join-vs-Project Defect & Floor-Scaling Carry Law",
                "\n".join(
                    [
                        "Whenever projection or integer floor truncation enters an expression, reversing operation order introduces an exact, non-vanishing commutator residual:",
                        "",
                        "| Ordered Pair of Operations | Order A (`First -> Second`) | Order B (`Second -> First`) | Exact Order Commutator (`Order A - Order B`) |",
                        "|---|---|---|---|",
                        "| **Join vs. Projection** (`join_projection_order`, $\\lvert K\\rvert = 5$) | `join_then_project`: intersect on occurrence $k$, then emit $(a, b)$ (`5` pairs) | `project_then_join`: project $I_1 \\times I_2 = 3 \\times 3$, then cross (`9` pairs) | $\\lvert N(\\mathfrak{R})\\rvert = 9 - 5 = 4$ phantom pairs `(0,2), (1,0), (1,2), (2,1)` |",
                        "| **Scale vs. Floor** (`R5`: $q(m, b; x) = \\lfloor b x / m \\rfloor$) | Scale then floor: $q(m, b; x) = \\lfloor b x / m \\rfloor$ | Floor then scale: $b \\cdot q(m, 1; x) = b \\lfloor x / m \\rfloor$ | Sub-block carry $q(m, b; r(m, 1; x)) = \\lfloor b(x \\bmod m)/m \\rfloor \\in \\{0..b-1\\}$ |",
                        "| **Nonlinear Stage Step** (`nonlinear_feedforward_composes`, $\\lvert K\\rvert = 30$) | Placed step $\\Delta_G(F(p); \\Delta_F(p; d))$ | Unplaced step $\\Delta_G(0; \\Delta_F(p; d))$ | Basepoint coupling $2\\,F(p)\\,\\Delta_F(p; d)$ (for quadratic $G(y) = y^2$) |",
                        "",
                        "- **Worked Floor-Scaling Commutator Witness $(m, b) = (7, 10)$**: At $x = 5$ ($r = 5$), $q(7, 10; 5) - 10\\,q(7, 1; 5) = 7 - 0 = 7 = q(7, 10; 5)$; at $x = 9$ ($q_1 = 1, r = 2$), $q(7, 10; 9) - 10\\,q(7, 1; 9) = 12 - 10 = 2 = \\lfloor 10 \\cdot 2 / 7 \\rfloor$. The two orders commute if and only if $b(x \\bmod m) < m$.",
                    ]
                ),
            ),
            (
                "Non-Commuting `evaluation order` Precedence Ledger & `minimal interface` Boundary Pins",
                "\n".join(
                    [
                        "Across stream coding, curved-chart 2-jet mechanics, multi-plane gravitational lensing, event-stream timing, and rotary embeddings, five non-commuting operator pairs require strict **`FIRST -> NEXT`** evaluation order paired with a **Minimal Interface** boundary pin:",
                        "",
                        "| Domain & System | Required `FIRST -> NEXT` Evaluation Order | Reversed Order (`NEXT -> FIRST`) | Exact Non-Commutator Defect & `minimal interface` Pin |",
                        "|---|---|---|---|",
                        "| **1. `EpochInverse` Stream Pin** | `whole ^= b` $\\to$ `y = whole ^ pin` $\\to$ `(info4, syn4)` $\\to$ `pin = whole` **iff** `syn4 == 0` | Advance `pin = whole` unconditionally before `syn4 == 0` check | Zeroes `y` prematurely or locks `pin` onto an error frame; **Pin**: `1`-byte `pin` + `4`-bit `syn4` gate |",
                        "| **2. Curved-Chart 2-Jet Acceleration** | Recover $v = J^{-1} w$ and subtract Hessian residual $K[v, v]$ FIRST $\\to$ apply $J^{-1}$ NEXT: $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$ | Apply linear Jacobian inverse $J^{-1} b$ directly without subtracting 2-jet residual $K[v, v]$ | Non-commutator 2-jet connection bias $J^{-1} K[v, v]$ across coupled nonlinear sensors; **Pin**: velocity $w = J v$ + 2-jet $K$ |",
                        "| **3. Two-Plane Gravitational Lens** | Deflect at plane $1$ ($U_1$) FIRST, shear at plane $2$ ($U_2$) NEXT: $A = I - U_1 - U_2 + b\\,U_2 U_1$ | Transpose / reversed plane order: $A^T = I - U_1 - U_2 + b\\,U_1 U_2$ | Antisymmetric curl $A - A^T = b\\,[U_2, U_1] = b(U_2 U_1 - U_1 U_2)$; **Pin**: distance ratio $b$ + shear $U_1$ |",
                        "| **4. `AutoTimingWindow` & Slip Guard** | Check $\\Delta t_k = t_k - t_{k-1}$ in `AutoTimingWindow` + `null != empty-slot` weight-`4` slip FIRST $\\to$ syndrome gate NEXT | Gate on `syn == 0` FIRST before predecessor timing & occupancy check | Admits weight-`4` codeword slips $c \\oplus c_4$ (`syn == 0`) & empty slots; **Pin**: $t_{k-1}$ + occupancy bit |",
                        "| **5. Triangle-Wave `WAY`-Bit `RoPE`** | Fold $\\theta \\mapsto (\\tilde{\\theta}, \\mathrm{way} \\in \\{0,1\\})$ via triangle wave FIRST $\\to$ evaluate $(\\cos\\tilde{\\theta}, (-1)^{\\mathrm{way}}\\sin\\tilde{\\theta})$ NEXT | Evaluate rotary angle after dropping fold slope orientation | Merges conjugate $+\\theta$ and $-\\theta$ branches (defect $2\\sin\\tilde{\\theta}$); **Pin**: `1`-bit `WAY` sign + $\\tilde{\\theta}$ |",
                        "",
                        "- **Mathematical Synthesis**: In every row, the `FIRST` stage extracts or subtracts a finite residual, connection Hessian, phase sign, or occupancy invariant that the `NEXT` stage consumes; commuting or omitting that stage injects an exact error (`J^-1 K[v, v]`, `A - A^T != 0`, or `syn4` blindness on weight-`4` codewords) unless the `minimal interface` pin is carried across the stage boundary.",
                    ]
                ),
            ),
            (
                "K_6 Cut-Cycle Hodge Decomposition (5 + 10 = 15) & Universal Block Schur Kernel Isomorphism",
                "\n".join(
                    [
                        "Eliminating interior coordinates or reconstructing vertex potentials from pairwise differences satisfies two exact boundary theorems:",
                        "",
                        "1. **$K_6$ Cut–Cycle Orthogonal Hodge Decomposition (`5` Cut Dimensions + `10` Cycle Dimensions = `15` Edges)**: On the complete graph $K_6$ ($6$ vertices, $\\binom{6}{2} = 15$ oriented edges), the coboundary map $D : \\mathbb{R}^6 \\to \\mathbb{R}^{15}$ with $(Dp)_{ij} = p_j - p_i$ ($1 \\le i < j \\le 6$) and divergence adjoint $D^* : \\mathbb{R}^{15} \\to \\mathbb{R}^6$ satisfy:",
                        "   $$D^* D = 6 I_6 - J_6, \\qquad P_{\\mathrm{cut}} = \\frac{1}{6} D D^* \\;(\\mathrm{rank}\\; 5), \\qquad P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^* \\;(\\mathrm{rank}\\; 10), \\qquad P_{\\mathrm{cut}} + P_{\\mathrm{cyc}} = I_{15}.$$",
                        "   For any edge flow $f = D p + c \\in \\mathbb{R}^{15}$ ($c \\in \\ker D^*$), reconstructing the zero-sum endpoint potential $\\hat{p} = \\frac{1}{6} D^* f$ yields $D \\hat{p} = P_{\\mathrm{cut}} f$: **cycle circulation $c$ is preserved intact as the exact residual $f - D\\hat{p} = P_{\\mathrm{cyc}} f = c$ rather than erased by endpoint potential reconstruction**.",
                        "2. **Universal Block Schur Kernel Isomorphism & Singular-$B_{JJ}$ Scope Guard**: For any partitioned linear operator $B = \\begin{pmatrix} B_{II} & B_{IJ} \\\\ B_{JI} & B_{JJ} \\end{pmatrix}$ on $V_I \\oplus V_J$, whenever the eliminated block $B_{JJ}$ is **invertible**, the graph lift",
                        "   $$\\Psi : \\ker(B / B_{JJ}) \\stackrel{\\sim}{\\longrightarrow} \\ker(B), \\qquad u_I \\longmapsto \\bigl(u_I,\\; -B_{JJ}^{-1} B_{JI} u_I\\bigr) \\qquad \\bigl(B / B_{JJ} = B_{II} - B_{IJ} B_{JJ}^{-1} B_{JI}\\bigr)$$",
                        "   is an exact linear isomorphism with inverse $(u_I, u_J) \\mapsto u_I$. **Scope Guard**: When $B_{JJ}$ is **singular** ($\\ker B_{JJ} \\ne \\{0\\}$), $-B_{JJ}^{-1} B_{JI}$ is undefined and elimination requires the **generalized Schur relation** $\\{(u_I, u_J) : B_{JI} u_I + B_{JJ} u_J = 0,\\; B_{II} u_I + B_{IJ} u_J = 0\\}$ (retaining both range admissibility $B_{JI} u_I \\in \\mathrm{im}\\,B_{JJ}$ and interior null fiber $\\ker B_{JJ} \\cap \\ker B_{IJ}$).",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Join-vs-Project & Floor-Scaling Commutators**: Evaluate $q(7, 10; 9) - 10 \\cdot q(7, 1; 9)$ and explain how it parallels `project_then_join` vs. `join_then_project`.",
                "$q(7, 10; 9) = \\lfloor 90/7 \\rfloor = 12$ whereas $10 \\cdot q(7, 1; 9) = 10 \\cdot \\lfloor 9/7 \\rfloor = 10$, leaving commutator $12 - 10 = 2 = \\lfloor 10 \\cdot (9 \\bmod 7)/7 \\rfloor = q(7, 10; r(7, 1; 9))$. Both commutators measure the exact information lost when an intermediate projection (`floor` or marginal `SELECT DISTINCT`) discards fiber structure prior to the second operation.",
            ),
            (
                "**$K_6$ Cut–Cycle Hodge Split & Block Schur Kernel Lift**: How does $D^* D = 6I - J$ split the `15` edges of $K_6$, and what happens to $\\ker(B / B_{JJ}) \\cong \\ker(B)$ when $B_{JJ}$ is singular?",
                "Because $D^* D = 6 I_6 - J_6$ has eigenvalue $0$ on $\\mathbf{1}_6$ and $6$ on $\\mathbf{1}_6^\\perp$ ($\\dim = 5$), $P_{\\mathrm{cut}} = \\frac{1}{6} D D^*$ (`rank 5`) and $P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^*$ (`rank 10`) split $\\mathbb{R}^{15}$ orthogonally (`5 + 10 = 15`), and endpoint potential reconstruction $\\hat{p} = \\frac{1}{6} D^* f$ preserves cycle circulation as $f - D\\hat{p} = c \\in \\ker D^*$. When $B_{JJ}$ is invertible, $u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ isomorphically lifts $\\ker(B / B_{JJ})$ onto $\\ker(B)$; when $B_{JJ}$ is singular, one must retain the generalized Schur relation ($B_{JI} u_I \\in \\mathrm{im}\\,B_{JJ}$ plus $\\ker B_{JJ} \\cap \\ker B_{IJ}$).",
            ),
            (
                "**Non-Commuting `evaluation order` Precedence Ledger**: Contrast exact 2-jet curved-chart acceleration recovery $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$ with naive $J^{-1}b$, state $A - A^T$ for a two-plane gravitational lens, and explain why `EpochInverse` gates `pin = whole` on `syn4 == 0`.",
                "Under curved-chart pushforward $w = Jv,\\; b = Ja + K[v, v]$, recovering $v = J^{-1}w$ and subtracting the 2-jet Hessian residual $K[v, v]$ FIRST recovers $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$ exactly, whereas naive $J^{-1}b = a + J^{-1}K[v, v]$ injects quadratic connection bias $J^{-1}K[v, v]$ across coupled nonlinear readers. Across two lens planes $A = I - U_1 - U_2 + b\\,U_2 U_1$ ($U_i^T = U_i$), $A - A^T = b\\,[U_2, U_1]$. In `EpochInverse`, `whole ^= b` and `y = whole ^ pin` decode `(info4, syn4)` FIRST and update `pin = whole` NEXT if and only if `syn4 == 0`, preventing 16-to-1 closure collapse and keeping error frames off the reference pin.",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-VINCULUM",
        "subpath": "VINCULUM/VINCULUM_DOSSIER.md",
        "symbol_display": "`VINCULUM` (V-Vertex Apex $dv=0$ $\\leftrightarrow$ `.`, `_`, `/`, $\\overline{142857}$, $\\sqrt{\\phantom{x}}$)",
        "glyphs": ("V", ".", "/", ")"),
        "name": "The 9th Foundational Dossier `Vinculum` — How the V-Vertex Apex ($dv = 0$) Unifies the 0D Radix Point `.`, Downward Subscript Seat `_`, Scale-Invariant Valley `dv = 0` & Horizontal Fraction/Radical Bar `/`",
        "short_title": "The V-Vertex Apex (dv = 0), Radix Point, Subscript Seat & Horizontal Vinculum Bar",
        "operator_atlas_ids": "`FOUNDATIONAL-VINCULUM`, `LAT-V`, `PRES-02-SPATIAL-LINE`, `OP-DOT`, `OP-SLASH`, `OP-PAREN`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-UNDERSCORE`",
        "primary_scenes": (
            "magnetic:magnetic_absolute_scale_return",
            "magnetic:common_reference_return",
            "interaction_constitution:action_coefficient_return"),
        "greek_interlocks": "`kappa` ($\\kappa \\cdot R = 1$ across the vinculum bar & $\\kappa(\\mathtt{'V'}) = \\mathtt{0x52} = \\mathtt{'R'}$), `nu_p` ($v_p(n)$ valuation at the vertex of `V`), `Delta` ($dv = 0$ valley turnaround), `rho` ($\\overline{142857}$ repeating reptend under the vinculum)",
        "latin_counterparts": "`LAT-V` (`'V' ^ ')' == 0x7F`), `LAT-W` (`'W' ^ '(' == 0x7F`), `LAT-Q`, `FOUNDATIONAL-Q` (`'.' ^ 'Q' == 0x7F`), `FOUNDATIONAL-PRESENTATION` (`'P' ^ '/' == 0x7F`), `FOUNDATIONAL-UNDERSCORE` (`'_' ^ ' ' == 0x7F`), `FOUNDATIONAL-NOMINAL`",
        "bound_carrier": (
            "Establishes **`Vinculum`** (`FOUNDATIONAL-VINCULUM`, [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md)) as the **9th Foundational Pillar**, demonstrating how the V-vertex apex ($dv = 0$) unifies four core mathematical and typographic structures: "
            "\n  1. **Geometry of the V-Vertex Apex ($dv = 0$)**: "
            "Two angled rays—the descending left ray `\\` ($dv < 0$, projection $q : K \\twoheadrightarrow I(p)$) and the ascending right ray `/` ($dv > 0$, section $s : I(p) \\hookrightarrow K$ with $q \\circ s = \\mathrm{id}$)—converge downward until their separation narrows to a **0-dimensional apex point** (`dv = 0`). "
            "\n  2. **Fourfold Unification From the V-Vertex Apex (`dv = 0`)**: "
            "\n     - **(i) The 0D Radix Point `.` (`OP-DOT`) & Floor Quotient `Q` (`'.' ^ 'Q' == 0x7F`)**: "
            "The bottommost apex of `V` corresponds to the decimal/radix point `.` (`0x2E = 46`), whose 7-bit complement is **`'Q'` (`0x51 = 81`, `46 + 81 = 127`)**. Accordingly, the floor-quotient staircase $V(m, b; x) = \\lfloor b x / m \\rfloor = q(m, b; x)$ meets the integer lattice right before the radix point `.` separates integer quotient $Q$ from fractional remainder $r$; "
            "\n     - **(ii) Downward Subscript Seat `_` (`'_' ^ ' ' == 0x7F`)**: "
            "Anchored beneath the baseline at the converging apex, the vertex connects to the covariant subscript seat `_` ($x_1$, [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md)), pinning the ground reference $s(0)$ (`common_reference_return`); "
            "\n     - **(iii) Scale-Invariant Valley `dv = 0` in `magnetic_absolute_scale_return` ($|K|=81$)**: "
            "On the $3^4 = 81$ states `(C, L, r, dv)` ($C \\in \\{1/2, 1, 2\\}$, $L \\in \\{1, 2, 4\\}$, $r \\in \\{0, 1, 2\\}$, $dv \\in \\{-1, 0, +1\\}$), the nonzero branches $dv \\in \\{-1, +1\\}$ (54 states) determine absolute scale $C = i / dv$ ($|H(p)| = 1, U = 0$). At the vertex **`dv = 0`** (27 states), dynamic current $C \\cdot dv = 0$ vanishes identically ($|H(p)| \\in \\{1, 2, 3\\}, U \\in \\{0, 1, 2\\}$), where constant `(C*L, C*r)` triples such as `(1/2, 4, 0), (1, 2, 0), (2, 1, 0)` form **3-state scale-invariant fibers ($|H(p)| = 3, U = 2$)** resolved to singletons ($|H(\\Omega)| = 1, U = 0$) by Observation 2 `(C, L, r)`; "
            "\n     - **(iv) Horizontal Fraction & Radical Vinculum Bar (`/` / `—`, $\\overline{142857}$, $\\sqrt{\\phantom{x}}$)**: "
            "Following the radical glyph `$\\sqrt{\\phantom{x}}$` (`U+221A`), a stroke descends to the V-vertex apex, rises along the ascending stroke `/`, and extends horizontally across the top into the vinculum bar $\\overline{\\phantom{x}}$ (binding the numerator/denominator fraction bar $\\frac{\\kappa}{R}$ with $\\kappa R = 1$, `'P' ^ '/' == 0x7F`, and grouping the 6-digit period $\\overline{142857}$ where $142857 \\times 7 = 999999$). "
            "\n  3. **7-Bit Hardware & `[8,4,4]` Verification of `Vinculum`**: "
            "\n     - **`'V'` (`0x56 = 86`) $\\oplus$ `')'` (`0x29 = 41`) $= \\mathtt{0x7F}$ (`127`)** and **`'W'` (`0x57 = 87`) $\\oplus$ `'('` (`0x28 = 40`) $= \\mathtt{0x7F}$ (`127`)**: `W` and `V` are exact 7-bit complements of `(` and `)`, reflecting the classical role of the *vinculum* (Latin: binding bar) as an alternative grouping delimiter to parentheses `( ... )`; "
            "\n     - **`'V'` (`0x56 = 86`) Decoding into `SHARED_733_CORE`**: In `hamming7_return`, `'V'` (`0x56`) corrects via syndrome `3` (`leader = 0x04 = 4`) to codeword **`'R'` (`0x52 = 82` in `SHARED_733_CORE`)**, while lowercase `'v'` (`0x76 = 118 = 'V' ^ 0x20`) corrects via syndrome `5` (`leader = 0x10 = 16`) to **`'f'` (`0x66 = 102` in `SHARED_733_CORE`)**; "
            "\n     - **`'V'` (`0x56`) $\\oplus$ `'/'` (`0x2F`) $= \\mathtt{0x79} = \\mathtt{'y'}$**: XORing `'V'` with the fraction/vinculum slash `'/'` yields `'y'` (`0x79`), the 3-way branch glyph uniting the two angled rays and vertical stem."
        ),
        "bound_quotient": (
            "1. **Floor-Vertex Quotient ($V(m, b; x) = \\lfloor b x / m \\rfloor = q(m, b; x)$)**: Evaluates the integer floor immediately before the radix point `.` (`'.' ^ 'Q' == 0x7F`). "
            "2. **Dynamic Port-Ratio Quotient (`magnetic_absolute_scale_return`, $|K|=81$)**: Maps `(C, L, r, dv)` to `(C*L, C*r, dv, C*dv)`, which is 1-to-1 for $dv \\in \\{-1, +1\\}$ (`|H(p)|=1`) and forms fibers up to size 3 at the valley $dv = 0$ (`|H(p)| in {1, 2, 3}`, where `(1/2, 4, 0), (1, 2, 0), (2, 1, 0)` give `|H(p)| = 3, U = 2`). "
            "3. **Horizontal Vinculum Bar Quotient (`action_coefficient_return`, $|K|=54$)**: Maps `(Top, Bottom)` across the fraction bar to reduced ratio `Top / Bottom` away from $b = 0$."
        ),
        "bound_section": (
            "1. **Vertex Turnaround Section ($s : I(p) \\hookrightarrow K$)**: At the V-vertex apex, descending projection `\\` ($q$) meets ascending section `/` ($s$) with $q \\circ s = \\mathrm{id}$. "
            "2. **Unit-Scale Valley Section ($C = 1$ at $dv = 0$)**: Selects the canonical unit-capacitance representative inside each $dv = 0$ scale fiber of `magnetic_absolute_scale_return`."
        ),
        "bound_void": (
            "1. **At the Scale-Invariant Valley $dv = 0$ (`magnetic_absolute_scale_return`)**: The scale factor $C \\in \\{1/2, 1, 2\\}$ on the 27 valley states ($|H(p)| \\in \\{1, 2, 3\\}$, $U(x; a) \\in \\{0, 1, 2\\}$, with 3-state fibers $|H(p)| = 3, U = 2$ on matched `(C*L, C*r)` triples), recovered by Observation 2 `(C, L, r)`. "
            "2. **At the Floor Vertex $V(m, b; x) = \\lfloor b x / m \\rfloor$**: The fractional remainder $r(m, b; x) = (b x) \\bmod m$ after the radix point `.`, whose phase sum over $h \\in \\{0..m-1\\}$ cancels via Hermite's identity $\\sum_{h=0}^{m-1} V(m; d, x, h) = d x$."
        ),
        "exaptation_from_whole": (
            "1. **From 2D Wedge (`V`) to 0D Vertex (`.`), Subscript (`_`), and Horizontal Vinculum (`/`)**: "
            "Where two oblique rays meet at $dv = 0$, the degenerate apex simultaneously anchors: "
            "(a) the **0D radix point `.`** (`'.' ^ 'Q' == 0x7F`) separating integer floor $V(m, b; x) = \\lfloor b x / m \\rfloor$ from fractional digits; "
            "(b) the **downward subscript seat `_`** (`'_' ^ ' ' == 0x7F`); and "
            "(c) the **pivot of the radical $\\sqrt{\\phantom{x}}$ and horizontal vinculum bar** $\\frac{\\kappa}{R}$ / $\\overline{142857}$ (`'V' ^ ')' == 0x7F`, `'W' ^ '(' == 0x7F`, `'P' ^ '/' == 0x7F`). "
            "\n  2. **From 7 Retained Slots $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ to Cyclic Reptend $\\overline{142857}$**: "
            "In `EQUIPOISE_DOSSIER.md`, the 7-slot retained set $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ ($\\det X = 7$) complements the 3 delimiter breaks $\\{3, 6, 9\\}$ ($\\det Y = -3$), while the vinculum overbar $\\overline{142857}$ binds the period-6 expansion of $1/7 = 0.\\overline{142857}$ right after the radix point `.`."
        ),
        "exaptation_to_siblings": (
            "1. **Enriches [`LAT-V`](dossier://FIELDS/05_NOTATION/LAT_V_DOSSIER.md), [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md), [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md), [`PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md`](dossier://PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md), and [`OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md`](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md)**: "
            "Unites the floor function $V(m, b; x)$, radix dot `.` (`OP-DOT`), downward subscript `_` (`OP-UNDERSCORE-SCRIPT`), closing parenthesis `)` (`OP-PAREN`), and horizontal vinculum bar `/` (`OP-SLASH`). "
            "\n  2. **Couples With [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md)**: "
            "At the valley $dv = 0$ and under the horizontal vinculum bar, dynamic change vanishes ($dv = 0$, $\\sum_{h=0}^{m-1} \\Omega(m; d, x, h) = 0$)."
        ),
        "selective_null": (
            "1. **Vertex Zero-Drive Null ($C \\cdot dv = 0$ at $dv = 0$)**: In `magnetic_absolute_scale_return`, $dv = 0$ annihilates dynamic current $i = C \\cdot dv$, collapsing matched `(C*L, C*r)` triples across $C \\in \\{1/2, 1, 2\\}, L \\in \\{1, 2, 4\\}, r \\in \\{0, 1, 2\\}$ (such as `(1/2, 4, 0), (1, 2, 0), (2, 1, 0)`) into 3-state scale-invariant fibers ($|H(p)| = 3, U = 2$). "
            "2. **Common-Mode Reference Null ($C_{\\mathrm{LAT\\text{-}V}} = (1, -1, -1)$ in `common_reference_return`)**: Annihilates the 2D common-mode plane $\\mathrm{span}((1,1,0)^T, (1,0,1)^T)$. "
            "3. **Fraction-Bar 4-Codeword Parity Null (`0x4D ^ 0x5A ^ 0x66 ^ 0x71 == 0x00`)**: Across the horizontal vinculum bar (`0100..0111`), the four `[8,4,4]` codewords XOR to `0x00`."
        ),
        "countercorollary_law": (
            "**Four Complement Laws of `Vinculum`**: "
            "\n  1. **Enclosure-Vinculum Hardware Quartet (`'W' <-> '('`, `'V' <-> ')'`, `'P' <-> '/'`, `'Q' <-> '.'`)**: "
            "$$\\mathtt{'W'}\\oplus\\mathtt{'('} = \\mathtt{'V'}\\oplus\\mathtt{')'} = \\mathtt{'P'}\\oplus\\mathtt{'/'} = \\mathtt{'Q'}\\oplus\\mathtt{'.'} = \\mathtt{0x7F}.$$ "
            "\n  2. **`[7,4,3]` Decoding of `'V'` (`hamming7_return(86) = (0x52 'R', syn=3, lead=4)`)**: "
            "Uppercase `'V'` (`0x56 = 86`) has `[7,4,3]` syndrome `3` (`leader = 0x04 = 4`) and decodes to **`'R'` (`0x52 = 82` in `SHARED_733_CORE`)**, while `'v'` (`0x76 = 118`) decodes via `(syn=5, lead=16)` to **`'f'` (`0x66 = 102` in `SHARED_733_CORE`)**. "
            "\n  3. **Vertex-to-Bar Branch Identity (`'V' ^ '/' == 'y'`)**: "
            "$$\\mathtt{'V'}\\;(\\mathtt{0x56}) \\;\\oplus\\; \\mathtt{'/'}\\;(\\mathtt{0x2F}) = \\mathtt{0x79} = \\mathtt{'y'}.$$ "
            "\n  4. **7-Slot vs. 3-Break Partition**: "
            "$V = \\{0,1,2,4,5,7,8\\}$ ($\\det X = 7$) and $!V = \\{3,6,9\\}$ ($\\det Y = -3$) partition the 10 decimal slots (`7 + 3 = 10`)."
        ),
        "are_oeis": "Scaled Euclidean floor quotient $V(m, b; x) = \\lfloor b x / m \\rfloor$ at the V-vertex, dyadic 2-adic valuation $v_2(n)$, cyclic 6-digit reptend $\\overline{142857}$ under the vinculum bar ($1/7$), reduced Farey numerator/denominator pairs $a/b$ ($\\gcd(a,b)=1$)",
        "not_oeis": "Odd cofactor $n / 2^{v_2(n)}$ after stripping the $2^{v_2(n)}$ factor, post-radix remainder $r(m, b; x) = (b x) \\bmod m$, zero dynamic current $C \\cdot dv = 0$ along the $dv = 0$ valley",
        "bespoke_sections": (
            (
                "Four-Way Unification at the V-Vertex Apex (`dv = 0`)",
                "\n".join(
                    [
                        "Where descending projection `\\` ($dv < 0$) meets ascending section `/` ($dv > 0$) at the turnaround apex **`dv = 0`**, four core mathematical and syntactic constructs converge:",
                        "",
                        "| Apex Manifestation | Symbol & 7-Bit Mirror | Defining Identity | Behavior at `dv = 0` vs. `dv != 0` |",
                        "|---|---|---|---|",
                        "| **1. 0D Radix Point** | `.` (`0x2E = 46`) $\\oplus$ `'Q'` (`81`) $= \\mathtt{0x7F}$ | $b x / m = V(m, b; x) \\mathbin{\\mathtt{.}} d_1 d_2 \\dots$ | Separates integer floor quotient $V = \\lfloor b x / m \\rfloor$ from fractional tail |",
                        "| **2. Downward Subscript** | `_` (`0x5F = 95`) $\\oplus$ `' '` (`32`) $= \\mathtt{0x7F}$ | $x_i$, $s(0)$ datum reference | Pins covariant locus coordinate directly beneath baseline |",
                        "| **3. Turnaround Valley** | `dv = 0` in `magnetic_absolute_scale_return` ($\\lvert K\\rvert = 81$) | $i = C \\cdot dv$ ($C \\in \\{1/2, 1, 2\\}, L \\in \\{1, 2, 4\\}, r \\in \\{0, 1, 2\\}$) | $dv \\ne 0$ isolates $C = i/dv$ ($U=0$); $dv = 0$ yields matched `(C*L, C*r)` triples like `(1/2,4,0),(1,2,0),(2,1,0)` ($\\lvert H(p)\\rvert = 3, U = 2$) |",
                        "| **4. Horizontal Vinculum Bar** | `/` (`0x2F`) $\\oplus$ `'P'` $= \\mathtt{0x7F}$; `'V'` $\\oplus$ `')'` $= \\mathtt{0x7F}$ | $\\frac{\\text{Top}}{\\text{Bottom}}$ ($\\kappa R = 1$), $\\overline{142857}$, $\\sqrt{x}$ | Groups numerator/denominator without inline parens and binds period-6 reptend ($142857 \\times 7 = 999999$) |",
                    ]
                ),
            ),
            (
                "Composite Vinculum Reptend `(57 = 3 x 19, 10)`, Odd-`m` Carry Telescoping & Float-Free Radical Beatty–Wythoff",
                "\n".join(
                    [
                        "Across the vinculum reptend bar $\\overline{d_1 \\dots d_L}$ and radical bar $\\sqrt{5}$, three integer identities eliminate floating-point and composite-modulus ambiguity:",
                        "",
                        "1. **Spine-$\\times$-Midy Composite Quadrature at $(m = 57 = 3 \\times 19,\\, b = 10)$**: Under the vinculum overbar of $1/57$, the decimal period $\\mathrm{ord}_{57}(10) = \\mathrm{lcm}(1, 18) = 18$ decomposes via CRT into a constant $\\bmod\\,3$ spine $r_s = 10^s \\bmod 57 \\equiv 1 \\pmod 3$ ($0 \\le s < 18$) paired with an exact $\\bmod\\,19$ Midy half-turn $(r_s \\bmod 19) + (r_{s+9} \\bmod 19) = 19$, with Frobenius conductor $F = 57 \\cdot 10 - 57 - 10 = 503$ and $g_{\\mathrm{NOT}} = (56 \\cdot 9 - 0)/2 = 252$ unattained semigroup gaps.",
                        "2. **Odd-$m$ Alternating Carry-Row Telescoping**: Across any odd modulus $m$ with $u_{r+m,s} \\equiv u_{r,s} \\pmod m$, alternating adjacent carry-row sums telescope to twice the anchor floor quotient rather than canceling to zero:",
                        "   $$\\sum_{i=0}^{m-1} (-1)^i \\bigl(q(u_{r+i,s}) + q(u_{r+i+1,s})\\bigr) = q(u_{r,s}) + (-1)^{m-1} q(u_{r+m,s}) = 2\\,q(u_{r,s}).$$",
                        "3. **Float-Free Golden-Ratio Beatty–Wythoff Partition Under $\\sqrt{5}$**: For $\\varphi = (1 + \\sqrt{5})/2$, squaring across the radical vinculum converts $k < n\\varphi$ ($2k - n < n\\sqrt{5}$) into the exact integer discriminant $(2k - n)^2 < 5n^2$, computing $\\lfloor n\\varphi \\rfloor = \\max\\{k \\ge n : (2k - n)^2 < 5n^2\\}$ and $\\lfloor n\\varphi^2 \\rfloor - \\lfloor n\\varphi \\rfloor = n$ with zero floating-point evaluation.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Four-Way `dv = 0` Apex Unification**: What happens at `dv = 0` in `magnetic_absolute_scale_return` ($|K| = 81$), and how do `'V'`, `'W'`, `'/'`, and `'.'` pair under `0x7F ^ c`?",
                "On the $3^4 = 81$ states with $C \\in \\{1/2, 1, 2\\}, L \\in \\{1, 2, 4\\}, r \\in \\{0, 1, 2\\}, dv \\in \\{-1, 0, +1\\}$, the 54 states with `dv in {-1, +1}` have `i = C * dv != 0`, uniquely pinning `C = i / dv` (`|H(p)| = 1, U = 0`); at the 27 valley states with `dv = 0`, `C * dv = 0` vanishes (`|H(p)| in {1, 2, 3}`), where constant `(C*L, C*r)` triples like `(1/2, 4, 0), (1, 2, 0), (2, 1, 0)` form 3-state fibers (`|H(p)| = 3, U = 2`) resolved to `|H(Omega)| = 1` by `(C, L, r)`. Under `0x7F ^ c`, `'W' ^ '(' = 0x7F`, `'V' ^ ')' = 0x7F`, `'P' ^ '/' = 0x7F`, and `'Q' ^ '.' = 0x7F`.",
            ),
            (
                "**Composite `(57 = 3 x 19, 10)` Quadrature, Odd-`m` Carry Telescoping & Float-Free Beatty–Wythoff**: State $(F, g_{\\mathrm{NOT}})$ and the CRT remainder laws at $(57, 10)$, evaluate the odd-$m$ alternating carry sum, and compute $\\lfloor 5\\varphi \\rfloor$ via $(2k - n)^2 < 5n^2$.",
                "At $(m, b) = (57, 10)$, $F = 570 - 67 = 503$ and $g_{\\mathrm{NOT}} = (56 \\cdot 9)/2 = 252$, while $r_s = 10^s \\bmod 57$ ($0 \\le s < 18$) satisfies $r_s \\equiv 1 \\pmod 3$ and $(r_s \\bmod 19) + (r_{s+9} \\bmod 19) = 19$. For odd $m$, $(-1)^{m-1} = +1$ gives $\\sum_{i=0}^{m-1}(-1)^i(q(u_{r+i,s}) + q(u_{r+i+1,s})) = 2\\,q(u_{r,s})$. At $n = 5$, $5n^2 = 125$: $(2\\cdot 8 - 5)^2 = 121 < 125 < 169 = (2\\cdot 9 - 5)^2$, so $\\lfloor 5\\varphi \\rfloor = 8$ and $\\lfloor 5\\varphi^2 \\rfloor = 8 + 5 = 13$.",
            ),
        ),
    },
    {
        "id": "FOUNDATIONAL-NOMINAL",
        "subpath": "NOMINAL/NOMINAL_DOSSIER.md",
        "symbol_display": "`NOMINAL` ($\\mathrm{lhs} - \\mathrm{rhs} = 0$, $\\sum_x (m\\Delta - bd) = 0$, $\\Delta(x, d) + \\Delta(x+d, -d) = 0$)",
        "glyphs": ("N", "O", "0", "1"),
        "name": "The 10th Foundational Dossier `NOMINAL` — Equilibrium Form (`lhs - rhs = 0`), Four-Direction Grid Invariance, Pointwise Zero Centered Sum & Global Reversal Cancellation",
        "short_title": "Equilibrium Form (`lhs - rhs = 0`) & Four-Direction Grid Invariance",
        "operator_atlas_ids": "`FOUNDATIONAL-NOMINAL`, `FOUNDATIONAL-OFFSET`, `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-VINCULUM`, `FOUNDATIONAL-ORDER`, `PRES-06-FIVE-MASKED-BIASES`",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:empty_source_not_zero"),
        "greek_interlocks": "`Delta` ($\\Delta(x, d) + \\Delta(x+d, -d) = 0$ for every step $d$ and all steps $\\{d\\}$), `Gamma_overlap` ($\\sum_{h=1}^m \\Gamma(m; u, v, h) = 0$ for any $u, v$), `Xi` ($-\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(m; u, h) - \\rho(m; v, h)$), `Omega` ($\\sum_{h=0}^{m-1} \\Omega(m; d, x, h) = 0$)",
        "latin_counterparts": "`LAT-N` (`'N' ^ '1' == 0x7F`), `LAT-O` (`'O' ^ '0' == 0x7F`), `DIGIT-0` (`0`), `DIGIT-1` (`1`), `FOUNDATIONAL-OFFSET`, `FOUNDATIONAL-VINCULUM`, `FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-ORDER`",
        "bound_carrier": (
            "Establishes **`NOMINAL`** (`FOUNDATIONAL-NOMINAL`, [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md)) uniting **Equilibrium Identity Form ($\\mathrm{lhs} - \\mathrm{rhs} = 0$)** with **Four-Direction Grid Invariance**: "
            "\n  1. **Step-Transition Map ($x_{t+1} = T(x_t)$) vs. Standing Equilibrium Relation ($\\mathrm{lhs} - \\mathrm{rhs} = 0$)**: "
            "Separates state-transition trajectories ($x \\mapsto T(x)$ traced step-by-step across a scene) from invariant identities on fixed objects (masses $\\mu$, offsets $C$, equivalence classes, semigroups, and matrices) expressed in conservation form $\\mathrm{lhs} - \\mathrm{rhs} = 0$. "
            "\n  2. **Both Pointwise Zero Centered Sum (Every Step $d$) AND Global Reversal Cancellation (All Steps $\\{d\\}$)**: "
            "In equilibrium form, the offset equations hold simultaneously in parallel at two levels: "
            "\n     - **Pointwise Zero Centered Sum for Every Individual Step $d$**: "
            "$$\\begin{aligned} "
            "\\sum_{h=0}^{m-1} \\Omega(m; d, x, h) &= \\sum_{h=0}^{m-1}\\bigl(m\\,V(m; d, x, h) - (d x + h) + \\rho(m; d x, h)\\bigr) = 0, \\\\ "
            "\\sum_{x=0}^{m-1}\\bigl(m\\,\\Delta(m, b; x, d) - b d\\bigr) &= 0, \\\\ "
            "\\sum_{h=1}^{m} \\Gamma(m; u, v, h) &= \\sum_{h=1}^{m}\\bigl(\\kappa(m; v, h) - \\kappa(m; v, \\sigma(m; u, h))\\bigr) = 0, \\\\ "
            "\\Delta(x, d) + \\Delta(x+d, -d) &= \\bigl(F(x+d) - F(x)\\bigr) + \\bigl(F(x) - F(x+d)\\bigr) = 0. "
            "\\end{aligned}$$ "
            "\n     - **Global Reversal Cancellation Across All Steps $\\{d\\}$ Simultaneously**: "
            "$$\\begin{aligned} "
            "\\sum_{j=1}^{m-1} \\Xi(u, v, v + j) + \\bigl(\\rho(m; u, h) - \\rho(m; v, h)\\bigr) &= 0, \\\\ "
            "\\sum_{j \\in K} p_j = \\sum_{j \\in K} \\sum_{k \\in K} (z_j - z_k) &= 0, \\\\ "
            "\\sum_{d=1}^{m-1} \\sum_{x=0}^{m-1} \\bigl(\\Delta(m, b; x, d) + \\Delta(m, b; (x+d)\\bmod m, m-d)\\bigr) &= 0. "
            "\\end{aligned}$$ "
            "\n  3. **Time-Independent (Static) Offset Invariance Across All Four Parallel Grid Directions**: "
            "Scanning a 2D table $T(n, k) = \\lfloor b n / m \\rfloor + \\lfloor b k / m \\rfloor$ strictly along antidiagonals $n + k = s$ is a 1D traversal choice. Viewed symmetrically in parallel, the grid exhibits four co-equal directional families: "
            "\n     1. **Rows ($n = \\text{const}$, varying $k$)**: $\\Delta_{\\mathrm{col}}(n, k; d) = q(m, b; k+d) - q(m, b; k)$ is independent of $n$; "
            "\n     2. **Columns ($k = \\text{const}$, varying $n$)**: $\\Delta_{\\mathrm{row}}(n, k; d) = q(m, b; n+d) - q(m, b; n)$ is independent of $k$; "
            "\n     3. **Main Diagonals ($k - n = d = \\text{const}$)**: For every step $d$, $\\Delta(m, b; n, d) = q(m, b; n+d) - q(m, b; n) = q(m, b; d) + c(m, b; n, d) \\in \\{q(m, b; d), q(m, b; d) + 1\\}$ takes at most 2 values (collapsing to 1 value when $m \\mid b d$) and satisfies $\\sum_{n=0}^{m-1}(m\\,\\Delta(m, b; n, d) - b d) = 0$; "
            "\n     4. **Antidiagonals ($n + k = s = \\text{const}$)**: $\\Sigma(m, b; n, s-n) = q(m, b; n) + q(m, b; s-n) = q(m, b; s) - c(m, b; n, s-n) \\in \\{q(m, b; s) - 1, q(m, b; s)\\}$ is the reversal partner of the main-diagonal step difference, collapsing to 1 value when $b s \\equiv -1 \\pmod{m/\\gcd(m, b)}$."
        ),
        "bound_quotient": (
            "1. **Transition-vs.-Equilibrium Separation**: Distinguishes step-indexed transition trajectories $x_k \\to x_{k+1}$ from standing conservation identities $\\mathrm{lhs} - \\mathrm{rhs} = 0$. "
            "2. **Pointwise & Global Offset Balance Quotient**: Evaluates both $\\sum_{x=0}^{m-1}(m\\,\\Delta(m, b; x, d) - b d) = 0$ for each $d$ and $\\sum_d (\\Delta(x, d) + \\Delta(x+d, -d)) = 0$ globally. "
            "3. **Four-Direction Grid Projection**: Evaluates rows $n$, columns $k$, main diagonals $d = k - n$, and antidiagonals $s = n + k$ symmetrically without privileging $n + k = s$."
        ),
        "bound_section": (
            "1. **Equilibrium Identity Section (`lhs - rhs = 0`)**: States fixed-object invariants in zero-residual form paired with explicit step-indexed trajectory witnesses. "
            "2. **Zero-Origin Calibration Section ($s(0) = 0$ in `section_independent_calibration`)**: Anchors the reference set from which relative displacements $s(k) - s(0)$ stand in parallel."
        ),
        "bound_void": (
            "1. **Deconvolved Traversal-Order Choice**: Separates the 1D scan order (row, column, main diagonal, or antidiagonal) from the underlying 2D matrix relation. "
            "2. **Local Non-Integer Carry Coboundary $c(m, b; x, d) \\in \\{0, 1\\}$**: Nonzero on $r(m, b; d)$ phases whenever $m \\nmid b d$, summing to $r(m, b; d)$ so $m\\sum_x \\Delta(x, d) - m b d = 0$."
        ),
        "exaptation_from_whole": (
            "**Coupling Step Transitions With Standing Conservation Criteria**: "
            "Across the full torus grid, both pointwise zero centered sum (for every $d$) and global reversal cancellation (across all $\\{d\\}$) hold simultaneously in conservation form $\\mathrm{lhs} - \\mathrm{rhs} = 0$, paired cleanly with concrete step-by-step transition orbits ($W x_L - M x_0 - C = 0$)."
        ),
        "exaptation_to_siblings": (
            "1. **Conservation Consistency Across Sibling Foundational Modules**: Aligns `MOD`, `Q`, `R`, `RESIDUAL`, `UNDERSCORE`, `PRESENTATION`, `OFFSET`, `ORDER`, and `VINCULUM` on standing `lhs - rhs = 0` identities alongside concrete step witnesses. "
            "2. **Removes Antidiagonal Enumeration Bias Across `ORDER`, `OFFSET`, and `PRES-06-FIVE-MASKED-BIASES`**: Places constant-offset main diagonals $d = k - n$, rows $n$, columns $k$, and antidiagonals $s = n + k$ on equal mathematical footing."
        ),
        "selective_null": (
            "1. **Pointwise Centered Offset Null ($\\forall d,\\; \\sum_{x=0}^{m-1}(m\\,\\Delta(m, b; x, d) - b d) = 0$)**: For any step $d$, the centered step difference sums to zero over the $m$ torus phases. "
            "2. **Global Reversal Null ($\\sum_d (\\Delta(x, d) + \\Delta(x+d, -d)) = 0$)**: Forward and reverse offsets cancel identically across all steps $\\{d\\}$."
        ),
        "countercorollary_law": (
            "**Main-Diagonal Step $\\Delta(n, d) = q(n+d) - q(n)$ vs. Antidiagonal Sum $\\Sigma(n, s-n) = q(n) + q(s-n)$**: "
            "$$\\Delta(m, b; n, d) = q(m, b; d) + c(m, b; n, d) \\in \\{q(d),\\, q(d)+1\\} \\quad\\text{alongside}\\quad \\Sigma(m, b; n, s-n) = q(m, b; s) - c(m, b; n, s-n) \\in \\{q(s)-1,\\, q(s)\\},$$ "
            "proving main diagonals and antidiagonals are exact $+c / -c$ carry duals of the same two-value law, while in 7-bit ASCII `'N' (78) ^ '1' (49) = 0x7F` and `'O' (79) ^ '0' (48) = 0x7F`."
        ),
        "are_oeis": "Identically zero centered step sum $\\sum_x (m\\Delta - bd) = 0$ and global reversal sum across all four grid directions, constant unit whole $1$ complementing `'N'`, Euclidean floor staircase $\\lfloor bx/m \\rfloor$, divisibility incidence $[k \\mid n]$",
        "not_oeis": "Local nonzero phase remainder $r(m, b; x) = (bx) \\bmod m$ whose centered torus sum vanishes for every $d$, local binary step carry $c(m, b; x, d) \\in \\{0, 1\\}$",
        "bespoke_sections": (
            (
                "Four-Direction Grid Balance & Step-vs.-Conservation Identities",
                "\n".join(
                    [
                        "For any positive integers $(m, b)$, the two-dimensional quotient array $T(n, k) = \\lfloor b n / m \\rfloor + \\lfloor b k / m \\rfloor$ satisfies exact balanced laws across all four directions simultaneously:",
                        "",
                        "| Grid Direction | Index Relation | Local Two-Value Law | Exact Conservation Identity (`lhs - rhs = 0`) |",
                        "|---|---|---|---|",
                        "| **Row** | $n = \\text{const}$, step $d$ in $k$ | $\\Delta_{\\mathrm{col}}(n, k; d) = q(m, b; k+d) - q(m, b; k)$ | Independent of $n$; $\\sum_{k=0}^{m-1}(m\\Delta_{\\mathrm{col}} - bd) = 0$ |",
                        "| **Column** | $k = \\text{const}$, step $d$ in $n$ | $\\Delta_{\\mathrm{row}}(n, k; d) = q(m, b; n+d) - q(m, b; n)$ | Independent of $k$; $\\sum_{n=0}^{m-1}(m\\Delta_{\\mathrm{row}} - bd) = 0$ |",
                        "| **Main Diagonal** | $k - n = d = \\text{const}$ | $\\Delta(m, b; n, d) = q(m, b; d) + c(m, b; n, d) \\in \\{q(d), q(d)+1\\}$ | $\\sum_{n=0}^{m-1}(m\\,\\Delta(m, b; n, d) - b d) = 0$ |",
                        "| **Antidiagonal** | $n + k = s = \\text{const}$ | $\\Sigma(m, b; n, s-n) = q(m, b; s) - c(m, b; n, s-n) \\in \\{q(s)-1, q(s)\\}$ | Exact $+c / -c$ carry dual of the main diagonal |",
                        "",
                        "- **Step Transition vs. Equilibrium Identity**:",
                        "  - *Step transition*: Advancing phase $x \\mapsto x + d$ crosses a carry boundary whenever $r(m, b; x) + r(m, b; d) \\ge m$, yielding $\\Delta(m, b; x, d) = q(m, b; d) + 1$.",
                        "  - *Equilibrium identity*: Summed over $\\mathbb{Z}/m\\mathbb{Z}$, the centered step discrepancy vanishes for every step $d$:",
                        "    $$\\sum_{x=0}^{m-1} \\bigl(m\\,\\Delta(m, b; x, d) - b d\\bigr) = 0, \\qquad \\Delta(x, d) + \\Delta(x+d, -d) = 0.$$",
                        "  - *Affine run conservation*: Along a parity run of length $L$ with $\\mu = W - M > 0$, descent $v < u$ holds iff $C \\notin \\langle M, \\mu \\rangle$ and $C \\notin \\langle W, \\mu \\rangle$, with $(x_L - c) - \\frac{M}{W}(x_0 - c) = 0$ at $c = C / (W - M)$.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Four-Direction Grid Symmetry**: Why do main diagonals $k - n = d$ and antidiagonals $n + k = s$ of $T(n, k) = \\lfloor bn/m\\rfloor + \\lfloor bk/m\\rfloor$ satisfy exact $+c / -c$ dual two-value laws?",
                "Because $q(n+d) - q(n) = q(d) + c(n, d)$ adds the binary carry $c(n, d) = \\lfloor(r(n)+r(d))/m\\rfloor \\in \\{0, 1\\}$, whereas $q(n) + q(s-n) = q(s) - c(n, s-n)$ subtracts the same carry indicator, so summing $m\\Delta(n, d) - bd$ over $n \\in \\{0..m-1\\}$ vanishes identically for every $d$.",
            ),
        ),
    })


# ============================================================================
# 3. EMERGENT MATHEMATICAL CONSTRUCT SPECIFICATIONS (`CONCEPTS/`)
# ============================================================================

EMERGENT_CONSTRUCT_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "CONCEPT-LOG",
        "filename": "LOG_DOSSIER.md",
        "symbol_display": "`LOG` (`log`, $\\ln$, `ind` Discrete Log, $v_p$ Prime Valuation, $\\ell = \\ln 2$)",
        "glyphs": ("l", "o", "g"),
        "name": "The Logarithm, Discrete Index & Valuation Construct (`log`, `ind`, $v_p$) — Multiplicative-to-Additive Linearizer & Branch/Sign Fiber",
        "short_title": "Logarithm, Discrete Index & Valuation (log, ind, v_p): Multiplicative-to-Additive Linearizer",
        "operator_atlas_ids": "natural logarithm (`log`), discrete logarithm (`ind`), $p$-adic valuation (`v_p`), exponential inverse (`exp`)",
        "primary_scenes": (
            "interaction_constitution:thermochemical_sign",
            "interaction_constitution:dependent_constants",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`nu_p` (`greek_operation_rows('nu_p')`, $|K(\\mathrm{op})|=72$, $p$-adic valuation $\\nu_p(n)$ with cofactor $n // p^{\\nu_p(n)}$), `Phi` & `phi` (primitive root / discrete log base), `alpha` & `beta`",
        "latin_counterparts": "`LAT-L` ($\\ell = \\ln 2$ in Coupled Constant Law 0: $96S - 9\\zeta + 4\\pi^2\\ell - 4\\ell^3 - 24\\pi G = 0$), `LAT-I` (`ind`), `LAT-V` ($v_p$ valuation), `LAT-E` (`exp` inverse)",
        "bound_carrier": (
            "Unites the **four logarithmic linearizers** across the relational corpus: "
            "\n  1. **Continuous / Rational-Ratio Logarithm (`thermochemical_sign`)**: "
            "On positive reaction rates $(\\mathrm{forward}, \\mathrm{backward}) \\in \\{1..14\\}^2$, chemical affinity $(\\mathrm{forward} - \\mathrm{backward},\\, \\ln(\\mathrm{forward}/\\mathrm{backward}))$ turns the multiplicative rate ratio into an additive driving force; "
            "on the positive cone $\\mathbb{R}_{>0}^n$, `log` linearizes monomial systems $q^A = C$ into the integer matrix equation: "
            "$$A\\,\\log q = \\log C, \\qquad \\log q = A^{-1} \\log C \\quad (\\text{when } \\det A = \\pm 1 \\text{ as in } \\det A_{\\text{SI}} = -1);$$ "
            "\n  2. **Discrete Logarithm / Primitive-Root Index (`ind`)**: "
            "For primitive root $g \\bmod p$, $\\mathrm{ind}_g(x) \\in \\{0, \\dots, p-2\\}$ satisfies $g^{\\mathrm{ind}_g(x)} \\equiv x \\pmod p$, converting multiplication in $(\\mathbb{Z}/p\\mathbb{Z})^\\times$ into addition modulo $p - 1 = \\varphi(p)$; "
            "\n  3. **$p$-Adic Valuation (`nu_p` / $v_p$)**: "
            "For prime $p \\in \\{2, 3, 5\\}$ and $n \\in \\{1..24\\}$ ($|K(\\mathrm{op})|=72$), $\\nu_p(n) = \\max\\{v \\ge 0 : p^v \\mid n\\}$ satisfies $\\nu_p(a b) = \\nu_p(a) + \\nu_p(b)$, serving as the discrete prime-by-prime logarithm; "
            "\n  4. **Logarithmic Constant Slot $\\ell = \\ln 2$ (`LAT-L`)**: "
            "Enters Coupled Constant Law 0 ($96 S - 9\\zeta + 4\\pi^2 \\ell - 4\\ell^3 - 24\\pi G = 0$)."
        ),
        "bound_quotient": (
            "1. For real/complex `log`: $q_{\\log}(z) = \\ln|z|$ (or principal value $\\mathrm{Log}(z) = \\ln|z| + i\\,\\mathrm{Arg}(z)$). "
            "2. For discrete `ind`: $q_{\\mathrm{ind}, g}(x) = k \\in \\mathbb{Z}/\\varphi(m)\\mathbb{Z}$ where $g^k \\equiv x \\pmod m$. "
            "3. For prime valuation `nu_p`: $q_{\\nu_p}(n) = \\nu_p(n)$ (`primary_reading` in `greek_operation_rows('nu_p')`)."
        ),
        "bound_section": (
            "1. For `log`: exponential section $s(y) = e^y > 0$. "
            "2. For `ind`: power section $s(k) = g^k \\bmod p$. "
            "3. For `nu_p`: pure prime-power section $s_p(v) = p^v$ (where $n // p^v = 1$)."
        ),
        "bound_void": (
            "**Discarded Multiplicative Unit / Branch Fibers**: "
            "\n  1. **For $\\ln|x|$**: The sign $\\mathrm{sgn}(x) \\in \\{-1, +1\\}$ (or phase winding $e^{i(\\theta + 2\\pi k)}$, $k \\in \\mathbb{Z}$) and the singular exclusion at $x = 0$ (`('outside-domain', 'positive-real')` in `empty_source_not_zero`). "
            "\n  2. **For `ind_g(x)`**: Choice of generator $g$, the non-unit shell $\\gcd(x, m) > 1$ where `ind` is undefined, and winding $k + r\\,\\varphi(m)$. "
            "\n  3. **For `nu_p(n)`**: The **$p$-rough cofactor** $u_p(n) = n // p^{\\nu_p(n)}$ (`further_reading` in `greek_operation_rows('nu_p')`, where $\\gcd(u_p(n), p) = 1$)."
        ),
        "exaptation_from_whole": (
            "1. **Linearizing Multiplicative Scaling**: "
            "Restricting to the positive real cone (`positive-domain` in `empty_source_not_zero`, excluding $x \\le 0$) turns monomial equations $\\prod q(j)^{A_{i,j}} = C_i$ into linear matrix rows $\\sum_j A_{i,j} \\log q(j) = \\log C_i$, solvable via unimodular integer inversion $A^{-1} \\in GL_n(\\mathbb{Z})$ (`det = -1`) without floating-point root extraction. "
            "\n  2. **Halting Remainder as `nu_p` Witness**: "
            "In `greek_operation_rows('nu_p')`, repeated division by $p$ halts at the first `(cofactor % p) != 0`; the division count is $\\nu_p(n)$ (`primary_reading`) and the halting quotient is the $p$-rough cofactor $n // p^{\\nu_p(n)}$ (`further_reading`)."
        ),
        "exaptation_to_siblings": (
            "In `greek_operation_rows('nu_p')` ($|K(\\mathrm{op})|=72$), `primary_reading` $\\nu_p(n)$ alone has fibers up to size $48$ ($U(x; J) \\in [0, 47], M(x) \\in [69, 71]$) because all $p$-rough pairs share $\\nu_p(n) = 0$; "
            "adjoining `further_reading` $n // p^{\\nu_p(n)}$ reduces the joint fiber to size $\\le 3$ (primes $p \\in \\{2,3,5\\}$ when $v=0$) or $1$ (when $v > 0$), with prime base $p$ co-present in `Pi_prod` and `omega`."
        ),
        "selective_null": (
            "1. On $\\mathbb{Q}_{>0}^\\times$, $\\nu_p : \\mathbb{Q}_{>0}^\\times \\to \\mathbb{Z}$ annihilates all prime powers $q^k$ with $q \\ne p$ ($\\nu_p(q^k) = 0$). "
            "2. In `thermochemical_sign` ($|K|=244$), $\\ln(\\mathrm{forward}/\\mathrm{backward}) = 0$ collapses the 14 diagonal detailed-balance states $\\mathrm{forward} = \\mathrm{backward} \\in \\{1..14\\}$, requiring `forward` to separate them."
        ),
        "countercorollary_law": (
            "**Prime-Power vs. $p$-Rough Cofactor Split ($n = p^{\\nu_p(n)} \\cdot u_p(n)$)**: "
            "For every integer $n \\ge 1$ and prime $p$, valuation at $p$ splits $n$ into its $p$-primary factor $p^{\\nu_p(n)}$ and its $p$-rough cofactor $u_p(n) = n // p^{\\nu_p(n)}$ ($\\nu_p(u_p(n)) = 0$). "
            "For $p = 2$, $2^{\\nu_2(n)} = n \\mathbin{\\&} (-n)$ isolates the lowest set bit $2^{\\nu_2(n)}$, and $u_2(n) = n \\gg \\nu_2(n) = n / 2^{\\nu_2(n)}$ is the odd cofactor."
        ),
        "are_oeis": "Dyadic 2-adic valuation $\\nu_2(n)$, ternary 3-adic valuation $\\nu_3(n)$, natural logarithm constant $\\ell = \\ln 2$, Kummer carry count $\\nu_p\\!\\left(\\binom{u+v}{u}\\right) = \\frac{s_p(u) + s_p(v) - s_p(u+v)}{p - 1}$",
        "not_oeis": "Odd cofactor $u_2(n) = n / 2^{\\nu_2(n)}$ annihilated by $\\nu_2$, dyadic power $2^n$ (exponential section inverse of $\\nu_2$)",
    },
    {
        "id": "CONCEPT-PI",
        "filename": "PI_DOSSIER.md",
        "symbol_display": "`PI` (Sub-Family Evaluation $O(S; -)$, Subset Product $\\Pi_{\\text{prod}}$, Prime Count $\\mathrm{PrimeCount}(x)$ & Circle Constant $\\pi$)",
        "glyphs": ("π", "Π", "ϖ"),
        "name": "The Four-Fold `PI` Disambiguation Construct (`π / Π / ϖ`) — Separating Coordinate Projection $O(S; -)$, Subset Product $\\Pi_{\\text{prod}}$, Prime Counting $\\mathrm{PrimeCount}(x)$ & Circle Constant",
        "short_title": "Four-Fold PI Disambiguation: Sub-Family Evaluation, Subset Product, Prime Count & Circle Constant",
        "operator_atlas_ids": "finite subset product ($\\prod$), sub-family coordinate evaluation ($O(S; -)$), linear projector, half-turn rotation, four-way PI disambiguation (`circle_curve_hole_pi_boundary`)",
        "primary_scenes": (
            "interaction_constitution:dependent_constants",
            "interaction_constitution:quantum_context_return",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`Pi_prod` (`greek_operation_rows('Pi_prod')`, $|K(\\mathrm{op})|=16$ subsets of `(2,3,5,7)`), `Sigma_sum` (additive companion), `omega` (distinct prime count $\\omega(n)$ and prime-exponent support), `Phi` & `phi`",
        "latin_counterparts": "`GR-pi`, `VAR-pi`, `LAT-P`, `OP-STAR` (`*`)",
        "bound_carrier": (
            "Maintains explicit disambiguation across **four distinct mathematical objects** that traditional notation often overloads under $\\pi$: "
            "\n  1. **Sub-Family Coordinate Evaluation $O(S; -) : X \\twoheadrightarrow A(S)$**: "
            "Maps $x \\in X$ to its retained coordinate tuple $O(S; x) = (O(i; x))_{i \\in S}$, retaining complementary coordinates $O(!S; x)$ ($r(x; s) = x - s(O(S; x))$); "
            "\n  2. **Finite Subset Product $\\Pi_{\\text{prod}}$ (`greek_operation_rows('Pi_prod')`)**: "
            "On the $16$ bitmasks of primes `(2, 3, 5, 7)`, $\\Pi_{\\text{prod}}(\\mathrm{mask}) = \\prod_{j \\in \\mathrm{mask}} p(j)$ maps each subset to its squarefree integer product (`1..210`); "
            "\n  3. **Prime-Counting Step Function $\\mathrm{PrimeCount}(x) = \\#\\{p \\le x : p \\text{ prime}\\}$**: "
            "The cumulative count of primes ($d(p) = 2$); "
            "\n  4. **Circle / Half-Turn Spectral Constant $\\mathrm{\\pi}$ (`GR-pi` in Coupled Constant Laws 0, 1, 2 & `circle_curve_hole_pi_boundary`)**: "
            "Binds `'pi'` to `('GR-pi',)` in continuous constant identities, while discrete polygonal/rational chord approximations retain an explicit chord/arc closure residual."
        ),
        "bound_quotient": (
            "1. For sub-family evaluation $O(S; -)$: the evaluated sub-tuple $y = O(S; x)$. "
            "2. For $\\Pi_{\\text{prod}}$: the product $\\prod_{j \\in \\mathrm{mask}} p(j)$ (`primary_reading` in `Pi_prod`, $|H(\\text{primary})| = 1$ on distinct primes). "
            "3. For $\\mathrm{PrimeCount}(x)$: the prime count $\\sum_{p \\le x} 1$. "
            "4. For `GR-pi` in `dependent_constants` ($|K|=16$): `primary_reading` $(e^2/h, h/e)$."
        ),
        "bound_section": (
            "1. For $O(S; -)$: zero-padding section $s(y)$ setting omitted coordinates $!S$ to their reference anchor. "
            "2. For $\\Pi_{\\text{prod}}$: unique prime-factorization section $n \\mapsto \\{j : p(j) \\mid n\\}$ by unique factorization. "
            "3. For $\\mathrm{PrimeCount}(x)$: the $k$-th prime section $k \\mapsto p(k)$ (where $p(k)$ is the $k$-th prime, satisfying $\\mathrm{PrimeCount}(p(k)) = k$)."
        ),
        "bound_void": (
            "1. **For $O(S; -)$**: The complementary coordinate fiber $O(!S; x) = x - s(O(S; x))$. "
            "2. **For $\\Pi_{\\text{prod}}$ vs. $\\Sigma_{\\text{sum}}$**: The additive subset sum $\\Sigma_{\\text{sum}}(\\mathrm{mask}) = \\sum_{j \\in \\mathrm{mask}} p(j)$ (`further_reading` of `Pi_prod`). "
            "3. **For $\\mathrm{PrimeCount}(x)$**: The non-prime integers $n \\le x$ ($n = 1$ and composites $d(n) > 2$) where $\\mathrm{PrimeCount}(n) - \\mathrm{PrimeCount}(n-1) = 0$. "
            "4. **For discrete cyclometry**: The chord/arc closure defect $\\varepsilon(\\text{arc})$ between finite rational polygon steps and continuum rotation."
        ),
        "exaptation_from_whole": (
            "1. **Why $\\Pi_{\\text{prod}}$ Has Zero Collision ($U = 0$) Where $\\Sigma_{\\text{sum}}$ Collides ($U > 0$)**: "
            "On the 16 subsets of `(2, 3, 5, 7)`, $\\Sigma_{\\text{sum}}$ collides on `{2, 3}` ($5$) vs. `{5}` ($5$), `{2, 5}` ($7$) vs. `{7}` ($7$), and `{3, 7}` ($10$) vs. `{2, 3, 5}` ($10$), leaving $|H(\\text{primary})| = 2, U = 1$. "
            "Because primes have no nontrivial divisors, $\\Pi_{\\text{prod}}$ has $|H(\\text{primary})| = 1, U = 0$ across all 16 subsets by unique factorization. "
            "\n  2. **Greek Case XOR Shift at `GR-pi`**: "
            "In the 24-letter Greek alphabet, `GR-pi` (`Π = U+03A0 = 928`, `π = U+03C0 = 960`) is the 16th letter (`index = 15`) where `lower ^ upper` shifts from `32` (`0x20`) to `96` (`0x60 = 32 ^ 64`) at the 6-bit boundary."
        ),
        "exaptation_to_siblings": (
            "What $\\Sigma_{\\text{sum}}$ conflates (`{2,3}` vs. `{5}`, `{2,5}` vs. `{7}`, `{2,3,5}` vs. `{3,7}`), its `further_reading` $\\Pi_{\\text{prod}}$ (`6` vs. `5`, `10` vs. `7`, `30` vs. `21`) separates into singletons ($|H(\\Omega)| = 1, U = 0$). "
            "The identity $P(x) P(y) = P(x \\oplus y)\\,P(x \\mathbin{\\&} y)^2$ links `PI` directly to `^` (`OP-CARET`) and `&` (`OP-AMPERSAND`)."
        ),
        "selective_null": (
            "1. **Sub-Family Evaluation $O(S; -)$**: Applies block selector $C(S) = \\begin{pmatrix} I(S) & 0 \\end{pmatrix}$, annihilating the complementary subspace $E(!S) = \\begin{pmatrix} 0 \\\\ I(!S) \\end{pmatrix}$ ($C(S) \\cdot E(!S) = 0$). "
            "2. **Prime-Counting $\\mathrm{PrimeCount}(x)$**: First difference $\\Delta \\mathrm{PrimeCount}(n) = [d(n) == 2]$ annihilates composite integers ($d(n) > 2$) and the unit $n = 1$."
        ),
        "countercorollary_law": (
            "1. **Primes vs. Composites**: For every integer $n \\ge 2$, $[n \\text{ prime}] \\oplus [n \\text{ composite}] = 1$, so $n - 1 = \\mathrm{PrimeCount}(n) + C(\\text{comp}; n)$. "
            "2. **Bitwise Subset Complement in `Pi_prod`**: On 4-bit masks $m \\in \\{0..15\\}$ of `(2,3,5,7)`, $m$ and its complement $15 \\oplus m$ satisfy: "
            "$$\\Pi_{\\text{prod}}(m) \\cdot \\Pi_{\\text{prod}}(15 \\oplus m) = 210, \\qquad \\Sigma_{\\text{sum}}(m) + \\Sigma_{\\text{sum}}(15 \\oplus m) = 17.$$"
        ),
        "are_oeis": "Primorial products $p_n\\# = \\prod_{k=1}^n p(k) = 1, 2, 6, 30, 210, \\dots$, prime-counting step function $\\mathrm{PrimeCount}(n) = \\sum_{p \\le n} 1$, circle/half-turn constant $\\mathrm{\\pi} = 3.14159265\\dots$",
        "not_oeis": "Cumulative prime sums $\\sum_{k=1}^n p(k)$ (additive companion of $p_n\\#$), composite integers $d(n) > 2$, composite-counting function $n - \\mathrm{PrimeCount}(n) - 1$ ($n \\ge 1$)",
        "bespoke_sections": (
            (
                "Injective Top-Prime Peeling of Euler's Reciprocal Mass $M(S)$, Lucas–Pratt Witness Trees & $\\mathrm{PrimeCount}(10^5) = 200 + 9{,}392$",
                "\n".join(
                    [
                        "Extending $\\Pi_{\\mathrm{prod}}(S) = \\prod_{p \\in S} p$ and $\\mathrm{PrimeCount}(x)$ to rational Euler products and quadratic-form norms ([`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py)) yields three exact prime-set invariants:",
                        "",
                        "1. **Top-Prime Peeling Inverse of Euler's Reciprocal Mass $M(S) = \\prod_{p \\in S} \\frac{p}{p - 1}$**:",
                        "   - Even when smaller primes cancel against $(p' - 1)$ in the reduced fraction $M(S) = N / D$ (for instance $M(\\{3, 7\\}) = \\frac{3}{2} \\cdot \\frac{7}{6} = \\frac{7}{4}$, where `3` cancels out of the numerator), the largest prime $p_{\\max} = \\max(S)$ satisfies $p_{\\max} > p - 1$ for all $p \\in S$ and therefore equals the largest prime factor of $N$.",
                        "   - Multiplying $M \\leftarrow M \\cdot \\frac{p_{\\max} - 1}{p_{\\max}}$ restores any cancelled lower prime and reconstructs **every** finite prime set $S$ uniquely (`M({3,7,11,13,37}) = 37037/17280 -> 37, 13, 11, 7, 3`).",
                        "2. **Recursive Lucas–Pratt Primality Certificate Trees & Base-`13` 101-Digit CRT Prime**:",
                        "   - Every odd prime $p$ admits a succinct recursive Lucas–Pratt certificate tree rooted at $p = 2$ via a primitive-root witness $g^{(p-1)/q} \\not\\equiv 1 \\pmod p$ across all prime divisors $q \\mid (p - 1)$ (verified end-to-end on `8,543,957`), alongside the 101-digit base-13 CRT prime $13^{100} + \\mathtt{A529C26}_{13}$ (`112` decimal digits, residues $(2, 6, 7, 11)$ modulo $(3, 13, 31, 137)$).",
                        "3. **Torus-Lens Partition of $\\mathrm{PrimeCount}(10^5) = 9{,}592$**:",
                        "   - Under Cornacchia's $O(\\log^2 p)$ Euclidean descent on $Q(x, y) = 169x^2 + 9y^2$ ($\\Delta = -6084$, $h(-39) = 4$), the `9,592` primes $\\le 10^5$ split into **`200` geodesic primes** (`2.085%`, smallest `313`) and **`9,392` void primes** (`97.915%`).",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Euler Reciprocal Mass Peeling (`M({3, 7}) = 7/4`)**: Why does `3` disappear from the reduced numerator of $M(\\{3, 7\\}) = 7/4$, and how does top-prime peeling still recover $\\{3, 7\\}$ uniquely?",
                "In $\\frac{3}{2} \\cdot \\frac{7}{6} = \\frac{7}{4}$, `3` cancels against $7 - 1 = 6$; however, the largest prime $p_{\\max} = 7 > p - 1$ cannot cancel against any denominator factor and stands as $\\max(\\mathrm{supp}(7)) = 7$. Peeling `7` via $\\frac{7}{4} \\cdot \\frac{6}{7} = \\frac{3}{2}$ immediately restores `3` in the numerator and terminates at $\\frac{3}{2} \\cdot \\frac{2}{3} = 1$.",
            ),
        ),
    },
    {
        "id": "CONCEPT-GF",
        "filename": "GF_DOSSIER.md",
        "symbol_display": "`GF` ($\\mathrm{GF}(p^k)$ / $\\mathrm{GF}(8)$, $H_L(z) = \\sum_{r=0}^{L-1} z^r$, $G_F$)",
        "glyphs": ("G", "F"),
        "name": "The Three-Fold `GF` Construct — Galois Fields $\\mathrm{GF}(p^k)$ / $\\mathrm{GF}(8)$ Trace Chart, Generating Functions $H_L(z)$ & Fermi Coupling $G_F$",
        "short_title": "Galois Fields GF(p^k) / GF(8) Trace Chart, Generating Functions H_L(z) & Fermi Coupling G_F",
        "operator_atlas_ids": "polynomial evaluation ($P(X) = P(b) + (X-b)K_b$), finite-field trace (`Tr`), cyclic Hamming codes, Cauchy product convolution",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:dependent_constants"),
        "greek_interlocks": "`alpha` (primitive root $\\alpha \\in \\mathrm{GF}(8)^\\times$ with $\\alpha^3 + \\alpha + 1 = 0$), `epsilon` & `kappa` (cyclic `[7,4,3]` Hamming code over $\\mathrm{GF}(2)$), `zeta` (generating series)",
        "latin_counterparts": "`LAT-G` & `LAT-F` (`('LAT-G', 'LAT-F')` in `PHYSICAL_CONSTANT_SERIALIZATIONS` for `GF = 1.1663787e-5 GeV^-2`), `OP-CARET` (`^` addition in $\\mathrm{GF}(2^k)$), `OP-STAR` (`*` polynomial multiplication)",
        "bound_carrier": (
            "Separates the **three distinct constructs denoted `GF`** cleanly: "
            "\n  1. **Galois Fields $\\mathrm{GF}(p^k)$ and $\\mathrm{GF}(8) = \\mathbb{F}_2[x]/(x^3 + x + 1)$ Trace Representation**: "
            "Identifying an 8-seat pin with $0 \\in \\mathrm{GF}(8)$ and $1, \\alpha, \\dots, \\alpha^6 \\in \\mathrm{GF}(8)^\\times$ ($\\alpha^3 = \\alpha + 1$), "
            "every binary function $f : \\mathrm{GF}(8) \\to \\mathbb{F}_2$ admits the unique polynomial trace expansion: "
            "$$f(x) = c \\oplus \\mathrm{Tr}(a x \\oplus b x^3) \\oplus p\\,[x = 0], \\qquad c, p \\in \\mathbb{F}_2,\\; a, b \\in \\mathrm{GF}(8),$$ "
            "where $b = 0$ and $p = 0$ on all 16 extended `[8,4,4]` codewords ($f(x) = c \\oplus \\mathrm{Tr}(a x)$), while $(b, p)$ captures the non-codeword residual; "
            "\n  2. **Generating Functions & Occupation Polynomials $H_L(z)$**: "
            "For any finite length $L$: "
            "$$H_L(z) = \\sum_{r=0}^{L-1} z^r, \\qquad (z - 1)\\,H_L(z) = z^L - 1, \\qquad H_{L M}(z) = H_L(z)\\,H_M(z^L),$$ "
            "where multiplying $H_L(z)$ by $H_M(z^L)$ realizes the mixed-radix split $t = r + L q$ ($0 \\le r < L, 0 \\le q < M$); "
            "\n  3. **Fermi Coupling Constant `GF` ($G_F = 1.1663787 \\times 10^{-5}\\,\\mathrm{GeV}^{-2}$)**: "
            "Bound to `('LAT-G', 'LAT-F')` in `PHYSICAL_CONSTANT_SERIALIZATIONS` with `exact = False` (`uncertainty = '6e-12'`), contrasted with exact defined SI constants."
        ),
        "bound_quotient": (
            "1. **In $\\mathrm{GF}(8) = \\mathbb{F}_2[x]/(x^3+x+1)$**: Reduction modulo $M(x) = x^3 + x + 1$ (`0b1011`), mapping $\\mathbb{F}_2[x] \\twoheadrightarrow \\mathrm{GF}(8)$, and linear trace $\\mathrm{Tr}(z) = z \\oplus z^2 \\oplus z^4$. "
            "2. **In Generating Functions**: Evaluation $P(X) \\mapsto P(b)$ modulo $(X - b)$, or series truncation modulo $z^N$."
        ),
        "bound_section": (
            "1. **In $\\mathrm{GF}(8)$**: Canonical degree-$\\le 2$ polynomial representative $s(u_0 + u_1 \\alpha + u_2 \\alpha^2) = u_0 + u_1 x + u_2 x^2 \\in \\mathbb{F}_2[x]_{<3}$. "
            "2. **In Generating Functions**: Coefficient extraction $[z^n] F(z) = a_n$."
        ),
        "bound_void": (
            "1. **For $\\mathrm{GF}(8)$ Trace Chart**: "
            "The 8-seat pin `(seat_labels, puncture)` fixing the field structure (`256 = 16 codewords + 240 non-codewords`), the 2-bit kernel of $\\mathrm{Tr} : \\mathrm{GF}(8) \\to \\mathbb{F}_2$ ($|\\ker(\\mathrm{Tr})| = 4$), and the cubic/puncture coefficients $(b, p)$. "
            "2. **For Polynomial Evaluation $P(X) \\mapsto P(b)$**: "
            "The quotient polynomial $K_b(X) = (P(X) - P(b))/(X - b)$ in $P(X) = P(b) + (X - b) K_b(X)$, which vanishes at $X = b$. "
            "3. **For $(z - 1) H_L(z) = z^L - 1$**: "
            "The removable singularity at $z = 1$, where naive division yields `0/0` while $\\sum_{r=0}^{L-1} 1 = L$."
        ),
        "exaptation_from_whole": (
            "1. **Irreducible Polynomial Remainder in $\\mathrm{GF}(8)$**: "
            "In $\\mathbb{F}_2[x]$, reducing shift overflow bit 3 (`0b1000`) modulo $x^3 + x + 1$ (`acc ^= 0b1011`) feeds back into bits 1 and 0, generating the 7-cycle of $\\mathrm{GF}(8)^\\times$ (Simplex dual of `[7,4,3]` Hamming). "
            "\n  2. **Mixed-Radix Factorization $H_{LM}(z) = H_L(z)\\,H_M(z^L)$**: "
            "$$H_L(z)\\,H_M(z^L) = \\left(\\sum_{r=0}^{L-1} z^r\\right)\\left(\\sum_{q=0}^{M-1} z^{L q}\\right) = \\sum_{q=0}^{M-1} \\sum_{r=0}^{L-1} z^{L q + r} = \\sum_{t=0}^{L M - 1} z^t = H_{L M}(z),$$ "
            "realizing $t = r + L q$ via modular remainder $r = t \\bmod L$ and quotient $q = \\lfloor t / L \\rfloor$."
        ),
        "exaptation_to_siblings": (
            "1. In `contextual_binary_coefficients`, $(c, a) \\in \\mathbb{F}_2 \\times \\mathrm{GF}(8)$ parameterizes `GR-kappa` (the 16 codewords) and $(b, p) \\in \\mathrm{GF}(8) \\times \\mathbb{F}_2$ parameterizes `RESIDUAL` (`GR-epsilon`). "
            "2. Polynomial remainder $P(b) = P(X) \\bmod (X - b)$ and quotient $K_b(X) = (P(X) - P(b)) // (X - b)$ mirror `%` (`MOD`) and `//` (`Q`)."
        ),
        "selective_null": (
            "1. **In $\\mathrm{GF}(8)$**: $\\mathrm{Tr}(z) = z \\oplus z^2 \\oplus z^4$ annihilates all Frobenius differences $w \\oplus w^2$ ($\\mathrm{Tr}(w \\oplus w^2) = 0$). "
            "2. **In Generating Functions**: Evaluation at $X = b$ annihilates the ideal $(X - b)\\mathbb{Z}[X]$ ($C_{\\mathrm{eval}, b}((X - b) K_b(X)) = 0$)."
        ),
        "countercorollary_law": (
            "**Bitwise Complement Inversion in $\\mathrm{GF}(8)$ Trace Expansion**: "
            "In $f(x) = c \\oplus \\mathrm{Tr}(a x \\oplus b x^3) \\oplus p[x = 0]$, flipping the constant bit $c \\mapsto 1 \\oplus c$ complements all 8 truth-table coordinates simultaneously (`mask -> 255 ^ mask` in `boolean_multiplex_rows()`): "
            "$$f_{1 \\oplus c, a, b, p}(x) = 1 \\oplus f_{c, a, b, p}(x) \\qquad (\\forall x \\in \\mathrm{GF}(8)).$$"
        ),
        "are_oeis": "Irreducible polynomial counts $I_2(n) = \\frac{1}{n}\\sum_{d \\mid n} \\mu(n/d) 2^d$ over $\\mathrm{GF}(2)$, primitive polynomial counts $\\frac{\\varphi(2^n - 1)}{n}$ over $\\mathrm{GF}(2)$, field cardinalities $2^n$, Hamming coset weight enumerators",
        "not_oeis": "Reducible monic degree-$n$ polynomials over $\\mathrm{GF}(2)$ ($2^n - I_2(n)$, complement of $I_2(n)$ in $2^n$)",
        "bespoke_sections": (
            (
                "Word-Free `GF(8)` Mattson–Solomon Trace Bitwise-AND (`rx_product`) & Popcount (`rx_count`) Algebra",
                "\n".join(
                    [
                        "Evaluating polynomials over $\\mathrm{GF}(8)^\\times = \\{1, \\alpha, \\dots, \\alpha^6\\}$ ($\\alpha^3 + \\alpha + 1 = 0$) via the 7-point Mattson–Solomon transform maps finite-field algebra onto word-free bitwise operations (`evaluation order`: evaluate onto the 7-point cyclic orbit FIRST before pointwise contraction NEXT):",
                        "",
                        "1. **Pointwise Bitwise-AND Multiplication (`rx_product`)**: Under the 7-bit evaluation map $\\mathrm{ev}(P) = \\bigl(P(\\alpha^0), P(\\alpha^1), \\dots, P(\\alpha^6)\\bigr) \\in \\mathbb{F}_2^7$, multiplying any two $\\mathbb{F}_2$-valued functions on $\\mathrm{GF}(8)^\\times$ is exact componentwise bitwise-AND (`u & v`) with zero carry propagation and zero lookup tables:",
                        "   $$\\mathrm{ev}(P \\cdot Q) = \\mathrm{ev}(P) \\mathbin{\\&} \\mathrm{ev}(Q) \\in \\mathbb{F}_2^7, \\qquad \\mathrm{ev}(P \\oplus Q) = \\mathrm{ev}(P) \\oplus \\mathrm{ev}(Q).$$",
                        "2. **Hardware Popcount Weight & Trace Orthogonality (`rx_count`)**: For every nonzero linear trace codeword $u_a = (\\mathrm{Tr}(a \\alpha^j))_{j=0}^6$ ($a \\in \\mathrm{GF}(8)^\\times$), hardware popcount (`rx_count`) satisfies $\\mathrm{wt}(u_a) = 4$, and inner trace contraction reduces to $\\mathrm{wt}(u_a \\mathbin{\\&} u_b) = 2$ for $a \\ne b$ versus $4$ for $a = b$ (`minimal interface`: 7-bit register width suffices to separate all 8 linear characters).",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Word-Free `GF(8)` Mattson–Solomon Bitwise-AND (`rx_product`) & Popcount (`rx_count`)**: How do `rx_product` and `rx_count` evaluate multiplication and trace inner products on $\\mathrm{GF}(8)^\\times$ without lookup tables?",
                "Evaluating polynomials on the 7-element cyclic group $\\mathrm{GF}(8)^\\times = \\{\\alpha^0, \\dots, \\alpha^6\\}$ turns pointwise multiplication into 7-bit bitwise-AND `ev(P * Q) = ev(P) & ev(Q)` (`rx_product`) and addition into XOR `^`, while `rx_count` (hardware popcount) evaluates every nonzero Simplex/trace codeword to weight `4` and every distinct pair overlap `wt(u_a & u_b)` to `2`.",
            ),
        ),
    },
    {
        "id": "CONCEPT-EXP-ZETA-MU",
        "filename": "EXP_ZETA_MOBIUS_DOSSIER.md",
        "symbol_display": "`EXP / ZETA / MU` ($\\exp(t A)$, Poset Cumulation $\\zeta = P$, Möbius Inversion $\\mu = P^{-1}$)",
        "glyphs": ("e", "ζ", "μ"),
        "name": "The Exponential, Poset Zeta Cumulation & Möbius Inversion Triad (`exp`, `zeta`, `mu`) — Propagators, Divisor Sums & Inclusion-Exclusion Sieves",
        "short_title": "Exponential Flow, Poset Zeta Cumulation & Möbius Inversion Triad (exp, zeta, mu)",
        "operator_atlas_ids": "matrix/scalar exponential (`exp`), poset zeta cumulation (`y = P f`), Möbius inversion (`f = P^{-1} y`), arithmetic Möbius function `mu(n)`",
        "primary_scenes": (
            "interaction_constitution:regular_lift_counterexample",
            "interaction_constitution:dependent_constants",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`zeta` (`greek_operation_rows('zeta')`, $|K(\\mathrm{op})|=16$), `mu` (`greek_operation_rows('mu')`, $|K(\\mathrm{op})|=16$), `tau`, `phi`, `Phi`, `omega`",
        "latin_counterparts": "`GR-zeta`, `GR-mu`, `LAT-E` (`exp`), `LAT-Z` (`zeta`), `LAT-M` (`mu`)",
        "bound_carrier": (
            "1. **Continuous & Matrix Exponential Flow (`regular_lift_counterexample`, $|K|=9$)**: "
            "State propagators $R(t) = \\exp(t A) C$ generated by $A$, and the flat non-analytic function $\\exp(-1/t^2)$ on $t \\in \\{-4..4\\}$; "
            "\n  2. **Divisor & Subset Poset Zeta Cumulation (`greek_operation_rows('zeta')`, $|K(\\mathrm{op})|=16$)**: "
            "Upper-triangular cumulation $y(n) = (P f)(n) = \\sum_{d \\mid n} f(d)$ across $n \\in \\{1..16\\}$ (`primary_reading` $\\sum_{d \\mid n} \\varphi(d) = n$, `further_reading` $((d, \\varphi(d)))_{d \\mid n}$, $|N(\\mathfrak R)| = 240$); "
            "\n  3. **Möbius Inversion (`greek_operation_rows('mu')`, $|K(\\mathrm{op})|=16$)**: "
            "Exact inverse matrix $P^{-1}(d, n) = \\mu(n/d)[d \\mid n]$ recovering $f(n) = \\sum_{d \\mid n} \\mu(n/d)\\,y(d)$ across $n \\in \\{1..16\\}$ (`primary_reading` $\\sum_{d \\mid n} \\mu(n/d) d = \\varphi(n)$ with $|H(p)| \\in [1, 4], U(x; J) \\in [0, 3]$, `further_reading` $((d, \\mu(n/d)))_{d \\mid n}$ with $|H(\\Omega)| = 1$)."
        ),
        "bound_quotient": (
            "1. For `exp`: state $R(t) = \\exp(t A) C$, or $\\exp(-1/t^2)$ (`primary_reading` in `regular_lift_counterexample`). "
            "2. For `zeta`: cumulative divisor sum $y(n) = \\sum_{d \\mid n} f(d)$ ($\\sum_{d \\mid n} \\varphi(d) = n$ in `greek_operation_rows('zeta')`). "
            "3. For `mu`: Möbius-inverted totient $\\sum_{d \\mid n} \\mu(n/d) d = \\varphi(n)$ (`primary_reading` in `greek_operation_rows('mu')`) and squarefree parity sign $\\mu(n) \\in \\{-1, 0, +1\\}$."
        ),
        "bound_section": (
            "1. For `zeta` ($P$) and `mu` ($P^{-1}$): mutual two-sided inverses ($P P^{-1} = P^{-1} P = I$ on any locally finite poset). "
            "2. For `exp`: `log` (`CONCEPT-LOG`) on the positive branch, or generator extraction $A = \\dot{R}(0) C^{-1}$."
        ),
        "bound_void": (
            "1. **For `exp(-1/t^2)` (`regular_lift_counterexample`)**: Sign $\\mathrm{sgn}(t) \\in \\{-1, +1\\}$ for $t \\ne 0$, and at $t = 0$ all Taylor derivatives $\\frac{d^k}{dt^k}\\exp(-1/t^2)\\big|_{t=0} = 0$ vanish while the function is nonzero away from $0$. "
            "2. **For `greek_operation_rows('mu')` ($|K(\\mathrm{op})|=16$)**: Observation 1 $\\varphi(n) = \\sum_{d \\mid n} \\mu(n/d) d$ equates totient-matched integers ($|H(p)| \\in [1, 4], U(x; J) \\in [0, 3]$) until Observation 2 $((d, \\mu(n/d)))_{d \\mid n}$ resolves all 16 rows ($|H(\\Omega)| = 1$), while raw $\\mu(n) \\in \\{-1, 0, +1\\}$ partitions $\\{1..16\\}$ into 6 primes ($-1$), 5 even-weight squarefree integers (`1, 6, 10, 14, 15`, $+1$), and 5 squareful integers (`4, 8, 9, 12, 16`, $0$)."
        ),
        "exaptation_from_whole": (
            "1. **Möbius Isolation of Primitive Contributions**: "
            "In a divisor poset, $y(n) = \\sum_{d \\mid n} f(d)$ (`zeta`) aggregates primitive terms $f(n)$ with proper divisor terms $\\sum_{d \\mid n, d < n} f(d)$. Möbius inversion $f(n) = \\sum_{d \\mid n} \\mu(n/d) y(d)$ subtracts over-counted sub-divisors using $(-1)^{\\omega(n/d)}$ on squarefree quotients while vanishing on squareful quotients. "
            "\n  2. **Symmetric vs. Skew Parts of Exponential Propagators**: "
            "Along $R(t) = \\exp(t A) C$, $\\frac{d}{dt}(R^T R) = R^T (A^T + A) R = -R^T Q R$ sees only symmetric dissipation $Q = -(A^T + A)$ and annihilates skew circulation $J = (A - A^T)/2$, which requires the asymmetric derivative $S = \\dot{R}(0) R(0)^T = A (C C^T)$."
        ),
        "exaptation_to_siblings": (
            "In `greek_operation_rows('zeta')` ($|K(\\mathrm{op})|=16$) and `greek_operation_rows('mu')` ($|K(\\mathrm{op})|=16$), `further_reading` records the explicit divisor-by-divisor tuples $((d, \\varphi(d)))_{d \\mid n}$ and $((d, \\mu(n/d)))_{d \\mid n}$ co-present with `tau` ($|\\mathrm{divisors}(n)|$), `omega`, and `Phi`."
        ),
        "selective_null": (
            "1. **Squareful Annihilation by $\\mu(n)$**: $\\mu(n) = 0$ vanishes on every integer $n$ divisible by a square $p^2$ ($\\Omega(n) > \\omega(n)$). "
            "2. **Flat Singularity of $\\exp(-1/t^2)$ at $t = 0$**: Every Taylor derivative $\\delta_0^{(k)}(f) = f^{(k)}(0)$ vanishes on $\\exp(-1/t^2)$, demonstrating that local Taylor jets do not determine global behavior without domain fibers."
        ),
        "countercorollary_law": (
            "**Zero-Sum Orthogonality of $\\mu$ and $\\zeta$**: "
            "For every integer $n > 1$, the divisor sum of $\\mu(d)$ vanishes identically: "
            "$$\\sum_{d \\mid n} \\mu(d) = [n == 1] = \\begin{cases} 1 & n = 1, \\\\ 0 & n > 1, \\end{cases}$$ "
            "since among the $2^{\\omega(n)}$ squarefree divisors of $n$, exactly half ($2^{\\omega(n)-1}$) carry $\\mu = +1$ and half carry $\\mu = -1$."
        ),
        "are_oeis": "Arithmetic Möbius function $\\mu(n) \\in \\{-1, 0, +1\\}$, divisor-poset zeta matrix $P(d, n) = [d \\mid n]$, Möbius inverse matrix $P^{-1}(d, n) = \\mu(n/d)[d \\mid n]$, Euler's constant $\\mathrm{e} = \\sum_{k \\ge 0} 1/k!$",
        "not_oeis": "Squareful integers $n$ ($p^2 \\mid n$) where $\\mu(n) = 0$, squarefree integers $n$ ($\\Omega(n) = \\omega(n)$) where $\\mu(n) = (-1)^{\\omega(n)} \\ne 0$",
    },
    {
        "id": "CONCEPT-FOURIER-WALSH-TRIG",
        "filename": "FOURIER_WALSH_TRIG_DOSSIER.md",
        "symbol_display": "`FOURIER / WALSH / TRIG` ($\\mathrm{DFT}$, Walsh–Hadamard $W_f$, $\\mathrm{ANF}$, $\\sin / \\cos / \\tan$)",
        "glyphs": ("F", "W", "χ"),
        "name": "The Spectral, Walsh–Hadamard, ANF & Trigonometric Construct (`Fourier/DFT`, `Walsh/ANF`, `sin/cos/tan`) — Character Orthogonality & Phase/Period Fibers",
        "short_title": "Spectral DFT, Walsh-Hadamard Transform, ANF & Trigonometric Phase/Period Fibers",
        "operator_atlas_ids": "discrete Fourier/character transform, Walsh–Hadamard transform / Algebraic Normal Form (ANF), trigonometric functions (`sin/cos/tan`), planar rotation, boolean Walsh duality",
        "primary_scenes": (
            "magnetic:grounded_harmonic_offset",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`chi` (`multiplex_signed_character` & `grounded_harmonic_offset` $v_{n+1} + v_{n-1} = 2\\chi v_n$), `sigma` & `Gamma_overlap` ($\\mathrm{wt}(x \\oplus y)$ Walsh exponent), `theta` / `omega`",
        "latin_counterparts": "`LAT-F` (`Fourier`), `LAT-W` (`Walsh`), `LAT-X` (`XOR` character $(-1)^{\\langle u, x \\rangle}$), `LAT-G` (`grounded_harmonic_offset`)",
        "bound_carrier": (
            "1. **256-Function 3-Input Boolean Walsh & ANF Space (`boolean_multiplex_rows()`)**: "
            "On truth tables $f : \\{0,1\\}^3 \\to \\{0,1\\}$ (`mask` $\\in \\{0..255\\}$), `anf_coefficients(mask)` computes the $\\mathbb{F}_2$ Möbius / Reed–Muller transform (`ANF`), splitting into the 4-bit **affine projection** (`popcount(index) <= 1`: $1, x_0, x_1, x_2$) and 4-bit **nonlinear synergy residual** (`popcount(index) > 1`: $x_0 x_1, x_0 x_2, x_1 x_2, x_0 x_1 x_2$), while $W_f(u) = \\sum_{x \\in \\mathbb{F}_2^3} (-1)^{f(x) \\oplus \\langle u, x \\rangle}$ measures parity character correlations; "
            "\n  2. **Grounded Harmonic / Chebyshev Recurrence (`grounded_harmonic_offset`, $|K|=108$)**: "
            "Shifted harmonic sequences $y_n = g + v_n$ where $v_{n+1} + v_{n-1} = 2\\chi v_n$ ($v_n = A\\cos(n\\theta) + B\\sin(n\\theta)$ with $\\chi = \\cos\\theta$); "
            "\n  3. **Cyclic Character / DFT & Multisection Projections**: "
            "$\\hat{f}(k) = \\sum_{x=0}^{m-1} f(x)\\,\\omega_m^{-k x}$ with inverse $\\frac{1}{m}\\sum_{k=0}^{m-1} \\hat{f}(k)\\,\\omega_m^{k x}$."
        ),
        "bound_quotient": (
            "1. **In `boolean_multiplex_rows()` ($|K|=256$)**: `primary_reading` is the 4-tuple of affine ANF coefficients `(anf[0], anf[1], anf[2], anf[4])`. "
            "2. **In `grounded_harmonic_offset` ($|K|=108$)**: `primary_reading` is the ungrounded difference pair $(y(1) - y_0, y(2) - y(1)) = (d_0, d_1)$."
        ),
        "bound_section": (
            "1. **In `boolean_multiplex_rows()`**: Pure affine boolean section (`synergy == (0, 0, 0, 0)`), supported on masks of weight $\\le 1$ ($16$ affine functions of $256$). "
            "2. **In `grounded_harmonic_offset`**: Zero-ground section $g = 0$ ($y_n = v_n$)."
        ),
        "bound_void": (
            "1. **For Affine Boolean Projection (`boolean_multiplex_rows()`)**: "
            "The 4-tuple of nonlinear interaction coefficients `synergy = (anf[3], anf[5], anf[6], anf[7])` ($x_0 x_1, x_0 x_2, x_1 x_2, x_0 x_1 x_2$) in `further_reading` (`(synergy, output_not, dual, weight)`). "
            "Because $2^4 = 16$ synergy combinations correspond to each of the $16$ affine parts, `primary_reading` has a uniform 16-element fiber ($|H(p)| = 16, U(x; J) = 15, M(x) = 255$), which `further_reading` resolves to singletons ($|H(\\Omega)| = 1, U(x; J) = 0$). "
            "2. **For Trigonometric Functions `sin / cos / tan`**: "
            "Quadrant symmetry ($\\cos(-\\theta) = \\cos\\theta$, $\\sin(\\pi - \\theta) = \\sin\\theta$) and period multiples $2\\pi k$ ($k \\in \\mathbb{Z}$). "
            "3. **For Power Spectrum $|\\hat{f}(k)|^2$**: The complex phase $\\arg \\hat{f}(k)$ required for time-domain inversion."
        ),
        "exaptation_from_whole": (
            "1. **Separating Cosine Frequency $\\chi$ From Constant Ground Offset $g$ (`grounded_harmonic_offset`)**: "
            "In $y_n = g + v_n$ with $v_{n+1} + v_{n-1} = 2\\chi v_n$, first differences $d_n = y_{n+1} - y_n = v_{n+1} - v_n$ annihilate $g$, leaving $d_2 + d_0 = 2\\chi d_1$. For $d_1 \\ne 0$, $\\chi = (d_2 + d_0)/(2 d_1)$, after which $y(2) + y_0 - 2\\chi y(1) = 2(1 - \\chi)g$ recovers the offset $g$. "
            "\n  2. **Diagonalizing XOR Convolution via Walsh Characters**: "
            "For every mask $u \\in \\mathbb{F}_2^w$, $\\psi_u(x) = (-1)^{\\mathrm{wt}(u \\mathbin{\\&} x)}$ satisfies $\\psi_u(x \\oplus y) = \\psi_u(x)\\,\\psi_u(y)$, turning XOR convolution into pointwise multiplication."
        ),
        "exaptation_to_siblings": (
            "In `boolean_multiplex_rows()` ($|K|=256$), the nonlinear `synergy` residual `(anf[3], anf[5], anf[6], anf[7])` discarded by the affine projection carries `AND` (`&`, quadratic terms $x_i x_j$) and the Fano cubic term ($x_0 x_1 x_2$)."
        ),
        "selective_null": (
            "1. **Affine ANF Projector**: On $\\mathbb{F}_2^{\\mathbb{F}_2^3} \\cong \\mathbb{F}_2^8$, retaining ANF indices of Hamming weight $\\le 1$ (`0, 1, 2, 4`) is a rank-4 idempotent linear projector $P_{\\text{aff}}$ annihilating the 4-dimensional nonlinear subspace $B_{\\text{syn}} = \\mathrm{span}(x_0 x_1, x_0 x_2, x_1 x_2, x_0 x_1 x_2)$ ($P_{\\text{aff}} B_{\\text{syn}} = 0$). "
            "2. **Zero-Mode DFT Sum (`k = 0`)**: $\\hat{f}(0) = \\sum_{x=0}^{m-1} f(x)$ annihilates all $(m-1)$ oscillatory harmonics $k \\in \\{1, \\dots, m-1\\}$ via $\\sum_{x=0}^{m-1} \\omega_m^{k x} = 0$."
        ),
        "countercorollary_law": (
            "**Boolean Truth-Table Three-Way Complement Group (`output_not`, `input_not`, `dual`)**: "
            "On `boolean_multiplex_rows()` ($|K|=256$), each 8-bit truth table `mask` $\\in \\{0..255\\}$ carries three distinct involutions: "
            "1. **Output complement ($1 \\oplus f$)**: `output_not = 255 ^ mask` (flips `anf[0]` while fixing all 7 higher ANF bits); "
            "2. **Input complement ($f(\\neg x)$)**: `input_not = bit_reverse_8(mask)` (reverses index order `i <-> 7 - i`); "
            "3. **De Morgan Dual ($\\neg f(\\neg x)$)**: `dual = 255 ^ bit_reverse_8(mask)` (fixes the 16 self-dual functions where `output_not == input_not`)."
        ),
        "are_oeis": "Boolean cube & ANF basis dimension $2^n$, total $n$-variable Boolean function count $2^{2^n}$, Walsh–Hadamard transform spectrum $W_f(u)$, Sylvester–Hadamard matrix $H_{2^n} = H_2^{\\otimes n}$",
        "not_oeis": "Nonlinear $n$-variable Boolean functions $2^{2^n} - 2^{n+1}$ (nonzero-synergy complement of the $2^{n+1}$ affine Reed–Muller functions $\\mathrm{RM}(1, n)$)",
    },
    {
        "id": "CONCEPT-LINEAR-ARITHMETIC",
        "filename": "LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md",
        "symbol_display": "`GCD / LCM / ORD / PHI / RAD` & `DET / TR / RANK / PROJ / EIG / LAPLACIAN`",
        "glyphs": ("g", "d", "t", "P"),
        "name": "The Arithmetic-Order (`gcd, lcm, ord, phi, rad`) & Linear-Spectral (`det, tr, rank, dim, proj, eig, Laplacian`) Construct Atlas",
        "short_title": "Arithmetic-Order (gcd, lcm, ord, phi, rad) & Linear-Spectral (det, tr, rank, Laplacian) Atlas",
        "operator_atlas_ids": "linear maps, rank, nullity, matrix multiplication, transpose, inverse, determinant, trace, idempotent projectors, eigenvalues, graph Laplacian, gcd, lcm, multiplicative order, discrete log, $v_p$, Euler totient, Möbius, divisor count/sum, radical, binomial, Hamming weight",
        "primary_scenes": (
            "interaction_constitution:linear_elimination",
            "interaction_constitution:passive_storage_balance",
            "magnetic:cycle_flux_return"),
        "greek_interlocks": "`Phi` & `phi` ($\\varphi(n)$, $|K(\\mathrm{op})|=34$ and $72$), `tau` ($\\tau(n)$, $|K(\\mathrm{op})|=24$), `omega` (`greek_operation_rows('omega')`, $|K(\\mathrm{op})|=24$, returning $(\\omega(n), \\mathrm{prime\\_support}(n))$ from which $\\Omega(n) = \\sum e_i$ is read directly), `rho` ($\\gcd(b,m)$ unit vs. non-unit branches)",
        "latin_counterparts": "`LAT-G` (`gcd`), `LAT-L` (`lcm`, `Laplacian`), `LAT-O` (`ord`), `LAT-R` (`rank`, `rad`), `LAT-D` (`det`), `LAT-T` (`trace`, `transpose`), `LAT-P` & `LAT-Q` (`proj` $P + Q = I$)",
        "bound_carrier": (
            "Covers the core **arithmetic-order and linear-spectral families**: "
            "\n  1. **Arithmetic-Order Functions**: "
            "`gcd(a,b)`, `lcm(a,b)`, multiplicative order `ord_m(a)`, Euler totient `phi(n)` (`greek_operation_rows('Phi')` $|K|=34$ & `'phi'` $|K|=72$), divisor count `tau(n)` ($|K|=24$), prime-support counts `omega(n)` / `Omega(n)` (`greek_operation_rows('omega')`, $|K|=24$, $n \\in \\{1..24\\}$, returning `(len(support), prime_support(n))`), and squarefree radical `rad(n) = \\prod_{p \\mid n} p`; "
            "\n  2. **Linear-Spectral & Graph-Homological Operators**: "
            "`rank(A)` & `nullity(A)` ($\\mathrm{rank}(A) + \\mathrm{nullity}(A) = \\dim V$), `det(A)` ($|\\det T_m| = 2^{m-1}$ in `signed_matrix(m)`), `tr(A)`, complementary projectors $P + Q = I$, eigenpairs $(\\lambda, v)$, and graph Laplacian $L = D - A = B B^T$ with boundary $\\partial_1$ and coboundary $d_0 = \\partial_1^T$ (`cycle_flux_return`, $|K|=27$)."
        ),
        "bound_quotient": (
            "1. **For `(gcd, lcm)`**: $q_{\\gcd}(a, b) = \\gcd(a, b) = \\prod_p p^{\\min(\\nu_p(a), \\nu_p(b))}$ and $q_{\\mathrm{lcm}}(a, b) = \\mathrm{lcm}(a, b) = \\prod_p p^{\\max(\\nu_p(a), \\nu_p(b))}$. "
            "2. **For `(det, tr, rank)`**: Scalar invariants $\\det(A) = \\prod \\lambda_i$, $\\mathrm{tr}(A) = \\sum \\lambda_i$, $\\mathrm{rank}(A) = \\dim(\\mathrm{im}\\,A)$. "
            "3. **For Graph Coboundary / Cycle Flux (`cycle_flux_return`, $|K|=27$)**: Loop circulation sum $f_{12} + f_{23} + f_{31}$ (`primary_reading`)."
        ),
        "bound_section": (
            "1. **For `gcd(a, b) = d`**: Diagonal section $s(d) = (d, d)$ (coprime reduced pair $(a/d, b/d) = (1, 1)$). "
            "2. **For `rad(n)`**: Squarefree inclusion section $r \\mapsto r$ ($\\mathrm{rad}(r) = r \\iff \\mu(r) \\ne 0$). "
            "3. **For `det` & `tr`**: Companion/diagonal matrix section with prescribed characteristic polynomial."
        ),
        "bound_void": (
            "1. **For `gcd(a, b)`**: The coprime reduced pair $(a/d, b/d)$ and Bézout witnesses $(u, v)$ with $u a + v b = d$. "
            "2. **For `rad(n)` and `omega(n)`**: The prime exponent excess vector $(\\nu_p(n) - 1)_{p \\mid n}$ summing to $\\Omega(n) - \\omega(n)$. "
            "3. **For `det(A)` and `tr(A)`**: Similarity gauge $S A S^{-1}$, nilpotent Jordan blocks ($\\mathrm{tr}(N) = \\det(N) = 0$ even when $N \\ne 0$), and eigenbasis. "
            "4. **For `Laplacian` $L = B B^T$ (`cycle_flux_return`, $|K|=27$)**: Constant potential kernel $\\ker(d_0)$ on connected components and cycle space $\\ker(\\partial_1)$."
        ),
        "exaptation_from_whole": (
            "1. **Min/Max Valuation Duality of `gcd` and `lcm`**: "
            "At every prime $p$, $\\min(u, v) + \\max(u, v) = u + v$ and $\\max(u, v) - \\min(u, v) = |u - v|$, yielding: "
            "$$\\gcd(a, b) \\cdot \\mathrm{lcm}(a, b) = a \\cdot b, \\qquad \\frac{\\mathrm{lcm}(a, b)}{\\gcd(a, b)} = \\prod_p p^{|\\nu_p(a) - \\nu_p(b)|}.$$ "
            "\n  2. **Gauss's Totient Partition of `{1..n}` by $\\gcd(k, n)$**: "
            "Every $x \\in \\{1, \\dots, n\\}$ has $g = \\gcd(x, n) \\mid n$, mapping $x \\mapsto x/g \\in (\\mathbb{Z}/(n/g)\\mathbb{Z})^\\times$ of size $\\varphi(n/g)$, so non-units ($\\gcd(x, n) > 1$, cototient $n - \\varphi(n)$) partition exactly into the unit groups of proper divisors $d < n$: $\\sum_{d \\mid n} \\varphi(d) = n$. "
            "\n  3. **$K_6$ Cut–Cycle Hodge Decomposition (`5 + 10 = 15` Edges) & Cycle-Flux Preservation (`cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: "
            "On $K_6$ ($15$ edges), coboundary $D : \\mathbb{R}^6 \\to \\mathbb{R}^{15}$ satisfies $D^* D = 6 I_6 - J_6$, splitting $\\mathbb{R}^{15}$ orthogonally into `5` cut-gradient dimensions ($P_{\\mathrm{cut}} = \\frac{1}{6} D D^*$) and `10` cycle-circulation dimensions ($P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^*$), where **cycle circulation $c \\in \\ker D^*$ is preserved as $f - D\\hat{p} = c$ rather than erased by endpoint potential reconstruction $\\hat{p} = \\frac{1}{6} D^* f$**. In `cycle_flux_return`, `primary_reading` $f_{12} + f_{23} + f_{31}$ measures loop flux while omitting the 2D potential gauge ($|H(p)| \\in [1, 7], U(x; J) \\in [0, 6]$), which `further_reading` $(f_{12}, f_{23})$ resolves to singletons ($|H(\\Omega)| = 1, U(x; J) = 0$). "
            "\n  4. **Universal Block Schur Kernel Isomorphism (`linear_elimination`, $|K|=25$)**: "
            "For any partitioned operator $B = \\begin{smallmatrix} B_{II} & B_{IJ} \\\\ B_{JI} & B_{JJ} \\end{smallmatrix}$ with invertible $B_{JJ}$, the graph lift $u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ isomorphically maps $\\ker(B / B_{JJ}) \\xrightarrow{\\sim} \\ker(B)$, whereas singular $B_{JJ}$ requires the generalized Schur relation ($B_{JI} u_I \\in \\mathrm{im}\\,B_{JJ}$ plus $\\ker B_{JJ} \\cap \\ker B_{IJ}$)."
        ),
        "exaptation_to_siblings": (
            "1. In `greek_operation_rows('omega')` ($|K(\\mathrm{op})|=24$, $n \\in \\{1..24\\}$), `primary_reading` $\\omega(n) = \\mathrm{len}(\\mathrm{support})$ and `further_reading` $\\mathrm{prime\\_support}(n) = ((p_i, e_i))_{p_i \\mid n}$ determine both $\\omega(n)$ and $\\Omega(n) = \\sum e_i$ directly, where $\\Omega(n) - \\omega(n)$ tells `mu(n)` whether $n$ is squarefree ($\\Omega(n) - \\omega(n) == 0 \\iff \\mu(n) \\ne 0$). "
            "2. In `signed_matrix(m)`, $|\\det T_m| = 2^{m-1} \\ne 0$ guarantees exact invertibility over $\\mathbb{Z}[1/2]$."
        ),
        "selective_null": (
            "1. **Rank-Nullity Law**: $\\dim V = \\mathrm{rank}(C) + \\mathrm{nullity}(C)$, annihilating $\\ker(C) = \\mathrm{im}(B)$ of dimension $\\mathrm{nullity}(C)$ and embedding $\\mathrm{im}(C) \\cong V / \\ker(C)$. "
            "2. **Trace & Determinant Nulls**: $\\mathrm{tr}([X, Y]) = 0$ annihilates all commutators, while $\\det(I + \\varepsilon A) = 1 + \\varepsilon\\,\\mathrm{tr}(A) + O(\\varepsilon^2)$ links `det` and `tr` via $\\exp(\\mathrm{tr}(A)) = \\det(\\exp(A))$."
        ),
        "countercorollary_law": (
            "1. **Complementary Projector Involution**: Every idempotent projector $P^2 = P$ has complementary projector $Q = I - P$ satisfying: "
            "$$P + Q = I, \\qquad P Q = Q P = 0, \\qquad (P - Q)^2 = I, \\qquad \\mathrm{rank}(P) + \\mathrm{rank}(Q) = \\dim V = \\mathrm{tr}(P) + \\mathrm{tr}(Q),$$ "
            "so $R = P - Q = 2P - I$ is an involution ($R^2 = I$) with $+1$ eigenspace $\\mathrm{im}\\,P$ and $-1$ eigenspace $\\ker P$. "
            "2. **Totient and Cototient Conservation**: $\\varphi(n) + (n - \\varphi(n)) = n$ and $\\sum_{d \\mid n} \\varphi(d) = n$."
        ),
        "are_oeis": "Greatest common divisor $\\gcd(n, k)$, prefix least common multiple $\\mathrm{lcm}(1, \\dots, n)$, Euler totient $\\varphi(n)$, squarefree radical $\\mathrm{rad}(n) = \\prod_{p \\mid n} p$, distinct and total prime-factor counts $(\\omega(n), \\Omega(n))$",
        "not_oeis": "Euler cototient $n - \\varphi(n)$ counting non-units $\\gcd(k, n) > 1$, prime-exponent multiplicity excess $\\Omega(n) - \\omega(n)$, powerful cofactor $n / \\mathrm{rad}(n)$ annihilated by $\\mathrm{rad}$",
        "bespoke_sections": (
            (
                "K_6 Cut-Cycle Orthogonal Hodge Decomposition (`5 + 10 = 15`) & Universal Block Schur Kernel Isomorphism",
                "\n".join(
                    [
                        "Graph coboundary tomography and block Gaussian elimination satisfy two exact boundary-preservation theorems:",
                        "",
                        "1. **$K_6$ Cut–Cycle Hodge Decomposition (`D^* D = 6 I - J`)**: On the complete graph $K_6$ ($\\lvert V\\rvert = 6$ vertices, $\\lvert E\\rvert = \\binom{6}{2} = 15$ oriented edges), let $D : \\mathbb{R}^6 \\to \\mathbb{R}^{15}$ be the coboundary operator $(D p)_{ij} = p_j - p_i$ ($1 \\le i < j \\le 6$) with divergence adjoint $D^* : \\mathbb{R}^{15} \\to \\mathbb{R}^6$. Then:",
                        "   $$D^* D = 6 I_6 - J_6, \\qquad (D D^*)^2 = 6(D D^*), \\qquad P_{\\mathrm{cut}} = \\frac{1}{6} D D^*, \\qquad P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^*,$$",
                        "   splitting $\\mathbb{R}^{15} = \\mathrm{im}(D) \\oplus \\ker(D^*)$ orthogonally into **`5` cut-gradient dimensions** ($\\mathrm{rank}\\,P_{\\mathrm{cut}} = 6 - 1 = 5$) and **`10` cycle-circulation dimensions** ($\\mathrm{rank}\\,P_{\\mathrm{cyc}} = 15 - 5 = 10 = \\binom{5}{2}$). Reconstructing the zero-sum vertex potential $\\hat{p} = \\frac{1}{6} D^* f$ extracts the exact gradient part $D\\hat{p} = P_{\\mathrm{cut}} f$ while **preserving cycle circulation $c = P_{\\mathrm{cyc}} f \\in \\ker(D^*)$ intact as the residual $f - D\\hat{p} = c$ rather than erasing it**.",
                        "2. **Universal Block Schur Kernel Isomorphism (`u_i -> (u_i, -B_JJ^{-1} B_Ji u_i)`)**: Partitioning any linear system $B u = 0$ onto Retained Boundary $I$ and Eliminated Interior $J$ as $B = \\begin{pmatrix} B_{II} & B_{IJ} \\\\ B_{JI} & B_{JJ} \\end{pmatrix}$:",
                        "   - **Invertible $B_{JJ}$**: Eliminating $u_J = -B_{JJ}^{-1} B_{JI} u_I$ yields the Schur complement $B / B_{JJ} = B_{II} - B_{IJ} B_{JJ}^{-1} B_{JI}$, and the section $u_I \\mapsto (u_I,\\; -B_{JJ}^{-1} B_{JI} u_I)$ is an **exact linear isomorphism** $\\ker(B / B_{JJ}) \\xrightarrow{\\sim} \\ker(B)$ ($\\dim \\ker B = \\dim \\ker(B / B_{JJ})$).",
                        "   - **Scope Guard (Singular $B_{JJ}$)**: When $B_{JJ}$ is **singular** ($\\ker B_{JJ} \\ne \\{0\\}$), $B_{JJ}^{-1}$ does not exist; exact kernel equivalence requires the **generalized Schur compatibility relation** $\\{(u_I, u_J) : B_{JI} u_I \\in \\mathrm{im}(B_{JJ}),\\; B_{JJ} u_J = -B_{JI} u_I,\\; B_{II} u_I + B_{IJ} u_J = 0\\}$, retaining both the range constraint $B_{JI} u_I \\in \\mathrm{im}(B_{JJ})$ and the unpinned interior fiber $\\ker(B_{JJ}) \\cap \\ker(B_{IJ})$.",
                        "",
                        "| Subspace / Elimination Regime | Defining Equation | Exact Rank / Dimension | Retained Fiber or Scope Guard |",
                        "|---|---|---|---|",
                        "| **$K_6$ Cut-Gradient Space** $\\mathrm{im}(D)$ | $P_{\\mathrm{cut}} = \\frac{1}{6} D D^*$, $D^* D = 6 I_6 - J_6$ | `5` ($\\lvert V\\rvert - 1 = 6 - 1$) | Gauge kernel $\\ker(D) = \\mathrm{span}(\\mathbf{1}_6)$ (`dim 1`) |",
                        "| **$K_6$ Cycle-Circulation Space** $\\ker(D^*)$ | $P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^*$, $f - D\\hat{p} = c$ | `10` ($\\binom{6}{2} - 5 = 15 - 5$) | Cycle circulation $c$ is **preserved** as $f - D\\hat{p}$, never erased |",
                        "| **Invertible Schur Elimination** ($\\det B_{JJ} \\ne 0$) | $u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ | $\\dim \\ker(B) = \\dim \\ker(B / B_{JJ})$ | Exact graph isomorphism onto $\\ker(B)$ |",
                        "| **Singular Interior Block** ($\\det B_{JJ} = 0$) | $B_{JI} u_I + B_{JJ} u_J = 0,\\; B_{II} u_I + B_{IJ} u_J = 0$ | Generalized Schur relation | Requires $B_{JI} u_I \\in \\mathrm{im}(B_{JJ})$ and retains $\\ker B_{JJ} \\cap \\ker B_{IJ}$ |",
                    ]
                ),
            ),
            (
                "Petersen `SRG(10, 3, 0, 1)` Spectral Projectors (`1 + 5 + 4 = 10`) & Joint Circulation–Jump Rank",
                "\n".join(
                    [
                        "On the 10-vertex Petersen graph $\\mathrm{SRG}(10, 3, 0, 1)$ (2-element subsets of $\\{1..5\\}$ adjacent when disjoint, $A^2 + A - 2 I_{10} = J_{10}$), the identity matrix $I_{10}$ decomposes into three rational idempotent orthogonal eigenprojectors of ranks **`1 + 5 + 4 = 10`** (eigenvalues $3, 1, -2$):",
                        "",
                        "$$E_0 = \\frac{1}{10} J_{10} \\;(\\mathrm{rank}\\; 1), \\qquad E_1 = \\frac{1}{6}(2 A + 4 I_{10} - J_{10}) \\;(\\mathrm{rank}\\; 5), \\qquad E_2 = \\frac{1}{15}(5 I_{10} - 5 A + J_{10}) \\;(\\mathrm{rank}\\; 4),$$",
                        "",
                        "satisfying $E_0 + E_1 + E_2 = I_{10}$, $E_i E_j = \\delta_{ij} E_i$, and $A = 3 E_0 + E_1 - 2 E_2$. Alongside this spectral resolution, stacking nonunit modular source circulation with phase-jump step indicators across general $(m, b)$ yields constructive joint rank $\\mathrm{rank} = m - m/\\gcd(m, b) + 1$, and positive-definite covariance $C$ obeys the Mahalanobis Pythagorean split $e^T C^{-1} e = d_{\\mathrm{visible}}^2 + d_{\\mathrm{retained}}^2$.",
                    ]
                ),
            ),
            (
                "Dedekind–Kummer `PrimeIdeal` Splitting, Kummer's 1847 Reagent $\\beta$ & Essential Index Divisor $p = 2$",
                "\n".join(
                    [
                        "In a number field $K = \\mathbb{Q}(\\theta)$ of degree $n = \\deg T$ with ring of integers $\\mathbb{Z}_K$ and discriminant index $f_{\\mathrm{ind}}^2 = \\mathrm{disc}(T)/d_K$ ([`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py)), decomposing rational primes $p\\mathbb{Z}_K = \\prod_{i=1}^g \\mathfrak{p}_i^{e_i}$ ($\\sum_{i=1}^g e_i f_i = n$) separates unobstructed monogenic reduction from essential index divisors (`evaluation order`: test $p \\mid f_{\\mathrm{ind}}$ FIRST):",
                        "",
                        "1. **Unobstructed Dedekind–Kummer Splitting ($p \\nmid f_{\\mathrm{ind}}$) & Kummer's Reagent $\\beta_i$**: Factoring $T(x) \\equiv \\prod_{i=1}^g \\bar{\\phi}_i(x)^{e_i} \\pmod p$ gives $\\mathfrak{p}_i = p\\mathbb{Z}_K + \\phi_i(\\theta)\\mathbb{Z}_K$ ($f_i = \\deg \\bar{\\phi}_i$). Setting $\\beta_i(\\theta) \\equiv \\phi_i(\\theta)^{e_i - 1}(T/\\phi_i^{e_i})(\\theta) \\pmod p$ produces Kummer's valuation reagent $\\beta_i \\in \\mathbb{Z}_K \\setminus p\\mathbb{Z}_K$ with $\\beta_i \\mathfrak{p}_i \\subseteq p\\mathbb{Z}_K$ and $v_{\\mathfrak{p}_i}(\\beta_i) = e_i - 1$, so iterating $\\alpha \\leftarrow (\\beta_i \\alpha)/p \\in \\mathbb{Z}_K$ computes exact $\\mathfrak{p}_i$-adic valuations $v_{\\mathfrak{p}_i}(\\alpha)$ (e.g., $p = 7$ totally ramified $e = 6$ in $\\mathbb{Q}(\\zeta_7)$; $p \\in \\{5, 31\\}$ totally split vs. $\\{2,3,7,59,137\\}$ inert in the $\\mathrm{Disc} = 169$ real cubic subfield $x^3 + x^2 - 4x + 1 = 0$ of $\\mathbb{Q}(\\zeta_{13})$).",
                        "2. **Dedekind's 1878 Cubic $x^3 + x^2 - 2x + 8$ at Essential Index Divisor $p = 2$**: Here $\\mathrm{disc}(T) = -2012 = 2^2(-503)$ and $d_K = -503$ with maximal-order basis $\\Omega = (1, \\theta, \\eta = \\frac{\\theta^2 + \\theta}{2})$ satisfying $\\theta^2 = -\\theta + 2\\eta$, $\\theta\\eta = -4 + \\theta$, $\\eta^2 = -2 - 2\\theta + \\eta$. Modulo $2$, $\\mathbb{Z}_K / 2\\mathbb{Z}_K \\cong \\mathbb{F}_2^3$ splits via primitive orthogonal idempotents $(u_1, u_2, u_3) = (\\theta,\\, \\theta + \\eta,\\, 1 + \\eta)$ into **three** prime ideals $2\\mathbb{Z}_K = \\mathfrak{p}_1\\mathfrak{p}_2\\mathfrak{p}_3$ of norm $2$ ($e_i = f_i = 1$). Because $\\mathbb{F}_2[x]$ has only **two** monic linear polynomials ($x$ and $x + 1$), $2 \\mid [\\mathbb{Z}_K : \\mathbb{Z}[\\alpha]]$ for **every** $\\alpha \\in \\mathbb{Z}_K$: no single element can ever generate $\\mathbb{Z}_K$ locally at $2$.",
                        "3. **Cyclotomic Valuation $v_p(\\Phi_n(b))$, Sixth-Power Floor & Division-Free Section Primality**: Exact closed-form $v_p(\\Phi_n(b))$ yields weighted wall incidence $\\sum_{p \\mid (b^N-1)} w(p) = \\sum_{d \\mid N}\\sum_{p \\mid \\Phi_d(b)} w(p) - \\sum_{p \\mid \\gcd(N, b^N-1)} v_p(N)w(p)$ and sharp floor $\\omega(b^6 - 1) \\ge 4$ ($b \\ge 4$), while $v \\ge 2$ is prime iff floor step $\\gamma_m(v, 1) = \\lfloor v/m \\rfloor - \\lfloor(v-1)/m\\rfloor = 0$ for all $2 \\le m < v$ (first firing at $m = \\mathrm{lpf}(v)$).",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**$K_6$ Cut–Cycle Hodge Decomposition (`5 + 10 = 15`) & Block Schur Kernel Isomorphism**: Why does endpoint potential reconstruction $\\hat{p} = \\frac{1}{6} D^* f$ on $K_6$ preserve cycle circulation $c$, and when does $u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ give $\\ker(B / B_{JJ}) \\cong \\ker(B)$?",
                "On $K_6$, $D^* D = 6 I_6 - J_6$ gives orthogonal projectors $P_{\\mathrm{cut}} = \\frac{1}{6} D D^*$ (`rank 5`) and $P_{\\mathrm{cyc}} = I_{15} - \\frac{1}{6} D D^*$ (`rank 10`); for $f = D p + c$ ($D^* c = 0$), $D\\hat{p} = \\frac{1}{6} D D^* f = P_{\\mathrm{cut}} f = D p$, so the residual $f - D\\hat{p} = P_{\\mathrm{cyc}} f = c$ retains the full 10-dimensional cycle circulation untouched. For block operator $B$, $u_I \\mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ is an exact kernel isomorphism whenever $B_{JJ}$ is invertible, whereas singular $B_{JJ}$ requires the generalized Schur relation ($B_{JI} u_I \\in \\mathrm{im}\\,B_{JJ}$ plus $\\ker B_{JJ} \\cap \\ker B_{IJ}$).",
            ),
            (
                "**Petersen `SRG(10, 3, 0, 1)` Orthogonal Eigenprojectors (`1 + 5 + 4 = 10`)**: Verify that $E_0 = \\frac{1}{10}J_{10}$, $E_1 = \\frac{1}{6}(2A + 4I_{10} - J_{10})$, and $E_2 = \\frac{1}{15}(5I_{10} - 5A + J_{10})$ sum to $I_{10}$ and state their ranks.",
                "Summing coefficients gives $(0 + \\frac{4}{6} + \\frac{5}{15})I_{10} + (0 + \\frac{2}{6} - \\frac{5}{15})A + (\\frac{1}{10} - \\frac{1}{6} + \\frac{1}{15})J_{10} = I_{10} + 0\\cdot A + 0\\cdot J_{10} = I_{10}$, with traces $\\mathrm{tr}(E_0) = 1$, $\\mathrm{tr}(E_1) = (0 + 40 - 10)/6 = 5$, and $\\mathrm{tr}(E_2) = (50 - 0 + 10)/15 = 4$ (`1 + 5 + 4 = 10`).",
            ),
            (
                "**Dedekind's 1878 Essential Index Divisor (`p = 2` in $x^3 + x^2 - 2x + 8$)**: Why does $2$ divide $[\\mathbb{Z}_K : \\mathbb{Z}[\\alpha]]$ for every $\\alpha \\in \\mathbb{Z}_K$, and how do Frobenius idempotents split $2\\mathbb{Z}_K$?",
                "On $\\Omega = (1, \\theta, \\eta = (\\theta^2+\\theta)/2)$, modulo $2$ the primitive orthogonal idempotents $(u_1, u_2, u_3) = (\\theta, \\theta+\\eta, 1+\\eta)$ establish $\\mathbb{Z}_K / 2\\mathbb{Z}_K \\cong \\mathbb{F}_2 \\times \\mathbb{F}_2 \\times \\mathbb{F}_2$, splitting $2\\mathbb{Z}_K = \\mathfrak{p}_1\\mathfrak{p}_2\\mathfrak{p}_3$ into `3` distinct prime ideals of residue degree $f_i = 1$. Any monogenic order $\\mathbb{Z}[\\alpha]$ with odd index would force $\\mathbb{F}_2[x]/(\\bar{g}(x)) \\cong \\mathbb{F}_2^3$, impossible because $\\lvert\\mathbb{F}_2\\rvert = 2 < 3$ provides only two monic linear factors $x$ and $x + 1$.",
            ),
        ),
    },
    {
        "id": "CONCEPT-MATHML",
        "filename": "MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md",
        "symbol_display": "`ISO/IEC 40314 (MathML)` (`<mi>/<mn>/<mo>/<mrow>` Alongside `<apply>/<csymbol>`, `<semantics>`, `U+2061..U+2064`)",
        "glyphs": ("M", "<", ">"),
        "name": "ISO/IEC 40314 (MathML) — Presentation Notation (`<mi>/<mn>/<mo>/<mrow>`) Alongside Content Structure (`<apply>/<csymbol>/<ci>/<cn>`), `<semantics>` Intertwiners & Invisible Operators (`U+2061..U+2064`)",
        "short_title": "Presentation & Content Trees, <semantics> Intertwiners & Invisible Operators U+2061..U+2064",
        "operator_atlas_ids": "`ISO/IEC 40314` (`W3C MathML 3.0`), `<csymbol definitionURL=\"...\">`, index vs. value distinction, occurrence vs. state distinction, encoding vs. mathematical role (`Display != Premise`)",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:join_projection_order",
            "magnetic:section_independent_calibration"),
        "greek_interlocks": "`[8,4,4]` 8-seat parity chart across presentation and content, `pi` (`check_pi_dissolution` 4-object `<csymbol>` disambiguation), `Phi` & `phi` (case-sensitive `<mi>` alongside `<csymbol>`)",
        "latin_counterparts": "`CONCEPT-ISO80000-TYPOGRAPHY` (`mathvariant=\"normal\"` vs. `\"italic\"`), `CONCEPT-EQUIPOISE` (`3, 6, 9` delimiters & `____` `<mspace>`), `OP-LT` & `OP-GT` (`< ... >` XML brackets), `LAT-M` (`MathML`)",
        "bound_carrier": (
            "Unites the **five realizations of ISO/IEC 40314 (MathML)** across the relational corpus: "
            "\n  1. **Presentation MathML (`<mi>`, `<mn>`, `<mo>`, `<mrow>`, `<msub>`, `<msup>`, `<mfrac>`, `<mfenced>`) as `primary_reading` (`glyph_multiplex_rows`)**: "
            "Models the 2D visual layout tree of mathematical expressions where distinct semantic objects often project onto the same glyph (`|H(p)| > 1, U(x; J) > 0`); "
            "\n  2. **Content MathML (`<apply>`, `<csymbol definitionURL=\"...\">`, `<ci>`, `<cn type=\"...\" base=\"...\">`, `<bvar>`, `<condition>`, `<interval closure=\"closed-open\">`) as `further_reading` (`symbol_equation_rows`)**: "
            "Encodes explicit operator-application ASTs `<apply><csymbol cd=\"relational\" name=\"...\">...</apply>`, resolving visual homographs (`|H(\\Omega)| = 1, U(x; J) = 0`) by binding each occurrence to its `ALPHABET_ROLE_BY_ID`, operator definition, and `ALPHABET_SCENE_REFS` scene; "
            "\n  3. **`<semantics>` + `<annotation-xml>` Parallel-Markup Intertwiner**: "
            "Couples Presentation `<mrow id=\"p_i\">` and Content `<apply xref=\"p_i\">` on the **exact same source occurrence** $x \\in K$ (`unique_occurrence_by_state = True`), demonstrating that Presentation alone retains unresolved alias fibers $U(x; J) > 0$, while Content alone lacks 2D display structure; "
            "\n  4. **Four Unicode Invisible Operators (`U+2061..U+2064`) & Multi-Character Token Boundaries (`CONSTANT_SLOT_BINDINGS`, `PHYSICAL_CONSTANT_SERIALIZATIONS`)**: "
            "Marks exact positions where Presentation displays zero visible ink while Content carries a mandatory operator node: "
            "`U+2061 FUNCTION APPLICATION` ($f(x)$ vs. product $f \\cdot (x)$), "
            "`U+2062 INVISIBLE TIMES` (product `<mi>m</mi><mo>&#x2062;</mo><mi>e</mi>` vs. multi-character identifier `<mi>me</mi>` = $m_{\\mathrm{e}}$ in `'me': ('LAT-M', 'LAT-E')`, `'NA': ('LAT-N', 'LAT-A')`, `'kB': ('LAT-K', 'LAT-B')`, `'K_cd'`, `'GF'`), "
            "`U+2063 INVISIBLE SEPARATOR` ($a_{i, j}$ vs. $a_{i \\cdot j}$), and "
            "`U+2064 INVISIBLE PLUS` ($2\\tfrac{3}{4} = 2 + 3/4$ vs. $2 \\cdot (3/4)$); "
            "\n  5. **Domain-Guarded Equation Schema & OpenMath Content Dictionaries**: "
            "The core significand column maps to Content MathML `<apply>` trees, reader views map to Presentation MathML, OpenMath `<csymbol cd=\"...\">` links external standards cleanly by ID, and MathML 4 `intent` tracks epistemic status (`MEASURED | DOCUMENTED | DERIVED | HYPOTHESIS | OPEN_PROBLEM`)."
        ),
        "bound_quotient": (
            "1. **Presentation Projection ($q_{\\text{pres}} : K \\twoheadrightarrow \\mathcal{T}_{\\text{pres}}$)**: Maps an expression to its 2D Presentation MathML layout tree (`primary_reading` in `alphabet_encoding_return` ($|K|=117$) and `join_projection_order` ($|K|=5$)). "
            "2. **Content Projection ($q_{\\text{cont}} : K \\twoheadrightarrow \\mathcal{T}_{\\text{cont}}$)**: Maps an expression to its Content MathML `<apply><csymbol>...</apply>` tree (`further_reading`)."
        ),
        "bound_section": (
            "The `<semantics>` parallel-markup section $s_{\\text{sem}}(t_{\\text{pres}}, t_{\\text{cont}})$ with explicit `id`/`xref` node links on $K$, cross-linking every `<mi>`, `<mn>`, and `<mo>` bijectively to its `<ci>`, `<cn base=\"B\">`, or `<csymbol definitionURL=\"...\">`."
        ),
        "bound_void": (
            "**Four Structural Fibers Exposed by ISO/IEC 40314**: "
            "\n  1. **Visual Homograph Fiber (`<mi>` / `<mo>` without `<csymbol>`, $U(x; J) > 0$)**: "
            "In Presentation MathML alone, `<mi>&#x03C0;</mi>` conflates all 4 objects in `CONCEPT-PI`, `<mo>|</mo>` aliases OR/divisibility/comprehension/norm, and `<mo>^</mo>` aliases XOR/exponentiation/wedge until `<csymbol>` fixes the definition. "
            "\n  2. **Multi-Letter Identifier vs. Implicit Multiplication (`<mi>me</mi>` vs. `<mi>m</mi><mo>&#x2062;</mo><mi>e</mi>`)**: "
            "Without `U+2062` and tokenization, `'me'`, `'NA'`, `'kB'`, `'GF'`, `'log'`, `'sin'`, `'gcd'`, `'mod'` collide with character products. "
            "\n  3. **Radix Attribute Fiber (`<mn>10</mn>` vs. `<cn base=\"B\">10</cn>`)**: "
            "Presentation `<mn>10</mn>` leaves radix $B$ unstated (`Display != Premise`), whereas Content `<cn type=\"integer\" base=\"B\">10</cn>` binds $B$ explicitly. "
            "\n  4. **Container Delimiter Attributes (`<mfenced>`)**: "
            "Separator lists `,,,` and bracket pairs are carried as structural container attributes rather than operand children."
        ),
        "exaptation_from_whole": (
            "1. **Why ISO/IEC 40314 `<semantics>` Standardizes Parallel Markup**: "
            "Human 2D visual layout (`primary_reading`) and machine operator evaluation (`further_reading`) have non-isomorphic kernels. In `join_projection_order` ($|K|=5$, $3 \\times 3 = 9$ marginal grid, $|N(\\mathfrak R)| = 4$ forbidden pairs) and `alphabet_encoding_return` ($|K|=117$, $|N(\\mathfrak R)| = 7722$), projecting to visual glyphs before joining (`project_then_join`) creates spurious collisions (`defect != 0`), whereas coupling Presentation and Content on the same source occurrence via `<semantics>` (`join_then_project`) preserves exact consistency ($U(x; J) = 0$). "
            "\n  2. **XML Tag Brackets `<` (`0x3C = 60`), `=` (`0x3D = 61`), and `>` (`0x3E = 62`)**: "
            "Under `0x7F ^ c`, `'<'` (`60`), `'='` (`61`), and `'>'` (`62`) mirror `'C'` (`67`), `'B'` (`66`), and `'A'` (`65`) in exact reverse order (`60 + 67 = 61 + 66 = 62 + 65 = 127`, bit weights `4 + 3 = 5 + 2 = 5 + 2 = 7`)."
        ),
        "exaptation_to_siblings": (
            "Provides the formal XML/AST schema for `CONCEPT-ISO80000-TYPOGRAPHY` (`mathvariant=\"normal\" | \"italic\" | \"bold\" | \"double-struck\"`), `CONCEPT-EQUIPOISE` (`<mfenced>` and `<mspace>` for `____`), `OP-DOT` (`<mn>` decimal point vs. `U+2062`), `OP-SEMICOLON` (`separators=\";\"`), and `OP-UNDERSCORE-SCRIPT` (`<msub>/<msup>/<msubsup>`)."
        ),
        "selective_null": (
            "1. **Presentation Rendering Functor ($P_{\\text{pres}} : \\langle \\text{pres}, \\text{cont} \\rangle \\mapsto \\text{pres}$)**: Drops `definitionURL`, `<cn base=\"B\">`, invisible operators `U+2061..U+2064`, and `<condition>` domains. "
            "2. **Content Evaluation Functor ($P_{\\text{cont}} : \\langle \\text{pres}, \\text{cont} \\rangle \\mapsto \\text{cont}$)**: Drops visual spacing `<mspace>`, font size, line-breaking, and `<mfenced>` once the `<apply>` AST is fixed."
        ),
        "countercorollary_law": (
            "Across `<semantics>`, Presentation `primary_reading` and Content `further_reading` satisfy normalized exclusion conservation $U(x; J)/M(x) + E(x; J)/M(x) = 1$ and excluded marginal pair count $N(\\mathfrak R) = (I_{\\text{pres}} \\times I_{\\text{cont}}) \\setminus A(\\mathfrak R)$ (`|N(R)| = 7722` in `alphabet_encoding_return`, `4` in `join_projection_order`), while XML tag brackets `< = >` (`60, 61, 62`) complement `C B A` (`67, 66, 65`) under `0x7F ^ c`."
        ),
        "are_oeis": "Catalan numbers $C_n = \\frac{1}{n+1}\\binom{2n}{n}$ counting binary `<apply>` / `<mrow>` AST trees, little Schröder numbers counting $n$-ary MathML `<mrow>` trees",
        "not_oeis": "Ordered Bell (Fubini) numbers counting unbracketed token orderings prior to `<mrow>` / `<apply>` tree grouping",
        "bespoke_sections": (
            (
                "Concrete Domain Witnesses (`w6 = 3`, `w1 = 1` & `w1..w6`) in Parallel `<semantics>` Markup",
                "\n".join(
                    [
                        "Across the six PRCT domain-hypothesis falsification witnesses `w1..w6 = (1, 0, 2, 1, 10, 3)`, ISO/IEC 40314 `<semantics>` resolves visual homographs and disjunctive route ambiguity directly on the shared expression occurrence:",
                        "",
                        "| Witness | Value | Presentation-Only Markup (`Obs 1` Ambiguity) | Content `<semantics>` Resolution (`Obs 1` $\\cap$ `Obs 2`) |",
                        "|---|---:|---|---|",
                        "| **`w6` (Route Disjunction)** | `3` | $(P \\lor Q_0) \\Rightarrow R$ admits `3` satisfying truth pairs `(1,1), (1,0), (0,1)` ($U = 2$ route aliases when only $R=1$ is shown) | Parallel `<semantics>` binds `<mrow id=\"p\">` and `<apply xref=\"p\">` simultaneously ($H_{\\mathrm{pres}} \\cap H_{\\mathrm{cont}}$, reducing $U \\to 0$) |",
                        "| **`w1` (Superscript / Scale)** | `1` | `<msup><mi>T</mi><mn>2</mn></msup>` merges square $T \\cdot T$ with contravariant index $T^2$ (`1` alias; $\\mathrm{cov}(2s,s) - \\mathrm{cov}(s,s) = 1$) | `<apply><power/>` vs. `<apply><selector/>` pins the exact operator node |",
                        "| **`w2` (Sign / Radix)** | `0` | `<mn>10</mn>` omits radix $B$, and $x^2$ merges $\\{-1, +1\\}$ ($1^2 - (-1)^2 = 0$) | `<cn type=\"integer\" base=\"B\">10</cn>` and `<condition>` bind radix and branch |",
                        "| **`w3..w5` (Stage, Kernel, Metric)** | `(2, 1, 10)` | Unstructured `<mrow>` hides stage basepoint ($2LN=2$), invisible operators (`U+2061..U+2064`), and domain constraints | `<apply>` composition DAG, explicit `<mo>&#x2062;</mo>`, and `<condition>` domain guards |",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**MathML `<semantics>` & Witnesses `w6 = 3`, `w1 = 1`**: Why does Presentation MathML `<msup><mi>T</mi><mn>2</mn></msup>` require Content MathML `<semantics>`, and what does witness `w6 = 3` measure?",
                "Presentation `<msup><mi>T</mi><mn>2</mn></msup>` specifies only visual superscript placement, leaving `w1 = 1` semantic alias between power $T \\cdot T$ and contravariant tensor component $T^2$. Witness `w6 = 3` counts the `3` satisfying route pairs `(1,1), (1,0), (0,1)` of $(P \\lor Q_0) \\Rightarrow R$; `<semantics>` eliminates route disjunction by intersecting Presentation and Content on the same source node (`U = 0`).",
            ),
        ),
    },
    {
        "id": "CONCEPT-ISO80000-TYPOGRAPHY",
        "filename": "ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md",
        "symbol_display": "`ISO 80000-2` (Upright Constants/Units $\\mathrm{e}, \\mathrm{\\pi}, \\mathrm{i}, \\mathrm{d}x, \\mathrm{Hz..GeV}$ vs. Italic Variables $x, E, c, h$ & Bold Tensors)",
        "glyphs": ("d", "e", "π", "i"),
        "name": "ISO 80000-2 — Mathematical Signs, Symbols & Typographic Posture Law (Upright Roman Constants, Differential $\\mathrm{d}$, Operators & SI Units vs. Italic Variables, Bold Tensors & $0 \\in \\mathbb{N}$)",
        "short_title": "Upright Constants, Differential d, Operators & SI Units vs. Italic Variables",
        "operator_atlas_ids": "`ISO 80000-2` (`Quantities and units — Part 2: Mathematics`), `ISO 80000-1` (`SI units`), differential `dx` vs. difference `Delta x` vs. partial, encoding vs. mathematical role, `methodologies/alphabet_return_registry.json` (`LAT-D`, `LAT-C`)",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:dependent_constants",
            "interaction_constitution:cosmological_units"),
        "greek_interlocks": "`pi` (upright constant $\\mathrm{\\pi}$ vs. italic projection/prime-count $\\pi$), `Delta` (upright increment $\\Delta x$ vs. Laplacian), `mu` (SI prefix $\\mathrm{\\mu}$ / $\\mu_0$ vs. Möbius $\\mu(n)$), `Omega` (Ohm $\\mathrm{\\Omega}$ vs. $\\Omega(n)$)",
        "latin_counterparts": "`LAT-D` (upright differential $\\mathrm{d}x$ vs. italic divisor $d$), `LAT-E` (upright Euler $\\mathrm{e} = \\exp(1)$ vs. italic charge $e$ and $E$), `LAT-I` (upright $\\mathrm{i}^2 = -1$ vs. italic index $i$ and current $I$), `LAT-C`, `LAT-A`, `LAT-S`, `LAT-M`, `LAT-N`, `LAT-K`, `LAT-F`, `LAT-W`, `LAT-J`, `LAT-V`",
        "bound_carrier": (
            "Unites the **five realizations of ISO 80000-2** across `methodologies/alphabet_return_registry.json` and the checked scenes: "
            "\n  1. **ISO 80000-2 Typographic Posture Law (Upright Roman Fixed Meaning vs. Italic Variable/Quantity)**: "
            "Fixed mathematical constants, defined operators, and SI measurement units take **upright roman type (`mathvariant=\"normal\"`)**, whereas algebraic variables, running indices, unspecified functions, and physical quantities take ***italic* type (`mathvariant=\"italic\"`)**: "
            "\n     - **Upright Constants**: $\\mathrm{e} = 2.71828\\dots$, $\\mathrm{\\pi} = 3.14159\\dots$, $\\mathrm{i}^2 = -1$; "
            "\n     - **Upright Differential & Named Operators**: $\\mathrm{d}x$, finite difference $\\Delta x$, and $\\sin, \\cos, \\tan, \\ln, \\lg, \\lb, \\exp, \\det, \\mathrm{tr}, \\mathrm{rank}, \\mathrm{diag}, \\gcd, \\mathrm{lcm}, \\mathrm{ord}, \\mathrm{rad}, \\bmod, \\mathrm{Re}, \\mathrm{Im}$; "
            "\n     - **Italic Variables & Quantities**: $x, y, z, t, m, n, k, s, h, d, q, r$, and $E, m_{\\mathrm{e}}, e, c, h, k_{\\mathrm{B}}, G, G_{\\mathrm{F}}$; "
            "\n  2. **Disambiguation of the 13 `PHYSICAL_CONSTANT_SERIALIZATIONS` Unit Strings**: "
            "Separates upright SI unit symbols (`'Hz'`, `'m s^-1'`, `'J s'`, `'C'`, `'J K^-1'`, `'mol^-1'`, `'lm W^-1'`, `'m^3 kg^-1 s^-2'`, `'(dimensionless)'`, `'m^-1'`, `'N A^-2'`, `'F m^-1'`, `'GeV^-2'`) from italic quantity/role letters: "
            "`C` (Coulomb) vs. $C$ (capacitance) and $c$ (speed of light); "
            "`A` (Ampere) vs. $A$ (vector potential); `s` (second) vs. $s$ (slice parameter); `m` (meter) vs. $m$ (modulus/mass); `N` (Newton) vs. $N$ (Avogadro $N_{\\mathrm{A}}$); `K` (Kelvin) vs. $K$ (carrier / $K_{\\mathrm{cd}}$); `F` (Farad) vs. $F$ (Faraday / $G_{\\mathrm{F}}$); `W` (Watt) vs. $W$ (reptend / work); `J` (Joule) vs. $J$ (current density / reading subset); "
            "\n  3. **Upright Descriptive Subscripts vs. Italic Index Subscripts (`CONSTANT_SLOT_BINDINGS`)**: "
            "Separates upright descriptive labels ($k_{\\mathrm{B}}, N_{\\mathrm{A}}, K_{\\mathrm{cd}}, G_{\\mathrm{F}}, \\Delta\\nu_{\\mathrm{Cs}}, m_{\\mathrm{e}}, m_{\\mathrm{p}}, H_{\\mathrm{full}}$) from italic index subscripts ($x_i, y(h), c_j, \\nu_k$); "
            "\n  4. **Bold Vectors/Tensors ($\\mathbf{E}, \\mathbf{B}, \\mathbf{J}, \\mathbf{A}, \\mathbf{G}, \\mathbf{T}_m$) vs. Italic Scalars ($E, B, J, A$)**: "
            "Separates 3-vector fields (`maxwell_flux_bound` $|K|=81$) and matrices (`signed_matrix(m)` $\\mathbf{T}_m$) from scalar magnitudes; "
            "\n  5. **ISO 80000-2 Clause 6 Number Sets ($0 \\in \\mathbb{N}$, $[0, m)$) & Static Posture Gate**: "
            "Defines $\\mathbb{N} = \\{0, 1, 2, 3, \\dots\\}$ (including `0`, matching `DIGIT-0` $h=0, \\nu(i) \\ge 0$) and $\\mathbb{N}^* = \\mathbb{Z}_{>0} = \\{1, 2, 3, \\dots\\}$, standardizes half-open intervals $[0, m) = [0..m[$ for canonical residues $0 \\le r < m$, and marks invariant definitions in upright Roman vs. ranging variables in italic."
        ),
        "bound_quotient": (
            "1. **Plain-ASCII / Font-Stripped Quotient ($q_{\\text{ascii}}$)**: Projects a styled token `(glyph, posture, weight, role, unit_vs_quantity)` onto its unstyled ASCII/Unicode character (`'d'`, `'e'`, `'C'`, `'A'`, `'s'`, `'m'`, `'N'`, `'K'`, `'F'`, `'W'`, `'J'`). "
            "2. **Dimensionless Value Quotient (`dependent_constants`, $|K|=16$)**: Projects physical constant tuples `(h, e, c, eps0, mu0, alpha)` onto dimensionless coupling invariants while `further_reading` retains unit gauges."
        ),
        "bound_section": (
            "The ISO 80000-2 canonical typographic section $s_{\\text{ISO80000}}$ preserving posture (`normal` vs. `italic` vs. `bold` vs. `double-struck`) and explicit `(role_id, scene_ref, unit_s)` bindings in `methodologies/alphabet_return_registry.json` and `PHYSICAL_CONSTANT_SERIALIZATIONS`."
        ),
        "bound_void": (
            "When expressions are serialized to unstyled plain text ($q_{\\text{ascii}}$), the discarded posture bit creates alias fibers: "
            "\n  - `'d'` conflates differential $\\mathrm{d}$ with divisor/step $d$; "
            "\n  - `'e'` conflates $\\mathrm{e} = \\exp(1)$, scientific-notation marker `'e'`, elementary charge $e$, and occurrence $e \\in K$; "
            "\n  - `'i'` conflates imaginary unit $\\mathrm{i}$ with running index $i$; "
            "\n  - `'C', 'A', 's', 'm', 'N', 'K', 'F', 'W', 'J'` conflate SI units with physical quantities unless `numeral`, `unit`, and `bindings` are separated explicitly."
        ),
        "exaptation_from_whole": (
            "1. **Explicit Tuple Typing in ASCII Code**: "
            "Because plain source files map roman $\\mathrm{d}$ and italic $d$ to the same ASCII code `0x64 = 100`, structured tuples `(name, numeral, unit, is_exact, uncertainty, role_bindings)` and `(role_id, ('Latin', form, family), ('discrete-codepoint', cp))` preserve exact ISO 80000-2 posture and unit/quantity typing. "
            "\n  2. **$0 \\in \\mathbb{N}$ vs. $\\mathbb{N}^* = \\mathbb{Z}_{>0}$ and Weak/Positive Compositions**: "
            "Weak $k$-part compositions $\\nu(i) \\in \\mathbb{N}$ ($\\binom{N+k-1}{k-1}$) biject via $\\alpha_i = \\nu(i) + 1$ onto positive $k$-part compositions $\\alpha_i \\in \\mathbb{N}^*$ of $N + k$, while $[0, m)$ realizes the residue window."
        ),
        "exaptation_to_siblings": (
            "Maintains typographic and dimensional hygiene across `LAT-A..LAT-Z`, `GR-01..GR-24`, `VAR-*`, `CONCEPT-MATHML` (`mathvariant` attributes), `CONCEPT-PI` (upright $\\mathrm{\\pi}$ vs. italic $O(S; -), \\pi(x)$), and `CONCEPT-EXP-ZETA-MU` (upright $\\mathrm{e}$ vs. italic $e$)."
        ),
        "selective_null": (
            "1. **Dimensional Homogeneity Annihilator (`dependent_constants`, $|K|=16$)**: Valid physical relations $F(q_1, \\dots, q_n) = 0$ lie in the kernel of the SI exponent matrix $D_{\\text{SI}}$ (`[s, m, kg, A, K, mol, cd]`), annihilating dimensionally inconsistent products via Buckingham $\\Pi$-theorem ($D_{\\text{SI}} w = 0$). "
            "2. **Font-Stripping Projection**: Mapping `mathvariant` $\\to$ `plain` drops posture while keeping base codepoints."
        ),
        "countercorollary_law": (
            "In 7-bit ASCII, `'d'` (`100 = 0x64`), `'e'` (`101 = 0x65`), `'i'` (`105 = 0x69`), and `'C'` (`67 = 0x43`) have exact 7-bit complements `0x7F ^ 100 = 27` (`ESC`), `0x7F ^ 101 = 26` (`SUB`), `0x7F ^ 105 = 22` (`SYN`), and **`0x7F ^ 'C' (67) = '<' (60)`**, while case bit `0x20` separates lowercase quantity/unit symbols from uppercase."
        ),
        "are_oeis": "Non-negative integers $\\mathbb{N} = \\{0, 1, 2, \\dots\\}$ (ISO 80000-2 Clause 6), positive integers $\\mathbb{N}^* = \\mathbb{Z}_{>0} = \\{1, 2, 3, \\dots\\}$, upright constants $\\mathrm{\\pi} = 3.14159\\dots$ and $\\mathrm{e} = 2.71828\\dots$",
        "not_oeis": "Dimensionless binomial coefficients $\\binom{n}{k}$ where all 7 SI base-unit exponents `[s, m, kg, A, K, mol, cd]` vanish",
        "bespoke_sections": (
            (
                "Concrete Domain Witnesses (`w1 = 1`, `w2 = 0` & `w1..w6`) for Scale Covariance & Posture/Sign Disambiguation",
                "\n".join(
                    [
                        "Within the six-witness PRCT vector `w1..w6 = (1, 0, 2, 1, 10, 3)`, ISO 80000-2 directly specifies unit-scale covariance (`w1 = 1`) and posture/sign branch separation (`w2 = 0`):",
                        "",
                        "| Witness | Value | Unstyled / Unguarded Failure Mode | ISO 80000-2 & SI Dimensional Resolution |",
                        "|---|---:|---|---|",
                        "| **`w1` (Scale Covariance)** | `1` | Rescaling unit $s \\mapsto 2s$ shifts $\\mathrm{cov}(2s, s) = 2 \\ne \\mathrm{cov}(s, s) = 1$ (excess `2 - 1 = 1`) | Explicit upright SI unit vector `[s, m, kg, A, K, mol, cd]` (`D_SI w = 0`) tracks every scale factor |",
                        "| **`w2` (Posture & Sign Collision)** | `0` | Plain ASCII `'d' - 'd' = 0` merges upright $\\mathrm{d}x$ with italic $d \\cdot x$, and $x^2$ merges $\\pm 1$ ($1^2 - (-1)^2 = 0$) | Upright `mathvariant=\"normal\"` ($\\mathrm{d}, \\mathrm{e}, \\mathrm{i}, \\mathrm{C}$) separates operators/constants/units from italic variables ($d, e, i, C$) and signed branches |",
                        "| **`w3` (Affine Offset Shift)** | `2` | Stripping ground offset (Celsius vs. Kelvin or $(L+N)^2 - L^2 - N^2 = 2LN = 2$) corrupts ratios | ISO 80000-1 separates absolute thermodynamic `K` from affine offset scales |",
                        "| **`w4..w6` (Vector, Metric, Binding)** | `(1, 10, 3)` | Scalar $E$ conflated with bold $\\mathbf{E}$ (`w4=1` hidden axis), unguarded bounds (`w5=10`), and homographs (`w6=3`) | Bold tensors $\\mathbf{E}, \\mathbf{B}$, half-open intervals $[0, m)$, and `PHYSICAL_CONSTANT_SERIALIZATIONS` bindings |",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**ISO 80000-2 Witnesses `w1 = 1` & `w2 = 0`**: How do `w1 = 1` and `w2 = 0` illustrate why plain unstyled numerals and letters fail without ISO 80000-2 posture and SI unit tags?",
                "`w1 = 1` records the scale-covariance shift $\\mathrm{cov}(2s, s) - \\mathrm{cov}(s, s) = 2 - 1 = 1$ when unit scaling is omitted, while `w2 = 0` records zero ASCII/square separation ($1^2 - (-1)^2 = 0$ and `'d' - 'd' = 0`) when sign or roman-versus-italic posture is stripped, merging differential $\\mathrm{d}x$ and Euler's $\\mathrm{e}$ with product $d x$ and charge $e$.",
            ),
        ),
    },
    {
        "id": "CONCEPT-X3D-SCENE",
        "filename": "X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md",
        "symbol_display": "`ISO/IEC 19775 (X3D)` (`Transform` DAG, `DEF/USE` Instancing, `Viewpoint`, `SpotLight` Umbra/Penumbra/Shadow, `ROUTE`)",
        "glyphs": ("X", "3", "D", "S"),
        "name": "ISO/IEC 19775 (X3D) — 3D Scene Graphs, `DEF/USE` Occurrence Instancing (`occurrence != state`), `Viewpoint` Projection, `SpotLight` Umbra/Penumbra/Shadow & `ROUTE` Dynamics",
        "short_title": "3D Scene Graphs, DEF/USE Instancing, Viewpoint Frustum & SpotLight Cones",
        "operator_atlas_ids": "`ISO/IEC 19775` (`X3D Architecture`), `Viewpoint` quotient projection, `Transform` matrix multiplication & inverse, 3D rotation, `DEF/USE` occurrence vs. state distinction",
        "primary_scenes": (
            "interaction_constitution:quantum_context_return",
            "interaction_constitution:maxwell_flux_bound",
            "interaction_constitution:join_projection_order"),
        "greek_interlocks": "8-vertex binary cube `{0,1}^3`, `theta` & `omega` (angular aperture & rotation frequency), `chi` (chirality), `Phi` & `Psi` (flux & spinodal potential)",
        "latin_counterparts": "`CONCEPT-SCENE`, `CONCEPT-EQUIPOISE` (Umbra/Penumbra/Shadow conservation $\\Delta E(x; J) = -\\Delta U(x; J)$), `LAT-X` (`X3D` / cross product $E \\times B$), `DIGIT-3` (`3` in `3D`), `LAT-D` (`3D` / `DEF`), `LAT-V` (`Viewpoint`)",
        "bound_carrier": (
            "Unites the **five realizations of ISO/IEC 19775 (X3D)** across the relational scenes: "
            "\n  1. **X3D Scene Graph (`<Scene>`, `<Transform>`, `<Group>`, `<Shape>`) as Non-Commutative DAG (`join_projection_order` $|K|=5$, `nonlinear_feedforward_composes` $|K|=30$)**: "
            "Each node's local coordinates map to world coordinates by ordered $4 \\times 4$ `Transform` products $M_{\\text{world}} = T_1 T_2 \\cdots T_k$. Since 3D transforms do not commute with projection, changing traversal order changes rendered output; "
            "\n  2. **`DEF / USE` Node Instancing (`unique_occurrence_by_state`, `occurrence != state`)**: "
            "A node defined via `DEF=\"Node_A\"` instantiated via `USE=\"Node_A\"` under distinct `<Transform>` paths shares the same intrinsic state while occupying **distinct occurrence paths**; "
            "\n  3. **`<Viewpoint>` 3D-to-2D Frustum Projection (`quantum_context_return` $|K|=7$, `quantum_channel_admission` $|K|=21$)**: "
            "Projects 3D coordinates $(x, y, z)$ (or Bloch vectors $r = (r_x, r_y, r_z)$ with $|r|^2 \\le 1$) onto a 2D image plane (`primary_reading`), leaving depth / transverse phase in `further_reading` ($|H(p)| \\in [1, 5], U(x; J) \\in [0, 4]$ in `quantum_context_return`; $|H(p)| \\in [1, 9], U(x; J) \\in [0, 8]$ in `quantum_channel_admission`); "
            "\n  4. **X3D `<SpotLight beamWidth cutOffAngle>` (`Umbra`, `Penumbra`, `Exterior Shadow`) & `K_cd = 683 lm W^-1`**: "
            "A `<SpotLight>` defines two concentric cones: inner `beamWidth` (full illumination, consistency core $H(\\Omega; x)$), annular `beamWidth < angle < cutOffAngle` (penumbra, unresolved alias shell $H(x; J) \\cap !H(x; \\Omega)$ of size $U(x; J)$), and exterior `angle >= cutOffAngle` (shadow, excluded exterior $!H(x; J)$ of size $E(x; J)$), conserving $U(x; J) + E(x; J) = M(x)$ and $\\Delta E(x; J) = -\\Delta U(x; J)$ as aperture narrows (`J -> J union {j}`), anchored photometrically via `K_cd = 683 lm W^-1` and `15*sigma*h^3*c^2 = 2*pi^5*k^4`; "
            "\n  5. **`<ROUTE>`, `<Profile>`, and `<ProtoDeclare>` Schemas**: "
            "`<Transform>` inheritance mirrors scene-level domain inheritance, `<ROUTE>` mirrors typed derivation links, `<Profile>` (`Core`, `Interchange`, `Interactive`, `Full`) mirrors sub-family restrictions $J \\subseteq \\Omega$, and `<ProtoDeclare>` mirrors parameterized `mod`-family template instantiation."
        ),
        "bound_quotient": (
            "1. **`Viewpoint` / Context Projection ($q_{\\text{view}} : K \\twoheadrightarrow I(p)$)**: Projects a 3D state or Bloch vector (`quantum_context_return` $|K|=7$, `maxwell_flux_bound` $|K|=81$) onto its 2D viewpoint / single measurement reading `primary_reading`. "
            "2. **Illumination Zone Partition**: Maps each state $y \\in K$ relative to $x$ under aperture $J$ to `Core` ($H(\\Omega; x)$), `Penumbra` (unresolved alias count $U(x; J)$), or `Shadow` (excluded count $E(x; J)$)."
        ),
        "bound_section": (
            "The unoccluded frontoparallel reference `<Viewpoint>` and matched-cone illumination section (`beamWidth == cutOffAngle`, $J = J_{\\text{avail}}$), where the penumbral annulus vanishes ($U(x; J) = 0$) and every state lies in $H(\\Omega; x)$ or $!H(x; J)$."
        ),
        "bound_void": (
            "1. **For a Single `<Viewpoint>` (`quantum_context_return` $|K|=7$, `quantum_channel_admission` $|K|=21$)**: "
            "The occluded depth / complementary non-commuting coordinate (`further_reading`), holding $U(x; J) \\in [0, 4]$ in `quantum_context_return` and $U(x; J) \\in [0, 8]$ in `quantum_channel_admission`. "
            "\n  2. **For Longitudinal Scalar Intensity (`maxwell_flux_bound`, $|K|=81$)**: "
            "Knowing only $E \\cdot J$ and $E^2 + B^2$ (`primary_reading`, $|H(p)| \\in [1, 32], U(x; J) \\in [0, 20]$) leaves the 3D Poynting vector $S = E \\times B$ (`further_reading`) unresolved. "
            "\n  3. **For Flattened World Coordinates**: Dropping `DEF/USE` path loses which `<Transform>` instance generated coincident points (`occurrence != state`)."
        ),
        "exaptation_from_whole": (
            "1. **Penumbral Precipitation Under Extended Aperture (`<SpotLight>`)**: "
            "An incomplete reading subset $J \\subsetneq J_{\\text{avail}}$ produces an angular gap between full consistency (`beamWidth` $= H(\\Omega; x)$) and partial compatibility (`cutOffAngle` $= H(x; J)$). Adjoining a reading precipitates unstable penumbral states into the excluded exterior ($\\Delta E(x; J) = -\\Delta U(x; J)$) until $U(x; J) = 0$. "
            "\n  2. **3D Cube `{0,1}^3` (`8` Vertices) & Punctured `[7,4,3]` Fano Frustum (`7` Rays)**: "
            "Removing the origin `(0,0,0)` (viewpoint eye) from the binary 3-cube $\\{0,1\\}^3$ maps the `7` nonzero rays $(x_1, x_2, x_3) \\in \\mathbb{F}_2^3 \\setminus \\{0\\}$ onto the 7 points of the Fano plane $\\mathrm{PG}(2, 2)$."
        ),
        "exaptation_to_siblings": (
            "Links `CONCEPT-SCENE` and `CONCEPT-EQUIPOISE` to 3D radiative transfer (`maxwell_flux_bound` $E \\times B$), quantum tomography (`quantum_context_return`, `quantum_state_relation`), `K_cd = 683 lm W^-1`, and `CONCEPT-STEP-BREP` (which provides the exact solid B-Rep boundary tessellated for X3D rendering)."
        ),
        "selective_null": (
            "1. **Frustum Projection ($P_{\\text{view}}$)**: Annihilates line-of-sight depth ($z$-displacement) and back-face culled normals ($n \\cdot v < 0$). "
            "2. **Radiative Gauge (`maxwell_flux_bound`)**: Perturbations preserving $(E \\cdot J, E^2 + B^2)$ vanish in `primary_reading` and are separated by `further_reading` $(E \\times B, E, B)$."
        ),
        "countercorollary_law": (
            "In 7-bit ASCII, `'X' = 0x58 = 88`, `'3' = 0x33 = 51`, and `'D' = 0x44 = 68` flip under `0x7F ^ c` onto `0x27` (`\"'\"` tangent marker), **`'L'` (`76`, Light / Lattice / Length)**, and **`';'` (`59`, `OP-SEMICOLON` stratum seam)**. "
            "Across every scene $K$, $|H(\\Omega)| + U(x; J) + E(x; J) = |K|$ and $U(x; J)/M(x) + E(x; J)/M(x) = 1$."
        ),
        "are_oeis": "Binary cube vertex count $2^3 = 8$ ($\\{0,1\\}^3$), projective ray count $2^3 - 1 = 7$ of the punctured Fano frustum, centered octahedral / tetrahedral 3D lattice shell counts",
        "not_oeis": "Planar arrangement region counts $\\binom{n}{2} + 1$ after projecting 3D arrangements onto 2D and losing depth $z$",
        "bespoke_sections": (
            (
                "Concrete Domain Witnesses (`w3 = 2`, `w4 = 1`, `w5 = 10` & `w1..w6`) in X3D `Transform`, `Viewpoint` & `SpotLight`",
                "\n".join(
                    [
                        "In ISO/IEC 19775 (X3D), the PRCT witness vector `w1..w6 = (1, 0, 2, 1, 10, 3)` measures exact 3D-to-2D frustum kernels, nonlinear transform shading defects, and spotlight cone partitions:",
                        "",
                        "| Witness | Value | X3D Scene-Graph / Rendering Mechanism | Exact Mathematical Identity |",
                        "|---|---:|---|---|",
                        "| **`w3` (Transport Defect)** | `2` | Non-commuting `<Transform>` + quadratic attenuation/intensity step at $L=1, N=1$ | $(L + N)^2 - L^2 - N^2 = 2 L N = 2$ (`4 != 2` when basepoint $L$ is dropped) |",
                        "| **`w4` (Hidden Depth Kernel)** | `1` | Planar `<Shape>` $a \\mapsto (a_1, a_2, 0)$ is injective, yet adjoint `<Viewpoint>` $(x,y,z) \\mapsto (x,y)$ collapses $z$ | $\\dim \\ker(P_{\\mathrm{view}}) = \\dim \\mathrm{span}\\{(0,0,1)\\} = 1$ (occluded depth ray) |",
                        "| **`w5` (Mesh Metric Guard)** | `10` | IndexedFaceSet loop closes combinatorially yet violates Euclidean triangle inequality on `(1, 1, 12)` | Metric excess $12 - (1 + 1) = 10 > 0$ (degenerates 3D surface normals) |",
                        "| **`w1, w2, w6` (Scale, Sign, `DEF/USE`)** | `(1, 0, 3)` | Non-uniform `<Transform scale>` (`w1=1`), backface sign $n \\cdot v$ (`w2=0`), and `DEF/USE` multi-path instancing (`w6=3`) | `<SpotLight>` conserves `Umbra + Penumbra + Shadow` = $\\lvert H(\\Omega)\\rvert + U + E = \\lvert K\\rvert$ |",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**X3D `<Viewpoint>` & `<Transform>` Witnesses `w4 = 1` and `w3 = 2`**: Why does `w4 = 1` arise in 3D-to-2D `<Viewpoint>` projection, and what does `w3 = 2` measure along a two-stage scene pipeline?",
                "Although embedding a 2D polygon `(a_1, a_2) -> (a_1, a_2, 0)` into 3D is injective, the adjoint `<Viewpoint>` projection `(x, y, z) -> (x, y)` annihilates the `1`-dimensional line-of-sight depth subspace `span{(0, 0, 1)}` (`w4 = 1`). Along a quadratic stage `F(u) = u^2` at `L = 1, N = 1`, `(L + N)^2 - L^2 = 3` differs from `N^2 = 1` by the bilinear basepoint coupling `2 L N = 2` (`w3 = 2`).",
            ),
        ),
    },
    {
        "id": "CONCEPT-STEP-BREP",
        "filename": "STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md",
        "symbol_display": "`ISO 10303 (STEP)` (`B-Rep` $\\partial^2 = 0$, $\\chi = V - E + F$, `A | B | C` Datum Reference Frame)",
        "glyphs": ("S", "T", "E", "P"),
        "name": "ISO 10303 (STEP) — Boundary Representation (`B-Rep`), Topological Incidence (`oriented_edge`, `edge_loop`, `closed_shell`) vs. Metric Geometry, $\\partial_1 \\circ \\partial_2 = 0$ & `A | B | C` Datum Closure",
        "short_title": "Boundary Representation (B-Rep), Topological Incidence & A | B | C Datums",
        "operator_atlas_ids": "`ISO 10303-42` (`Geometric and topological representation`), `ISO 10303-47` (`Datums A|B|C`), `ISO 10303-21` (`STEP file encoding`), graph Laplacian, boundary/coboundary/cycle/homology, `circle_curve_hole_pi_boundary`",
        "primary_scenes": (
            "magnetic:cycle_flux_return",
            "interaction_constitution:holonomy_not_emission",
            "magnetic:electromagnetic_gauge_transport"),
        "greek_interlocks": "`Delta` (boundary $\\partial$ and coboundary $d = \\partial^T$), `chi` (Euler–Poincaré characteristic $\\chi = V - E + F - C$), `pi` (four-way disambiguation: 1D curve $2\\pi r$, 2D disk $\\pi r^2$, topological hole $b_1 = 1$), `Phi` (magnetic loop flux $\\oint A \\cdot dl$)",
        "latin_counterparts": "`CONCEPT-EQUIPOISE` (`3, 6, 9` cuts & Gate 1 -> Gate 2 -> Gate 3 closure), `CONCEPT-X3D-SCENE` (rendering counterpart), `OP-LT`, `OP-EQUAL`, `OP-GT` (`< = >` $\\leftrightarrow$ `C B A` Datum Reference Frame), `LAT-V`, `LAT-E`, `LAT-F`, `LAT-B`, `LAT-C`, `LAT-A`",
        "bound_carrier": (
            "Unites the **five realizations of ISO 10303 (STEP)** across the relational scenes: "
            "\n  1. **ISO 10303-42 Separation of Topological Incidence (`topological_representation_item`) from Metric Geometry (`geometric_representation_item`)**: "
            "\n     - **Topological Entities**: `vertex_point` (0-cells $C_0$), `edge_curve` & `oriented_edge` (1-cells $C_1$ with orientation `SAME = +1` vs. `OPPOSITE = -1`), `edge_loop` / `path` (1-cycles $Z_1 = \\ker \\partial_1$), `face_bound` / `face_outer_bound` / `advanced_face` (2-cells $C_2$, including inner through-holes), and `open_shell` / `closed_shell` / `manifold_solid_brep` (3-cells $C_3$); "
            "\n     - **Metric Geometric Carriers**: `cartesian_point` $(x, y, z)$, `direction`, `axis2_placement_3d`, `line`, `circle`, `b_spline_curve_with_knots`, `plane`, `cylindrical_surface`, `toroidal_surface`; "
            "\n  2. **Boundary-of-Boundary Law $\\partial_1 \\circ \\partial_2 = 0$ & `oriented_edge` Co-Edge Cancellation (`holonomy_not_emission` $|K|=4$, `cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: "
            "In a watertight `closed_shell`, each interior edge $e$ belongs to two faces with opposite `oriented_edge` senses (`+1` and `-1`), giving $\\partial_1(\\partial_2 S) = 0$. In `holonomy_not_emission`, triangle edges satisfy $e_{12} + e_{23} + e_{31} = (0, 0)$ while the interior face may carry nonzero radiative flux $E \\times B \\ne 0$. In `cycle_flux_return` and `electromagnetic_gauge_transport`, vertex coboundaries $d_0 \\phi$ cancel around closed loops ($d_1 \\circ d_0 = 0$), preserving gauge-invariant loop holonomy $\\Phi = f_{12} + f_{23} + f_{31}$; "
            "\n  3. **Euler–Poincaré Characteristic $\\chi = V - E + F = 2 - 2g$ & Through-Hole Genus (`circle_curve_hole_pi_boundary`)**: "
            "Distinguishes a circle as 1D curve ($2\\pi r$), 2D face boundary ($\\pi r^2$), and inner `face_bound` hole ($b_1 = 1, \\oint d\\theta = 2\\pi$); "
            "\n  4. **ISO 10303-47 Datum Reference Frames (`[ A | B | C ]`) as Three-Gate Closure (`Gate 1 -> Gate 2 -> Gate 3`)**: "
            "A rigid 3D body has 6 degrees of freedom (`3 translation + 3 rotation`) fixed sequentially by `[ A | B | C ]`: "
            "\n     - **Primary Datum `A` (Gate 1: Non-Empty Fiber, arresting 3 DOF)**: Fixes primary plane / carrier $K$ ($F(J; c) \\ne \\varnothing$); "
            "\n     - **Secondary Datum `B` (Gate 2: Full Consistency, arresting 2 DOF)**: Fixes alignment line / zero aliasing $U(x; J) = 0$ ($F(J; c) = H(\\Omega; x)$); "
            "\n     - **Tertiary Datum `C` (Gate 3: Gauge Anchor Pin, arresting 1 DOF)**: Pins remaining translation/gauge coset $y|_J$ in $(C y, y|_J)$ (`section_independent_calibration` reference $s(0)$) so $|H| = 1$. "
            "In 7-bit ASCII, **`A, B, C` (`65, 66, 67`)** are the exact `0x7F ^ c` complements of **`>, =, <` (`62, 61, 60`)**; "
            "\n  5. **STEP Architecture Mapped to Domain-Guarded Equations**: "
            "`geometric_representation_item` encodes the core equation significand, `topological_representation_item` encodes common-source incidence, typed links encode derivations, Integrated Resources (`Part 41–50`) vs. Application Protocols (`AP203/214/242`) encode canonical schema vs. reader views, and EXPRESS `WHERE`-rules encode explicit domain guards."
        ),
        "bound_quotient": (
            "1. **Homological / Loop-Flux Quotient (`cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: `primary_reading` is the closed `edge_loop` sum $\\Phi = f_{12} + f_{23} + f_{31}$ (or boundary status $(\\sum \\text{edges} == (0,0), \\oint E \\cdot dl == 0)$ in `holonomy_not_emission`). "
            "2. **Combinatorial Topology Quotient**: Projects a metric B-Rep solid onto its cellular incidence graph `(V, E, F, S)` and $\\chi = V - E + F$."
        ),
        "bound_section": (
            "1. **Datum Reference Frame Section (`A | B | C` / `s(0)` in `section_independent_calibration`)**: Fixes the 6 Euclidean gauge degrees of freedom (`y|_J` anchor rows). "
            "2. **Spanning-Tree Gauge Section (`cycle_flux_return`)**: Sets spanning-tree edges to zero (`f_{12} = 0, f_{23} = 0`) so loop flux concentrates on the chord edge $f_{31} = \\Phi$."
        ),
        "bound_void": (
            "1. **For Closed-Loop Circulation $\\Phi = \\oint_{\\text{loop}} f$ (`cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: "
            "The 2-dimensional vertex-potential coboundary gauge $d_0 \\phi$ (`further_reading` $(f_{12}, f_{23})$ in `cycle_flux_return`, where $|H(p)| \\in [1, 7], U(x; J) \\in [0, 6]$; and $|H(p)| = 3, U(x; J) = 2, |H(\\Omega)| = 1$ in `electromagnetic_gauge_transport`). "
            "\n  2. **For Pure 1-Boundary Sum $\\partial_1(\\text{triangle}) = (0, 0)$ (`holonomy_not_emission` $|K|=4$)**: "
            "Vanishing boundary ($|H(p)| = 4, U(x; J) = 3, |H(\\Omega)| = 1$) leaves unresolved whether the 2-face is static or radiating until `further_reading` separates radiative flux ($E \\times B \\ne 0$). "
            "\n  3. **For Combinatorial Topology Alone**: Continuous metric curvature, spline control points, and tolerance zone width ($M_0 + \\ker E$)."
        ),
        "exaptation_from_whole": (
            "1. **Co-Edge Cancellation (`+1` vs. `-1`) in Watertight Solids and Stokes/Hermite Telescoping**: "
            "Every interior shared edge in a STEP `closed_shell` is traversed once with `orientation = TRUE (+1)` and once with `orientation = FALSE (-1)`, canceling interior seams identically and leaving only the outer boundary—mirroring decimal carry telescoping and closed-loop coboundary cancellation. "
            "\n  2. **Cellular Decomposition with `{3, 6, 9}` Delimiter Seams**: "
            "The three normalized wall cuts `1/3, 2/3, 1` (`!V = {3, 6, 9}`) partition the 10-slot decimal block `[0..9]` into three open face cells `[0,1,2]`, `[4,5]`, `[7,8]` ($7$ interior slots $V = \\{0,1,2,4,5,7,8\\}$)."
        ),
        "exaptation_to_siblings": (
            "Defines the chain-complex ($\\partial^2 = 0$) and datum-closure (`A | B | C`) structure shared with `CONCEPT-EQUIPOISE` (`Gate 1 -> Gate 2 -> Gate 3`), `CONCEPT-X3D-SCENE` (surface tessellation of B-Rep solids), `CONCEPT-LINEAR-ARITHMETIC` (graph Laplacian $L = \\partial_1 \\partial_1^T + \\partial_2^T \\partial_2$), and `OP-SEMICOLON` (STEP `;` syntax)."
        ),
        "selective_null": (
            "1. **Boundary-of-Boundary Annihilator ($\\partial_1 \\circ \\partial_2 = 0$, $d_1 \\circ d_0 = 0$)**: $C E = \\partial_1 \\partial_2 = 0$ ($\\mathrm{im}\\,\\partial_2 \\subseteq \\ker \\partial_1$), while $\\ker \\partial_1 / \\mathrm{im}\\,\\partial_2 = H_1(X)$ captures topological holes/flux ($b_1 = 1$, loop flux $\\Phi$). "
            "2. **Euclidean Gauge Null**: Metric distance and incidence quotient out the 6-parameter group $\\mathrm{SE}(3)$ until pinned by the `A | B | C` Datum Reference Frame."
        ),
        "countercorollary_law": (
            "1. **Co-Edge Inversion**: Every `oriented_edge` $(e, +1)$ pairs with $(e, -1)$ so $(e, +1) + (e, -1) = 0$ on interior seams. "
            "2. **Datum Triad `A | B | C` (`65, 66, 67`) $\\leftrightarrow$ `< = >` (`62, 61, 60`) and `'S','T','E','P'` Complements**: "
            "Under `0x7F ^ c`, `A, B, C` complement `>, =, <`, while `'S','T','E','P'` flip onto **`'S' (83) ^ ',' (44) = 0x7F`**, **`'T' (84) ^ '+' (43) = 0x7F`**, **`'E' (69) ^ ':' (58) = 0x7F`**, and **`'P' (80) ^ '/' (47) = 0x7F`** (tuple join `,`, chain sum `+`, incidence binder `:`, and quotient `/`)."
        ),
        "are_oeis": "Simplicial cell counts $(V, E, F, C) = \\binom{n}{k}$ satisfying Euler alternation $\\sum_{k=0}^n (-1)^k \\binom{n}{k} = 0$ ($n \\ge 1$), 3-connected planar polyhedral B-Rep topologies (Steinitz's theorem)",
        "not_oeis": "Factorial and half-factorial edge-gluing permutations ($n!,\\, n!/2$) across orientable vs. non-orientable surfaces where co-edge cancellation requires signed orientation",
        "bespoke_sections": (
            (
                "Concrete Domain Witnesses (`w5 = 10`, `[A | B | C]` Datum Closure & `w1..w6`) in STEP B-Rep Solids",
                "\n".join(
                    [
                        "ISO 10303 (STEP) separates `topological_representation_item` incidence from `geometric_representation_item` metric realizability and pins rigid-body gauge via `[A | B | C]`, directly instantiating `w5 = 10` inside `w1..w6 = (1, 0, 2, 1, 10, 3)`:",
                        "",
                        "| Witness | Value | Topological Incidence (`B-Rep`) | Metric / Datum Constraint (`ISO 10303-42 / -47`) |",
                        "|---|---:|---|---|",
                        "| **`w5` (Cycle vs. Metric)** | `10` | 3-edge `edge_loop` satisfies $\\delta_{12} + \\delta_{23} + \\delta_{31} = 0$ ($\\partial_1(\\text{loop}) = 0$) | Candidate lengths `(1, 1, 12)` violate triangle inequality $c \\le a + b$ by `12 - (1 + 1) = 10` (or `11 - 1 = 10` on `(1, 1, 11)`) |",
                        "| **`w4` (Tertiary Datum Pin)** | `1` | Primary plane `A` (`3` DOF) + secondary line `B` (`2` DOF) fix `5` of `6` $\\mathrm{SE}(3)$ DOF | Tertiary point datum `C` arrests the final `1` translation gauge DOF (`3 + 2 + 1 = 6`) |",
                        "| **`w2` (Co-Edge Orientation)** | `0` | Watertight `closed_shell` pairs `oriented_edge` `(e, +1)` with `(e, -1)` | $(e, +1) + (e, -1) = 0$ (`w2 = 0` interior seam cancellation $\\partial_1 \\circ \\partial_2 = 0$) |",
                        "| **`w1, w3, w6` (Units, Splines, AP Views)** | `(1, 2, 3)` | `length_measure_with_unit` (`w1=1`), curved B-spline transport (`w3=2`), and `3` sequential `[A \\| B \\| C]` gates (`w6=3`) | `'A' ^ '>' = 'B' ^ '=' = 'C' ^ '<' = 0x7F` binds ordered datum precedence |",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**STEP Topological Closure vs. Metric Witness `w5 = 10`**: Why can a 3-edge STEP `edge_loop` satisfy exact coboundary closure $\\delta_{12} + \\delta_{23} + \\delta_{31} = 0$ and still fail solid realizability with defect `w5 = 10`?",
                "Coboundary closure $\\delta_{12} + \\delta_{23} + \\delta_{31} = (z_2 - z_1) + (z_3 - z_2) + (z_1 - z_3) = 0$ checks only combinatorial 1-cycle connectivity (`topological_representation_item`), whereas assigning metric edge lengths `(1, 1, 12)` violates the Euclidean triangle inequality $c \\le a + b$ by $12 - (1 + 1) = 10$ (`w5 = 10`), proving why STEP separates topology from `geometric_representation_item` and EXPRESS `WHERE`-rules.",
            ),
        ),
    },
    {
        "id": "CONCEPT-PRCT",
        "sec1_title": "## 1. Misunderstanding Addressed, Intuition & Concrete Witness",
        "concrete_picture": (
            "For binary column labels 1 through 7 the minimum leaders at 1, 2 and 4 are `0x01`, `0x02` and `0x08`. "
            "At 3 the leader is `0x04`. Adding the leaders at 1 and 2 differs from the leader of their sum by `0x07`. "
            "This nonzero codeword has syndrome zero. See [which zero is present](../RESIDUAL/RESIDUAL_DOSSIER.md#which-zero-is-present). "
            "For successive syndromes the correction at each step uses the accumulated syndrome. For composed linear stages the corresponding block identity is $R_{u\\gg v}=R_v D_u+S_v R_u$.\n"
            "- **Misunderstanding Addressed:** Linearity of the syndrome does not imply linearity of the minimum leader.\n"
            "- **Space Bridged:** The correction $\\kappa(s,t)=\\ell(s)\\oplus\\ell(t)\\oplus\\ell(s\\oplus t)$ lies in the kernel because the three syndromes sum to zero.\n"
            "- **Reason:** The seven columns are all the nonzero binary triples. All 168 invertible binary row changes permute the columns and preserve the binary kernel. Over the rationals a row change permuting these columns must preserve the cube including zero. It permutes the three edges incident at zero, hence the axes. Conversely all six axis permutations work. The 5,040 orders therefore represent 30 binary kernels and 840 rational orthogonal projectors onto the row spaces.\n"
            "- **Failing Twin:** Equating the counts treats binary addition as rational addition. The binary shear adding row two into row one permutes the triples. Over the rationals the column $(1,1,0)$ would become $(2,1,0)$."
        ),
        "filename": "PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md",
        "symbol_display": "`PRCT` (Projection, Residual, Cocycle, Tomography: $\\Sigma(x; y)$, $Q(128; z,a)$, `RM(3,3)`, $z = Pz + Qz$, `w1..w6`)",
        "glyphs": ("P", "R", "C", "T"),
        "name": "PRCT — Projected / Residual / Cocycle / Tomography (`scene_prct_relation` Disagreement Signatures $\\Sigma(x; y)$, Width-128 Klein-Four Sheets, `RM(3,3)` Zhegalkin Split, `(S, D, R)` Push/Pop Cocycle, Projective Split $z = Pz + Qz$, Arbitrary-Cardinality Pressure & Domain Witnesses `w1..w6`)",
        "short_title": "Disagreement Signatures, Width-128 Sheets, RM(3,3) Split, (S, D, R) Cocycle & w1..w6",
        "operator_atlas_ids": "`scene_prct_relation`, `exercise_prct_equipoise`, `(S, D, R)` push/pop cocycle, byte-aperture bijection, domain witnesses (`w1..w6 = (1, 0, 2, 1, 10, 3)`), kernel/section/cocycle tomography",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
            "magnetic:cycle_flux_return"),
        "greek_interlocks": "`Sigma` (disagreement signature $\\Sigma(x; y) = \\{j \\in J : q(j; y) \\ne q(j; x)\\}$), `kappa` & `epsilon` (`word = codeword ^ leader`, section coboundary $\\kappa_{\\text{section}}$), `Delta` (1-cocycle $\\delta(i, j) = z_j - z_i$ & placed increment $\\Delta_G(F(L); \\Delta_F(L; N))$)",
        "latin_counterparts": "`CONCEPT-EQUIPOISE` (`fibers[frozenset] = H(Omega; x)`), `CONCEPT-MATHML` (`<semantics>` signature fibers & `w6=3`), `CONCEPT-ISO80000-TYPOGRAPHY` (`split_byte` `(bank,s,kernel_i)` & `w1=1, w2=0`), `CONCEPT-X3D-SCENE` (`<SpotLight>` Umbra/Penumbra signature fibers & `w3=2, w4=1`), `CONCEPT-STEP-BREP` (1-cocycle $\\delta(i, j)+\\delta(j, k)+\\delta(k, i)=0$ & `w5=10`), `LAT-P`, `LAT-R`, `LAT-C`, `LAT-T` (`'P','R','C','T' ^ 0x7F = '/','-','<','+'`)",
        "bound_carrier": (
            "Unites the **seven executable PRCT engines**: "
            "\n  1. **Scene Disagreement Signatures $\\Sigma(x; y)$ & Signature-Fiber Partition (`scene_prct_relation`, `exercise_prct_equipoise`)**: "
            "For finite carrier $K$, anchor $x \\in K$, and reading family $J$, each $y \\in K$ maps to $\\Sigma(x; y) = \\{j \\in J : q(j; y) \\ne q(j; x)\\} \\subseteq J$, partitioning $K$ into disjoint fibers $\\mathtt{fibers}[\\Sigma]$: "
            "\n     - $\\Sigma = \\varnothing$: **Full-Agreement Core** $\\mathtt{fibers}[\\varnothing] = H(\\Omega; x)$; "
            "\n     - $\\Sigma \\ne \\varnothing$ with $\\Sigma \\cap L = \\varnothing$: **Unresolved Alias Shell** for subfamily $L \\subseteq J$ of size $U(x; L) = |H(x; L)| - |H(\\Omega; x)|$; "
            "\n     - $\\Sigma \\cap L \\ne \\varnothing$: **Excluded Exterior** for subfamily $L$ of size $E(x; L) = |K| - |H(x; L)|$; "
            "\n     - **Subfamily Restriction Law**: $H(x; L) = \\bigsqcup_{\\Sigma \\cap L = \\varnothing} \\mathtt{fibers}[\\Sigma]$; "
            "\n     - **Non-Closure Under Symmetric Difference (`exercise_prct_equipoise`)**: Attained signatures $\\Sigma_1, \\Sigma_2$ can satisfy $\\Sigma_1 \\triangle \\Sigma_2 \\notin \\mathrm{im}(\\Sigma_x)$, proving they form an empirical incidence relation rather than a free Boolean subspace; "
            "\n  2. **Width-128 Shifted-Bound Division $Q(128; z, a)$ & Klein-Four `(V, C, R, N)` Involutions on `0..255`**: "
            "On $z \\in \\{0..255\\}$, $Q(128; z, a) = \\lfloor(z - a)/128\\rfloor$ and $R_{128}(z, a) = (z - a) - 128\\,Q(128; z, a) \\in \\{0..127\\}$ couple with Klein-Four maps: "
            "$$V(z) = z \\oplus \\mathtt{0x80}, \\quad C(z) = z \\oplus \\mathtt{0xFF} = 255 - z, \\quad R(z) = z \\oplus \\mathtt{0x7F}, \\quad N(z) = (-z) \\bmod 256,$$ "
            "satisfying $V(C(z)) = R(z)$, $C(z) - N(z) \\equiv -1 \\pmod{256}$, and $Q(128; z, r) + Q(128; C(z), 127 - r) = 1$ for $r = z \\bmod 128$; "
            "\n  3. **256-State Multimode H-Automaton & `RM(3,3)` Zhegalkin Split**: "
            "Every byte state $(\\sigma \\in \\{0,1\\},\\, c \\in C_7,\\, s \\in \\{0..7\\})$ has address $\\mathrm{addr}_8(\\sigma, c, s) = (\\sigma \\ll 7) \\mid (\\mathrm{basin}_4(c) \\ll 3) \\mid s \\in \\{0..255\\}$, and `rm33_anf(z8)` decomposes into its **4-bit affine `[8,4,4]` part `RM(1,3)`** ($a_0, a_1, a_2, a_3$) and **4-bit nonlinear flux residual `RM(3,3)/RM(1,3)`** ($a_{12}, a_{13}, a_{23}, a_{123}$); "
            "\n  4. **Sectioned-Epimorphism `(S, D, R)` Push/Pop Cocycle & Placed Increment**: "
            "Under `[7,4,3]` syndrome $H : \\mathbb{F}_2^7 \\twoheadrightarrow \\mathbb{F}_2^3$ with minimum-weight section $e(s)$: "
            "$$\\Delta_{\\text{low7}} = r_{\\text{push}} \\oplus r_{\\text{pop}}, \\qquad \\delta_g = \\mathrm{cw}_S \\oplus \\mathrm{cw}_D \\oplus \\mathrm{cw}_\\Delta \\in \\ker H, \\qquad \\kappa_{\\text{section}} = \\ell_S \\oplus \\ell_D \\oplus e(\\mathrm{syn}_\\Delta),$$ "
            "and nonlinear composition obeys $\\Delta(G \\circ F)(L; N) = \\Delta_G\\bigl(F(L);\\, \\Delta_F(L; N)\\bigr)$; "
            "\n  5. **Byte Aperture Bijection & 6-Seat Reciprocal Reader**: "
            "Every byte $x \\in \\{0..255\\}$ bijects onto $(\\mathrm{bank} \\in 0..7,\\, s \\in 0..7,\\, \\mathrm{kernel\\_i} \\in 0..3)$ with $\\mathrm{KERNEL} = (0, 7, 25, 30)$, chiral contact $m - c = e - 2(c \\mathbin{\\&} e)$, and 6-seat reciprocal reader $g_{\\text{rec}} = (280, 70, 140, 35, 56, 40)$; "
            "\n  6. **Rational Projective Split $z = Pz + Qz$, $S_{2^r - 1}$ Permutation Dichotomy (`30` $\\mathbb{F}_2$ Kernels / `172` Subspaces vs. `840` Rational Projectors) & $S_n$-Equivariant Pressure**: "
            "Across all $7! = 5{,}040$ column permutations $\\sigma \\in S_7$ of `[7,4,3]` ($r = 3$), $\\lvert\\mathrm{GL}_3(\\mathbb{F}_2)\\rvert = 168$ yields **`30` distinct 4D kernels** over $\\mathbb{F}_2$ whose intersection closure across all $2^{30}$ subsets terminates at **depth `2`** with **`1 + 30 + 105 + 35 + 1 = 172` subspaces** (down to $\\{\\mathbf{0}_7, \\mathbf{1}_7\\}$, resolved by one 1-bit complement pin), whereas over $\\mathbb{Q}$ the projector $Q_\\sigma = H_\\sigma^T(H_\\sigma H_\\sigma^T)^{-1} H_\\sigma$ (`rank 3`, $P_\\sigma = I_7 - Q_\\sigma$ `rank 4`) has row-permutation stabilizer $S_3$ of order **`3! = 6`** (not `168`), splitting generic $z \\in \\mathbb{Q}^7$ into **`5040 / 6 = 840` distinct $\\lVert P_\\sigma z\\rVert^2$ values** of multiplicity `6` — while zero-sum pressure $p_i = n z_i - \\sum_{k=1}^n z_k$ plus 1 pin $z_w$ reconstructs $z$ invariantly across **all $n!$ permutations** for every $n$. "
            "A zero target defect $|D(A;q)|=0$ means agreement on $A$ entails agreement on $q$. The underlying occurrences can still differ. At the [recording junction](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-recording-reference-moves) the signed mean is common while every branch force varies. Likewise $I-I^T=0$ for the union of a link relation and its transpose leaves the actual direction of each link open."
            "\n  7. **Six Domain-Hypothesis Falsification Witnesses `w1..w6 = (1, 0, 2, 1, 10, 3)`**: "
            "Demonstrate that dropping covariance (`w1=1`), sign branch (`w2=0`), bilinear transport defect (`w3=2`), hidden adjoint kernel (`w4=1`), metric edge feasibility (`w5=10`), or proof-route intersection (`w6=3`) breaks overgeneralized closures across the four ISO standards."
        ),
        "bound_quotient": (
            "1. **Scene-PRCT Quotient**: $q_{\\text{PRCT}}(y; x, J) = \\Sigma(x; y) = \\{j \\in J : q(j; y) \\ne q(j; x)\\}$. "
            "2. **Shifted-Bound & Automaton Quotient**: $Q(128; z, a) = \\lfloor(z - a)/128\\rfloor$ and $H(r) = \\mathrm{syn}_7(r) \\in \\{0..7\\}$. "
            "3. **Rational Projective & Zero-Sum Pressure Quotient**: $Pz = (I_7 - H^T(H H^T)^{-1}H)z \\in \\ker H$ on local `[7,4,3]` charts and $p_j = |K|z_j - \\sum_{k \\in K} z_k = \\sum_{k \\in K}(z_j - z_k)$ across any carrier $K$."
        ),
        "bound_section": (
            "1. **Minimum-Weight Syndrome Section**: $e : \\{0..7\\} \\hookrightarrow \\mathbb{F}_2^7$, $e(0) = 0$, $e(s) = 2^{s-1}$ ($H(e(s)) = s$). "
            "2. **Single-Pin Arbitrary-Cardinality Pressure Reconstruction**: Given zero-sum pressure $p_j = |K|z_j - \\sum_{k \\in K} z_k$ and a pinned value $z_{\\text{pin}}$, $s_{\\text{pin}}(p, z_{\\text{pin}})_j = z_{\\text{pin}} + (p_j - p_{\\text{pin}})/|K| = z_j$."
        ),
        "bound_void": (
            "1. **In Scene-PRCT (`scene_prct_relation`)**: Restricting to $L \\subsetneq J$ merges all fibers $\\mathtt{fibers}[\\Sigma]$ with $\\Sigma \\cap L = \\varnothing$ into $H(x; L)$, leaving nonempty signatures $\\Sigma \\subseteq J \\setminus L$ as the unresolved alias shell of size $U(x; L)$. "
            "2. **In Rational Projective Split ($z = Pz + Qz$)**: Syndrome component $Qz = H^T(H H^T)^{-1} H z$ (`rank 3`) is annihilated by $P$, while in $p_j = |K|z_j - \\sum_{k \\in K} z_k$ the uniform shift $(\\sum_{k \\in K} z_k)\\mathbf{1}$ is nulled until one pin $z_{\\text{pin}}$ is supplied."
        ),
        "exaptation_from_whole": (
            "1. **7-Bit Complements `'P', 'R', 'C', 'T'` $\\leftrightarrow$ `'/', '-', '<', '+'` (`0x7F ^ c`)**: "
            "`'P'` (`80`, Projected) $\\oplus$ `'/'` (`47`, quotient division) $= \\mathtt{0x7F}$, `'R'` (`82`, Residual) $\\oplus$ `'-'` (`45`, difference/coboundary) $= \\mathtt{0x7F}$, `'C'` (`67`, Cocycle) $\\oplus$ `'<'` (`60`, edge orientation) $= \\mathtt{0x7F}$, `'T'` (`84`, Tomography) $\\oplus$ `'+'` (`43`, superposition) $= \\mathtt{0x7F}$. "
            "\n  2. **PRCT Synthesis Across Four ISO Standards**: "
            "`ISO/IEC 40314 (MathML)` separates $\\Sigma = \\varnothing$ consistency from $\\Sigma = \\{1\\}$ visual homographs and $\\Sigma = \\{0\\}$ notation synonyms (`w6 = 3`); "
            "`ISO 80000-2` couples uppercase/lowercase 32-step banks (`split_byte`) with unit/sign witnesses (`w1 = 1, w2 = 0`); "
            "`ISO/IEC 19775 (X3D)` maps `<SpotLight>` Umbra/Penumbra/Shadow directly onto PRCT signature fibers (`w3 = 2, w4 = 1`); and "
            "`ISO 10303 (STEP)` verifies 1-cocycle $\\delta(i, j) + \\delta(j, k) + \\delta(k, i) = 0$ on `35/35` triangles while `w5 = 10` proves why topological closure does not guarantee metric edge feasibility."
        ),
        "exaptation_to_siblings": (
            "Provides the unified executable tomography engine (`compute_dossier_prct_profile`, `render_prct_tomography_block`, and `methodologies/norms_methods/PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json`) embedded across all **139 indexed roles across 165 active standalone `.md` files**."
        ),
        "selective_null": (
            "1. **Rational Kernel Projector $P = I_7 - H^T(H H^T)^{-1} H$**: Annihilates the 3-dimensional syndrome image $\\mathrm{im}(H^T)$ ($H(Pz) = 0$). "
            "2. **Arbitrary-Cardinality Zero-Sum Pressure Operator $C_p = |K| I_{|K|} - \\mathbf{1}_{|K|} \\mathbf{1}_{|K|}^T$**: Annihilates the 1-dimensional uniform shift $\\mathrm{span}(\\mathbf{1}_{|K|})$ ($\\sum_{j \\in K} p_j = 0$). "
            "3. **Coboundary Triangle Operator ($\\delta(i, j) + \\delta(j, k) + \\delta(k, i) = 0$)**: Annihilates exact vertex potentials $z_j - z_i$ around every closed 3-cycle."
        ),
        "countercorollary_law": (
            "1. **7-Bit Complement Quartet**: `'P' (80) ^ '/' (47) = 0x7F`, `'R' (82) ^ '-' (45) = 0x7F`, `'C' (67) ^ '<' (60) = 0x7F`, `'T' (84) ^ '+' (43) = 0x7F`. "
            "2. **Shifted-Bound Breakpoint Identity**: $Q(128; z, r) + Q(128; C(z), 127 - r) = 1$ for all $z \\in \\{0..255\\}$. "
            "3. **Arbitrary-Arity Constraint Blocking to Zero Defect**: Combining constraint families (`R(a)`, `!R(a)`, `R(a) \\cap R(b)`, `\\bigcup !R(a)`, `R^{(n)}`) closes $U(x; A) = 0, |D(A; q)| = 0, C(y) = 0, H(E) = 0, I - I^T = 0$."
        ),
        "are_oeis": "Symmetric-group placement permutations $7! = 5040$, $\\mathbb{F}_2$ Fano kernel count $5040 / 168 = 30$ (closing to $1 + 30 + 105 + 35 + 1 = 172$ subspaces), rational projector orbit $5040 / 6 = 840$, 8-bit H-automaton state count $2^8 = 256$, binomial 3-cycle triangle count $\\binom{7}{3} = 35$",
        "not_oeis": "Fixed-point-free derangements $!n = n!\\sum_{k=0}^n (-1)^k/k!$ ($!7 = 1854$ seats with zero fixed points in the $7! = 5040$ placement orbit), invariant 1D all-ones diagonal $\\{\\mathbf{0}_7, \\mathbf{1}_7\\}$",
        "bespoke_sections": (
            (
                "PRCT Across Increasing Permutations ($S_{2^r - 1}$: $\\mathbb{F}_2$ `30`-Kernel / `172`-Subspace Closure vs. Rational $\\mathbb{Q}$ `840`-Norm Multiplicity-`6` Split)",
                "\n".join(
                    [
                        "Permuting the $2^r - 1 = 7$ nonzero parity-check columns of `[7,4,3]` ($r = 3$) across the full symmetric group $S_7$ ($\\lvert S_7\\rvert = 7! = 5{,}040$) exposes a sharp algebraic dichotomy between finite-field parity over $\\mathbb{F}_2$, Euclidean orthogonal projection over $\\mathbb{Q}$, and arbitrary-cardinality zero-sum pressure over $S_n$:",
                        "",
                        "1. **Over $\\mathbb{F}_2$: `30` Distinct 4D Kernels & Depth-`2` Closure at `172` Subspaces**:",
                        "   - Two column permutations $\\sigma, \\tau \\in S_7$ define the exact same 4-dimensional `[7,4,3]` kernel $K_\\sigma = \\ker_{\\mathbb{F}_2}(H_\\sigma) \\subset \\mathbb{F}_2^7$ if and only if $H_\\tau = A H_\\sigma$ for some $A \\in \\mathrm{GL}_3(\\mathbb{F}_2)$ of order $\\lvert\\mathrm{GL}_3(\\mathbb{F}_2)\\rvert = (8 - 1)(8 - 2)(8 - 4) = 168$, partitioning all $5{,}040$ permutations into **`5040 / 168 = 30` distinct 4D kernels** (the `30` labeled Fano planes on `7` points).",
                        "   - Taking intersections $\\bigcap_{\\sigma \\in S} K_\\sigma$ across all $2^{30} = 1{,}073{,}741{,}824$ subsets $S \\subseteq \\{K_1, \\dots, K_{30}\\}$ **terminates at intersection depth `2`** (every 3-way or higher intersection already occurs as $\\mathbb{F}_2^7$, a singleton $K_a$, or a pairwise intersection $K_a \\cap K_b$), yielding **`1 + 30 + 105 + 35 + 1 = 172` subspaces**:",
                        "     $$1\\;(\\dim 7:\\; \\mathbb{F}_2^7) \\;+\\; 30\\;(\\dim 4:\\; K_\\sigma) \\;+\\; 105\\;(\\dim 3) \\;+\\; 35\\;\\bigl(\\dim 2:\\; \\{\\mathbf{0}_7, c_3, \\mathbf{1}_7 \\oplus c_3, \\mathbf{1}_7\\}\\bigr) \\;+\\; 1\\;\\bigl(\\dim 1:\\; \\{\\mathbf{0}_7, \\mathbf{1}_7\\}\\bigr) = 172.$$",
                        "   - Because every row of $H_\\sigma$ has even Hamming weight `4`, the all-ones complement vector $\\mathbf{1}_7 = 127$ lies in all `30` kernels ($\\bigcap_{\\sigma \\in S_7} K_\\sigma = \\{\\mathbf{0}_7, \\mathbf{1}_7\\}$); **one 1-bit complement pin** $w_j \\in \\{0, 1\\}$ resolves $\\mathbf{1}_7$ from $\\mathbf{0}_7$ across all $5{,}040$ placements.",
                        "2. **Over $\\mathbb{Q}$: Stabilizer Drop `168 -> 6` & `840` Distinct $\\lVert P_\\sigma z\\rVert^2$ Norms**:",
                        "   - Viewing $H_\\sigma \\in \\{0, 1\\}^{3 \\times 7}$ over $\\mathbb{Q}$ breaks carry-free modulo-2 row addition: $H_\\sigma H_\\sigma^T = 2 I_3 + 2 J_3$ with inverse $(H_\\sigma H_\\sigma^T)^{-1} = \\frac{1}{8}(4 I_3 - J_3)$ is preserved only by the **`3! = 6` row permutations** $S_3 \\subset \\mathrm{GL}_3(\\mathbb{Z})$ (not the `168` matrices of $\\mathrm{GL}_3(\\mathbb{F}_2)$).",
                        "   - Consequently, the rational syndrome projector $Q_\\sigma = H_\\sigma^T (H_\\sigma H_\\sigma^T)^{-1} H_\\sigma$ (`rank 3`) and kernel projector $P_\\sigma = I_7 - Q_\\sigma$ (`rank 4`) take **`5040 / 6 = 840` distinct matrix values**. For generic rational vectors $z \\in \\mathbb{Q}^7$ (e.g., $z_i = 2^{i^2}$ for $i = 0..6$), the $5{,}040$ column placements split into **`840` distinct squared norms**, each **6-fold degenerate**:",
                        "     $$\\lVert P_\\sigma z\\rVert^2 = \\lVert z\\rVert^2 - \\frac{1}{8}\\Bigl(4\\,\\lVert H_\\sigma z\\rVert_2^2 - \\bigl(\\mathbf{1}_3^T H_\\sigma z\\bigr)^2\\Bigr) \\qquad (5040 = 840 \\times 6).$$",
                        "3. **Arbitrary-Cardinality $S_n$-Equivariant Zero-Sum Pressure (`All n! Permutations`)**:",
                        "   - Replacing fixed-width $H_\\sigma$ with the zero-sum pressure operator $p_i = n z_i - \\sum_{k=1}^n z_k = \\sum_{k=1}^n (z_i - z_k)$ ($C_p = n I_n - J_n$) restores full $S_n$-equivariance across **every** cardinality $n \\ge 1$: $\\lVert p\\rVert_2^2 = n \\sum_{1 \\le i < j \\le n}(z_i - z_j)^2$ is strictly invariant across all $n!$ permutations (`1` orbit value), and adjoining any single coordinate pin $z_w$ reconstructs $z_i = z_w + (p_i - p_w)/n$ identically under every permutation in $S_n$.",
                        "",
                        "| Carrier & Operator | Symmetry Group | Stabilizer Order | Distinct Projectors / Kernels | Intersection Closure / Orbit Split | Pin Needed for Exact Recovery |",
                        "|---|---|---:|---:|---|---|",
                        "| **$\\mathbb{F}_2^7$ Hamming $H_\\sigma$** (`r = 3`) | $S_7$ (`5,040`) | $\\lvert\\mathrm{GL}_3(\\mathbb{F}_2)\\rvert = 168$ | **`30`** (`4D` kernels) | Depth `2`: **`1 + 30 + 105 + 35 + 1 = 172`** subspaces | `1`-bit pin $w_j$ resolving $\\{\\mathbf{0}_7, \\mathbf{1}_7\\}$ |",
                        "| **$\\mathbb{Q}^7$ Rational $P_\\sigma = I_7 - Q_\\sigma$** | $S_7$ (`5,040`) | $\\lvert S_3\\rvert = 3! = 6$ | **`840`** (`rank-4` projectors) | Generic $z \\in \\mathbb{Q}^7$ splits into **`840` norms $\\times 6$** | Placement $\\sigma$ + `3` syndrome coordinates $Q_\\sigma z$ |",
                        "| **$\\mathbb{Q}^n$ Zero-Sum Pressure $C_p$** (`any n`) | $S_n$ (`n!`) | $\\lvert S_n\\rvert = n!$ | **`1`** ($n I_n - J_n$) | Invariant $\\lVert p\\rVert^2$ across **all $n!$ permutations** | `1` scalar pin $z_w$: $z_i = z_w + (p_i - p_w)/n$ |",
                    ]
                ),
            ),
            (
                "Syndrome-Demultiplexed Bank Controllability Bounds (`0 / 7 / 12.5% / 49`-Bit Law)",
                "\n".join(
                    [
                        "Under the byte-aperture bijection $x \\in \\{0..255\\} \\leftrightarrow (\\mathrm{bank} \\in \\{0..7\\},\\, s \\in \\{0..7\\},\\, \\mathrm{kernel\\_i} \\in \\{0..3\\})$, demultiplexing transitions by `[7,4,3]` syndrome $s$ and bank index satisfies four exact `minimal interface` controllability bounds:",
                        "",
                        "1. **`0` Cross-Syndrome Kernel Leakage**: On the quiescent codeword locus $s = 0$, syndrome projection vanishes identically (`0` erroneous syndrome actuation across all `32` kernel bytes).",
                        "2. **`7` Nonzero `[7,4,3]` Syndrome Tracks**: Single-bit error leaders $s \\in \\{1..7\\}$ partition non-codeword states into `7` orthogonal Fano correction channels.",
                        "3. **`12.5%` (`1 / 8 = 32 / 256`) Quiescent Codeword-Coset Fraction**: Exactly one eighth of every 8-syndrome bank slice (`4` kernel states per `32`-byte bank, `32 / 256 = 12.5%`) sits at rest in $\\ker(H)$.",
                        "4. **`49`-Bit (`7 x 7`) Nonzero Bank-Syndrome Controllability Matrix**: Excluding the quiescent bank-0 baseline and $s = 0$ codeword kernel leaves a **`7 x 7 = 49`-bit** independent actuation grid spanning all non-trivial `(bank, syndrome)` pairs (`evaluation order`: demultiplex `s = H(x)` FIRST before routing to one of the `49` bank-track cells NEXT).",
                    ]
                ),
            ),
            (
                "Post-Linear PRCT Synthesis: Non-Abelian Gauge Holonomy, Sparse Cographic Cut-Distance & Complement-Polarized Horn Closure",
                "\n".join(
                    [
                        "Verified in [`demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py`](dossier://demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py), [`demonstrators/relational_schema_repair_and_polarized_horn.py`](dossier://demonstrators/relational_schema_repair_and_polarized_horn.py), and [`demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py`](dossier://demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py), the `(P, R, C, T)` split extends from abelian linear codes to non-abelian gauge networks, binary relational closure, and projective/tropical fixpoints:",
                        "",
                        "1. **Sparse Cographic Cut-Distance $\\lambda(G)$ Fault Decoding vs. $L^2$ Hodge Smearing**:",
                        "   - Over $\\mathbb{Q}$, oriented incidence $B$ and fundamental chord-cycle matrix $C_{\\mathrm{fund}}$ satisfy $C_{\\mathrm{fund}} B^T = 0$ and $\\ker_{\\mathbb{Q}}(C_{\\mathrm{fund}}) = \\operatorname{im}_{\\mathbb{Q}}(B^T)$, whose minimum nonzero Hamming support weight equals global edge-connectivity $d_{\\min}(\\ker_{\\mathbb{Q}} C_{\\mathrm{fund}}) = \\lambda(G)$.",
                        "   - Evaluating cycle syndrome $s = C_{\\mathrm{fund}} y = C_{\\mathrm{fund}} e$ **first** (`evaluation order`) annihilates unknown vertex potentials $\\phi$ and recovers arbitrary rational faults $e$ with **`0` $L^2$ smearing** whenever $2\\lvert\\operatorname{supp}(e)\\rvert < \\lambda(G)$ (`6/6` single faults on $K_4$, $\\lambda=3$; simultaneous 2-edge faults on $K_6$, $\\lambda=5$; and exact subnetwork immunity $\\phi_{1,2} = (3, 7)$ vs. $L^2$-smeared $(29/8, 51/8)$ on the $\\lambda=2$ diamond graph).",
                        "2. **Float-Free Cayley $\\mathrm{SO}(3, \\mathbb{Q})$, Abelian-Blind Curvature & Alternate-Tree Matrix Repair**:",
                        "   - Rational Cayley map $R(u) = (I + [u]_\\times)(I - [u]_\\times)^{-1} \\in \\mathrm{SO}(3, \\mathbb{Q})$ ($u \\in \\mathbb{Q}^3$) has algebraic Gibbs inverse $u_i = (R - R^T)_{jk}/(1 + \\operatorname{tr} R)$ (`0` floats). Around 4-cycle $C_4$ with $90^\\circ$ steps $(R_x, R_y, R_x^{-1}, R_y^{-1})$, oriented Gibbs vectors sum to `(0, 0, 0)` while non-abelian chord holonomy $H_c = g_v^{-1} T_c g_u \\ne I_3$ ($\\operatorname{tr}(H_c) = 0$). On $K_4$ ($\\lambda=3$), matching active chords $\\{c : H_c \\ne I_3\\}$ against fundamental cut signatures and routing along alternate spanning tree $F_{\\mathrm{alt}} = (T_{\\mathrm{tree}} \\cup \\{c_{\\mathrm{wit}}\\}) \\setminus \\{e^*\\}$ inverts left matrix faults $\\Delta = T_{e^*}^{\\mathrm{obs}}(T_{e^*}^{\\mathrm{true}})^{-1}$ across all `6/6` edges.",
                        "3. **Dual Cocircuit Obstruction Law & Complement-Polarized Zero-Hallucination Horn Closure**:",
                        "   - For any binary linear code $\\mathcal{C} = \\ker H \\subseteq \\mathbb{F}_2^n$, minimal forbidden partial assignments number $\\sum_{w \\in \\mathcal{M}(\\mathcal{C}^\\perp)} 2^{\\mathrm{wt}(w)-1}$ (`56` on `[7,4,3]`, `112` on `[8,4,4]`). Coordinatewise-AND positive Horn closure $\\mathcal{H}_+(\\mathcal{C})$ fabricates `28` false parity-violating words on `[7,4,3]` and `36` on `[8,4,4]`, whereas doubling each row with its bitwise complement $\\iota(x) = (x, \\mathbf{1}_n \\oplus x) \\in \\{0, 1\\}^{2n}$ **first** reduces false Horn hallucinations identically to **`0` across every binary relation** $R \\subseteq \\{0, 1\\}^n$.",
                        "4. **3-Trial $\\mathrm{PGL}_2(\\mathbb{Q})$ Projective Möbius Cross-Ratio, Tropical Tie Creases & Cyclic Fixpoints**:",
                        "   - Cross-ratio invariance solves fractional-linear laws $y = (ax+b)/(cx+d)$ in `1` step from `3` trials while extracting hidden pole $x_{\\mathrm{pole}}$ and asymptote $y_\\infty$ (`\"1/0\"` in $\\mathbb{P}^1(\\mathbb{Q})$); lower convex hulls locate tropical $(\\min,+)$ tie-alias crease roots with `0` Newton drift; and cyclic Knaster–Tarski support narrowing contracts `16,704` candidates to singleton `(8, 15, 17)` confluently across reversed and rotated constraint schedules.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**$S_7$ Permutation Dichotomy (`30` $\\mathbb{F}_2$ Kernels / `172` Subspaces vs. `840` Rational $\\mathbb{Q}$ Projectors)**: Why do the $7! = 5{,}040$ column permutations of `[7,4,3]` yield `30` kernels closing to `172` subspaces over $\\mathbb{F}_2$, yet split generic $z \\in \\mathbb{Q}^7$ into `840` distinct $\\lVert P_\\sigma z\\rVert^2$ values over $\\mathbb{Q}$?",
                "Over $\\mathbb{F}_2$, row operations in $\\mathrm{GL}_3(\\mathbb{F}_2)$ (`|GL_3(F_2)| = 168`) preserve $\\ker(H_\\sigma)$, giving `5040 / 168 = 30` 4D kernels whose intersections close at depth `2` with `1 + 30 + 105 + 35 + 1 = 172` subspaces down to $\\{\\mathbf{0}_7, \\mathbf{1}_7\\}$ (resolved by one 1-bit pin). Over $\\mathbb{Q}$, $0/1$ matrix addition lacks mod-2 carry cancellation, so $(H_\\sigma H_\\sigma^T)^{-1} = \\frac{1}{8}(4I_3 - J_3)$ is preserved only by the `3! = 6` row permutations $S_3$, producing `5040 / 6 = 840` distinct projectors $Q_\\sigma$ and `840` 6-fold degenerate norms $\\lVert P_\\sigma z\\rVert^2$ — whereas zero-sum pressure $p_i = n z_i - \\sum_k z_k$ + 1 pin $z_w$ reconstructs $z$ invariantly across all $n!$ permutations for every $n$.",
            ),
            (
                "**`0 / 7 / 12.5% / 49`-Bit Syndrome-Demultiplexed Bank Controllability**: State the meaning of each constant in the `0 / 7 / 12.5% / 49`-bit byte-aperture controllability law.",
                "Across `256 = 8 banks x 8 syndromes x 4 kernel elements`, `0` is the cross-syndrome leakage on the `s = 0` codeword kernel, `7` counts the nonzero `[7,4,3]` syndrome tracks `s in {1..7}`, `12.5%` (`1/8 = 32/256`) is the quiescent codeword-kernel fraction, and `49 = 7 x 7` is the bit dimension of the independent nonzero `(bank, syndrome)` controllability grid.",
            ),
            (
                "**Abelian-Blind $\\mathrm{SO}(3, \\mathbb{Q})$ Loop Curvature & Complement-Polarized Horn Exactness**: Why does abelian vector summation miss loop curvature on $(R_x(90^\\circ), R_y(90^\\circ), R_x(-90^\\circ), R_y(-90^\\circ))$, and how does $\\iota(x) = (x, \\mathbf{1}_n \\oplus x)$ eliminate positive Horn parity hallucinations?",
                "Around $C_4$, local Gibbs vectors $(1,0,0) + (0,1,0) + (-1,0,0) + (0,-1,0) = (0,0,0)$ cancel additively, yet non-commuting matrix multiplication leaves chord holonomy $H_c = R_y^{-1} R_x^{-1} R_y R_x \\ne I_3$ ($\\operatorname{tr}(H_c) = 0$). On `[7,4,3]` and `[8,4,4]`, coordinatewise bitwise AND does not preserve even parity and fabricates `28` and `36` false words; polarized embedding $\\iota(x) = (x, \\mathbf{1}_n \\oplus x)$ gives every distinct word $x \\ne y$ incomparable constant weight $n$, so pairwise AND of distinct lifted rows leaves the polarized locus $\\tilde{u} \\oplus \\tilde{v} = \\mathbf{1}_n$, yielding `0` false hallucinations.",
            ),
        ),
    },
    {
        "id": "CONCEPT-DTT-TOPOS-GROUP-MODULE",
        "filename": "DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md",
        "symbol_display": "`DTT / TOPOS / GROUP-MODULE` ($0 \\to \\ker H \\to \\mathbb{Z}^K \\xrightarrow{H} \\mathbb{Z} \\to 0$, $(\\mathbb{Z}/M)\\rtimes\\mathbb{Z} \\simeq B\\mathbb{Z}$, $I(G)/I(G)^2 \\cong G$)",
        "glyphs": ("I", "G", "H", "Φ"),
        "name": "Dependent-Type / Topos / Group-Module & Augmentation Filtration — Parameter-Detection Heuristic & Functorial Operator Dissolution",
        "short_title": "Dependent-Type, Topos & Group-Module Filtration: Functorial Operator Dissolution",
        "operator_atlas_ids": "dependent-type / topos subobject classifier, group-ring augmentation ideal filtration, action-groupoid equivalence, tensor symmetric/alternating split, Schur complement",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`Phi` (unique nondecreasing unit-span section $\\Phi : \\mathbb{Z} \\to \\mathbb{Z}^K$), `sigma` (order-reversing involution $\\sigma : K \\to K$), `tau` (swap involution $\\tau \\circ \\tau = \\mathrm{id}$), `Delta` (augmentation ideal $I(G)$ & two-point puncture $\\nabla(r, f)$)",
        "latin_counterparts": "`CONCEPT-EQUIPOISE`, `CONCEPT-PRCT`, `MOD`, `FOUNDATIONAL-Q` (lifted to $0 \\to \\ker H \\to \\mathbb{Z}^K \\xrightarrow{H} \\mathbb{Z} \\to 0$ and $(\\mathbb{Z}/M)\\rtimes\\mathbb{Z} \\simeq B\\mathbb{Z}$), `FOUNDATIONAL-R`, `RESIDUAL`, `DIGIT-0`..`DIGIT-9`, `NUM-HEX-BRIDGE`, `NUM-REPTEND-RADIX`",
        "bound_carrier": (
            "Unites the **seven functorial group, module, and topos theorems** replacing hardcoded finite constants: "
            "\n  1. **Parameter-Detection Heuristic (\"Hardcoded Constant as Structural Symptom\")**: "
            "Every hardcoded numeral in an algebraic expression ($2, 3, 6, 7, 8, 9, 10, 256, 136, 120$, exponents $x^2, x^3, x^4, x^6$, or fixed subscripts $\\nu(0), \\mathbb{F}_2, \\mathbb{F}_8, J_{10}$)—as well as explicit rounding/bitwise syntax (`floor`, `mod`, `/`, `&`, `^`)—serves as a **structural symptom** pointing to an underlying functorial parameter, group action, module exact sequence, or involution eigenspace; "
            "\n  2. **Involution Eigenspace Split ($\\tau \\circ \\tau = \\mathrm{id}$, Dissolving Exponent `2`, Subscript `0/1` & Division)**: "
            "On any finite set $R$ with complement $!S = R \\setminus S$, $\\tau(S) = !S$ ($\\tau \\circ \\tau = \\mathrm{id}$) splits functions into symmetric sum $\\Sigma(\\nu, S) = \\nu(S) + \\nu(!S) = N$ (`+1` eigenspace) and skew contrast $D(\\nu, S) = \\nu(S) - \\nu(!S)$ (`-1` eigenspace), with single-element step $D(\\nu, S \\sqcup \\{r\\}) - D(\\nu, S) = \\nu(r) + \\nu(r)$. "
            "On binary words, $(h = u \\land v,\\, k = u \\oplus v,\\, s = u \\land k)$ recovers $u = h \\oplus s$ and $v = h \\oplus (k \\oplus s)$ without division, or directly via $H$-incidence differences $H(j, u) = C(M(\\mathrm{succ}(j)); u, M(j)) - C(M(\\mathrm{succ}(j)); u, 0)$ and $H^T = Q K = S D K$; "
            "\n  3. **Module Extension $0 \\to \\ker H \\to \\mathbb{Z}^K \\xrightarrow{H} \\mathbb{Z} \\to 0$ & Action-Groupoid Equivalence $(\\mathbb{Z}/M)\\rtimes\\mathbb{Z} \\simeq B\\mathbb{Z}$ (Dissolving `floor`, `mod` & Fixed Moduli)**: "
            "For any finite cyclic torsor $K$ with augmentation $H(c) = \\sum_{h \\in K} c(h)$ and shift difference $R(c)(h) = c(h) - c(T^{-1}h)$ ($\\ker H = \\mathrm{im}\\,R$), there exists a **unique nondecreasing unit-span section** $\\Phi : \\mathbb{Z} \\to \\mathbb{Z}^K$ ($\\Phi(u) = (C(M; u, h))_{h \\in K}$) satisfying $H(\\Phi(u)) = u$, $\\Phi(u + M) = \\Phi(u) + 1_K$, and $\\Phi(u+1) - \\Phi(u) = e(\\sigma(\\rho(u, 0)))$ where $\\sigma : K \\to K$ is the order-reversing involution fixing the cut origin, generated by alternating reflections $(\\tau_+ \\circ \\tau_-)(\\Phi(u)) = \\Phi(u+1)$; "
            "\n  4. **Complementary Counter Split ($B = m + d$, Dissolving Fixed `(7, 10)` and Period-6 Constants)**: "
            "For any additive decomposition $B = m + d$ of cycle $K(B)$, $C(B; m t, \\mathrm{top}) + C(B; d t, 0) = t$ and unit step $\\Delta C(B; m t, \\mathrm{top}) + \\Delta C(B; d t, 0) = 1$, partitioning $K(B) = \\mathrm{im}(V) \\sqcup \\mathrm{im}(!V)$ where $V(x) = x + C(m; d x, 0)$. Under $x \\leftrightarrow m - x$, $\\sum_{x \\in K(m)} V(x) + \\sum_{x \\in K(m)} V(x) = (m-1)(B-1) + (\\gcd(m,B)-1)$, and circulant incidence matrices $X, Y$ satisfy $X + Y = J$ and $X X^T - (m - d) J = Y Y^T$; "
            "\n  5. **Group-Ring Augmentation Ideal Filtration $I(G)/I(G)^2 \\xrightarrow{\\sim} G$ (Dissolving Field-Exponent Polynomials $x^3, x^4, x^6$ & Fixed $2^3 = 8$)**: "
            "For any elementary two-group $G$ ($g + g = 0$) over $F$ ($1 + 1 = 0$), $F[G]/I(G) \\cong F$ yields total parity $p(f) = \\sum_{x \\in G} f(x)$ and $I(G)/(I(G)\\cdot I(G)) \\cong G$ ($e(x) - e(0) \\mapsto x$) yields first moment $m(f) = \\sum_{x \\in G} f(x) x \\in G$. At any reference $r \\in G$, the **universal two-point puncture** $\\nabla(r, f) = (1 + p(f))e(r) + e(r + m(f) + p(f)r)$ projects $C(r, f) = f + \\nabla(r, f)$ onto $(I(G)\\cdot I(G))^\\perp$ (`RM(1, m)`, extended Hamming codewords) without hardcoded field polynomials; "
            "\n  6. **Functorial Tensor Split $V \\otimes V = \\mathrm{Sym}(V) \\oplus \\mathrm{Alt}(V)$ (Dissolving `256 = 136 + 120 = (105 + 31) + 120`)**: "
            "Under $\\tau(u \\otimes v) = v \\otimes u$, $\\mathrm{tr}(\\mathrm{Sym}\\,U(g)) - \\mathrm{tr}(\\mathrm{Alt}\\,U(g)) = f(g \\cdot g)$, and removing the zero-boundary $B(0) = (X \\times \\{0\\}) \\cup (\\{0\\} \\times X)$ of trace $f(g) + f(g) - 1$ gives the universal zero-boundary trace identity: "
            "$$\\mathrm{tr}_{V(\\mathrm{alt})}(g) - \\mathrm{tr}_{V(\\mathrm{sym})}(g) = f(g) + f(g) - 1 - f(g \\cdot g);$$ "
            "\n  7. **Index-Two Subgroup Occupation Split & Eliminated-Interior Block Memory Coend ($\\int_0^\\infty C e^{-Dt} C^T dt = A - E$)**: "
            "For a geometric occupation $\\Pr(N=n)=(1-q)q^n$, $0\\le q<1$, write $n=L a+b$ with $L\\ge1$ and $0\\le b<L$. Its mass factors as $(1-q^L)(q^L)^a\\,(1-q)q^b/(1-q^L)$: the quotient and residue are independent, and both complete laws are explicit. Any reading factoring through the residue therefore has exactly the residue-law distribution, including the binary Hamming syndrome at $L=2$. An ordinary integer sum need not factor this way. Separately, on $X_{\\mathrm{bound}} \\oplus X_{\\mathrm{int}}$ with $K = \\begin{smallmatrix} A & C \\\\ C^T & D \\end{smallmatrix} > 0$, eliminating $X_{\\mathrm{int}}$ yields causal memory $M(t) = C e^{-Dt} C^T$ with $\\int_0^\\infty M(t)\\,dt = C D^{-1} C^T = A - E$."
        ),
        "bound_quotient": (
            "1. **Augmentation Epimorphism**: $H : \\mathbb{Z}^K \\twoheadrightarrow \\mathbb{Z}$, $H(c) = \\sum_{h \\in K} c(h)$, and group-ring augmentation $\\epsilon = p : F[G] \\twoheadrightarrow F$ with first-moment projection $m : I(G) \\twoheadrightarrow I(G)/I(G)^2 \\cong G$. "
            "2. **Subobject Classifier & Image/Kernel Factorization**: $\\mathrm{im}(q) \\cong X / \\mathrm{Eq}(q)$ in $\\mathbf{FinSet}$, with characteristic map $\\chi_H : K \\to \\Omega$."
        ),
        "bound_section": (
            "1. **Unique Nondecreasing Unit-Span Section**: $\\Phi : \\mathbb{Z} \\hookrightarrow \\mathbb{Z}^K$, $\\Phi(u) = (C(M; u, h))_{h \\in K}$ ($H(\\Phi(u)) = u$, $\\max \\Phi(u) - \\min \\Phi(u) \\le 1$). "
            "2. **Reference-Pinned Two-Point Puncture Section**: $s_r(p, m) = (1 + p)e(r) + e(r + m + p r) \\in F[G]$."
        ),
        "bound_void": (
            "1. **Shift-Difference Kernel ($\\ker H = \\mathrm{im}\\,R$)**: Zero-sum profile $E(c; h) = M c(h) - u = h - \\rho(u, h) \\in \\ker H$. "
            "2. **Higher Augmentation Ideal Powers ($I(G)^2 = I(G) \\cdot I(G)$)**: Nonlinear synergy residual $C(r, f) = f + \\nabla(r, f) \\in (I(G)^2)^\\perp$, and for `RM(1,3)` inside `RM(3,3)` the 4-dimensional degree-$\\ge 2$ coset $I(G)^2$. "
            "3. **Eliminated Interior Modes ($X_{\\mathrm{int}}$)**: Internal relaxation coordinates $x_{\\mathrm{int}}(t) = -\\int_0^t e^{-D(t-s)} C^T x_{\\mathrm{bound}}(s)\\,ds$ generating $M(t) = C e^{-Dt} C^T$."
        ),
        "exaptation_from_whole": (
            "1. **How the Parameter-Detection Heuristic Generalizes Finite Specimens**: "
            "Whenever an equation exhibits a hardcoded constant (`2`, `3`, `6`, `7`, `8`, `9`, `10`, `256`, `136`, `120`) or explicit `floor`/`mod`/`x^3`, identifying the functorial structure producing that constant lifts a finite test case into a theorem valid across every finite cycle $K(M)$, every split $B = m + d$, every elementary two-group $G$, and every representation $V \\otimes V = \\mathrm{Sym}(V) \\oplus \\mathrm{Alt}(V)$. "
            "\n  2. **Action-Groupoid Equivalence $(\\mathbb{Z}/M)\\rtimes\\mathbb{Z} \\simeq B\\mathbb{Z}$**: "
            "Because $\\mathbb{Z}$ acts transitively on $\\mathbb{Z}/M\\mathbb{Z}$ with stabilizer $M\\mathbb{Z} \\cong \\mathbb{Z}$, choosing fundamental domain $K = \\{0, \\dots, M-1\\}$ turns that categorical equivalence into the 1-cocycle carry $\\kappa(M; u, h) = C(M; u, h)$ and transported phase $\\sigma(u, h) = \\rho(u, h)$."
        ),
        "exaptation_to_siblings": (
            "Provides the parameter-free group, module, and topos foundation for `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`, `CONCEPT-EQUIPOISE`, `CONCEPT-PRCT`, `CONCEPT-GF`, `DIGIT-0`..`DIGIT-9`, `NUM-HEX-BRIDGE`, `NUM-REPTEND-RADIX`, and `CONCEPT-LIFECYCLE-AND-MUTUAL-NOT`."
        ),
        "selective_null": (
            "1. **Augmentation Annihilator ($H \\circ R = 0$)**: $H : \\mathbb{Z}^K \\to \\mathbb{Z}$ and shift-difference $R : \\mathbb{Z}^K \\to \\mathbb{Z}^K$ satisfy $H R = 0$ and $\\ker H = \\mathrm{im}\\,R$. "
            "2. **Augmentation Square Annihilator**: Affine space $(I(G)^2)^\\perp = \\mathrm{RM}(1, m)$ and $I(G)^2$ are exact orthogonal complements over $F[G]$. "
            "3. **Schur Complement Memory Integral**: Integrating $M(t) = C e^{-Dt} C^T$ from $0$ to $\\infty$ collapses decay spectrum $D$ to the Schur complement $C D^{-1} C^T = A - E$."
        ),
        "countercorollary_law": (
            "1. **Involution Split**: Every involution $\\tau^2 = \\mathrm{id}$ splits its module into $+1$ symmetric sum ($\\Sigma$) and $-1$ skew contrast ($D$). "
            "2. **Complementary Counter Conservation**: For $B = m + d$, $\\Delta C(B; m t, \\mathrm{top}) + \\Delta C(B; d t, 0) = 1$ at every step $t \\mapsto t+1$, and $X + Y = J$ with $X X^T - (m - d) J = Y Y^T$."
        ),
        "are_oeis": "Signed suffix-prefix balance sequence $a(n) = D(\\nu; h)$ and tetrahedral slice/phase coordinates $(s, k, h)$, binomial module ranks $\\binom{s}{k}$, unit-span section staircase $\\Phi(u) = (\\lfloor(u+h)/M\\rfloor)_{h \\in K}$, symmetric tensor dimension $\\dim \\mathrm{Sym}^2(V) = \\binom{n+1}{2}$",
        "not_oeis": "Alternating exterior dimension $\\dim \\mathrm{Alt}^2(V) = \\binom{n}{2}$ (skew complement of $\\mathrm{Sym}^2(V)$ in $n^2$), nonlinear carry cocycle on $I(G)^2$",
    },
    {
        "id": "CONCEPT-AT-REST-WARDING",
        "filename": "AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md",
        "symbol_display": "`AT-REST / DELTA-CANCELLATION` ($\\Gamma_m(u,v,h) = \\kappa_m(v,h) - \\kappa_m(v,\\sigma_u(h))$, Domain-Guarded Specification, 29 `mod`-Family Words)",
        "glyphs": ("Γ", "κ", "σ", "W"),
        "name": "Domain-Guarded Equation Specification (`Core Equation + Common-Source Evaluation + Explicit Domain Guard + Residual Placement`), Delta-Cancellation ($\\Gamma_m(u,v,h) = \\kappa_m(v,h) - \\kappa_m(v,\\sigma_u(h))$), Non-Curvature Proof & `mod`-Family Taxonomy",
        "short_title": "Domain-Guarded Equations, Delta-Cancellation, Non-Curvature Proof & mod-Family Taxonomy",
        "operator_atlas_ids": "Delta-Cancellation identity (`Gamma_m(u,v,h)`), Domain-Guarded Equation Specification, 29-word `mod`-family morphological taxonomy, non-curvature finite-phase proof",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:join_projection_order"),
        "greek_interlocks": "`Gamma_overlap` & `$\\Gamma_m$` (delta-cancellation $\\Gamma_m(u, v, h) = \\kappa_m(v, h) - \\kappa_m(v,\\sigma_u(h))$), `kappa` ($\\kappa_m(w, h) = \\lfloor(w+h-1)/m\\rfloor$), `sigma` ($\\sigma_u(h) = ((u+h-1) \\bmod m) + 1$)",
        "latin_counterparts": "`CONCEPT-PRCT`, `CONCEPT-EQUIPOISE`, `CONCEPT-MATHML`, `CONCEPT-ISO80000-TYPOGRAPHY`, `CONCEPT-X3D-SCENE`, `CONCEPT-STEP-BREP`, `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`",
        "bound_carrier": (
            "Unites the **Domain-Guarded Equation Specification**, **Delta-Cancellation Identity**, **Non-Curvature Proof**, and **`mod`-Family Morphological Taxonomy**: "
            "\n  1. **Delta-Cancellation Identity (Verified Across `60,516` Cases)**: "
            "For every modulus $m \\ge 1$, integer steps $u, v \\ge 0$, and phase $h \\in \\{1, \\dots, m\\}$, the carry discrepancy $\\Gamma_m(u, v, h) := P(m; u, h) + P(m; v, h) - P(m; u+v, h)$ and step-counter $\\kappa_m(w, h) := \\lfloor(w + h - 1)/m\\rfloor$ satisfy: "
            "$$\\Gamma_m(u, v, h) = \\kappa_m(v, h) - \\kappa_m\\bigl(v,\\, \\sigma_u(h)\\bigr) \\qquad \\bigl(\\sigma_u(h) = ((u + h - 1) \\bmod m) + 1\\bigr).$$ "
            "**Proof**: $P(m; w, h)$ and $\\kappa_m(w, h)$ are identical expressions $\\lfloor(w+h-1)/m\\rfloor$. Substituting the two-step identity $\\kappa_m(u+v, h) = \\kappa_m(u, h) + \\kappa_m(v, \\sigma_u(h))$ into $\\kappa_m(u, h) + \\kappa_m(v, h) - \\kappa_m(u+v, h)$ cancels $\\kappa_m(u, h)$ identically, leaving $\\kappa_m(v, h) - \\kappa_m(v, \\sigma_u(h))$. "
            "At $u \\equiv 0 \\pmod m$, $\\sigma_u = \\mathrm{id}$ so $\\Gamma_m(u, v) = 0$; summing over all phases $h = 1..m$ gives $\\sum_{h=1}^m \\Gamma_m(u, v, h) = 0$ because $\\sigma_u$ permutes $\\{1..m\\}$; and $\\Gamma_m(u, v, h) \\in \\{-1, 0, +1\\}$ across all $(u, v)$; "
            "\n  2. **Non-Curvature & Non-Central-Bias Proof**: "
            "Because $\\Gamma_m(u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_u(h))$ is an exact finite algebraic difference on the flat cyclic set $\\{1, \\dots, m\\}$, it requires no curved manifold metric, cohomological chart, privileged central origin, or 1D source-to-destination arrow; "
            "\n  3. **Static Relation Formulation With Explicit Domain Guards**: "
            "Every mathematical assertion is stated statically (`A = B` on domain $D$, valid iff $P$ holds, unavailable when $x \\notin D$), bounding every statement explicitly by its domain of non-applicability; "
            "\n  4. **Domain-Guarded Equation Specification (`Core Equation + Common-Source Evaluation + Explicit Domain Guard + Residual Placement`)**: "
            "\n     - **Core Equation (`WHAT`)**: The value-bearing identity `LHS = RHS` stripped of radix and scale conventions; "
            "\n     - **Common-Source Evaluation (`AND`)**: Joint evaluation on the **same shared source occurrence** (never disjoint marginal products), paired with its `WHY` proof warrant; "
            "\n     - **Explicit Domain Guard**: Availability preconditions, unfilled template slot typing (`____` distinct from numeric `0`), and **Residual Placement** $\\in \\{\\mathtt{PRIOR\\text{-}COLLAPSE},\\, \\mathtt{NEXT\\text{-}SCENE},\\, \\mathtt{PHASE\\text{-}NUMERAL}\\}$ ensuring discarded coordinates are tracked explicitly; "
            "\n  5. **`mod`-Family Morphological Taxonomy (`29` Words)**: "
            "Catalogs the 29 English/technical `mod`-family words across 4 structural classes: "
            "*Core* (`mod, mode, module, modular, modulus, moduli, modulo`), "
            "*Action* (`modify, modulation, modulate, moderator, moderate, modernize`), "
            "*Form/Measure* (`model, mold, molding, molded, modality, modal, modest, modicum, modish`), and "
            "*Compound/Code* (`kmod, fmod, dmod, divmod, modp, mod2, bimodal`), "
            "indexed by `(TYPE, NATURE, BYPRODUCT, DISPLACEMENT)`."
        ),
        "bound_quotient": (
            "1. **Core Equation Projection (`WHAT`)**: Maps a Domain-Guarded Equation row to its static identity `LHS = RHS`. "
            "2. **Delta-Cancellation Projection**: Evaluates $\\Gamma_m(u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_u(h)) \\in \\{-1, 0, +1\\}$."
        ),
        "bound_section": (
            "1. **Zero-Discrepancy Section ($u \\equiv 0 \\pmod m$)**: $\\sigma_u = \\mathrm{id}_{\\{1..m\\}}$, so $\\Gamma_m(u, v, h) = 0$ for all $h$. "
            "2. **Full-Coordinate Section ($J = \\Omega$)**: Retains all observable coordinates together with explicit domain guards and residual placement."
        ),
        "bound_void": (
            "**Three Explicit Residual Placements**: "
            "Whenever a projection omits a coordinate, the retained residual is tracked explicitly in one of three places: "
            "\n  1. **`PRIOR-COLLAPSE`**: Retained in the section/projection step (`r(x; s) = x - s(q(x))` in [`RESIDUAL/RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md)); "
            "\n  2. **`NEXT-SCENE`**: Co-present in the adjacent coupled scene on the transition carrier $A_T$; "
            "\n  3. **`PHASE-NUMERAL`**: Absorbed into the local phase $h \\in \\{1..m\\}$, carry $\\kappa_m(u, h)$, or positional shift $\\beta(m, B; x)$ (`DIGIT-0`..`DIGIT-9`, `NUM-HEX-BRIDGE`, `NUM-REPTEND-RADIX`)."
        ),
        "exaptation_from_whole": (
            "1. **Why Canceling $\\kappa_m(u, h)$ Dissolves Heuristic Curvature Assumptions**: "
            "Writing $\\kappa_m(u+v, h) = \\kappa_m(u, h) + \\kappa_m(v, \\sigma_u(h))$ reduces $P(m; u) + P(m; v) - P(m; u+v)$ by elementary cancellation to the difference of one counter $\\kappa_m(v, -)$ evaluated at two phases $h$ and $\\sigma_u(h)$ on $\\{1, \\dots, m\\}$—no curved metric or external cochain machinery is needed. "
            "\n  2. **Why Domain-Guarded Equation Specifications Prevent Cross-Domain Conflation**: "
            "Requiring common-source evaluation and explicit domain guards prevents coincidental numerical matches (e.g., `6` across unrelated modulus spaces) from being misread as identities."
        ),
        "exaptation_to_siblings": (
            "Defines the Domain-Guarded Equation Specification, non-curvature delta-cancellation proof, and explicit residual-placement rules across all dossiers and atlases in `dossiers/`."
        ),
        "selective_null": (
            "1. **Delta Cancellation of $\\kappa_m(u, h)$**: In $\\kappa_m(u, h) + \\kappa_m(v, h) - (\\kappa_m(u, h) + \\kappa_m(v, \\sigma_u(h)))$, $\\kappa_m(u, h)$ cancels identically ($1 - 1 = 0$), leaving $\\kappa_m(v, h) - \\kappa_m(v, \\sigma_u(h))$. "
            "2. **Phase-Sum Annihilator**: Summing $\\Gamma_m(u, v, h)$ over $h \\in \\{1, \\dots, m\\}$ uses permutation invariance $\\sum_h \\kappa_m(v, \\sigma_u(h)) = \\sum_h \\kappa_m(v, h)$ to yield $\\sum_{h=1}^m \\Gamma_m(u, v, h) = 0$."
        ),
        "countercorollary_law": (
            "1. **Phase-Swap Antisymmetry**: Swapping $h \\leftrightarrow \\sigma_u(h)$ negates $\\Gamma_m(u, v, h) = \\kappa_m(v, h) - \\kappa_m(v, \\sigma_u(h))$ (`+1 <-> -1`), summing to zero over every orbit of $\\sigma_u$. "
            "2. **Static Specification Complement**: Every Domain-Guarded Equation pairs its core identity (`RHS = LHS` on $D$) with its explicit exclusion fence (`unavailable when x outside D`)."
        ),
        "are_oeis": "Shifted Euclidean step-counter $\\kappa_m(w, h) = P(m; w, h) = \\lfloor(w+h-1)/m\\rfloor$, cyclic phase transport $\\sigma_u(h) - 1 = (u+h-1) \\bmod m$",
        "not_oeis": "Self-canceled prefix counter $\\kappa_m(u, h) - \\kappa_m(u, h) = 0$ and identically zero phase-sum $\\sum_{h=1}^m \\Gamma_m(u, v, h) = 0$",
        "bespoke_sections": (
            (
                "5-Field Sylvester/Frobenius Auto-Namer (`30 -> 0` Collisions) & Transported Section Cocycle $O_s(m, au, ph)$",
                "\n".join(
                    [
                        "Domain-guarded `MOD` classification across $m \\in \\{2, \\dots, 128\\}$ at $b = 10$ eliminates coincidental period collisions and tracks section-change coboundaries in exact rational/integer form:",
                        "",
                        "1. **5-Field Sylvester/Frobenius Auto-Namer Resolution (`30 -> 0` Collision Groups)**: Indexing moduli $m \\in \\{2, \\dots, 128\\}$ at decimal base $b = 10$ by period $\\mathrm{ord}_{m'}(10)$ alone leaves **`30` decade-prime collision groups** (e.g., $m \\in \\{3, 9, 27\\}$ or composite factors sharing the same Carmichael order). Adjoining the generalized Sylvester/Frobenius gap invariant",
                        "   $$g_{\\mathrm{NOT}}(m, b) = \\frac{(m - 1)(b - 1) - (\\gcd(m, b) - 1)}{2}$$",
                        "   inside the 5-field signature `(gcd(m,b), ord_{m'}(b), g_NOT(m,b), Midy_antipodal_sum, unit_spine_residue)` resolves all **`30 -> 0`** collision groups injectively (`minimal interface` 5-tuple).",
                        "2. **Composite `(m = 57 = 3 x 19, b = 10)` Witness & Odd-$m$ Carry Telescoping**: At $(57, 10)$, $\\mathrm{ord}_{57}(10) = 18$, $F = 503$, and $g_{\\mathrm{NOT}} = 252$, combining the $\\bmod\\,3$ fixed spine $r_s \\equiv 1 \\pmod 3$ with the $\\bmod\\,19$ Midy half-turn $(r_s \\bmod 19) + (r_{s+9} \\bmod 19) = 19$; across every odd $m$, $\\sum_{i=0}^{m-1}(-1)^i(q(u_{r+i,s}) + q(u_{r+i+1,s})) = 2\\,q(u_{r,s})$.",
                        "3. **Transported Section Correction Cocycle (`evaluation order`)**: Fixing $\\kappa_s = s - s_{\\mathrm{can}}$ FIRST before scaling by $a$ NEXT yields $O_s(m, au, ph) = a\\,O_{\\mathrm{can}}(m, u, h) + (\\kappa_s(ph + au) - \\kappa_s(ph))/m$ across all `22,638` primary and `67,914` extended test instances.",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**5-Field Sylvester/Frobenius Auto-Namer (`30 -> 0` Collisions)**: State $g_{\\mathrm{NOT}}(m, b)$ for general $\\gcd(m, b) \\ge 1$ and explain how it resolves the `30` decimal collision groups across $m \\in \\{2..128\\}$.",
                "For any $m, b \\ge 2$, $g_{\\mathrm{NOT}}(m, b) = ((m - 1)(b - 1) - (\\gcd(m, b) - 1))/2$ (giving $252$ at $(57, 10)$ where $\\gcd(57, 10) = 1$). Pairing $g_{\\mathrm{NOT}}$ with $\\gcd(m, b)$, multiplicative period, Midy half-turn sum, and fixed-prime spine residue separates all `30` period-colliding modulus groups on $m \\in \\{2..128\\}$ down to `0` collisions.",
            ),
        ),
    },
    {
        "id": "CONCEPT-LIFECYCLE-AND-MUTUAL-NOT",
        "filename": "SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md",
        "symbol_display": "`INTRA-SLICE LIFECYCLE & COVERS` (`Opener -> Condensate -> Devolver -> Vacuum`, $\\sum D(j) = B(s)$, $W(r,n,k)$)",
        "glyphs": ("W", "Φ", "D", "B"),
        "name": "Continuous Intra-Slice Width-to-Amplitude Regime Trajectory (`Opener -> Condensate -> Residual-Decay Devolver -> Vacuum`), Five Coupled Pairs, Slice-Sum Identity $\\sum D(j) = B(s) = s\\cdot 2^{s-1}$ & Mutual-Complement Covers $W(r,n,k)$",
        "short_title": "Intra-Slice Width-to-Amplitude Trajectory, Slice-Sum Identity & Mutual-Complement Covers W(r,n,k)",
        "operator_atlas_ids": "signed suffix-prefix slice sequence $a(n) = D(\\nu; h)$, slice start & sum $B(s) = s\\cdot 2^{s-1}$, slice length $L(s) = (s+2)2^{s-1}$, multinomial block refinement $M(x)$, mutual-complement parity covers $W(r, n, k)$ ($r \\in \\{1, 2, 3\\}$), odd-syndrome walk complement $W_{\\mathrm{not}}(3, n, 2)$, three-participant cover $T(k+j, k)$",
        "primary_scenes": (
            "interaction_constitution:join_projection_order",
            "magnetic:section_independent_calibration",
            "magnetic:cycle_flux_return"),
        "greek_interlocks": "`Phi` ($\\Phi(m; u)$ continuous width-to-amplitude regime trajectory across $m = 1..s+1$), `rho` ($\\rho(u, h)$ in $m c(h) - u = h - \\rho(u, h)$), `Delta` ($D_{\\mathrm{rev}(\\nu)}(m-h) = -D(\\nu; h)$ interior cut co-annihilation)",
        "latin_counterparts": "`CONCEPT-DTT-TOPOS-GROUP-MODULE`, `CONCEPT-AT-REST-WARDING`, `CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY`, `CONCEPT-EQUIPOISE`, `LAT-W` ($W(r,n,k)$), `LAT-B` ($B(s) = s\\cdot 2^{s-1}$), `LAT-D` ($D(\\nu; h)$), `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`",
        "bound_carrier": (
            "Unites the **six structural unifications**: "
            "\n  1. **Pointwise $H/R$ Balance & Discrete-Convex Minimizer Uniqueness**: "
            "At every index $n$, with width $m = k + 1$, signed contrast $u = a(n) = D(\\nu; h)$, and unit-span section $c = \\Phi(m; u) = (c(1), \\dots, c(m))$ where $c(h) = \\lfloor(u + m - h)/m\\rfloor$ and $\\rho(u, h) = (u + m - h) \\bmod m$: "
            "$$E(c; h) := m c(h) - u = h - \\rho(u, h) \\in \\ker H_m = \\mathrm{im}\\,R_m, \\qquad \\sum_{h=1}^m c(h) = u, \\qquad \\sum_{h=1}^m (m c(h) - u) = 0,$$ "
            "and for any $y \\in H_m^{-1}(u)$, $\\sum_{1 \\le h < k \\le m}(y(h) - y(k))^2 = r(m-r) + 2m\\,k(y)$ where $k(y) = \\sum_{h=1}^m (\\binom{y(h)}{2} - \\binom{c(h)}{2}) \\ge 0$, proving $\\Phi(m; u)$ uniquely minimizes every strictly discrete-convex separable objective on $H_m^{-1}(u)$; "
            "\n  2. **Continuous Intra-Slice Width-to-Amplitude Regime Trajectory Across $m = 1 \\dots s+1$**: "
            "Within slice $s \\ge 0$ (length $L(s) = (s+2)2^{s-1}$, indices $B(s) = s\\cdot 2^{s-1}$ to $B(s+1)-1$), as width $m = k + 1$ advances from $1$ to $s + 1$, $\\Phi(m; u)$ traverses four regimes: "
            "\n     - **Stage I — Impulse & Tower Openers ($1 \\le m < |u|$)**: $\\Phi(1; s) = (s)$ concentrates slice weight into one impulse; for $1 < m < |u|$, $|c(h)| \\ge 1$ forms multi-level step towers; "
            "\n     - **Stage II — Unit-Density Condensate Threshold ($m = |u|$)**: At $u = \\pm m$, $\\Phi(m; \\pm m) = \\pm 1_m$ is completely uniform ($R_m(\\Phi(m; \\pm m)) = 0$); "
            "\n     - **Stage III — Chiral Residual-Decay Devolvers ($|u| < m \\le s, u \\ne 0$)**: $\\Phi(m; u)$ reduces to $|u|$ unit steps and $m - |u|$ zeros, chirally split into right-aligned $(0^{m-u}, 1^u)$ ($u > 0$) vs. left-aligned $((-1)^{|u|}, 0^{m-|u|})$ ($u < 0$); "
            "\n     - **Stage IV — Vacuum Tail Reset ($m = s + 1, k = s, N = 0$)**: All $s+1$ tail terms have $\\nu = (0^{s+1})$, $u = 0$, $\\Phi(s+1; 0) = 0_{s+1}$, immediately preceding slice $s+1$'s opener $a(B(s+1)) = s + 1$; "
            "\n  3. **Opposite-Category Reversal Co-Annihilation & Slice-Sum Identity ($\\sum_{j=B(s)}^{B(s+1)-1} a(j) = s\\cdot 2^{s-1} = B(s)$)**: "
            "Under composition reversal $\\mathrm{rev}(\\nu)_r = \\nu(m+1-r)$, interior cuts satisfy $D_{\\mathrm{rev}(\\nu)}(m - h) = -D(\\nu; h)$ ($1 \\le h < m$), so summing over slice $s$ cancels every proper interior cut and leaves only terminal cuts $h = m$ where $D(\\nu; m) = N = s - k$: "
            "$$\\sum_{j = B(s)}^{B(s+1)-1} a(j) = \\sum_{k=0}^s (s - k)\\binom{s}{k} = s\\cdot 2^{s-1} = B(s);$$ "
            "\n  4. **Five Coupled Opener-Devolver Pairs**: "
            "(i) Impulse Opener ($m=1$) $\\leftrightarrow$ Chiral Residual Devolver ($m > |u| \\to \\Phi(s+1; 0) = 0$); "
            "(ii) Terminal Cut ($D(\\nu; m) = N$) $\\leftrightarrow$ Reversal Interior Cut Co-Annihilation ($D_{\\mathrm{rev}(\\nu)}(m-h) = -D(\\nu; h)$); "
            "(iii) Left-Bracketed Chiral Tree (`\\mu(\\mu(a,b),c)`) $\\leftrightarrow$ Right-Bracketed Associator (`A(a,b,c)`, Pentagon Cocycle); "
            "(iv) Instantaneous Boundary Stiffness ($A$) $\\leftrightarrow$ Eliminated-Interior Memory ($M(t) = C e^{-Dt} C^T, \\int_0^\\infty M(t)dt = A - E$); and "
            "(v) Two-Group Augmentation Puncture ($\\nabla(r, f)$) $\\leftrightarrow$ Zero-Boundary Trace Identity ($\\mathrm{tr}_{V(\\mathrm{alt})}(g) - \\mathrm{tr}_{V(\\mathrm{sym})}(g) = 2f(g) - 1 - f(g^2)$); "
            "\n  5. **Mutual-Complement Incidence Covers $W(r, n, k)$ & Coproduct Peel-Away**: "
            "On $R \\subseteq I \\times J$ ($|I|=r, |J|=n$) with complements $!R_i = J \\setminus R_i$ and $!R^j = I \\setminus R^j$, the ambient box cleaves into $R \\sqcup (J_{\\mathcal F}(R)\\setminus R) \\sqcup (\\mathrm{Box}(R)\\setminus J_{\\mathcal F}(R))$, and $W(r, n, k)$ counts covers with no empty-support column ($!R^j \\ne I$) and $|R_i| = n - |!R_i| \\in k\\mathbb{Z}$ (with single-row parity count $B_2(n) = 2^{n-1} + [n = 0]$, even-parity rank-$r$ covers $W(r, n, 2)$ for $r \\in \\{1, 2, 3\\}$, full-support $k = 1$ covers $W(r, n, 1) = (2^r - 1)^n$, odd-syndrome complement walks $W_{\\mathrm{not}}(3, n, 2)$, and 3-participant cover $T(k+j, k) = 3 + \\lfloor(j+2)(2j^2+5j+4)/8\\rfloor$ for $k \\ge 2j \\ge 2$), satisfying: "
            "\n     - **Uncovered-Position Peel-Away**: $F(r, n, k) = \\sum_{j=0}^n \\binom{n}{j} W(r, j, k) \\iff W(r, n, k) = \\sum_{j=0}^n (-1)^{n-j} \\binom{n}{j} B_k(j)^r$; "
            "\n     - **Multinomial Block Refinement**: $M(x) = \\frac{n!}{\\prod_b n_b(x)!} = M(y)\\prod_{a \\in A} M(x|_a)$ for any quotient $q : B \\twoheadrightarrow A$; "
            "\n     - **Rank Pushout / Glue Identity**: $W(r + s, n, k) = \\sum_{a=0}^n \\sum_{b=n-a}^n \\binom{n}{a}\\binom{a}{n-b} W(r, a, k)\\,W(s, b, k)$; "
            "\n  6. **Formal Resolvent $K_M(t) = H_M(t)\\,\\mathrm{adj}(I - tM)$ & Reciprocal Ideals $c_i z_i = 1$**: "
            "Eliminates division by $\\det(I - tM)$ and turns rational non-vanishing domain guards into polynomial ideals."
        ),
        "bound_quotient": (
            "1. **Intra-Slice Stage & Sum Projection**: Maps slice $s$ ($L(s) = (s+2)2^{s-1}$ terms) to slice sum $\\sum_{j=B(s)}^{B(s+1)-1} a(j) = B(s) = s\\cdot 2^{s-1}$ and stage index $\\mathrm{Stage}(m, u) \\in \\{\\mathrm{I}, \\mathrm{II}, \\mathrm{III}, \\mathrm{IV}\\}$. "
            "2. **Support Projection on $I \\times J$**: Maps $R \\subseteq I \\times J$ to its covered column support $S(R) = \\{j \\in J : !R^j \\ne I\\} \\subseteq J$ of size $j = |S(R)|$."
        ),
        "bound_section": (
            "1. **Terminal Cut Section ($h = m$)**: Retains the reversal-invariant terminal cuts $D(\\nu; m) = N = s - k$ summing to $B(s)$. "
            "2. **Full-Support Cover Section ($S(R) = J, j = n$)**: Embeds covered $W(r, n, k)$ into unconstrained $F(r, n, k) = B_k(n)^r$."
        ),
        "bound_void": (
            "1. **Reversal-Cancelled Interior Cuts ($1 \\le h < m$)**: Interior cut pairs $(\\nu, h) \\leftrightarrow (\\mathrm{rev}(\\nu), m - h)$ satisfying $D_{\\mathrm{rev}(\\nu)}(m-h) + D(\\nu; h) = 0$. "
            "2. **Peeled Uncovered Columns ($J \\setminus S(R) = \\{j \\in J : !R^j = I\\}$)**: The $n - j$ uncovered columns factored out by $\\binom{n}{j}$ in $F(r, n, k) = \\sum_{j=0}^n \\binom{n}{j} W(r, j, k)$. "
            "3. **Odd-Syndrome Complement Walks ($W_{\\mathrm{not}}(3, n, 2)$)**: Walks on $I \\times J$ where at least one row has odd weight $|R_i| \\notin 2\\mathbb{Z}$."
        ),
        "exaptation_from_whole": (
            "1. **Why Interior Co-Annihilation Forces Slice Sum = Slice Start $B(s) = s\\cdot 2^{s-1}$**: "
            "Slices $0..s-1$ contain $\\sum_{t=0}^{s-1} (t+2)2^{t-1} = s\\cdot 2^{s-1} = B(s)$ entries. Inside slice $s$, every proper interior cut $1 \\le h < m$ cancels against $D_{\\mathrm{rev}(\\nu)}(m-h) = -D(\\nu; h)$, leaving $\\sum_{k=0}^s (s - k)\\binom{s}{k} = s\\cdot 2^{s-1} = B(s)$. "
            "\n  2. **Coproduct Peel-Away via Boolean Möbius Inversion**: "
            "Every $R \\subseteq I \\times J$ is the disjoint union of covered columns $S(R)$ (counted by $W(r, j, k)$) and uncovered columns $J \\setminus S(R)$ (counted by $\\binom{n}{j}$), so Möbius inversion on $2^J$ recovers $W(r, n, k)$ from $B_k(j)^r$."
        ),
        "exaptation_to_siblings": (
            "Unites the signed suffix-prefix slice sequence $a(n) = D(\\nu; h)$, linking `LAT-W` ($W(r,n,k)$), `LAT-B` ($B(s) = s\\cdot 2^{s-1}$), `LAT-D` ($D(\\nu)$), and `CONCEPT-EXP-ZETA-MU` (Boolean Möbius peel-away)."
        ),
        "selective_null": (
            "1. **Opposite-Category Interior Annihilator**: Summing $D(\\nu; h) + D_{\\mathrm{rev}(\\nu)}(m-h) = 0$ cancels all proper interior cuts $1 \\le h < m$. "
            "2. **Binomial Peel-Away Inversion**: Applying $\\sum_{j=0}^n (-1)^{n-j}\\binom{n}{j}$ to $F(r, j, k) = B_k(j)^r$ cancels all partially covered configurations $0 \\le s < n$ via $\\sum_{j=s}^n (-1)^{n-j}\\binom{n}{j}\\binom{j}{s} = [s == n]$."
        ),
        "countercorollary_law": (
            "1. **Opposite-Category Cut Reversal**: $D_{\\mathrm{rev}(\\nu)}(m - h) = -D(\\nu; h)$ for all $0 \\le h \\le m$, with $D(\\nu; 0) = -N$ and $D(\\nu; m) = +N$. "
            "2. **Chiral Devolver Symmetry**: For $|u| < m \\le s$, $\\Phi(m; +|u|) = (0^{m-|u|}, 1^{|u|})$ and $\\Phi(m; -|u|) = ((-1)^{|u|}, 0^{m-|u|})$ are exact sign-reversed reflections."
        ),
        "are_oeis": "Signed suffix-prefix slice sequence $a(n) = D(\\nu; h)$, slice start & sum $B(s) = s\\cdot 2^{s-1} = \\sum_{j \\in \\text{slice } s} a(j)$, slice length $L(s) = (s+2)2^{s-1}$, even-parity mutual covers $W(2, n, 2)$ and $W(3, n, 2)$, full-support covers $W(r, n, 1) = (2^r - 1)^n$, multinomial fiber counts $M(x)$, three-participant cover excess $T(k+j, k) - 3 = \\lfloor(j+2)(2j^2+5j+4)/8\\rfloor$",
        "not_oeis": "Odd-syndrome complement walks $W_{\\mathrm{not}}(3, n, 2)$, unconstrained single-row parity count $B_2(n) = 2^{n-1} + [n = 0]$, identically zero vacuum tail $\\Phi(s+1; 0) = 0_{s+1}$",
    },
    {
        "id": "CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY",
        "filename": "H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md",
        "symbol_display": "`H-INCIDENCE RECONSTRUCTION & MIXED DEFECT` ($H^T = Q K = S D K$, $\\Xi(u,v,w)$, $B(R \\circ p, E)$, $m p - c e = \\kappa$)",
        "glyphs": ("H", "Ξ", "B", "κ"),
        "name": "Two-Column $H$-Incidence Pair Reconstruction ($H^T = Q K = S D K$), Three-Point Mixed Defect Remainder Recovery $\\Xi(u,v,w)$, Composed Ambiguity Boundary $B(R \\circ p, E)$, Retained-Row Nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$ & Detector Covariance $m p - c e = \\kappa$",
        "short_title": "Two-Column H-Incidence Reconstruction, Mixed Defect Xi(u,v,w) & Composed Ambiguity Boundary",
        "operator_atlas_ids": "`H^T = Q K = S D K` factorization, `Xi(u,v,w)` 3-point mixed defect, `B(R o p, E)` composed ambiguity boundary, `rank(B) - rank(B|_J)` retained-row nullity, `m p - c e = kappa` detector covariance",
        "primary_scenes": (
            "interaction_constitution:linear_elimination",
            "magnetic:section_independent_calibration",
            "interaction_constitution:join_projection_order"),
        "greek_interlocks": "`Xi` (3-point mixed defect $\\Xi(u, v, w) = F(u) - F(v) + F(w) - F(u - v + w) \\in \\{-1, 0, +1\\}$), `kappa` (detector covariance $m p - c e = \\kappa$ & carry $\\kappa(j+1)$), `rho` ($-(\\rho(u,h) - \\rho(v,h))$ division-free remainder difference)",
        "latin_counterparts": "`CONCEPT-AT-REST-WARDING`, `CONCEPT-DTT-TOPOS-GROUP-MODULE`, `CONCEPT-LIFECYCLE-AND-MUTUAL-NOT`, `CONCEPT-PRCT`, `LAT-H` ($H^T = Q K = S D K$), `LAT-B` ($B(R \\circ p, E)$ & $B^\\pm(J; p, d)$), `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`",
        "bound_carrier": (
            "Unites the **five algebraic reconstruction, remainder-recovery, ambiguity-boundary, and covariance laws**: "
            "\n  1. **Two-Column $H$-Incidence Pair Reconstruction & $H^T = Q K = S D K$ (Replacing Bitwise `&` and `^`)**: "
            "Along the dyadic tower $M(j) = 2^j\\mathbb{Z}$ ($M(\\mathrm{succ}(j)) = M(j) + M(j)$), every coordinate bit is a section difference: "
            "$$H(j, u) = C\\bigl(M(\\mathrm{succ}(j));\\, u,\\, M(j)\\bigr) - C\\bigl(M(\\mathrm{succ}(j));\\, u,\\, 0\\bigr) = C\\bigl(M(j);\\, u,\\, 0\\bigr) - 2\\,C\\bigl(M(\\mathrm{succ}(j));\\, u,\\, 0\\bigr), \\qquad H^T = Q K = S D K,$$ "
            "where $Q(n, k) = C(k; n, 0) = \\lfloor n/k \\rfloor$, $S$ is prefix summation, and $D(n, k) = C(k; n, 0) - C(k; \\mathrm{pred}(n), 0) = [k \\mid n]$. "
            "For any pair $(u, v)$ at level $j$, the two-column sum $H(w, j) := H(j, u) + H(j, v) \\in \\{0, 1, 2\\}$ classifies every coordinate by pure integer incidence: "
            "`0` is jointly absent, `1` is the symmetric-difference support $k$ (where $\\Phi(2; w, j) \\in \\{(0, 1), (1, 0)\\}$ assigns the coordinate to $u$ or $v$), and `2` is the shared intersection $h$ (where $\\Phi(2; 2) = (1, 1)$ and $C(2; H(w, j), 0) = 1 = \\kappa(j+1)$ is the next-level carry); "
            "\n  2. **Three-Point Mixed Defect $\\Xi(u, v, w)$ & Division-Free Remainder-Difference Recovery**: "
            "For any step counter $F(x) = C(M; x, h)$: "
            "$$\\Xi(u, v, w) := F(u) - F(v) + F(w) - F(u - v + w) \\in \\{-1, 0, +1\\}$$ "
            "cancels all linear numerators identically ($u - v + w - (u - v + w) = 0$) and depends only on relative remainders $\\rho(x, h) = x + h - M\\,F(x)$. Summing over nonzero coset shifts recovers the remainder difference without division or `mod`: "
            "$$\\sum_{j \\in (\\mathbb{Z}/M)\\setminus\\{0\\}} \\Xi(u, v, v + j) = -\\bigl(\\rho(u, h) - \\rho(v, h)\\bigr);$$ "
            "\n  3. **Parameter-Explicit / Zero-Numeral-Subscript Formulation**: "
            "Expresses all structural identities using explicit functional slots and self-products ($x + x$, $g \\cdot g$, $I(G) \\cdot I(G)$): "
            "$u + h = m c + \\rho$, $m c - u = h - \\rho \\in \\ker H = \\mathrm{im}\\,R$; "
            "unimodular suffix basis $W(M; j, h) = [h \\ge m - j]$ and $\\sum_{j \\in \\text{slice } s} D(j) = B(s) = s\\cdot 2^{s-1}$; "
            "action-groupoid cocycle $C(M; u+v, h) = C(M; u, h) + C(M; v, \\sigma(u, h))$ and $C(M N; u, h + m t) = C(N; C(M; u, h), t)$; "
            "and group-ring weight inverse $(m+d)e(0) - J_G$ in $\\mathbb{Z}[G]$ with $I(G)/(I(G)\\cdot I(G)) \\cong G$; "
            "\n  4. **Composed Ambiguity Boundary $B(R \\circ p, E)$, Retained-Row Nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$ & Conditional Product Omissions $B^\\pm(J; p, d)$**: "
            "Under $K \\xrightarrow{p} p(K) \\xrightarrow{R} Z$, the ambiguity boundary $B(p, E) = \\exists_p(E) \\cap \\exists_p(!E)$ decomposes as: "
            "$$B(R \\circ p, E) = \\exists_R\\bigl(B(p, E)\\bigr) \\;\\cup\\; \\Bigl(\\exists_R\\bigl(\\forall_p(E)\\bigr) \\cap \\exists_R\\bigl(\\forall_p(!E)\\bigr)\\Bigr).$$ "
            "For any generator $B$ with annihilator $C B = 0$ ($\\ker C = \\mathrm{im}\\,B$), retaining anchor rows $J$ leaves nullity $\\dim \\ker(y \\mapsto (C y, y|_J)) = \\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$; for product $Y(p) = \\prod_{j \\in I} p(j)$, opposite-endpoint omissions $B^+(J; p, d) = Y(p+d) - Y(p+d|_J)$ and $B^-(J; p, d) = Y(p) - Y(p+d|_{!J})$ satisfy $\\Delta Y = B^+(J; p, d) - B^-(!J; p, d)$; "
            "\n  5. **Summation-by-Parts Pairing, Detector Covariance $m p - c e = \\kappa$, $3\\times 3$ Positivity Counterexamples & Affine Semigroup Commutator**: "
            "$E(\\nu) + E(\\nu) = (e(\\mathrm{first}) + e(\\mathrm{last}))D(\\nu, K) + \\sum_h (e(m-h) - e(\\mathrm{prev}(m-h)))D(\\nu, h)$; "
            "weighted covariance is $m p - c e = \\kappa = \\sum_{i < j} w(i)w(j)(C(i)-C(j))(E(i)-E(j))$; "
            "positive $1\\times 1$ and $2\\times 2$ principal minors ($9/25 > 0, 16/25 > 0$) need not yield $3\\times 3$ positivity ($\\det = -7/25 < 0, -3/5 < 0$); and affine layer maps $(t, (1-t)S)$ have input-independent commutator $I_{2 \\leftarrow 1} - I_{1 \\leftarrow 2} = (1-t)(1-t')(S' - S)$."
        ),
        "bound_quotient": (
            "1. **Two-Column $H$-Incidence Sum**: $H(w, j) = H(j, u) + H(j, v) \\in \\{0, 1, 2\\}$ along $M(j) = 2^j\\mathbb{Z}$. "
            "2. **Mixed-Defect Remainder Quotient**: Maps $(u, v)$ to $-\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(u, h) - \\rho(v, h)$."
        ),
        "bound_section": (
            "1. **Width-Two Unit-Span Section ($\\Phi(2)$)**: $\\Phi(2; 0) = (0, 0)$ (jointly zero), $\\Phi(2; 1) \\in \\{(0, 1), (1, 0)\\}$ (asymmetric assignment on symmetric difference $k$), and $\\Phi(2; 2) = (1, 1)$ (shared intersection $h$). "
            "2. **Full-Rank Anchor Section ($\\mathrm{rank}(B|_J) = \\mathrm{rank}(B)$)**: Forces compatibility nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J) = 0$."
        ),
        "bound_void": (
            "1. **New Collisions Created by Coarse Stage $R$**: The second term $\\exists_R(\\forall_p(E)) \\cap \\exists_R(\\forall_p(!E))$ in $B(R \\circ p, E)$, where pure $p$-fibers collide under $R$. "
            "2. **Unpinned Generator Modes ($\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$)**: Kernel directions of $B$ vanishing on anchor rows $J$."
        ),
        "exaptation_from_whole": (
            "1. **Dissolving Bitwise Operations Into $H^T = Q K = S D K$**: "
            "Because quotient table $Q(n, k) = \\lfloor n/k \\rfloor = C(k; n, 0)$ equals prefix sum $S D$ of divisibility $D(n, k) = [k \\mid n]$, dyadic tower contrast $K$ extracts every binary digit $H(j, u)$ as an integer section difference—turning bitwise `AND`, `XOR`, and carry $\\kappa(j+1)$ into width-two $\\Phi(2)$ coordinates (`0`, `1`, `2`) of $H(j, u) + H(j, v)$. "
            "\n  2. **Division-Free Remainder Recovery via $\\Xi(u, v, w)$**: "
            "Canceling linear slope across parallelogram $(u, v, w, u-v+w)$ isolates the step discontinuity whose nonzero coset sum equals $-(\\rho(u,h) - \\rho(v,h))$."
        ),
        "exaptation_to_siblings": (
            "Propagates $H^T = Q K = S D K$ pair reconstruction, $\\Xi(u,v,w)$ remainder-difference recovery, $B(R \\circ p, E)$ ambiguity composition, and $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$ compatibility nullity across all dossiers and atlases."
        ),
        "selective_null": (
            "1. **Linear Slope Cancellation in $\\Xi(u, v, w)$**: $F(u) - F(v) + F(w) - F(u - v + w)$ cancels $x / M$ (`u - v + w - (u - v + w) = 0`), leaving only the remainder coboundary. "
            "2. **Retained-Row Annihilator Nullity**: On $y \\in \\mathrm{im}(B) = \\ker(C)$, $y \\mapsto (C y, y|_J)$ has kernel dimension $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$, vanishing iff $B|_J$ has full column rank."
        ),
        "countercorollary_law": (
            "1. **Opposite-Endpoint Product Omission Involution**: $\\Delta Y = Y(p+d) - Y(p) = B^+(J; p, d) - B^-(!J; p, d)$, where $B^+(J; p, d)$ and $B^-(J; p, d)$ isolate identical cross-boundary strata from opposite endpoints. "
            "2. **Mixed-Defect Antisymmetry**: Swapping $u \\leftrightarrow v$ negates $\\sum_{j \\ne 0} \\Xi(u, v, v+j) = -(\\rho(u,h) - \\rho(v,h))$."
        ),
        "are_oeis": "Signed suffix-prefix balance sequence $a(n) = D(\\nu; h)$, Euclidean quotient table $Q(n,k) = C(k; n, 0) = \\lfloor n/k \\rfloor$ in $H^T = Q K$, divisibility incidence $D(n,k) = [k \\mid n]$ in $Q = S D$, dyadic slice sum $B(s) = s\\cdot 2^{s-1}$ and slice length $L(s) = (s+2)2^{s-1}$",
        "not_oeis": "Remainder $\\rho(u,h)=-\\sum_{j=1}^{M-1}\\Xi(u,-h,j-h)$ since $\\rho(-h,h)=0$. With $v=0$ the same recovery is relative to $\\rho(0,h)$. Next-level carry $\\kappa(j+1) = C(2; H(w,j), 0)$",
    },
    {
        "id": "CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS",
        "filename": "DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md",
        "symbol_display": "`2D SYNTAX & [8,4,4] TAXONOMY` (`1 + 3 + 4 + 4 + 3 + 1 = 16`, `3x`, $\\frac{a}{b}$, $x^k$, $x_i$, `Mask`)",
        "glyphs": ("3x", "/", "^", "_", "9999999"),
        "name": "Two-Dimensional Mathematical Syntax & `[8,4,4]` Sixteen-Codeword Constraint Taxonomy (`1 + 3 + 4 + 4 + 3 + 1 = 16`: Adjacency $3x$, Fraction Bar $\\frac{a}{b}$ with $\\kappa R = 1$, Superscript $x^k$, Subscript $x_i$ & Frame/Extension Boundaries)",
        "short_title": "Two-Dimensional Syntax & [8,4,4] Sixteen-Codeword Constraint Taxonomy (1 + 3 + 4 + 4 + 3 + 1 = 16)",
        "operator_atlas_ids": "`0000..1111` (16 `[8,4,4]` syntactic constraints across 4 categories), `1: Adjacency (3x, U+2062)`, `2: Fraction Bar (a/b, kappa*R = 1)`, `3: Superscript (x^k)`, `4: Subscript (x_i / _)`, `5: Frame & Extension Boundaries (A(r) -> A(r+1))`, `FOUNDATIONAL-UNDERSCORE`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
            "interaction_constitution:join_projection_order"),
        "greek_interlocks": "`kappa` (Curvature $\\kappa = 1/R$ in numerator) & `rho`/`R` (Radius $R = 1/\\kappa$ in denominator), `Delta` (difference across slits), `Xi` (3-point mixed defect)",
        "latin_counterparts": "`FOUNDATIONAL-UNDERSCORE`, `CONCEPT-SUBSTRATE-BLINDSPOT-AND-JARGON-CODEX`, `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`, `CONCEPT-EQUIPOISE`, `OP-UNDERSCORE-SCRIPT`, `OP-CARET`, `OP-SLASH`, `OP-COLON`, `PRES-01-ADJACENCY-3X`",
        "bound_carrier": (
            "Establishes the **Two-Dimensional Mathematical Syntax & `[8,4,4]` Sixteen-Codeword Constraint Taxonomy** (`1 + 3 + 4 + 4 + 3 + 1 = 16`): mathematical notation treats syntactic description itself as an explicit algebraic domain, mapping the 16 codewords of the extended `[8,4,4]` Hamming code (`0000..1111`) to structural operator constraints that generate the 5 spatial syntactic displacements when `[8,4,4]` punctures to `[7,4,3]` Fano locality: "
            "\n  1. **Code Puncture `[8,4,4]` $\\to$ `[7,4,3]` & Period-6 Decimal Saturation (`142857 * 7 = 999999`)**: "
            "Inside the 16-codeword `[8,4,4]` space (all nonzero codewords have Hamming weight `4`), overall parity symmetry holds uniformly. Puncturing one coordinate yields the 7-point, 7-line `[7,4,3]` Fano plane, separating local quotient/remainder cycles such as $1/7 = 0.\\overline{142857}$ ($10^k \\bmod 7 \\in \\{1, 3, 2, 6, 4, 5\\}$) until $142857 \\times 7 = 999999$ closes the period back to uniform 9s; "
            "\n  2. **The Four Classical Operator-Limitation Categories (`16` Constraints `0000..1111`)**: "
            "\n     - *Category 1 — Structural & Domain Limits*: (`1.1`) Cannot define carrier domain (`0100`); (`1.2`) Cannot originate meaning independently (`0000`); (`1.3`) Cannot generate axioms (`1000`); (`1.4`) Cannot resolve zero division $x/0$ (`0101`); "
            "\n     - *Category 2 — Semantic & Logical Limits*: (`2.1`) Cannot assign context/semantics autonomously (`1100`); (`2.2`) Cannot prove self-consistency (`1011`); (`2.3`) Cannot evaluate truth outside an invariant equation (`1110`); (`2.4`) Cannot imply causation independently (`0010`); "
            "\n     - *Category 3 — Syntactic & Precedence Limits*: (`3.1`) Cannot keep distinct types implicitly (`0011`); (`3.2`) Cannot alter 2D spatial layout rules (`0001`); (`3.3`) Cannot override structural hierarchy / `PEMDAS` (`1010`); "
            "\n     - *Category 4 — Dynamic & Approximation Limits*: (`4.1`) Cannot bridge discrete and continuous gaps without remainder (`0110`); (`4.2`) Cannot force uniform continuity automatically (`0111`); (`4.3`) Cannot compute non-computable functions (`1001`); (`4.4`) Cannot destroy information arbitrarily (`1111`); (`4.5`) Cannot guarantee exact real-world precision without measurement bounds (`1101`); "
            "\n  3. **The `1 + 3 + 4 + 4 + 3 + 1 = 16` Partition Across 5 Spatial Syntactic Displacements**: "
            "\n     - **Frame Boundary Lower (`1`: `0000`)**: Ground identity constraint (operators do not initiate information); "
            "\n     - **Displacement 1 — Adjacency ($3$: `0001..0011`, `3x` / `U+2062` Invisible Times)**: Syntactic juxtaposition binds coefficient `3` and variable `x` directly across spatial proximity without an explicit binary glyph (`0x17 ^ 0x2B ^ 0x3C = 0x00`); "
            "\n     - **Displacement 2 — Horizontal Fraction Bar ($4$: `0100..0111`, $\\frac{a}{b}$ with $\\kappa R = 1$)**: Splits numerator (counting / curvature $\\kappa$) above the bar from denominator (modulus / radius $R$) below the bar ($\\mathtt{0x4D} \\oplus \\mathtt{0x5A} \\oplus \\mathtt{0x66} \\oplus \\mathtt{0x71} = \\mathtt{0x00}$), obeying the reciprocal product $\\kappa R = 1$; "
            "\n     - **Displacement 3 — Contravariant Superscript ($4$: `1000..1011`, $x^k$)**: Displaces exponent/order/iteration degree upward off the baseline; "
            "\n     - **Displacement 4 — Covariant Subscript ($3$: `1100..1110`, $x_i$ / `_`)**: Displaces entity/occurrence index downward off the baseline without altering identity or discrete counting precision; "
            "\n     - **Frame Boundary Upper & Code Extension ($1$: `1111`)**: Conservation upper bound (information is transformed rather than destroyed), stepping in higher-width code lift $A(r) \\to A(r+1)$ with 4 open extension slots (`____`); "
            "\n  4. **Angulated Aperture Slits (`Angle A x Angle B`)**: "
            "When three boundary constraints intersect on a 3-point Fano line in `[7,4,3]`, their mutual constraints define a precise phase-locked aperture across the horizontal spatial line."
        ),
        "bound_quotient": (
            "1. **Code-to-Syntax Projection (`[8,4,4] -> [7,4,3]`)**: Maps the 16 `[8,4,4]` codewords `0000..1111` onto the `1 + 3 + 4 + 4 + 3 + 1` syntactic constraints and 5 spatial displacements. "
            "2. **Reciprocal Fraction-Bar Split ($1 \\mapsto (\\kappa, R)$)**: Splits unit scale $\\kappa \\cdot R = 1$ into numerator $\\kappa$ and denominator $R$."
        ),
        "bound_section": (
            "1. **Period-Closure Section ($7 \\times 142857 = 999999$)**: Re-embeds the 6 nonzero cyclic residues of $1/7$ back into complete `[8,4,4]` parity equilibrium. "
            "2. **Higher-Width Code Lift Section ($A(r) \\to A(r+1)$)**: Embeds the 4-bit codeword space as the prefix block of the next-width extension with 4 open bit slots."
        ),
        "bound_void": (
            "The **Negative-Space Structural Constraints (`0000..1111`)** underlying positive notation: readers observing only surface glyphs (`3x`, $\\frac{a}{b}$, $x^k$, $x_i$) omit the 16 syntactic and algebraic domain limits showing why those 2D placements are required."
        ),
        "exaptation_from_whole": (
            "1. **Why 2D Mathematical Syntax Has Exactly 5 Displacements (`1 + 3 + 4 + 4 + 3 + 1 = 16`)**: "
            "Juxtaposition `3x`, fractions $\\frac{a}{b}$, superscripts $x^k$, and subscripts $x_i$ are not arbitrary typographic ornaments—they are forced by the 16 operator constraints (`0000`: 1 lower boundary + `0001..0011`: 3 adjacency + `0100..0111`: 4 fraction bar + `1000..1011`: 4 superscript + `1100..1110`: 3 subscript + `1111`: 1 upper boundary = `16 = 2^4`). "
            "\n  2. **Palindromic Match to Pascal Row `(1, 4, 6, 4, 1)`**: "
            "Pairing `(1, 3, 4, 4, 3, 1)` merges the interior `(3 + 3 = 6)` and `(4 + 4 = 8)` symmetries with the `[8,4,4]` binomial structure of $2^4 = 16$."
        ),
        "exaptation_to_siblings": (
            "Defines the unified `1 + 3 + 4 + 4 + 3 + 1 = 16` syntactic constraint taxonomy across `dossiers/`, linking [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md), [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md), and [`CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md`](dossier://CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md)."
        ),
        "selective_null": (
            "1. **Fraction-Bar Unification ($\\kappa \\cdot R - 1 = 0$)**: Multiplying numerator $\\kappa$ and denominator $R$ cancels the fraction-bar split back to unity `1`. "
            "2. **Midy Half-Period Complement (`142 + 857 = 999`)**: Summing the two halves of `142857` eliminates local digit variation into uniform 9s (`999`)."
        ),
        "countercorollary_law": (
            "1. **Reciprocal Fraction-Bar Identity ($\\kappa = 1/R$)**: Every invariant written in terms of numerator curvature $\\kappa$ has a reciprocal form in terms of denominator radius $R$ with $\\kappa R = 1$. "
            "2. **Vertical Script Complement ($x^k \\leftrightarrow x_i$)**: Contravariant superscript (`1000..1011`) and covariant subscript (`1100..1110`) reflect across bit 2 (`0100`, the horizontal bar). "
            "3. **Boundary Complement (`0000 ^ 1111 = 1111` & `142857 + 857142 = 999999`)**: Lower identity (`0000`) and upper conservation (`1111`) are exact `[8,4,4]` bitwise complements (`0x00 ^ 0xFF = 0xFF`)."
        ),
        "are_oeis": "Unit vertical script steps $x^1, x_1$, fraction-bar floor quotient $\\lfloor n/k \\rfloor$, Euclidean remainder $n \\bmod k$, decimal repunits $R_k = (10^k - 1)/9 = 1, 11, 111, \\dots$",
        "not_oeis": "Identically zero syndrome discrepancy $0$ on unpunctured `[8,4,4]` parity codewords",
        "bespoke_sections_fn": _make_operator_16_nots_bespoke_fn(include_open_paren_anchor=True),
        "extra_nonclosure_note": (
            "Open-parenthesis enclosure anchor `'('` (`0x28 = 40`) and adjacency numeral `'3'` (`0x33 = 51`) both carry `U = 0` null case-aliasing (zero uppercase/lowercase twin), "
            "whereas `'('` pairs via `0x7F ^ 0x28 = 0x57` with uppercase `'W'` (`87`, which carries `U = 1` case aliasing `'W'/'w'` in `alphabet_encoding_return`)."
        ),
        "extra_questions": (
            (
                "**Enclosure Anchor `'('` (`0x28 = 40`) Null Case-Aliasing & `'W'` (`87`) Mirror**: Why does `'('` (`0x28 = 40`) exhibit `U = 0` null case-aliasing while pairing under `0x7F ^ c` with `'W'` (`87`)?",
                "Non-alphabetic syntax tokens such as `'('` (`0x28 = 40`) and `'3'` (`0x33 = 51`) lack an uppercase/lowercase partner, so primary case-family classification already isolates a singleton (`U = 0`). Bitwise complement `0x7F ^ 0x28 = 0x57` (`40 + 87 = 127`, bit weight `2 + 5 = 7`) maps `'('` onto `'W'` (`87`), whose letter family `'W'/'w'` carries `U = 1` case aliasing in `alphabet_encoding_return`.",
            ),
        ),
    },
    {
        "id": "CONCEPT-SUBSTRATE-BLINDSPOT-AND-JARGON-CODEX",
        "filename": "SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md",
        "symbol_display": "`BOUNDARY OBSERVABILITY & SYMMETRIC CO-INCIDENCE` (`bytes = d*q + r`, $I(f, g) = I(g, f)$, $I - I^T = 0$)",
        "glyphs": ("_", "/", "Δ", "℞"),
        "name": "Local-vs-Global Boundary Observability & Undirected File-Graph Co-Incidence (`I - I^T = 0`)",
        "short_title": "Local-vs-Global Boundary Observability & Undirected File-Graph Co-Incidence (I - I^T = 0)",
        "operator_atlas_ids": "Euclidean file-size decomposition (`bytes % d` vs. `sum`), undirected symmetric co-incidence (`I - I^T = 0`), uncentered pairwise variance (`sum_{j<k} (z_j - z_k)^2`), archival terminology translation",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:passive_storage_balance",
            "magnetic:section_independent_calibration"),
        "greek_interlocks": "`Gamma_overlap` (symmetric overlap $2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ replacing directional degrees), `rho` (byte/line remainder `bytes % d` for $d \\in \\{7, 8, 10\\}$), `kappa` (flat delta-cancellation $\\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$)",
        "latin_counterparts": "`FOUNDATIONAL-PRESENTATION`, `FOUNDATIONAL-UNDERSCORE`, `CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`, `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`",
        "bound_carrier": (
            "Formulates **Local-vs-Global Boundary Observability** and **Undirected File-Graph Co-Incidence (`I - I^T = 0`)** across the dossier substrate: "
            "\n  1. **Local-vs-Global Boundary Observability (`bytes % d` vs. Global Sums)**: "
            "Across any boundary decomposition—whether Euclidean byte sizing $\\mathrm{bytes}(f) = d\\cdot q_d(f) + r_d(f)$ ($d \\in \\{7, 8, 10\\}$) or indexed arrays $x_i$—local observation and global aggregation are structurally dual and mutually blind in isolation: "
            "\n     - **Local Limitation**: Inspecting a single file $f$, a single remainder $r_d(f) = \\mathrm{bytes}(f) \\bmod d$, or a single coordinate $x_i$ cannot observe the global quotient $q_d(f) = \\lfloor \\mathrm{bytes}(f)/d \\rfloor$, multi-point differences ($\\Delta x_i$ requires $m=2$; $\\Delta^2 x_i$ requires $m=3$), or corpus-wide co-incidence $I(f, g)$; "
            "\n     - **Global Limitation**: Inspecting only a coarse directory count $z_k$ or aggregate sum $S = \\sum_k z_k$ erases individual element addresses and internal byte structure unless coupled with centered deviations $p_k = N z_k - S = \\sum_j (z_k - z_j)$; "
            "\n     - **Joint Resolution**: Pairing `(q_d(f), r_d(f))`, uncentered pairwise differences $z_j - z_k$, and the symmetric co-incidence matrix $I(f, g) = I(g, f)$ bridges local addresses and global totals cleanly; "
            "\n  2. **Undirected File-Graph Co-Incidence (`I(f, g) = I(g, f)`, `I - I^T = 0`) Replacing Biased Radial `out_deg/in_deg`**: "
            "Measuring a document graph via hub-centered directed degrees (`out_deg` and `in_deg`) injects an arbitrary directional/radial chart bias whose net balance $\\sum (\\mathrm{out\\_deg} - \\mathrm{in\\_deg}) = 0$ merely cancels the self-injected arrow orientation. "
            "Removing that directional bias reveals the true invariant at rest: **undirected symmetric co-incidence** $I(f, g) = I(g, f) \\in \\{0, 1\\}$ (`I - I^T = 0`), two-column incidence $H(j, f) + H(j, g) \\in \\{0, 1, 2\\}$, and complementary unlinked pairs $N(\\mathfrak R) = \\{(f, g) : f \\ne g,\\; I(f, g) = 0\\}$; "
            "\n  3. **Standardized First-Principles Terminology Across Active Dossiers**: "
            "All earlier working shorthand and exploratory coinages have now been translated directly into standard first-principles mathematical terminology across every active dossier (with [`MANUAL_JARGON_AND_COINAGE_DICTIONARY.md`](dossier://MANUAL_JARGON_AND_COINAGE_DICTIONARY.md) retained strictly as an archival historical note)."
        ),
        "bound_quotient": (
            "1. **Undirected Co-Incidence & Euclidean Size Quotient**: Maps each file $f \\in V$ to its symmetric co-incidence row $I(f, -)$, byte quotient $q_d(f) = \\lfloor \\mathrm{bytes}(f)/d \\rfloor$ ($d \\in \\{7, 8, 10\\}$), and centered category deviation $p_k = N z_k - S$. "
            "2. **Symmetric Matrix Projection**: Projects any raw link adjacency $A$ onto symmetric co-incidence $I = A \\lor A^T$ with zero skew asymmetry ($I - I^T = 0$)."
        ),
        "bound_section": (
            "1. **Centered & Symmetric Atlas Section**: Embeds file identities and cross-references symmetrically ($I(f, g) = I(g, f)$) alongside zero-sum group deviations $\\sum_k p_k = 0$. "
            "2. **Exact Euclidean Byte Reconstruction**: $\\mathrm{bytes}(f) = d \\cdot q_d(f) + r_d(f)$ for all $d \\in \\{7, 8, 10\\}$."
        ),
        "bound_void": (
            "1. **Missing Context for an Isolated File (`f` alone)**: Its co-incident neighbors $\\{g \\in V : I(f, g) = 1\\}$, unlinked pairs $N(\\mathfrak R)$, and global deviation $p_k = N z_k - S$. "
            "2. **Missing Detail in Coarse Aggregates (`S = sum z_k`)**: Individual file addresses and local remainder residues $r_d(f) = \\mathrm{bytes}(f) \\bmod d$. "
            "3. **Injected Radial Arrow Construct (`out_deg` vs. `in_deg`)**: Skew-symmetric bias $A(f, g) - A(g, f)$ removed by symmetrizing co-incidence."
        ),
        "exaptation_from_whole": (
            "1. **Why Symmetrizing Co-Incidence Removes Artificial Hub/Radial Bias**: "
            "Imposing directed arrows $f \\to g$ creates `out_deg` and `in_deg` counts whose difference sums to zero solely by arrow tail/head cancellation ($+1 - 1 = 0$). Symmetrizing to $I(f, g) = I(g, f)$ eliminates that chart artifact and isolates genuine shared structure $A(\\mathfrak R)$ and its complement $N(\\mathfrak R)$. "
            "\n  2. **Bridging Local Modulo Residues and Global Totals**: "
            "Pairing local remainder $r_d(f) = \\mathrm{bytes}(f) \\bmod d$ with macro block count $q_d(f) = \\lfloor \\mathrm{bytes}(f)/d \\rfloor$ and uncentered pairwise sums $p_k = \\sum_j (z_k - z_j)$ yields lossless reconstruction without choosing a central hub."
        ),
        "exaptation_to_siblings": (
            "Connects [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md), [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md), and [`CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md`](dossier://CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md) directly to `verify_and_build_dossiers.py`."
        ),
        "selective_null": (
            "1. **Skew-Symmetric Arrow Annihilation ($I - I^T = 0$)**: Symmetrizing co-incidence $I(f, g) = I(g, f)$ annihilates directional hub/radial bias (`out_deg` vs. `in_deg`). "
            "2. **Uncentered Aggregate Cancellation**: $\\sum_{k=0}^{N-1} p_k = \\sum_{j < k} ((z_j - z_k) + (z_k - z_j)) = 0$ without picking a distinguished origin."
        ),
        "countercorollary_law": (
            "For every file $f \\in V$ and $d \\in \\{7, 8, 10\\}$, local residue $r_d(f) = \\mathrm{bytes}(f) \\bmod d$ and block quotient $q_d(f) = \\lfloor \\mathrm{bytes}(f)/d \\rfloor$ reconstruct $\\mathrm{bytes}(f) = d\\cdot q_d(f) + r_d(f)$, while over $V \\times V$, symmetric co-incidence $A(\\mathfrak R) = \\{(f,g) : I(f,g)=1\\}$ and its complement $N(\\mathfrak R) = \\{(f,g) : I(f,g)=0\\}$ partition $V \\times V$ with $I - I^T = 0$."
        ),
        "are_oeis": "Positive file/line/byte indices $1, 2, 3, \\dots$, Euclidean block quotient $\\lfloor \\mathrm{bytes}/d \\rfloor$, local byte remainder $\\mathrm{bytes} \\bmod d$, symmetric bitwise overlap $x \\mathbin{\\&} y$",
        "not_oeis": "Identically zero skew-symmetric bias $I - I^T = 0$ and zero centered deviation sum $\\sum_k p_k = 0$",
    },
    {
        "id": "CONCEPT-4096-COMPLETION",
        "filename": "IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md",
        "symbol_display": "`4096 = 2^12` (Finite Specimen Lattice, $q_{\\mathrm{sec}}$, Duquenne–Guigues Basis, $280/d$, Stella Octangula, Green's Inverse & Affine Run Lever)",
        "glyphs": ("4", "0", "9", "6", "="),
        "name": "Finite Test Specimen `4096` ($2^{12}$) & Verification Lattice (`4096-I..4096-V`, Unique $M$-Equivariant Section $q_{\\mathrm{sec}}$, `2048 + 2048` Half-Cube Split, $280/d$ Unblinder, Stella Octangula, Green's Inverse & Affine Run Lever)",
        "short_title": "Finite Specimen 4096 (2^12): Unique M-Equivariant Section q_sec, Concept Basis & Coset Sums",
        "operator_atlas_ids": "`Theorem 4096-I..V` (`completion_of_understanding.py`), Parameter-Free Continuum (`general_mathematics_continuum.py`), Eight Automated Audit Gates (Gates 1–8 in `METHODS.md`)",
        "primary_scenes": (
            "magnetic:section_independent_calibration",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`kappa` & `epsilon` (`4096 = 16^3` linear $H$-sections $\\to$ unique `1` $q_{\\mathrm{sec}}$), `Delta` (`E = S (+) Q` & coboundary defects), `Sigma_sum` (`280/d` Fourier unblinder)",
        "latin_counterparts": "`CONCEPT-GENERAL-CONTINUATION` (parameter-free continuum), `CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS` (`0xF7F`), `CONCEPT-PRCT`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-MOD`",
        "bound_carrier": (
            "Scope Notice: `4096 = 2^{12}` is an **exhaustively verifiable finite test specimen** specializing the parameter-free theory ([`CONCEPT-GENERAL-CONTINUATION`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)) at binary rank $r=3$ ($2^{r-1}-1 = r$), projective space $\\mathrm{PG}(2,2)$ ($q^r-q = 6$), and Euclidean pair $(m,b) = (7,10)$. Five discrete structures coincide at `4096` alongside four exact verification identities: "
            "\n  1. **`Theorem 4096-I` ($16^3 = 4096$ Linear `[7,4,3]` $H$-Sections $\\to$ Unique $q_{\\mathrm{sec}}$)**: All linear syndrome sections $s : \\mathbb{F}_2^3 \\hookrightarrow \\mathbb{F}_2^7$ ($H_{\\mathrm{cyc}} \\circ s = \\mathrm{id}$), collapsing under cyclic difference equivariance $M(s(u)) = s(A(u))$ to the unique weight-4 section $q_{\\mathrm{sec}}$; "
            "\n  2. **`Theorem 4096-II` ($2^{12} = 4096$ 12-Axis Formal Concept Closures)**: Power set of the 12-row Kernel Specification card, characterized by a 16-rule Duquenne–Guigues canonical implication basis (`2048` attained + `2048` globally unattained subsets); "
            "\n  3. **`Theorem 4096-III` ($16 \\times 256 = 4096$ `[8,4,4]` Coset-Byte Arena)**: 16 Extended Hamming cosets paired with 256 8-bit states; "
            "\n  4. **`Theorem 4096-IV` ($16^3 = 4096$ 3-Operator Benches & $64^2 = 4096$ Core-ASCII Pairs)**: Inline triple compositions (`784` idempotent zero-residual vs. `3312` staggered offset-residual) and printable `0x20..0x5F` pair intertwiners; "
            "\n  5. **`Theorem 4096-V` (`lcm(3, 4, 6) = 12` $\\implies 2^{12} = 4096$)**: Alignment of `[7,4,3]`, `[8,4,4]`, and period-6 decimal cycle `[10,6,4]`; "
            "\n  6. **Four Structural Bridges**: "
            "(a) **Reciprocal $280/d$ Fourier Unblinder** on $W = (1, 4, 2, 8, 5, 7)$ yielding $(280, 70, 140, 35, 56, 40)$, breaking Midy's $9$-complement symmetry (`[315, 126, 180]`) so all Fourier modes remain invertible; "
            "(b) **Stella Octangula Cubic Identity** $W = (U^3 - U)/24 \\in \\mathbb{Z}$ for every odd integer $U \\ge 1$; "
            "(c) **Centered Discrete Green's Inverse** $G(s)_{r,h} = \\min(r, h)(s - \\max(r, h))/s$ whose exact inverse is the $(s-1) \\times (s-1)$ Dirichlet Laplacian $L_D$ ($G(s) \\cdot L_D = I_{s-1}$); and "
            "(d) **Affine Run Lever** $x_{t+1} = (m_t x_t + c_t)/w_t$ satisfying $W x_L = M x_0 + C$ and $(Z - C) - (W - M) = 0$ (where $z_t = w_t - m_t$ tracks unit-fixed offset)."
        ),
        "bound_quotient": (
            "1. **Equivariance Quotient (`4096 -> 1`)**: Filtering all `4096` linear $H$-sections by cyclic difference equivariance $M(s(u)) = s(A(u))$ isolates the **unique (`1`)** weight-4 section $q_{\\mathrm{sec}}$ (`0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C`), splitting the 64 even-weight words as $E = S \\oplus Q$ (`64 = 8 x 8`). "
            "2. **Galois Closure Quotient (`J -> J''` on $2^{12} = 4096$)**: Maps every attribute subset $J \\subseteq \\Omega_{12}$ onto its closed Formal Concept intent $J''$ via the canonical Duquenne–Guigues basis."
        ),
        "bound_section": (
            "1. **Unique Equivariant Section $q_{\\mathrm{sec}} : \\mathbb{F}_2^3 \\hookrightarrow Q \\subset E$**: Satisfies $H_{\\mathrm{cyc}}(q_{\\mathrm{sec}}(u)) = u$, $q_{\\mathrm{sec}}(u \\oplus v) = q_{\\mathrm{sec}}(u) \\oplus q_{\\mathrm{sec}}(v)$ (`0` carry defects), and $M(q_{\\mathrm{sec}}(u)) = q_{\\mathrm{sec}}(A(u))$. "
            "2. **Seven Verification & Clarity Gates (Gates 1–7)**: Grounds claims across finite carriers in hand-checkable micro-tables, explicit negative/domain-scope typing, worked self-checks, balanced headers, distinct Witness 2 values across reference vs. alias rows, and clean standard prose."
        ),
        "bound_void": (
            "1. **Gauge Difference $g(u) = e_{\\min}(u) \\oplus q_{\\mathrm{sec}}(u) \\in K_{\\mathrm{cyclic}}$**: Separates the linear equivariant section $q_{\\mathrm{sec}}$ (`0` additive defects) from the minimum-weight leader $e_{\\min}$ (`21` Fano coboundary defects across all `7` lines). "
            "2. **Domain-Extension Scope Guard ($K \\hookrightarrow K'$)**: The count `4096` arises solely at $r=3, |\\Omega|=12$; lifting to arbitrary $\\mathrm{PG}(r-1,q)$ or unbounded Euclidean domains exits `4096` cleanly (`general_mathematics_continuum.py`)."
        ),
        "exaptation_from_whole": (
            "1. **Why Linearity + Difference Equivariance Isolates `1` Section Out of `4096` (`Theorem 4096-I`)**: "
            "Any two linear sections $s, s'$ differ by $g = s \\oplus s' : \\mathbb{F}_2^3 \\to K_{\\mathrm{cyclic}}$. Equivariance forces $M(g(u)) = g(A(u))$ for fixed-point-free $A \\in \\mathrm{GL}(3,2)$ of order 7. Since $\\ker(M) \\cap K_{\\mathrm{cyclic}} = \\{0, \\mathbf{1}_7\\}$ has order 2 while nonzero $A$-orbits have size 7, $\\mathrm{im}(g) \\cap \\ker(M) = \\{0\\}$, forcing $g = 0$. "
            "\n  2. **Why `4096` Is a Finite Specimen Rather Than a Foundation**: "
            "Weight-3 parity-kernel supports form a symmetric $2$-$(N, 3, q-1)$ design **only** when $q^r - q = 6$, which holds solely for binary Fano $\\mathrm{PG}(2,2)$ (`(q,r)=(2,3)`) and ternary tetrahedron $\\mathrm{PG}(1,3)$ (`(q,r)=(3,2)`). Likewise $b - m = \\log_2(m+1) = (m-1)/2$ isolates $(7,10)$ at $r=3$. Treating `4096` as a specimen preserves exhaustive verification here while freeing parameter-free generalizations. "
            "\n  3. **Seven Verification & Clarity Gates (Gates 1–7)**: "
            "Every dossier certifies a hand-checkable micro-table + plain-language explanation (`Gate 1`), Formal Concept coordinate + domain-extension scope guard (`Gate 2`), split-exact + 8-way negative/scope typing (`Gate 3`), worked 60-second verification questions (`Gate 4`), balanced delimiters (`Gate 5`), distinct Witness 2 outputs for reference vs. alias pairs (`Gate 6`), and clean standard prose (`Gate 7`)."
        ),
        "exaptation_to_siblings": (
            "Provides an exhaustively enumerated finite test bench complementing [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md), [`README.md`](dossier://README.md), and [`METHODS.md`](dossier://METHODS.md)."
        ),
        "selective_null": (
            "1. **Linear-Section Coboundary Nulling**: Every linear $H$-section satisfies $\\delta s(u, v) = s(u) \\oplus s(v) \\oplus s(u \\oplus v) = 0$ identically across all $64$ pairs. "
            "2. **Centered Discrete Green's Inverse & Affine Run Lever**: $G(s) \\cdot L_D = I_{s-1}$ ($G(s)_{r,h} = \\min(r,h)(s - \\max(r,h))/s$) and $(Z - C) - (W - M) = 0$ on multi-step affine runs $W x_L = M x_0 + C$ across arbitrary lengths $s$."
        ),
        "countercorollary_law": (
            "**Half-Cube `2048 + 2048 = 4096` Split & Three-Chart Intersection**: "
            "(1) Across $\\mathcal{P}(\\Omega_{12})$, `2048` attained closures (`A7 = 0`) and `2048` globally unattained subsets (`A7 = 1`) pair via bit-7 flip (`mask ^ 0x080`). "
            "(2) Across $\\mathbb{F}_2^7$, Standard, Workspace `(0x55, 0x66, 0x78)`, and Cyclic `(0x17, 0x2D, 0x4B)` charts intersect in `SHARED_733_CORE = {0, 25, 45, 52, 75, 82, 102, 127}`."
        ),
        "are_oeis": "Signed suffix-prefix slice sequence $a(n) = D(\\nu; h)$, Euclidean floor-quotient staircase $\\lfloor n/k \\rfloor$, divisibility incidence $[k \\mid n]$, dyadic slice sum $B(s) = s\\cdot 2^{s-1}$, Hamming `[7,4,3]` / `[8,4,4]` coset weight enumerators, dyadic powers $2^n$ ($2^{12} = 4096$)",
        "not_oeis": "Euclidean remainder $n \\bmod k$ paired with floor quotient, identically zero linear-section carry defects $\\delta q_{\\mathrm{sec}}(u, v) = 0$",
        "bespoke_sections": (
            (
                "Extended Hamming `[8,4,4]` Ternary Coset-Sum Theorem & Six-Way `4096` Specimen Bridge",
                "\n".join(
                    [
                        "Verified in [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) (Pillar 8), for every dyadic length $L = 2^r \\ge 4$, the Extended Hamming code $[L, L - 1 - \\log_2 L, 4]$ partitions $\\{0, 1\\}^L$ ($2^L$ words) into $2 L$ cosets $C_{p, s}$ ($p \\in \\{0, 1\\}$ parity, $s \\in \\{0..L-1\\}$ syndrome), and every ternary coset sum $\\Sigma_{p, s} = \\sum_{v \\in C_{p, s}} 3^{\\mathrm{wt}(v)}$ is given in closed form by $K = (-8)^{L/2}$:",
                        "",
                        "$$2 L \\sum_{v \\in C_{p, s}} 3^{\\mathrm{wt}(v)} = \\begin{cases} 2^L(2^L + 1) + (2 L - 2)(-8)^{L/2}, & (p, s) = (0, 0), \\\\ 2^L(2^L + 1) - 2(-8)^{L/2}, & p = 0,\\; s \\ne 0, \\\\ 2^L(2^L - 1), & p = 1. \\end{cases}$$",
                        "",
                        "At $L = 8$ (`[8, 4, 4]` code), $\\{0, 1\\}^8$ (`256` words) splits into `16` cosets (`16 * 256 = 4096`), and the Walsh-MacWilliams spectral constant equals **`K = (-8)^{8/2} = 4096`** identically, giving:",
                        "- **Code coset $(0, 0)$ (`1` coset of `16` codewords)**: $\\Sigma_{0, 0} = (256 \\cdot 257 + 14 \\cdot 4096)/16 = 7696 = 3^0 + 14 \\cdot 3^4 + 3^8$, with excess above $3^8 = 6561$ equal to **$7696 - 3^8 = 1135 < 4096$**;",
                        "- **Even non-code cosets $(0, s \\ne 0)$ (`7` cosets)**: $\\Sigma_{0, s} = (256 \\cdot 257 - 2 \\cdot 4096)/16 = 3600$;",
                        "- **Odd-parity cosets $(1, s)$ (`8` cosets)**: $\\Sigma_{1, s} = (256 \\cdot 255)/16 = 4080$;",
                        "- **Global Partition Sum**: $7696 + 7 \\cdot 3600 + 8 \\cdot 4080 = 7696 + 25200 + 32640 = 65536 = 4^8 = (1 + 3)^8$.",
                        "",
                        "| `4096` Manifestation | Factorization | Defining Finite Specimen Theorem |",
                        "|---|---|---|",
                        "| **`Theorem 4096-I` (Linear $H$-Sections)** | $16^3 = 4096$ | All linear right-inverses $s : \\mathbb{F}_2^3 \\hookrightarrow \\mathbb{F}_2^7$ of `[7,4,3]`; cyclic difference equivariance singles out `1` unique $q_{\\mathrm{sec}}$ |",
                        "| **`Theorem 4096-II` (Concept Closures)** | $2^{12} = 4096$ | 12-axis Formal Concept Lattice (`2048` attained + `2048` unattained subsets; 16-rule Duquenne-Guigues basis) |",
                        "| **`Theorem 4096-III` (`[8,4,4]` Coset Arena)** | $16 \\times 256 = 4096$ | `16` cosets of `[8,4,4]` across `256` bytes; ternary coset sums controlled by $K = (-8)^{8/2} = 4096$ ($\\Sigma_{0,0} = 7696$, $7696 - 3^8 = 1135 < 4096$) |",
                        "| **`Theorem 4096-IV` (Operator & ASCII Benches)** | $16^3 = 64^2 = 4096$ | `784` idempotent + `3312` staggered 3-operator benches and `64 x 64` printable Core-ASCII (`0x20..0x5F`) pairs |",
                        "| **`Theorem 4096-V` (Code-Tower Period Lock)** | $2^{\\mathrm{lcm}(3,4,6)} = 2^{12} = 4096$ | Joint alignment of `[7,4,3]` ($r=3$), `[8,4,4]` ($d=4$), and period-6 decimal `[10,6,4]` |",
                        "| **`Chiral Turyn Golay [24,12,8]`** | $16^3 = 2325 + 1771 = 4096$ | Opposite-chirality `[8,4,4]` subcodes (`1+x+x^3` vs. `1+x^2+x^3`) glued via $(a\\oplus x, b\\oplus x, a\\oplus b\\oplus x)$ yield `4,096` self-dual Golay words (`759` octads; `2,325` $\\le 3$-bit spheres + `1,771` $M_{24}$ sextets), paired with `8/8` pin-localized $C_{\\mathrm{pin}}^2 = -I_{256}$ |",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Extended Hamming `[8,4,4]` Ternary Coset Sums via `K = (-8)^4 = 4096`**: For $L = 8$, evaluate the ternary weight sum $\\sum_{v \\in C_{0,0}} 3^{\\mathrm{wt}(v)}$ on the `[8,4,4]` code coset and verify $7696 - 3^8 < 4096$.",
                "At $L = 8$, $2^L = 256$, $2L = 16$, and $K = (-8)^{8/2} = 4096$. The `(0, 0)` code coset sum is $(256 \\cdot 257 + 14 \\cdot 4096)/16 = (65792 + 57344)/16 = 7696$ (matching $3^0 + 14 \\cdot 81 + 6561 = 7696$), so $7696 - 3^8 = 7696 - 6561 = 1135 < 4096$, while the `7` even non-code cosets sum to `3600` each and the `8` odd cosets sum to `4080` each ($7696 + 25200 + 32640 = 65536 = 4^8$).",
            ),
            (
                "**Chiral Turyn Extended Golay `[24,12,8]` (`4,096 = 2,325 + 1,771`) & Symplectic Pin Repair**: How does three-block `(a ⊕ x, b ⊕ x, a ⊕ b ⊕ x)` Turyn glue lift `[8,4,4]` to `4,096` Golay `[24,12,8]` codewords, and how do its `4,096` syndromes partition?",
                "Gluing $(a \\oplus x,\\, b \\oplus x,\\, a \\oplus b \\oplus x)$ with $a, b$ in cyclic `[8,4,4]` (`1 + x + x^3`) and $x$ in reciprocal `[8,4,4]` (`1 + x^2 + x^3`, intersecting only in `{0x00, 0xFF}`) builds all $16^3 = 4{,}096$ self-dual `[24,12,8]` words (`{0:1, 8:759, 12:2576, 16:759, 24:1}`) with $O(1)$ recovery $x = Y_0 \\oplus Y_1 \\oplus Y_2$. Its $2^{12} = 4{,}096$ syndromes partition into $\\binom{24}{0} + \\binom{24}{1} + \\binom{24}{2} + \\binom{24}{3} = 2{,}325$ uniquely decodable $\\le 3$-bit error spheres plus $4{,}096 - 2{,}325 = 1{,}771$ weight-4 $M_{24}$ sextet cosets (`6` disjoint tetrads tiling `24` coordinates per coset), while replacing global weight parity on $\\mathbb{F}_2^8$ by parity-pin bit $(w \\gg \\mathrm{pin}) \\mathbin{\\&} 1$ restores $C_{\\mathrm{pin}}^2 = -I_{256}$ across all `8` pins.",
            ),
        ),
    },
    {
        "id": "CONCEPT-GENERAL-CONTINUATION",
        "filename": "GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md",
        "symbol_display": "`(m, b, q, r, \\Omega, \\Phi_m, \\kappa_s, \\beta_f, D_r f)` — Parameter-Free Continuation",
        "glyphs": ("Q", "P", "R", "S", "H"),
        "name": "Parameter-Free Mathematics of Symbols, Spaces Between, and Transition Residuals — Direct Continuation of Classical & Modern Mathematics",
        "short_title": "Parameter-Free Mathematics of Symbols, Spaces Between, and Transition Residuals",
        "operator_atlas_ids": "`general_mathematics_continuum.py` (Pillars 1–12), `GENERAL_CONTINUATION_CERTIFICATE.json`, Euclidean / Semigroup / Cohomology / Bockstein / `PG(r-1,q)` & Dirichlet Green's Unit-Trace / Divided-Difference / Lever-Semigroup-Coset / Non-Von-Neumann Stream & `GF(8)` Dual-Moment / Dispersive-Gravitational-2-Jet-SI-Quantum / Non-Abelian-Holonomy-Polarized-Horn-Mobius-Golay24 / Prime-Constants-Ideal-Splitting-Lenses Bridges",
        "primary_scenes": (
            "interaction_constitution:linear_elimination",
            "magnetic:section_independent_calibration",
            "interaction_constitution:alphabet_encoding_return"),
        "greek_interlocks": "`Phi_m` (phase-cleave profile), `kappa` (section 2-cocycle), `Xi` (ternary heap defect), `beta_f` (Bockstein saturation torsion), `Gamma` (Euler–Maclaurin & difference cancellation)",
        "latin_counterparts": "`CONCEPT-4096-COMPLETION` (finite specimen bench), `MOD`, `FOUNDATIONAL-Q`, `FOUNDATIONAL-R`, `RESIDUAL`, `OFFSET`, `NOMINAL`, `PRESENTATION`",
        "bound_carrier": (
            "Unbounded & arbitrary-parameter mathematical domains verified directly in [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py): "
            "(1) Euclidean domains $\\mathbb{Z}, \\mathbb{Q}[x]$ without declared moduli and rational torus flows $(\\mathbb{T}^2, b/m)$ for arbitrary $(m, b)$; "
            "(2) Numerical semigroups $\\langle m, b \\rangle$ ($\\gcd(m,b)=1$), generalized floor/ceil ladders ($\\gcd(m,b) \\ge 1$), unconstrained $k$-arrays, and arbitrary-$N$ circular convolutions for all nonzero multipliers $\\lambda \\in \\mathbb{R} \\setminus \\{0\\}$; "
            "(3) Abelian and non-abelian group extensions $0 \\to K \\to E \\rightleftarrows Q \\to 0$, Elhamdadi–Saito–Zappala ternary heaps, noncommuting matrix words $(S, D, R = D - S)$, and the rank-free bit chart $H_\\infty$ over arbitrary signed integers; "
            "(4) Integral lattices $M: \\mathbb{Z}^n \\to \\mathbb{Z}^m$ (Bockstein $p$-torsion), prime-power lifts $p^{k+1}$, and projective spaces $\\mathrm{PG}(r-1, q)$ over all prime powers $q$ and ranks $r \\ge 2$; "
            "(5) Centered discrete Dirichlet Green's kernel $C(s)^2 = \\frac{s}{2}T(s)$ ($2s\\,T_+(s)^{-1} = (I+J)L_{s-1} \\in \\{-1..3\\}$ for $s \\ge 3$, universal $\\operatorname{tr}(T_+(s)^{-1}) = 1$), $N=16$ dyadic $8+4+2+1=15$ opposed-channel integer orbit return, commutative-ring divided differences $D_r f(X_0..X_r)$, Petersen $\\mathrm{SRG}(10,3,0,1)$ projectors, and systems bridges (multiply-free $\\mathrm{GF}(2^3)$ bit-plane contraction, zero-outlier `.rxp13` per-row IEEE-754 exponent winding, RNS ALUs); "
            "(6) 2-adic complement-transfer $n(z) = -1 - z$, zero-mass affine run couples ($\\sum \\mu = 0, \\sum C = L \\cdot 4^{L-1}$), Three-Rulers double semigroup-gap descent, closed-form front mod-3 carry $\\xi = ((-1)^m(u_s+1))\\bmod 3$, shared Bézout unwrapped wrap count $K(r) = \\lfloor U_r/W\\rfloor = \\lfloor V_r/M\\rfloor$ on $\\mathcal{F}_m$, the All-Splits Return Equation ($\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$), $> 5/16$ uncrossed scale-weight escape, and the Four-Way Pinch ($\\mu \\ge k+1,\\; \\mu \\ge 2^d,\\; 6\\mu^2 > W,\\; (W-2)\\mu > 6S_k$); "
            "(7) Non-Von-Neumann `1.000x` `[8,4,4]` `EpochInverse` stream transducers ($Y_t = W_t \\oplus P_{t-1}$ via `0x9655330F`), `4096` nibble-triangle borrow 2-cocycle hinge partition $R(a,b,c) = (a\\oplus b)\\mathbin{\\&}(b\\oplus c)$, table-free $\\mathrm{GF}(8)\\times\\mathrm{GF}(8)$ dual-moment 256-byte bijection & Mattson–Solomon trace ALUs, chiral coset multipliers, `WAY`-bit folded RoPE extrapolation, exact rational barycentric KV eviction, and `(7, 93, 120)` 3-body sphere packing (`NAX8 = 192`); "
            "(8) Dispersive-gravitational scaling sieve $(\\partial_\\omega - \\omega^{-1})\\omega^p = (p-1)\\omega^{p-1}$ & spectral-vs-rate column separation, exact 2-jet curved-chart acceleration inversion $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$ & 7-term $\\Delta(AYF)$, 7-axis SI unimodular $\\hbar$-elimination, dynamic `K_2 vs K_8` Schur memory separation, infinite-Fock Bose–Fermi stabilizer syndrome equivalence $\\Pr_B(Hn\\equiv s) = \\Pr_F(H\\varepsilon\\equiv s)$, and contragredient-invariant 4-qubit `256 = 136 + 120` symplectic Paulis; "
            "(9) Sparse cographic cut-distance $d_{\\min}(\\ker_{\\mathbb{Q}} C_{\\mathrm{fund}}) = \\lambda(G)$ fault decoding & float-free Cayley $\\mathrm{SO}(3,\\mathbb{Q})$ abelian-blind gauge holonomy, complement-polarized zero-hallucination Horn closure $\\iota(x)=(x,\\mathbf{1}_n\\oplus x)$ & $2\\times 2$ Berkson collider minors ($\\Delta = \\det H$), 1-step 3-trial $\\mathrm{PGL}_2(\\mathbb{Q})$ projective Möbius cross-ratio, tropical $(\\min,+)$ convex-hull tie-crease roots, schedule-confluent Knaster–Tarski cyclic fixpoints, Asymmetric Operator Equipoise, apposed remainders $V(x)+V_{\\mathrm{app}}(x)=x$, and Chiral Turyn Golay `[24,12,8]` (`4,096 = 2,325 + 1,771`); "
            "(10) Prime constants & Dedekind–Kummer number-field `PrimeIdeal` splitting (including Kummer's 1847 valuation reagent $\\beta_i$ and Dedekind's 1878 cubic $x^3+x^2-2x+8$ at essential index divisor $p=2$), cyclotomic valuations $v_p(\\Phi_n(b))$ & weighted wall incidence, top-prime peeling inverse of Euler's reciprocal mass $M(S) = \\prod \\frac{p}{p-1}$, $q$-ary Hamming–divisor contact $\\{(2,3),(13,2),(25,2)\\}$, unit-group order census $T(n,k)$ & prime-delta bridge $D(p,k)$, Cornacchia $169x^2+9y^2$ torus-lens partition, exact floor/ceiling partition $\\mathbb{Z} = \\mathrm{Im}(f)\\sqcup\\mathrm{Im}(c)$, torus hyperbolic unitarity $\\frac{169}{160}-\\frac{9}{160}=1$, and rank-`2 -> 3 -> 4` parity stratification + $p=17$ cross-polytope sphere alignment."
        ),
        "bound_quotient": (
            "Every **symbol** or observable acts as a projection $q : K \\twoheadrightarrow I$ that omits internal fiber multiplicity while exposing exact invariants: "
            "Euclidean continued-fraction steps ($r_{k-1} = q_k r_k + r_{k+1}$), Apéry semigroup coordinates $q(x) = \\lfloor bx/m \\rfloor$, phase-cleave profiles $\\Phi_m(u)(h) = \\lfloor (u+h)/m \\rfloor$ conserving $\\sum_h \\Phi_m(u)(h) = u$, Galois concept closure $J \\mapsto J''$, and Schur complement elimination $K_{\\mathrm{eff}} = K_{bb} - K_{bi} K_{ii}^+ K_{ib}$."
        ),
        "bound_section": (
            "Any right-inverse choice $s : I \\hookrightarrow K$ ($q \\circ s = \\mathrm{id}$) selects concrete representatives (continued-fraction convergents, unit-span convex profiles $\\Phi_m(u)$, Fano/projective coset leaders, coordinate frames). Switching sections $s \\mapsto s'$ preserves intrinsic physics/combinatorics while shifting representations by exact coboundaries."
        ),
        "bound_void": (
            "**The Spaces Between & Transition Residuals Accomplish Work**: "
            "(1) **Spaces between symbols** ($\\mathcal{G}(m, b)$ numerical semigroup gap sets of genus $((m-1)(b-1)-(\\gcd-1))/2$, excised diagonals $A(5,5)=14$, unattained joint marginal pairs $N(\\mathfrak R)$, torsor/flex fibers) determine observability and reconstruction width via clutter-blocker duality $b(b(\\mathcal{M})) = \\mathcal{M}$. "
            "(2) **Transition residuals** (1-cocycles $\\omega_s$, 2-cocycles $\\kappa_s$, heap defects $\\Xi_F$, Duhamel zippers $R_{u \\gg v} = R_v D_u + S_v R_u$, Bockstein saturation classes $\\beta_f(\\bar{a}) = f(a)/p \\bmod \\operatorname{im}_{\\mathbb{Z}}(f)$) preserve topological winding and interior variation even when endpoint residuals vanish."
        ),
        "exaptation_from_whole": (
            "**Direct Continuation of Classical & Modern Mathematics**: "
            "(1) **Euclid, Gauss & Foster–Cauer Network Synthesis**: Unbounded Euclidean remainder ladders over $\\mathbb{Z}$ and $\\mathbb{Q}[x]$ peel one quotient/pole per step without hardcoding a fixed finite modulus; Stern–Brocot paths give torus geodesic closure $\\Delta_{\\mathrm{close}}(m,b) = -\\lfloor (m-1)b/m \\rfloor$. "
            "(2) **Sylvester, Frobenius, Apéry & Szegő**: Arbitrary $(m,b)$ generalized genus & reciprocity, multiplier shear invariance ($b \\mapsto b+hm$), Irwin–Hall continuum limits ($m \\to \\infty$), and monotone-mask Fourier rank $N - \\gcd(N, \\{j : \\Delta_j > 0\\}) + 1$ across all $\\lambda \\ne 0$. "
            "(3) **Eilenberg–MacLane, Schreier & Elhamdadi–Saito–Zappala**: Sectioned-epimorphism cocycles, origin-free heap defects $\\Xi_F$, Stasheff associahedra $K_n$, and noncommutative Duhamel zippers. "
            "(4) **Smith Normal Form, Bockstein & Fermat Quotients**: Integral-vs-rational saturation torsion $\\beta_M$ and prime-power lift decoupling threshold $k \\le v_p(W)$. "
            "(5) **Carl de Boor Divided Differences & Schur/Mori–Zwanzig**: Division-free symmetric $D_r f(X_0..X_r)$ over commutative rings (handling coalesced nodes without dividing by zero) and exact block memory kernels. "
            "(6) **Systems & Hardware Impact**: Zero-multiply $\\mathrm{GF}(2^3)$ bit-plane contraction (`sum_k x_k V[m_k] = sum_j V[j] sum_{m_k=j} x_k`), lossless exponent-winding weight packing, zero-division RNS ALUs, and self-synchronizing protocols ($\\oint \\Delta = 0$). "
            "(7) **Complement-Transfer, Closed-Form Front Carry, Shared Bézout Wrap & Four-Way Pinch (Pillar 8)**: Moving half of the even member of $\\{x, -1-x\\}$ derives $3 = 2 - (-1)$ and $+1 = -(-1)$, double semigroup-gap membership ($C \\notin \\langle M, \\mu\\rangle \\iff C \\notin \\langle W, \\mu\\rangle$) characterizes run drop $\\Delta \\ge 1$, the front mod-3 carry closes as $\\xi = ((-1)^m(u_s+1))\\bmod 3$, unwrapped first-crossing pairs share integer wrap count $K(r) = \\lfloor U_r/W\\rfloor = \\lfloor V_r/M\\rfloor$, every interior cut $r = a b$ yields $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$, $> 5/16$ scale weight escapes on the uncrossed tree, and all $k \\ge 2$ satisfy the Four-Way Pinch (whole-class clearance verified through $m \\le 45$ and trajectories through $\\lvert x\\rvert \\le 2^{40}$; global termination above $2^{40}$ remains open). "
            "(8) **Non-Von-Neumann Stream Transducers, Dual-Moment $\\mathrm{GF}(8)$ Bijection, Dirichlet Green's Kernel & Physics/Quantum QEC (Pillars 5, 9–10)**: Centered discrete Dirichlet Green's kernel $C(s)^2 = \\frac{s}{2}T(s)$ with universal unit-trace inverse $\\operatorname{tr}(T_+(s)^{-1}) = 1$, `1.000x` `[8,4,4]` `EpochInverse` stream carriers (`O(1)` 2-byte page random access), `4096` borrow 2-cocycle hinge partition, table-free $\\mathrm{GF}(8)\\times\\mathrm{GF}(8)$ dual-moment 256-byte bijection, dispersive-gravitational $(\\partial_\\omega - \\omega^{-1})$ column separation & 2-jet curved-chart acceleration inversion, 7-axis SI $\\hbar$-elimination, and exact infinite-Fock Bose–Fermi stabilizer syndrome equivalence."
        ),
        "exaptation_to_siblings": (
            "Elevates every finite specimen in [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md), [`README.md`](dossier://README.md), and [`METHODS.md`](dossier://METHODS.md) into a unified parameter-free architecture verified across all 12 pillars in [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py)."
        ),
        "selective_null": (
            "1. **Multiplier-Shear Invariance**: Shifting $b \\mapsto b + h m$ leaves $(b x) \\bmod m$ and $E = m Q - (b-1)\\Sigma$ strictly invariant ($\\Delta E = 0$). "
            "2. **Law of Perfect Apposition**: Divisibility flat-sets satisfy $\\operatorname{flat}(x) \\cap \\operatorname{flat}(S - x) = \\operatorname{flat}(x) \\cap \\operatorname{flat}(S)$ across integers and polynomial rings without importing external frames. "
            "3. **Composite Phase Nesting & Zero-Boundary Zippers**: $\\Phi_{mn}(u)(h+mk) = \\Phi_n(\\Phi_m(u)(h))(k)$ nulls inner remainders across outer steps, while noncommuting Duhamel zippers retain nonzero interior variation even when endpoint defect $R_{ab} = 0$."
        ),
        "countercorollary_law": (
            "**Finite Specimens Inside the Continuum**: `(7,10)` ($42 = 7\\cdot \\mathrm{ord}_7(10)$), $\\mathrm{PG}(2,2)$ ($[7,4,3]_2$), $\\mathrm{PG}(1,3)$ ($[4,2,3]_3$), and `4096` ($2^{12}$) emerge as compact, human-inspectable boundary intersections inside arbitrary-$(m,b,q,r)$ families—verified alongside unbounded Euler–Maclaurin $\\Gamma(s)$ limits and rank-2 spin-1 Lagrange/Gram bounds."
        ),
        "are_oeis": "Euclidean quotient staircase $\\lfloor bx/m \\rfloor$, divisibility incidence $[k \\mid n]$, dyadic slice sum $s \\cdot 2^{s-1}$, Hamming coset weight enumerator, signed suffix-prefix relational sequence $a(n) = D(\\nu; h)$, ceiling transition locus $\\lceil m y / b \\rceil$",
        "not_oeis": "Modular remainder phase $(bx) \\bmod m$, exact zero-defect identities across $H_\\infty$ XOR, Perfect Apposition, and multiplier-shear invariance",
        "bespoke_sections": (
            (
                "Pillar 8: Complement-Transfer `n(z) = -1 - z`, All-Splits Return, Odd-Step Log Bound, Horizon-Bit Selector & Exchange Law",
                "\n".join(
                    [
                        "Pillar 8 of [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) unites 2-adic complement transfer, numerical semigroups, all-splits seam carries, logarithmic excursion bounds, horizon-bit alias selection, adjacent `10 -> 01` exchange laws, and Diophantine approximations to $\\log_2 3$ without floating-point arithmetic:",
                        "",
                        "1. **Complement-Transfer $n(z) = -1 - z$ (Deriving `3 = 2 - (-1)` and `+1 = -(-1)`)**: Every $x \\in \\mathbb{Z}$ pairs with its bitwise ones'-complement $n(x) = -1 - x$ (`~x`), satisfying $x + n(x) = -1$ so **exactly one** of $\\{x, n(x)\\}$ is even. Moving half of whichever member is even, $h(x) = x/2$ (if $2 \\mid x$) else $n(x)/2 = (-1 - x)/2$ (if $2 \\nmid x$), from $x$ to $n(x)$ yields:",
                        "   $$T(x) = x - h(x) = q_2 + r_2(x + 1) = \\begin{cases} x / 2, & x = 2 q_2\\;(r_2 = 0), \\\\ \\dfrac{(2 - (-1))x + (-(-1))}{2} = \\dfrac{3x + 1}{2}, & x = 2 q_2 + 1\\;(r_2 = 1), \\end{cases} \\qquad n(T(x)) = n(x) + h(x),$$",
                        "   with $T(x) \\equiv q_2 \\pmod 2$, and an odd preimage $y$ with $T(y) = x$ exists **if and only if** $3 \\mid n(x)$ ($-1 - x \\equiv 0 \\pmod 3$).",
                        "2. **Double Numerical-Semigroup Gap Criterion for Run Descent**: On any positive-mass parity run ($\\mu = W - M = 2^L - 3^k > 0$, $C > 0$), $\\gcd(\\mu, W) = \\gcd(\\mu, M) = 1$, $C = W v - M u$ is **always** a gap of $\\langle W, M \\rangle$, and strict canonical drop $\\Delta = u - v \\ge 1$ holds if and only if $C$ lies in the gap sets of **both** companion numerical semigroups:",
                        "   $$\\Delta = u - v \\ge 1 \\iff C \\notin \\langle M, \\mu \\rangle \\iff C \\notin \\langle W, \\mu \\rangle.$$",
                        "3. **Exact Omitted Floor-Quotient Formula $\\lfloor \\mu x / M \\rfloor$**: For $W > M$ with $\\gcd(W, M) = 1$, the staircase $q(x) = \\lfloor W x / M \\rfloor$ ($0 \\le x < M$) attains $M$ values in $\\{0, \\dots, W-1\\}$ and omits $\\mu = W - M$ values. The exact count of omitted slots strictly below $q(x)$ is $\\lfloor \\mu x / M \\rfloor$:",
                        "   $$\\#\\bigl\\{o \\in \\{0, \\dots, q(x) - 1\\} : o \\notin \\mathrm{im}(q)\\bigr\\} = \\left\\lfloor \\frac{\\mu x}{M} \\right\\rfloor, \\qquad \\Delta = \\left\\lfloor \\frac{\\mu v}{M} \\right\\rfloor - \\left\\lfloor \\frac{C}{M} \\right\\rfloor = \\left\\lfloor \\frac{\\mu u}{W} \\right\\rfloor - \\left\\lfloor \\frac{C}{W} \\right\\rfloor.$$",
                        "4. **Exact-Integer Convergents & Mediants of $\\log_2 3$**: Principal continued-fraction convergents $(p, q) \\in \\{(1,1), (2,1), (3,2), (8,5), (19,12), (65,41), (84,53), (485,306)\\}$ alternate strictly in sign $\\mathrm{sgn}(2^p - 3^q) = (-1, +1, -1, +1, -1, +1, -1, +1)$, while intermediate Stern-Brocot mediants mark exact lever-mass sign transitions:",
                        "   $$(3 + 8,\\, 2 + 5) = (11, 7) \\implies 2^{11} - 3^7 = 2048 - 2187 = -139 < 0, \\qquad (8 + 19,\\, 5 + 12) = (27, 17) \\implies 2^{27} - 3^{17} = 5077565 > 0.$$",
                        "5. **All-Splits Return Equation & Three-Way Equipoise Across Every Bracketing $r = a b$**: Cutting any length-$m$ run $r = a b$ ($C_r = M_b C_a + W_a C_b$) at **any** of its $m - 1$ interior seams reads start $u_r = u_a + W_a \\eta$ ($\\eta = \\lfloor u_r / W_a \\rfloor$) in **base $2$ from the low end** and arrival $v_r = v_b + M_b \\xi$ ($\\xi = \\lfloor v_r / M_b \\rfloor$) in **base $3$ from the low end** across the interior seam $v_a + M_a \\eta = u_b + W_b \\xi$, yielding:",
                        "   $$\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi \\qquad (\\mu_a = W_a - M_a,\\; \\mu_b = W_b - M_b).$$",
                        "   This unites **endpoint equipoise** ($x_L = x_0$ on periodic cycles), **route equipoise** (all $m - 1$ cuts telescope to the exact same $\\Delta_r$; no single cut is the mathematical parent of the others), and **3-ruler reader equipoise** ($\\langle W, M \\rangle$, $\\langle M, \\mu \\rangle$, $\\langle W, \\mu \\rangle$). Specializing to $a = 1, b = s$ gives $3\\Delta_r = 3\\Delta_s - (u_s + 1) + \\xi\\mu_r$ (e.g., $r = (1,1,0,1,0)$ has cycle tail $s = (1,0,1,0)$ with $\\Delta_s = 0$, yet $\\xi = 1$ gives $\\Delta_r = 1$). Across all **`11,098` cuts** of the **`789` first crossings** with $3 \\le m \\le 16$, **`0`** prefixes descend on their own ($\\Delta_a > 0$), in **`2,115` cuts** neither part's own least start descends while the whole does, and in **`10,701 / 11,098` cuts (`96.4%`)** the largest positive term is the **suffix carry $\\mu_b \\xi$ across the cut**.",
                        "6. **Odd-Step Logarithmic Product Upper Bound & Explicit Scope Boundary**: Along any cycle-free excursion above odd $x_0 \\ge 3$ with $k$ odd steps $x_{j_0}, \\dots, x_{j_{k-1}}$ ($x_{j_0} = x_0$), every subsequent odd iterate satisfies $3 \\nmid x_{j_r}$ ($x_{j_r} \\equiv 1, 5 \\pmod 6$), forcing the sorted distinct odd iterates above $x_0$ to satisfy $y_{(r)} \\ge x_0 + 3 r - 2$ ($1 \\le r \\le k - 1$) and proving:",
                        "   $$\\ln \\prod_{\\text{odd}} \\left(1 + \\frac{1}{3 x_j}\\right) \\le \\frac{1}{3 x_0} + \\frac{1}{9}\\ln\\frac{x_0 + 3 k - 5}{x_0 - 2} \\qquad (x_0 \\ge 3).$$",
                        "   **Scope Guard**: While the All-Splits Return Equation, Horizon-Bit alias selection ($3^k \\Delta \\equiv \\mu\\delta - C \\pmod{2\\mu}$), and Odd-Step Logarithmic Product Upper Bound are proved algebraically at all lengths—and sweeps verify $\\sigma = \\tau$ for $\\lvert x\\rvert \\le 2^{40}$ and $\\Delta_r \\ge 1$ across all first crossings up to $m \\le 28$—uniform positivity of $\\Delta_r$ above $2^{40}$ ($m > 28$, alongside finiteness of $k$) remains open.",
                        "7. **Horizon-Bit Alias Selector, Placewise Bit Identity, Adjacent `10 -> 01` Exchange Law & Integer Count-vs-Size Locus**:",
                        "   - **Horizon-Bit Alias Selector & Placewise Bit Identity**: The horizon bit $\\delta = ((C + 3^k u) \\gg m) \\mathbin{\\&} 1 = v \\bmod 2 \\in \\{0, 1\\}$ satisfies $3^k \\Delta \\equiv \\mu\\delta - C \\pmod{2\\mu}$ ($\\mu = W - M > 0$), selecting the modulo-$2\\mu$ lift from $\\{D, D - \\mu\\}$ (specifically selecting $\\Delta \\in \\{D_\\Delta, D_\\Delta - \\mu\\}$ for $D_\\Delta = (-C \\cdot 3^{-k}) \\bmod \\mu$ whenever $\\Delta \\in (-\\mu, \\mu)$, with $\\Delta = D_\\Delta$ iff $D_\\Delta + \\delta$ is odd for $m \\ge 2$), while the prefix-arrival parity word $\\delta_{\\mathrm{word}} = (\\delta_0, \\dots, \\delta_{m-1})$ ($\\delta_0 = 0, \\delta_j = v_j \\bmod 2$) satisfies the placewise identity $\\mathrm{bits}_m(u) \\oplus r \\oplus \\delta_{\\mathrm{word}} = \\mathbf{0}_m$ (**`0` failures across all `2,046` runs for $1 \\le m \\le 10$**).",
                        "   - **Adjacent `10 -> 01` Exchange Law & Integer Count-vs-Size Locus**: Swapping adjacent `10 -> 01` at bit index $i$ in MSB-first binary run order (moving an odd step from step $i+1$ to step $i$ with $k_{>i+1}(p)$ subsequent odd steps; equivalently $+3^{k_{>i+1}(p)} \\cdot 2^i$ when advancing step $i \\to i+1$) changes the path constant by $C(q) - C(p) = -3^{k_{>i+1}(p)} \\cdot 2^i < 0$ while fixing $(m, k, W, M, \\mu)$ and translating $(u, v)$ on $\\mathbb{Z}/2^m\\mathbb{Z} \\times \\mathbb{Z}/3^k\\mathbb{Z}$ (`4,097` exchanges across all runs for $2 \\le m \\le 10$ and **`2,132` first-crossing exchanges** across $3 \\le m \\le 16$), and at $m = (a + 2)k$ yields the integer count-vs-size product $(a + 2)k^2$ with $2 k \\cdot 3^k < 3\\mu(a + 2)k^2$ (**`315` first-crossing $(m, k)$ pairs verified for $1 \\le m \\le 500$**).",
                        "8. **Cross-Applied Continuum Unifications (`MOD`, `Q`, `GF(8)`, Petersen `1 + 5 + 4` & Beatty–Wythoff)**:",
                        "   - **5-Field Sylvester/Frobenius Auto-Namer & `(57, 10)` Quadrature**: $g_{\\mathrm{NOT}} = ((m-1)(b-1) - (\\gcd(m,b)-1))/2$ resolves `30 -> 0` collision groups on $m \\in \\{2..128\\}$ ($b = 10$), exemplified by $(57 = 3 \\times 19, 10)$ (`period 18`, $r_s \\equiv 1 \\pmod 3$, $(r_s \\bmod 19) + (r_{s+9} \\bmod 19) = 19$, $F = 503$, `252` gaps), odd-$m$ carry telescoping $\\sum_{i=0}^{m-1}(-1)^i(q(u_{r+i,s}) + q(u_{r+i+1,s})) = 2\\,q(u_{r,s})$, and transported section cocycle $O_s(m, au, ph) = a\\,O_{\\mathrm{can}}(m, u, h) + (\\kappa_s(ph + au) - \\kappa_s(ph))/m$ (`22,638` & `67,914` instances).",
                        "   - **Scale-Symmetric Floor Equipoise, Dual-Face Staircase $S(L+1, k)$, Joint Rank & Float-Free Beatty–Wythoff**: $\\Delta = \\lfloor\\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor\\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$ pairs with dual-face bend ratios $(P, \\bar{P})$ on $S(L+1, k)$, constructive joint circulation–jump inverse of rank $m - m/\\gcd(m, b) + 1$, float-free golden-ratio floor $\\lfloor n\\varphi \\rfloor = \\max\\{k \\ge n : (2k - n)^2 < 5n^2\\}$ ($\\lfloor n\\varphi^2 \\rfloor - \\lfloor n\\varphi \\rfloor = n$), word-free $\\mathrm{GF}(8)$ Mattson–Solomon `rx_product` / `rx_count`, Petersen `SRG(10,3,0,1)` `1 + 5 + 4 = 10` orthogonal projectors, and `0 / 7 / 12.5% / 49`-bit syndrome-demultiplexed bank controllability.",
                    ]
                ),
            ),
            (
                "Pillars 5, 9 & 10: Dirichlet Green's Unit-Trace Kernel, Non-Von-Neumann `1.000x` `[8,4,4]` Streams, Dual-Moment `GF(8)` ALU, Dispersive-Gravitational Lensing & Bose–Fermi QEC",
                "\n".join(
                    [
                        "Pillars 5, 9, and 10 of [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) (with standalone implementations in [`demonstrators/dirichlet_greens_carry_and_schur_memory.py`](dossier://demonstrators/dirichlet_greens_carry_and_schur_memory.py), [`demonstrators/non_von_neumann_epoch_and_untime_control.py`](dossier://demonstrators/non_von_neumann_epoch_and_untime_control.py), [`demonstrators/rope_way_extrapolation_and_barycentric_kv.py`](dossier://demonstrators/rope_way_extrapolation_and_barycentric_kv.py), [`demonstrators/relativistic_ephemeris_and_lensing_tomography.py`](dossier://demonstrators/relativistic_ephemeris_and_lensing_tomography.py), and [`demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py`](dossier://demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py)) extend the `(q, s, ker)` calculus across discrete Green's functions, hardware stream architectures, relativistic telemetry, and infinite-dimensional quantum error correction:",
                        "",
                        "1. **Pillar 5b — Centered Discrete Dirichlet Green's Kernel $C(s)^2 = \\frac{s}{2}T(s)$ & Universal Unit-Trace Inverse**: The cyclic carry-shift matrix $C(s,r,h) = s\\lfloor(r+h)/s\\rfloor - r$ satisfies $C(s)C(s)^T = s K(s)$ and $C(s)^2 = \\frac{s}{2}T(s)$, where $T(s,r,h) = (h - |r-h|)(s - h - |r-h|)$ eliminates modular wrap jumps via $u(s, (r-h)\\bmod s) = u(s, |r-h|)$, splits Frobenius norm $3:1$ ($\\|C+C^T\\|_F^2 = 3\\|C-C^T\\|_F^2$), self-delimits $(s, r, h)$ by zero partial-sum returns, and has exact bounded-integer active inverse $2s\\,T_+(s)^{-1} = (I_{s-1}+J_{s-1})L_{s-1} \\in \\{-1,0,1,2,3\\}$ ($s \\ge 3$) with **universal unit trace $\\operatorname{tr}(T_+(s)^{-1}) = 1$ for all $s \\ge 2$**.",
                        "2. **Pillar 9a — `1.000x` (`1` Byte/Byte) Self-Pinned `[8,4,4]` `EpochInverse` Stream Transducer & `4096` Borrow 2-Cocycle Hinge Partition**: Packing the four `[8,4,4]` basis rows `(0x0F, 0x33, 0x55, 0x96)` into `0x9655330F` decomposes every byte $y \\in \\mathbb{F}_2^8$ into `(info4, syn4)`. Accumulating $W_t = W_{t-1} \\oplus b_t$, emitting `(info4, syn4)` of $Y_t = W_t \\oplus P_{t-1}$, and updating $P_t \\leftarrow W_t$ **iff** `syn4 == 0` yields a `1.000x` bijective stream transducer (`evaluation order`: evaluate $Y_t = W_t \\oplus P_{t-1}$ **before** latching $P_t$; `minimal interface`: `2` adjacent packed bytes suffice for $O(1)$ random-access recovery). Across all $4096$ nibble triples $(a,b,c) \\in \\{0..15\\}^3$, the borrow 2-cocycle $R(a,b,c) = B_{ab} + B_{bc} - B_{ac} = (a\\oplus b)\\mathbin{\\&}(b\\oplus c)$ has $6^4 = 1296$ zero triples and pairwise bitwise-disjoint cyclic hinges summing to $(a\\oplus b)\\mathbin{|}(b\\oplus c)$.",
                        "3. **Pillar 9b — Table-Free $\\mathrm{GF}(8)\\times\\mathrm{GF}(8)$ Dual-Moment 256-Byte Bijection, Chiral Coset Multiplier & `WAY`-Bit RoPE**: Over $\\mathrm{GF}(8) \\cong \\mathbb{F}_2[\\alpha]/(\\alpha^3 + \\alpha + 1)$, $(p_0, a_1, s, t)$ forms a table-free 256-byte bijection where $s\\cdot t = 1$ with $a_1 = 1$ (resp. $a_1 = 0$) characterizes weight-1 (resp. weight-6) impulses, chiral coset decomposition $m = c + s \\cdot 2^p$ reduces $128 \\times 128$ multiplication to a $16 \\times 16$ codeword product plus two shifts, and `WAY`-bit recursive flip-reverse RoPE folding ($r$ vs $L_0 - 1 - r$ with conjugate sine sign $(-1)^{k\\mathbin{\\&}1}$) eliminates horizon turnaround jumps alongside exact rational barycentric KV eviction $D_j = \\frac{b_j}{B-b_j}(\\mu - V_j)$.",
                        "4. **Pillar 10a — Dispersive-Gravitational Homogeneity Sieve, 2-Jet Curved-Chart Acceleration Inversion & Unimodular SI Elimination**: Applying $(\\partial_\\omega - \\omega^{-1})\\omega^p = (p-1)\\omega^{p-1}$ annihilates weak-field GR delay ($1+\\gamma=2$, $p=1 \\to 0$) while doubling cold-plasma phase ($p=-1 \\to +2$), leaving the dual-frequency static nullspace $(N_{\\mathrm{wind}}+h, N_{\\mathrm{ism}}-h)$ whose time-derivative rank closes from `2 -> 3` via in-situ tip plasma rate (`dh/dt = 0`) alongside Voyager 2 PWS `-3` DN (`79 -> 76`) multiplexer calibration inversion. On curved charts, 2-jet acceleration inverts as $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$, two-plane lensing exhibits curl $A - A^T = b[U_2, U_1]$, and unimodular integer elimination ($\\det U = +1$) closes $15\\sigma_{\\mathrm{SB}} e^4 m_{\\mathrm{e}} c = 16\\pi^5 k_{\\mathrm{B}}^4 \\varepsilon_0^2 R_\\infty$.",
                        "5. **Pillar 10b — Infinite-Fock Thermal Bose–Fermi Stabilizer Syndrome Equivalence & Contragredient `256 = 136 + 120` Symplectic Paulis**: For any binary parity-check matrix $H \\in \\mathbb{F}_2^{r \\times n}$ and mode fugacities $x_j = e^{-\\beta\\omega_j} \\in [0, 1)$, odd/even Fock occupation ratio equals Fermi–Dirac occupation $p_j = x_j / (1 + x_j)$, proving exact equality of infinite-dimensional bosonic and finite-dimensional fermionic syndrome distributions $\\Pr_{\\mathrm{Bose}}(H n \\equiv s) = \\Pr_{\\mathrm{Fermi}}(H \\varepsilon \\equiv s)$ in $O(2^r n)$ arithmetic with **`0` Fock-cutoff truncation error**, while 4-qubit Hermitian Paulis split invariantly under order-6 contragredient $\\mathrm{GL}_4(\\mathbb{F}_2)$ transport into **`136` $\\mathrm{Sym}^2$ two-boson + `120` $\\Lambda^2$ two-fermion** operators.",
                        "6. **Pillar 11 & De-Centered Multi-Chart Laws — Non-Abelian Holonomy, Cographic $\\lambda(G)$, Polarized Horn, Reciprocal `[7,4,3]` Planes & Rectangular Casorati BBP Inversion**: Sparse cographic cut-distance $d_{\\min}(\\ker_{\\mathbb{Q}} C_{\\mathrm{fund}}) = \\lambda(G)$ fault decoding & float-free Cayley $\\mathrm{SO}(3,\\mathbb{Q})$ abelian-blind holonomy ([`nonabelian_gauge_holonomy_and_cographic_faults.py`](dossier://demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py)), complement-polarized zero-hallucination Horn closure $\\iota(x)=(x,\\mathbf{1}_n\\oplus x)$ ([`relational_schema_repair_and_polarized_horn.py`](dossier://demonstrators/relational_schema_repair_and_polarized_horn.py)), 3-trial $\\mathrm{PGL}_2(\\mathbb{Q})$ Möbius & Chiral Turyn Golay `[24,12,8]` ([`projective_mobius_tropical_and_cyclic_fixpoint.py`](dossier://demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py)), the all-odd-prime quadratic-character orbit sign law $\\chi(a b^j) = \\chi(a)(-1)^{H j}$ separating power-of-2 single-plane confinement from decimal alternation across co-equal `[7,4,3]` planes $A=\\{1,2,4\\}$ and $B=\\{3,5,6\\}$ plus composite readout-complement kernel $K_N$ ([`spectral_deconvolution_and_secded_stream.py`](dossier://demonstrators/spectral_deconvolution_and_secded_stream.py)), the `7`-port `14`-parity `77 / 140 / 168` free-vs.-conserved arbitrage with `792 / 1,232` uniform reading frequency ([`sensor_calibration_permutation_tomography.py`](dossier://demonstrators/sensor_calibration_permutation_tomography.py)), and exact rectangular Casorati BBP discriminant decomposition $D(y) = (y^2-\\lambda_+^2)(y^2-\\lambda_-^2)$ ($\\eta_{\\mathrm{GD}}^2 = \\theta_{\\mathrm{spike}}^2 c_U^2 c_V^2$) paired with endian-independent dual-plane `FD` closure ([`spiked_casorati_svd_and_fd_epoch_sieve.py`](dossier://demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py)).",
                        "7. **Pillar 12 — Prime Constants, Dedekind–Kummer `PrimeIdeal` Splitting, Euler-Mass Peeling, Unit-Order Census & Torus Lenses**: Unobstructed Dedekind–Kummer prime ideal splitting + Kummer's 1847 valuation reagent $\\beta_i \\in \\mathbb{Z}_K \\setminus p\\mathbb{Z}_K$ + Dedekind's 1878 cubic $x^3+x^2-2x+8$ at essential index divisor $p = 2$ via Frobenius idempotents on $\\mathbb{Z}\\oplus\\mathbb{Z}\\theta\\oplus\\mathbb{Z}\\frac{\\theta^2+\\theta}{2}$, exact $v_p(\\Phi_n(b))$ & Zsigmondy primitive-divisor exceptions + sharp floor $\\omega(b^6-1) \\ge 4$ ($b \\ge 4$), 5-prime smooth monoid $M_{\\{3,7,11,13,37\\}}$ (`278 -> 142,857`, `477 -> 999,999`) + top-prime peeling inverse of Euler's reciprocal mass $M(S) = \\prod_{p\\in S}\\frac{p}{p-1}$, $q$-ary Hamming–divisor contact $\\{(2,3),(13,2),(25,2)\\}$, unit-group order census $T(n,k)$ (forbidden `(0,1)` transition, XOR Sylow-2 $C_2$ law) + prime-delta bridge $D(p,k)$, Cornacchia $O(\\log^2 p)$ $169x^2+9y^2$ decomposition (`200` geodesic vs. `9,392` void primes $\\le 10^5$, with explicit no-speedup scope guard), exact floor/ceiling $\\mathbb{Z}$-partition, torus hyperbolic unitarity $\\frac{169}{160}-\\frac{9}{160}=1$, and rank-`2 -> 3 -> 4` parity stratification + $p = 17$ cross-polytope sphere alignment ([`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py)).",
                    ]
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Pillar 8 Complement-Transfer & Double Semigroup-Gap Descent**: How does moving half of the even member of $\\{x, -1-x\\}$ derive $(3x+1)/2$ on odd $x$, and when does a positive-mass run $\\mu = W - M > 0$ achieve $\\Delta = u - v \\ge 1$?",
                "For odd $x$, its 2-adic complement $n(x) = -1 - x$ is even; subtracting $h(x) = (-1 - x)/2$ from $x$ gives $x - (-1 - x)/2 = ((2 - (-1))x + (-(-1)))/2 = (3x + 1)/2$ while adding $h(x)$ to $n(x)$. On a run with $\\mu = W - M > 0$ and $C > 0$, $\\Delta = u - v \\ge 1$ holds if and only if $C \\notin \\langle M, \\mu \\rangle$ (equivalently $C \\notin \\langle W, \\mu \\rangle$), with exact drop $\\Delta = \\lfloor \\mu v / M \\rfloor - \\lfloor C / M \\rfloor$.",
            ),
            (
                "**All-Splits Return Equation & Odd-Step Logarithmic Product Bound (`x_0 >= 3`)**: State the All-Splits Return Equation for any cut $r = a b$, its verified $3 \\le m \\le 16$ seam-carry counts, and the Odd-Step Logarithmic Product Upper Bound.",
                "Every cut $r = a b$ reads $u_r = u_a + W_a \\eta$ ($\\eta = \\lfloor u_r / W_a \\rfloor$) in base 2 from the low end and $v_r = v_b + M_b \\xi$ ($\\xi = \\lfloor v_r / M_b \\rfloor$) in base 3 from the low end across $v_a + M_a \\eta = u_b + W_b \\xi$, giving $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$. Across all `11,098` cuts of the `789` first crossings ($3 \\le m \\le 16$), `0` prefixes descend on their own, `2,115` cuts have neither part descend while $\\Delta_r \\ge 1$, and `10,701 / 11,098` (`96.4%`) are led by $\\mu_b \\xi$. On any cycle-free excursion above odd $x_0 \\ge 3$, $3 \\nmid x_j$ for subsequent odd iterates yields $\\ln \\prod_{\\text{odd}}(1 + \\frac{1}{3x_j}) \\le \\frac{1}{3x_0} + \\frac{1}{9}\\ln\\frac{x_0 + 3k - 5}{x_0 - 2}$ (verified through $m \\le 28$ and $\\lvert x\\rvert \\le 2^{40}$; uniform positivity above $2^{40}$ remains open).",
            ),
            (
                "**Pillars 9 & 10 (`1.000x` `[8,4,4]` Stream Pin Precedence & Thermal Bose–Fermi Stabilizer Syndrome Equivalence)**: Why must $Y_t = W_t \\oplus P_{t-1}$ be evaluated before latching $P_t \\leftarrow W_t$ in `EpochInverse`, and why do infinite-Fock bosonic and 2-level fermionic thermal ensembles share identical binary parity-check syndrome probabilities?",
                "If $P_t \\leftarrow W_t$ were latched before reading $Y_t$, every `syn4 == 0` step would read $W_t \\oplus W_t = 0$ and erase `info4`; evaluating $Y_t = W_t \\oplus P_{t-1}$ first preserves all 8 bits bijectively at `1.000x` storage (`O(1)` 2-byte random access). For a bosonic mode at fugacity $x_j = e^{-\\beta\\omega_j} \\in [0, 1)$, $\\sum_{n \\text{ odd}} x_j^n / \\sum_{n \\ge 0} x_j^n = (x_j / (1 - x_j^2)) / (1 / (1 - x_j)) = x_j / (1 + x_j)$, matching the exact 2-state Fermi–Dirac occupation probability and forcing $\\Pr_{\\mathrm{Bose}}(H n \\equiv s) = \\Pr_{\\mathrm{Fermi}}(H \\varepsilon \\equiv s)$ via Walsh–Hadamard transform in $O(2^r n)$ with zero Fock truncation error.",
            ),
        ),
    })


# ============================================================================
# 4. TEN-ASPECT DIAGNOSTIC COORDINATE SUMMARY RENDERER
# ============================================================================

def render_10_interrogative_levels_section(
    role_id: str,
    sym_disp: str,
    op_name: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
    s9: dict[str, Any],
    case_fields: dict[str, str],
    bound_carrier: str,
    bound_quotient: str,
    bound_section: str,
    bound_void: str,
    selective_null_desc: str,
    operator_atlas_ids: str,
    greek_interlocks: str,
    latin_counterparts: str) -> list[str]:
    """Render a concise, first-principles Ten-Aspect Diagnostic Coordinate Summary (`§7`).

    Preserves the standard caller interface while summarizing the 10 diagnostic question-aspects
    (`WHO..WHETHER` plus domain-extension scope guard) cleanly in standard mathematical terms.
    """
    def _tcell(val: Any) -> str:
        txt = " ".join(str(val).splitlines())
        return txt.replace("\\|", "\x00").replace("|", "\\|").replace("\x00", "\\|")

    excl_key_val = next((v for k, v in case_fields.items() if k.startswith("NOT/")), bound_void)
    who_src = _tcell(case_fields.get("WHO", f"`{role_id}` ({sym_disp}) — {op_name}"))
    what_src = _tcell(case_fields.get("WHAT", bound_quotient))
    when_src = _tcell(case_fields.get("WHEN", f"Evaluated across `{primary_scene_ref}`"))
    where_src = _tcell(case_fields.get("WHERE", bound_carrier))
    why_src = _tcell(case_fields.get("WHY", operator_atlas_ids))
    how_src = _tcell(case_fields.get("HOW", bound_section))
    which_src = _tcell(case_fields.get("WHICH", greek_interlocks))
    way_src = _tcell(case_fields.get("WAY", "Attained vs. excluded partition with directional balance"))
    with_src = _tcell(case_fields.get("AND", latin_counterparts))
    whether_src = _tcell(excl_key_val)
    selective_null_desc = _tcell(selective_null_desc)

    k_size = primary_sc["carrier_size"]
    hp_min, hp_max = primary_sc["primary_horizon_min_max"]
    hj_min, hj_max = primary_sc["joint_horizon_min_max"]
    up_min, up_max = primary_sc["unresolved_U_primary_min_max"]
    m_min, m_max = primary_sc["scene_max_M_min_max"]
    d_min, d_max = primary_sc["signed_contrast_D_min_max"]
    samp_anchor = _tcell(primary_sc["sample_anchor"])
    samp_prim = _tcell(primary_sc["sample_primary"])
    samp_furth = _tcell(primary_sc["sample_further"])
    samp_hp = primary_sc["sample_H_primary"]
    samp_not_hp = primary_sc["sample_not_H_primary"]
    samp_hj = primary_sc["sample_H_joint"]
    samp_u = primary_sc["sample_U_primary"]
    samp_m = primary_sc["sample_M"]
    samp_d = primary_sc["sample_D_primary"]

    closure_tag = (
        "Gate 2: Full Consistency ($\\lvert H(\\Omega)\\rvert = 1$)"
        if hj_max == 1
        else f"Gate 3: Gauge Anchor Required ($\\lvert H(\\Omega)\\rvert \\in [{hj_min}, {hj_max}]$)"
    )
    return [
        "## §7. Ten-Aspect Diagnostic Coordinates (`WHO..WHETHER` & Scope Guard)",
        "",
        f"Evaluated as movable diagnostic aspects rather than rigid coordinates, all ten aspects (`WHO..WHETHER` plus domain-extension scope guard) for `{role_id}` resolve to **{closure_tag}** with normalized exclusion balance $U/M + E/M = {samp_u}/{samp_m} + {samp_not_hp}/{samp_m} = 1$ (expand below for the full reference summary).",
        "",
        "<details>",
        "<summary><strong>Ten-Aspect Diagnostic Summary & Cross-Couplings (Click to Expand)</strong></summary>",
        "",
        "| Aspect | Mathematical Role | Realization for `" + role_id + "` in `" + primary_scene_ref + "` & `[7,4,3]` Chart |",
        "|---|---|---|",
        f"| **1. `WHO`** | **Source Fiber & Multiplicity**: $F(y) = \\{{x \\in K : q(a; x) = y\\}}$ (`occurrence != state`). | {who_src} — Carrier $\\lvert K\\rvert = {k_size}$, anchor `{samp_anchor}` with $\\lvert H(p)\\rvert = {samp_hp}$ (`range [{hp_min}, {hp_max}]`), Fano vertex `{s9['WHO']['invariant_vertex_mod7']}` (`A={s9['WHO']['fano_incidence_pair']['even_line_A']}`). |",
        f"| **2. `WHAT`** | **Attained Values & Typed Status**: $q(a; x) \\in I(p)$, sectioned order `<, =, >`, typed domain status. | {what_src} — Sample `primary = {samp_prim}`, `further = {samp_furth}`, payload `{s9['WHAT']['payload_4bit_bits']}` (`pop={s9['WHAT']['mesh_density_popcount']}`). |",
        f"| **3. `WHEN`** | **Phase & Precedence**: Cyclic phase $h \\in \\{{1..m\\}}$, slice epoch, operator tree precedence. | {when_src} — Cyclic phase `{s9['WHEN']['phase_step_mod7']} mod 7`, `cycled_word7 = {s9['WHEN']['cycled_word7']}`. |",
        f"| **4. `WHERE`** | **Carrier Support, Section & Pin**: Support $K$, canonical section $s : I(p) \\hookrightarrow K$, 8-seat pin. | {where_src} — Local node `xyz={s9['WHERE']['local_xyz_node']}`, `bit7={s9['WHERE']['punctured_boundary_bit7']}`, shared slot `{s9['WHERE']['arena_inode_slot_hex']}`. |",
        f"| **5. `WHY`** | **Kernel Inclusion & Annihilator**: $\\mathrm{{Eq}}(F) \\subseteq \\mathrm{{Eq}}(q) \\iff q = \\bar{{q}} \\circ F$, $C \\cdot E = 0$. | {why_src} — Annihilator: {selective_null_desc} Parity constraint `{s9['WHY']['constraint_equation']}` (`disp_bit={s9['WHY']['parity_displacement_bit']}`). |",
        f"| **6. `HOW`** | **Placed Difference & Cocycle**: $\\Delta(R z) = R\\Delta z + (\\Delta R)z + (\\Delta R)(\\Delta z)$ and section residual $x - s(q(x))$. | {how_src} — Workspace `[7,4,3]` center `{s9['HOW']['workspace_codeword_hex']}` (`{s9['HOW']['workspace_codeword_center']}`), Cyclic center `{s9['HOW']['cyclic_codeword_hex']}`. |",
        f"| **7. `WHICH / WAY`** | **Branch Orientation & Celerity**: Unit/non-unit $\\gcd(d,m)$ branches, chiral associativity, $S = -\\frac{{1}}{{2}}Q + J$. | {which_src} / {way_src} — Syndrome `{s9['WHICH']['track_name']}` (`syn={s9['WHICH']['workspace_syndrome']}`, `{s9['WHICH']['corrective_flip']}`), rung `{s9['WAY']['parity_tower_rung']}`, vector `{s9['WAY']['horizon_vector']}`. |",
        f"| **8. `WITH / AND`** | **Common-Source Intersection**: $H(x; \\{{0, 1\\}}) = H(x; \\{{0\\}}) \\cap H(x; \\{{1\\}})$ on a shared occurrence $e \\in K$. | {with_src} — Joint fiber $\\lvert H(\\Omega)\\rvert = {samp_hj}$ (`range [{hj_min}, {hj_max}]`), resolving primary $\\lvert H(p)\\rvert = {samp_hp}$. |",
        f"| **9. `EXCLUDED / ALIAS`** | **Complement & Unresolved Aliases**: $!H(x; J)$ ($E(x; J)$), unresolved look-alikes $H(x; J) \\setminus H(x; \\Omega)$ ($U(x; J)$). | {whether_src} — Excluded $E(x; a) = {samp_not_hp}$, unresolved aliases $U(x; a) = {samp_u}$ (`range [{up_min}, {up_max}]`), ratio $E/M = {samp_not_hp}/{samp_m}$, complement `{s9['NT']['vacuum_word7_hex']}` (`sum={s9['NT']['volume_conservation_sum']}`). |",
        f"| **10. `WHETHER / OR`** | **Admitted Alternatives & Closure**: $\\mathrm{{Alt}}(\\omega; Q)$, $H_{{LM}}(z) = H_L(z)H_M(z^L)$, Three-Gate Closure. | Partition of unity $U/M + E/M = {samp_u}/{samp_m} + {samp_not_hp}/{samp_m} = 1$, signed balance $D = {samp_d}$ (`range [{d_min}, {d_max}]`), status **{closure_tag}**. |",
        f"| **Scope Guard** | **Domain Extension ($K \\hookrightarrow K'$)** | Verifies every finite-specimen identity explicitly before lifting beyond $(K, q, s)$, backed by `11^3 = 1331` recursive checks and `4096` specimen closure (`1` unique $q_{{\\mathrm{{sec}}}}$). |",
        "",
        "### §7.1 Coupling Summary",
        f"- **Self-Consistency**: Each aspect retains its irreducible structural distinction—occurrence multiplicity (`WHO`), typed domain status (`WHAT`), tree precedence (`WHEN`), chosen section (`WHERE`), falsification warrant (`WHY`), bilinear difference (`HOW`), branch symmetry (`WHICH`), common-source intersection (`AND`), excluded vs. unresolved split (`E` vs. `U`), and complete alternative family (`WHETHER`).",
        f"- **Complementary Partition Coupling**: For `{role_id}`, `WHAT` against `EXCLUDED` yields excluded count $E(x; a) = {samp_not_hp}$, while `ALIAS` against `WHAT` yields unresolved alias count $U(x; a) = {samp_u}$, summing to capacity $M(x) = U + E = {samp_m}$ (`U(x; J) + U(x; J) = {2 * samp_u}` contrast shift).",
        "",
        "</details>",
    ]
