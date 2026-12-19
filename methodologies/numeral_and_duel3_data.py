#!/usr/bin/env python3
r"""@rx_attr:station=dossiers | role=numeral_and_duel3_data | code=IMPLICATIVE_STANDARD
Complete Numeral Dossier Specifications (`NUMERALS/NUM_00_ZERO` .. `NUM_09_NINE`,
`NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE`, `NUM_11_REPTEND_CARRY_AND_RADIX_DILATION`,
and `00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md` / `NUMERIC_FORM_AND_SCALING_ATLAS`),
PRCT numerical profile, and clean 5-section Markdown rendering helpers.

Architectural Discipline (evaluation-order and minimal-interface):
  1. `evaluation order` (Non-Commuting Evaluation Precedence & Defect Cocycles):
     - Contragredient Symplectic Basis Before Pauli Parity (`256 = 136 + 120`): Transform
       4-qubit phase-space pairs `(x, alpha)` contragrediently via `(T*x, T^{-T}*alpha)` FIRST
       before evaluating symplectic inner product `x . alpha (mod 2)` NEXT; applying `(T*x, T*alpha)`
       without `T^{-T}` scrambles the `C(17,2) = 136` symmetric two-boson and `C(16,2) = 120`
       skew-Hermitian two-fermion subspaces by defect `x^T (T^T T - I_4) alpha (mod 2)`.
     - Higgs-Yukawa `[7,4,3]` Kernel Before `SU(2)_L` Center Quotient (`6 -> 8 -> 7 -> 4`):
       Solve the 3 Yukawa sign constraints on the 6 Standard Model fields `(Q, u^c, d^c, L, e^c, Phi)`
       FIRST (`2^(6-3) = 8` generation-uniform `Z_2` symmetries, `7` nonzero `[7,4,3]` parity columns),
       then quotient modulo `-I_2 in Z(SU(2)_L)` NEXT (`8 / 2 = 4` physical global sign symmetries).
     - Occupation Parity Reduction Before Walsh-Hadamard Syndrome Transform (`Bose-Fermi`):
       Project integer occupations `n_j = 2*k_j + eps_j` onto binary parity `eps_j in {0, 1}` FIRST
       before running the `O(2^r * n)` Walsh-Hadamard transform NEXT, establishing exact identity
       `Pr_Bose(H*n === s) = Pr_Fermi(H*eps === s)` with zero Fock-space cutoff error.
     - Wrap-Carry Pin Before Lifted 5-Tuple Coboundary Inverse (`999999 = 7 * 142857`):
       Extract `c_0 = (val_10(u) - val_10(a)) // 999999` FIRST before back-substituting
       `c_k = 10^k * c_0 - sum_{j=0}^{k-1} 10^{k-1-j} (u_j - a_j)` for the interior 5-tuple `(c_1..c_5)`.
  2. `minimal interface` (Minimal Boundary Pins Across Numeral & Code Strata):
     - `1`-bit symplectic invariant `x . alpha (mod 2)` splits `256 = 136 + 120`;
     - `1` central gauge element `(-1,+1,+1,-1,+1,-1) in Z(SU(2)_L)` quotients `8 -> 4`;
     - `NAX8 = 192 = 16 * 12` basin syndrome-weight equipartition gives `12` uniform states per basin;
     - Guardian Duad-Defect `det(2*I_7 + J_7) = 2^6 * (2 + 7) = 576 = 24^2` makes rational syndrome
       gram inversion exact over `Z[1/2, 1/3]`.
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Any

_METHODOLOGIES_DIR = Path(__file__).resolve().parent
if str(_METHODOLOGIES_DIR) not in sys.path:
    sys.path.insert(0, str(_METHODOLOGIES_DIR))
import functionality_fields_topos_data as fftd


def _popcount(v: int) -> int:
    return bin(v).count("1") if v >= 0 else bin(-v).count("1")


# ============================================================================
# 1. THE 10 DECIMAL NUMERAL DOSSIERS (`DIGIT-0` .. `DIGIT-9`) + 2 RADIX/DISPLAY
#    BRIDGE DOSSIERS (`NUM-HEX-BRIDGE`, `NUM-REPTEND-RADIX`)
#    Preserves exact `len(NUMERAL_SPECS) == 12` and `len(_OPERATOR_16_NOTS_844) == 16`.
# ============================================================================

NUMERAL_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "DIGIT-0",
        "filename": "NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md",
        "digit_int": 0,
        "symbol_display": "`0` (`DIGIT-0`, `0x30 = 48`, $s=0$ origin slice, $D(0) = -D(m)$, `123456789ABCDEF0` slot 15, $H_{16}$ col 15)",
        "glyphs": ("0",),
        "name": "Numeral `0` — Zero Phase Origin, Left Boundary $D(0) = -D(m)$, Punctured `[8,4,4]` Seat `0`, Balanced Cancellation $D(h)=0$ & `0/G` Display Fork",
        "short_title": "Zero Phase Origin, Left Boundary D(0) = -D(m), Punctured Seat 0 & 0/G Display Fork",
        "operator_atlas_ids": "Zero-equality check (`= 0`), exact divisibility (`r = 0`), empty solution set vs. numeric zero, explicit availability pairs `(0, unavailable)` vs. `(1, 0)`",
        "primary_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:holonomy_not_emission",
        ),
        "greek_interlocks": "`epsilon` (`syndrome == 0` -> `leader = 0`), `Delta` (`(b-a)+(c-b)+(a-c) == 0`), `zeta` & `mu` ($\\sum_{d \\mid n} \\mu(d) = [n==1]$, `0` for $n > 1$)",
        "latin_counterparts": "`LAT-O` (exact 7-bit bitwise complement `'0' ^ 'O' == 0x7F`), `LAT-G` (`123456789ABCDEF0` vs. `123456789ABCDEFG` at ordinal index 15), `LAT-N` (`empty_source_not_zero`), `LAT-Z` (zero closed-loop holonomy)",
        "dilation_profile": (
            "- **Scale / Slice Scaling ($s = 0$)**: At slice index $s = N + m - 1 = 0$, the unique weak composition is $\\nu = (0)$ ($m=1, N=0$), yielding slice length $L_0 = 1$, start index $B_0 = 0$, and sequence term $a(0) = 0$.\n"
            "- **Phase Scaling ($h = 0$ Virtual Left Boundary)**: In the signed balance law ($D(h) = 2A(h) - N$, $\\nu(m-h) = (D(h) - D(h-1))/2$), $D(0) = -D(m) = -N$ stands at the left boundary whose difference with $D(1)$ equals the top bin $2\\nu_{m-1} = D(1) - D(0)$.\n"
            "- **Time / Lag Scaling ($\\tau = 0$ vs. $t \\to 0^+$)**: In the Laplace-Stieltjes resolvent $R(t)$, the slope $S = R'(0^+)$ at lag $t = 0^+$ captures the skew circulation $2J = S - S^T$ missed by static covariance $R(0) = C$; in `regular_lift_counterexample`, $\\exp(-1/t^2)$ at $t = 0$ has value `0` and all derivatives `0` while remaining non-zero for $t \\ne 0$.\n"
            "- **Space / Seat & Matrix Scaling (puncture seat `0`, $H_{16}$ col 15, `0/G` slot 15)**: (1) In `[8,4,4]`, seat `0` ($v = (0,0,0) \\in \\mathbb{F}_2^3$) is the overall parity seat whose puncturing produces `[7,4,3]`; (2) in `integer_h_prime_matrix()`, `0` occupies **Column 15** (`labels = (1,..,15,0)`) with dedicated indicator row 15 (weight `0`), preserving `31` symmetric entries (`136 - 105 = 31`) and keeping the $16 \\times 16$ integer matrix unimodular (`|det| = 1`); (3) in `symbol_pointer_rows('0')` vs. `symbol_pointer_rows('G')`, `'0'` at index `15` (`123456789ABCDEF0`) reads `('defined', 0)` while `'G'` (`123456789ABCDEFG`) reads `('undefined', 'not-a-hexadecimal-digit')`."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `0` pairs with `9` (`0 + 9 = 9`, antisymmetric eigenvector `(0 - 9)` with $C_9$-eigenvalue $-1$). "
            "In the `(7, 10)` quotient staircase $V = \\{\\lfloor 10x/7 \\rfloor : 0 \\le x < 7\\} = \\{0, 1, 2, 4, 5, 7, 8\\}$, **`0` is attained at $x = 0$** (`floor(0/7) = 0`), splitting the mod-3 subset $\\{0, 3, 6, 9\\}$ into attained `{0}` ($\\in V$) and the 3-element omitted gap triad $!V = \\{3, 6, 9\\}$."
        ),
        "physical_serialization_role": (
            "Appears **9 times** across `numeral_character_rows()` (out of 165 character occurrences): "
            "`('Delta_nu_Cs', 9)`, `('h', 5)`, `('h', 7)`, `('e_charge', 3)`, `('kB', 4)`, `('N_A', 2)`, `('N_A', 7)`, `('m_e', 3)`, and `('mu0', 8)`, "
            "with typed numeral reading `('defined', 0)`."
        ),
        "bound_carrier": (
            "117-glyph table, unimodular $H_{16}$ (`labels = (1..15, 0)`), and `empty_source_not_zero` (`|K|=5`)."
        ),
        "bound_quotient": (
            "Availability tag `(0, unavailable)` vs. numeric `(1, 0)`, and discrete codepoint `'0'` (`0x30 = 48`)."
        ),
        "bound_section": "Origin embedding $s(0) = 0$, empty composition $\\nu = (0)$ at $s = 0$, and zero codeword $0 \\in \\mathbb{F}_2^7$.",
        "bound_void": (
            "Separates inhabited root `('solutions', (0,))` from `()`, `undefined`, and `outside-domain` (`U = 0` on `'0'`)."
        ),
        "exaptation_from_whole": (
            "1. **Why Omitting Terminal $D(m)$ Confounds Zero with Two-Endpoint States**: For any width $m > 1$, the all-zero vector $\\nu = (0, \\dots, 0)$ and the two-endpoint vector $\\nu = (1, 0, \\dots, 0, 1)$ share **identical proper-cut readings $D(1) = \\dots = D(m-1) = 0$**, because $+1$ at $r = m - 1$ and $-1$ at $r = 0$ cancel to `0` at every interior cut; only the terminal reading $D(m) = N$ (`0` vs. `2`) separates them.\n"
            "2. **Why `0` Requires Its Own Row in `integer_h_prime_matrix()`**: At column 15 (`n = 0`), all 4 binary bit rows and all 6 prime-valuation rows (`p = 2, 3, 5, 7, 11, 13`) vanish, so without row 15 (`int(n == 0)`), `0` collapses into the nullspace; adjoining row 15 makes the $16 \\times 16$ integer matrix unimodular (`|det| = 1`)."
        ),
        "exaptation_to_siblings": (
            "In positional base $B$, appending `0` maps $x \\mapsto B x$ (`x << 1` in base 2, `10 * x` in base 10), asserting zero remainder $x \\bmod B = 0$ while promoting $x$ one power of $B$ higher, and distinguishes balanced zero `('solutions', (0,))` from empty `()`, `undefined`, and `outside-domain`."
        ),
        "selective_null": (
            "Linear annihilator $C b = 0$ certifies $\\mathrm{im}(E) = \\ker(C)$ while $\\ker(E)$ spans indistinguishable shifts."
        ),
        "countercorollary_law": (
            f"ASCII `'0'` (`0x30 = 48 = 0b0110000`, Hamming weight 2) has 7-bit bitwise complement `0x7F ^ 0x30 = 0x4F` (`79 = 'O'`, [`LAT-O`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-O']})): `48 + 79 = 127` and bit-weight sum `2 + 5 = 7`. Decimal nine's-complement maps `C9(0) = 9` (`0 + 9 = 9`)."
        ),
        "bespoke_sections": (
            (
                "Balanced Zero, Coprime Seam Witness $\\gcd(m, b) - 1 = 0$ & Closure Apex `0xFFF`",
                (
                    "Across the parameter-free continuum ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillars 2 & 8) and the 12-attribute concept lattice, `0` separates valid algebraic balance from structural absence at three distinct scales:\n\n"
                    "1. **Balanced Solution `('solutions', (0,))` vs. Empty / Undefined / Outside-Domain**: On `empty_source_not_zero` ($|K| = 5$), solving $x^2 = 0$ yields the inhabited singleton fiber `('solutions', (0,))` (admissible `True`, `U = 1` paired only with $x^2 = 1$), whereas $x^2 = -1$ over $\\mathbb{R}$ gives the empty tuple `('solutions', ())`, $1/0$ gives `('undefined', 'nonzero-domain')`, and $\\ln(0)$ on $\\mathbb{R}_{>0}$ gives `('outside-domain', 'positive-real')`. Treating `0` as boolean `False` conflates an inhabited solution with three distinct non-solutions.\n"
                    "2. **Coprime Interior-Seam Witness ($\\gcd(m, b) - 1 = 0$)**: On $\\{1, \\dots, m - 1\\}$, the count of interior zero-remainder seams where $m \\mid b n$ equals $\\gcd(m, b) - 1$. That count equals **`0`** if and only if $\\gcd(m, b) = 1$, which is the exact condition under which the floor-quotient sum and strict gap-fill sum coincide at Sylvester's semigroup genus:\n\n"
                    "$$\\sum_{n=1}^{m-1} \\left\\lfloor \\frac{b n}{m} \\right\\rfloor - \\sum_{n=1}^{m-1} \\left(\\left\\lceil \\frac{b n}{m} \\right\\rceil - 1\\right) \\;=\\; \\gcd(m, b) - 1 \\;=\\; 0 \\quad\\Longleftrightarrow\\quad \\gcd(m, b) = 1.$$\n\n"
                    "3. **Zero-Mass Lever Couple ($\\sum \\mu = 0$) & 12-Bit Lattice Apex `0xFFF`**: Over $\\{0, 1\\}^L$, the $2^L$ affine run classes have signed masses $\\mu(v) = 2^L - 3^{\\mathrm{wt}(v)}$ summing identically to **`0`** ($\\sum_{v \\in \\{0,1\\}^L} \\mu(v) = 4^L - (1+3)^L = 0$) while carrying positive net torque $L \\cdot 4^{L-1}$. Dually, in the $2^{12} = 4096$ formal-concept lattice, the all-ones closure apex `0xFFF` (`12` active attributes, `0` missing bits) is the unique point admitting all `4096` attribute subsets, whereas every zero bit in a role's 12-bit vector halves its admitted closure family."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Four Zeros & Coprime Seam Check**: On `empty_source_not_zero`, how does `('solutions', (0,))` differ from `()`, `undefined`, and `outside-domain`, and when does the interior seam count $\\gcd(m, b) - 1$ equal `0`?",
                "`('solutions', (0,))` is an inhabited valid solution ($x^2 = 0$), whereas `('solutions', ())` has zero roots ($x^2 = -1$ in $\\mathbb{R}$), `('undefined', 'nonzero-domain')` marks $1/0$, and `('outside-domain', 'positive-real')` marks boundary exclusion; $\\gcd(m, b) - 1 = 0$ holds iff $\\gcd(m, b) = 1$, equating floor-sum and strict gap-fill at $(m-1)(b-1)/2$.",
            ),
        ),
        "are_oeis": "Constant zero sequence $a(n) = 0$, Pascal left-edge boundary $\\binom{s}{0} = 1$, composite zero indicator $[n \\notin \\mathbb{P}] = 0$",
        "not_oeis": "Constant unit sequence $a(n) = 1$, non-negative integer staircase $a(n) = n$ ($n \\ge 0$)",
    },
    {
        "id": "DIGIT-1",
        "filename": "NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md",
        "digit_int": 1,
        "symbol_display": "`1` (`DIGIT-1`, `0x31 = 49`, $\\alpha_i = \\nu(i) + 1$, `142857` lead, $H_{16}$ col 0)",
        "glyphs": ("1",),
        "name": "Numeral `1` — Unit Atom, Stars-and-Bars Shift $\\alpha_i = \\nu(i) + 1$, Availability Flag `(1, O_j(x))`, Syndrome Leader $e_1$ & `C9(1) = 8`",
        "short_title": "Unit Atom, Stars-and-Bars Shift, Availability Tag, Syndrome Leader e_1 & C9(1) = 8",
        "operator_atlas_ids": "Indicator `1[P]`, unit section, explicit availability tag `(1, O_j(x))`, stars-and-bars slice shift `s = N + m - 1`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:dependent_constants",
        ),
        "greek_interlocks": "`Eta_unit` (`(((1 << w) - 1) ^ x) + 1 = (-x) % 2^w`), `chi` ($\\chi_m(u+v,h) = \\chi_m(u,h) + \\chi_m(v, \\sigma(u, h)) + 1$), `Phi` & `phi` ($\\gcd(a, m) == 1$ unit group), `Pi_prod` (empty product `= 1`)",
        "latin_counterparts": "`LAT-N` (exact 7-bit bitwise complement `'1' ^ 'N' == 0x7F`), `LAT-A` (first hex display slot `0` in `123456789ABCDEF` `0/G` is `'1'`), `LAT-I` (identity $I$)",
        "dilation_profile": (
            "- **Scale / Slice Scaling ($s = N + m - 1$ & $\\alpha_i = \\nu(i) + 1$)**: In the stars-and-bars bijection, adding `+1` per bin transforms every weak composition $\\nu \\in \\mathbb{N}_0^m$ (allowing `0`s, count $\\binom{N+m-1}{m-1}$) into a strictly positive composition $\\alpha \\in \\mathbb{Z}_{\\ge 1}^m$ of $s + 1 = N + m$, with $k = m - 1$ separating bars.\n"
            "- **Phase & Cocycle Scaling ($h = 1..m$ vs. $0..m-1$ & Cocycle $+1$)**: In $\\kappa(m; u, h) = \\lfloor(u + h - 1)/m\\rfloor$, `-1` shifts 1-based address $h \\in \\{1..m\\}$ to 0-based phase; in the affine signed-character cocycle $\\chi_m(u+v, h) = \\chi_m(u, h) + \\chi_m(v, \\sigma(u, h)) + 1$, the constant `+1` is the exact coboundary defect of $\\chi = 2\\kappa - 1$.\n"
            "- **Time / Step Scaling (`u -> u + 1`)**: Advancing one unit step carries $\\Delta\\kappa_m = 1$ across the wrap seam $a_m(u, h) = m$.\n"
            "- **Space / Matrix Scaling ($H_{16}$ Col 0 & Display Slot 0)**: In `integer_h_prime_matrix()`, `1` is **Column 0** (`bits = (1, 0, 0, 0)`), and all 6 prime valuations $\\nu_p(1)$ (`p = 2..13`) equal `0` because `1` has empty prime support (`omega(1) = 0`); in `123456789ABCDEF` (`0/G`), `'1'` occupies **0-based position `0`** (`symbol_pointer_rows`)."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `1` pairs with `8` (`1 + 8 = 9`, symmetric eigenpair `(1 + 8)` with $C_9$-eigenvalue $+1$). "
            "In `(7, 10)`, `1` is **attained in $V$ at $x = 1$** (`floor(10/7) = 1`), leads the cyclic reptend `W = 142857` (`10^0 mod 7 = 1`), and equals the syndrome `s = 1` of the gap word `z = (0, 0, 1, 0, 1, 0, 1)`."
        ),
        "physical_serialization_role": (
            "Appears **20 times** across `numeral_character_rows()` (second most frequent digit after `6`): "
            "including exact unit `'1'` in `'alpha'` and `'m_p_over_m_e'`, and leading digit `'1'` in `'e_charge'`, `'kB'`, `'m_p_over_m_e'`, `'mu0'`, and `'G_F'`."
        ),
        "bound_carrier": (
            "117-glyph multiplex, Column 0 of $H_{16}$, slot 0 of `symbol_pointer_rows`, and 20 constant occurrences."
        ),
        "bound_quotient": (
            "Indicator $1[P] \\in \\{0, 1\\}$, availability tag `(1, O_j(x))`, and coprime unit test $\\gcd(a, m) = 1$."
        ),
        "bound_section": "Unit-bin embedding $c \\mapsto (c)$ at width $m = 1$ and positive composition shift $\\alpha_i = \\nu_i + 1$.",
        "bound_void": (
            "Caseless singleton (`U = 0`) on `alphabet_encoding_return`; indicator $1[P] = 1$ omits witness multiplicity."
        ),
        "exaptation_from_whole": (
            "1. **Null Case-Alias Singleton (`U = 0` on `alphabet_encoding_return`)**: Unlike Latin and Greek letters (`A/a`, `U = 1`), numeral `'1'` is caseless, so Observation 1 on the 117-glyph multiplex already isolates a singleton fiber (`|H(p)| = |H(\\Omega)| = 1, U = 0`) on the regular stratum of Archetype IV.\n"
            "2. **Two's-Complement Carry Unit (`(-x) % 2^w = ((wall ^ x) + 1) % 2^w`)**: Bitwise complement `wall ^ x` (`(2^w - 1) ^ x`) differs from additive negation `-x` by **exactly `+1`**, because `x + (wall ^ x) = 2^w - 1`; adding `+1` bridges `2^w - 1` across the carry seam to `2^w == 0 (mod 2^w)`.\n"
            "3. **The Stars-and-Bars Bijection (`alpha_i = nu_i + 1`)**: Adding `1` to every bin $\\nu(i) \\ge 0$ maps `weak_compositions(N, m)` bijectively onto `positive_compositions(N + m, m)` of shared cardinality $\\binom{N+m-1}{m-1}$."
        ),
        "exaptation_to_siblings": (
            "Repeated addition of `1` generates $\\mathbb{N}$, while in `[7,4,3]` Hamming coding, `1 = 1 << 0` is the first syndrome leader $e_1$ that completes the `(7, 10)` gap word `{3, 5, 7}` (`84`) to the weight-4 codeword `{1, 3, 5, 7}` (`85 = 0x55`)."
        ),
        "selective_null": (
            "At unit modulus $m = 1$, remainder $x \\bmod 1 = 0$ annihilates $\\mathbb{Z}$ while quotient $\\lfloor x/1 \\rfloor = x$ is exact."
        ),
        "countercorollary_law": (
            f"ASCII `'1'` (`0x31 = 49 = 0b0110001`, weight 3) has 7-bit bitwise complement `0x7F ^ 0x31 = 0x4E` (`78 = 'N'`, [`LAT-N`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-N']})): `49 + 78 = 127` and bit-weight sum `3 + 4 = 7`. In boolean algebra, `1` and `0` swap via `1 ^ b` and lift to signed characters $\\chi = 2b - 1 \\in \\{{-1, +1\\}}$."
        ),
        "bespoke_sections": (
            (
                "2-Adic Complement-Transfer $n(z) = -1 - z$ & Unit Shift $+1 = -(-1)$",
                (
                    "In signed two's-complement arithmetic over $\\mathbb{Z}$ (and $\\mathbb{Z}_2$), bitwise inversion is the fixed-sum involution $n(z) = \\sim z = -1 - z$, satisfying $z + n(z) = -1$ (`0 <-> -1`, `1 <-> -2`). From this complement symmetry alone ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8):\n\n"
                    "- **Unit Increment as Negated Complement ($x + 1 = -n(x)$)**: Negating the complement anchor $-1$ produces the positive unit **`+1 = -(-1)`**, and for every integer $x$, $-n(x) = -(-1 - x) = x + 1$.\n"
                    "- **Complement-Transfer Formula via `divmod(x, 2)`**: Write $(q_2, r_2) = \\mathrm{divmod}(x, 2)$ ($x = 2q_2 + r_2$, $r_2 \\in \\{0, 1\\}$). Between $x$ and $n(x) = -1 - x$, exactly one is even; letting $h(x)$ denote half of that even member ($h(x) = x/2$ when $r_2 = 0$, $h(x) = n(x)/2$ when $r_2 = 1$), transferring $h(x)$ from $x$ to $n(x)$ satisfies:\n\n"
                    "$$T(x) \\;=\\; x - h(x) \\;=\\; q_2 + r_2(x + 1), \\qquad n(T(x)) \\;=\\; n(x) + h(x) \\;=\\; n(q_2) + r_2\\,n(x).$$\n\n"
                    "- **Dual Unit Rest Points (`0` and `-1`)**: At $x = 0$ ($q_2 = 0, r_2 = 0$), $h(0) = 0$ leaves $T(0) = 0$; at its complement $x = -1 = n(0)$ ($q_2 = -1, r_2 = 1$), $n(-1) = 0$ gives $h(-1) = 0$ and $T(-1) = -1 + 1(-1 + 1) = -1$, pairing the zero and $-1$ fixed points across $z + n(z) = -1$."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Null Case-Alias & Complement-Transfer Unit Check**: Why does `'1'` have $U = 0$ on `alphabet_encoding_return`, and how does $n(z) = -1 - z$ express $T(x)$ using `q_2, r_2 = divmod(x, 2)`?",
                "Numeral `'1'` has no uppercase/lowercase twin (`|H(p)| = 1, U = 0`). Under $n(x) = -1 - x$, $-n(x) = x + 1$ (`+1 = -(-1)`), and subtracting half of the even member of $\\{x, n(x)\\}$ gives $T(x) = q_2 + r_2(x + 1)$.",
            ),
        ),
        "are_oeis": "Constant unit sequence $a(n) = 1$, positive compositions $\\alpha_i = \\nu(i) + 1$, positive integers $n = \\sum_{k=1}^n 1$",
        "not_oeis": "Weak compositions $\\nu(i) = \\alpha_i - 1 \\ge 0$ allowing zero bins, constant zero sequence $a(n) = 0$",
    },
    {
        "id": "DIGIT-2",
        "filename": "NUM_02_TWO_BINARY_DOUBLING_AND_PARITY_DOSSIER.md",
        "digit_int": 2,
        "symbol_display": "`2` (`DIGIT-2`, `0x32 = 50`, $D(h) = 2A(h) - N$, `2*nu_{m-h} = D(h)-D(h-1)`, $|\\det T_m| = 2^{m-1}$, $H_{16}$ col 1)",
        "glyphs": ("2",),
        "name": "Numeral `2` — Universal Doubling Scale of $D(h) = 2A(h) - N$, Parity Modulus $\\bmod 2$, Dyadic Slice Growth $2^s$, Truth Word `2` & `C9(2) = 7`",
        "short_title": "Doubling Scale D(h) = 2A(h) - N, Parity Modulus, Dyadic Growth 2^s & C9(2) = 7",
        "operator_atlas_ids": "Signed balance `D(h) = 2A(h) - N`, half-increment law `D(h) - D(h-1) = 2*nu(m-h)`, slice powers `(2^s, (s+2)2^(s-1), s*2^(s-1))`, parity remainder `mod 2`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:dependent_constants",
        ),
        "greek_interlocks": "`psi` (`2 * x + bit`), `chi` (`2 * kappa - 1`, `x % 2 == 0`), `Gamma_overlap` (`wt(x)+wt(y)-wt(x^y) = 2*wt(x&y)`), `nu_p` ($\\nu_2(n)$ at $p = 2$), `Pi_prod` (first prime factor `2`)",
        "latin_counterparts": "`LAT-M` (exact 7-bit bitwise complement `'2' ^ 'M' == 0x7F`), `LAT-D` ($D = 2A - N$), `LAT-B` (binary radix $B = 2$)",
        "dilation_profile": (
            "- **Contrast / Amplitude Scaling ($D(h) = 2A(h) - N$ & $D(h) - D(h-1) = 2\\nu(m-h)$)**: Moving one unit of mass from the complementary prefix ($-1$) into the included suffix ($+1$) shifts the signed balance $D = A - (N - A) = 2A - N$ by **$+1 - (-1) = +2$**; hence $|\\det T_m| = 2^{m-1}$, making $T_m$ invertible over every field of characteristic $\\ne 2$.\n"
            "- **Slice / Time Scaling ($2^s$, $L(s) = (s+2)2^{s-1}$, $B(s) = s 2^{s-1}$)**: Advancing $s \\mapsto s + 1$ doubles profile count from $2^s$ to $2^{s+1}$, scaling slice term count $L(s) = (s+2)2^{s-1}$ and cumulative start index $B(s) = s \\cdot 2^{s-1}$.\n"
            "- **Fermionic & Bosonic Parity Scaling ($D(h) - D(h-1) \\in \\{0, 2\\}$, $n_r = 2k_r + \\epsilon_r$)**: Binary occupations $\\nu(r) \\in \\{0, 1\\}$ yield step jumps of `0` or `2` in $D(h)$, while integer occupations $n_r = 2k_r + \\epsilon_r$ split into a doubled pair count $2k_r$ plus parity bit $\\epsilon_r \\in \\{0, 1\\}$ ($D(n) = 2D(k) + D(\\epsilon)$).\n"
            "- **Space / Matrix Scaling ($H_{16}$ Col 1)**: In `integer_h_prime_matrix()`, `2` is Column 1 (`bits = (0, 1, 0, 0)`, $\\nu_2(2) = 1$, all other $\\nu_p(2) = 0$)."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `2` pairs with `7` (`2 + 7 = 9`, symmetric eigenpair `(2 + 7)` with $C_9$-eigenvalue $+1$, pairing the binary and heptadic primes `2` and `7`). "
            "In `(7, 10)`, `2` is **attained in $V$ at $x = 2$** (`floor(20/7) = 2`), is the 3rd digit of `W = 142857`, is the least base $a(2) = 2$ for $p_2 = 3$, and under the order-6 `[8,4,4]` truth action $T = (13, 3, 10, 2)$, the parity-extended `(7,10)` gap word `170` maps to **truth word `2`**, orbiting `2, 3, 14, 11, 12, 8`."
        ),
        "physical_serialization_role": (
            "Appears **16 times** across `numeral_character_rows()`, including leading digit `'2'` of the exact speed of light `c = 299792458`, "
            "and in Coupled Constant Laws 0–4 (`2*pi^5`, `2*alpha*epsilon*h*c`, `2*h*Rinfty`, and fixture `pi = 2*scale`)."
        ),
        "bound_carrier": (
            "Signed profile lattice $D \\in \\mathbb{Z}^m$ ($d_h \\equiv d_m \\pmod 2$) and dyadic shift `(x, bit) -> 2*x + bit`."
        ),
        "bound_quotient": (
            "Doubling map $u \\mapsto 2u$, signed lift $\\chi = 2\\kappa - 1$, parity $x \\bmod 2$, and valuation $\\nu_2(n)$."
        ),
        "bound_section": "Half-increment inverse $\\nu(m-h) = (D(h) - D(h-1)) / 2$ on parity-matched $d_h \\equiv d_m \\pmod 2$.",
        "bound_void": (
            "Caseless singleton (`U = 0`) on `alphabet_encoding_return`; modulo-2 projection drops $(D(h) - D(h-1))/2$."
        ),
        "exaptation_from_whole": (
            "1. **Null Case-Alias Singleton (`U = 0` on `alphabet_encoding_return`)**: Digit `'2'` lacks case-folding twins in the 117-glyph multiplex (`|H(p)| = 1, U = 0`), contrasting with 2-element Latin/Greek case pairs (`|H(p)| = 2, U = 1`).\n"
            "2. **Why `2` Is the Exact Doubling Factor of Complementary Counting (`D = A - (N - A) = 2A - N`)**: When a whole of total $N$ partitions into suffix mass $A$ and complementary prefix mass $N - A$, one counter $D = 2A - N$ suffices for both parts, doubling each transferred unit (`+1 - (-1) = +2`), while parity invariance $D(h) \\equiv N \\pmod 2$ certifies integrality $(D(h) - D(h-1))/2 \\in \\mathbb{Z}$."
        ),
        "exaptation_to_siblings": (
            "In binary arithmetic, $\\mathrm{wt}(x) + \\mathrm{wt}(y) - \\mathrm{wt}(x \\oplus y) = 2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ (`x + y = (x ^ y) + 2*(x & y)`), so `2` measures the exact carry overlap between addition `+` and bitwise XOR `^`."
        ),
        "selective_null": (
            "Over $\\mathbb{F}_2$, $2x = 0$ collapses $T_m \\bmod 2$ to rank `1`; integer differences over $\\mathbb{Z}$ invert $T_m$."
        ),
        "countercorollary_law": (
            f"ASCII `'2'` (`0x32 = 50 = 0b0110010`, weight 3) has 7-bit bitwise complement `0x7F ^ 0x32 = 0x4D` (`77 = 'M'`, [`LAT-M`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-M']})): `50 + 77 = 127` and bit-weight sum `3 + 4 = 7`. Decimal nine's-complement pairs `2` and `7` (`2 + 7 = 9`)."
        ),
        "bespoke_sections": (
            (
                "2-Adic Complement Parity Split (`divmod(x, 2)`) & Half-Even Transfer $h(x)$",
                (
                    "Under two's-complement inversion $n(x) = -1 - x$, the sum $x + n(x) = -1$ is odd, so **between $x$ and $n(x)$ (`{x, -1 - x}`) exactly one member is divisible by `2`** (`(x % 2 == 0) != (n(x) % 2 == 0)`). Writing $(q_2, r_2) = \\mathrm{divmod}(x, 2)$ ($x = 2q_2 + r_2$, $r_2 \\in \\{0, 1\\}$) reveals a branch-free parity transfer law ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8; [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md)):\n\n"
                    "$$h(x) \\;:=\\; \\begin{cases} x/2 = q_2 & (r_2 = 0,\\; x \\text{ even}), \\\\ n(x)/2 = (-1 - x)/2 = -(q_2 + 1) & (r_2 = 1,\\; n(x) \\text{ even}), \\end{cases}$$\n\n"
                    "$$T(x) \\;=\\; x - h(x) \\;=\\; q_2 + r_2(x + 1), \\qquad n(T(x)) \\;=\\; n(x) + h(x) \\;=\\; n(q_2) + r_2\\,n(x).$$\n\n"
                    "- **Exact Sum Conservation ($T(x) + n(T(x)) = -1$)**: Moving $h(x)$ out of $x$ and into $n(x)$ preserves the complement invariant $(x - h(x)) + (n(x) + h(x)) = x + n(x) = -1$ at every step.\n"
                    "- **Quotient-Parity Lock ($T(x) \\equiv q_2 \\pmod 2$)**: Since $x + 1 = 2q_2 + r_2 + 1$, the correction term $r_2(x + 1) = 2 r_2(q_2 + 1)$ is **always an even multiple of `2`** (`0` when $r_2 = 0$, $2(q_2 + 1)$ when $r_2 = 1$), so the next step's parity bit $T(x) \\bmod 2$ equals $q_2 \\bmod 2$ (bit 1 of $x$) identically."
                ),
            ),
            (
                "Bose–Fermi Parity-Syndrome Equivalence in $O(2^r n)$ With Zero Fock Cutoff Error",
                (
                    "Across $n$ independent modes equipped with an $r \\times n$ binary parity-check matrix $H \\in \\mathbb{F}_2^{r \\times n}$, decomposing unbounded bosonic occupation numbers $n_j = 2 k_j + \\varepsilon_j$ ($k_j \\in \\mathbb{Z}_{\\ge 0},\\; \\varepsilon_j = n_j \\bmod 2 \\in \\{0, 1\\}$) proves an exact **Bose–Fermi Parity-Syndrome Equivalence**:\n\n"
                    "$$\\Pr_{\\mathrm{Bose}}\\bigl(H n \\equiv s \\pmod 2\\bigr) \\;=\\; \\Pr_{\\mathrm{Fermi}}\\bigl(H \\varepsilon \\equiv s \\pmod 2\\bigr) \\qquad (\\forall s \\in \\mathbb{F}_2^r),$$\n\n"
                    "whenever each mode's odd-occupation probability $p_j = \\Pr_{\\mathrm{Bose}}(n_j \\equiv 1 \\pmod 2) = \\frac{q_j}{1 + q_j}$ (for geometric thermal weight $q_j^m(1 - q_j)$) matches the Bernoulli/Fermi occupation parameter $p_j = \\Pr_{\\mathrm{Fermi}}(\\varepsilon_j = 1)$.\n\n"
                    "- **`evaluation order` & Zero Fock Cutoff Error**: Summing the even pair lattice $2 k_j \\in 2\\mathbb{Z}$ analytically FIRST reduces each infinite bosonic Fock fiber to its exact 1-bit parity marginal $1 - 2 p_j = \\frac{1 - q_j}{1 + q_j}$, and applying the $r$-bit Walsh–Hadamard transform NEXT evaluates all $2^r$ syndrome probabilities in **$O(2^r n)$** arithmetic operations with **zero Fock-space truncation error** (whereas truncating each mode at $n_j \\le N_{\\max}$ before syndrome projection costs $O((N_{\\max}+1)^n)$ or introduces tail-cutoff error $O(q_j^{N_{\\max}+1})$)."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Complement Parity & `divmod(x, 2)` Transfer Check**: At $x = 7$, which of $\\{7, n(7)\\}$ is even, what is $h(7)$, and why does $T(x) = q_2 + r_2(x + 1)$ always share the parity of $q_2$?",
                "$n(7) = -1 - 7 = -8$ is the unique even member, giving $h(7) = -8/2 = -4$ and $T(7) = 7 - (-4) = 11 = 3 + 1(8)$. Because $r_2(x+1) = 2r_2(q_2+1)$ is always even, $T(x) \\equiv q_2 \\pmod 2$ (`11 % 2 == 3 % 2 == 1`).",
            ),
            (
                "**Bose–Fermi Parity-Syndrome Equivalence**: Why does $\\Pr_{\\mathrm{Bose}}(H n \\equiv s \\pmod 2) = \\Pr_{\\mathrm{Fermi}}(H \\varepsilon \\equiv s \\pmod 2)$ hold with zero Fock cutoff error in $O(2^r n)$?",
                "Writing $n_j = 2k_j + \\varepsilon_j$ annihilates $2 H k \\equiv 0 \\pmod 2$ identically across all $k \\in \\mathbb{Z}_{\\ge 0}^n$; summing geometric weights over $2k_j$ gives exact odd-parity probability $p_j = q_j/(1 + q_j)$, after which the $2^r$-point Walsh–Hadamard character sum $\\frac{1}{2^r}\\sum_{u \\in \\mathbb{F}_2^r}(-1)^{u \\cdot s}\\prod_{j=1}^n (1 - 2 p_j [u^T H_j = 1])$ computes all $2^r$ syndromes in $O(2^r n)$ with zero truncation error.",
            ),
        ),
        "are_oeis": "Dyadic powers $2^s$, slice term count $L(s) = (s+2)2^{s-1}$, dyadic slice sum $B(s) = s \\cdot 2^{s-1}$, 2-adic valuation $\\nu_2(n)$",
        "not_oeis": "Odd part $n / 2^{\\nu_2(n)}$ after stripping all factors of `2`, odd integer progression $2n + 1$",
    },
    {
        "id": "DIGIT-3",
        "filename": "NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md",
        "digit_int": 3,
        "symbol_display": "`3` (`DIGIT-3`, `0x33 = 51`, 1st gap selector `3 in {3,6,9}` at cut `1/3`, $\\mathbb{F}_2^3$ syndrome space, $H_{16}$ col 2)",
        "glyphs": ("3",),
        "name": "Numeral `3` — First `(7,10)` Gap Selector `3` (Cut `1/3`), `[7,4,3]` Distance & Redundancy `3`, Weight-3 Fano Lines, Order-3 Contact Orbits & `C9(3) = 6`",
        "short_title": "First (7,10) Gap Selector, [7,4,3] Distance & Redundancy, Fano Lines & C9(3) = 6",
        "operator_atlas_ids": "First omitted `(7,10)` gap `3 in !V = {3, 6, 9}` at cut `1/3`, 3 orbits of length 3 on `{6,9,15} x {6,9,15}` (`rank A = 3`), `[7,4,3]` distance `3` & data seat `3`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:cycle_flux_return",
            "interaction_constitution:quantum_channel_admission",
        ),
        "greek_interlocks": "`Delta` (`(b-a, c-b, a-c)` on 3-cycles $3^3 = 27$), `Theta_total` (`a + b + c`), `nu_p` ($\\nu_3(n)$ at $p = 3$), `Pi_prod` (second prime `3`), `Phi` & `phi`",
        "latin_counterparts": "`LAT-L` (exact 7-bit bitwise complement `'3' ^ 'L' == 0x7F`), [`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md) (1st selector `3` in `{3,6,9}`), `LAT-C` (3-cycle circulation), `LAT-K` (first data seat `3` in `(3,5,6,7)`)",
        "dilation_profile": (
            "- **Gap-Selector & Partition-Cut Scaling (`3` Is the 1st Selector in `{3, 6, 9}` at Cut `1/3`)**: In $(m, B) = (7, 10)$ ([`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md)), $q_r = \\lfloor 10r/7 \\rfloor = (0, 1, 2, 4, 5, 7, 8, 10)$ jumps from `2` ($r=2$) directly to `4` ($r=3$), omitting **`3`** at normalized wall cut **`1/3`** ($z_2 = q_3 - q_2 - 1 = 1 \\implies q_2 + 1 = 3$). On the 10-slot carrier `[10,6,4]`, **`3`** separates `[0, 1, 2]` from `[4, 5]`, incrementing the gap shift $\\beta_{7,10}(x) = \\lfloor 3x/7 \\rfloor$ from `0` to `+1` ($y_3 = 3 + 1 = 4$), and cleanly marks the syntactic-derivation vs. semantic-truth boundary.\n"
            "- **Code & Syndrome-Space Scaling (`[10,6,4]` $\\leftrightarrow$ `[8,4,4]` $\\leftrightarrow$ `[7,4,3]`, Weight-3 Fano Lines, Seat `3`)**: (1) Across the code tower, `[10, 6, 4] - [7, 4, 3] = (3, 2, 1)` has length jump `10 - 7 = 3`, `[7,4,3]` has minimum distance `d = 3` and redundancy `7 - 4 = 3` parity seats `(1, 2, 4)`, and the 7-bit gap word $z = (0,0,1,0,1,0,1)$ activates `3` seats `{3, 5, 7}` (`(7,10)` gap-syndrome identity); (2) every non-collinear pair of syndrome leaders $e_a, e_b$ has Fano defect $e_a \\oplus e_b \\oplus e_{a \\oplus b}$ of **Hamming weight `3`**; (3) in `hamming7_kernel_chart`, seat **`3`** is the **first free data seat** in `(3, 5, 6, 7)` ($3 = 1 + 2$).\n"
            "- **Orbit & Determinant Scaling (`rank A = 3`, $\\Delta_3 = 3$, $\\det Y = -3$)**: (1) Row $r = 1$ of the 7-row cyclic reptend carry table has multiplier **`3`** (`3 * 142857 = 428571`, internal carry `c = 010101`, `u = (3, 12, 7, 15, 6, 11)`); (2) on `{6, 9, 15} x {6, 9, 15}`, $(x, a) \\mapsto (Tx, T^{-T}a)$ decomposes into **3 orbits of length 3** (`A = I + P + P^2` has `rank A = 3`, `B = 3I - A` has `rank B = 6`, `3 + 6 = 9`); (3) trace invariant $\\Delta_3 = 3$, and the complementary $10 \\times 10$ deck $Y = J - X$ satisfies $\\det(Y) = -3$.\n"
            "- **Matrix Scaling ($H_{16}$ Col 2)**: In `integer_h_prime_matrix()`, `3` is Column 2 (`bits = (1, 1, 0, 0)`, $\\nu_3(3) = 1$, all other $\\nu_p(3) = 0$)."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `3` pairs with `6` (`3 + 6 = 9`); both lie in the omitted gap triad $!V = \\{3, 6, 9\\}$, "
            "and their difference vector `(3 - 6)` forms the first $-1$-eigenvalue column of the $C_9$ eigenbasis $C_9 G = G J_5$."
        ),
        "physical_serialization_role": (
            "Appears **18 times** across `numeral_character_rows()`, including `'K_cd = 683'`, `'Delta_nu_Cs'` (index 5), `'h'`, `'e_charge'`, `'kB'`, `'N_A'`, `'alpha'`, `'m_e'`, `'m_p_over_m_e'`, `'mu0'`, and `'G_F'`, as well as in Coupled Constant Law 0 (`4*ell^3`, `ell = 3*scale`)."
        ),
        "bound_carrier": (
            "Omitted gap triad $!V = \\{3, 6, 9\\}$, 3-cycle domain `cycle_flux_return` ($|K| = 27$), and Column 2 of $H_{16}$."
        ),
        "bound_quotient": "Ternary residue $x \\bmod 3$, valuation $\\nu_3(n)$, 3-cycle coboundary $(b-a, c-b, a-c)$, and syndrome $L(w) \\in \\mathbb{F}_2^3$.",
        "bound_section": "First free data seat `3` in `(3, 5, 6, 7)` and 3-orbit constant projector $\\frac{1}{3}(I + P + P^2)$.",
        "bound_void": (
            "Caseless singleton (`U = 0`) on `alphabet_encoding_return`; loop sum $(b-a)+(c-b)+(a-c) = 0$ kills vertex gauge."
        ),
        "exaptation_from_whole": (
            "1. **Null Case-Alias Singleton (`U = 0` on `alphabet_encoding_return`)**: Digit `'3'` is caseless (`|H(p)| = 1, U = 0` on Observation 1), and its 7-bit ASCII byte `0x33 = 51` is simultaneously an exact `[7,4,3]` codeword (`syndrome = 0`).\n"
            "2. **Why `3` Is Where Binary Synergy (`1 + 2 = 3`) and Decimal Gaps (`floor(10x/7)`) First Appear**: In binary, `1` (`0b01`) and `2` (`0b10`) are single-bit powers of `2` reserved for parity checks in `[7,4,3]`; **`3 = 0b11 = 1 ^ 2` is the first two-bit address**, creating both the first free data seat (`3`) and the minimum nonzero codeword weight (`3`, the 7 Fano lines `{a, b, a^b}`)."
        ),
        "exaptation_to_siblings": (
            "Doubling the first gap `3` produces `6` (`2 * 3 = 6`), and tripling `3` produces `9` (`3 * 3 = 9`), generating the entire omitted gap triad $!V = \\{3, 6, 9\\}$ of `(7, 10)`."
        ),
        "selective_null": (
            "Orbit projectors $A = I + P + P^2$ (`rank 3`) and $B = 3I - A$ (`rank 6`) satisfy $A B = 0$ ($3 + 6 = 9$)."
        ),
        "countercorollary_law": (
            f"ASCII `'3'` (`0x33 = 51 = 0b0110011`, weight 4) has 7-bit bitwise complement `0x7F ^ 0x33 = 0x4C` (`76 = 'L'`, [`LAT-L`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-L']}), matching $\\ell = \\ln 2$ and `-4*ell^3` in Coupled Constant Law 0): `51 + 76 = 127` and bit-weight sum `4 + 3 = 7`. Both `'3'` (`0x33`) and `'L'` (`0x4C`) are exact `[7,4,3]` codewords (`syndrome = 0`)."
        ),
        "bespoke_sections": (
            (
                "Deriving `3 = 2 - (-1)` from 2-Adic Complement Symmetry & Odd-Preimage Law $3 \\mid (-1 - x)$",
                (
                    "Why does multiplier **`3`** appear alongside radix **`2`** without being postulated as an arbitrary external slope? Under 2-adic complement transfer $n(z) = -1 - z$ ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8), moving half of the even member of $\\{x, n(x)\\}$ from $x$ to $n(x)$ generates **`3 = 2 - (-1)`** automatically on every odd integer $x$:\n\n"
                    "$$x \\equiv 1 \\pmod 2 \\quad\\Longrightarrow\\quad h(x) = \\frac{n(x)}{2} = \\frac{-1 - x}{2}, \\qquad T(x) = x - h(x) = \\frac{2x - (-1 - x)}{2} = \\frac{(2 - (-1))x + 1}{2} = \\frac{3x + 1}{2}.$$\n\n"
                    "- **Three-Fold Branching Criterion ($3 \\mid n(x)$)**: Inverting $x = (3y + 1)/2$ gives $3y = 2x - 1 \\iff 3(y + 1) = 2(x + 1) = -2\\,n(x)$. Since $\\gcd(3, 2) = 1$, an integer $x \\in \\mathbb{Z}$ admits an odd-step preimage $y \\equiv 1 \\pmod 2$ with $T(y) = x$ **if and only if `3` divides the complement $n(x) = -1 - x$** ($x \\equiv 2 \\pmod 3$), yielding the unique odd preimage $y = (2x - 1)/3$.\n"
                    "- **Concrete Check**: For $x = 11$, $n(11) = -12$ is divisible by `3`, pinning the odd preimage $y = (22 - 1)/3 = 7$ ($T(7) = 11$); for $x = 7$, $n(7) = -8 \\not\\equiv 0 \\pmod 3$, proving at rest that `7` has zero odd-step preimages."
                ),
            ),
            (
                "Five Independent Algebraic Uniqueness Locks Selecting $D = r = 3$ & Prime Tower Termination",
                (
                    "Across binary parity geometry, $q$-ary Hamming coding, and cyclotomic polynomials ([`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py), [`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) Pillar 12), **`3`** is isolated independently by five closed-form Diophantine locks:\n\n"
                    "1. **Even-Parity Self-Indexing ($2^{r-1} - 1 = r$)**: Among redundancy ranks $r \\ge 2$, the count of nonzero even-weight vectors in $\\mathbb{F}_2^r$ equals $r$ itself if and only if $2^{r-1} - 1 = r \\iff r = 3$.\n"
                    "2. **$q$-ary Hamming–Divisor Contact ($\\tau(q^r - q) = \\frac{q^r - 1}{q - 1} - r$)**: Over prime powers $q = p^a$ and $r \\ge 2$, divisor multiplicity $\\tau(q^r - q)$ equals message dimension $\\frac{q^r - 1}{q - 1} - r$ if and only if $(q, r) \\in \\{(2, 3),\\, (13, 2),\\, (25, 2)\\}$ (`[7,4,3]_2`, `[14,12,3]_{13}`, and `[26,24,3]_{25}` over the finite field $\\mathbb{F}_{25} = \\mathbb{F}_5[x]/(x^2 - 2)$, distinct from the non-field ring $\\mathbb{Z}/25\\mathbb{Z}$ where $5$ is a zero divisor); at $q = 2$, $r = 3$ is unique.\n"
                    "3. **Cyclotomic–Linear Lock ($2D + 1 = \\Phi_6(D)$)**: For $D \\ge 1$, $(D^2 - D + 1) - (2D + 1) = D(D - 3) = 0 \\iff D = 3$, pinning $\\Phi_6(3) = 7 = 2(3) + 1$.\n"
                    "4. **Pythagorean Torus Modulus ($D^5 + \\Phi_6(D) = \\Phi_3(D)^2 + D^4$)**: Holds exclusively at $D = 3$, where $243 + 7 = 13^2 + 9^2 = 250$.\n"
                    "5. **Quartic `137` Coincidence & Recursive Tower Termination**: $\\Phi_3(D)\\Phi_4(D) + \\Phi_6(D) = (\\Phi_3(D) - D)\\Phi_3(D) + (2D + 1) \\iff D = 3$, evaluating to $13 \\times 10 + 7 = 137$, while the recursive prime chain $3 \\to 13 \\to 59 \\to 137$ terminates at step 5 because $4(137) + 19 = 567 = 3^4 \\times 7$ is composite."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Derivation of `3 = 2 - (-1)` & Odd-Preimage Check**: How does subtracting $h(x) = (-1 - x)/2$ on odd $x$ produce multiplier `3`, and for which residues $x \\pmod 3$ does an odd preimage $T(y) = x$ exist?",
                "$x - (-1 - x)/2 = (2x + 1 + x)/2 = ((2 - (-1))x + 1)/2 = (3x + 1)/2$; an odd preimage $y = (2x - 1)/3$ exists if and only if $3 \\mid (-1 - x)$, i.e., $x \\equiv 2 \\pmod 3$.",
            ),
            (
                "**$q$-ary Hamming–Divisor Contact & Quartic `137` Check**: Which prime-power pairs $(q, r)$ satisfy $\\tau(q^r - q) = \\frac{q^r - 1}{q - 1} - r$, why does $(25, 2)$ require $\\mathbb{F}_{25}$ rather than $\\mathbb{Z}/25\\mathbb{Z}$, and where does $3 \\to 13 \\to 59 \\to 137$ terminate?",
                "Only $(q, r) \\in \\{(2, 3), (13, 2), (25, 2)\\}$ satisfy $\\tau(q^r - q) = \\frac{q^r - 1}{q - 1} - r$ (`r = 3` is unique at $q = 2$); `[26,24,3]_{25}` requires projective lines over the field $\\mathbb{F}_{25}$ because $5 \\cdot 5 \\equiv 0$ breaks projective independence in $\\mathbb{Z}/25\\mathbb{Z}$; and $4(137) + 19 = 567 = 3^4 \\times 7$ terminates the prime chain.",
            ),
        ),
        "are_oeis": "3-adic valuation $\\nu_3(n)$, ternary multiples $3n \\in \\{3, 6, 9, \\dots\\}$, ternary powers $3^n$",
        "not_oeis": "Integers coprime to `3` ($n \\bmod 3 \\ne 0$: $1, 2, 4, 5, 7, 8, \\dots$, single-digit union with `0` equals $V$)",
    },
    {
        "id": "DIGIT-4",
        "filename": "NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md",
        "digit_int": 4,
        "symbol_display": "`4` (`DIGIT-4`, `0x34 = 52`, `[7,4,3]`/`[8,4,4]` rank `4`, $4(w_v - w_{-v})$, $H_{16}$ col 3)",
        "glyphs": ("4",),
        "name": "Numeral `4` — 4-Bit Kernel Rank of `[7,4,3]` & `[8,4,4]`, Post-Gap Address $q_3 = 4$, Character Scale $4(w_v - w_{-v})$ & `C9(4) = 5`",
        "short_title": "4-Bit Kernel Rank of [7,4,3] & [8,4,4], Post-Gap Address q_3 = 4 & C9(4) = 5",
        "operator_atlas_ids": "Quartic/cube balance $4(w_v - w_{-v}) = v_1 M_1 + v_2 M_2 + v_3 M_3 + v_1 v_2 v_3 M_{123}$, 4-bit Hamming kernel `[7,4,3]` (seats `3,5,6,7`) & `[8,4,4]`, quartic Boltzmann scale $k^4$",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:holonomy_not_emission",
            "magnetic:nonlinear_energy_coenergy",
        ),
        "greek_interlocks": "`sigma` (`width = 4`, $2^4 = 16$ states, mask `15`), `Pi_prod` & `Sigma_sum` ($2^4 = 16$ subsets of primes `(2,3,5,7)`), `Iota_incidence` & `Gamma_overlap` (4-bit bitsets)",
        "latin_counterparts": "`LAT-K` (exact 7-bit bitwise complement `'4' ^ 'K' == 0x7F`), `LAT-D` (4th letter), `LAT-F` (4 affine vs. 4 nonlinear ANF coefficients)",
        "dilation_profile": (
            "- **Gap-Shift Address Scaling ($q_3 = \\lfloor 30/7 \\rfloor = 4$)**: In `(7, 10)`, index $x = 3$ shifts across omitted gap `3` to **`4`** ($y_3 = 3 + \\beta_{7,10}(3) = 3 + 1 = 4$), making `4` the first post-gap attained value and the 2nd digit of `W = 142857` (`10^2 mod 7 = 2 -> digit 4`).\n"
            "- **Code & Dimension Scaling (Rank `4` in `[8,4,4]` & `[7,4,3]`, Weight-4 Codewords, 4-Bit Nibbles)**: (1) `[8,4,4]` has message dimension `4`, distance `4`, and all 14 internal non-trivial codewords of weight `4`; (2) `[7,4,3]` places parity at `(1, 2, 4)` (`4 = 1 << 2`) and leaves **`4` free message seats `(3, 5, 6, 7)`** ($2^4 = 16$ codewords), matching the 4 affine and 4 nonlinear ANF coefficients of 3-variable Boolean functions; (3) in `word_reader_operator`, phase exponents cycle **modulo `4`** ($i^{b + 2(v \\mathbin{\\&} r)} \\in \\{\\pm 1, \\pm i\\}$), and on 4-bit words ($n = 2^4 = 16$), the operator basis splits as $136 + 120 = 256 = 4^4$ with orbit differences `(1, 4, 2, 8)`.\n"
            "- **Character & Quartic Energy Scaling**: (1) On $\\{-1, +1\\}^3$, $4(w_v - w_{-v}) = v_1 M_1 + v_2 M_2 + v_3 M_3 + v_1 v_2 v_3 M_{123}$; (2) in Coupled Constant Law 1 (`15*sigma*h^3*c^2 = 2*pi^5*k^4`), Boltzmann scaling enters at the **4th power $k^4$**; (3) in `nonlinear_energy_coenergy` ($\\lambda = i + i^3$), energy $E = \\frac{1}{2}i^2 + \\frac{3}{4}i^4$ and coenergy $E^* = \\frac{1}{2}i^2 + \\frac{1}{4}i^4$ share denominator **`4`**, summing to $i^4$.\n"
            "- **Matrix Scaling ($H_{16}$ Col 3)**: In `integer_h_prime_matrix()`, `4` is Column 3 (`bits = (0, 0, 1, 0)`, $\\nu_2(4) = 2$, the first squareful column where $\\Omega(4) = 2 > \\omega(4) = 1$ and $\\mu(4) = 0$)."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `4` pairs with `5` (`4 + 5 = 9`, symmetric eigenpair `(4 + 5)` with $C_9$-eigenvalue $+1$), straddling the midpoint `4.5` of `0..9`. "
            "Both `4` ($x=3$) and `5` ($x=4$) are **attained in $V = \\{0,1,2,4,5,7,8\\}$**, forming the adjacent interior pair `(4, 5)` between gaps `3` and `6`."
        ),
        "physical_serialization_role": (
            "Appears **8 times** across `numeral_character_rows()`: `('c', 6)`, `('h', 13)`, `('e_charge', 10)`, `('kB', 6)`, `('N_A', 6)`, `('alpha', 10)`, `('m_p_over_m_e', 11)`, and `('eps0', 4)`."
        ),
        "bound_carrier": (
            "4-bit kernel $\\mathbb{F}_2^4$ (`|K| = 16`), 4-state `admission_joint_parameters`, and Column 3 of $H_{16}$."
        ),
        "bound_quotient": (
            "4-bit nibble $x \\bmod 16$, phase $\\bmod 4$, and odd characters $(M_1, M_2, M_3, M_{123})$ on $\\{-1, 1\\}^3$."
        ),
        "bound_section": "`hamming7_kernel_chart(digits)` embedding 4-bit `0..15` onto data seats `(3, 5, 6, 7)`.",
        "bound_void": (
            "Zero forbidden pairs (`|N(R)| = 0`) on `admission_joint_parameters`; odd characters annihilate $w_v + w_{-v}$."
        ),
        "exaptation_from_whole": (
            "1. **Free `2 x 2 = 4` Cartesian Independence (`|N(R)| = 0` on `admission_joint_parameters`)**: `admission_joint_parameters` is the unique checked scene realizing **Archetype II (`|N(R)| = 0, |H(\\Omega)| = 1`)**, where all $2 \\times 2 = 4$ marginal combinations occur and the 4 agreement/disagreement contingency cells carry uniform unit weight `(1, 1, 1, 1)`.\n"
            "2. **How `4` Emerges as the Residual Message Dimension (`7 - 3 = 4`)**: In `[7,4,3]`, the 3 independent parity checks on `(1, 2, 4)` constrain 7 bits, leaving $7 - 3 = 4$ free message coordinates `(3, 5, 6, 7)` ($2^4 = 16$ codewords), and adding overall parity at seat `0` yields `[8,4,4]` where $8 - 4 = 4$."
        ),
        "exaptation_to_siblings": (
            "In the signed balance law, width $m = 4$ with $\\nu = (0, 1, 2, 1)$ ($N = 4$) gives $D = (-2, 2, 4, 4)$ and $D(0) = -4$, whose half-increments `(1, 2, 1, 0)` recover $\\nu$ in reverse order."
        ),
        "selective_null": (
            "Odd-character matrix $C_{\\text{odd}}$ ($4 \\times 8$) annihilates the 4D even cube subspace $w_v = w_{-v}$."
        ),
        "countercorollary_law": (
            f"ASCII `'4'` (`0x34 = 52 = 0b0110100`, weight 3) has 7-bit bitwise complement `0x7F ^ 0x34 = 0x4B` (`75 = 'K'`, [`LAT-K`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-K']}), matching Boltzmann $k^4$): `52 + 75 = 127` and bit-weight sum `3 + 4 = 7`. Both `'4'` (`0x34`) and `'K'` (`0x4B`) lie in the shared `[7,3,3]` subcode core (`syndrome = 0`)."
        ),
        "bespoke_sections": (
            (
                "The Pure Couple Base $4^L = (1 + 3)^L$: Zero Net Mass & Torque $L \\cdot 4^{L-1}$",
                (
                    "Across all $2^L$ binary parity vectors $v \\in \\{0, 1\\}^L$, each $L$-step affine run satisfies $W x_L = M(v)\\, x_0 + C(v)$ with dyadic modulus $W = 2^L$, ternary multiplier $M(v) = 3^{\\mathrm{wt}(v)}$, and signed lever mass $\\mu(v) = W - M(v) = 2^L - 3^{\\mathrm{wt}(v)}$. Because $2^L \\cdot 2^L = 4^L$ and $\\sum_{k=0}^L \\binom{L}{k} 3^k = (1 + 3)^L = 4^L$ share the **exact same base `4`**, the ensemble forms a **pure mechanical couple** ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8):\n\n"
                    "$$\\sum_{v \\in \\{0,1\\}^L} \\mu(v) \\;=\\; \\sum_{v \\in \\{0,1\\}^L} \\bigl(2^L - 3^{\\mathrm{wt}(v)}\\bigr) \\;=\\; 4^L - (1 + 3)^L \\;=\\; 0, \\qquad \\sum_{v \\in \\{0,1\\}^L} C(v) \\;=\\; L \\cdot 4^{L-1}.$$\n\n"
                    "| Run Length $L$ | Vector Count $2^L$ | Shared Couple Scale $4^L = (1 + 3)^L$ | Net Lever Mass $\\sum_{v} \\mu(v)$ | Net Couple Torque $\\sum_{v} C(v) = L \\cdot 4^{L-1}$ | Mean Offset $C(v)$ per Class |\n"
                    "|---:|---:|---:|---:|---:|---:|\n"
                    "| `1` | `2` | `4` | `0` (`+1 - 1`) | **`1`** | `1/2` |\n"
                    "| `2` | `4` | `16` | `0` (`+3 + 1 + 1 - 5`) | **`8`** | `2` |\n"
                    "| `3` | `8` | `64` | `0` | **`48`** | `6` |\n"
                    "| `4` | `16` | `256` | `0` | **`256`** | `16` |\n\n"
                    "At $L = 4$, the net torque $4 \\cdot 4^3 = 256$ equals the couple scale $4^4 = 256$ itself (`mean C(v) = 256 / 16 = 16`), while every individual run acts at rest as a dilation of ratio $M(v)/W$ about its barycenter $c(v) = C(v)/\\mu(v)$."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Pure Couple Base $4^L$ & Free Product Check**: Why does $\\sum_{v \\in \\{0,1\\}^L} (2^L - 3^{\\mathrm{wt}(v)})$ vanish for every $L \\ge 1$, what is $\\sum_{v \\in \\{0,1\\}^4} C(v)$, and why is `|N(R)| = 0` on `admission_joint_parameters`?",
                "$\\sum 2^L = 2^L \\cdot 2^L = 4^L$ matches $\\sum 3^{\\mathrm{wt}(v)} = (1 + 3)^L = 4^L$, giving zero net mass $\\sum \\mu(v) = 0$; at $L = 4$, $\\sum C(v) = 4 \\cdot 4^3 = 256$; on `admission_joint_parameters`, all $2 \\times 2 = 4$ joint pairs occur (`|N(R)| = 0`).",
            ),
        ),
        "are_oeis": "Quaternary powers $4^n$, multiples of four $4n$, quotient step $\\lfloor 10x/7 \\rfloor = 4$ at $x=3$, couple torque $n \\cdot 4^{n-1}$",
        "not_oeis": "Integers not divisible by `4` ($n \\bmod 4 \\ne 0$), dyadic half-scale $2^n = \\sqrt{4^n}$",
    },
    {
        "id": "DIGIT-5",
        "filename": "NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md",
        "digit_int": 5,
        "symbol_display": "`5` (`DIGIT-5`, `0x35 = 53`, quinary offset `5` & `5 * 10 === 1 (mod 7)`, 5 coupled laws, rank-5 `W*c <-> G*c`, $H_{16}$ col 4)",
        "glyphs": ("5",),
        "name": "Numeral `5` — Quinary Midpoint Offset `5` & Modular Inverse `5 * 10 === 1 (mod 7)`, Five Coupled Constant Equations, Rank-5 Intertwiner `W*c <-> G*c` & `C9(5) = 4`",
        "short_title": "Quinary Midpoint, Inverse 5 * 10 === 1 (mod 7), Five Constant Laws & C9(5) = 4",
        "operator_atlas_ids": "Quinary midpoint offset `5` (`|a(4)| = 2 > 1` at 1-based term `5`), modular inverse `5 * 10 === 1 (mod 7)`, 5 coupled constant equations (`constant_equations` / `constant_completion`), rank-5 eigenpair intertwiner (`rank(W) = rank(G) = 5`)",
        "primary_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:finite_return",
            "interaction_constitution:join_projection_order",
        ),
        "greek_interlocks": "`nu_p` ($\\nu_5(n)$ at $p = 5$, third prime in `(2, 3, 5)`), `Pi_prod` (third prime `5` in `(2,3,5,7)`), `sigma` (Stefan-Boltzmann `2*pi^5*k^4`)",
        "latin_counterparts": "`LAT-J` (exact 7-bit bitwise complement `'5' ^ 'J' == 0x7F` — $J_5 = \\mathrm{diag}(1,1,1,-1,-1)$), `LAT-E` (5th letter), `LAT-S` (5 dependent constants `S, sigma, epsilon, Rinfty, Rgas`)",
        "dilation_profile": (
            "- **Quinary Midpoint Offset & Modular Inverse Scaling (`5 * 10 === 1 (mod 7)`)**: (1) In the signed profile sequence `0, 1, 0, 0, 2, 1, 1, -1, ...`, **1-based position `5`** (0-based $j = 4$, slice $s = 2, k = 0, \\nu = (2), h = 1 \\implies D(1) = 2$) is the **first position where $|a(j)| > 1$**, while `5 = 10 / 2` marks the quinary half-radix midpoint of base `10`; (2) modulo `7`, **`5` is the exact multiplicative inverse of `10`** ($5 \\cdot 10 = 50 = 7 \\cdot 7 + 1 \\equiv 1 \\pmod 7$), defining the CRT weight $50 \\equiv 1 \\pmod 7$ in $x \\bmod 70 = (50(x \\bmod 7) + 21(x \\bmod 10)) \\bmod 70$.\n"
            "- **Gap-Shift Address Scaling ($q_4 = \\lfloor 40/7 \\rfloor = 5$)**: In `(7, 10)`, index $x = 4$ shifts across omitted gap `3` ($\\beta_{7,10}(4) = \\lfloor 12/7 \\rfloor = 1$) to land on **`5`** ($4 + 1 = 5$), the 5th digit of `142857` (`5/7 = 0.714285...`, row $r = 2$ of the cyclic carry table).\n"
            "- **Algebraic Constant-System Scaling (`5` Coupled Constant Equations & `5` Dependent Slots)**: `constant_equations(q)` specifies **5 joint equations** solving for **5 dependent constants** (`S, sigma, epsilon, Rinfty, Rgas`) from $16 - 5 = 11$ independent slots, with Jacobian minor $5760\\,\\alpha\\,h^5\\,c^3$ (exponent **`5`** on $h^5$, matching $2\\pi^5 k^4$ in Coupled Constant Law 1).\n"
            "- **Eigenpair Intertwiner Scaling (`rank(W) = rank(G) = 5` & $J_5 = \\mathrm{diag}(1,1,1,-1,-1)$)**: The 5 decimal $C_9$-complement pairs (`(1+8), (4+5), (2+7)` of eigenvalue $+1$ and `(3-6), (0-9)` of eigenvalue $-1$) form a **rank-5 subspace** satisfying $T_{\\text{word}} W = W J_5$ and $C_9 G = G J_5$.\n"
            "- **Matrix & Code-Seat Scaling ($H_{16}$ Col 4 & 2nd Free Seat `5`)**: In `integer_h_prime_matrix()`, `5` is Column 4 (`bits = (1, 0, 1, 0)`, $\\nu_5(5) = 1$), and in `hamming7_kernel_chart`, seat **`5`** is the **2nd free data seat** in `(3, 5, 6, 7)` (and 2nd active bit of `{3, 5, 7}`)."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `5` pairs with `4` (`5 + 4 = 9`). "
            "Because $10 = 2 \\times 5$, `5` is the odd prime divisor of base `10` that joins `2` to give terminating decimals (`1/2 = 0.5`, `1/5 = 0.2`), while primes coprime to `2` and `5` (starting with `3` and `7`) generate purely periodic reptends (`1/3 = 0.333...`, `1/7 = 0.142857...`)."
        ),
        "physical_serialization_role": (
            "Appears **8 times** across `numeral_character_rows()`: `('c', 7)`, `('h', 9)`, `('alpha', 6)`, `('alpha', 8)`, `('m_p_over_m_e', 6)`, `('mu0', 3)`, `('eps0', 3)`, and `('G_F', 11)` (`1.1663787e-5`), plus fixture base value `zeta = 5*scale`."
        ),
        "bound_carrier": (
            "5-state scenes `empty_source_not_zero` and `finite_return` (`|K|=5`), 5-law constant manifold, and Column 4 of $H_{16}$."
        ),
        "bound_quotient": (
            "5-adic valuation $\\nu_5(n)$, residue $x \\bmod 5$, and 5-component residual `constant_equations(q) == 0`."
        ),
        "bound_section": "`constant_completion(independent)` lifting 11 independent slots to 16 coordinates, and CRT inverse $5 \\cdot 10 \\equiv 1 \\pmod 7$.",
        "bound_void": (
            "Size-2 primary fibers (`U = 1, M = 4`) on `finite_return` & `join_projection_order`; 5D $J_5$ eigen-intertwiner."
        ),
        "exaptation_from_whole": (
            "**How the 5-Dimensional $J_5 = \\mathrm{diag}(1,1,1,-1,-1)$ Split Emerges from `(7, 10)`**: Partitioning the 10 decimal digits `0..9` into the 5 $C_9$-complement pairs `(1,8), (4,5), (2,7), (3,6), (0,9)` places the **3 reptend pairs of `142857` in the $+1$ symmetric block (dim `3`)** and the **2 complementary pairs of `{0,3,6,9}` in the $-1$ antisymmetric block (dim `2`)**, summing to $3 + 2 = 5 = \\mathrm{rank}(J_5)$."
        ),
        "exaptation_to_siblings": (
            "In the least-companion-base index sequence $a(n) = 2, 3, 10, 6, 15, \\dots$, $p_3 = 5$ has least companion base $a(3) = 3$, directly linking `DIGIT-3` and `DIGIT-5`."
        ),
        "selective_null": (
            "Jacobian $C_{5 \\times 16}$ of `constant_equations(q)` annihilates the 11D tangent space of `constant_completion`."
        ),
        "countercorollary_law": (
            f"ASCII `'5'` (`0x35 = 53 = 0b0110101`, weight 4, alternating low 6 bits `10101`) has 7-bit bitwise complement `0x7F ^ 0x35 = 0x4A` (`74 = 'J'`, [`LAT-J`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-J']}) / $J_5$): `53 + 74 = 127` and bit-weight sum `4 + 3 = 7`."
        ),
        "bespoke_sections": (
            (
                "Quinary Midpoint Offset `5` & Modular Inverse $5 \\cdot 10 \\equiv 1 \\pmod 7$ on the 70-Cell Torus",
                (
                    "Across both the signed balance sequence and the `(7, 10)` Chinese Remainder Theorem torus ([`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md), [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)), numeral `5` anchors two exact algebraic inversions without external catalog conventions:\n\n"
                    "1. **Modular Inverse of Base `10` Modulo `7` (`5 * 10 === 1 (mod 7)`)**: Because $5 \\cdot 10 = 50 = 7 \\cdot 7 + 1$, multiplying any remainder $r = (10x) \\bmod 7$ by **`5`** modulo `7` inverts the decimal shift $x \\mapsto 10x \\bmod 7$ in one step ($s(7, 10; r) = 5r \\bmod 7$), and defines the orthogonal idempotent $e_7 = 50$ ($50 \\equiv 1 \\pmod 7$, $50 \\equiv 0 \\pmod{10}$) on $\\mathbb{Z}/70\\mathbb{Z}$:\n\n"
                    "$$5 \\cdot 10 \\;\\equiv\\; 1 \\pmod 7, \\qquad x \\bmod 70 \\;=\\; \\bigl(50\\,(x \\bmod 7) + 21\\,(x \\bmod 10)\\bigr) \\bmod 70.$$\n\n"
                    "2. **Quinary Half-Radix Midpoint & First Non-Unit Profile Amplitude**: In base $B = 10 = 2 \\cdot 5$, `5` bisects the radix interval (`1/2 = 5/10`) and pairs with `4` across the nine's-complement mirror `4.5`. Simultaneously, in the flattened signed-balance sequence `0, 1, 0, 0, 2, 1, 1, -1, ...`, 1-based index **`5`** ($s = 2, \\nu = (2), D(1) = 2$) is the exact threshold where $|D(h)|$ first exceeds `1`, while on $K_6$ (`6` vertices), `5 = 6 - 1` is the exact dimension of the cut-potential subspace $\\mathrm{im}(D)$."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Modular Inverse `5 * 10 === 1 (mod 7)` & CRT Check**: Why does $s(r) = 5r \\bmod 7$ invert $r = 10x \\bmod 7$ on $\\{0..6\\}$, and what role does $50 = 5 \\cdot 10$ play modulo `70`?",
                "Since $5 \\cdot 10 = 50 = 7(7) + 1 \\equiv 1 \\pmod 7$, $5(10x) \\equiv x \\pmod 7$ for every $x \\in \\{0..6\\}$, and $50$ is the unique CRT idempotent satisfying $50 \\equiv 1 \\pmod 7$ and $50 \\equiv 0 \\pmod{10}$.",
            ),
        ),
        "are_oeis": "Quinary powers $5^n$, 5-adic valuation $\\nu_5(n)$, multiples of five $5n$, CRT inverse $5 \\cdot 10 \\equiv 1 \\pmod 7$",
        "not_oeis": "Integers coprime to `5` ($n \\bmod 5 \\ne 0$), odd prime progression $p_n$ ($p_3 = 5$)",
    },
    {
        "id": "DIGIT-6",
        "filename": "NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md",
        "digit_int": 6,
        "symbol_display": "`6` (`DIGIT-6`, `0x36 = 54`, 2nd gap selector `6 in {3,6,9}` at cut `2/3`, `[10,6,4]` dim `6`, reptend period `6`, $T^6 = I$, $H_{16}$ col 5)",
        "glyphs": ("6",),
        "name": "Numeral `6` — Second `(7,10)` Gap Selector `6` (Cut `2/3`), `[10,6,4]` Dimension `6`, Reptend Period $\\varphi(7) = 6$, Order-6 Action $T$, Rank-6 Orbit Space & `C9(6) = 3`",
        "short_title": "Second (7,10) Gap Selector, [10,6,4] Dimension 6, Reptend Period phi(7) = 6 & C9(6) = 3",
        "operator_atlas_ids": "Second omitted `(7,10)` gap `6 in !V = {3, 6, 9}` at cut `2/3`, zero-sum orbit projector (`rank B = 6`), 6-place reptend $10^6 - 1 = 7 \\cdot 142857$",
        "primary_scenes": (
            "magnetic:electromagnetic_gauge_transport",
            "interaction_constitution:quantum_context_return",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`Phi` & `phi` ($\\varphi(7) = 6$, $\\varphi(9) = 6$, $\\Phi_7(10) = (10^6-1)/9 = 111111$), `tau` ($\\tau(6) = 4$ divisors `1,2,3,6`), `omega` ($\\omega(6) = 2$ primes `2,3`), `Delta` ($\\Delta_6 = 6$)",
        "latin_counterparts": "`LAT-I` (exact 7-bit bitwise complement `'6' ^ 'I' == 0x7F`), [`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md) (2nd selector `6` in `{3,6,9}`), `LAT-F` (6th letter), `LAT-G` (`electromagnetic_gauge_transport` `|K| = 6`)",
        "dilation_profile": (
            "- **Dimension & Period Scaling (`[10, 6, 4]` Dim `6`, Reptend Period `6` = $\\varphi(7)$, Order-`6` Action $T$)**: (1) In the code tower `[10, 6, 4]` $\\leftrightarrow$ `[8, 4, 4]` $\\leftrightarrow$ `[7, 4, 3]` ([`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md)), **`6`** is the message dimension $k = 6$ of `[10, 6, 4]` (`10 - 6 = 4` parity checks), the period **`6`** of `W = 142857` ($10^6 - 1 = 999999 = 7 \\times 142857$, carry recurrence $u_j = a_j + 10c_j - c_{j+1}$ over $j \\bmod 6$), and the $\\binom{4}{2} = 6$ pairwise edges of the tetrahedron; (2) the `[8,4,4]` binary truth action $T = (13, 3, 10, 2)$ has **order `6`** on truth word `2` (`T^j(2) = 2, 3, 14, 11, 12, 8` for $0 \\le j < 6$), while its nilpotent residual $N = T^3 + I$ cycles through **`9, 15, 6, 9, 15, 6`** ($\\ker N = \\mathrm{im}\\,N = \\{0, 6, 9, 15\\}$) with incidence refinement $C_6 + C_9 = 1, \\lambda = 6C_6 + 9C_9$.\n"
            "- **Gap-Selector & Partition-Cut Scaling (`6` Is the 2nd Selector in `{3, 6, 9}` at Cut `2/3`)**: In $q_r = \\lfloor 10r/7 \\rfloor = (0, 1, 2, 4, 5, 7, 8, 10)$, between $r = 4$ ($q_4 = 5$) and $r = 5$ ($q_5 = 7$), the staircase omits **`6`** at normalized wall cut **`2/3`** ($z_4 = 1 \\implies q_4 + 1 = 6$). On the 10-slot carrier `[10,6,4]`, **`6`** separates `[4, 5]` from `[7, 8]`, incrementing $\\beta_{7,10}(x)$ from `+1` to `+2` ($y_5 = 5 + 2 = 7, y_6 = 6 + 2 = 8$) and matching the abstraction from concrete elements to signature arities and diagrams.\n"
            "- **Rank & Bijection Scaling (`rank B = 6`, $3! = 6$ Bijections, 6 Technical Greek Variants, 6 Yukawa Fields)**: (1) On `{6,9,15} x {6,9,15}`, the zero-sum fluctuation projector $B = 3I - A$ has **`rank B = 6`** (`3 + 6 = 9`); (2) there are **$3! = 6$ bijections** between `{3, 6, 9}` and `{6, 9, 15}`, with **`6`** being the unique overlap `{3, 6, 9} ∩ {6, 9, 15} = {6}` without privileging any bijection by cardinality alone; (3) each glyph entry carries **6 native fields**, and there are **6 technical Greek variants** (`VAR-*`) and **6 Yukawa fields** `(Q, u, d, L, e, Phi)`.\n"
            "- **Matrix & Code-Seat Scaling ($H_{16}$ Col 5 & 3rd Free Seat `6`)**: In `integer_h_prime_matrix()`, `6 = 2 * 3` is Column 5 (`bits = (0, 1, 1, 0)`, $\\nu_2(6) = 1, \\nu_3(6) = 1$, $\\omega(6) = 2, \\mu(6) = +1$), and in `hamming7_kernel_chart`, seat **`6`** is the **3rd free data seat** in `(3, 5, 6, 7)`."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `6` pairs with `3` (`6 + 3 = 9`) in the $-1$-eigenvector difference `(3 - 6)`. "
            "In the 7-row cyclic reptend carry table, row $r = 6$ is the carry-free shift `u = (8, 5, 7, 1, 4, 2)` (`c = 000000`, `a = 857142 = 6 * 142857`), and trace invariant $\\Delta_6 = 6$ satisfies $\\Delta_3 + \\Delta_6 = 3 + 6 = 9$."
        ),
        "physical_serialization_role": (
            "**Most frequent digit in `numeral_character_rows()` (21 occurrences out of 165)**: "
            "appearing in `'Delta_nu_Cs'`, `'h'` (`6.62607015e-34`, three `'6'`s), `'e_charge'`, `'kB'`, `'N_A'` (`6.02214076e23`), `'K_cd'` (`683`), `'alpha'`, `'m_p_over_m_e'`, `'mu0'`, and `'G_F'` (`1.1663787e-5`, plus uncertainty `'6e-12'`)."
        ),
        "bound_carrier": (
            "6-state `electromagnetic_gauge_transport`, cyclic ring $\\mathbb{Z}/6\\mathbb{Z}$, $K_6$ vertices, and Column 5 of $H_{16}$."
        ),
        "bound_quotient": (
            "Modulo-6 phase $j \\bmod 6$, zero-sum projector $B = 3I - A$ (`rank 6`), and loop EMF in gauge transport."
        ),
        "bound_section": "Carry-normalized digit $0 \\le a_j \\le 9$ in $u_j = a_j + 10 c_j - c_{j+1}$ and 3rd free seat `6`.",
        "bound_void": (
            "Loop EMF merges 3 gauge shifts (`U = 2, M = 5`) on `electromagnetic_gauge_transport`; 6 residual rows in $H_{16}$."
        ),
        "exaptation_from_whole": (
            "**Why `6` Is the First Perfect Number ($1 + 2 + 3 = 6 = 1 \\times 2 \\times 3$) and the Multiplicative Period of `7`**: Because $7$ is prime, its non-zero residues $\\{1, 2, 3, 4, 5, 6\\} = (\\mathbb{Z}/7\\mathbb{Z})^\\times$ form a cyclic group of order $\\varphi(7) = 6$ generated by `3` or `5` (and by $10 \\equiv 3 \\pmod 7$), forcing $1/7$ to visit all **6** non-zero remainders before returning to `1`."
        ),
        "exaptation_to_siblings": (
            "In `(7, 10)`, the two interior gaps `3` and `6` sum to the terminal gap `3 + 6 = 9` ($\\Delta_3 + \\Delta_6 = 9$), and in the least-companion-base sequence $a(n)$, $a(5) = 6$ is the least companion base for $p_5 = 11$."
        ),
        "selective_null": (
            "Fluctuation projector $B = 3I - A$ (`rank 6`) annihilates the 3D orbit-constant subspace $\\mathrm{im}(A)$ ($B A = 0$)."
        ),
        "countercorollary_law": (
            f"ASCII `'6'` (`0x36 = 54 = 0b0110110`, weight 4) has 7-bit bitwise complement `0x7F ^ 0x36 = 0x49` (`73 = 'I'`, [`LAT-I`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-I']})): `54 + 73 = 127` and bit-weight sum `4 + 3 = 7`. Under `hamming7_return` (`syn = 2, lead = 2`), `'6'` and `'I'` decode directly onto complementary shared `[7,3,3]` codewords `'4'` (`0x34 = 52`) and `'K'` (`0x4B = 75`)."
        ),
        "bespoke_sections": (
            (
                "Cut–Cycle Hodge Preservation Law on $K_6$ ($D^* D = 6I - J$, `5 + 10 = 15` Edges)",
                (
                    "On the 6-vertex complete graph $K_6$ (`6` vertices, $\\binom{6}{2} = 15$ oriented edges), the coboundary difference operator $(Df)_{(u, v)} = f(v) - f(u)$ and its divergence adjoint $D^*$ satisfy the exact Laplacian identity ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8):\n\n"
                    "$$D^* D \\;=\\; 6I - J.$$\n\n"
                    "- **Exact `5 + 10 = 15` Hodge Decomposition**: Because $6I - J$ has kernel $\\mathrm{span}(\\mathbf{1})$ of dimension `1` and uniform eigenvalue **`6`** on the `5`-dimensional zero-sum vertex subspace, $\\mathbb{R}^{15} = \\mathrm{im}(D) \\oplus \\ker(D^*)$ splits orthogonally into **`5` cut dimensions** (exact endpoint potential differences $Df$) plus **`10` cycle dimensions** ($\\binom{6-1}{2} = 10$ independent triangle circulations $c \\in \\ker(D^*)$).\n"
                    "- **Gauge-Invariant Circulation Preservation**: Shifting vertex potentials $f \\mapsto f + \\delta f$ alters only the `5`-dimensional cut component $Df$ while leaving the `10`-dimensional cycle circulation $c$ identically invariant ($D^*(c) = 0$), mirroring `electromagnetic_gauge_transport` (`|K| = 6`) where loop EMF stays invariant across gauge shifts."
                ),
            ),
            (
                "Standard Model Higgs–Yukawa `[7,4,3]` Sign-Group Kernel (`6` Fields $\\to$ `8` Signs $\\to$ `7` Columns $\\to$ `4` Global)",
                (
                    "Across one generation of **6 chiral/scalar Standard Model fields** $(Q, u^c, d^c, L, e^c, \\Phi)$ coupled by the three renormalizable Yukawa interactions $\\mathcal{L}_Y = Y_u Q u^c \\tilde{\\Phi} + Y_d Q d^c \\Phi + Y_e L e^c \\Phi$, generation-uniform $\\mathbb{Z}_2$ field-sign transformations $(\\pm 1)^6$ satisfy three independent bilinear parity equations ($s_Q s_u s_\\Phi = +1,\\; s_Q s_d s_\\Phi = +1,\\; s_L s_e s_\\Phi = +1$):\n\n"
                    "$$(s_Q,\\, s_{u^c},\\, s_{d^c},\\, s_L,\\, s_{e^c},\\, s_\\Phi) \\;=\\; (a,\\, a c,\\, a c,\\, b,\\, b c,\\, c) \\;\\in\\; \\{+1, -1\\}^6 \\qquad (a, b, c \\in \\{\\pm 1\\}).$$\n\n"
                    "- **`6 -> 8 -> 7 -> 4` Exact Quotient Tower (`evaluation order`)**: Solving the `3` Yukawa constraints on `6` fields FIRST leaves $2^{6-3} = \\mathbf{8}$ sign symmetries (`DIGIT-8`), whose **`7` non-trivial elements** index the `7` nonzero parity-check columns of `[7,4,3]` (`DIGIT-7`). Quotienting NEXT modulo the embedded gauge center $-I_2 \\in Z(\\mathrm{SU}(2)_L)$ — which acts as $(-1, +1, +1, -1, +1, -1)$ at $(a, b, c) = (-1, -1, -1)$ on $\\mathrm{SU}(2)_L$ doublets $(Q, L, \\Phi)$ — reduces the `8` formal sign symmetries to **`8 / 2 = 4` physical global $\\mathbb{Z}_2$ symmetries** (`DIGIT-4`: identity, $(-1)^{3B}$, $(-1)^L$, and $(-1)^{3B+L} = (-1)^F$)."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**$K_6$ Cut–Cycle Hodge Check**: On the 6-vertex complete graph $K_6$, what is $D^* D$, how do the `15` edge dimensions split between cuts and cycles, and why is cycle circulation $c$ preserved under potential shifts?",
                "$D^* D = 6I - J$ has rank `5` (`6 - 1`), splitting $\\mathbb{R}^{15}$ orthogonally into `5` cut dimensions ($\\mathrm{im}(D)$) and `10` cycle dimensions ($\\ker(D^*)$, `5 + 10 = 15`); since $\\mathrm{im}(D) \\perp \\ker(D^*)$, adding any potential gradient $D(\\delta f)$ leaves cycle circulation $c$ unchanged.",
            ),
            (
                "**Standard Model Higgs–Yukawa `6 -> 8 -> 7 -> 4` Sign-Group Check**: How do the 6 fields $(Q, u^c, d^c, L, e^c, \\Phi)$ produce `8` sign symmetries, `7` nonzero `[7,4,3]` columns, and `4` physical global symmetries?",
                "Three Yukawa invariance equations on $(\\pm 1)^6$ leave $2^{6-3} = 8$ sign tuples $(a, ac, ac, b, bc, c)$ (`7` non-identity elements matching the `7` nonzero columns of $\\mathbb{F}_2^3$); quotienting by the gauge-center element $(-1, +1, +1, -1, +1, -1) = -I_2 \\in Z(\\mathrm{SU}(2)_L)$ reduces `8 -> 4` physical global $\\mathbb{Z}_2$ symmetries.",
            ),
        ),
        "are_oeis": "Even perfect numbers $2^{p-1}(2^p - 1)$ starting with `6`, senary multiples $6n$, senary powers $6^n$",
        "not_oeis": "Integers coprime to `6` ($\\gcd(n, 6) = 1$: $6k \\pm 1 = 1, 5, 7, 11, 13, \\dots$)",
    },
    {
        "id": "DIGIT-7",
        "filename": "NUM_07_SEVEN_HAMMING_LOCUS_AND_REPTEND_PRIME_DOSSIER.md",
        "digit_int": 7,
        "symbol_display": "`7` (`DIGIT-7`, `0x37 = 55`, `(m,B)=(7,10)` width `7`, `[7,4,3]` length `7`, $7 \\times 142857 = 999999$, $H_{16}$ col 6)",
        "glyphs": ("7",),
        "name": "Numeral `7` — `[7,4,3]` Fano/Hamming Aperture Width `7`, Reptend Prime Divisor $7 \\times 142857 = 999999$, $\\det(X) = 7$ & `C9(7) = 2`",
        "short_title": "[7,4,3] Hamming Width 7, Reptend Prime 7 * 142857 = 999999, det(X) = 7 & C9(7) = 2",
        "operator_atlas_ids": "`(m, B) = (7, 10)` floor-section & cyclic carry law, `[7,4,3]` 7 columns of $\\mathbb{F}_2^3$, $7 \\times 142857 = 999999$, $10 \\times 10$ circulant determinant $\\det(X) = 7$",
        "primary_scenes": (
            "interaction_constitution:quantum_context_return",
            "magnetic:section_independent_calibration",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`epsilon` & `kappa` (7-bit Hamming word `0..127`, 7 non-zero syndromes `1..7`), `Pi_prod` (4th prime `7` in `(2,3,5,7)` with primorial `210`), `rho` (`modulus` up to `7`), `Phi` & `phi`",
        "latin_counterparts": "`LAT-H` (7-bit bitwise complement `'7' ^ 'H' == 0x7F` — parity-check matrix $H$), `LAT-G` (Catalan $G = 7 \\cdot \\text{scale}$ in Coupled Constant Law 0), `LAT-Q`, `FOUNDATIONAL-Q`",
        "dilation_profile": (
            "- **Aperture / Space Scaling ($m = 7$ in `(7, 10)` & `[7,4,3]` Code Length `7`)**: (1) In `(7, 10)`, $m = 7$ is the size of the attained floor section $V = \\{\\lfloor 10x/7 \\rfloor : 0 \\le x < 7\\} = \\{0, 1, 2, 4, 5, 7, 8\\}$ (`|V| = 7`), whose $10 \\times 10$ circulant matrix $X_{s,t} = 1[(s+t) \\bmod 10 \\notin \\{3,6,9\\}]$ has **$\\det(X) = 7$** (with complementary $\\det(Y) = -3$ and $Y^{-1} = -X^{-1} + J/21$ where $21 = 7 \\times 3$); (2) in `[7,4,3]`, $7 = 2^3 - 1$ counts the non-zero vectors of $\\mathbb{F}_2^3$, the 7 columns of $H$, the 7 non-zero syndromes, the 7 weight-3 Fano lines, the 7 weight-4 complements, and the **4th free data seat `7`** in `(3, 5, 6, 7)` (and 3rd active bit of `{3, 5, 7}`).\n"
            "- **Gap-Shift Address Scaling ($q_5 = \\lfloor 50/7 \\rfloor = 7$)**: At $x = 5$, two omitted gaps (`3` and `6`) lie below $q_5$, shifting $x = 5$ to $y_5 = 5 + \\beta_{7,10}(5) = 5 + 2 = 7$.\n"
            "- **Multiplicative Seam Scaling ($7 \\times 142857 = 999999 = 10^6 - 1$)**: In the 7-row cyclic reptend carry table, row $r = 3$ has multiplier **`7`**, carrying $W = 142857$ to $7 W = 999999 = Q = 10^6 - 1$.\n"
            "- **Calibration & Context Scaling (`quantum_context_return` `|K|=7` & `section_independent_calibration` 7 Target Laws)**: `quantum_context_return` spans `|K| = 7` Bloch states, and `section_independent_calibration` evaluates `7` simultaneous target laws.\n"
            "- **Matrix Scaling ($H_{16}$ Col 6)**: In `integer_h_prime_matrix()`, `7` is Column 6 (`bits = (1, 1, 1, 0)`, $\\nu_7(7) = 1$, the all-ones 3-bit Mersenne column)."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `7` pairs with `2` (`7 + 2 = 9`, symmetric eigenpair `(2 + 7)`). "
            "In `W = 142857`, `7` is the terminal 6th digit, since $7 \\times 7 = 49 \\equiv 9 \\pmod{10}$ forces $7 \\times 142857$ to terminate in `9`."
        ),
        "physical_serialization_role": (
            "Appears **15 times** across `numeral_character_rows()`, matching the **7 exact SI defining constants** (vs. 6 recommended estimates), leading digit `'7'` of `'alpha = 7.2973525643e-3'`, and two `'7'`s in `'Delta_nu_Cs = 9192631770'` and `'G_F = 1.1663787e-5'`."
        ),
        "bound_carrier": (
            "7-state `quantum_context_return`, 7-bit `[7,4,3]` space $\\mathbb{F}_2^7$, section $V$ (`|V| = 7`), and Column 6 of $H_{16}$."
        ),
        "bound_quotient": (
            "Heptadic quotient $\\lfloor(u + h - 1)/7\\rfloor$, remainder $u \\bmod 7$, syndrome $L(w) \\in \\{0..7\\}$, and $\\nu_7(n)$."
        ),
        "bound_section": "Floor section $V = \\{\\lfloor 10x/7 \\rfloor : 0 \\le x < 7\\} = \\{0, 1, 2, 4, 5, 7, 8\\}$ and 4th data seat `7`.",
        "bound_void": (
            "Omits $!V = \\{3, 6, 9\\}$ in `(7, 10)`; $z$-axis merges 5 equatorial Bloch states (`U = 4, M = 6`)."
        ),
        "exaptation_from_whole": (
            f"**Why `'7'` and `'H'` Are Exact 7-Bit Bitwise Complements Across the 3-Bit / 4-Bit Seam (`'7' ^ 'H' == 0x7F`)**: ASCII `'7'` (`0x37 = 55 = 0b0110111`) has low nibble `0111` (`7`, the three active syndrome bits of $\\mathbb{{F}}_2^3$), while `'H'` (`0x48 = 72 = 0b1001000`, [`LAT-H`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-H']}), the `[7,4,3]` parity-check matrix $H$) has low nibble `1000` (`8`, the parity bit extending `[7,4,3]` to `[8,4,4]`): `55 + 72 = 127 = 2^7 - 1` (`0x7F`)."
        ),
        "exaptation_to_siblings": (
            "In the $10 \\times 10$ circulant deck law, $\\det(X) = 7$ (attained width) and $\\det(Y) = -3$ (omitted width) multiply to $-21$, giving the exact Sherman-Morrison coupling denominator in $Y^{-1} = -X^{-1} + \\frac{1}{21}J$."
        ),
        "selective_null": (
            "$3 \\times 7$ parity-check matrix $H$ maps $\\mathbb{F}_2^7 \\to \\mathbb{F}_2^3$, annihilating the 16-word `[7,4,3]` code $\\ker(H)$."
        ),
        "countercorollary_law": (
            "ASCII `'7'` (`0x37 = 55 = 0b0110111`, weight 5) $\\oplus$ `'H'` (`0x48 = 72 = 0b1001000`, weight 2) $= \\mathtt{0x7F}$ (`55 + 72 = 127`, bit-weight sum `5 + 2 = 7`). On `(7, 10)`, $|V| = 7$ and $|!V| = 3$ satisfy $|V| + |!V| = 10$ and $\\det(X) + |\\det(Y)| = 7 + 3 = 10$."
        ),
        "bespoke_sections": (
            (
                "The Length-7 Three-Rulers Witness `(W, M, u, v, C) = (128, 81, 7, 5, 73)`",
                (
                    "Starting at $x_0 = 7$ under the compressed step map $T(x) = x/2$ (even) or $(3x + 1)/2$ (odd), the length-$L = 7$ trajectory walks $7 \\to 11 \\to 17 \\to 26 \\to 13 \\to 20 \\to 10 \\to 5$ with parity vector $(1, 1, 1, 0, 1, 0, 0)$ ($k = 4$ odd steps). Its affine run class $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ ($128 = 2^7$, $81 = 3^4$) has positive lever mass $\\mu = W - M = 128 - 81 = 47 > 0$ and descent $\\Delta = u - v = 7 - 5 = 2 \\ge 1$, exemplifying the **Three-Rulers Identity** and **Double Semigroup-Gap Descent Law** at rest ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8; [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)):\n\n"
                    "$$73 \\;=\\; W v - M u \\;=\\; 128 \\cdot 5 - 81 \\cdot 7 \\;=\\; 640 - 567,$$\n\n"
                    "$$73 \\;=\\; \\mu u - W \\Delta \\;=\\; 47 \\cdot 7 - 128 \\cdot 2 \\;=\\; 329 - 256,$$\n\n"
                    "$$73 \\;=\\; \\mu v - M \\Delta \\;=\\; 47 \\cdot 5 - 81 \\cdot 2 \\;=\\; 235 - 162.$$\n\n"
                    "- **Simultaneous Three-Semigroup Gap Witness**: Because $0 < 73 < 81 < 128$ and $47 < 73 < 94 = 2 \\cdot 47$, the offset $C = 73$ cannot be written as a non-negative integer combination of any two of the three rulers $(W, M, \\mu) = (128, 81, 47)$:\n\n"
                    "$$73 \\;\\notin\\; \\langle 128, 81 \\rangle \\;\\cup\\; \\langle 81, 47 \\rangle \\;\\cup\\; \\langle 128, 47 \\rangle.$$\n\n"
                    "- **Omitted Floor-Quotient Count**: In $V_{81, 128} = \\{\\lfloor 128 x / 81 \\rfloor : 0 \\le x < 81\\} \\subset \\{0, \\dots, 127\\}$, the count of omitted integers strictly below $\\lfloor 128 \\cdot 5 / 81 \\rfloor = 7$ is $\\lfloor \\mu v / M \\rfloor = \\lfloor 47 \\cdot 5 / 81 \\rfloor = \\lfloor 235 / 81 \\rfloor = 2$, matching $\\Delta = \\lfloor \\mu v / M \\rfloor - \\lfloor C / M \\rfloor = 2 - 0 = 2$."
                ),
            ),
            (
                "Guardian Duad-Defect Determinant $\\det(2 I_7 + J_7) = 576 = 24^2$ & 7-Point Fano Gram Closure",
                (
                    "Across the $7$ points/lines of the `[7,4,3]` Fano design (and duad-incidence complement over $\\mathbb{Z}$), the $7 \\times 7$ symmetric **Guardian Duad-Defect Matrix** $G_7 = 2 I_7 + J_7$ has spectrum $\\{2 + 7 = 9\\text{ (mult }1\\text{)},\\; 2\\text{ (mult }6\\text{)}\\}$, giving an exact square integer determinant:\n\n"
                    "$$\\det(2 I_7 + J_7) \\;=\\; 2^6(2 + 7) \\;=\\; 64 \\times 9 \\;=\\; 576 \\;=\\; 24^2, \\qquad (2 I_7 + J_7)^{-1} \\;=\\; \\frac{1}{18}(9 I_7 - J_7).$$\n\n"
                    "- **Exact Square Discriminant & `S_4` Order Match**: Because $2^6 = 8^2$ and $2 + 7 = 9 = 3^2$, $m = 7$ makes $2^{m-1}(2 + m) = (8 \\cdot 3)^2 = 24^2 = \\lvert S_4\\rvert^2$ a perfect integer square, ensuring rational unimodular square-root normalization and exact Sherman–Morrison inversion over $\\mathbb{Z}[1/2, 1/3]$ alongside the `7` nonzero columns of the Standard Model Higgs–Yukawa sign kernel."
                ),
            ),
            (
                "Inverse-Doppler Period Expansion at $p = 7$, Decimal Optimality Modulo `105` & Coprime `6 vs 7` Obstruction",
                (
                    "Across the 5 prime divisors $S = \\{3, 7, 11, 13, 37\\}$ of $10^6 - 1 = 999{,}999$ ([`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py)), comparing binary reptend period $L_2(p) = \\mathrm{ord}_p(2)$ against decimal reptend period $L_{10}(p) = \\mathrm{ord}_p(10)$ isolates **`7`** by three exact arithmetic properties:\n\n"
                    "1. **Unique Binary-to-Decimal Period Expansion (`L_2 = 3 -> L_10 = 6`)**: Modulo $p \\in \\{3, 11, 13, 37\\}$, $10$ lies inside the subgroup $\\langle 2 \\rangle \\subset (\\mathbb{Z}/p\\mathbb{Z})^\\times$, contracting binary periods by ratios $(1/2,\\, 1/5,\\, 1/2,\\, 1/12)$. At **$p = 7$ alone**, $2$ generates the index-2 quadratic-residue subgroup $\\{1, 2, 4\\}$ ($L_2(7) = 3$) while $10 \\equiv 3 \\pmod 7$ is a quadratic non-residue ($10 \\notin \\langle 2 \\rangle$), **doubling the period from `3` to `6`** ($L_{10}(7)/L_2(7) = 2$).\n"
                    "2. **Decimal Optimality Modulo `105 = 3 x 5 x 7`**: Prime `7` is the least odd full-reptend prime in base $b \\ge 2$ if and only if $b \\not\\equiv 2 \\pmod 3$, $b \\not\\equiv 2, 3 \\pmod 5$, and $b \\equiv 3, 5 \\pmod 7$, selecting **exact `12` residue classes modulo `105`** (`{10, 19, 24, 31, 40, 45, 54, 61, 66, 75, 94, 96}`, natural density $12/105 = 4/35$) whose **minimum positive integer is $b = 10$**.\n"
                    "3. **Coprime-Order `6 vs 7` Homomorphism Obstruction & `Z/42Z` Affine Walk**: Because $\\lvert\\mathbb{F}_7^\\times\\rvert = 6$ and $\\lvert\\mathbb{F}_8^\\times\\rvert = 7$ satisfy $\\gcd(6, 7) = 1$, every group homomorphism $\\mathbb{F}_7^\\times \\to \\mathbb{F}_8^\\times$ is trivial; `(7, 10)` couples to `[7,4,3]` via coordinate permutation inside $\\mathrm{Aff}(\\mathbb{F}_7)$ ($\\lvert\\mathrm{Aff}(\\mathbb{F}_7)\\rvert = 42 = 6 \\times 7$, traversed as a single $\\mathbb{Z}/42\\mathbb{Z}$ CRT diagonal orbit) rather than a multiplicative unit-group map."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Length-7 Three-Rulers & Semigroup-Gap Check**: For $x_0 = 7$ along parity vector $(1, 1, 1, 0, 1, 0, 0)$, what are $(W, M, u, v, C)$, $\\mu = W - M$, and why does $73 \\notin \\langle 81, 47 \\rangle \\cup \\langle 128, 47 \\rangle$ certify descent $\\Delta \\ge 1$?",
                "$(W, M, u, v, C) = (128, 81, 7, 5, 73)$ with $\\mu = 47$ and $\\Delta = 7 - 5 = 2$; since $73 < 81 < 128$ and $47 < 73 < 94$, $73$ lies outside all three pairwise numerical semigroups, which is equivalent to $\\Delta = \\lfloor 47 \\cdot 5 / 81 \\rfloor - \\lfloor 73 / 81 \\rfloor = 2 \\ge 1$.",
            ),
            (
                "**Guardian Duad-Defect Determinant $\\det(2 I_7 + J_7)$**: Evaluate $\\det(2 I_7 + J_7)$ and $(2 I_7 + J_7)^{-1}$, and explain why $576 = 24^2$ is a perfect square.",
                "On $\\mathrm{span}(\\mathbf{1}_7)$, $2 I_7 + J_7$ has eigenvalue $2 + 7 = 9 = 3^2$, and on $\\mathbf{1}_7^\\perp$ (dimension $6$) it has eigenvalue $2$ with multiplicity $6$ ($2^6 = 64 = 8^2$), giving $\\det(2 I_7 + J_7) = 9 \\cdot 64 = 576 = 24^2$ and inverse $\\frac{1}{2}(I_7 - \\frac{1}{9}J_7) = \\frac{1}{18}(9 I_7 - J_7)$.",
            ),
            (
                "**Inverse-Doppler `7` & Modulo-`105` Optimality Check**: Why does $p = 7$ expand binary period $L_2 = 3$ to decimal period $L_{10} = 6$ while $\\{3, 11, 13, 37\\}$ contract, and what is the smallest base $b \\ge 2$ where `7` is the least odd full-reptend prime?",
                "Modulo $7$, $\\langle 2 \\rangle = \\{1, 2, 4\\}$ has order $3$ whereas $10 \\equiv 3 \\notin \\langle 2 \\rangle$ is a primitive root of order $6$ ($L_{10}/L_2 = 2$), unlike $\\{3, 11, 13, 37\\}$ where $10 \\in \\langle 2 \\rangle$; solving $b \\not\\equiv 2 \\pmod 3$, $b \\not\\equiv 2, 3 \\pmod 5$, and $b \\equiv 3, 5 \\pmod 7$ yields `12` classes modulo `105` with minimum $b = 10$.",
            ),
        ),
        "are_oeis": "Heptadic powers $7^n$, 7-adic valuation $\\nu_7(n)$, multiples of seven $7n$, Euclidean quotient staircase $\\lfloor 10x/7 \\rfloor$",
        "not_oeis": "Integers coprime to `7` ($n \\bmod 7 \\ne 0$), base-10 reptend cycle $d_k(1/7) = (1, 4, 2, 8, 5, 7)$",
    },
    {
        "id": "DIGIT-8",
        "filename": "NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md",
        "digit_int": 8,
        "symbol_display": "`8` (`DIGIT-8`, `0x38 = 56`, `[8,4,4]` width `8` = $2^3$, top `(7,10)` value $q_6 = 8$, $H_{16}$ col 7)",
        "glyphs": ("8",),
        "name": "Numeral `8` — `[8,4,4]` Extended Hamming & 3-Cube Width $8 = 2^3$, Top Attained `(7,10)` Value $q_6 = 8$, Row `r = 6` Lead & `C9(8) = 1`",
        "short_title": "[8,4,4] Extended Hamming & 3-Cube Width 8 = 2^3, Top Attained q_6 = 8 & C9(8) = 1",
        "operator_atlas_ids": "3-cube 8 weights $w_v$ on $\\{-1,1\\}^3$, `[8,4,4]` width 8, 8 Yukawa sign transforms, `(7, 10)` maximum attained value $q_6 = 8 = \\max V$",
        "primary_scenes": (
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:cosmological_units",
            "interaction_constitution:dependent_constants",
        ),
        "greek_interlocks": "`psi` (`x in range(8)` doubled to `16`), `epsilon` & `kappa` (8 syndrome cosets `0..7`, size 16 each), `sigma`",
        "latin_counterparts": "`LAT-G` (exact 7-bit bitwise complement `'8' ^ 'G' == 0x7F` — $\\mathrm{GF}(8)$ & `0/G` display partner), `LAT-H` (8-seat extended Hamming), `LAT-O` (octal base 8)",
        "dilation_profile": (
            "- **Gap-Shift Maximum Scaling ($q_6 = \\lfloor 60/7 \\rfloor = 8 = \\max V$)**: At top index $x = 6$ of $V = \\{0, 1, 2, 4, 5, 7, 8\\}$, two omitted gaps (`3` and `6`) lie below $q_6$, shifting $x = 6$ to $y_6 = 6 + 2 = 8$, directly below the 3rd omitted ceiling gap `9` ($9 \\in !V = \\{3, 6, 9\\}$).\n"
            "- **Cube / Space Scaling ($8 = 2^3$: `[8,4,4]`, $\\mathrm{GF}(8)$, 8 Truth-Table Seats, 8 Yukawa Signs)**: (1) Binary occupations $\\nu_v \\in \\{0, 1\\}$ on $v \\in \\mathbb{F}_2^3$ (`|v| = 8`) form the `[8,4,4]` extended Hamming code, where `extend_hamming_at(word, puncture)` and `puncture_hamming_at(word, puncture)` treat all 8 puncture seats `0..7` uniformly; (2) in `boolean_multiplex_rows()`, every 3-input Boolean function has $2^3 = 8$ truth-table rows and 8 ANF coefficients ($2^8 = 256$ masks); (3) there are 8 signed weights $w_v$ on $\\{-1, 1\\}^3$, 8 generation-uniform Yukawa sign transformations $(a, ac, ac, b, bc, c) \\in \\{+1, -1\\}^6$ (quotienting modulo $-I_2 \\in Z(\\mathrm{SU}(2)_L)$ via `8 -> 4`), 8 compatible 7-bit words for `[8,4,4]` truth word `2` (`21, 69, 81, 84, 85, 87, 93, 117`), and the 6th step $T^5(2)$ lands on **`8`** (`2, 3, 14, 11, 12, 8`).\n"
            "- **Matrix Scaling ($H_{16}$ Col 7)**: In `integer_h_prime_matrix()`, `8 = 2^3` is Column 7 (`bits = (0, 0, 0, 1)`, $\\nu_2(8) = 3$), the first column activating bit row `3`."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `8` pairs with `1` (`8 + 1 = 9`, first symmetric eigenpair `(1 + 8)`). "
            "In `W = 142857`, `8` is the 4th digit (paired with 1st digit `1` by Midy's theorem `142 + 857 = 999`), and in row $r = 6$ of the cyclic reptend carry table, `8` leads `6 * 142857 = 857142` (`u = (8, 5, 7, 1, 4, 2)`)."
        ),
        "physical_serialization_role": (
            "Appears **12 times** across `numeral_character_rows()`, including **6 times in `'eps0 = 8.8541878188e-12'`** (half of all `'8'`s in the physical constants table), final digit `'8'` of `'c = 299792458'`, middle digit `'8'` of `'K_cd = 683'`, and in `cosmological_units` (`3 * omega * H^2 * hbar^3 * c^5 / (8 * G)`)."
        ),
        "bound_carrier": (
            "8-seat cube $\\mathbb{F}_2^3$ (`|K| = 8`), size-8 fibers in `passive_storage_balance`, and Column 7 of $H_{16}$."
        ),
        "bound_quotient": (
            "Octal residue $x \\bmod 8$, `[8,4,4]` syndrome `(parity, moment)`, and 8-point shell $q^2 + p^2 = 5$."
        ),
        "bound_section": "`extend_hamming_at(word, puncture)` lifting 7-bit words to `[8,4,4]` at any seat `0..7`.",
        "bound_void": (
            "Size-8 gauge fiber (`U = 7, M = 15`) on `dependent_constants`; 8-point shell collision on $q^2 + p^2 = 5$."
        ),
        "exaptation_from_whole": (
            f"**How `'8'` Bridges `[7,4,3]` to `[8,4,4]` and Pairs with `'G'` (`'8' ^ 'G' == 0x7F`)**: (1) Under `hamming7_return(0x38)` (`'8' = 56 = 0b0111000`), `'8'` lies at syndrome `7` (`cw = 0x78 = 120`, leader `0x40 = 64`), while its 7-bit complement `0x7F ^ 0x38 = 0x47` (`71 = 'G'`, [`LAT-G`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-G']})) decodes at syndrome `7` (`cw = 0x07 = 7`, leader `0x40 = 64`, `0x78 ^ 0x07 = 0x7F`); (2) adjoining the 8th parity bit at seat `0` splits odd-weight single-bit errors (`parity = 1, moment != 0`) from even-weight double-bit errors (`parity = 0, moment != 0`) in `[8,4,4]`."
        ),
        "exaptation_to_siblings": (
            "In `integer_h_prime_matrix()`, `8` (Column 7) is the **final column fully resolved by the first 8 rows (4 bit rows + 4 prime valuations `2, 3, 5, 7`)** before the composite/zero indicator rows `(9, 10, 12, 14, 15, 0)` begin at `9`."
        ),
        "selective_null": (
            "`hamming8_syndrome(word)` maps $\\mathbb{F}_2^8 \\to \\mathbb{F}_2^4$, annihilating the 16 `[8,4,4]` codewords $\\ker = C_8$."
        ),
        "countercorollary_law": (
            "ASCII `'8'` (`0x38 = 56 = 0b0111000`, weight 3) $\\oplus$ `'G'` (`0x47 = 71 = 0b1000111`, weight 4) $= \\mathtt{0x7F}$ (`56 + 71 = 127`, bit-weight sum `3 + 4 = 7`). In `[8,4,4]`, the all-zeros word (`wt 0`) and all-ones word (`wt 8`) are exact 8-bit complements."
        ),
        "bespoke_sections": (
            (
                "The Extended Hamming `[8,4,4]` Ternary Coset-Sum Law ($K = (-8)^{8/2} = 4096$)",
                (
                    "Partitioning all $2^8 = 256$ binary 8-tuples $v \\in \\{0, 1\\}^8$ into the **`16` cosets** of the extended Hamming `[8,4,4]` code (each of size `16`), indexed by overall parity $p = \\mathrm{wt}(v) \\bmod 2 \\in \\{0, 1\\}$ and 3-bit XOR moment $s = \\bigoplus_{v_j = 1} j \\in \\{0, \\dots, 7\\}$, evaluates the ternary multiplier sum $\\sum_{v \\in \\mathcal{C}_{p, s}} 3^{\\mathrm{wt}(v)}$ in closed form via Walsh-Hadamard character $K = (-8)^{8/2} = 4096$ ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillar 8):\n\n"
                    "| `[8,4,4]` Coset Family $(p, s)$ | Coset Count | Weight Distribution Inside Each Coset (`16` words) | Closed-Form Formula ($W_8 = 256, K = 4096$) | Exact Ternary Sum $\\sum 3^{\\mathrm{wt}(v)}$ |\n"
                    "|---|---:|---|---|---:|\n"
                    "| **Code Coset `(0, 0)`** | `1` | `1` (wt 0) + `14` (wt 4) + `1` (wt 8) | $(W_8(W_8 + 1) + 14 K) / 16$ | **`7696`** |\n"
                    "| **Even Non-Code `(0, s)` ($s \\in 1..7$)** | `7` | `4` (wt 2) + `8` (wt 4) + `4` (wt 6) | $(W_8(W_8 + 1) - 2 K) / 16$ | **`3600`** |\n"
                    "| **Odd Cosets `(1, s)` ($s \\in 0..7$)** | `8` | `1` (wt 1) + `7` (wt 3) + `7` (wt 5) + `1` (wt 7) | $W_8(W_8 - 1) / 16$ | **`4080`** |\n"
                    "| **Total Across $\\{0, 1\\}^8$** | **`16`** | **`256` words** | $7696 + 7(3600) + 8(4080) = (1 + 3)^8$ | **`65536`** |\n\n"
                    "- **Interior Weight-4 Concentration Bound (`7696 - 3^8 = 1135 < 4096`)**: Removing the single all-ones vector ($3^8 = 6561$) from the `[8,4,4]` code coset `(0, 0)` leaves $1 \\cdot 3^0 + 14 \\cdot 3^4 = 1 + 1134 = \\mathbf{1135}$, which stands strictly below $K = 16 \\cdot 256 = 4096$.\n"
                    "- **`NAX8 = 192 = 16 x 12` Basin Syndrome-Weight Equipartition**: Across the `256` 8-bit states partitioned over the `16` `[8,4,4]` codeword basins, removing the `64` zero-moment/boundary states (`16` codewords + `48` paired seam states, or `4` states per basin) leaves **`NAX8 = 192 = 16 x 12`**, distributing **exactly `12` active syndrome-weight states uniformly into every one of the `16` basins** with zero inter-basin skew."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**`[8,4,4]` Ternary Coset-Sum & `NAX8 = 192 = 16 x 12` Equipartition Check**: Across the `16` cosets of `[8,4,4]` in $\\{0, 1\\}^8$, what is $\\sum_{v \\in \\mathcal{C}_{0,0}} 3^{\\mathrm{wt}(v)}$, what does subtracting $3^8$ leave, and how does `NAX8 = 192` partition across the `16` codeword basins?",
                "The `[8,4,4]` code coset `(0, 0)` sums $3^{\\mathrm{wt}(v)}$ to $1 + 14(81) + 6561 = 7696$ ($7696 - 6561 = 1135 < 4096$), all `16` cosets total $65536 = 4^8$, and `NAX8 = 192 = 16 x 12` assigns exactly `12` active syndrome-weight states to each of the `16` codeword basins.",
            ),
        ),
        "are_oeis": "Octal powers $8^n = 2^{3n}$, multiples of eight $8n$, cube valuation $\\nu_2(8) = 3$, `[8,4,4]` coset sum `7696`",
        "not_oeis": "Single-bit dyadic powers $2^n$, integers not divisible by `8` ($n \\bmod 8 \\ne 0$)",
    },
    {
        "id": "DIGIT-9",
        "filename": "NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md",
        "digit_int": 9,
        "symbol_display": "`9` (`DIGIT-9`, `0x39 = 57`, 3rd gap selector `9 in {3,6,9}` at cut `1`, $C_9(x) = 9 - x$, $999999 = 7 \\times 142857$, $H_{16}$ col 8 / row 10)",
        "glyphs": ("9",),
        "name": "Numeral `9` — Third `(7,10)` Gap Selector `9` (Cut `1`), Decimal Wall $C_9(x) = 9 - x$, Reptend Seam $999999 = 10^6 - 1$ & First Residual Column $H_{16}$ Col 8",
        "short_title": "Third (7,10) Gap Selector, Decimal Wall C9(x) = 9 - x, Reptend Seam 999999 & H_16 Col 8",
        "operator_atlas_ids": "Third omitted `(7,10)` gap `9 in !V = {3, 6, 9}` at cut `1`, nilpotent value `9 in {0, 6, 9, 15}`, `3 + 6 = 9`, reptend seam $7 \\times 142857 = 999999$, first residual row `9` of $H_{16}$",
        "primary_scenes": (
            "interaction_constitution:regular_lift_counterexample",
            "magnetic:nonlinear_energy_coenergy",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`sigma` (decimal nine's-complement $C_9(x) = 9 - x$ analogous to $(2^w-1) \\oplus x$), `zeta` (`9*zeta` in Coupled Constant Law 0), `tau` ($\\tau(9) = 3$ divisors `1,3,9`), `mu` ($\\mu(9) = 0$)",
        "latin_counterparts": "`LAT-F` (exact 7-bit bitwise complement `'9' ^ 'F' == 0x7F` — hex ceiling `'F' = 15`), [`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md) (3rd selector `9` in `{3,6,9}`), `LAT-I` (9th letter), `LAT-Z` (nine's-complement ceiling)",
        "dilation_profile": (
            "- **Nine's-Complement & Reptend-Seam Scaling ($C_9(x) = 9 - x$ & $999999 = 10^6 - 1 = 7 \\times 142857$)**: (1) Just as $2^w - 1$ forms the bitwise complement mask in base 2, **`9 = 10^1 - 1` forms the single-digit complement ceiling in base 10**, pairing `(0,9), (1,8), (2,7), (3,6), (4,5)` via $C_9(x) = 9 - x$; (2) across 6 decimal places, $Q = 10^6 - 1 = 999999 = 7 \\times 142857$ (row $r = 3$: `u = (9,9,9,9,9,9), c = 000000, a = 999999`) is the **6-digit cyclic seam** where $\\mathrm{val}_{10}(u) = \\mathrm{val}_{10}(a) + c_0 \\cdot 999999$ distinguishes a whole `999999` ($c_0 = 1$) from zero.\n"
            "- **Gap-Selector & Partition-Cut Scaling (`9` Is the Terminal Selector in `{3, 6, 9}` at Cut `1`)**: In $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ and $!V = \\{3, 6, 9\\}$ ([`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md)), `9` is the **ceiling gap at normalized cut `1`** ($z_6 = q_7 - q_6 - 1 = 10 - 8 - 1 = 1 \\implies q_6 + 1 = 9$), separating `[7, 8]` from `10 = Q`, satisfying $\\Delta_3 + \\Delta_6 = 3 + 6 = 9$, indexing the $3 \\times 3 = 9$ contacts on `{6,9,15} x {6,9,15}` (`rank A + rank B = 3 + 6 = 9`), and serving as the initial value $N(T^0(2)) = 9 \\in \\{0, 6, 9, 15\\}$ while breaking out of the 8-row `[8,4,4]` cube into `[10,6,4]`.\n"
            "- **Matrix Scaling (Why `9` Is the First Residual Row of `integer_h_prime_matrix()`)**: In `integer_h_prime_matrix()`, rows `0..9` hold the 4 binary bits and 6 prime valuations (`p = 2, 3, 5, 7, 11, 13`). Rows `10..15` adjoin explicit indicators for `(9, 10, 12, 14, 15, 0)` **starting at `9`**, because `1, 2, 4, 8` fix the 4 bit rows, `3, 5, 7, 11, 13` fix the 5 odd prime-valuation rows, and `6 = 2 * 3` is fixed once `9` is pinned, whereas **`9 = 3^2 = 8 + 1` is the first prime square / odd composite in `1..15`**, creating a linear dependency across `{1, 2, 3, 6, 8, 9}` and $\\nu_2, \\nu_3$ unless `9` receives its own residual row."
        ),
        "c9_and_7_10_role": (
            "Under nine's-complement $C_9(x) = 9 - x$, `9` pairs with `0` (`9 + 0 = 9`), forming the second $-1$-eigenvector difference `(0 - 9)` in the $C_9$ eigenbasis, where `0` lies in $V$ (attained) and `9` lies in $!V = \\{3, 6, 9\\}$ (omitted)."
        ),
        "physical_serialization_role": (
            "Appears **11 times** across `numeral_character_rows()`, including two `'9'`s in `'Delta_nu_Cs = 9192631770'` (indices 0 and 2), "
            "**three `'9'`s in `'c = 299792458'`** (indices 1, 2, 4), leading digit `'9'` of `'m_e = 9.1093837139e-31'` (three `'9'`s), and `-9*zeta` in Coupled Constant Law 0."
        ),
        "bound_carrier": (
            "9-state scenes `regular_lift_counterexample` and `nonlinear_energy_coenergy`, 9-contact grid, and Column 8 of $H_{16}$."
        ),
        "bound_quotient": (
            "Casting out nines $x \\bmod 9$, nine's-complement $C_9(x) = 9 - x$, and $i \\cdot \\lambda(i) = i^2 + i^4$."
        ),
        "bound_section": "Canonical digit $0 \\le a < 9$ modulo `9`, retaining `9` and `999999` via wrap carry $c_0$.",
        "bound_void": (
            "Modulo-9 / modulo-999999 projection folds seam `999999` onto `0` unless wrap carry $c_0$ is retained."
        ),
        "exaptation_from_whole": (
            "**Why `'9'` and `'F'` Are Exact 7-Bit Bitwise Complements Across Decimal and Hexadecimal Ceilings (`'9' ^ 'F' == 0x7F`)**: ASCII `'0'..'9'` (`0x30..0x39`) and `'F'..'O'` (`0x46..0x4F`) form inverted 7-bit mirror ranges, so **the top decimal digit `'9'` (`0x39 = 57 = 0b0111001`) flips directly to the top hexadecimal digit `'F'` (`0x46 = 70 = 0b1000110`, value `15`)** with `57 + 70 = 127 = 0x7F` and bit-weight sum `4 + 3 = 7`."
        ),
        "exaptation_to_siblings": (
            "In `(7, 10)`, `9` closes the omitted gap triad `{3, 6, 9}` at the upper edge of `0..9`, so the next step $q_7 = \\lfloor 70/7 \\rfloor = 10$ crosses into the two-digit base-10 carry `10 = 1 * 10 + 0`."
        ),
        "selective_null": (
            "Digital-root reduction $x \\bmod 9$ annihilates all place-value shifts $a_j(10^j - 1)$ since $9 \\mid (10^j - 1)$."
        ),
        "countercorollary_law": (
            "1. **7-Bit Hardware Complement**: `'9'` (`0x39 = 57`) $\\oplus$ `'F'` (`0x46 = 70`) $= \\mathtt{0x7F}$ (`57 + 70 = 127`); their nearest `[7,4,3]` codewords (`cw('9') = 0x19 = 25` and `cw('F') = 0x66 = 102`, both at `syn = 6, lead = 0x20`) belong to the shared `[7,3,3]` subcode core (`25 ^ 102 == 127`).\n"
            "2. **Decimal Involution**: $C_9(C_9(x)) = 9 - (9 - x) = x$, with even symmetric pairs `(1+8), (4+5), (2+7)` ($+1$) and odd antisymmetric pairs `(3-6), (0-9)` ($-1$)."
        ),
        "are_oeis": "Modulo-9 digital root $1 + ((n - 1) \\bmod 9)$, nonary powers $9^n$, base-10 Mersenne seams $10^n - 1$",
        "not_oeis": "Unreduced base-10 digit sum $\\sum_j d_j(n)$, integers not divisible by `9` ($n \\bmod 9 \\ne 0$)",
    },
    {
        "id": "NUM-HEX-BRIDGE",
        "filename": "NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md",
        "digit_int": 10,
        "symbol_display": "`A..F & 0/G` (`123456789ABCDEF0` vs. `123456789ABCDEFG`, `hamming7_kernel_chart`, `integer_h_prime_matrix()` $16 \\times 16$)",
        "glyphs": ("A", "B", "C", "D", "E", "F", "0", "G"),
        "name": "Hexadecimal & 16-Place Display Dossier (`10..15`, `123456789ABCDEF` `0/G`, `hamming7_kernel_chart` & Unimodular $16 \\times 16$ `integer_h_prime_matrix()`)",
        "short_title": "Hexadecimal Digits 10..15, 0/G Slot-15 Fork, Kernel Chart & Unimodular 16x16 H_16",
        "operator_atlas_ids": "`symbol_pointer_rows`, `symbol_equation_rows`, XOR-linear `hamming7_kernel_chart` (`C(a XOR b) = C(a) XOR C(b)`), unimodular $16 \\times 16$ `integer_h_prime_matrix()`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
            "interaction_constitution:dependent_constants",
        ),
        "greek_interlocks": "`sigma` (`width = 4`, $0..15$), `kappa` & `epsilon` (16 codewords in $\\ker L$), `Phi` & `phi` (totient/divisors on `1..15`), `nu_p` ($p \\in \\{2,3,5,7,11,13\\}$)",
        "latin_counterparts": "`LAT-A`..`LAT-F` (`10..15` hex digits), `LAT-G` (`('undefined', 'not-a-hexadecimal-digit')` at position 15), `DIGIT-0` (`('defined', 0)` at position 15)",
        "dilation_profile": (
            f"- **Ordinal Display-Fork Scaling (`symbol_pointer_rows('0')` vs. `symbol_pointer_rows('G')`)**: The two 16-character strings `'123456789ABCDEF0'` and `'123456789ABCDEFG'` place `'1'..'9'` at 0-based indices `0..8`, `'A'..'F'` at indices `9..14` (reading `('defined', 10)` .. `('defined', 15)`), and at **position `15`** place either **`'0'`** (`('defined', 0)`, `DIGIT-0`) or **`'G'`** (`('undefined', 'not-a-hexadecimal-digit')`, [`LAT-G`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-G']})). Thus `'0'` and `'G'` agree on ordinal index `15` while disagreeing on hexadecimal value and equation references—proving that shared slot address does not imply shared numeric or operational value.\n"
            "- **Kernel Chart Scaling (`hamming7_kernel_chart(digits)`)**: Placing the 4 bits of a hex digit `digits in 0..15` at free seats `(3, 5, 6, 7)` and solving parity at `(1, 2, 4)` defines an XOR-linear bijection $C : \\{0..15\\} \\stackrel{\\sim}{\\to} \\ker(L) \\subset \\mathbb{F}_2^7$ with $C(a \\oplus b) = C(a) \\oplus C(b)$ (preserving digit XOR, not integer addition).\n"
            "- **Unimodular 16-Address Matrix Scaling (`integer_h_prime_matrix()`, $16 \\times 16$, $|\\det| = 1$)**: Over `labels = (1, 2, ..., 15, 0)`, `integer_h_prime_matrix()` stacks **Rows 0..3** (the 4 binary bit totals `(n >> bit) & 1`), **Rows 4..9** (the 6 prime valuations $\\nu_p(n)$ for $p \\in \\{2, 3, 5, 7, 11, 13\\}$), and **Rows 10..15** (the 6 explicit indicator rows for `(9, 10, 12, 14, 15, 0)`, namely $9=3^2$, $10=2\\cdot 5$, $12=2^2\\cdot 3$, $14=2\\cdot 7$, $15=3\\cdot 5$, and $0$), yielding an exact unimodular $16 \\times 16$ integer matrix ($|\\det| = 1$)."
        ),
        "c9_and_7_10_role": (
            "On 4-bit hex values `0..15`, bitwise complement `15 ^ x` equals arithmetic complement `15 - x`, "
            "partitioning the 4-element nilpotent kernel $\\mathrm{im}(N) = \\ker(N) = \\{0, 6, 9, 15\\}$ of the order-6 `[8,4,4]` action into two 15's-complement pairs: `(0, 15)` (`0b0000`, `0b1111`) and `(6, 9)` (`0b0110`, `0b1001`, whose base-10 partner relation uses $6 + 3 = 9$ and $9 + 0 = 9$)."
        ),
        "physical_serialization_role": (
            "In `numeral_character_rows()`, the non-digit symbols `'.'` (10 occurrences), `'e'` (9 occurrences, exponent `10^k`, `LAT-E`), and `'-'` (8 occurrences, negative exponent sign) join the `'0'..'9'` digits (138 occurrences) to make all $138 + 27 = 165$ character occurrences across the 13 physical constants."
        ),
        "bound_carrier": (
            "32 rows of `symbol_pointer_rows('0'/'G')`, 2,366 equation-reference rows, and $16 \\times 16$ $H_{16}$."
        ),
        "bound_quotient": (
            "`symbol_pointer_rows` tuple `(symbol, position, role, hexadecimal, equation_refs, native_form)`."
        ),
        "bound_section": "`hamming7_kernel_chart(digits)` mapping $\\{0..15\\} \\leftrightarrow \\ker(L) \\subset \\mathbb{F}_2^7$ linearly under XOR.",
        "bound_void": (
            "Position `15` merges `'0'` and `'G'` without hex tag; omitting 6 residual rows leaves a 6D kernel in $H_{16}$."
        ),
        "exaptation_from_whole": (
            "**Why `(9, 10, 12, 14, 15, 0)` Are the Exact 6 Residual Rows Needed for Unimodular $H_{16}$**: Among the 16 column labels `1..15, 0`, the 4 bit rows and 6 prime valuations ($p = 2, 3, 5, 7, 11, 13$) form $4 + 6 = 10$ rows. Those 10 rows independently resolve `1` (unit), `2, 4, 8` (powers of 2), `3, 5, 7, 11, 13` (odd primes), and `6 = 2 * 3` (first mixed composite); the remaining $16 - 10 = 6$ addresses are `(9, 10, 12, 14, 15, 0)`, whose 6 explicit indicator rows complete the unimodular $\\mathbb{Z}$-basis ($|\\det| = 1$)."
        ),
        "exaptation_to_siblings": (
            "`symbol_equation_rows('0') + symbol_equation_rows('G')` traces every slot in `123456789ABCDEF` (`0/G`) across both the verified equation scenes (for `A..G`) and the 165 `numeral_character_rows()` entries (for `0..9`), bridging the Latin and Numeral dossiers."
        ),
        "selective_null": (
            "Top $10 \\times 16$ submatrix of $H_{16}$ has a 6D integer kernel on `(9, 10, 12, 14, 15, 0)` closed by rows `10..15`."
        ),
        "countercorollary_law": (
            "Under 7-bit bitwise complement `0x7F ^ c`, the 10 decimal digits `'0'..'9'` (`0x30..0x39`) map in reverse order onto `'O'..'F'` (`0x4F..0x46`): `'0' <-> 'O'` (`48 + 79 = 127`), `'8' <-> 'G'` (`56 + 71 = 127`, pairing the `0/G` display partners), and `'9' <-> 'F'` (`57 + 70 = 127`, pairing the decimal ceiling `9` with the hex ceiling `15`)."
        ),
        "are_oeis": "Hexadecimal nibble cardinality $2^4 = 16$, unimodular divisor-bit determinant $|\\det H_{16}| = 1$, binomial subset sum $\\sum_k \\binom{4}{k} = 16$",
        "not_oeis": "Odd-digit-only base-10 integers, non-hexadecimal alphabetic labels (`'G'..'Z'`)",
        "bespoke_sections": (
            (
                "`256 = 136 + 120` 4-Qubit Pauli Symplectic Boson–Fermion Split & Contragredient Invariance",
                (
                    "Across $16 \\times 16 = 256$ 4-qubit Pauli operators $P_{x, \\alpha} = X^x Z^\\alpha$ indexed by $(x, \\alpha) \\in \\mathbb{F}_2^4 \\times \\mathbb{F}_2^4$ ($X^x Z^\\alpha = (-1)^{x \\cdot \\alpha} Z^\\alpha X^x$), transpose/time-reversal parity $P_{x, \\alpha}^T = (-1)^{x \\cdot \\alpha} P_{x, \\alpha}$ partitions all **`256` operators** into **`136` symmetric two-boson operators** and **`120` skew-symmetric/skew-Hermitian two-fermion operators**:\n\n"
                    "$$256 \\;=\\; \\binom{17}{2} + \\binom{16}{2} \\;=\\; 136 + 120, \\qquad x \\cdot \\alpha \\equiv 0 \\pmod 2 \\;\\;(136\\text{ symmetric}) \\quad\\text{vs.}\\quad x \\cdot \\alpha \\equiv 1 \\pmod 2 \\;\\;(120\\text{ skew}).$$\n\n"
                    "- **Exact Fiber Count (`16 + 15 x 8` vs. `0 + 15 x 8`)**: At $x = 0$, all $16$ pure-$Z$ operators satisfy $0 \\cdot \\alpha = 0$; at each of the $15$ nonzero $x \\in \\mathbb{F}_2^4 \\setminus \\{0\\}$, the hyperplane $x \\cdot \\alpha \\equiv 0 \\pmod 2$ contains $8$ elements ($16 + 15 \\times 8 = 136 = \\binom{17}{2}$, matching symmetric two-boson bilinears on $16 + 1$ modes or $1 + 135$) while the affine coset $x \\cdot \\alpha \\equiv 1 \\pmod 2$ contains $8$ elements ($15 \\times 8 = 120 = \\binom{16}{2}$, matching Majorana/fermion wedge bilinears $\\gamma_i \\gamma_j$ for $1 \\le i < j \\le 16$).\n"
                    "- **Contragredient `GL_4(F_2)` Invariance (`evaluation order`)**: Under any invertible linear change of 4-qubit coordinates $T \\in \\mathrm{GL}_4(\\mathbb{F}_2)$ (`|GL_4(F_2)| = 20,160`), transforming shift $x \\mapsto T x$ and phase $\\alpha \\mapsto T^{-T}\\alpha$ contragrediently FIRST preserves $(T x) \\cdot (T^{-T}\\alpha) = x^T T^T T^{-T}\\alpha = x \\cdot \\alpha \\pmod 2$ identically across all `256` operators, whereas co-transforming $(T x, T\\alpha)$ introduces the parity defect $x^T(T^T T - I_4)\\alpha \\pmod 2$ whenever $T$ is non-orthogonal."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**`256 = 136 + 120` 4-Qubit Pauli Symplectic Split**: How does $x \\cdot \\alpha \\pmod 2$ partition $\\mathbb{F}_2^4 \\times \\mathbb{F}_2^4$, and why is $(x, \\alpha) \\mapsto (T x, T^{-T}\\alpha)$ invariant across all $T \\in \\mathrm{GL}_4(\\mathbb{F}_2)$?",
                "For $x = 0$ all `16` vectors $\\alpha$ have $x \\cdot \\alpha = 0$, and for each of the `15` nonzero $x$ exactly `8` vectors $\\alpha$ have $x \\cdot \\alpha \\equiv 0$ and `8` have $x \\cdot \\alpha \\equiv 1$, yielding $16 + 120 = 136 = \\binom{17}{2}$ symmetric two-boson Paulis and $15 \\times 8 = 120 = \\binom{16}{2}$ skew two-fermion Paulis; contragredient pairing satisfies $(Tx)^T(T^{-T}\\alpha) = x^T(T^T T^{-T})\\alpha = x \\cdot \\alpha \\pmod 2$.",
            ),
        ),
    },
    {
        "id": "NUM-REPTEND-RADIX",
        "filename": "NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md",
        "introduction": r"""## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating a repeating decimal like `142857` as a base-10 curiosity rather than a cyclic carry coboundary $u_j = a_j + 10 c_j - c_{j+1}$ inside an infinite prime-radix family $a(n)$, or discarding interior carries $(c_1, \dots, c_5)$ when the wrap carry $c_0 = 0$.
- **Space Bridged:** Between raw base-10 digit multiplication $u_j$ and carried display digits $a_j$ (`999,999 = 7 * 142857`), and between `(7, 10)` and arbitrary coprime pairs `(m, b)` + $\log_2 3$ Stern–Brocot convergents.
- **Concrete Picture (`1/7 Long-Division Automaton` & `6-Digit Carry Inverse`):** Long division of `1/7` in base `10` runs a 6-state remainder loop `r -> (10*r) mod 7` (`1 -> 3 -> 2 -> 6 -> 4 -> 5 -> 1`), emitting digits `floor(10*r/7) = (1, 4, 2, 8, 5, 7)` and skipping `{3, 6, 9}`. Adding the digits of `142857` and `285714` placewise gives `u = (3, 12, 7, 15, 6, 11)`, which reduces via interior carries `c = (0, 1, 0, 1, 0, 1)` to `a = (4, 2, 8, 5, 7, 1)`: extracting `c_0 = 0` **first** inverts all `5` interior carries `(1, 0, 1, 0, 1)` over $\mathbb{Z}$ by recurrence without further division.
- **Reason:** Summing $10^{5-j}(u_j - a_j)$ telescopes interior carries $c_1..c_5$ to $0$ and isolates $c_0(10^6 - 1)$, so $c_0$ alone controls wrap while $c_1..c_5$ store the digit-by-digit overflow.
- **Failing Twin:** Permuting `142857` to `142875` while keeping the same raw data and carries violates the displayed relation. Dropping $c_1..c_5$ merely because $c_0=0$ loses the actual normalization.
- **7-Bit Complement & Parity Geometry:** `0x31` (`'1'`) $\oplus \mathtt{0x7F} = \mathtt{0x4E}$ (`'N'`; `49 + 78 = 127`, bit-weights `3 + 4 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 116$).""",
        "scene_rows": {
            "| **Evaluated Coordinate ": r"""| **Evaluated Coordinate $O(x)$** | **State**: `(m, b, x) with b*r_k = m*d_k + r_{k+1} & Fermat quotient W = (b^(p-1) - 1) / p` \| **Evaluation**: `O(REPTEND; m, b, r) = (floor(b*r/m), (b*r) mod m) generating cyclic reptend digits d_k` \| **Difference**: `Midy complement d_k + d_{k+L/2} = b - 1 when p \| (b^(L/2) + 1); prime-power solvability follows the seam congruence in §4` |""",
            "| **Kernel Residual ": r"""| **Kernel Residual ($\ker(q; s)$)** | Interior carry differences with $c_0=0$ are exactly the kernel of integer place evaluation on the raw differences; the entire cyclic carry map itself has zero integer kernel. |""",
            "- **Answer 3**": r"""- **Answer 3**: `NUM-REPTEND-RADIX` evaluates `O(REPTEND; m, b, r) = (floor(b*r/m), (b*r) mod m) generating cyclic reptend digits d_k` with variation law `Midy complement d_k + d_{k+L/2} = b - 1 when p | (b^(L/2) + 1); prime-power solvability follows the seam congruence in §4`. Its 7-bit ASCII mirror is `0x7F ^ 0x31 = 0x4E` (`78` = `'N'`, `49 + 78 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 116`) depends strictly on the declared domain $K$.""",
        },
        "digit_int": 11,
        "symbol_display": "`142857 / 999999 / 369` (`[10,6,4]` $\\leftrightarrow$ `[8,4,4]` $\\leftrightarrow$ `[7,4,3]`, `{3,6,9}` gaps, $u_j = a_j + 10c_j - c_{j+1}$, $a(n)$)",
        "glyphs": ("1", "4", "2", "8", "5", "7", "3", "6", "9"),
        "name": "Reptend, Cyclic Carry, `{3, 6, 9}` Selector & Multi-Radix Dossier (`142857`, $u_j = a_j + 10c_j - c_{j+1}$, $X X^T - 4J = Y Y^T$ & Least-Base $a(n)$)",
        "short_title": "Reptend 142857, Cyclic Carry Recurrence, {3, 6, 9} Gap Triad & Multi-Radix Ladder",
        "operator_atlas_ids": "`(7, 10)` gap triad `{3, 6, 9}` at cuts `1/3, 2/3, 1`, `W = 142857`, carry table $u_j = a_j + 10c_j - c_{j+1}$, $10 \\times 10$ deck law $X X^T - 4J = Y Y^T$, multi-radix `check_pi_dissolution`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
            "interaction_constitution:finite_return",
        ),
        "greek_interlocks": "`rho` (`(b*r) % m` and `(b*r) // m`), `Phi` & `phi` ($\\Phi_7(10) = 111111$, $\\mathrm{ord}_p(b)$), `kappa` & `epsilon` (gap word `170`, syndrome `1`), `chi`",
        "latin_counterparts": "[`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md) (`{3,6,9}` selectors across `[10,6,4]`, `[8,4,4]`, `[7,4,3]`), `LAT-W` (`W = 142857`), [`Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md) (`Q = 999999 = 7W` & least-base $a(n)$), `LAT-X` & `LAT-Y` ($10 \\times 10$ deck matrices $X, Y$)",
        "dilation_profile": (
            "- **Placewise Cyclic Carry Scaling (7-Row Reptend Carry Table)**: For any 6-place raw vector $u = (u_0, \\dots, u_5)$, displayed digits $a = (a_0, \\dots, a_5)$, and cyclic carry $c = (c_0, \\dots, c_5)$ (indices $\\bmod 6$), $u_j = a_j + 10 c_j - c_{j+1}$ and $\\mathrm{val}_{10}(u) = \\sum_{j=0}^5 u_j 10^{5-j} = \\mathrm{val}_{10}(a) + c_0\\,(10^6 - 1)$. Across the 7 rows $r = 0..6$: `r=0`: `u=(1,4,2,8,5,7), c=000000, mult=1, a=142857`; `r=1`: `u=(3,12,7,15,6,11), c=010101, mult=3, a=428571`; `r=2`: `u=(6,10,13,12,8,5), c=011100, mult=5, a=714285`; `r=3`: `u=(9,9,9,9,9,9), c=000000, mult=7, a=999999`; `r=4`: `u=(12,8,5,6,10,13), c=100011, mult=9 -> 2 + 7 c_0, a=285714`; `r=5`: `u=(15,6,11,3,12,7), c=101010, mult=11 -> 4 + 7 c_0, a=571428`; `r=6`: `u=(8,5,7,1,4,2), c=000000, mult=6, a=857142`.\n"
            "- **Circulant Deck Matrix Scaling ($10 \\times 10$ Mod-10 Incidence Law)**: On the $10 \\times 10$ modulo-10 addition table, let $X_{s,t} = 1[(s+t) \\bmod 10 \\notin \\{3,6,9\\}]$ (row sum `7`) and $Y = J - X$ (row sum `3`). Then $X X^T - 4 J = Y Y^T$, $\\det(X) = 7$, $\\det(Y) = -3$, and $Y^{-1} = -X^{-1} + \\frac{1}{21} J$.\n"
            "- **Multi-Radix Family Scaling (Least-Base Index Sequence $a(n)$ & 33 Charts)**: The `(7, 10)` construction generalizes to all odd primes $p_n = \\mathrm{prime}(n)$ ($n \\ge 2$): the least base $b = a(n) \\ge 2$ with $p_n$ as least odd full-reptend prime gives $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \\dots$ ($a(4) = 10$ at $p_4 = 7$), and `check_pi_dissolution` verifies `33` charts across `7` radices."
        ),
        "c9_and_7_10_role": (
            "The 6 digits of `W = 142857` form $V \\setminus \\{0\\} = \\{1, 2, 4, 5, 7, 8\\}$, splitting into 3 nine's-complement pairs `(1,8), (4,5), (2,7)` (`142 + 857 = 999`, Midy's theorem), "
            "while the complementary 4 digits `{0, 3, 6, 9}` split into `{0}` ($\\in V$) and $!V = \\{3, 6, 9\\}$, forming the 2 antisymmetric pairs `(3 - 6)` and `(0 - 9)` of the $C_9$ eigenbasis."
        ),
        "physical_serialization_role": (
            "In `numeral_character_rows()`, every one of the 13 physical constants (`Delta_nu_Cs` through `G_F`) is stored as an exact untruncated decimal string parsed rationally over 165 positional occurrences `(name, position)`."
        ),
        "bound_carrier": (
            "7-row cyclic reptend carry table, $10 \\times 10$ circulant decks $(X, Y)$, and 165 constant characters."
        ),
        "bound_quotient": (
            "Normalized digits $a_j = u_j - 10 c_j + c_{j+1} \\in \\{0..9\\}^6$ with $\\mathrm{val}_{10}(a) = \\mathrm{val}_{10}(u) - c_0(10^6 - 1)$."
        ),
        "bound_section": "Carry-normalized section $0 \\le a_j \\le 9$ ($c_0 = 0$ on multipliers `1..6`, `a = 999999` at `7`).",
        "bound_void": (
            "Cyclic carry vector $c = (c_0..c_5)$: interior carries $c_1..c_5$ stay active even when wrap carry $c_0 = 0$."
        ),
        "exaptation_from_whole": (
            "**How the Carry Coboundary $10 c_j - c_{j+1}$ Telescopes Under Base-10 Evaluation**: Multiplying $u_j = a_j + 10 c_j - c_{j+1}$ by $10^{5-j}$ and summing over $j = 0..5$ cancels every interior carry $c_1, c_2, c_3, c_4, c_5$ telescopically ($10 \\cdot 10^{5-j} c_j - 10^{5-(j-1)} c_j = 0$), leaving **only the wrap-around seam term $c_0(10^6 - 1) = c_0 Q$**, so $c_0 = 1$ emits one exact quantum $Q = 999999 = 7W$."
        ),
        "exaptation_to_siblings": (
            "Unifies modulo remainders `a_j` ([`MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md)), floor quotients `c_j` ([`Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)), affine volume $V_7(d, x, h)$ ([`R_DOSSIER.md`](dossier://R/R_DOSSIER.md)), and coboundary residuals $10 c_j - c_{j+1}$ ([`RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md)) in one 6-place decimal mechanism."
        ),
        "selective_null": (
            "Base-10 evaluation $\\mathrm{val}_{10}$ annihilates the 5D interior carry coboundary $\\{(10 c_0 - c_1, \\dots, 10 c_5 - c_0) : c_0 = 0\\}$."
        ),
        "countercorollary_law": (
            "On the $10 \\times 10$ deck, $X + Y = J$ (attained + omitted = all-ones $J$), $X X^T - Y Y^T = 4 J$, $\\det(X) = +7$, $\\det(Y) = -3$, and $Y^{-1} = -X^{-1} + \\frac{1}{21} J$."
        ),
        "bespoke_sections": (
            (
                "Which carries can be recovered from a closed sequence?",
                r"""For a cyclic carry record write $d_j=u_j-a_j$. Allow the actual place multipliers $b_j$ to vary instead of assuming decimal throughout. The simultaneous equations $d_j=b_jc_j-c_{j+1}$ are indexed cyclically. Choose any place as zero for elimination; substitution gives

$$c_L=P c_0-R,\quad P=\prod_{j=0}^{L-1}b_j,\quad R=\sum_{j=0}^{L-1}d_j\prod_{i=j+1}^{L-1}b_i.$$

Closing the sequence ($c_L=c_0$) requires $(P-1)c_0=R$. For integer carries and $P\ne1$, there is exactly one solution iff $P-1$ divides R. For $P=1$, closure requires $R=0$ and every initial carry works. Once that coordinate is fixed, the remaining equations determine all others without division; no place is intrinsically an initial state. In radix B this recovers the familiar seam $P-1=B^L-1$; the integer cokernel is cyclic of that order, because R modulo $P-1$ is onto (the coefficient of the last d is one) and its kernel is exactly the set of attainable differences.

**Over residues modulo M**, set $g=\gcd(M,P-1)$. There are precisely g carry records if $g\mid R$, and none otherwise. The solutions of the one-variable congruence form a coset of the kernel of multiplication by $P-1$. Each solution extends uniquely around the cycle. This count is independent of the place chosen for elimination and allows nonunit place multipliers. Positivity and digit bounds, when required, further restrict integer carries.

For the adjacent rotations $142857+285714$, the raw digits $(3,12,7,15,6,11)$ and normalized digits $(4,2,8,5,7,1)$ give $d=(-1,10,-1,10,-1,10)$ and $R=0$. The unique integer carries are $(0,1,0,1,0,1)$, even though the seam carry vanishes. Modulo seven the product $10^6$ is one, so all seven initial carries satisfy closure; modulo five the same record has just one solution. A one-unit change to the final difference defeats closure modulo seven.

These simultaneous coefficient relations are a special case of the [general modular equation theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-joint-relations-determine-a-target). Elimination can begin anywhere on the cycle. Compare the [pose problem](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md), where freely acting group relations have a different compatibility test.

**What is the parity of an exact seam, rather than a modular carry?** Write $D=P-1\ne0$. For any modulus $m\ge2$, the exact closure and initial carry residue are determined by $R\bmod m|D|$: the residue is $Dc_0\bmod m|D|$ for exactly one $c_0\bmod m$ if $D\mid R$, and there is no integer carry otherwise. In particular parity of $c_0$ follows from $R\bmod2|D|$: residues $0,|D|$ give even and odd respectively, while every other residue excludes exact closure. This uses no numerical order of the original digits and works for signed differences.

If only the differences modulo $m$ are given, every modular carry solution has an integer realization for some compatible exact differences: keep all but the last difference fixed and change the last by the multiple of $m$ needed to make $R=Dc_0$. Thus exactly $g=\gcd(m,D)$ different carry residues remain when modular closure is possible and no further digit restrictions are supplied. Distinguishing them requires exactly g additional labels on that scene. The stronger seam residue above does so; following the equations then determines all other carry residues. At $b=3,L=1$ the exact difference can be 0, 2 or 4, giving carries 0, 1 or 2 although every difference reads even; the difference 1 gives no integer carry. At $b=10,L=1$, difference 1 even admits a modular solution for $m=2$ while $9c=1$ excludes every integer carry. If $P=1$, exact closure instead requires $R=0$ and leaves the initial carry free. These are different admissibility laws, not parity labels attached to the same assumption. See the [exact lift criterion](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization).""",
            ),
            (
                "Prime-Radix Reptend Ladder $a(n)$ & Exact Integer Convergents/Mediants of $\\log_2 3$",
                (
                    "Both cyclic reptend division ($1/p_n$ in least primitive-root base $a(n) = 2, 3, 10, 6, 15, 91, \\dots$) and dyadic-versus-ternary affine run staircases ($W = 2^p$, $M = 3^q$) satisfy the same exact-integer Euclidean floor staircase $q(M, W; x) = \\lfloor W x / M \\rfloor$ without floating-point approximation ([`general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py), Pillars 1, 2 & 8; [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)):\n\n"
                    "| Rational Ratio $p / q$ | Classification in $\\log_2 3$ Stern-Brocot Tree | Exact Scales $(W = 2^p,\\; M = 3^q)$ | Signed Lever Mass $\\mu = 2^p - 3^q$ | Staircase / Prime-Radix Reptend Connection |\n"
                    "|---|---|---|---|---|\n"
                    "| `1 / 1` | 1st convergent (`[1]`) | `(2, 3)` | **`-1`** | Single odd step expands ($2 < 3$; $a(2) = 2$ for $p_2 = 3$) |\n"
                    "| `2 / 1` | 2nd convergent (`[1; 1]`) | `(4, 3)` | **`+1`** | First positive-mass staircase ($4 - 3 = 1$; $a(3) = 3$ for $p_3 = 5$) |\n"
                    "| `3 / 2` | 3rd convergent (`[1; 1, 1]`) | `(8, 9)` | **`-1`** | Catalan pair $3^2 - 2^3 = 1$ (decimal ceiling `9` vs. `[8,4,4]` cube `8`) |\n"
                    "| `7 / 4` | Intermediate `(2+5)/(1+3)` | `(128, 81)` | **`+47`** | Hosts length-7 Three-Rulers witness `(128, 81, 7, 5, 73)` ($x_0 = 7$) |\n"
                    "| `8 / 5` | 4th convergent (`[1; 1, 1, 2]`) | `(256, 243)` | **`+13`** | Byte scale $2^8 = 256$ clears $3^5 = 243$ by $\\mu = 13$ ($p_6 = 13$, $a(6) = 15$) |\n"
                    "| `11 / 7` | Mediant `(3+8)/(2+5)` | `(2048, 2187)` | **`-139`** | 7 odd steps exceed $2^{11}$; positive closure at $2^{12} = 4096$ ($\\mu = +1909$) |\n"
                    "| `19 / 12` | 5th convergent (`[1; 1, 1, 2, 2]`) | `(524288, 531441)` | **`-7153`** | 12-tone Pythagorean comma ($2^{19} < 3^{12}$; $\\mathrm{lcm}(3,4,6) = 12$) |\n"
                    "| `27 / 17` | Mediant `(8+19)/(5+12)` | `(134217728, 129140163)` | **`+5077565`** | Positive mediant aperture at $q = 17$ ($p_7 = 17$, least reptend base $a(7) = 91$) |\n"
                    "| `65 / 41` | 6th convergent (`[1; 1, 1, 2, 2, 3]`) | $(2^{65},\\; 3^{41})$ | **`+420491770248316829`** | Positive convergent ($p_{13} = 41$, least reptend base $a(13) = 399$) |\n"
                    "| `84 / 53` | 7th convergent (`[1; 1, 1, 2, 2, 3, 1]`) | $(2^{84},\\; 3^{53})$ | **`-40432553845953101497907`** | Denominator `53` equals the `(7, 10)` Frobenius number $7 \\cdot 10 - 7 - 10 = 53$ |\n\n"
                    "Across the convergent sequence `1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306`, the exact integer difference $\\mu = 2^p - 3^q$ alternates strictly in sign (`-, +, -, +, -, +, -, +`), while whenever $\\mu = 2^p - 3^q > 0$, the floor staircase $\\lfloor 2^p x / 3^q \\rfloor$ omits $\\mu$ values in $\\{0, \\dots, 2^p - 1\\}$ just as $\\lfloor 10 x / 7 \\rfloor$ omits $10 - 7 = 3$ values `{3, 6, 9}` in $\\{0, \\dots, 9\\}$ ($a(4) = 10$ at $p_4 = 7$)."
                ),
            ),
            (
                "5-Prime Cyclotomic Monoid $M_{\\{3,7,11,13,37\\}}$, Klein-$V_4$ `16 x 4` Divisor Split, Euler-Mass Peeling & Base-`13` Prime Democracy",
                (
                    "Factoring $10^6 - 1 = 999{,}999 = \\Phi_1(10)\\Phi_2(10)\\Phi_3(10)\\Phi_6(10) = 9 \\times 11 \\times 111 \\times 91 = 3^3 \\cdot 7 \\cdot 11 \\cdot 13 \\cdot 37$ (`9 + 11 + 91 = 111 = 3 x 37`) connects four exact multi-radix invariants ([`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py)):\n\n"
                    "1. **Ordered 5-Prime Smooth Monoid Positions (`278` & `477`)**: In the ascending free commutative monoid $M_S = \\{3^a 7^b 11^c 13^d 37^e\\}$, 1-indexed position **`278`** equals **`142,857`** and position **`477`** equals **`999,999`**.\n"
                    "2. **Non-Isomorphic 64-Element Lattices & Klein-$V_4$ `16 x 4` Cosets**: While the 6-cell Boolean subset lattice $B_6$ has $\\mu_{B_6}(0,1) = +1$, the 64-divisor lattice $D_{999999} \\cong [0,3] \\times \\{0,1\\}^4$ has $\\mu(999{,}999) = 0$ ($3^3 \\mid 999{,}999$); parity map $d \\mapsto ((v_7(d) \\oplus v_{13}(d)) \\bmod 2,\\, (v_3(d) \\oplus v_{37}(d)) \\bmod 2) \\in V_4$ partitions all `64` divisors into **`16 + 16 + 16 + 16`**, with `(0, 0)` equal to the `16` subset products of $(9, 11, 111, 91)$.\n"
                    r"""3. **Top-Prime Peeling Inverse of Euler's Reciprocal Mass & Wieferich Lift Obstruction**: $M(S) = \prod_{p \in S}\frac{p}{p-1} = \frac{37{,}037}{17{,}280}$ uniquely determines $S$ via iterative top-prime peeling $p_{\max}(S) = p_{\max}(\mathrm{num}(M))$, while prime-power carry solvability is determined by the weighted seam congruence in §4 (with $\Phi_7(3) = 1093$ the smallest base-2 Wieferich prime, $2^{1092} \equiv 1 \pmod{1093^2}$).""" "\n"
                    "4. **Base-`13` Terminal-Digit Prime Democracy**: Primes $> b$ occupy all $b - 1$ nonzero last digits if and only if $b$ is prime (`12/12` in Base `13`, where $3/13 = 0.3_{13},\\, 10/13 = 0.\\mathrm{A}_{13},\\, 39 = 30_{13},\\, 137 = \\mathrm{A7}_{13}$, vs. `4/9` `{1,3,7,9}` in composite Base `10`)."
                ),
            ),
        ),
        "extra_questions": (
            (
                "**Lifted 5-Tuple `999999 = 7 x 142857` Carry Coboundary Inverse**: Given $u_j - a_j = 10 c_j - c_{j+1}$ ($j = 0..5 \\bmod 6$), how does pinning $c_0$ invert $(c_1, c_2, c_3, c_4, c_5)$?",
                "Summing $10^{5-j}(u_j - a_j)$ cancels $c_1..c_5$ and pins $c_0 = (\\mathrm{val}_{10}(u) - \\mathrm{val}_{10}(a)) / 999999$ ($999999 = 7 \\times 142857$) FIRST, after which $c_k = 10^k c_0 - \\sum_{j=0}^{k-1} 10^{k-1-j}(u_j - a_j)$ ($1 \\le k \\le 5$) recovers all 5 interior carries uniquely over $\\mathbb{Z}$.",
            ),
            (
                "**$\\log_2 3$ Convergent & Mediant Integer Check**: What are the exact integer differences $2^{11} - 3^7$ at mediant `11/7` and $2^{27} - 3^{17}$ at mediant `27/17`, and how does denominator `53` of convergent `84/53` connect to `(7, 10)`?",
                "At mediant `11/7 = (3+8)/(2+5)`, $2^{11} - 3^7 = 2048 - 2187 = -139 < 0$; at mediant `27/17 = (8+19)/(5+12)`, $2^{27} - 3^{17} = 5077565 > 0$; and `53` is the exact Frobenius number $7 \\cdot 10 - 7 - 10 = 53$ of the `(7, 10)` numerical semigroup (`a(4) = 10` at $p_4 = 7$).",
            ),
            (
                "**Klein-$V_4$ `16 x 4` Divisor Split & Euler-Mass Peeling Check**: Why are $B_6$ and $D_{999999}$ non-isomorphic despite sharing size `64`, how does $V_4$ partition $D_{999999}$, and how is $S = \\{3, 7, 11, 13, 37\\}$ recovered from $M(S) = 37037/17280$?",
                "$B_6$ is Boolean with $\\mu_{B_6}(0,1) = +1$, whereas $3^3 \\mid 999{,}999$ gives $D_{999999} \\cong [0,3] \\times \\{0,1\\}^4$ with $\\mu(999{,}999) = 0$; $((v_7 \\oplus v_{13}) \\bmod 2, (v_3 \\oplus v_{37}) \\bmod 2)$ partitions $D_{999999}$ into `4` cosets of `16` (`(0,0)` being the `16` subset products of $(9,11,111,91)$); and peeling $p_{\\max}(\\mathrm{num}(M))$ step-by-step via $M \\leftarrow M \\cdot \\frac{p_{\\max}-1}{p_{\\max}}$ extracts `37 -> 13 -> 11 -> 7 -> 3` uniquely.",
            ),
        ),
        "are_oeis": "Reptend cycle $d_k(1/7) = (1, 4, 2, 8, 5, 7)$, repunit seams $10^n - 1$, multiplicative order $\\mathrm{ord}_p(10)$, $\\log_2 3$ convergent numerators",
        "not_oeis": "5-smooth terminating denominators $2^a 5^b$ (zero reptend length), non-primitive-root moduli ($\\mathrm{ord}_p(b) < p - 1$)",
    },
)

NUMERIC_FORM_AND_SCALING_ATLAS: dict[str, Any] = {
    "id": "ATLAS-NUMERALS-12",
    "path": "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md",
    "pauli_4qubit_symplectic_split": (256, 136, 120),
    "yukawa_sign_tower": (6, 8, 7, 4),
    "bose_fermi_syndrome_complexity": "O(2^r * n) exact Walsh-Hadamard (zero Fock cutoff error)",
    "nax8_basin_equipartition": (192, 16, 12),
    "guardian_duad_defect_det": (576, 24),
    "lifted_5tuple_carry_seam": (999999, 7, 142857),
}


WINDOW_PYRAMID = r"""## Which twists can the rows conceal?

**The same six symbols fill every row and column in both squares below. Which six cells can form a complete region?** The left display comes from adding adjacent sevenths. The right display is the interior of an eight-by-eight arrangement with a border of threes, sixes and nines. The line of nines belongs to the addition table alone. Omit it when numbering the six interior rows.

~~~text
  start   carried     interior     complete bordered arrangement
                                   3 6 9 6 9 6 9 3
    0      142857      142857      9 1 4 2 8 5 7 6
    1      428571      478521      6 4 7 8 5 2 1 9
    2      714285      214785      9 2 1 4 7 8 5 6
    3      999999        ·
    4      285714      785214      6 7 8 5 2 1 4 9
    5      571428      521478      9 5 2 1 4 7 8 6
    6      857142      857142      6 8 5 7 1 4 2 9
                                   3 9 6 9 6 9 6 3
~~~

Try rows 1 and 4 with columns 1, 2, 3. The left has **142 / 285**, with 2 twice and 7 missing. The right has **142 / 785**, with each symbol once. In the right square the row sets 14, 25, 36 crossed with column sets 123, 456 partition the entire square into complete regions. In the left square use 12, 34, 56 crossed with 135, 246. Each region here consists of all intersections of its named rows and columns. The first and last rows alone do not specify a puzzle.

**What changed?** Rows equidistant from the outer edges are digitwise complements to nine. So are columns three places apart. Each intersection of these row and column sets is a rectangle with entries $x,9-x$ in one row and $9-x,x$ in the other. Exchange the diagonals on rows 2,5 at columns 2,5 and on rows 3,4 at columns 1,4. This recovers the right square exactly. Both exchanges preserve every row and column inventory. They change place values. For example $478521-428571=49950$.

There are nine disjoint rectangles. Within this family fixing the outer rows leaves six independent exchanges, hence 64 layouts. To see which exchanges amount to interchanging entire complementary rows or columns, record a mark at each exchanged rectangle in a three-by-three array. Such relabellings toggle whole rows or columns of marks. The parity at the four corners of every rectangle of marks survives. Conversely toggle rows and columns to clear one row and one column. Each remaining mark is exactly the corner parity using that row and column. All four can vary freely. Thus there are 16 classes under these relabellings, with four layouts per class when the outer rows are fixed. The two squares above differ in class. This count does not quotient by arbitrary permutations.

How many ways can the whole square be partitioned in this manner? There are 15 partitions of six rows into sets of two and 10 partitions of the columns into sets of three. Of these 150 grids, **nine** work on the left and **seven** on the right. Exchanging the region dimensions gives nine and seven again. The [enumeration](../tests/test_recovery.py) includes a partition once by placing the least unused index with every possible choice of companions. Regional completeness depends on the crossings even when the separate inventories agree.

### The pyramid of widths, starts, strides and phases

Write $[x]_m$ for the least nonnegative residue. In radix $B$ coprime to $m>1$, let $L$ be the least positive exponent with $B^L\equiv1\pmod m$. A window of width $k$, start $a$ and stride $s$ contains the occurrences $x_h=[a+hs]_m$ for $0\le h<k$. Retain repeats. At phase $j$ the raw column is

$$U_k(a,s,j)=\sum_{h<k}\left\lfloor B[B^j x_h]_m/m\right\rfloor.$$

Over a period the place-weighted sum is $(B^L-1)\sum_h x_h/m$. Indeed each digit times $m$ is $B[B^jx_h]_m-[B^{j+1}x_h]_m$. The intermediate terms cancel and the final residue equals the initial one. Keep the integer quotient on division by $B^L-1$ if recovering the full sum. Use nine-filled blocks for positive exact multiples in decimal, retaining the remaining wraps separately.

At seven in ten the unit is $142857$. Width two and stride one have sums $1,3,5,7,9,11,6$. The sums 9 and 11 include a whole wrap each. At start 3, $428571+571428=999999$. The [column carries](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) keep information the printed blocks alone omit. If the widths are instead produced by spaces in a string of ones, the [sum of the resulting blocks](../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#when-do-different-spacings-first-yield-the-same-sum) determines the unordered widths exactly until length $2B+4$, where the first distinct-width alias occurs. Retaining successive width counts delays that threshold to the minimum of two explicit affine functions of the count retained. Those are independent block widths, not the periodic windows here.

**Twist a slice.** Multiplying both start and stride by $B$ advances the phase by one, since every residue advances together. For a stride coprime to seven the complementary windows at $(a,k)$ and $(a+ks,7-k)$ tile all seven places. Their corresponding raw columns sum to 27. The minima over starts and phases for stride one and widths zero through seven are $0,0,1,3,7,12,19,27$. The smallest $k$ digits give a lower bound attained at start and phase zero. The successive differences recover the seven occupied digits, including zero.

**What information crosses tiers?** The carried block with its wrap forgotten still specifies

$$S_k=\sum_h x_h\equiv ka+\binom{k}{2}s\pmod m.$$

For $m=7$ and $1\le k\le6$, every nonzero stride permits exactly one start for any given $S_k$. At a fixed width, changing the stride by $t$ and the start by $-(k-1)t/2$ preserves that residue. Division here is modulo seven. Across distinct widths $k,l$ in that range on the same window family,

$$s=2(S_l/l-S_k/k)/(l-k),\qquad a=S_k/k-(k-1)s/2\pmod7.$$

The comparison requires aligned phases. A shared phase shift multiplies both recovered coordinates by the same power of ten modulo seven. The ratio $a/s$ survives. Separately shifted tiers can suggest a stride that neither used. For instance $(a,s)=(1,1)$ has $S_1=1,S_2=3$. Shift only the second tier by one digit. Its residue becomes 2, falsely suggesting stride zero if the phases are identified.

The determinant of the two width equations is $kl(l-k)/2$ computed over the integers. For arbitrary $m$ the full map on residue coordinates is invertible precisely when that determinant is coprime to $m$. An inverse follows by the adjugate formula. Otherwise reduction modulo a common prime divisor has deficient rank, so even surjectivity fails. At width seven in this example every unit stride covers the whole and every raw digit is 27. The full tier carries no preference for a start or direction.

### What survives when every tier twists independently?

**Cover every digit except the widths where the residue vanishes.** In sevenths these are the blocks of nines or zeros, with the wrap set aside. Use the same start and nonzero stride throughout. Each tier may turn by any number of digits of its own. Can we still locate the start relative to the stride?

| Width with zero residue among 1 through 6 | 1 | 2 | 3 | 4 | 5 | 6 | None |
|---|---|---|---|---|---|---|---|
| Start divided by stride modulo seven | 0 | 3 | 6 | 2 | 5 | 1 | 4 |

The middle line of nines in the opening arrangement is width two at start three with stride one. In a different pyramid start four and stride one have residues $4,2,1,1,2,4$. **No proper tier vanishes.** That observation locates the start just as exactly. Leave width two unread and the other five nonzero reports admit both ratios 3 and 4.

For any odd prime $p$ coprime to the radix, put $u=a/s$ modulo $p$. Rotation multiplies the residue by a power of the radix, so at any proper width

$$S_k=0\quad\Longleftrightarrow\quad k=1-2u\pmod p.$$

Indeed $2S_k=ks(2u+k-1)$ and $ks$ is invertible. Each nonzero observation excludes exactly one ratio when only vanishing is retained. If none vanishes, the missing width is zero modulo $p$ and $u=1/2$. This is an inference from all the observed exclusions. The actual full tier vanishes for every ratio.

**How much can the turns conceal?** At seven the powers of ten run through every nonzero residue. Each nonzero result can therefore match any prescribed nonzero result independently. The table exhausts the information in the separately rotated residues. Omitting any one width makes its ratio indistinguishable from the last column in some case. Six widths are necessary in the worst case for this observation rule. When the phases agree, two suffice. At radix two modulo seven the powers reach only 1, 2 and 4. A measurement of 3 then rules out an unrotated 1 even though neither is zero.

For arbitrary linear observations on a vector over a finite field, a zero places it in the kernel of the observed form. A nonzero excludes that kernel. With independent unknown multiplication by any nonzero scalar at each observation, these conditions are sufficient too. On a nonzero value choose the multiplier by division. Consequently a direction is identifiable exactly when all compatible nonzero vectors are scalar multiples of one another. For digit rotations the allowed multipliers are the powers of the radix. The [calculation](../methodologies/general_mathematics_continuum.py) retains that restriction for every reported width.

Primality matters to the table. Modulo nine with stride one, starts 2, 5 and 8 all have zero residues precisely at proper widths 3 and 6. In each case $2S_k=k(2a+k-1)$ has both factors divisible by three exactly there, and both are units elsewhere. A shared pattern of exclusions can still leave several relative starts.

Divisibility still distinguishes starts at composite moduli. For odd $m$ and unit stride $s$ put $t=1-2a/s\bmod m$. A separate radix rotation at each width preserves

$g_k=\gcd(S_k,m)=\gcd(k(k-t),m),\qquad 1\le k<m.$

For each prime power $p^e\mid m$ with $p^e$ the full p-primary factor, write $v=\min(e,v_p(t))$, taking $v_p(0)=\infty$. The complete $g_k$ record distinguishes precisely the following local classes:

- If $2v<e$, it determines $t$ modulo $p^{e-v}$ (and therefore v).
- All t divisible by $p^{\lceil e/2\rceil}$ constitute one remaining class.

For the first assertion take a proper width $k\equiv t\pmod{p^e}$, which exists because $t\not\equiv0\pmod{p^e}$. The p-part of $g_k$ is $p^e$. Any alternative $t'$ must therefore satisfy $v_p(k-t')\ge e-v$, forcing $t'\equiv t\pmod{p^{e-v}}$. Conversely if that congruence holds, widths with $v_p(k)\ge v$ have the same product modulo $p^e$; at widths of smaller valuation w, both products have valuation $2w$. For the remaining class, widths with $w<\lceil e/2\rceil$ have valuation $2w<e$ and every other width has valuation at least e. These exhaust the alternatives, since any t outside this class has the distinguishing width just exhibited.

Combining the local classes by the Chinese remainder theorem gives exactly

$\prod_{p^e\parallel m}\left(1+\sum_{0\le v<e/2}(p-1)p^{e-2v-1}\right)$

different complete divisibility records. In particular they determine the relative start for every odd squarefree m, and fail to do so uniformly for every odd nonsquarefree m. For m=9 there are seven records: six distinguish individual starts and the remaining one admits starts 2,5,8. For m=27 there are 21 records.

This is exact for the divisibility reading, not necessarily for the independently rotated digit reports themselves. If arbitrary units can multiply each report independently, equality of gcd is also sufficient to match each report; actual powers of the radix can be a smaller subgroup and retain additional distinctions. No such subgroup has been replaced by the entire unit group here.


### What do the same digits say at different cuts?

Consider the decimal strings ending in $00321$ and $99210$, extended to the left by zeros and nines respectively. They represent 321 and $-790$. Read from units toward larger places. Relative to their own eventual digits, both have deviations $1,2,3,0,\ldots$ modulo ten. What can all the cuts together recover?

For any radix $B\ge2$, let the digits $x_i$ be eventually constant at $c$ and put $w_i=x_i-c\bmod B$. At cut $j$, label the remaining places $1,2,3,\ldots$ from that cut. For each place $\ell$ of the labels, retain the sum of their digits weighted by the deviations, modulo $B$:

$$H_\ell(j)=\sum_{i\ge j}\left\lfloor\frac{i-j+1}{B^\ell}\right\rfloor w_i\pmod B.$$

All sums are finite. At two, the coordinates at cut zero are the XOR of the labels at deviations from the eventual bit. This is the unbounded bit observation. At other radices the definition uses modular addition in each coordinate. Ordinary addition has carries.

**A cut can conceal what the surrounding cuts express.** For $L=B^\ell$ subtraction at consecutive cuts leaves exactly the terms whose labels are multiples of $L$. All equalities here are modulo $B$.

$$D_\ell(j)=H_\ell(j)-H_\ell(j+1)=\sum_{r\ge1}w_{j+rL-1}.$$

The sum at $j+L$ contains every term except the first. Hence

$$D_\ell(j)-D_\ell(j+L)=w_{j+L-1}.$$

Each coordinate therefore recovers deviations from its first boundary onward. At $\ell=0$ the ordinary second difference recovers every deviation. In the example the reports are $4,8,3,0,0$ modulo ten. Their second differences are $1,2,3$. The calculation uses the numeral’s place order. It works with either sign and in any order of inspection.

All cuts together agree exactly under common digit shifts modulo $B$, including a shift of the tail. One actual digit fixes that remaining freedom. For arbitrary constant tails there are $B$ possible backgrounds and one digit suffices. For signed integers the tails are 0 and $B-1$. Even at every cut, the examples above coincide.

**Can the arithmetic itself expose the tail?** Let $d$ be the recovered units deviation. Add $B-d$ if $d>0$, or one if $d=0$, to the actual integer. Compare the new cuts. For $d>0$ the nonnegative candidate has units digit $d$ and carries. The negative candidate has units digit $d-1$ and reaches $B-1$ without a carry. For $d=0$ the negative candidate carries and the nonnegative one does not. Thus the tens deviations separate them, except when $-1$ becomes zero and the background changes. In that case the units deviations separate them. In the example adding nine gives 330 and $-781$, with tens deviations 3 and 2.

For several signed addends write $C_i$ for the incoming carry at place $i$, starting with zero at the units place. The output digit is the sum of the input digits plus $C_i$ modulo $B$. The carries eventually stabilize since all inputs have constant tails and the bounded carry recurrence there is monotone as a function of the preceding carry. Subtracting the respective tails proves that the output reports minus the input reports are exactly the reports of the carry deviations, including when carries exceed a digit. Componentwise modular addition has no such discrepancy. At two this specializes to the XOR and carry laws. An operation on descriptions is well defined precisely when all realizations of the same input descriptions agree on the output description. The signed examples show why ordinary addition cannot discard the background prematurely.

For the signed turns of the parity experiment, compatible residues modulo successive powers of two specify consistent low bits. An ordinary signed turn exists exactly when those bits are eventually constant. A demand for every finite length can produce bits outside this domain. Assigning an eventual bit without that evidence would silently change the experiment.

#### Which background leaves two zeros?

Every constant string has **zero at every cut**. In decimal choose a cut $N$ from which all digits are the same unknown $c$. Add **12,345,679** starting at that cut, with zeros in all lower places. Compare the new level-zero reports there and one place farther. What does it mean if both are zero?

| Original background | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| At $N$ | 1 | 3 | 6 | 0 | 5 | 1 | 8 | 6 | 5 | 0 |
| At $N+1$ | 4 | 5 | 7 | 0 | 4 | 9 | 5 | 2 | 0 | 4 |
| Difference modulo ten | 7 | 8 | 9 | **0** | 1 | 2 | 3 | 4 | 5 | 6 |

Only **3** fits both zeros. Even with the same unknown offset added to both reports, equality still identifies 3. Separate arbitrary offsets admit every background. The lower digits can be anything. The constant portion and the placement of the addition matter.

**Where is 8?** Read nine places from the most significant down. For backgrounds 0, 1 and 2 the blocks are 012345679, 123456790 and 234567901. All nine rotations omit 8. For background 9 the continuing carry changes the background to zero. The block is 012345678. Now 8 is present and 9 is missing. Reducing modulo 999,999,999 instead would identify the nine nines with zero and return the first block.

**Every radix.** Write $L=B-1$, $R=1+B+\cdots+B^{L-1}$ and $Q=R/L$. Each term of $R$ is one modulo $L$. For $B\ge3$ the $L$ digits of $Q$ are the increasing list from 0 through $B-1$ omitting $B-2$, as multiplication by $B-1$ verifies. At two use $Q=1$. Let $S$ be the digit sum of $Q$. Add $B^N Q$. The new reports satisfy

$$c=H_0(N)-H_0(N+1)-S\pmod B.$$

Indeed for $0\le c<B-1$ the block $Q+cR$ fits in $L$ places. Multiplication by $B$ rotates a block modulo $B^L-1$. Since $BQ=Q+R$ and $BR\equiv R$, advancing $c$ rotates this block. Thus the digit sum stays $S$. The difference of cuts sums the deviations, namely $S-Lc\equiv S+c$. At $c=B-1$ the block is $Q-1$ with tail zero. Its digit sum is $S-1$ because the units digit of $Q$ is nonzero. This proves the same formula across the change of tail. Only 0 and $B-1$ occur as constant tails of ordinary signed integers. The other cases use digit strings with addition by compatible finite residues.

**Why this is the least such nonnegative addition at the cut.** Even with every resulting cut available, consider a fixed addend of $k$ digits and the $B-1$ backgrounds below $B-1$. Their tails stay fixed. Their deviations are the digits of the addend plus the incoming carries modulo $B$. Each outgoing carry is a nondecreasing bit as $c$ increases. With $k$ such bits at most $k+1$ different patterns occur, so $k\ge B-2$. At equality every threshold $1,\ldots,B-2$ must occur exactly once. A digit at threshold $j$ must be at least $B-j-1$ even with incoming carry. To be smaller than $Q$ it would have to beat the first differing digit from the left. Among the significant digits the initial 1 already needs the largest threshold, the next 2 needs the largest remaining threshold, and so on. At the units place threshold 1 requires $B-1$ since there is no incoming carry. Hence no smaller integer works. At two zero fails and one works. This minimum concerns one fixed addition wholly in the constant portion. A known digit, other operations or a different domain change the problem.

[Addition and recovery](../methodologies/general_mathematics_continuum.py) · [Independent arithmetic and smaller competitors](../tests/test_recovery.py)

#### What if the addition starts too early?

Allow up to $r$ arbitrary digits at the place of addition before the constant part begins. Observe every level-zero cut from there onward both before and after one fixed addition. The original deviations are known. The actual digits and their common background are unknown.

**One place changes the minimum.** Start with …00001 or …11112. Both have deviations $1,0,0,\ldots$ from the units place. Add 12,345,679. Both now have deviations $0,8,6,5,4,3,2,1,0,\ldots$. Even the complete cut records agree in both experiments. The least addition that always separates backgrounds with this much uncertainty is **123,456,789**.

For radix $B$ the least nonnegative addition working for every allowed string is

$$Q_0=Q,\qquad Q_{r+1}=B Q_r-1,\qquad Q_r=B^r Q-\frac{B^r-1}{B-1}.$$

**Why it works.** At the first place the difference of new and old deviations equals the added units digit minus the change of background, modulo $B$. Thus the change of background is known. At every place, subtracting the added digit from the change in deviation and restoring that background change recovers the incoming carry modulo $B$. Each such carry is zero or one. The cuts therefore disclose which carries actually occurred, including the first outgoing carry.

The units digit of $B Q_r-1$ is $B-1$. No outgoing carry means the first original digit was zero. Its deviation then fixes the background. With a carry the remaining digits experience addition of $(Q_r-1)+1=Q_r$. The same argument applies with one fewer uncertain digit. The constant case above completes the induction.

**Why any smaller addition fails.** For $B\ge3$ every addition below $Q_r$ leaves examples with consecutive backgrounds $c,c+1<B-1$ indistinguishable. For $r=0$ this follows from the threshold argument above. Distinguishing all consecutive backgrounds below $B-1$ requires every threshold.

For the induction write $Bz+a<Q_{r+1}$ with $0\le a<B$. When $a<B-1$, we have $z<Q_r$. Extend the indistinguishable examples for $z$ with low digits 0 and 1 respectively. Their low deviations agree since $0-c=1-(c+1)$, and neither carries. When $a=B-1$, we have $z+1<Q_r$. Extend the examples for $z+1$ with low digits 1 and 2. Both carry. In either case the backgrounds stay unchanged. The new low deviations agree and the higher deviations agree by induction. At two the proposed addition is always one and zero cannot suffice.

The implementation retains all compatible backgrounds even for an insufficient addition. A terminal cut must be known to be in the constant part. A single zero report cannot establish that fact.

#### When is the original observation unnecessary?

One more unit changes the decimal experiment. With **123,456,790** the units digit stays free. The higher places receive exactly 12,345,679 for every choice of that digit. Hence the difference of the resulting cuts at 1 and 2 minus seven recovers the old background modulo ten. No original report is needed. A common offset cancels.

**Why 8 and 1?** In the block of length $B-1$ for $B\ge3$, the units digit must cross the very first carry threshold, at background 1. It must therefore be $B-1$. The preceding place already has a carry there. Its threshold must be 2 in the least addition, so its digit is $B-3$. This skips $B-2$, the complement of 1. At maximal background the continuing carry replaces the whole block by $Q-1$. Just its units digit decreases, restoring $B-2$ in place of $B-1$. Complementing this comparison exchanges 0 and 1. All positions participate in the rotations. For a window of positions in the block, the omitted digits are the exceptional digit together with the digits outside that window. A rotation changes the latter assignment. At two there is only one position, with blocks 1 and 0.

There is also an exact rounding statement. The value of $B^{B-1}/(B-1)^2$ exceeds $Q$ by $1/(B-1)^2$. For $B\ge3$ its floor and nearest integer both equal $Q$. The carry and the omitted digit already follow from exact integer arithmetic. A rounded display is unnecessary.

#### Where does a missing place matter?

**Read every start at once.** Put $L=B-1$ and $a=(c+1)\bmod B$ in $0,\ldots,L$. In units-first order, the deviations after adding $Q$ are

$$w_i=L-1-i+[i<a]\quad (0\le i<L),\qquad w_i=0\quad(i\ge L).$$

For background $B-1$ this is the block $Q-1$. Otherwise its difference from that block is one at the units place and at each subsequent place receiving a carry. Indeed the digit at index $i>0$ is $L-1-i$ in $Q$. The incoming carry there is $[c\ge i]$, by induction from units digit $B-1$. Subtracting the unchanged background leaves exactly the displayed deviations. This includes binary, with no interior place. The same proof applies at any known start in the constant part by translating every index.

In decimal, from the most significant place down, the deviations are **012345678 plus a suffix of ones** of length $a$. The missing digit in the deviations is exactly $9-a$. The printed rotations all omit 8 because adding the background back translates that missing digit to $9-a+c=8$ modulo ten for $c<9$. At $c=9$ the new background is zero. Now the missing digit is 9. More generally each of the $B$ digits is missing from exactly one relative block. Each place separates two consecutive lengths that agree everywhere else. Thus every place is necessary for identification from individual calibrated deviations, yet their sum alone suffices.

**Any selection and overlap.** For lengths $a<b$ the difference is one exactly on $[a,b)$. An observation with weights $p_i$ changes by $\sum_{a\le i<b}p_i$ modulo $B$. This includes repeated positions with their multiplicities, reversed inscriptions with their actual weights and cuts translated to a different starting place. Two lengths agree in all reports precisely when those sums vanish on calibrated reports and are constant within each window sharing an unknown offset. Overlapping reports require the same constant throughout their connected component. Necessity follows by subtracting the observations. Conversely those constants are exactly the offset adjustments realizing agreement. The test applies to every nonempty interval, with no ordering imposed on the windows. With independent offsets even all the individual deviations in one uncalibrated window leave lengths 0 and $L$ tied. Including a known tail position in that window breaks the tie.

**One calibrated cut.** Relative to $a=0$, the report at $j$ changes by $T(\max(a-j,0))$, where $T(v)=v(v+1)/2$. Without cut zero even all later cuts miss lengths zero and one. How much does cut zero itself distinguish?

Write $B=2^s u$, with $u$ odd. For $y\bmod B$, the number $F_B(y)$ of lengths $0\le a<B$ with $T(a)\equiv y$ is exactly the number of roots of $z^2=8y+1$ modulo $u$. Indeed $(2a+1)^2=8T(a)+1$. The roots modulo $8B$ of this odd discriminant come in four distinct representatives $z,-z,z+4B,-z+4B$, with exactly one of the four of the form $2a+1$ for $0\le a<B$. There are always four roots modulo $2^{s+3}$: at modulus eight every odd residue is a root, and at each lift the roots pair by addition of half the modulus; precisely one in each pair lifts, with two lifts. The Chinese remainder theorem cancels that factor of four.

For each $p^e\parallel u$, put $d=\min(e,v_p(8y+1))$. Its contribution to $F_B(y)$ is $p^{\lfloor e/2\rfloor}$ if $d=e$, zero if $d<e$ is odd or the unit part is a nonsquare modulo p, and $2p^{d/2}$ otherwise. In the last case divide a root by $p^{d/2}$; each of the two simple unit roots modulo p lifts uniquely, with $p^{d/2}$ choices in the unconstrained high places. Multiply these contributions across primes. Since $8y+1$ ranges uniformly modulo u, the number of attained readings and the largest fibre are respectively

$$|\{y:F_B(y)>0\}|=2^s\prod_{p^e\parallel u}\left(1+\frac12\sum_{0\le h<e/2}(p-1)p^{e-2h-1}\right),$$

$$\max_y F_B(y)=\prod_{p^e\parallel u}p^{\lfloor e/2\rfloor}(1+[e\text{ odd}]).$$

Thus at ten six readings remain, four of them ambiguous in pairs; at nine four readings remain and one fibre has three lengths; at 27 one reading admits six. Cut zero is injective precisely when u=1 (the empty product). Unlike the independent rotation experiment above, even squarefree odd factors cause ambiguity here: the quadratic reading identifies opposite roots, whereas the width-divisibility record in that experiment can distinguish the relative start.

In every radix the difference of the first two cuts removes a common offset and separates every length: $T(a)-T(\max(a-1,0))=a$. The number of extra readings needed and the multiplicity of the original readings are different questions.

**Price of forgetting the input.** Write $M=B^r$, $R_r=(M-1)/(B-1)$. With only the resulting cuts, the least fixed addition for $B\ge3$ is $A_r=M Q$. Its excess over $Q_r$ is the repunit $R_r$. Sufficiency follows at cuts $r,r+1$. Anything below $Q_r$ already fails with the original observations. In fact for every $0\le d\le R_r$ the addition $A_r-d$ leaves **exactly $d$ ambiguous complete output records, each admitting two inputs**. All other attained records have one. At two uncertain decimal places the eleven ambiguities disappear one per unit.

To see this, fix the resulting low block $y$ in $[0,M)$. The original low block is $y+d$ modulo $M$. For $y<M-d$ the upper addition is $Q$, otherwise $Q-1$. Compare the upper deviations from their own resulting tail. In the following table the sum and units deviation are modulo $B$, and $S$ is the digit sum of $Q$.

| Upper addition | Original background | Units deviation | Sum of deviations |
|---|---|---|---|
| $Q$ | $0$ through $B-2$ | $-1$ | $S+c$ |
| $Q$ | $B-1$ | $-2$ | $S-1$ |
| $Q-1$ | $0,1$ | $-2$ | $S-1$ |
| $Q-1$ | $2$ through $B-2$ | $-2$ | $S+c-1$ |
| $Q-1$ | $B-1$ | $-3$ | $S-2$ |

The empty range for $B=3$ contributes nothing. Subtracting one from a rotation borrows only at background 1. There the block is $BQ-1$. Subtract one from each of its digits to measure relative to 1. The result is $BQ-1-(B-1)Q=Q-1$. Thus the three coincident entries agree in **all** upper deviations. All others separate already in the table. Upper units and sum require only the cuts $r,r+1,r+2$.

For every resulting low deviation block $z$, the upper cases $(Q,B-1)$ and $(Q-1,0)$ both require $y=z$ since the resulting background is zero. Exactly one is available, according to the threshold $M-d$. The remaining case $(Q-1,1)$ contributes exactly the $d$ values of $y$ at or above that threshold, shifted digitwise by minus one. These are distinct. This proves the count, including multiplicity. A single bit from the **whole input** indicating background 1 would separate the collisions. Such access is different from encoding only the original deviations.

At two and $r>0$, the minimum without input observations is $2^{r-1}$. Adding at the last unrestricted place leaves a sum of deviations from there onward equal to one for background zero and zero for background one, whether or not that place carries. Below this amount the resulting low blocks $2^{r-1}$ and $2^{r-1}-1$ can both occur without carry. Relative to backgrounds zero and one their deviations agree. For $r=0$ the minimum is one.

#### Which bit can be kept?

At $Q_1$ retain only the cuts 0, 1, 3 with a common unknown offset. Put $x$ equal to the original units digit, $w=x-c$ modulo $B$, $e=[x>0]$, $\delta=[c=B-1]$, $t=(1-e)(1+[c=1])$. For $B\ge3$ the upper block receives $Q$ when $e=1$ and $Q-1$ otherwise. Its sum of deviations is $S+c-t$ by the table. Subtract the upper units deviation from twice that sum to obtain the second contrast below. The first includes the changed low digit.

$$U=H_0(0)-H_0(1)-S=x-1-\delta-t,\qquad V=H_0(1)-H_0(3)-2S=2c+2-e+\delta-2t\pmod B.$$

For even $B=2k\ge6$, conflicting values of $w$ are exactly $(i,i+k)$ for $0\le i<k$, plus $(0,B-1)$ and $(1,k-1)$. Here is the elimination. For positive $x$ below maximal background the contrasts are $(x-1,2c+1)$, so equalities require the same $x$ and backgrounds separated by $k$. Every such conflict occurs by varying $x$ with backgrounds 0 and $k$. At maximal background positive $x$ gives $(x-2,0)$. At $x=0$ the ordinary cases give $(-2,2c)$, and the exceptions $c=1,B-1$ give $(-3,0),(-3,-1)$. Matching these rows adds only the two stated exceptions.

Thus parity separates every conflict exactly for odd $k$. At eight, deviations 0 and 4 defeat it. For every such even base the bit $[w\ge k]\oplus[w\bmod k=1]$ separates all conflicts. Decimal has 59 contrast values among 100 inputs, 41 with two explanations. At differences 4 and 4 the alternatives $(c,x)=(1,0),(9,9)$ survive even every output cut. Their deviations are 9 and 0. One bit is necessary.

**Recover the omitted cut 2.** In every radix at least three, cuts 0 through 3 now retain the upper units and sum in the table, plus the low deviation. The only conflict is $w=0$ against $w=B-1$ by the preceding count with $d=1$. The single bit $[w=0]$ suffices even in odd bases. At three and four the original three cuts can leave a conflict with itself, so even the whole $w$ can fail there. The code accepts overlapping windows with independent offsets. Windows on 0,1 and 1,3 retain both original contrasts through the shared occurrence. Unlinked singleton windows retain neither. Omit an unread position rather than writing a measured zero.

For any finite experiment join two original values if the remaining evidence can agree while the required answers differ. A loop excludes recovery. Otherwise symbols suffice precisely when adjacent values receive different symbols. The least alphabet size is the chromatic number. This statement requires that the message depend only on the original value. Repeated explanations still matter for recovering an occurrence.

#### Can the same bit serve every addition?

With two unrestricted places, compare **1,234,567,890** and **1,234,567,889**. In either experiment the decoder knows the addition and every resulting cut. The original message can use just the original deviations, written tens first here. At the first addition 99 and 00 must have different messages. At the second, 99 must differ from 90 and 90 from 00. Each addition separately needs one bit. A message usable under both needs **three symbols**. The distinction concerns access to the operation, independent of timing.

Here is the complete calculation for every $B\ge3$. Put $L=B-1$, $M=B^2$, and use $A_2-d$ for $1\le d\le B+1$. Write $[i,j]$ for a word with higher digit $i$. The table lists every conflict, including those that never involve a decimal 8.

| Deficit $d$ | Original deviations that must differ | Range |
|---|---|---|
| $1\le d<B$ | $[L,L]$ and $[L,0]$ | once |
| $d=B$ | $[L,L]$ and $[0,0]$ | once |
| $1\le d\le B$ | $[L,x-1]$ and $[0,x]$ | $1\le x<d$ |
| $d=B+1$ | $[L,L]$ and $[L,0]$, then $[L,0]$ and $[0,0]$, also $[0,L]$ and $[0,0]$ | $x=0,1,B$ respectively |
| $d=B+1$ | $[L,x-1]$ and $[0,x]$ | $2\le x<B$ |

Indeed the preceding count identifies exactly the competitors with background one and original low block $0\le x<d$. Subtract one digitwise modulo $B$ from $M-d+x$ to obtain $z$. The other input has low block $(z+d)\bmod M$ and background $L$ for $z+d<M$, zero otherwise. Subtracting the respective original backgrounds gives the table. The units digit of $M-d+x$ vanishes only at $d-x=B$, accounting for the exceptional cases.

One valid mark for $d<B$ indicates higher digit $L$ and lower digit different from $L$. At $d=B$ use just the higher digit being $L$. At $d=B+1$ mark $[L,0]$ and every $[0,j]$ with $j>0$. Each row separates and an actual collision excludes a constant message. For one common message, distinguish lower digit $L$, remaining words with higher digit $L$, and the rest. All rows separate. The three mutually conflicting words $[L,L],[L,0],[0,0]$ prove minimality. At $d=0$ no original mark is needed.

For $r>2$ multiply each addition by $B^{r-2}$. Ignoring the lower places still permits the same messages. Could observing them remove the triangle? Append zero deviations to $[L,L]$ and ones to both $[L,0]$ and $[0,0]$. At the two conflicts involving $[L,L]$ its background stays one. Its rival's maximal background becomes zero, so each appended one becomes zero modulo $B$. In the third conflict the backgrounds one and zero both stay fixed, preserving the appended ones. Thus all three conflicts survive the same extension, even with every resulting cut available. The exact three-symbol conclusion holds for these scaled additions. With other lower digits in the addend the resulting carries need their own analysis.

#### Why do 1 and 8 matter together?

**One code for all the additions between the two minima.** Allow three initial digits. The decoder knows $d$ and all resulting cuts for $A_3-d$, $0\le d\le R=B^2+B+1$. The encoder sees the three original deviations. At each place it can recognize only the specified digits. Every other digit has the same mark, a dot. Positions remain distinct. In decimal, how many message symbols are necessary?

| Recognizable digits | Least alphabet |
|---|---|
| 9 | 5 |
| 0 and 9 | 4 |
| 0 and 9 with any one of 2 through 7 | 4 |
| 0 and 9 with either 1 or 8 | 3 |
| Every digit | 3 |

For every $B\ge6$ replace 9 by $L=B-1$ and 8 by $L-1$. These are the neighbors of the boundaries. The answer concerns the allowed observation and the whole range of additions. At five the middle digit 2 works too.

**All conflicts without searching the additions.** In the preceding proof the input with background one has low block $x<d$ and resulting low block $y=B^3-d+x$. Let $J$ have a 1 wherever $y$ has a zero and zeros elsewhere. Only the two lowest digits can vanish. Thus $J$ is one of $0,1,B,B+1$. The largest possible $y$ with these zeros is $B^3-1-LJ$, attained by filling the rest with $L$. Hence the complete range is

$$0\le x\le R-1-LJ,\qquad v=x-R+BJ.$$

The original words requiring different messages are $x$ with one subtracted digitwise and $v\bmod B^3$ with $[v<0]$ added digitwise, always modulo $B$. Indeed subtracting one digitwise from $y$ produces $y-R+BJ$. Adding back $d$ leaves $B^3+v$, which fixes the other low input and its background. Conversely $d=x+1+LJ$ realizes each listed conflict. More than one addition can realize it. Decimal has 6,216 ambiguous records across additions but only 246 different conflicts on the original words.

**Why four?** Write H for $L$. With just 0 and H recognized, consider two triangles of conflicts on 00., 90., 99. and 00., 90., 990 (here 9 denotes H). With only three symbols, 99. and 990 must share a symbol. Two more triangles with shared edge 009, 909 force 000 and 99. to share a symbol. But 000 conflicts with 990. Here are the actual witnesses in all bases. In the table use H for the maximal digit.

| Conflicting patterns | $(J,x)$ |
|---|---|
| 00. with H0., HH., HH0 | $(B,B+2),(B+1,2),(B,1)$ |
| 000 with 00H, H0H, HH0 | $(0,B^2+B),(B,B),(B+1,1)$ |
| 00H with H0H, HH. | $(B+1,B),(B,L)$ |
| H0. with HH., HH0 | $(0,j),(0,1)$ |
| H0H with HH. | $(0,L)$ |

Even if one more digit $p$ from 2 through $B-3$ is recognized, the same conflicts persist. Choose $j=2$ or $B-2$ so that neither $j-1$ nor $j$ equals $p$. These choices use disjoint sets at $B\ge6$. The other rows use only 1 and $L-1$ in dotted places. Recognizing either neighbor breaks this obstruction. Three symbols remain necessary by the scaled two-place triangle.

With only H recognized, the patterns ..., ..H, .H., H.., H.H are all mutually conflicting. Read the ten comparisons in that order, each pattern against all later ones. Their $(J,x)$ are $(0,B^2+B),(0,B^2+1),(0,B+1),(0,2B)$, then $(0,B^2+L),(0,B+L),(B,2B)$, then $(0,LB+1),(1,LB)$, then $(0,B)$.

**Sufficient codes.** In each row assign a different symbol to each listed column. All unlisted patterns receive one further symbol. The dot denotes one unrecognized digit, never a wildcard. With an extra recognized digit write p for it.

| Recognition | First | Second | Third | Fourth |
|---|---|---|---|---|
| H | H.. | .H. HH. | ..H .HH HHH | H.H |
| 0 H | 000 H.. H.0 H.H HH. | 0H. 0H0 H0. H0H | H00 HH0 |  |
| 0 H and 1 | 0.p 00p 0H. 0HH 0Hp 0pp H.H H0. H0H HHH Hp. HpH Hpp | 000 0p0 H.. H.p H0p HH. HHp |  |  |
| 0 H and $L-1$ | 00H 0H. 0H0 0p0 H.p H00 HH. HH0 | 0.0 000 H.. H.0 H0. H0p HHp Hp. Hp0 Hpp |  |  |

These finite certificates can be checked by substituting the four ranges above in bases 6, 7 and 8. **Why does that suffice?** For $B>8$ keep digits 0 through 3, preserve distances 0 through 2 from the maximum, and replace every other digit by 4 in base eight. The four upper bounds on $x$ are $B^2+B,B^2+1,2B,B$. Their comparisons are unchanged. In forming $v$, each digit has adjustment $-1$ plus the preceding indicator from $J$ minus the borrow, hence between $-2$ and zero. The borrow and the final sign are preserved. Adding the sign indicator digitwise leaves net adjustments between $-2$ and 1. Every middle digit remains outside the four distinguished values after these adjustments in either base. The extremes keep their exact recognized values or distances, including wraparound. Thus every tested pattern conflict in the larger radix already occurs at eight. For a different extra digit the four-symbol code may ignore its extra recognition.

[The four ranges and messages](../methodologies/general_mathematics_continuum.py) · [Direct additions and deliberate losses](../tests/test_recovery.py)

#### What if an interior cut is unread?

The three-symbol code assumes complete output evidence. At 12,345,678,889, take starts …00002 and …11021 with backgrounds zero and one. Their original deviation words are 002 and 910. Both receive the unlisted symbol under recognition of 0, 9 and 1. The resulting cuts start with $(1,7,4)$ and $(1,8,4)$ and agree thereafter. Losing cut 1 defeats this particular code.

**Could a better code work?** The same addition at …11003 and …99884 has original deviations 992 and 995. Even recognizing 0, 1, 8 and 9 together leaves the pattern 99. in both. Their resulting cuts are $(6,4,3,0,4,6,5,0,0,4,1,0,\ldots)$ and $(6,3,3,0,4,6,5,0,0,4,1,0,\ldots)$. Without cut 1 no message computed solely from that pattern can distinguish the backgrounds, regardless of its length.

**A different result with all original deviations.** For any one known nonnegative addition in radix $B\ge6$, keep cut zero. Allow any missing positive indices at mutual distances at least three. All other level-zero cuts are known, including a terminal reference. Then every compatible completion has the same resulting cuts. Consequently the set of possible backgrounds stays exactly as with full output evidence. This need not be a singleton. An unknown common offset cancels against the terminal reading. At each overlap the difference of the two readings of a shared cut equals the difference of the offsets. Every window connected to the terminal reading is therefore calibrated.

Write $H$ for the resulting cuts. The deviation at place $i$ is $H_i-2H_{i+1}+H_{i+2}$ modulo $B$. Subtract the original deviation and the known addend digit. The remainder is the incoming carry bit minus the change of background, which is zero or one. Compare any two completions with the same original deviations. If the cut at $j>0$ differs by $a$, the differences at places $j,j-1$ are $a,-2a$ because the neighboring cuts agree. With equal background changes both must be in $\{-1,0,1\}$, forcing $a=0$.

Otherwise order the comparison so both differences lie in $\{0,1,2\}$. Then $a+ a+(-2a)$, evaluated with those representatives, is a multiple of $B$ between zero and six. A nonzero difference requires base six and both representatives equal to two. At place zero the difference must be one since no carry enters. If $j=1$, the second representative would be one. If $j=2$, the difference at place zero would equal $a=2$. If neither index differs, place zero has difference zero. This excludes the remaining possibility.

The boundary matters. At base five with one uncertain place and addition $5Q-1$, …00001 and …44440 have original deviation one. Their cuts are $(3,1,4,1,0,\ldots)$ and $(3,4,4,1,0,\ldots)$. In decimal, losing cut **zero** at 12,345,678,889 ties …11000 and …99888. Both have original deviations 999 and the later cuts all agree. The inverse accepts missing resulting entries as None when the original deviations are recoverable and the terminal cut is known. It retains every actual completion even outside the spacing theorem.

#### What returns when the odd digits keep their names?

Keep every resulting cut except cut 1. For the same 112 decimal additions the **unique smallest** selection of individually recognizable original deviation digits is now **1, 3, 5, 7, 9**. All unrecognized digits share a mark. This asks which original digits must remain recognizable, a different minimum from the number of message symbols with complete cuts.

Merely retaining parity fails. At deficit 111 the words 010 and 092 both read even, odd, even. The starts have backgrounds zero and one and low blocks 010 and 103. Their resulting cuts start at $(9,7,4)$ and $(9,6,4)$ and agree thereafter.

**Why five and why these five?** The following cycle lists conflicts. For each edge either digit must be recognized because the words differ only through those digits. The decoder knows the deficit. Cuts other than 1 coincide within each row.

| Digits | Deficit | Original words | Backgrounds |
|---|---|---|---|
| 0,1 | 2 | 001 and 010 | 0,9 |
| 1,4 | 4 | 991 and 994 | 1,9 |
| 4,7 | 7 | 994 and 997 | 1,9 |
| 7,2 | 12 | 997 and 992 | 1,9 |
| 2,5 | 5 | 992 and 995 | 1,9 |
| 5,8 | 8 | 995 and 998 | 1,9 |
| 8,3 | 13 | 998 and 993 | 1,9 |
| 3,6 | 6 | 993 and 996 | 1,9 |
| 6,9 | 1 | 999 and 966 | 1,9 |
| 9,0 | 1 | 999 and 990 | 1,9 |
| 7,9 | 111 | 007 and 009 | 0,1 |

A digit covers two of the first ten edges. Five suffice to cover the cycle only by covering each edge exactly once. This leaves the alternating selections, all even or all odd. The last row excludes all even. The closing edge 9,0 even agrees at cut 1. The obligation to distinguish its original words persists with complete outputs.

#### Why does an untouched place change the answer?

**In every even base $B\ge4$, two and only two ambiguities survive parity.** Take $r\ge2$ unrestricted places, a constant background above them, and any known addition $B^rQ-d$ with $0\le d\le R_r$. Keep the parity of each original deviation and all resulting cuts except cut 1. Both ambiguities require the largest deficit $d=R_r$. Here are the original deviations, highest place first, with leading zeros understood. Put $L=B-1$.

| Background 0 | Background 1 | Decimal at four places | Difference at cut 1 |
|---|---|---|---|
| $(0,B-3)$ | $(0,L)$ | 0007 and 0009 | $-1$ |
| $(1,0)$ | $(L,2)$ | 0010 and 0092 | $-1$ |

**One additional bit is necessary and sufficient with parity.** Did the maximal deviation occur anywhere? Only the right column contains it. Recognizing each odd digit already includes this information. Recognizing each even digit conceals the entire first difference. In the absence of parity the choice of names is a different problem.

**Proof.** All digit differences below are second minus first modulo $B$. Write $a$ for the difference at the missing cut. The second difference of the cuts is the resulting deviation. Its differences at places 0 and 1 are therefore $-2a,a$, with zero above. At units no borrow enters the subtraction of $d$. Since the original deviations agree in parity and $-2a$ is even, the background changes agree in parity too. Of the three coincident rows in the upper table only the maximal background changes, by one modulo $B$. This leaves backgrounds 0 and 1, both with upper addition $Q-1$. Both low blocks borrow out.

At each place the actual input digits have opposite parity. At every place above 1 the incoming borrows coincide, since subtracting them from the original deviations leaves equal resulting deviations. Work down from the top. While the higher digits of $d$ are ones its next digit is at most one. For both subtractions to borrow out, the two opposite-parity digits must be 0 and 1, the deficit digit must be 1, and the input digit 1 must have an incoming borrow. Above place 1 both borrows thus equal one. Equality of the deviations there fixes the order as 0 then 1. This repeats down to place 1.

At place 1 the same bound forces digits 0 and 1 in either order. The one requires a units borrow, so the units deficit is 1 and the corresponding input units digit is zero. The other units digit is odd and cannot borrow. Thus $d=R_r$. In order 0 then 1, the change of incoming borrow is $+1$ and the change of original deviation is zero. In reverse order these changes are $-1$ and $-2$. Either way $a=-1$. The required units difference $-2a=2$ fixes the remaining digit in each row of the table. Conversely both rows realize these borrows and differences. Summing with the cut weights recovers exactly the stated single discrepancy.

**Move the addition and the missing cut together.** Multiply the addition by $B^s$, leave the $s$ lower digits unrestricted, and omit cut $s+1$. With only the translated observations the same ambiguities remain. Include the original parities and resulting cuts below the addition too. For every $s\ge1$ parity alone now suffices. Indeed, the deviation difference at the untouched place $s-1$ must equal $a=-1$. Neither background changes in these surviving cases. That odd difference contradicts agreement of the original parities there. A place outside the arithmetic can be essential to what the measurements express.

#### Can every original deviation be even?

**In every odd base the ambiguity can survive at every start, using only even deviations.** Take $r\ge2$, $s\ge0$, deficit 1 and the same missing cut $s+1$. In base seven with $r=4,s=2$ the original words are 002400 on background 6 and 000046 on background 0. The cuts begin $(2,2,1,6,6)$ and $(2,2,1,4,6)$. All later cuts agree. Even naming every odd digit leaves these inputs indistinguishable.

Here is the construction, with digits written from the **lowest** place upward. Put $L=B-1$. In the active block on background $L$ use actual digits $[B-4]_B,1,L,\ldots,L$, where brackets denote least residue. Below the block use $L$ throughout. The original deviations in the block are $B-3,2,0,\ldots,0$. On background zero the active digits are all zero. If lower places are present put $B-3$ immediately below the block and $L$ everywhere further down. Every original deviation is even, including at base three.

The active subtraction of one borrows out only on background zero. Thus the upper additions are $Q$ on $L$ and $Q-1$ on zero, with identical upper deviations and final background zero. The zero-background result minus the other result has deviations $4,-2$ modulo $B$ in the first two active places, zero higher up and $-2$ immediately below when present. Those are exactly the second differences for a single cut discrepancy of $-2$ at $s+1$. At three the first active digit is 2 and subtraction still needs no borrow. In an odd base a change by a whole radix can reverse the parity of an integer representative. In an even base parity is common to every representative. This is the precise step on which the earlier exclusion depends.

**Binary has its own boundary.** At units let $M=2^r$, $d=M-1$ and use low blocks 1 on background zero and $M-2$ on background one. The original deviations agree everywhere. Adding one leaves output deviations represented by 2 and 0 respectively. Only cut 1 differs. At higher starts parity suffices again. The same argument at the first active digit excludes the changed background. The untouched lower place then requires an even cut difference, hence zero modulo two. With identical outputs and original deviations the remaining distinct backgrounds would require opposite input bits at every active place and identical incoming borrows. A common final borrow then forces a common borrow from every lower place, down to the impossible incoming borrow at units.

#### How much of the upper record has to be known?

**Three cuts with a shared unknown offset suffice even when the lower windows have unrelated offsets.** Put $k=s+r$ at the first constant input place above the active block. Keep cuts $k,k+1,k+2$. Their consecutive differences are the sum of the upper deviations and that sum less the first deviation. The table above therefore identifies the entire sequence of upper deviations, including the coincidence of three explanations. From those deviations all calibrated upper cuts follow by their defining sums. This preserves every compatible start with its multiplicity. If another window overlaps those cuts it must still agree there.

For $B\ge3$ and any fixed positive allowed deficit, this is the fewest upper cuts for reconstructing the upper pattern from upper cuts alone with a common unknown offset. Low blocks zero and $d$ realize both outgoing borrows on **every** background. Of $2B$ possibilities exactly three share a pattern, leaving $2B-2>B$. Any two cuts with a common unknown offset express at most $B$ differences. At deficit zero only the $B$ patterns from $Q$ occur and the first difference suffices. In binary the upper patterns are the zero sequence and a single initial one, so two cuts suffice and one cannot. Lower evidence can change a minimum for a particular report.

**How little of the second rise matters?** Write $x=H(k+1)-H(k)$ and $y=H(k+2)-H(k+1)$ modulo $B$. The first upper deviation is $y-x$. For $B\ge3$, with outgoing borrow $p$ and original background $c$, the table reads

$$y-x=-1-p-[c=B-1]\pmod B.$$

Thus at every start and width in this family, even with unknown deficit, equal rises are impossible for $B\ge4$. In ternary they occur on background 2 with a borrow. In binary they occur for the zero upper pattern. In an even base from four up, the rises have equal parity precisely when exactly one of the borrow and maximal background occurs. Both present and both absent give opposite parities. At odd radix subtracting a whole base changes the parity of a representative.

**Keep $x$ and just the bit $[y-x=-1\bmod B]$.** Put $t=[-x-S]_B$. The [inverse](../methodologies/general_mathematics_continuum.py) returns every upper explanation $(c,p)$.

| Bit | $t$ | Explanations |
|---|---|---|
| 1 | $0$ through $B-2$ | $(t,0)$ |
| 0 | $1$ through $B-2$ | $(t+1,1)$ |
| 0 | $B-1$ | $(B-1,0),(0,1),(1,1)$ |

All other entries are impossible. This follows by subtracting $S$ in the upper table. Directly at two, the single initial one has bit 1 and the three zero patterns have bit 0. The low digits and actual deficit must still admit the listed borrow. For positive deficit and $B\ge3$ one bit beyond $x$ is necessary by the count above. Parity alone as that extra bit fails even in decimal. At $t=B-2$ the explanations $(B-2,0)$ and $(B-1,1)$ have differences $-1$ and $-3$. At ten their rises are $(5,4)$ and $(5,2)$. The second rises are both even.

**Can that lost overlap matter even with the lower evidence?** In decimal add 123,456,789,991 at units. Leave 2, 5 and 8 unnamed. Observe cut 0 equal to 6 and readings 1, 2, 0 on cuts 1 to 3 through windows sharing cut 2. All four original deviations are unnamed. The [inverse](../methodologies/general_mathematics_continuum.py) admits exactly these starts. The table shows calibrated values for comparison.

| Background | Low digits | Deviations | Cuts 1, 2, 3 | Cuts 4, 5, 6 |
|---|---|---|---|---|
| 1 | 3393 | 2282 | 4, 5, 3 | 3, 5, 6 |
| 2 | 0007 | 8885 | 1, 2, 0 | 5, 7, 7 |
| 2 | 4400 | 2288 | 8, 9, 7 | 6, 7, 7 |

To reproduce the list, each original place has three choices on each of ten backgrounds. Add the background digitwise modulo ten to recover the low digits, perform the addition with carries, then retain cut 0 and both lower differences. Of the $810$ starts exactly the three rows survive. An increase of two from cut 4 to 5 excludes only the last. A separate reading of cut 6 has no further effect with its own free offset. Include cut 5 in that window too. An increase of zero now requires the second row, one the first, and every other increase excludes all three. **Cut 6 was already observed. Sharing cut 5 makes its difference observable.**

#### Can the other rise speak for itself?

The comparison bit uses **both** rises. Suppose only the omitted rise is available where its message is formed. For $B\ge3$ put $t=[-S-x]_B$ and $r'=[-S-y]_B$. Subtract the rise identity above from $t$ using the listed explanations. The complete possibilities are

| $t$ | $r'$ | Why |
|---|---|---|
| $0,\ldots,B-2$ | $t+1$ | No borrow below the maximal background |
| $1,\ldots,B-3$ | $t+2$ | Borrow on background $t+1$ |
| $B-2$ | $1$ | Borrow on the maximal background |
| $B-1$ | $1$ | All three explanations in the last row above |

Each row also works in reverse by substitution. A range with lower limit above its upper limit is empty. The cost depends on where the other rise is available and on what is promised.

* **Retain $x$.** The conflicts for $r'$ are the successive neighbours along $2,3,\ldots,B-1,1$. Each edge requires different marks. Alternating along this path suffices, so send $((r'-2)\bmod(B-1))\bmod2$. In decimal this asks whether $y$ belongs to $\{0,4,6,8\}$.
* **Retain $y$.** At $r'=1$ the three alternatives $t=0,B-2,B-1$ require three marks. Send parity on $1,\ldots,B-2$, parity opposite to $B-2$ at zero and a third mark at $B-1$. Every other column has at most two consecutive positive alternatives. At decimal $y=2$, three patterns have **five** explanations.
* **Certify a proposed $y$ with $x$ known.** Every column has different support. Zero has none, only 1 meets row zero, and for $2\le i<j$ row $j-1$ meets $j$ but misses $i$. Thus every one of the $B$ messages is necessary. An unread rise allows all compatible columns. A measured $r'=0$ excludes them all.

These bounds use both borrows on every background. [The code](../methodologies/general_mathematics_continuum.py) keeps the explanations with `upper_patterns`. At deficit zero $x$ alone suffices. Never use the independent mark of an attained pattern to validate an arbitrary proposal.

#### Where can a lower digit exclude an upper pattern?

For even $B\ge4$ the only obstacle to ordinary parity in either direction is the entry $(B-2,1)$. Remove it and competing residues differ by one or $B-1$, both odd. Restore it and its row also contains $B-1$, its column also contains zero as a row index. In either direction the rivals now share parity. Normalization preserves parity differences in even radix.

Allow the same nonempty set of active deviation words on every background and an unknown deficit from a common set containing zero with maximum $D$. Assume no further observations. On the maximal background write

$$L(w)=\sum_{i=0}^{m-1}B^i[w_i-1]_B.$$

**Parity works both ways exactly when every $L(w)\ge D$.** Strict inequality $L(w)<D$ admits the disputed borrow. Deficit zero admits both competing entries. This criterion permits correlations among places, distinct alphabets and gaps in the deficit set. Shifting the addition by $s$ places multiplies the comparison by $B^s$ with the untouched digits the same on both sides. For independently chosen digits from one alphabet and $D=11\ldots1$ in radix $B$, the criterion reduces to excluding deviation 1. Without it every actual digit is at least one. With it the all-ones word has actual value zero.

**Keep the measured lower cuts.** In decimal retain $H_0=6$ and lower rises 1 and 8 from cuts 1 through 3. Allow $d=0,\ldots,1111$. With deviations in $\{2,5,8\}$ the 975 compatible occurrences have 792 distinct starts and 499 deficits. The counts by upper rises are

```text
xy      09  10  20  21  32  42  54  64  65  76  87  97  98
count  102  63  27  93 107  81  78  27  96 108  95  15  83
```

Both directions still need one bit, as seen at $x=2$ and $y=2$. Allow 1 at **one** place. Without the measurements any place could lower the block below 1111. With them, only the thousands place restores $(5,2)$. Why?

That pattern requires background 9, a borrow, resulting background zero and upper cuts $9,4,6$. Write the first seven cuts as $(6,j,j+1,j+9,9,4,6)$ modulo ten. Second differences force the resulting low digits, units first, to be $(7-j,7,2-j,j-5)$ modulo ten. Borrow requires a block at least $10000-1111=8889$. Only $j=3,4$ qualify, at 8974 and 9873. Thus **$d-L$ must be 1026 or 127**. Even the smaller gap requires $L\le984$. A leading 1 in the deviation word leaves actual digits 1,4,7 below a leading zero. Every one of those 27 blocks lies between 111 and 777, so only the gap 127 fits, once each. A 1 anywhere else leaves the leading actual digit positive.

For the single word `1822` the measured cuts admit these witnesses among others.

| Background | Actual low block | Deficit | Cuts 0 through 6 | Rises |
|---:|---:|---:|---|---|
| 0 | 1822 | 345 | 6019146 | 3,2 |
| 9 | 0711 | 41 | 6786046 | 4,2 |
| 9 | 0711 | 838 | 6453946 | 5,2 |
| 8 | 9600 | 147 | 6231504 | 5,4 |

Each row has one deficit throughout. The four deficits are distinct. More generally `deficit_witnesses` retains every shared cut, including across windows. For each upper explanation and each consistent assignment of uncalibrated cuts, second differences plus the resulting background recover the output block $Y$. With original block $X$ including untouched digits, width $k=s+m$ and outgoing borrow $p$, the entire operation requires

$$B^s d=X-Y+pB^k.$$

Keep exactly integral deficits in range. Conversely this equality fixes the low output and the prescribed borrow. Two actual upper cuts and all the second differences fix the cuts back down to units. Thus the reconstruction also suffices. The same calculation applies in odd bases and binary without imposing parity.

#### Why can two alternatives require three labels?

Return to the 975 occurrences with deviations 2,5,8. Keep the deficit and both upper rises. The [background](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#why-would-recognizing-1-or-8-help) is unique throughout. What about the original word? Of the 876 distinct reports, 777 admit one word and 99 admit two. Here are three of the ties, with words printed thousands first.

| Deficit | Rises | Background | Possible deviation words |
|---:|---|---:|---|
| 1037 | 4,2 | 9 | 8222 or 5525 |
| 254 | 6,5 | 7 | 8222 or 2828 |
| 47 | 8,7 | 5 | 5525 or 2828 |

One bit suffices to select within any known tie. Now mark the original word **without access to the report**. Every two of these three words must have different marks because they coincide somewhere. Thus even a decoder with the complete report needs at least three possible marks. The units digit achieves three.

Why that placement? In every tie the upper cuts agree. The overlapping windows allow a common difference $h$ on cuts 1,2,3, with zero elsewhere. Second differences then change the output digits by $(-h,0,-h,h)$ modulo ten, units first. The same deficit acts on both words. At units the original difference is exactly $-h$ modulo ten, necessarily nonzero for distinct words. Hence $h$ is among $\pm3,\pm6$. At any higher place a difference of incoming borrows can change the digit comparison by at most one. At tens only zero fits the original alphabet. At hundreds and thousands even a changed borrow cannot cancel the difference. Thus **any one of those three informative places suffices, while tens never separates a tie**.

The full enumeration in `test_deficit_placements` checks this reasoning. In increasing units order the original changes are $(3,0,3,-3)$ in 86 cases, $(6,0,6,-6)$ in ten and $(6,0,6,3)$ in three. The last two changes agree through hundreds and differ in the thousands place.

#### Can the reports belong to one operation?

The tens digit becomes decisive when the operation itself is unknown. Keep the same lower observations in each experiment. Let the starting words and backgrounds vary freely across experiments, with one shared deficit. The upper rises $(3,2),(5,4),(7,6)$ admit exactly the following possibilities. Each entry lists all deviation words at that deficit and those rises.

| Deficit | 3,2 | 5,4 | 7,6 | Further possible rises |
|---:|---|---|---|---|
| 149 | 2525 or 5222 | 8228 | 2822 | none |
| 479 | 2855 or 5552 | 8558 | 2252 | 2,0 and 8,7 and 9,8 |
| 509 | 2885 or 5582 | 8588 | 2282 | 8,7 |

Six joint assignments survive. The tens digit of **any** one word distinguishes the operations. It never selects between the two words in the first column at that operation. If no other reports were collected, all six assignments remain. If a complete survey establishes that $(8,7)$ is impossible, only the two at 149 remain. Even then the units of the first word can vary.

Sometimes every three reports fit and the four together cannot. Try $(2,1),(7,6),(8,7),(9,8)$. Omitting each in turn permits respectively 277, 882, 852 and 549. With the last omitted, 549 is the only possibility and excludes $(9,8)$.

To reproduce the count, put each of the 975 occurrences under its rises and deficit. Intersect the sets of deficits for all required reports and remove the union for all certified impossibilities. At each surviving deficit multiply the word counts across the independently chosen starts, then sum over deficits. This counts every assignment once because it has one common operation. For the 13 distinct patterns there are 198 compatible nonempty selections among 8191. The inclusion-minimal incompatible selections comprise 18 of size two, 53 of size three and just the one of size four above. These counts concern the stated measurements and allowed starts. Requiring the same start again would change the calculation.

#### Which exclusions survive overlapping windows?

The same question has a finite calculation for **every** base $B\ge2$, every width and every starting place in this family. At two this tests the full stated deficit interval, including additions above the binary minimum. All cuts from $s+r$ up are known. Below them allow arbitrary missing cuts and windows, each with its own unknown additive offset. For equal reports the cut differences $h_j$ are constant within each window. Shared cuts identify those constants, calibrated cuts fix them to zero, and each unread cut is independently free. Conversely these conditions permit matching reports. The required deviation differences are exactly

$$D_j=h_j-2h_{j+1}+h_{j+2}\pmod B.$$

For each competing background assignment collect **all** original digits at places where the deviations disagree. The assignment defeats recognition exactly when every digit in that set is unnamed. Keep the inclusion-minimal sets. An empty set among them means even complete naming fails. An empty family means no names are needed. A sufficient selection meets every set. This is [restricted observation](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RH_UNIFIED_MANUSCRIPT.md#what-information-can-an-auxiliary-observation-use) with the additional requirement that the same names apply at every place.

For example the decimal exclusions include the whole triple $\{1,2,3\}$ with no smaller exclusion inside it. The circuit above proves a lower bound. The full family at units for every $r\ge3$ consists of 25 minimal exclusions. The twelve inclusion-minimal selections have sizes five (odds), six (evens plus either 7 or 9) and eight (nine alternatives). At any higher start the smallest selections are exactly the odds and the evens. These counts use cut $s+1$ alone unread.

| Base | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fewest names at units, $r\ge3$ | impossible | impossible | 2 | impossible | 3 | 5 | 4 | 7 | 5 | 9 | 6 | 10 |

At four decimal places compare windows on cuts $\{1,2\}$ and $\{2,3\}$. With all other cuts known, seven names suffice and fewer fail. Remove 2 from the first window and the minimum becomes eight. Remove it instead from the second and the minimum becomes nine. The same cuts remain represented throughout. Which observations share a reference changes the answer.

**Why can a fifth place with deviation zero upset that answer?** Keep the overlap. At four places there are 22 minimal two-digit exclusions. Avoiding them leaves exactly nine candidate triples that could share one mark and no larger selection. Eight triples are themselves minimal exclusions. Only $\{2,5,8\}$ works. At five places there are 33 minimal exclusions, all of size two. Each of the three choices of two from $\{2,5,8\}$ now fails. Exactly twelve choices of two digits can remain unnamed. The minimum of eight names persists at every larger width by the calculation below, checking through width eleven.

**What if several marks can each name a class?** Require one code on all digits at every place. In the subtraction below discard a transition whenever its two original deviations have different codes. A surviving path with different backgrounds disproves the code. Conversely every collision follows such a path. The [executable checks](../tests/test_recovery.py) use `recognition_conflicts` with `labels`. At widths four and five the minima are

| Lower windows | Symbols | A sufficient partition |
|---|---:|---|
| 12 and 23 | 5 | 05, 16, 27, 38, 49 |
| 1 and 23 | 6 | 0, 15, 26, 37, 48, 9 |
| 12 and 3 | 10 | Every digit separate |

For the overlap, four classes cover at most nine digits by the triple calculation. For the middle row the only possible mergers at four places are 04, 15, 17, 26, 28, 37, 39, 48. None can form a triple. Five classes would require 04 and 26, leaving no partner for 8. At five places only 15, 26, 37, 48 survive. In the last row every merger fails. These lower bounds concern individual classes. Sufficiency needs **simultaneous** verification. Under the overlap at four places either merger 04 or 16 alone works. Both together lose deviations 1104 and 6600 at deficit 1109 on backgrounds 0 and 9. The lower cuts 0295 and 0740 differ by five throughout the window, with identical upper cuts.

**Move the shared reference.** At width four with the overlap and cut zero calibrated, retain only the indicated upper cuts with one free offset. For each upper explanation compute its actual cuts. Compare all explanations agreeing up to that offset, using their actual upper differences in $D_j$ below. Comparing only the triple with identical upper records would discard the new conflicts.

| Shared upper cuts | Forbidden individual mergers | Minimum symbols |
|---|---:|---:|
| 456 | 22 | 5 |
| 45 | 45 | 10 |
| 46 | 45 | 10 |
| 56 | 32 | 5 |

All 45 conflicts leave no merger. In both remaining rows the calibrated lower bound of five still applies and reduction modulo five survives the full calculation. At deficit 102 the blocks 4400 on 5 and 0011 on 6 have deviations 9955 and 4455. Both read 4400 modulo five. Their cuts 7202196 and 7202751 agree below and both rise by eight from 4 to 5. From 5 to 6 one rises by seven and the other by six.

Consider the same infinite inputs at both widths. Their low five digits are 94009 on background 9 and 02110 on background 0. Their original deviations are 05110 and 02110. The leading zero in each belongs to a digit already equal to its own background. Use deficit 3101.

| Width | Admitted deficit range | Cuts from background 9 | Cuts from background 0 |
|---|---|---|---|
| 4 | 0 through 1111 | 9, 6, 1, 6, 0 | 9, 5, 0, 5, 0 |
| 5 | 0 through 11111 | 0, 8, 4, 0, 5 | 0, 7, 3, 9, 5 |

Later cuts agree within each row. At either width the difference on cuts 1 to 3 is uniformly $-1$, invisible through the offsets. The four-place row is a control **outside** its allowed range. The fifth place admits the deficit itself. The same hidden change of 5 to 2 now matters inside the promised family. This is why the bound on the shared deficit belongs in the proof alongside the two subtractions. [Try the other triples in the account atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#why-would-recognizing-1-or-8-help).

**Where does the first conflict occur?** The example at 3101 keeps the fifth deviation zero. Allow all starts. With the same overlap the first deficit at which naming can fail has a different order.

| Digits sharing a mark | First deficit | Original deviations, background 9 first | Other background |
|---|---:|---|---:|
| 2, 5, 8 | 1114 | 99215 and 99812 | 1 |
| 2, 8 | 2713 | 08818 and 02212 | 0 |
| 2, 5 | 3011 | 05110 and 02110 | 0 |
| 5, 8 | 6011 | 08110 and 05110 | 0 |

The first row has cuts $9,1,3,4,4$ and $9,3,5,6,4$ with all later cuts equal. Inside both windows the difference is two. With any one name restored the words separate. This remains true of **every** competing explanation through deficit 2712 for each proper subset of those three unnamed digits.

For the lower bounds replace the repunit in the third subtraction below by the proposed ceiling on $d$, digit for digit. Use all five places since the bound can change at each. For every row the [test](../tests/test_recovery.py) finds no exclusion contained in the unnamed set at the preceding ceiling, then finds one at the stated ceiling. The conflicts accumulate because each larger range contains every earlier addition.

These first deficits persist at all widths $r\ge5$. For $d<10000$, an input that borrows out has all digits zero from place 4 up. Two such inputs on backgrounds 0 and 1 disagree there at the recognizable deviations 0 and 9. The other candidate must therefore be on background 9 without a final borrow. From place 4 up it must match the other original deviations, hence have digit 9 or 8 respectively. The equal resulting deviations at place 4 require that same digit there after subtraction, since the borrowing input has output digit 9. No borrow enters place 4 on background 9. Thus all higher places can be omitted down to width five or repeated indefinitely with the same differences. This argument concerns the first conflicts in this table, with precisely these windows and recognizable boundary digits.

**How to verify all widths.** The [calculation](../methodologies/general_mathematics_continuum.py) in `recognition_conflicts` uses the upper table. For each history retain its original background $c$, final background $t$ and required final borrow. The possible triples are $(L,0,0),(0,0,1),(1,1,1)$, taking only comparisons with distinct original backgrounds. At two this follows directly from $Q=1$. At each active digit $x$ with incoming borrow $p$ and common deficit digit $d_i$, the resulting deviation is $x-d_i-p-t$ modulo $B$. Thus $D_j$ and one digit specify the competing digit. Retain both outgoing borrows and the borrow in $R_r-d$. All three start at zero. The last must end at zero. These simultaneous conditions are necessary and sufficient by positional subtraction. For fixed inputs the outcomes change only at the three borrow thresholds. At equal states supersets of an existing exclusion can be discarded because every continuation adds the same further requirements to either history.

Above the highest free cut the rule repeats with $D_j=0$. Any path between the eight borrow states shortens to at most seven steps by deleting loops, losing at most some naming requirements. It can regain any length at its required exit without adding a requirement. For the three comparisons in the order listed above (first with second, first with third, second with third), use deficit digit 1 and input digits $(L,0),(L-1,0),(0,1)$ respectively. Each repeats the exit state with equal original deviations. Thus testing widths 3 through 9 suffices for the entire table with cut 1 missing. Below the addition there is no borrow. Each required difference of original deviations is $D_j$ plus the difference of background changes. Repeated requirements can use the same digits. With only cut $s+1$ free there are at most two such lower conditions, at $s-1$ and everywhere below it. This explains why starts 0, 1 and 2 cover every start here. This reduction preserves the naming requirements. To count actual histories use `tail_witnesses` at the actual width.

**A ceiling and a single addition answer different questions.** In 1114 through 2712 every ceiling includes 1114. With only 258 merged, exactly 240 individual deficits in that interval cause a conflict. They are $100h+10t+u$ for $h=11,\ldots,19$ or $21,\ldots,26$, $1\le t\le8$ and $u=4,7$. Try 1114, 1115, 1117 with `fixed_deficit`.

To reproduce the elimination, use the actual digit of $d$ at each step of the subtraction. Try the three background choices in the common upper pattern two at a time, and each of ten constant differences across cuts 1 to 3. In that interval only backgrounds 1 then 9 with difference 8 survive. From units upward the successive borrow states are 00, 10, 01, 01, 10, 10. The allowed deficit digits are 4 or 7, then 1 through 8, 1 through 9, 1 or 2, then zero. Intersecting with the interval leaves $15\cdot8\cdot2$ possibilities. At higher places the deficit is zero. Continued borrow on both backgrounds 0 and 1 would require two zero digits with incompatible deviations 0 and 9. Against background 9 the borrowing side requires zero and exact agreement of that deviation forces the other digit to be 9 or 8 respectively. Zero cut difference throughout the high region then excludes any incoming borrow on the other side. These same digits extend every survivor. Thus the criterion holds at every width from five up with these windows.

#### Which changes of reference cancel?

Place the cuts at $j,j+1$ above those at $j+L,j+L+1$. The recovered digit deviation is their alternating sum. Thus a disturbance is invisible there exactly when it has the form row offset plus column offset. Indeed the first three errors prescribe the last as the sum of its two neighbours minus the opposite error. At $L=1$ the middle cut occurs twice. Its two appearances must agree.

This is the same calculation as the [exchanges in the square](#which-twists-can-the-rows-conceal). In a complete rectangular array choose any row and column. Subtract the corresponding row and column entries from each entry and restore the shared corner once. The result vanishes exactly for sums of row and column offsets. For dimensions $n_1,\ldots,n_d$ take a difference from a chosen level on every axis. Expanding the product of these differences leaves the original array plus terms each missing an axis. Conversely every term missing an axis cancels. The residual vanishes on the chosen levels and every assignment off them is possible by taking the array itself zero on those levels. Thus there are exactly $\prod_i(n_i-1)$ free residues after allowing arbitrary sums of terms missing an axis. This works even in composite radix.

**Whose offsets are shared?** For $t$ labelled three-by-three arrays of exchange marks, independent row and column changes leave $4t$ free bits. With the same row and column changes throughout, keep the four corner parities of any tier and all nine differences from it on each other tier. They suffice because any alignment of that tier now aligns them all. They vary freely, hence $4+9(t-1)$ bits are necessary. Two tiers admit 8,192 classes instead of 256. Flipping one entire row on just one tier preserves every separate corner parity but changes the shared arrangement. This concerns the mark arrays with no outside rows fixed. Arithmetic rotation of the carried windows has its own law above.

**Which cut records can occur?** With $N$ digits and a terminal cut, the last $\min(L,N+1)$ reports must vanish. Every label in those suffixes is below $L$. Conversely each earlier report has coefficient one on the digit $L-1$ places beyond its cut and involves only later digits otherwise. The rectangular differences recover exactly those digits relative to the background, with the first $\min(N,L-1)$ deviations free. A single high level can therefore admit no digit reconstruction at all and still reject a proposed report. In decimal at $L=10$ one digit allows only $(0,0)$, never $(1,0)$.

#### Does the argument need a last digit?

Use arbitrary finite windows of a possibly infinite inscription. Each has its own unknown reference $c_W$. Use the cut sums above restricted to that window, with zeros beyond its boundary for this calculation. These are finite sums even when the inscription has no constant tail. The second differences recover $w_{W,i}=x_i-c_W$ for each occurrence in the window. The ordering of the sums may differ between windows. Keep the correspondence of their shared places.

**Try three decimal windows.** AB reads $(0,1)$, BC reads $(0,1)$, CA reads $(0,8)$. All ten choices for A work. Replace 8 by 9. Each window still works, and any two still work together. The three require a change of $1+1+9=1$ modulo ten on return to A. No arrangement fits.

In general, form the incidence graph of windows and their observed places. On every incidence the required difference from reference to digit is $w_{W,i}$ and the reverse difference is its negative. The observations fit exactly when these differences sum to zero around every finite closed walk. Necessity follows by cancellation. For sufficiency assign any residue at one vertex of each connected component. Add the differences along a finite path to each other vertex. Two such paths agree because following one and reversing the other closes a walk. All solutions differ by a common shift per component. The choice of an initial vertex has no effect on the relative values. This applies even to an infinite graph with ordinary choice of representatives. No infinite digit sum was used.

For a finite consistent graph with $V$ vertices including all named places and references, $E$ incidences and $r$ components there are exactly $B^r$ assignments. A known value anywhere in a component fixes its shift. Any spanning forest has $V-r$ incidences whose differences can vary freely. Each of the remaining $E-V+r$ incidences must agree with the path already present in the forest. These conditions are independent since altering just one such incidence changes only its own discrepancy. Repeated contacts count separately. Isolated places count as components. In the [directed-flow scene](../PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md#when-is-the-discarded-direction-recoverable), the same forest count is instead the dimension of the invisible circulation after vertex imbalances are known; a constraint on difference records becomes the number of necessary additional flow readings.

In the three windows, the two contacts of CA introduce one new reference and one condition on return. Omitting that window preserves all ten digit assignments when its last reading is 8, yet hides the contradiction when it is 9. Retaining the reference but leaving both its contacts blank also leaves its own offset free. Thus a report redundant for recovering digits can be indispensable for checking compatibility.

If a different right boundary is used for every cut, the second differences need not be local. For instance weights on digits $(0,1)$ with zero reference give reports $(2,1,0)$ in a common window. End the first sum before the second digit and they become $(0,1,0)$. At ten the apparent first deviation becomes 8 instead of 0. The unknown shift of a whole window and a change of membership within it are different freedoms.

### Which digits occur at the complementary boundaries?

Put $r=B-m>0$. The $m$ lower readings at $i/m$ for $0\le i<m$ and the $r$ upper readings at $j/r$ for $1\le j\le r$ occupy exactly the digits listed by the complementary formulas below. At an upper boundary use the digit immediately below it, so one has the repeating maximal digit. For digit $d$ the signed residual is

$$z_d=[r(d+1)]_B-r,\qquad z_d-z_{d-1}=r-Bv(d),$$

where $v(d)=\lfloor r(d+1)/B\rfloor-\lfloor rd/B\rfloor$ and the preceding place is cyclic. Indeed $z_d=rd-B\lfloor r(d+1)/B\rfloor$. At a lower reading this equals $Bi-md$ in $[0,m)$, at an upper reading it equals $rd-Bj$ in $[-r,0)$. The next start is $z_d$ on the lower side or $-z_d$ on the upper side. The sign records the boundary convention. For seven in ten the residuals in digit order are

~~~text
digit       0  1  2   3  4  5   6  7  8   9
residual    0  3  6  -1  2  5  -2  1  4  -3
next digit  0  4  8   3  2  7   6  1  5   9
~~~

The six rotating digits trace $142857$. The upper starts give the repeating thirds $3,6,9$. Zero is a fixed lower start. Seven increments of $+3$ and three of $-7$ cancel. Both increments are odd here. For odd radix they have opposite parity. The upper boundary and zero can coincide modulo one while retaining different digit histories.

#### When is a turn indistinguishable from a complement?

On $142857$ a displacement of three places agrees with $C(d)=9-d$. On 0,3,6,9 continuation fixes each digit and complementation moves all four. Consequently $C$ after three places fixes the six moving digits and exchanges 0 with 9 and 3 with 6. In particular the exchange of 1 and 8 on the seventh says nothing by itself about the treatment of 0 and 9.

For $t>0$ the number of agreements is

$$\gcd(B^t+1,m)+\gcd(B^t+1,r)-2.$$

In an extent $n$, a nonzero residue $x$ qualifies exactly when $(B^t+1)x=0$ modulo $n$. Indeed at an interior fraction away from a digit boundary complementation corresponds to $n-x$. A solution has reduced denominator $q=n/\gcd(n,x)$ coprime to $B$, so it never reaches a boundary. Conversely an initial exact boundary has a fixed exterior continuation and cannot qualify. Away from boundaries the digit identifies the start within its extent. The two exterior representatives exchange under complementation and stay fixed under continuation, hence both subtractions.

All prescribed interior starts qualify together precisely when $B^t=-1$ modulo the least common multiple of their reduced denominators. In twelve with extents five and seven the digits 2,4,7,9 need $t=2$ modulo four. The other six interior digits need $t=3$ modulo six. Every interior digit admits a turn. No common turn works. For odd prime extents this test uses the actual orders. At twin primes $p,p+2$, the same radix $2p+2$ acts by $+2$ and $-2$. Negating a unit start preserves its reduced denominator. Changing stride can change that denominator.

**Exchange the conventions.** Reflection of the fractions interchanges the two boundary conventions and complements every digit. Thus $P_{B-m}=C P_m C$. At each initial exact grid boundary the two descriptions of the same first digit use the same side of that boundary, hence the same exterior continuation. Elsewhere they use the same fraction with opposite conventions. They first disagree when that fraction terminates, by one unit at that place. Later they continue at zero and the maximal digit. Thus at displacement $t$ the number of disagreements is

$$\sum_{n\ \mathrm{in}\ (m,r)}\left(\gcd(B^{t+1},n)-\gcd(B,n)\right).$$

Count both extents, even when equal. The first term counts fractions reaching an integer after multiplication by $B^{t+1}$ and the second removes those already on the initial grid. For 7 and 3 in decimal there is no disagreement. For 4 and 6 the starts 2 and 7 distinguish the conventions. For 2 and 8 the count grows from two to six.

**Where is the difference?** Here read fractional places in increasing order, starting at one. In $0.25000\ldots=0.24999\ldots$ one unit at place two equals the entire maximal tail after it. Subtracting each inscription's own eventual digit modulo ten leaves deviations $(2,5,0,\ldots)$ and $(3,5,0,\ldots)$. The printed 2 is unchanged. It is the only place where the deviations differ. At a general branch $k$ the change is $+1$ before $k$ and zero thereafter. At the branch the decrement cancels the reference change. Thus $0.5000\ldots$ and $0.4999\ldots$ agree even at all cuts.

In any window of deviations with an unknown additive offset, a shift constant throughout the window disappears. The two inscriptions therefore separate precisely when a measured window crosses the branch, or a calibrated deviation in the unchanged prefix is available. For overlapping windows with free offsets, each connected component admits one common shift. For weighted cuts the change at cut $j$ (numbered from zero) is the sum of the label weights on the first $\max(k-1-j,0)$ positions modulo $B$. The same component test now applies to those sums. A crossing alone need not survive this weighting.

After $t$ places the fixed count is $\gcd(B^t-1,m)+\gcd(B^t-1,r)$ and the number of attained positions is $m/\gcd(B^t,m)+r/\gcd(B^t,r)$. On each side multiplication by $B^t$ modulo its denominator $n$ has $\gcd(B^t,n)$ inputs per attained value, and the fixed positions solve $(B^t-1)x=0$ modulo $n$. The upper side represents residue zero by $r$. In radix sixteen with seven lower starts the fixed digits are $0,5,10,15$ with signed residuals $0,-3,-6,-9$. At width twenty with fourteen lower starts, digits ten apart agree from the next place onward. In general $z_d=z_e$ precisely when $d-e$ is divisible by $B/\gcd(B,m)$, the same classes that occur in the translated measurements below."""


SHARED_PHASE = r"""**What if those same occurrences share a different phase?** Apply the digit continuation above to each occurrence in the four populations. This is an additional experiment. No phase is implied by the inscription. With a common shift of 1 through 5 places, the two original contrasts at 9 and 5 suffice even when the shift is unknown.

| Counts at 0 through 9 | Shift 1 | Shift 2 | Shift 3 | Shift 4 | Shift 5 |
|---|---|---|---|---|---|
| 0111110111 | −4,−2 | −4,−2 | −4,−2 | −4,−2 | −4,−2 |
| 2330110000 | 2,2 | −6,−6 | 2,−2 | −4,−4 | 6,0 |
| 1220221000 | 0,−2 | −8,−2 | 0,−2 | −4,−6 | 0,2 |
| 0110332000 | −2,−6 | −10,2 | −2,−2 | −4,−8 | −6,4 |

No entry appears in different rows. In contrast, **every row permits −4 at 9 and −2 at 5** if the shifts can differ. In the second row these require shifts 4 and 3. Admitting shift zero also makes the original readings possible for all four populations. At shift four the first and third populations agree on every printed contrast except the one at 5.

The inclusion-minimal selections among the eight printed positions for a shared nonzero shift are $\{5,9\},\{1,4,5\},\{2,4,5\},\{4,5,8\},\{5,7,8\}$. To reproduce the comparison, retain each population and shift together and discard a selection whenever distinct populations have equal selected values at any of their allowed shifts. See [the executable checks](../tests/test_recovery.py) for all 256 selections and the [window calculation](../methodologies/general_mathematics_continuum.py) for the arithmetic."""


def render_numeral_atlas(numeral_rows_index: list[tuple[str, str, str, str, str]]) -> str:
    """Render `NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`."""
    lines = [
        "# Numeral Dossier Atlas — Phase, Time, Space & Scale Dilations",
        "",
        "> **[TheCosmicPattern](https://github.com/TheCosmicPattern)** · **Location**: `NUMERALS/` · **12 Numeral & Radix Dossiers (`0..9`, Hex `A..F` & `0/G`, Cyclic `142857 / 369`)**  ",
        "> **Scope**: Arbitrary-modulus `(m, b)` phase-cleavage and semigroup gap sets alongside the decimal specimen `(7, 10)`, unimodular $16 \\times 16$ integer matrix $H_{16}$, physical constant character census (`165` occurrences), and Euclidean quotient $Q(n,k)=\\lfloor n/k\\rfloor$ / divisibility $D(n,k)=[k \\mid n]$ pair reconstruction.",
        "",
        "<details>",
        "<summary><strong>Executable Summary Card for <code>ATLAS-NUMERALS-12</code> (Click to Expand)</strong></summary>",
        "",
        "| Mathematical Dimension | Exact Specification (`ATLAS-NUMERALS-12`) |",
        "|---|---|",
        "| **Identifier & Notation** | `ATLAS-NUMERALS-12` (`0..9`, `A..F` & `0/G`, `142857/369`) — **Numeral Phase, Time, Space & Scale Dilation Atlas** \\| 4-bit index `#9` (`1001`) |",
        "| **7-Bit Code & XOR Mirror** | `'0'..'9'` (`0x30..0x39`) $\\leftrightarrow$ `'O'..'F'` (`0x4F..0x46`) under `0x7F ^ c` (`'0' ^ 'O' = 0x7F`, `'7' ^ 'H' = 0x7F`, `'9' ^ 'F' = 0x7F`) |",
        "| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` (`|K| = 117`, `numeral_character_rows()` `165` rows, `symbol_pointer_rows` `32` rows) |",
        "| **Evaluated Coordinates** | **Scale**: $s = N + m - 1$ \\| **Phase**: $D(h) = 2A(h) - N$ \\| **Gap Shift**: $y_x = x + \\beta_{7,10}(x)$ \\| **Carry**: $u_j = a_j + 10c_j - c_{j+1}$ |",
        "| **Forward Projection ($q$)** | $q_{7,10}(r) = \\lfloor 10r/7 \\rfloor \\in V = \\{0,1,2,4,5,7,8\\}$ ($\\det X = +7$) alongside omitted gaps $!V = \\{3,6,9\\}$ ($\\det Y = -3$) |",
        "| **Right-Inverse Section ($s$)** | $y_x = x + \\#\\{z \\in !V : z < y_x\\}$ and unimodular $16 \\times 16$ `integer_h_prime_matrix()` ($|\\det H_{16}| = 1$) |",
        "| **Kernel Residual ($\\ker(q; s)$)** | Omitted gap count $\\beta_{7,10}(x) \\in \\{0, 1, 2\\}$, interior carry coboundary $10c_j - c_{j+1}$, and `'0'/'G'` slot 15 pointer fork |",
        "| **Annihilator ($C \\cdot E = 0$)** | $X + Y = J$, $X X^T - Y Y^T = 4J$, $Y^{-1} = -X^{-1} + J/21$, and $\\mathrm{val}_{10}(10c_j - c_{j+1}) = 0$ when $c_0 = 0$ |",
        "| **Closed-Form Sequences & CLI** | **Direct**: $B(s)=s 2^{s-1}$, $L(s)=(s+2)2^{s-1}$, reptend `142857`, $Q(n,k)=\\lfloor n/k\\rfloor$ \\| **Complementary**: $3n$ (`{3,6,9}`), zero sequence $a(n)=0$ \\| `python3 methodologies/implicative_math_engine.py --lookup \"DIGIT-7\"` |",
        "",
        "</details>",
        "",
        "---",
        "",
        WINDOW_PYRAMID,
        "",
        "## What the positions outside the quotient image determine",
        "",
        "For $0<m<b$ and $0\\le x<m$, write $bx=mq+r$ with $0\\le r<m$. The complementary positions in increasing order are $\\lfloor(bj-1)/(b-m)\\rfloor$, for $1\\le j\\le b-m$. Indeed the number of occupied positions strictly below $i$ is $\\lceil mi/b\\rceil$, leaving $\\lfloor(b-m)i/b\\rfloor$ others. At seven in ten, $3,6,9$ are all available as measuring positions. The full quotient and remainder grid has 70 cells and seven attained. Restricting both axes to 0 through 6 hides $(7,1)$ and $(8,4)$. A grid of starts and remainders instead has all seven in 49 cells.",
        "",
        "**When the complementary places are the measuring positions.** There is a stronger use of the ranks than listing them. At width $b$ with $0<m<b$ put $g=\\gcd(b,m)$, $n=b/g$, $k=(b-m)/g$. The complementary indicator is $v(i)=\\lfloor k(i+1)/n\\rfloor-\\lfloor ki/n\\rfloor$. For loads $x_i$ of total $N$ let $Y_t=\\sum_i v(i+t)x_i$. At each translate suppose both $Y_t$ and $N-Y_t$ have the same additive error. It may vary arbitrarily between translates. Their difference $C_t=2Y_t-N$ survives. This agreement of the errors is a hypothesis about the observation.",
        "",
        "Group the counts at addresses congruent modulo $n$ into $X_j$. Choose $h$ with $hk\\equiv1\\pmod n$. Then",
        "",
        "$$\\sum_{t=0}^{n-1}C_t=(2k-n)N,\\qquad C_{t+h}-C_t=2(X_{-h-1-t}-X_{-h-t}).$$",
        "",
        "Each address is counted $k$ times in one period. Increasing the argument of $\\lfloor ki/n\\rfloor$ by $h$ adds a constant plus the indicator of $i\\equiv-h\\pmod n$. Taking its consecutive difference proves the second identity. All adjacent differences together determine the $X_j$ up to a common addition. The first identity fixes that addition unless $2k=n$. In that exceptional case every common addition survives and an independent total suffices. Redistributing inside a congruence class is invisible. Conversely these changes exhaust the ambiguity. With independently changing errors on the complementary measurements the cancellation itself can fail.",
        "",
        "At ten the three positions $3,6,9$ give $h=7$ and every load is determined. Omitting these three positions from the measurement would discard the very calculation that identifies the whole. The same initial pattern at width thirteen has four complementary ranks for $m=9$. At width twenty and $m=14$ the pattern repeats and only the sums at addresses ten apart are determined. Scaling numerator and denominator preserves their ratio while changing what the measurements recover.",
        "",
        "**The inscription as a partial observation.** Take $9,2,7,4,3,5,1,8$. This time use one occurrence per printed label as a test population. Retain the differences at precisely the printed labels. This assigns no timing to the inscription. It gives",
        "",
        "$$(-4,-2,-4,-2,-6,-2,-2,-2).$$",
        "",
        "Suppose the receiving description has only those labelled differences. There is no implied count at 0, no bound of one at a place and no given total. Every compatible nonnegative integer population in address order is",
        "",
        "$$x=(0,1,1,1,1,1,0,1,1,1)+u(-1,-1,-1,0,1,1,1,0,0,0)+v(-2,-2,-2,1,0,0,0,1,1,1).$$",
        "",
        "Substitution shows both variations preserve all eight differences. They are independent and exhaustive because the ten rows are invertible by the preceding calculation. Integrality follows at addresses 6 and 3. The inequalities reduce to $u\\ge0$, $v\\ge-1$ and $u+2v\\le0$. Hence there are exactly four possibilities, $(0,0),(0,-1),(1,-1),(2,-1)$. Their totals are $8-2v$. Knowing the total eight uniquely selects the original population. Prescribing vacancy at 0 leaves two. Prescribing one occupant at 0 uniquely selects the population with one also at 6. Leaving the observation at 0 blank imposes neither condition. Reporting the numerical difference zero at 0 is incompatible with all four, since the possible reports there are $-4,-10,-8,-6$ respectively. Thus a blank, a vacancy, a zero and the occurrence of the numeral 0 have verifiably different effects on the same example.",
        "",
        SHARED_PHASE,
        "",
        "**Which occurrences does a complete carry record identify?** The seven rows in [the carry table](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) use the six repeating blocks of $x/7$ for $x=1,\\ldots,6$, with zero blocks at the outer indices 0 and 7. Row $r$ adds the blocks indexed by $r$ and $r+1$ before carrying. For $r=1$ the columns of $142857+285714$ sum to $(3,12,7,15,6,11)$. Three occurrences of $142857$ give $(3,12,6,24,15,21)$. Both displays are $428571$ with zero wrap. Their carries are $(0,1,0,1,0,1)$ and $(0,1,0,2,1,2)$. Even a correct multiplier does not specify the occurrences.",
        "",
        "Here is a simultaneous determination for any finite multiplicities $x_i$ at starting residues $0\\le i<m$, base $b\\ge2$. Let $r_{ij}$ be the least nonnegative residue of $i b^j$ modulo $m$. Write $S_j=\\sum_i x_i r_{ij}$ and $S_j=m c_j+R_j$. Use ordinary remainders for $R_j$, or the representative $m$ for zero throughout a repeating block of nines in decimal. Then the raw column $u_j$ and displayed digit $a_j$ satisfy",
        "",
        "$$u_j=\\frac{bS_j-S_{j+1}}m,\\qquad a_j=\\frac{bR_j-R_{j+1}}m,\\qquad u_j-a_j=b c_j-c_{j+1}.$$",
        "",
        "These follow by summing the division identities. No starting carry has to be supplied. A cyclic block requires the phases to return. With $b=10,m=7$ the third row index $r=3$ has $S_j=7$ throughout. Choosing $R_j=7$ gives six nines with zero carries. Choosing $R_j=0$ gives six zeros with carry one everywhere. The wrap retains the difference in integer value.",
        "",
        "**The full inverse at seven.** Suppose all six labelled $S_j$ are known, equivalently the carries and total remainders with the convention specified. Phases three apart have sum $7N$, where $N$ counts nonzero starts. Their differences are the following matrix applied to $(x_1-x_6,x_2-x_5,x_3-x_4)$ in that order.",
        "",
        "$$\\begin{pmatrix}-5&-3&-1\\\\-1&5&-3\\\\-3&1&5\\end{pmatrix}.$$",
        "",
        "Indeed the multipliers are $1,3,2$ followed by their negatives modulo seven. The determinant is $-196$. Thus the whole ambiguity consists of redistributing complete complementary contributions and varying $x_0$ freely. More precisely, the three differences $d_i$ must be integral and the three sums of opposite counts have the form $|d_i|+2p_i$. The $p_i$ are arbitrary nonnegative integers of total $P=(N-\\sum_i|d_i|)/2$. For consistent data the number of nonzero-start populations is $\\binom{P+2}{2}$ by counting these allocations. For $S_j=7$ there are three. For $S_j=7P$ there is no bound on the ambiguity as $P$ increases.",
        "",
        "Even collecting every base at this modulus cannot distinguish these allocations. A multiplier divisible by seven contributes zero and every other multiplier permutes the six residues compatibly with negation. Compare the translated sums $S(t)=\\sum_i x_i((i+t)\\bmod 7)$. With $N_*=\\sum_i x_i$ including zeros, $\\sum_t S(t)=21N_*$ and $S(t+1)-S(t)=N_*-7x_{6-t\\bmod 7}$. Every count is present in these simultaneous equations. In particular $7x_0=N_*+S(6)-S(0)$. At that boundary an occurrence at zero changes the difference even though it contributes zero to every unshifted multiplication. This is the unit-change calculation for the floor sections in [Nominal](../NOMINAL/NOMINAL_DOSSIER.md).",
        "",
        '**What all prime powers still miss.** Allow finite populations of signed integer starts, with repetitions. For modulus $m\\ge1$ and integer multiplier $b$ retain the sum $S_m(b)=\\sum_x [bx]_m$, where brackets give the least nonnegative residue and the sum includes every occurrence. A start $a$ and a start $-a$ together contribute zero if $m$ divides $ba$, and $m$ otherwise. Thus $\\{1,-1,6,-6\\}$ and $\\{2,-2,3,-3\\}$ give identical sums for every multiplier at every prime power. At modulus six and multiplier one the sums are six and twelve.',
        '',
        'The loss has no fixed order. Take any $n\\ge1$ distinct primes. For each subset use the product of its members (empty product one) with both signs. Put the even subsets in one population and the odd subsets in another. These populations agree for every multiplier whenever $m/\\gcd(m,b)$ omits any one of the primes. Toggling that prime reverses the subset parity without affecting the divisibility test. This holds even if the modulus contains further primes or repeated factors. With the whole product as modulus and a multiplier coprime to it, only the full subset contributes zero. The sums differ by exactly the modulus. Adding any common population, however asymmetric, preserves every agreement and this difference. Each signed contribution to the sum of residues is zero or one full width when combined with its negative. The next inverse allows unrelated multiplicities at every sign.',
        '',
        '**A single base over all widths.** Fix any integer $b\\ge2$. The labelled sums $S_m(b)$ over all widths determine every nonzero signed multiplicity. Let $p_j,n_j$ be the counts at $j,-j$ for $j>0$. For all sufficiently large $m$,',
        '',
        '$$S_m(b)=A+mL,\\qquad A=b\\sum_{j>0}j(p_j-n_j),\\quad L=\\sum_{j>0}n_j.$$',
        '',
        'Thus the eventual affine function determines $A,L$. Define a finitely supported signed list $w$ with $w_{bj}=p_j$, $w_{bj-1}=-n_j$, and all other entries zero. These addresses are positive and disjoint. Integer division, including exact multiples on the negative side, gives',
        '',
        '$$\\frac{A+mL-S_m(b)}{m}=\\sum_{k\\ge1}w_k\\lfloor k/m\\rfloor=\\sum_{\\ell\\ge1}T_{\\ell m},\\qquad T_r=\\sum_{k\\ge r}w_k.$$',
        '',
        'Indeed $[-bj]_m=m-bj+m\\lfloor(bj-1)/m\\rfloor$. The sums over multiples determine the tails uniquely. A largest differing tail would give a differing sum at that very index. Their successive differences give $w$. Even the order of a reconstruction is dispensable. The multiples of $b$ and their immediate predecessors distinguish the signs. At multiplier one this distinction can fail. Starts $1,-2$ and starts $0,-1$ agree at every width, including in total size.',
        '',
        'An arbitrary number of zeros is invisible throughout. For known size $N_*$ the zero count is $N_*-\\sum_{j>0}(p_j+n_j)$. With a known bound $|x|\\le K$, widths through $bK+2$ suffice, since the last two give the affine function. Without a bound, every finite family admits an extra nonzero start divisible by all its moduli. Even with known positive size, translating a start by their common multiple leaves all those reports unchanged. The result concerns sums on one fixed population. Compare the [signed additions](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-all-carry-measurements-recover-without-a-given-total). A repeated intermediate value there can disappear from every carry because its input and result counts agree. The same cancellation in a balanced collection of steps retains the transfers.',
        '',
        "**What each occurrence excludes.** At every occurrence with digit $i$, retain the ten truth values $[i\\ne d]$, one for each decimal reference $d$. Exactly nine hold. The remaining place is the occurrence's own address. This is a ten-bit record even before adding context. It has ten possible words for a single known decimal digit. Ten independent binary choices would have $2^{10}$ words. Those are different claims. At a place of unknown occupancy the record itself is undecided. A recorded 0 differs from all nine other digits.",
        '',
        'For an alphabet of size $b>1$, let $x_d$ count occurrences at $d$ and $N$ count all occurrences. The column totals of these exclusions satisfy',
        '',
        '$$E_d=N-x_d,\\qquad \\sum_d E_d=(b-1)N.$$',
        '',
        'Thus the complete exclusion totals determine all the counts. They need no selected reference. For the eight printed occurrences, in decimal address order the totals are $(8,7,7,7,7,7,8,7,7,7)$. Every occurrence excludes both 0 and 6. The four populations above arose after discarding these incidences and retaining eight different measurements. Even keeping just the requirement that each printed label occur eliminates the other three populations in that experiment. All three have zero at 3. The inscription by itself does not prohibit additional unprinted occurrences in a larger population.',
        '',
        '**What can be additional to the ten fields?** If a digit records the units place of a signed integer $x=i+10k$, the same ten fields allow every integer $k$. Even the parity of $x$ follows from the digit, but its sign need not. Keeping the fractions of $x$ at three and seven on this occurrence distinguishes exactly 21 possibilities for $k$ modulo 21. Indeed $10$ is invertible at both widths. The combined record distinguishes 210 residue classes. Every class still permits both strict signs. Zero occurs in one class that also contains $210$ and $-210$. The joint membership in a class, sign and equality to zero imposes constraints on which further fields coexist. Changing $x$ by $210$ preserves all three residues but adds $21,70,30$ to the respective quotients at ten, three and seven.',
        '',
        '**Sign, parity and the fractions on the same occurrences.** Where the addresses are integers, attach to each contact the signed difference $s=i-d$. Its sign, parity and the statement $s\\ne0$ coexist. Zero is even and has neither strict sign. Negation preserves parity and exchanges the strict signs. The decimal reflection $i\\mapsto9-i$ reverses the parity of an individual digit, yet reflecting both participants preserves the parity of their difference. A change of the reference alone has its own effect. For example from digit 6 the references 3 and 9 give opposite odd differences, and 0 gives a positive even one.',
        '',
        'For every positive width $m$ put $s=mq_m+r_m$, $0\\le r_m<m$, and $t_m(s)=r_m/m$. For the fractions at seven and three the division identities give',
        '',
        '$$3r_7-7r_3+4s=21(q_3-q_7).$$',
        '',
        'For every width the two orientations obey',
        '',
        '$$t_m(s)+t_m(-s)=[m\\nmid s],\\qquad q_m(s)+q_m(-s)=-[m\\nmid s].$$',
        '',
        'Here $q_m(s)$ denotes the quotient at $s$. These follow by division of $-s$, including the integral boundary. At zero remainder both fractional parts vanish. The endpoint $1-0=1$ is a different representative from the fractional part zero. For $s=3$ the fractions at seven contribute $3/7$ and $4/7$, those at three contribute zero in both orientations, and the parity fraction is $1/2$ in both. For $s=-3$ the seven fractions exchange. For $s=0$ they all vanish. At $s=7$ the seven fractions vanish but the three fractions sum to one. At $s=21$ both vanish despite a positive displacement. The full quotients still distinguish it from zero.',
        '',
        '**Recovery with the original places fixed.** Sum the two fractional contributions on each occurrence relative to a given residue $a$ at width $m>1$. The result $E_{m,a}$ counts the occurrences outside that residue. Every occurrence contributes to $m-1$ exclusions. Hence the sum over $a$ gives $(m-1)N$ and the remainder counts are $N-E_{m,a}$. This argument compares both directions of one contact. Independent records of presence alone need not identify their multiplicities.',
        '',
        'Seven and three together leave precisely one freedom on decimal counts. The populations supported once each on $0,1,2$ and on $7,8,9$ have identical remainder counts at both widths. At seven the possible differences are confined to the transfers between $i$ and $i+7$ for $i=0,1,2$. At three these transfers form a circuit through all three residues, so their amounts must agree. Since seven is odd, the common transfer changes the even count by one unit per unit transferred. Parity determines it. The occurrence at zero is therefore determined too, without any change of the starts.',
        '',
        'There is an integral inverse using ten exclusion totals. Keep both parity exclusions, any two at three and any six at seven. The parity exclusions sum to $N$. Complete the other rows by their known sums. To see integrality, first solve the seven counts by assigning the loads at residues 0, 1, 2 to their lower addresses. The discrepancies at three have sum zero. They are corrected by integer transfers along the circuit, since one may route every surplus to a deficit. The remaining parity discrepancy is corrected by the common transfer with coefficient of absolute value one. Check all counts for nonnegativity. These ten scalar measurements are minimal among integer linear measurements on unrestricted nonnegative decimal populations. Fewer have a nonzero rational kernel vector. Clearing denominators and separating its positive and negative parts gives two populations with the same measurements. This minimality concerns population totals. It gives no lower bound of ten independent bits for the name of a digit.',
        '',
        '**What changes with the alphabet and the signed range?** For a known interval of $B$ consecutive integers, encode a difference of populations as a polynomial with exponents $0,\\ldots,B-1$ relative to the lower end. For any nonempty finite set of widths $m>1$ put',
        '',
        '$$L(z)=\\mathrm{lcm}_m(z^m-1),\\qquad D=\\deg L.$$',
        '',
        'Agreement of every exclusion total is equivalent to divisibility by $L$. Indeed reduction modulo $z^m-1$ sums coefficients in each residue class, with a common change of labels for the lower end. Divisibility by every factor is exactly divisibility by the least common multiple. Consequently the dimension of the invisible differences over the rationals is $\\max(0,B-D)$. The monic polynomial $L$ has integer coefficients by cyclotomic factorization, so its translates give integer differences as well. At $B=D+1$, write $L=\\sum_i a_i z^i$. The populations $\\max(a_i,0)$ and $\\max(-a_i,0)$ have identical reports and differ at the leading coefficient. Neither the order of the measurements nor a preferred zero of the interval enters this test.',
        '',
        'For widths $2,3,7$ the degree is ten. At eleven places the populations with counts $1,2,2,1$ on $0,1,2,3$ and the same counts on $7,8,9,10$ agree in every row. Their difference is $(1-z^7)(1+z+z^2)(1+z)$. If the association of the residues on each occurrence survives, the same three widths distinguish 42 consecutive positions, since a common difference must be divisible by 42. At 43 there is a repeated address. Complete rows separately and complete incidence together have different ranges.',
        '',
        'For coprime $W>M>1$ with $\\mu=W-M>1$, the widths $W,M,\\mu$ are pairwise coprime. Their root sets share just 1, giving $D=2W-2$. For $10,7,3$ parity is already contained in width ten. On the nineteen signed addresses $-9,\\ldots,9$ the sole undetected direction is proportional to',
        '',
        '$$(1-z^{10})(1+z+\\cdots+z^6)(1+z+z^2).$$',
        '',
        'The first block occupies the negative side and the second the positive side. Each has mass 21. Neither touches zero. Hence the count at zero is fixed even while the signed distribution varies. A count of positive occurrences removes the entire ambiguity. At $16,9,7$ the corresponding threshold is thirty places. Changing the widths, the permitted signs or the association of reports changes what is determined.',
        '',
        '**Refraction across changes of description.** A single collection of occurrences can have different coincidences, exclusions and directions under different conditions. We use refraction here for that dependence, reserving optical predictions for a specified propagation law. The relation among the descriptions can itself be the unknown. Let $S$ be the admitted situations. Each may carry its own participants, allowed contacts, coordinates and correspondences. For every supplied observation let $p_i$ give its record on $S$, including any relevant status. For evidence $y_i$ retain the whole intersection of the inverse images. Include a missing measurement as a restriction only when the mechanism of its absence is evidence.',
        '',
        'For any further description $q$, a record $z$ is excluded exactly when',
        '',
        '$$q^{-1}(z)\\ \\subseteq\\ \\bigcup_i\\{s:p_i(s)\\ne y_i\\}.$$',
        '',
        'This follows by taking complements in $S$. The right side keeps all reasons for exclusion, including overlaps. The same proof uses arbitrary admissible subsets in place of equalities and arbitrary families, with no fixed number of tessellations. A complete list of the exclusions in the target recovers its support. It does not count how many ways a permissible outcome occurs. If an outcome is possible, a condition $A$ is forced there precisely when no compatible occurrence lies outside $A$. It is undecided when both kinds of witness remain. Projecting the complement alone can therefore give a misleading answer.',
        '',
        'There is an exact test for carrying *every* exclusion through a change of tessellation. Let $p,q$ label the cells containing each situation, restricting both ranges to attained cells. Put $C_z=p(q^{-1}(z))$. For a set $U$ of old cells the new cell $z$ admits membership in $U$ if $C_z$ meets $U$ and forces it if $C_z\\subseteq U$. Thus taking possible images commutes with every complement precisely when every $C_z$ is a singleton. A mixed cell proves necessity by choosing just one of its old labels. A singleton proves sufficiency by direct membership. In both directions this requires the same partition up to renaming. When the test fails, the nonempty intersections of the cells are the coarsest refinement that retains both memberships. Any preserving cell must sit inside one of those intersections. The argument applies to any family by retaining each jointly attained assignment. Overlapping covers work by retaining the full set of memberships at each occurrence, including no membership. Counts, timing and identity require the corresponding witnesses within these intersections.',
        '',
        'For instance with decimal labels read by residue modulo seven, 0 and 7 coincide. The image of the digits other than 0 still contains residue zero. A digit at residue zero that is also outside residue one modulo three cannot be 7. It must be 0. The exclusions have to refer to the same occurrence. The complementary reports at seven and three considered separately in the population calculation lose this association.',
        '',
        'A second example changes the base in the division of one by seven. The same starting remainder 1 gives digit 1 and next remainder 0 at base seven, digit 1 and next remainder 1 at base eight, digit 1 and next remainder 3 at base ten. At the first interface the identical visible digit accompanies termination, indefinite repetition or a six-place cycle. The permitted continuations come from the new remainders and the continuing base. In particular, each of the bases eight and ten has four invertible digits. Their sets are $\\{1,3,5,7\\}$ and $\\{1,3,7,9\\}$. Five stays a digit and loses invertibility. Nine gains eligibility as a digit. Every invertible digit squares to 1 modulo eight, whereas 3 squares to 9 modulo ten. No bijection can preserve their multiplication. A count of four in each base hides that exclusion.',
        '',
        '**The counts themselves as numerals.** Take the four populations allowed by the eight differences, labelled $A,B,C,D$ by their respective loads $(0,0),(2,0),(1,1),(0,2)$ at addresses 0 and 6. Keep each count at 0 and 6 as a written digit in its own right. These are eight occurrences with values $(0,0;2,0;1,1;0,2)$. Four are written zeros. A vacant place has contributed an actual numeral. The other eight decimal addresses in each description retain their loads. This comparison concerns alternative records, without assuming that four populations occurred together.',
        '',
        'Let $v_e$ be the digit on occurrence $e$. For every ordered choice of occurrences $e,f$, including coincidence, every relative displacement $h$ and every reference $d$ modulo ten, record',
        '',
        '$$[\\,v_f-v_e+h\\not\\equiv d\\pmod {10}\\,].$$',
        '',
        'There are $8^2\\cdot10^2=6400$ truth positions and 5760 exclusions. Separate offsets on the two occurrences enter through their difference. For a change of direction or scale substitute the actual transformed values for $v_e,v_f$. This is one explicit field of comparisons. Its size is no assertion of independence or preferred encoding. For any number of occurrences with independent decimal values the complete relative record determines them up to a common translation. Indeed the missing exclusion at $h=0$ gives each difference. Equal differences force all changes of value to agree. Conversely a common translation cancels in every difference. Thus for eight unrestricted values there are $10^7$ distinct relative records. Exactly 24 bits are necessary and sufficient for an arbitrary fixed-length binary index since $2^{23}<10^7\\le2^{24}$. Including the direct exclusions distinguishes all $10^8$ assignments. With the four descriptions already specified, these counts describe the comparison language, not further independent uncertainty in their values.',
        '',
        '**A simultaneous packing test.** For each record $j$ let $g_j(d)=a_jd+h_j$ modulo ten. Transport all its addresses by $g_j$. Also place its two written digits by this same rule, retaining their roles. A written count 0 may be repositioned. The number of occupants it describes never changes. Coupling the two placements is a testable extra condition. Across the four overlays let $P_d$ count occupants at $d$ and $V_d$ count written digits there. Their totals are 38 and 8. Compare the sums of squares $P=\\sum_d P_d^2$ and $V=\\sum_d V_d^2$. A common change of chart permutes both totals, so every relative arrangement has exactly one description with $g_A$ the identity. This removes no relational distinction for these costs. Keep the common transformation too when an absolute reference matters.',
        '',
        '| Permitted multipliers | Relative arrangements | Least simultaneous costs $(P,V)$ | Number at each |',
        '|---|---:|---|---|',
        '| $1$ | 1000 | $(148,16)$ and $(150,12)$ | 1 each |',
        '| $1,9$ | 8000 | $(148,12)$ | 2 |',
        '| $1,3,7,9$ | 64000 | $(146,12)$ | 3 |',
        '',
        'Here a cost survives if no other lowers at least one without raising the other. Each row includes all translations. For a reproducible enumeration, for each choice of three maps from the indicated set form',
        '',
        '$$P_d=x^A_d+\\sum_{j=B,C,D}x^j_{g_j^{-1}(d)},\\qquad V_d=\\sum_{j=A,B,C,D}\\sum_{i\\in\\{0,6\\}}[g_j(x_i^j)=d].$$',
        '',
        'Count the resulting cost entries and remove exactly the dominated ones. The three maps vary freely, which exhausts the stated competitors. The first row has incompatible minima. In the last row take $g_B(d)=d+1$, $g_C(d)=d+4$, $g_D(d)=7d+2$. The loads are $(4,3,4,4,4,4,4,4,3,4)$. Equalizing integer loads gives the lower bound 146. For the eight numerals, the repeated 0 in $A$ and repeated 1 in $C$ force at least two coincidences, giving the lower bound $8+2\\cdot2=12$. The example attains both. No wider class of permutations preserving these repetitions can lower either cost. The number of ties depends on the allowed maps. Holding the original absolute observations fixed would be another problem. Of the forty affine maps on a single row only the identity and $d\\mapsto6-d$ send each of these four populations to a member of the same family. The latter interchanges $B,D$ and fixes $A,C$. Requiring the original named occurrences further restricts the comparison.',
        '',
        'Require the four original alternatives to remain available exactly once while the absolute observations stay fixed. Testing each of the forty maps on each row gives only the same two choices per row. The choices on $B,D$ must agree to avoid losing a row. This leaves eight assignments, with $P=218$ throughout. The placements of the two zeros in $A$ either coincide with the placements of zeros in $B,D$ or avoid them. The repeated numeral in $C$ goes to 1 or 5. Thus four assignments have $V=24$ and four have $V=16$. If all eight numerals can move independently instead, eight distinct positions give $V=8$ in $10!/2!$ ways. These different minima specify exactly which relationships the freedom to displace has cost.',
        '',
        'There is a further test that a list of distinct placements misses. On any finite set of places with permitted sets $U_e$ for each labelled occurrence, the coefficient of $\\prod_d z_d^{n_d}$ in',
        '',
        '$$\\prod_e\\left(\\sum_{d\\in U_e} z_d\\right)$$',
        '',
        'counts placements with precisely those loads when choices are independent. An exclusion removes a term. A blank with no placement restriction leaves all terms. A written zero with a fixed address contributes its own factor. With shared maps, sum the monomials of the allowed joint assignments instead. Each exponent is the total of contributions to that place from the same assignment. Independent multiplication after forgetting shared conditions invents placements. This is why the allowed motions and the exclusions belong to the packing problem itself.',
        '',
        'Does the bound 16 come from the eight reports? Allow any permutation of the addresses within each row, still moving its written numerals by the same permutation. Keep the original four solutions exactly once. Now $P=218$ and the minimum of $V$ falls to 12. In row order the placed numerals can be $(6,6),(1,0),(4,4),(3,2)$. This keeps each population unchanged. The same printed digit need not have the same new address across different rows. A single permutation shared across all rows would preserve $V=24$.',
        '',
        'For an exact count, a source row $x$ can go to $y$ precisely when their load multisets agree. Only $B,D$ can exchange. A mark of value $v$ must land at some $i$ with $y_i=x_v$. Equal marks within a row have the same image and distinct ones have distinct images. The permitted choices number $2,2,4,10$ respectively for either matching of rows. For each choice complete the permutation freely within equal-load classes. The numbers of completions are $40320,240,288,48$ respectively, by multiplying the factorials of the remaining class sizes. Of the $2\\cdot2\\cdot2\\cdot4\\cdot10=320$ choices, 32 attain 12. To see this with rows fixed, the zeros in $A$ must go to 6 to avoid the forced 0 in $B$. The marks of $B,D$ drawn from $\\{1,2\\}$ must occupy different positions. This leaves 4 or 5 for the repeated mark of $C$ and four choices for the zero of $D$. This gives sixteen choices. The common permutation $d\\mapsto(6-d)\\bmod 10$ preserves $V$, exchanges $B,D$ and is its own inverse. Hence there are exactly sixteen choices with rows exchanged as well. In all, 4,280,706,662,400 of the 42,807,066,624,000 admissible permutations minimize $V$. This test preserves the observed solutions. Preserving the arithmetic of every possible input would require further conditions.',
        '',
        "## 1. Five Scaling Axes Converging on Slice Index `s = N + m - 1`",
        "",
        "Across the verified equation domains, numerals act simultaneously as coordinates along **five interacting scaling axes** tied to the slice parameter **`s = N + m - 1`**:",
        "",
        "1. **Scale / Slice Scaling (`s = N + m - 1`, $2^s$, $L(s) = (s+2)2^{s-1}$, $B(s) = s 2^{s-1}$, $\\alpha_i = \\nu(i) + 1$)**:",
        "   - Incrementing $s \\mapsto s + 1$ doubles the number of binary profiles from $2^s$ to $2^{s+1}$, expanding total slice terms to $L(s) = (s+2)2^{s-1}$ and cumulative start index to $B(s) = s \\cdot 2^{s-1}$.",
        "   - Within slice $s$, shifting every bin by `+1` (`NUM_01`, $\\alpha_i = \\nu(i) + 1$) maps weak compositions of $N = s - k$ into $m = k + 1$ parts bijectively onto strictly positive compositions of $s + 1 = N + m$ ($\\binom{N+m-1}{m-1}$).",
        "2. **Phase / Cut Scaling ($h \\in \\{0, 1, \\dots, m\\}$, $D(h) = 2A(h) - N$, $\\nu(m-h) = (D(h) - D(h-1))/2$)**:",
        "   - Sweeping the cut $h$ from left boundary $h = 0$ ($D(0) = -N$, `NUM_00`) to terminal boundary $h = m$ ($D(m) = +N$) scales suffix mass $A(h)$ against complementary prefix mass $N - A(h)$ by **`2`** (`NUM_02`), guaranteeing integer half-increments $\\nu(m-h)$ and $|\\det T_m| = 2^{m-1}$.",
        "3. **Quotient-Gap Space Scaling ($y_x = x + \\#\\{z \\in !V : z < y_x\\}$, `(m, B) = (7, 10)`)**:",
        "   - For `(7, 10)`, the 10 decimal digits `0..9` partition into:",
        "     - **7 Attained Quotient Digits ($V = \\{0, 1, 2, 4, 5, 7, 8\\}$, $\\det X = 7$)**: $q_r = \\lfloor 10r/7 \\rfloor$ shifts index $x \\in \\{0..6\\}$ by the exact count $\\beta_{7,10}(x) \\in \\{0, 1, 2\\}$ of omitted gaps below it (`0,1,2` by `0`; `4,5` by `+1`; `7,8` by `+2`).",
        "     - **3 Omitted Gap Selectors ($!V = \\{3, 6, 9\\}$, $\\det Y = -3$, $Y^{-1} = -X^{-1} + J/21$)**: sitting at gap steps $z_r = q_{r+1} - q_r - 1 = (0,0,1,0,1,0,1)$ (7-bit seats `{3, 5, 7}`, syndrome `1`, parity-extended word `170`, truth word `2`).",
        "4. **Temporal Carry & Orbit Scaling ($u_j = a_j + 10 c_j - c_{j+1}$, $T^6 = I$, $N = T^3 + I$)**:",
        "   - Under the order-6 `[8,4,4]` truth action $T = (13, 3, 10, 2)$, truth word `2` orbits through `2, 3, 14, 11, 12, 8` while nilpotent residual $N = T^3 + I$ ($N^2 = 0$, $\\mathrm{im}\\,N = \\ker N = \\{0, 6, 9, 15\\}$) cycles through `9, 15, 6, 9, 15, 6`.",
        "   - Across the 7-row cyclic reptend table for `W = 142857`, raw vectors $u_j = a_j + 10 c_j - c_{j+1}$ satisfy $\\mathrm{val}_{10}(u) = \\mathrm{val}_{10}(a) + c_0(10^6 - 1)$, telescoping interior carries $c_1..c_5$ to zero unless $c_0 = 1$ emits $Q = 999999 = 7W$.",
        "5. **7-Bit Hardware Complement & Unimodular 16-Address Matrix (`'0'..'9'` $\\leftrightarrow$ `'O'..'F'`, `integer_h_prime_matrix()`)**:",
        "   - Under `0x7F ^ c`, `'0'..'9'` (`0x30..0x39`) invert in reverse order onto `'O'..'F'` (`0x4F..0x46`): `'0' ^ 'O' = 0x7F`, `'7' ^ 'H' = 0x7F`, `'8' ^ 'G' = 0x7F`, `'9' ^ 'F' = 0x7F`.",
        "   - Over `labels = (1, 2, ..., 15, 0)`, `integer_h_prime_matrix()` joins 4 bit rows, 6 prime valuations ($p = 2, 3, 5, 7, 11, 13$), and 6 explicit residual rows `(9, 10, 12, 14, 15, 0)` into a unimodular $16 \\times 16$ integer matrix ($|\\det| = 1$).",
        "",
        "---",
        "",
        "## 2. Master Navigation Table of All 12 Numeral & Radix Dossiers",
        "",
        "| # | Numeral ID & Dossier Link | Symbol / ASCII | 7-Bit Bitwise Complement (`0x7F ^ c`) | $C_9(x) = 9-x$ & `(7,10)` Status | Primary Anchor Scenes & Metrics |",
        "|---:|---|---|---|---|---|",
    ]
    for idx, (nid, fname, sym_d, _name_d, metrics_d) in enumerate(numeral_rows_index, 1):
        spec = NUMERAL_SPECS[idx - 1]
        d_int = spec["digit_int"]
        if d_int <= 9:
            ch = str(d_int)
            cp = ord(ch)
            cc = 0x7F ^ cp
            cc_str = f"`{ch!r}` (`0x{cp:02X}`) $\\leftrightarrow$ `{chr(cc)!r}` (`0x{cc:02X}`, `LAT-{chr(cc)}`)"
            in_v = "Attained in $V$" if d_int in (0, 1, 2, 4, 5, 7, 8) else "**Omitted in $!V = \\{3,6,9\\}$**"
            c9_str = f"$C_9({d_int}) = {9 - d_int}$; {in_v}"
        elif d_int == 10:
            cc_str = "`'A'..'F'` (`0x41..0x46`) $\\leftrightarrow$ `'>','=','<',';',':','9'`"
            c9_str = "$15 \\oplus x = 15 - x$; `0/G` slot 15 fork & $16 \\times 16$ unimodular $H_{16}$"
        else:
            cc_str = "`W = 142857` (attained) $\\leftrightarrow$ `{0,3,6,9}` (complementary)"
            c9_str = "$7 \\times 142857 = 999999$; $X X^T - 4J = Y Y^T$ ($\\det X=7, \\det Y=-3$)"
        lines.append(
            f"| {idx} | [`{nid}`]({fname}) | {sym_d} | {cc_str} | {c9_str} | {metrics_d} |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 3. Complete 10-Digit Bitwise Complement, `(7,10)` Staircase, $H_{16}$ Column & Physical Serialization Table",
        "",
        "| Digit $d$ | ASCII `ord(d)` & Binary | 7-Bit Complement `0x7F ^ ord(d)` | `[7,4,3]` `(cw, syn, lead)` & Subcode | `(7,10)` Status & Shift $\\beta_{7,10}$ | $C_9(d) = 9-d$ Eigenpair | $H_{16}$ Col, Valuations $\\nu_p$ & Residual Row | Count in `numeral_character_rows()` (165 total) |",
        "|---:|---|---|---|---|---|---|---|",
        "| **`0`** | `48` (`0x30 = 0b0110000`) | `'O'` (`79 = 0x4F`, `LAT-O`) | `cw=0x34(52), syn=3, lead=4` | **In $V$** ($x=0, \\beta=0$) | `C9(0)=9`, diff `(0 - 9)` ($-1$) | Col 15, all $\\nu_p=0$, **Residual Row 15 (`wt 0`)** | **9** occurrences |",
        "| **`1`** | `49` (`0x31 = 0b0110001`) | `'N'` (`78 = 0x4E`, `LAT-N`) | `cw=0x33(51), syn=2, lead=2` | **In $V$** ($x=1, \\beta=0$, `W[0]`) | `C9(1)=8`, sum `(1 + 8)` ($+1$) | Col 0, all $\\nu_p=0$ (unit), Check Seat `1` | **20** occurrences |",
        "| **`2`** | `50` (`0x32 = 0b0110010`) | `'M'` (`77 = 0x4D`, `LAT-M`) | `cw=0x33(51), syn=1, lead=1` | **In $V$** ($x=2, \\beta=0$, `W[2]`) | `C9(2)=7`, sum `(2 + 7)` ($+1$) | Col 1, $\\nu_2=1$, Check Seat `2`, Truth word `2` | **16** occurrences |",
        "| **`3`** | `51` (`0x33 = 0b0110011`) | `'L'` (`76 = 0x4C`, `LAT-L`) | `cw=0x33(51), syn=0` (Std `[7,4,3]` CW) | **In $!V$** (1st gap $z_2=1$) | `C9(3)=6`, diff `(3 - 6)` ($-1$) | Col 2, $\\nu_3=1$, **1st Free Hamming Seat `3`** | **18** occurrences |",
        "| **`4`** | `52` (`0x34 = 0b0110100`) | `'K'` (`75 = 0x4B`, `LAT-K`) | `cw=0x34(52), syn=0` (Shared `[7,3,3]` CW) | **In $V$** ($x=3, \\beta=+1$, `W[1]`) | `C9(4)=5`, sum `(4 + 5)` ($+1$) | Col 3, $\\nu_2=2$ (squareful), Check Seat `4` | **8** occurrences |",
        "| **`5`** | `53` (`0x35 = 0b0110101`) | `'J'` (`74 = 0x4A`, `LAT-J`) | `cw=0x34(52), syn=1, lead=1` | **In $V$** ($x=4, \\beta=+1$, `W[4]`) | `C9(5)=4`, sum `(4 + 5)` ($+1$) | Col 4, $\\nu_5=1$, **2nd Free Hamming Seat `5`** | **8** occurrences |",
        "| **`6`** | `54` (`0x36 = 0b0110110`) | `'I'` (`73 = 0x49`, `LAT-I`) | `cw=0x34(52), syn=2, lead=2` | **In $!V$** (2nd gap $z_4=1$) | `C9(6)=3`, diff `(3 - 6)` ($-1$) | Col 5, $\\nu_2=1, \\nu_3=1$, **3rd Free Seat `6`** | **21** occurrences (max) |",
        "| **`7`** | `55` (`0x37 = 0b0110111`) | `'H'` (`72 = 0x48`, `LAT-H`) | `cw=0x33(51), syn=3, lead=4` | **In $V$** ($x=5, \\beta=+2$, `W[5]`) | `C9(7)=2`, sum `(2 + 7)` ($+1$) | Col 6, $\\nu_7=1$, **4th Free Hamming Seat `7`** | **15** occurrences |",
        "| **`8`** | `56` (`0x38 = 0b0111000`) | `'G'` (`71 = 0x47`, `LAT-G`) | `cw=0x78(120), syn=7, lead=64` | **In $V$** ($x=6, \\beta=+2$, `W[3]`) | `C9(8)=1`, sum `(1 + 8)` ($+1$) | Col 7, $\\nu_2=3$ (activates bit 3) | **12** occurrences |",
        "| **`9`** | `57` (`0x39 = 0b0111001`) | `'F'` (`70 = 0x46`, `LAT-F`) | `cw=0x19(25), syn=6, lead=32` (Shared `[7,3,3]`) | **In $!V$** (3rd gap $z_6=1$) | `C9(9)=0`, diff `(0 - 9)` ($-1$) | Col 8, $\\nu_3=2$, **1st Residual Row 10 (`wt 9`)** | **11** occurrences |",
        "| **`.` / `e` / `-`** | `46` / `101` / `45` | `'Q'` / `0x1A (SUB)` / `'R'` | `'R' ^ '-' = 0x7F`, `'Q' ^ '.' = 0x7F` | Non-digit punctuation in numerals | `('undefined', 'not-a-decimal-digit')` | Radix point `.` (10), exp `e` (9), sign `-` (8) | **27** occurrences (`138 + 27 = 165`) |",
        "",
        "---",
        "",
        "## 4. Parameter-Free Continuum Pillar 8, Symplectic Scaling & Null-Place Structure Across `NUM_00..NUM_11`",
        "",
        "- **Null Case-Alias Singletons (`DIGIT-0..DIGIT-9`, `U = 0`)**: On `alphabet_encoding_return` ($|K| = 117$), all 10 decimal digits lack uppercase/lowercase twins, so Observation 1 already isolates singleton fibers (`|H(p)| = 1, U = 0`) on the regular stratum of Archetype IV.",
        "- **Four Zeros & Coprime Seam Witness (`DIGIT-0`)**: Separates inhabited root `('solutions', (0,))` from `()`, `undefined`, and `outside-domain`, and certifies coprimality via $\\gcd(m, b) - 1 = 0$ alongside 12-bit lattice apex `0xFFF`.",
        "- **2-Adic Complement-Transfer $n(z) = -1 - z$ & Bose–Fermi Parity-Syndrome Equivalence (`DIGIT-1`, `DIGIT-2`, `DIGIT-3`)**: Between $x$ and $n(x) = -1 - x$, exactly one is divisible by `2`; writing $(q_2, r_2) = \\mathrm{divmod}(x, 2)$, moving half of the even member yields $T(x) = q_2 + r_2(x + 1)$, deriving $+1 = -(-1)$, multiplier $3 = 2 - (-1)$, and odd-preimage law $3 \\mid (-1 - x)$, while $n_j = 2k_j + \\varepsilon_j$ establishes $\\Pr_{\\mathrm{Bose}}(H n \\equiv s) = \\Pr_{\\mathrm{Fermi}}(H \\varepsilon \\equiv s)$ in $O(2^r n)$ with **zero Fock cutoff error**.",
        "- **Pure Couple Base $4^L = (1 + 3)^L$ & Free Cartesian Product (`DIGIT-4`)**: Pairs `|N(R)| = 0` (`2 x 2 = 4` on `admission_joint_parameters`) with $\\sum_{v \\in \\{0,1\\}^L} (2^L - 3^{\\mathrm{wt}(v)}) = 0$ and net torque $\\sum C(v) = L \\cdot 4^{L-1}$.",
        "- **Quinary Midpoint Offset `5` & CRT Inverse (`DIGIT-5`)**: Anchors $5 \\cdot 10 \\equiv 1 \\pmod 7$ ($50 \\equiv 1 \\pmod 7$, $50 \\equiv 0 \\pmod{10}$) on the 70-cell torus alongside the first non-unit signed balance $|a(4)| = 2 > 1$.",
        "- **Cut–Cycle Hodge Preservation on $K_6$ & Standard Model Higgs–Yukawa `6 -> 8 -> 7 -> 4` Sign Kernel (`DIGIT-6`)**: Decomposes $K_6$ (`15` edges) via $D^*D = 6I - J$ into `5` cut + `10` cycle dimensions, and maps the `6` fields $(Q, u^c, d^c, L, e^c, \\Phi)$ onto `8` Yukawa sign symmetries (`7` nonzero `[7,4,3]` columns) quotiented modulo $-I_2 \\in Z(\\mathrm{SU}(2)_L)$ to `4` physical global symmetries.",
        "- **Length-7 Three-Rulers Witness & Guardian Duad-Defect $\\det(2I_7 + J_7) = 576 = 24^2$ (`DIGIT-7`)**: At $x_0 = 7$ along $(1,1,1,0,1,0,0)$, $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ ($\\mu = 47, \\Delta = 2$) satisfies $73 \\notin \\langle 128, 81 \\rangle \\cup \\langle 81, 47 \\rangle \\cup \\langle 128, 47 \\rangle$, while $\\det(2I_7 + J_7) = 2^6(2 + 7) = 576 = 24^2$ gives exact square normalization over $\\mathbb{Z}[1/2, 1/3]$.",
        "- **Extended Hamming `[8,4,4]` Ternary Coset-Sum Law & `NAX8 = 192 = 16 x 12` Equipartition (`DIGIT-8`)**: Across the `16` cosets of `[8,4,4]` in $\\{0, 1\\}^8$, code coset `(0, 0)` sums $3^{\\mathrm{wt}(v)}$ to `7696` via $K = (-8)^{8/2} = 4096$ ($7696 - 3^8 = 1135 < 4096$), and `NAX8 = 192 = 16 x 12` distributes `12` active syndrome-weight states uniformly per codeword basin.",
        "- **`256 = 136 + 120` 4-Qubit Pauli Symplectic Boson–Fermion Split (`NUM_10`)**: Contragredient symplectic parity $x \\cdot \\alpha \\pmod 2$ on $\\mathbb{F}_2^4 \\times \\mathbb{F}_2^4$ splits `256` Pauli operators into $\\binom{17}{2} = 136$ symmetric two-boson operators ($x \\cdot \\alpha \\equiv 0$) and $\\binom{16}{2} = 120$ skew-Hermitian two-fermion operators ($x \\cdot \\alpha \\equiv 1$), invariant under $(x, \\alpha) \\mapsto (T x, T^{-T}\\alpha)$.",
        "- **Lifted 5-Tuple `999999 = 7 x 142857` Carry Coboundary Inverse & $\\log_2 3$ Convergents (`NUM_11`)**: Pinning $c_0 = (\\mathrm{val}_{10}(u) - \\mathrm{val}_{10}(a)) / 999999$ FIRST inverts the 5-tuple interior coboundary $c_k = 10^k c_0 - \\sum_{j=0}^{k-1} 10^{k-1-j}(u_j - a_j)$ ($1 \\le k \\le 5$) NEXT alongside least primitive-root bases $a(n)$ and exact integer differences $2^p - 3^q$.",
        "",
    ])
    return "\n".join(lines)


def render_iso_four_standard_considerations_block(
    role_id: str,
    sym_disp: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
) -> list[str]:
    """Render clean summaries of the four international standards (`ISO/IEC 40314`,
    `ISO 80000-2`, `ISO/IEC 19775`, `ISO 10303`) for a given role."""
    rid_up = role_id.upper()
    if rid_up.startswith("LAT-"):
        letter = rid_up.split("-")[-1]
        iso40314_role = (
            f"Presentation `<mi>{letter}</mi>` / `<mi>{letter.lower()}</mi>` (Observation 1 case-family `('case-family', 'Latin', '{letter}')`, $|H(p)|=2, U=1$) "
            f"is bound via `<semantics><annotation-xml encoding=\"MathML-Content\">` to Content `<ci>` / `<csymbol definitionURL=\"https://github.com/TheCosmicPattern#{role_id}\">` (Observation 2, $|H(\\Omega)|=1, U=0$), "
            "and guarded against `U+2062 INVISIBLE TIMES` concatenation aliasing inside multi-letter slots (`me, NA, kB, K_cd, GF, Rinfty, Rgas`)."
        )
        iso80000_role = (
            f"Maintains ISO 80000-2 posture and SI-unit separation for `{letter}/{letter.lower()}`: "
            f"**italic** variables (${letter}, {letter.lower()}$) vs. **upright roman** constants/operators/SI-units ($\\mathrm{{{letter}}}, \\mathrm{{{letter.lower()}}}$), "
            f"**bold** tensors ($\\mathbf{{{letter}}}$), and half-open interval $[0, m)$ with $0 \\in \\mathbb{{N}}$."
        )
    elif rid_up.startswith("GR-") or rid_up.startswith("VAR-"):
        fam = role_id.split("-")[-1]
        clean_sym = sym_disp.replace("`", "")
        iso40314_role = (
            f"Presentation `<mi>{clean_sym}</mi>` is bound via `<semantics>` to Content `<csymbol definitionURL=\"https://github.com/TheCosmicPattern#{role_id}\">` "
            f"across `{primary_scene_ref}`, preventing visual homograph collapse between variant glyphs (`VAR-*`) and parent Greek letters (`{fam}`)."
        )
        iso80000_role = (
            f"Maintains ISO 80000-2 upright roman fixed Greek constants/operators/units ($\\mathrm{{\\pi}}, \\mathrm{{\\Delta}}, \\mathrm{{\\Pi}}, \\mathrm{{\\Sigma}}, \\mathrm{{\\Omega}}, \\mathrm{{\\mu}}$) "
            f"vs. *italic* Greek variables and functions ($\\pi(x), \\Delta(f; x, d), \\mu(n), \\varphi(n), \\omega(n), \\Omega(n)$) for `{fam}`."
        )
    elif rid_up.startswith("NUM-"):
        clean_sym = sym_disp.replace("`", "")
        iso40314_role = (
            f"Separates Presentation `<mn>{clean_sym}</mn>` (unstated radix $B$) from Content `<cn type=\"integer\" base=\"B\">` "
            "and exact rational `<cn type=\"rational\">` across all 165 entries of `numeral_character_rows()`, separating `{3, 6, 9}` gap segments cleanly."
        )
        iso80000_role = (
            "Maintains ISO 80000-2 upright roman numeral posture (`mathvariant=\"normal\"`), Clause 6 convention $0 \\in \\mathbb{N} = \\{0, 1, 2, \\dots\\}$ ($a(n) = n$, $n \\ge 0$) vs. $\\mathbb{N}^* = \\{1, 2, \\dots\\}$ ($a(n) = n$, $n \\ge 1$), and half-open representative interval $[0, m)$."
        )
    else:
        iso40314_role = (
            f"Separates Presentation markup (`<mo>`, `<mrow>`, `<msub>`, `<msup>`, `<mfrac>`, `<mfenced>`) for `{role_id}` ({sym_disp}) "
            f"from Content AST `<apply><csymbol definitionURL=\"https://github.com/TheCosmicPattern#{role_id}\">...</apply>` via `<semantics>`, "
            "resolving invisible operators (`U+2061`..`U+2064`)."
        )
        iso80000_role = (
            f"Maintains ISO 80000-2 typographic separation for `{role_id}`: upright roman operators/constants/SI-units "
            "vs. *italic* running variables, **bold** tensors, and $[0, m)$ with $0 \\in \\mathbb{N}$."
        )

    return [
        "- **Four International Standards Binding Summary**:",
        f"  - **[`ISO/IEC 40314 (MathML)`](dossier://CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md)**: {iso40314_role}",
        f"  - **[`ISO 80000-2 (Typography & SI)`](dossier://CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md)**: {iso80000_role}",
        f"  - **[`ISO/IEC 19775 (X3D Scene)`](dossier://CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md)**: On `{primary_scene_ref}` (`|K| = {primary_sc['carrier_size']}`), `<SpotLight>` partitions **Umbra** $|H(\\Omega)| = {primary_sc['sample_H_joint']}$, **Penumbra (Unresolved Aliases)** $U = {primary_sc['sample_U_primary']}$, and **Shadow (Excluded)** $E = {primary_sc['sample_not_H_primary']}$ ($U + E = {primary_sc['sample_M']} = M(x)$, $\\Delta E = -\\Delta U$).",
        f"  - **[`ISO 10303 (STEP B-Rep)`](dossier://CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md)**: Separates geometry from topology ($\\partial \\circ \\partial = 0$), EXPRESS invariant constraints, and `[ A | B | C ]` datum anchoring (non-empty fiber, $U = 0$, gauge pin) on $M_0 + \\ker(E)$.",
    ]


# ============================================================================
# PRCT (`Projected / Residual / Cocycle / Tomography`) ENGINE & RENDERER
# ============================================================================

_PRCT_CODEWORDS7: tuple[int, ...] = (
    0x00, 0x07, 0x19, 0x1E, 0x2A, 0x2D, 0x33, 0x34,
    0x4B, 0x4C, 0x52, 0x55, 0x61, 0x66, 0x78, 0x7F,
)
_PRCT_KERNEL5: tuple[int, ...] = (0, 7, 25, 30)
_PRCT_LOW_SECTION5: tuple[int, ...] = (0, 1, 2, 3, 8, 9, 10, 11)
_PRCT_WITNESS_SIGS: tuple[tuple[str, int, str], ...] = (
    ("w1_covariance", 1, "cov(s,s)=1 alongside cov(2s,s)=2 (cross-covariance term)"),
    ("w2_nonlinear_collision", 0, "x^2 at [-1,1] collides onto 1 while 2x+1 separates [-1,3]"),
    ("w3_transport_defect", 2, "Np=4 != k+T(N)=2; mixed bilinear defect 2LN=2"),
    ("w4_injective_hidden_kernel", 1, "3D->2D a->(a,0) has adjoint depth kernel span((0,0,1))"),
    ("w5_cycle_metric_infeasibility", 10, "cycle closure d_ij+d_jk+d_ki=0 holds with impossible metric edge 11>1"),
    ("w6_proof_route_disjunction", 3, "(P or Q0)->R has 3 valid route rows; simultaneous readings intersect"),
)
_PRCT_JECTIVE_LADDER: tuple[tuple[str, str, str, str], ...] = (
    ("1:WHO (Cardinal)", "Subjective", "Objective (2:WHAT)", "Origin / actor projection paired with invariant object target"),
    ("2:WHAT (Ordinal)", "Objective", "Subjective (1:WHO)", "Attained object / invariant paired with actor source"),
    ("3:WHEN (Nominal)", "Surjective", "Injective (4:WHERE)", "Onto quotient projection paired with section embedding"),
    ("4:WHERE (Natural)", "Injective", "Surjective (3:WHEN)", "One-to-one section / locus embedding paired with quotient"),
    ("5:WHY (Rational)", "Interjective", "Projective (6:HOW)", "Mutual cross-ratio / reason paired with forward method"),
    ("6:HOW (Integral)", "Projective", "Interjective (5:WHY)", "Idempotent projector P^2=P paired with mutual cross-reading"),
    ("7:WHICH (Fractional)", "Bijective", "Trajective (7b:WAY)", "Invertible core chart paired with across-stratum transport"),
    ("8:WITH (Decimal)", "Trajective", "Bijective (7:WHICH)", "Radix/carry transport paired with invertible chart"),
    ("9:Complement (Exponential)", "Contrajective", "Penumbral ([142857])", "Complementary exclusion D\\S paired with unresolved alias shell"),
    ("10:Alternatives (Factorial)", "Multijunctive", "Continuation ([999999])", "All-neighbor 7!=5040 multiplex paired with open continuation"),
)


def _prct_syndrome7(v7: int) -> int:
    s = 0
    for bit in range(7):
        if (v7 >> bit) & 1:
            s ^= (bit + 1)
    return s


def _prct_nearest_cw7(v7: int) -> tuple[int, int, int, int]:
    syn = _prct_syndrome7(v7 & 0x7F)
    lead = (1 << (syn - 1)) if syn else 0
    cw = (v7 & 0x7F) ^ lead
    idx = _PRCT_CODEWORDS7.index(cw)
    return cw, syn, lead, idx


def _prct_split_byte_aperture(x: int) -> tuple[int, int, int]:
    b = x & 0xFF
    bank = (b >> 5) & 0x07
    c = b & 31
    s = _prct_syndrome7(c)
    rem = c ^ _PRCT_LOW_SECTION5[s]
    k_i = _PRCT_KERNEL5.index(rem)
    return bank, s, k_i


def _prct_rm33_split(z8: int) -> tuple[int, int, int]:
    b = [(z8 >> i) & 1 for i in range(8)]
    for step in (1, 2, 4):
        for i in range(8):
            if i & step:
                b[i] ^= b[i ^ step]
    affine_mask = 0
    nonlin_mask = 0
    deg3 = b[7]
    for mask in range(8):
        if b[mask]:
            if _popcount(mask) <= 1:
                affine_mask |= (1 << mask)
            else:
                nonlin_mask |= (1 << mask)
    return affine_mask, nonlin_mask, deg3


def compute_dossier_prct_profile(
    role_id: str,
    sym_disp: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
) -> dict[str, Any]:
    """Compute the unified PRCT profile (`scene_prct_relation`)."""
    ch0 = sym_disp[1] if len(sym_disp) > 1 and sym_disp[0] == "`" else sym_disp[0]
    cp = ord(ch0)
    z_push = cp & 0x7F
    z_pop = 0x80 | (0x7F ^ z_push)

    # Klein-Four shifted-bound surface (128, 128, 128)
    v_nt = z_push ^ 0x80
    c_not = z_push ^ 0xFF
    r_low7 = z_push ^ 0x7F
    n_twos = (-z_push) & 0xFF
    r_test = z_push & 0x7F
    q_sum = ((z_push - r_test) // 128) + ((c_not - (127 - r_test)) // 128)
    assert q_sum == 1

    cw_s, syn_s, lead_s, basin_s = _prct_nearest_cw7(z_push)
    cw_d, syn_d, lead_d, basin_d = _prct_nearest_cw7(z_pop & 0x7F)
    addr8_push = (0 << 7) | (basin_s << 3) | syn_s
    addr8_pop = (1 << 7) | (basin_d << 3) | syn_d

    # (S, D, R) Push/Pop Cocycle
    delta_low7 = (z_push ^ (z_pop & 0x7F)) & 0x7F
    cw_r, syn_r, lead_r, _ = _prct_nearest_cw7(delta_low7)
    delta_g = cw_s ^ cw_d ^ cw_r
    kappa_section = lead_s ^ lead_d ^ lead_r

    # RM(3,3) Zhegalkin split on z_pop and byte aperture on z_push
    aff_mask, nonlin_mask, deg3 = _prct_rm33_split(z_pop)
    bank, route_s, kernel_i = _prct_split_byte_aperture(z_push)
    jek_idx = (cp + len(role_id)) % 10
    jek_level, jek_mode, jek_partner, jek_desc = _PRCT_JECTIVE_LADDER[jek_idx]

    # Scene signature fiber counts
    sig_eq = primary_sc.get("prct_sig_empty", primary_sc["sample_H_joint"])
    sig_fonly = primary_sc.get("prct_sig_further_only", primary_sc["sample_U_primary"])
    sig_ponly = primary_sc.get("prct_sig_primary_only", 0)
    sig_both = primary_sc.get(
        "prct_sig_both",
        max(0, primary_sc["sample_not_H_primary"] - sig_ponly),
    )
    sig_nonclosed = primary_sc.get("prct_sig_xor_nonclosed_count", 0)
    att_sigs = primary_sc.get("prct_attained_signatures", ["", "(1)", "(0)", "(0, 1)"])

    return {
        "cp": cp,
        "z_push": z_push,
        "z_pop": z_pop,
        "v_nt": v_nt,
        "c_not": c_not,
        "r_low7": r_low7,
        "n_twos": n_twos,
        "q_sum": q_sum,
        "cw_s": cw_s,
        "syn_s": syn_s,
        "lead_s": lead_s,
        "basin_s": basin_s,
        "cw_d": cw_d,
        "syn_d": syn_d,
        "lead_d": lead_d,
        "basin_d": basin_d,
        "addr8_push": addr8_push,
        "addr8_pop": addr8_pop,
        "delta_low7": delta_low7,
        "delta_g": delta_g,
        "kappa_section": kappa_section,
        "aff_mask": aff_mask,
        "nonlin_mask": nonlin_mask,
        "deg3": deg3,
        "bank": bank,
        "route_s": route_s,
        "kernel_i": kernel_i,
        "kernel_val": _PRCT_KERNEL5[kernel_i],
        "jek_level": jek_level,
        "jek_mode": jek_mode,
        "jek_partner": jek_partner,
        "jek_desc": jek_desc,
        "sig_eq": sig_eq,
        "sig_fonly": sig_fonly,
        "sig_ponly": sig_ponly,
        "sig_both": sig_both,
        "sig_nonclosed": sig_nonclosed,
        "att_sigs": att_sigs,
    }


def render_prct_tomography_block(
    role_id: str,
    sym_disp: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
) -> list[str]:
    """Render a clean projection, residual, and cocycle tomography summary for a role."""
    p = compute_dossier_prct_profile(role_id, sym_disp, primary_scene_ref, primary_sc)
    w_proj = ", ".join(
        f"`{wname}={sig} -> 0x{p['z_push'] ^ sig:02X}`"
        for wname, sig, _ in _PRCT_WITNESS_SIGS
    )
    return [
        "- **Projection, Residual & Cocycle Tomography ([`PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md))**:",
        f"  1. **Disagreement Signatures & Fiber Partition**: On `{primary_scene_ref}` (`|K| = {primary_sc['carrier_size']}`) at `{primary_sc['sample_anchor']}`, each state $y \\in K$ carries disagreement signature $\\Sigma(x; y) = \\{{j \\in \\{{0, 1\\}} : q_j(y) \\ne q_j(x)\\}}$ (`attained = {', '.join(str(s) for s in p['att_sigs'])}`, `xor_nonclosed = {p['sig_nonclosed']}`): $\\Sigma = \\varnothing$ (**Jointly Indistinguishable Core** $|H(\\Omega)| = {p['sig_eq']}$), $\\Sigma = \\{{1\\}}$ (**Unresolved-Alias Shell** $U = {p['sig_fonly']}$), $\\Sigma = \\{{0\\}}$ (`{p['sig_ponly']}`), and $\\Sigma = \\{{0, 1\\}}$ (`{p['sig_both']}`), where ${p['sig_ponly']} + {p['sig_both']} = {primary_sc['sample_not_H_primary']} = E$.",
        f"  2. **Klein-Four Byte Sheet & Push/Pop Cocycle**: For `z_push = 0x{p['z_push']:02X}` (`{p['z_push']}`) and `z_pop = 0x{p['z_pop']:02X}` (`{p['z_pop']}`), `(high_flip=0x{p['v_nt']:02X}, byte_comp=0x{p['c_not']:02X}, low7_comp=0x{p['r_low7']:02X}, twos_comp=0x{p['n_twos']:02X})` satisfies $Q(128; z, r) + Q(128; C(z), 127 - r) = {p['q_sum']}$; `split_byte(0x{p['z_push']:02X})` gives `(bank={p['bank']}, route={p['route_s']}, kernel_idx={p['kernel_i']} -> {p['kernel_val']})`; `addr8_push = 0x{p['addr8_push']:02X}` and `addr8_pop = 0x{p['addr8_pop']:02X}` yield `delta_low7 = 0x{p['delta_low7']:02X}`, `delta_g = 0x{p['delta_g']:02X}`, `kappa_section = 0x{p['kappa_section']:02X}`, and `rm33_anf` `(affine=0x{p['aff_mask']:02X}, nonlin=0x{p['nonlin_mask']:02X}, deg3={p['deg3']})`.",
        f"  3. **Domain Witnesses `w1..w6 = (1, 0, 2, 1, 10, 3)` Across Standards** ({w_proj}): `MathML` `<semantics>` separates $\\Sigma = \\{{1\\}}$ from $\\Sigma = \\{{0\\}}$ (`w6=3`); `ISO 80000-2` preserves scale and sign (`w1=1, w2=0`); `X3D` `<SpotLight>` maps `(Umbra={p['sig_eq']}, Penumbra={p['sig_fonly']}, Shadow={primary_sc['sample_not_H_primary']})` (`w3=2, w4=1`); and `STEP` edge loops close $\\delta(i,j)+\\delta(j,k)+\\delta(k,i)=0$ while needing `[ A | B | C ]` datum pins (`w5=10`).",
    ]


_M_SET_29_WORDS: tuple[str, ...] = (
    "mod", "mode", "module", "modular", "modulus", "moduli", "modulo",
    "modify", "modulation", "modulate", "moderator", "moderate", "modernize",
    "model", "mold", "molding", "molded", "modality", "modal", "modest", "modicum", "modish",
    "kmod", "fmod", "dmod", "divmod", "modp", "mod2", "bimodal",
)

_OPERATOR_16_NOTS_844: tuple[tuple[str, str, str, str], ...] = (
    ("0000 (`0x00`, wt `0`)", "1.2 Create Independent Meaning", "Ground Zero: do not initiate independent information", "5. Operator Mask (`0000` Ground Zero)"),
    ("0001 (`0x17`, wt `4`)", "3.2 Alter Spatial Notation Rules", "Do not hold physical space (juxtaposition forces multiplication)", "1. Adjacency (`3x`, `U+2062` Invisible Times)"),
    ("0010 (`0x2B`, wt `4`)", "2.4 Imply Causation", "Do not command the implied connection (invisible product)", "1. Adjacency (`3x`, `U+2062` Invisible Times)"),
    ("0011 (`0x3C`, wt `4`)", "3.1 Keep Distinct Operand Types", "Do not conflate types (keeps distinct identity of `3` and `x`)", "1. Adjacency (`3x`, `U+2062` Invisible Times)"),
    ("0100 (`0x4D`, wt `4`)", "1.1 Define the Domain", "Do not cross the horizontal bar (numerator above, denominator below)", "2. Horizontal Vinculum ($\\frac{\\text{Num}}{\\text{Den}}$)"),
    ("0101 (`0x5A`, wt `4`)", "1.4 Resolve Division by Zero", "Do not erase the $x/0$ boundary singularity", "2. Horizontal Vinculum ($\\frac{\\text{Num}}{\\text{Den}}$)"),
    ("0110 (`0x66`, wt `4`)", "4.1 Bridge Continuous & Discrete Gaps", "Do not fix absolute scale (radius $R$ vs. curvature $\\kappa = 1/R$)", "2. Horizontal Bar ($\\kappa = 1/R$ Curvature/Radius Dual)"),
    ("0111 (`0x71`, wt `4`)", "4.2 Produce Uniform Continuity Automatically", "Do not store path history inside a static fraction", "2. Horizontal Vinculum ($\\frac{\\text{Num}}{\\text{Den}}$)"),
    ("1000 (`0x8E`, wt `4`)", "1.3 Generate Axioms", "Do not alter base level (places scale/exponent in Superscript)", "3. Superscript ($x^1$)"),
    ("1001 (`0x99`, wt `4`)", "4.3 Compute Non-Computable Functions", "Do not materialize infinite continuation (packs index above)", "3. Superscript ($x^1$)"),
    ("1010 (`0xA5`, wt `4`)", "3.3 Displace Structural Hierarchy (PEMDAS)", "Do not bypass operator precedence (evaluates exponent before base)", "3. Superscript ($x^1$)"),
    ("1011 (`0xB2`, wt `4`)", "2.2 Prove Their Own Consistency", "Do not stand alone without base context", "3. Superscript ($x^1$)"),
    ("1100 (`0xC3`, wt `4`)", "2.1 Assign Context or Semantics", "Do not alter base identity (places occurrence/state tag in Subscript `_`)", "4. Subscript ($x_1$ / `_`)"),
    ("1101 (`0xD4`, wt `4`)", "4.5 Guarantee Exact Real-World Precision", "Do not alter precision (isolates discrete step index below)", "4. Subscript ($x_1$ / `_`)"),
    ("1110 (`0xE8`, wt `4`)", "2.3 Decide Truth Values", "Do not assign truth value (uses subscript strictly as address coordinate)", "4. Subscript ($x_1$ / `_`)"),
    ("1111 (`0xFF`, wt `8`)", "4.4 Annihilate Information Arbitrarily", "Do not destroy information at the ceiling (folds to next continuation stratum)", "5. Operator Mask (`1111` Continuation Boundary)"),
)

_CYCLIC_142857_PHASES: tuple[str, ...] = (
    "1/7 = 0.142857... (digit 1, 10^1 mod 7 = 3)",
    "2/7 = 0.285714... (digit 4, 10^2 mod 7 = 2)",
    "3/7 = 0.428571... (digit 2, 10^3 mod 7 = 6)",
    "4/7 = 0.571428... (digit 8, 10^4 mod 7 = 4)",
    "5/7 = 0.714285... (digit 5, 10^5 mod 7 = 5)",
    "6/7 = 0.857142... (digit 7, 10^6 mod 7 = 1)",
    "7/7 = 0.999999... (142857 * 7 = 999999)",
)

_EXPLICIT_ROLE_SEAT_844: dict[str, int] = {
    "FOUNDATIONAL-UNDERSCORE": 12,
    "OP-UNDERSCORE-SCRIPT": 12,
    "FOUNDATIONAL-PRESENTATION": 13,
    "FOUNDATIONAL-OFFSET": 7,
    "FOUNDATIONAL-ORDER": 10,
    "FOUNDATIONAL-R": 6,
    "FOUNDATIONAL-RESIDUAL": 4,
    "FOUNDATIONAL-MOD": 0,
    "FOUNDATIONAL-Q": 8,
    "PRES-01-RELATIONAL-HOLD": 1,
    "PRES-02-SINGLE-EXPERIENCE-TOTAL-IMMERSION": 5,
    "PRES-03-SELF-SIMILARITY-NO-EXTERNAL-METRIC": 8,
    "PRES-04-CONTEXT-alongside-CONTENT-SEATS-AND-OCCUPANCY": 12,
    "PRES-05-ATTAINED-AND-UNATTAINED-HORIZON": 15,
    "PRES-06-SYMMETRY-AS-BALANCE-WITHOUT-IDENTICALITY": 6,
    "PRES-07-CLOSURE-AND-EXAPTATION-AT-REST": 14,
    "PRES-08-INSTANTIATION-NOT-VACUOUS": 1,
    "PRES-09-DISTINCTION-NOT-COLLAPSED": 12,
    "PRES-10-PRESENCE-NOT-ABSENT": 4,
    "PRES-11-PRESENTATION-NOT-HIDDEN": 5,
    "PRES-12-CAUSATION-NOT-UNGROUNDED": 8,
    "PRES-13-MEDIATION-NOT-UNLINKED": 3,
    "PRES-14-OPTION-NOT-RIGID": 10,
    "PRES-15-RELATION-NOT-ISOLATED": 6,
    "PRES-16-EXCLUSION-NOT-CONFLATED": 9,
    "PRES-17-ALTERNATIVE-NOT-MONOPOLIZED": 14,
    "PRES-18-CONTINUATION-NOT-TERMINATED": 15,
    "PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO": 2,
    "NUM-0": 0,
    "NUM-1": 1,
    "NUM-2": 2,
    "NUM-3": 3,
    "NUM-4": 4,
    "NUM-5": 5,
    "NUM-6": 6,
    "NUM-7": 7,
    "NUM-8": 8,
    "NUM-9": 9,
    "NUM-HEX-BRIDGE": 10,
    "NUM-REPTEND-RADIX": 11,
}

_GREEK_ROLE_ORDER_844: tuple[str, ...] = (
    "GR-Alpha", "GR-Beta", "GR-Gamma", "GR-Delta", "GR-Epsilon", "GR-Zeta",
    "GR-Eta", "GR-Theta", "GR-Iota", "GR-Kappa", "GR-Lambda", "GR-Mu",
    "GR-Nu", "GR-Xi", "GR-Omicron", "GR-Pi", "GR-Rho", "GR-Sigma",
    "GR-Tau", "GR-Upsilon", "GR-Phi", "GR-Chi", "GR-Psi", "GR-Omega",
)


def _resolve_role_844_seat_idx(role_id: str, cp: int) -> int:
    """Deterministically assign each role to its canonical `[8,4,4]` Seat `0..15`,
    guaranteeing exact structural alignment for Underscore (`#12`), Presentation (`#13`),
    `PRES-01..PRES-19`, `NUM-0..NUM-REPTEND-RADIX`, and full 16-seat (even + odd) coverage
    across `LAT-A..LAT-Z`, `GR-Alpha..GR-Omega`, `OPERATORS/`, and `CONCEPTS/`.
    """
    if role_id in _EXPLICIT_ROLE_SEAT_844:
        return _EXPLICIT_ROLE_SEAT_844[role_id]
    if role_id.startswith("DIGIT-") and len(role_id) == 7 and role_id[-1].isdigit():
        return int(role_id[-1])
    if role_id.startswith("LAT-") and len(role_id) == 5 and "A" <= role_id[-1] <= "Z":
        return (ord(role_id[-1]) - ord("A")) % 16
    if role_id in _GREEK_ROLE_ORDER_844:
        return _GREEK_ROLE_ORDER_844.index(role_id) % 16
    return (cp + sum((i + 1) * ord(c) for i, c in enumerate(role_id))) % 16


_ASCII_CTRL_NAMES: dict[int, str] = {
    0x00: "NUL", 0x01: "SOH", 0x02: "STX", 0x03: "ETX",
    0x04: "EOT", 0x05: "ENQ", 0x06: "ACK", 0x07: "BEL",
    0x08: "BS",  0x09: "HT",  0x0A: "LF",  0x0B: "VT",
    0x0C: "FF",  0x0D: "CR",  0x0E: "SO",  0x0F: "SI",
    0x10: "DLE", 0x11: "DC1", 0x12: "DC2", 0x13: "DC3",
    0x14: "DC4", 0x15: "NAK", 0x16: "SYN", 0x17: "ETB",
    0x18: "CAN", 0x19: "EM",  0x1A: "SUB", 0x1B: "ESC",
    0x1C: "FS",  0x1D: "GS",  0x1E: "RS",  0x1F: "US",
    0x7F: "DEL",
}


def format_inv7_display(inv7: int) -> str:
    """Format a 7-bit bitwise complement codepoint cleanly without double-quoting hex strings."""
    if 32 <= inv7 < 127:
        return f"'{chr(inv7)}'"
    ctrl = _ASCII_CTRL_NAMES.get(inv7, "CTRL")
    return f"0x{inv7:02X} ({ctrl})"


_IMP_ENGINE_MOD_CACHE = None
_CU_MOD_CACHE = None
_ROLE_4096_PROFILES_CACHE: dict[str, dict[str, Any]] | None = None


def _get_imp_engine_mod():
    global _IMP_ENGINE_MOD_CACHE
    if _IMP_ENGINE_MOD_CACHE is None:
        import importlib.machinery
        import importlib.util
        import sys
        p = Path(__file__).resolve().parent / "implicative_math_engine.py"
        loader = importlib.machinery.SourceFileLoader("implicative_math_engine", str(p))
        spec = importlib.util.spec_from_loader("implicative_math_engine", loader)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["implicative_math_engine"] = mod
        spec.loader.exec_module(mod)
        _IMP_ENGINE_MOD_CACHE = mod
    return _IMP_ENGINE_MOD_CACHE


def _get_cu_mod():
    global _CU_MOD_CACHE
    if _CU_MOD_CACHE is None:
        import importlib.machinery
        import importlib.util
        import sys
        p = Path(__file__).resolve().parent / "completion_of_understanding.py"
        loader = importlib.machinery.SourceFileLoader("completion_of_understanding", str(p))
        spec = importlib.util.spec_from_loader("completion_of_understanding", loader)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["completion_of_understanding"] = mod
        spec.loader.exec_module(mod)
        _CU_MOD_CACHE = mod
    return _CU_MOD_CACHE


def get_role_4096_info(role_id: str) -> dict[str, Any] | None:
    global _ROLE_4096_PROFILES_CACHE
    if _ROLE_4096_PROFILES_CACHE is None:
        imp_mod = _get_imp_engine_mod()
        cu_mod = _get_cu_mod()
        atlas = imp_mod.build_complete_implicative_atlas()
        lat = cu_mod.compute_4096_dossier_implication_lattice(atlas["roles"])
        _ROLE_4096_PROFILES_CACHE = lat["role_profiles"]
    return _ROLE_4096_PROFILES_CACHE.get(role_id)


def render_dossier_entryway_cu1_cu2(
    role_id: str,
    sym_disp: str,
    op_name: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
    ax_mod: Any,
    low7: Any = None,
) -> list[str]:
    cu_mod = _get_cu_mod()
    return cu_mod.render_reader_entryway_and_microtable(
        role_id=role_id,
        sym_disp=sym_disp,
        op_name=op_name,
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
        ax_mod=ax_mod,
        role_4096_info=get_role_4096_info(role_id),
        low7=low7,
    )


def render_dossier_8way_negative_cu3(
    role_id: str,
    primary_sc: dict[str, Any],
    low7: int,
    inv7: int,
    inv7_fmt: str,
) -> str:
    return _get_cu_mod().render_distinct_boundary_cases_table(
        role_id=role_id,
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_fmt,
        role_4096_info=get_role_4096_info(role_id),
    )


def render_dossier_self_check_cu4(
    role_id: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
    low7: int,
    inv7: int,
    inv7_fmt: str,
) -> list[str]:
    return _get_cu_mod().render_60_second_self_check(
        role_id=role_id,
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_fmt,
    )


def write_relativized_md(out_path: Path, md_text: str, dossiers_root: Path) -> None:
    clean_md = _get_cu_mod().relativize_dossier_markdown(md_text, out_path, dossiers_root)
    out_path.write_text(clean_md, encoding="utf-8")


def render_presub_and_at_rest_v10_block(
    role_id: str,
    sym_disp: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
) -> list[str]:
    """Render a clean summary of offset cancellation, delta-cancellation, and `[8,4,4]` seat alignment."""
    ch0 = sym_disp[1] if len(sym_disp) > 1 and sym_disp[0] == "`" else sym_disp[0]
    cp = ord(ch0)
    m_mod = 7
    u_step = (cp & 0x7F) % 19 + 1
    v_step = ((0x7F ^ (cp & 0x7F)) % 19) + 1
    gamma_vals = []
    for h in range(1, m_mod + 1):
        ku = (u_step + h - 1) // m_mod
        kv = (v_step + h - 1) // m_mod
        kuv = (u_step + v_step + h - 1) // m_mod
        sig_u_h = ((u_step + h - 1) % m_mod) + 1
        kv_sig = (v_step + sig_u_h - 1) // m_mod
        g_lhs = ku + kv - kuv
        g_rhs = kv - kv_sig
        assert g_lhs == g_rhs
        gamma_vals.append(g_lhs)
    assert sum(gamma_vals) == 0

    mword_idx = (cp + len(role_id)) % len(_M_SET_29_WORDS)
    mword = _M_SET_29_WORDS[mword_idx]
    u_nt = primary_sc["sample_U_primary"]
    h_joint = primary_sc["sample_H_joint"]
    if u_nt == 0 and h_joint == 1:
        res_place = "single-state resolution"
    elif u_nt > 0:
        res_place = "resolved by Observation 2"
    else:
        res_place = "symmetry fiber"

    not_idx = _resolve_role_844_seat_idx(role_id, cp)
    not_cw, not_cat, not_mold, not_disp = _OPERATOR_16_NOTS_844[not_idx]
    cyc_phase = _CYCLIC_142857_PHASES[(cp + not_idx) % 7]

    return [
        "- **Offset Cancellation, Pair Reconstruction & `[8,4,4]` Seat Summary**:",
        f"  1. **Offset Invariance & Precedence ([`OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md), [`ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md))**: Step-reversal involution $\\tau(x, d) = (x+d, -d)$ cancels directional disparity ($\\Delta + (-\\Delta) = 0$) with symmetric co-incidence $I - I^T = 0$.",
        f"  2. **Delta-Cancellation & Pair Reconstruction ([`H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md))**: At $(m={m_mod}, u={u_step}, v={v_step})$, $\\Gamma(7; {u_step}, {v_step}, h) = {tuple(gamma_vals)}$ ($\\sum_{{h=1}}^7 \\Gamma = 0$); status `{res_place}`, modular root `{mword}` (`#{mword_idx+1}/29`), and $H^T = Q K = S D K$ ($Q(n,k)=\\lfloor n/k\\rfloor$, $D(n,k)=[k \\mid n]$).",
        f"  3. **`[8,4,4]` Codeword Slot `#{not_idx}` (`{not_cw}`)**: Constraint *{not_cat}*; rule *{not_mold}*; displacement **{not_disp}** along `{cyc_phase}`.",
    ]


def render_start_here_duel3_section(
    role_id: str,
    sym_disp: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
) -> list[str]:
    """Render a clean technical summary of availability tags, annihilators, standards, and cocycles."""
    p_det_f = primary_sc.get("primary_determines_further", primary_sc.get("pr_target_const_further", False))
    f_det_p = primary_sc.get("further_determines_primary", primary_sc.get("pr_target_const_primary", False))
    iso_lines = render_iso_four_standard_considerations_block(
        role_id=role_id,
        sym_disp=sym_disp,
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
    )
    prct_lines = render_prct_tomography_block(
        role_id=role_id,
        sym_disp=sym_disp,
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
    )
    v10_lines = render_presub_and_at_rest_v10_block(
        role_id=role_id,
        sym_disp=sym_disp,
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
    )
    return [
        "- **Verification Summary (Determination & Joint Pairs)**:",
        f"  On `{primary_scene_ref}` (`|K| = {primary_sc['carrier_size']}`), directional determination holds as `Obs 1 => Obs 2 = {p_det_f}` and `Obs 2 => Obs 1 = {f_det_p}` (`|H(p)| in [{primary_sc['primary_horizon_min_max'][0]}, {primary_sc['primary_horizon_min_max'][1]}]`, `|H(Omega)| in [{primary_sc['joint_horizon_min_max'][0]}, {primary_sc['joint_horizon_min_max'][1]}]`, impossible joint pairs `|N(R)| = {primary_sc.get('shared_not_maybes_count', 0)}`).",
        "",
        "<details>",
        "<summary><strong>Technical Details: Availability Tags, Bit-Registers & Standards (Click to Expand)</strong></summary>",
        "",
        "- **Explicit Availability Pairs & Linear Annihilator (`exact_evaluation`)**:",
        f"  - **Availability Tagging ($O_j(x), F(J; c)$)**: Observation $j \\in J$ records `(0, unavailable)` when $x \\notin D_j$ and `(1, O_j(x))` when $x \\in D_j$, partitioning $K$ into attained classes $F(J; c)$ (`states = {primary_sc.get('pr_native_count', primary_sc['carrier_size'])}`, `|N(R)| = {primary_sc.get('shared_not_maybes_count', 0)}`).",
        "  - **Law-Derived Linear Annihilator ($C \\cdot E = 0$)**: Gaussian elimination yields $C$ with $C \\cdot E = 0$, $\\ker(C) = \\mathrm{im}(E)$, compatibility $b \\in \\mathrm{im}(E) \\iff C \\cdot b = 0$, and affine fiber $M_0 + \\ker(E)$.",
        *iso_lines,
        *prct_lines,
        *v10_lines,
        "",
        "</details>",
    ]


def render_5_lead_isnt_not_maybes_block(
    role_id: str,
    sym_disp: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
    all_scene_refs: tuple[str, ...],
    scene_cache: dict[str, dict[str, Any]],
    greek_ops: tuple[str, ...],
    greek_op_cache: dict[str, dict[str, Any]],
    low7: int,
    inv7: int,
    inv7_ch: str,
    sibling_handoff: str,
    counterpart_str: str,
    not_oeis_str: str,
) -> list[str]:
    """Render a clean five-step analysis of exclusions, impossible joint pairs, and multi-domain joins."""
    ip_cnt = primary_sc.get("distinct_primary_count", 0)
    if_cnt = primary_sc.get("distinct_further_count", 0)
    u_prod = primary_sc.get("used_product_size", 0)
    a_cnt = primary_sc.get("attained_joint_count", primary_sc.get("pr_native_count", primary_sc["carrier_size"]))
    n_cnt = primary_sc.get("shared_not_maybes_count", 0)
    witnesses = primary_sc.get("not_maybe_witnesses", [])
    if n_cnt == 0:
        witness_str = (
            "the two observations realize the full Cartesian product ($N(R) = \\emptyset$) on this domain, "
            "so joint exclusions arise only when joined with sibling domains"
        )
    elif witnesses:
        witness_str = (
            f"concrete impossible joint pairs touching `{primary_sc['sample_anchor']}` include `{', '.join(witnesses)}`"
        )
    else:
        witness_str = (
            f"impossible joint pairs $(y_1, y_2) \\in (I_1 \\times I_2) \\setminus A(R)$ (`|N(R)| = {n_cnt} > 0`) rule out non-co-occurring marginal values across `{primary_scene_ref}`"
        )
    p_det_f = primary_sc.get("primary_determines_further", False)
    f_det_p = primary_sc.get("further_determines_primary", False)
    b_anchor = primary_sc.get("boundary_anchor", primary_sc["sample_anchor"])
    b_u = primary_sc.get("boundary_U_primary", primary_sc["sample_U_primary"])
    inv7_fmt = format_inv7_display(inv7)

    unique_scene_refs = list(dict.fromkeys(all_scene_refs))
    unique_greek_ops = list(dict.fromkeys(greek_ops))
    neighbor_parts = []
    total_impossible_pairs = 0
    for sref in unique_scene_refs:
        sm = scene_cache.get(sref, primary_sc)
        snm = sm.get("shared_not_maybes_count", 0)
        total_impossible_pairs += snm
        neighbor_parts.append(
            f"`{sref}` ($|K|={sm['carrier_size']}, |U(R)|={sm.get('used_product_size', 0)}, |A(R)|={sm.get('attained_joint_count', sm['carrier_size'])}, |N(R)|={snm}$)"
        )
    for gop in unique_greek_ops:
        if gop in greek_op_cache:
            gm = greek_op_cache[gop]
            gnm = gm.get("shared_not_maybes_count", 0)
            total_impossible_pairs += gnm
            neighbor_parts.append(
                f"`greek_operation_rows('{gop}')` ($|K(\\mathrm{{op}})|={gm['carrier_size']}, |U(R)|={gm.get('used_product_size', 0)}, |A(R)|={gm.get('attained_joint_count', gm['carrier_size'])}, |N(R)|={gnm}$)"
            )
    neighbor_summary = "; ".join(neighbor_parts)

    s_anchor = primary_sc["sample_anchor"]
    if s_anchor == b_anchor:
        anchor_note = f"anchoring at `{s_anchor}` (`U = {primary_sc['sample_U_primary']}`) directly realizes the domain's maximum-ambiguity witness"
    else:
        anchor_note = f"anchoring at `{s_anchor}` (`U = {primary_sc['sample_U_primary']}`) rather than generic boundary row `{b_anchor}` (`U = {b_u}`) pins the role's specific witness"
    reg_label, reg_desc = _get_cu_mod().ImplicationRegimeLabel(bool(p_det_f), bool(f_det_p))

    return [
        "- **Key Structural Takeaway & Implication Summary**:",
        f"  - *Role-Specific Anchor*: {anchor_note}. *Exclusions & Impossible Pairs*: $E = {primary_sc['sample_not_H_primary']}$ excluded states alongside $|N(R)| = {n_cnt}$ impossible joint pairs. *Implication Regime*: **{reg_label}** — {reg_desc.rstrip('.')}. *7-Bit Complement*: `low7 = 0x{low7:02X}` $\\leftrightarrow$ `0x{inv7:02X}` (`{inv7_fmt}`) on $\\mathbb{{F}}_2^7$, distinct from declared exclusion $K \\setminus H(x; a)$.",
        "",
        "<details>",
        "<summary><strong>Five-Step Exclusion & Cross-Domain Analysis (Click to Expand)</strong></summary>",
        "",
        f"  - **Step 1 (Intra-Domain Exclusion & Unresolved Aliases)**: At `{primary_sc['sample_anchor']}` in `{primary_scene_ref}` ($|K| = {primary_sc['carrier_size']}$), `{role_id}` rules out $E = {primary_sc['sample_not_H_primary']}$ incompatible states, leaving $U = {primary_sc['sample_U_primary']}$ unresolved aliases that share Observation 1 while differing on Observation 2. Adjoining Observation 2 drives aliasing to `0` ($|H(\\Omega)| = {primary_sc['sample_H_joint']}$, $U + E = {primary_sc['sample_M']} = M(x)$).",
        f"  - **Step 2 (Impossible Joint Output Pairs $N(R) = (I_1 \\times I_2) \\setminus A(R)$)**: Across `{primary_scene_ref}`, Observation 1 realizes $|I_1| = {ip_cnt}$ values and Observation 2 realizes $|I_2| = {if_cnt}$ values (`|U(R)| = {ip_cnt} x {if_cnt} = {u_prod}`), while only $|A(R)| = {a_cnt}$ joint combinations occur, leaving **$|N(R)| = {u_prod} - {a_cnt} = {n_cnt}$ impossible joint pairs** ({witness_str}).",
        f"  - **Step 3 (Multi-Domain Join Residuals)**: Across coupled domains ({neighbor_summary}; cumulative impossible pairs $\\sum |N(R)| = {total_impossible_pairs}$), pairwise projections remain strictly coarser than the multi-way join whenever the join residual is non-empty, linking `{role_id}` to ({counterpart_str}).",
        f"  - **Step 4 (7-Bit Complement, `(7, 10)` Specimen & Closed-Form Sequences)**: On $\\mathbb{{F}}_2^7$, `{role_id}` (`low7 = 0x{low7:02X} = {low7}`) pairs with `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` (`{inv7}` = `{inv7_fmt}`, `{low7} + {inv7} = 127`), connects with the decimal `(7, 10)` partition $V = \\{{0,1,2,4,5,7,8\\}}$ vs. $!V = \\{{3,6,9\\}}$, and bridges to complementary closed-form sequences ({not_oeis_str}).",
        f"  - **Step 5 (Joint Constrained Locus)**: Combining Steps 1–4, the realized locus of `{role_id}` is $A(R) = (I_1 \\times I_2) \\setminus N(R)$, shaped by intra-domain exclusions, impossible joint pairs, multi-domain join residuals, and coordinate involutions.",
        "",
        "</details>",
    ]


def _numeral_nonclosure_note(spec: dict[str, Any], primary_sc: dict[str, Any]) -> str:
    """Return a concise, numeral-specific domain boundary note for Section 4."""
    d_int = spec["digit_int"]
    if d_int == 0:
        return (
            "In `integer_h_prime_matrix()`, `0` occupies Column 15 where all 4 binary bits and 6 prime valuations vanish, "
            "so dedicated row 15 (`int(n == 0)`) is required to prevent `0` from falling into the nullspace; "
            "similarly, position 15 of the 16-slot hex display shares index `15` between `'0'` (`('defined', 0)`) and `'G'` (`('undefined', 'not-a-hexadecimal-digit')`)."
        )
    if d_int == 1:
        return (
            "Although unit modulus $m = 1$ collapses remainders ($x \\bmod 1 = 0$), 0-based indexing places `'1'` at position `0` "
            "(`symbol_pointer_rows`), so index equality alone never determines value across shifted bases."
        )
    if d_int == 2:
        return (
            "Reducing $D(h) \\bmod 2$ determines only the parity of total mass $N$, and $T_m \\bmod 2$ collapses to rank 1; "
            "integer subtraction $D(h) - D(h-1)$ prior to division by `2` is required to recover the profile $\\nu$."
        )
    if d_int in (3, 6, 9):
        return (
            f"Digit `{d_int}` belongs to the omitted `(7, 10)` gap triad $!V = \\{{3, 6, 9\\}}$; matching any of the $3! = 6$ bijections "
            "between `{3, 6, 9}` and `{6, 9, 15}` by cardinality alone leaves `3!` indistinguishable pairings unless pinned explicitly."
        )
    if d_int in (4, 5, 7, 8):
        return (
            f"At `(7, 10)` index $x$, digit `{d_int}` is attained inside $V = \\{{0,1,2,4,5,7,8\\}}$ via shift $\\beta_{{7,10}}(x)$, "
            "while in `integer_h_prime_matrix()` single column values still require the full 16-row unimodular system to invert."
        )
    if d_int == 10:
        return (
            "Shared 0-based position `15` merges `'0'` and `'G'` unless hexadecimal validity is retained alongside ordinal position, "
            "and dropping the 6 residual rows `(9, 10, 12, 14, 15, 0)` from `integer_h_prime_matrix()` leaves a 6-dimensional kernel."
        )
    return (
        "In the 6-place cyclic carry recurrence $u_j = a_j + 10c_j - c_{j+1}$, interior carries $c_1..c_5$ can be nonzero even when "
        "wrap carry $c_0 = 0$, and reducing modulo `999999` conflates the whole seam $7 \\times 142857 = 999999$ with zero."
    )


def render_scene_sections(lines, spec):
    """Keep computed tables while allowing the subject's own definitions."""
    if not (spec.get("scene_rows") or spec.get("introduction")):
        return "\n".join(lines)
    rows = "\n".join(lines).split("\n")

    def locate(prefix):
        matches = [i for i, row in enumerate(rows) if row.startswith(prefix)]
        if len(matches) != 1:
            raise ValueError(f"{spec['id']}: expected one {prefix!r}, found {len(matches)}")
        return matches[0]

    if spec.get("introduction"):
        start, end = locate("## 1. "), locate("| Role |")
        if end <= start:
            raise ValueError(f"{spec['id']}: missing introduction before role table")
        rows[start:end] = [spec["introduction"], ""]
    for label, row in spec.get("scene_rows", {}).items():
        rows[locate(label)] = row
    return "\n".join(rows)


def render_numeral_dossier(
    spec: dict[str, Any],
    ax_mod,
    bit_router_mod,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    ten_level_mod,
    num_char_stats: dict[str, Any],
) -> str:
    """Render a clean 5-section Numeral Dossier (`NUM_00..NUM_11`)."""
    del bit_router_mod, greek_op_cache, ten_level_mod, num_char_stats  # signature compatibility
    role_id = spec["id"]
    sym_disp = spec["symbol_display"]
    op_name = spec["name"]
    glyphs = spec["glyphs"]
    primary_scenes = spec["primary_scenes"]
    d_int = spec["digit_int"]

    cp_list = [ord(g[0]) for g in glyphs]
    low7_0 = cp_list[0] & 0x7F
    inv7_0 = 0x7F ^ low7_0
    inv7_ch_0 = format_inv7_display(inv7_0)

    cp_parts = []
    for g in glyphs:
        cp = ord(g[0])
        low7 = cp & 0x7F
        inv7 = 0x7F ^ low7
        inv_ch = format_inv7_display(inv7)
        cw7, syn7, lead7 = ax_mod.hamming7_return(low7)
        cp_parts.append(
            f"`{g}` (`U+{cp:04X}` = {cp} = `0x{cp:02X}`, 7-bit `0b{low7:07b}`, "
            f"`[7,4,3]` `cw=0x{cw7:02X}, syn={syn7}, lead=0x{lead7:02X}`, "
            f"7-bit complement `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` = `{inv_ch}`)"
        )
    cp_str = "; ".join(cp_parts)

    def _select_sc(sref: str) -> dict[str, Any]:
        sm = scene_cache[sref]
        if sref == "interaction_constitution:alphabet_encoding_return" and sm.get("by_glyph"):
            for g in glyphs:
                if g[0] in sm["by_glyph"]:
                    m = dict(sm)
                    m.update(sm["by_glyph"][g[0]])
                    return m
        return sm

    primary_sc = _select_sc(primary_scenes[0])
    scene_lines = []
    for sref in primary_scenes:
        sm = _select_sc(sref)
        scene_lines.append(
            f"  - **`{sref}`** (`|K| = {sm['carrier_size']}`, attained joint outputs `|A(R)| = {sm.get('pr_native_count', sm['carrier_size'])}`, "
            f"`unique_occurrence_by_state = {sm.get('pr_unique_occ', True)}`, "
            f"marginal grid `|U(R)| = {sm.get('distinct_primary_count', 0)} x {sm.get('distinct_further_count', 0)} = {sm.get('used_product_size', 0)}`, "
            f"impossible joint pairs `|N(R)| = {sm.get('shared_not_maybes_count', 0)}`): "
            f"`|H(p)| in [{sm['primary_horizon_min_max'][0]}, {sm['primary_horizon_min_max'][1]}]`, "
            f"`|H(f)| in [{sm['further_horizon_min_max'][0]}, {sm['further_horizon_min_max'][1]}]`, "
            f"`|H(Omega)| in [{sm['joint_horizon_min_max'][0]}, {sm['joint_horizon_min_max'][1]}]`, "
            f"`U in [{sm['unresolved_U_primary_min_max'][0]}, {sm['unresolved_U_primary_min_max'][1]}]`, "
            f"`M in [{sm['scene_max_M_min_max'][0]}, {sm['scene_max_M_min_max'][1]}]`, "
            f"`D in [{sm['signed_contrast_D_min_max'][0]}, {sm['signed_contrast_D_min_max'][1]}]`. "
            f"Anchor `{sm['sample_anchor']}` -> `Obs 1 = {sm['sample_primary']}`, `Obs 2 = {sm['sample_further']}` "
            f"(`|H(p)| = {sm['sample_H_primary']}`, `E = {sm['sample_not_H_primary']}`, `|H(Omega)| = {sm['sample_H_joint']}`, "
            f"`U = {sm['sample_U_primary']}`, `M = {sm['sample_M']}`, `D = {sm['sample_D_primary']}`)."
        )

    imp_engine_mod = _get_imp_engine_mod()
    cu_mod = _get_cu_mod()
    role_4096_info = get_role_4096_info(role_id)

    seat844_idx = _resolve_role_844_seat_idx(role_id, cp_list[0])
    seat844_p_word = (
        "primary", "primarily", "presentations", "presenting",
        "prior", "presentation", "presence", "primarily",
        "prefected", "presently", "primed", "prior",
        "pre", "present", "presiding", "prose",
    )[seat844_idx]

    short_title = (
        spec["short_title"].strip()
        if spec.get("short_title") and str(spec["short_title"]).strip()
        else imp_engine_mod.clean_balanced_short_label(op_name, 95)
    )
    short_sym = imp_engine_mod.extract_concise_symbol_badge(role_id, sym_disp, 52)
    subtitle_lines = (
        [f"> **Full Scope**: {op_name}", ""]
        if short_title != op_name
        else []
    )

    sec1_lines = cu_mod.render_reader_entryway_and_microtable(
        role_id=role_id,
        sym_disp=sym_disp,
        op_name=op_name,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        ax_mod=ax_mod,
        role_4096_info=role_4096_info,
        low7=low7_0,
    )

    sec2_card = imp_engine_mod.render_implicative_kernel_card(
        role_id=role_id,
        sym_disp=sym_disp,
        op_name=op_name,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        low7=low7_0,
        inv7=inv7_0,
        inv7_ch=inv7_ch_0,
        seat844_idx=seat844_idx,
        seat844_p_word=seat844_p_word,
        bound_carrier=spec["bound_carrier"],
        bound_quotient=spec["bound_quotient"],
        bound_section=spec["bound_section"],
        bound_void=spec["bound_void"],
        selective_null_desc=spec["selective_null"],
        are_oeis=spec["are_oeis"],
        not_oeis=spec["not_oeis"],
        collapsible=False,
    )

    dilation_lines = [ln.lstrip() for ln in spec["dilation_profile"].splitlines() if ln.strip()]
    bespoke_sections: tuple[tuple[str, str], ...] = tuple(spec.get("bespoke_sections", ()))
    extra_questions: tuple[tuple[str, str], ...] = tuple(spec.get("extra_questions", ()))
    k_bespoke = len(bespoke_sections)
    sec4_num = 4 + k_bespoke
    sec5_num = 5 + k_bespoke

    bespoke_lines: list[str] = []
    for idx_b, (b_heading, b_body) in enumerate(bespoke_sections, start=4):
        bespoke_lines.extend(
            [
                f"## {idx_b}. {b_heading}",
                "",
                *b_body.splitlines(),
                "",
            ]
        )

    sec4_lines = cu_mod.render_ambiguity_boundary_and_scope_section(
        role_id=role_id,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        scene_lines=scene_lines,
        selective_null_desc=spec["selective_null"],
        low7=low7_0,
        inv7=inv7_0,
        inv7_fmt=inv7_ch_0,
        role_4096_info=role_4096_info,
        extra_nonclosure_note=_numeral_nonclosure_note(spec, primary_sc),
        sec4_title=f"## {sec4_num}. Ambiguity Resolution, Boundary Cases & Scope Limits",
    )

    cross_links: list[tuple[str, str]] = []
    if d_int <= 9 and 65 <= inv7_0 <= 90:
        inv_ch = chr(inv7_0)
        inv_rel = fftd.ROLE_TO_FIELD_REL_PATH[f"LAT-{inv_ch}"]
        cross_links.append(
            (
                "7-Bit Bitwise Complement Partner",
                f"[`LAT-{inv_ch}`](dossier://{inv_rel}) (`0x7F ^ 0x{low7_0:02X} = 0x{inv7_0:02X}` = `{inv7_ch_0}`)",
            )
        )
    elif d_int == 10:
        cross_links.append(
            (
                "Display Fork Partners",
                f"[`DIGIT-0`](dossier://NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`('defined', 0)`) vs. [`LAT-G`](dossier://{fftd.ROLE_TO_FIELD_REL_PATH['LAT-G']}) (`('undefined', 'not-a-hexadecimal-digit')`)",
            )
        )
    else:
        cross_links.append(
            (
                "Core `(7, 10)` & Carry Counterparts",
                "[`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md) · [`Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md) · [`MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md)",
            )
        )
    cross_links.extend([
        ("Latin & Concept Counterparts", spec["latin_counterparts"]),
        ("Greek Operation Interlocks", spec["greek_interlocks"]),
        ("Arithmetic & Logical Operators", spec["operator_atlas_ids"]),
        (
            "Numeral Atlas & Master Index",
            "[`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](dossier://NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](dossier://ALPHABET_DOSSIER_INDEX.md)",
        ),
    ])

    sec5_lines = cu_mod.render_related_and_verification_section(
        role_id=role_id,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        low7=low7_0,
        inv7=inv7_0,
        inv7_fmt=inv7_ch_0,
        cross_links=cross_links,
        are_oeis=spec["are_oeis"],
        not_oeis=spec["not_oeis"],
        sec5_title=f"## {sec5_num}. Related Dossiers, Closed-Form Sequences & Quick Verification",
        extra_questions=extra_questions,
    )

    lines = [
        f"# Numeral `{role_id}` ({short_sym}) — {short_title}",
        "",
        *subtitle_lines,
        *sec1_lines,
        *sec2_card,
        "### Numeral Identity, Nine's-Complement & Constant Census",
        "",
        f"- **Glyph Codepoints & `[7,4,3]` Decomposition**: {cp_str}",
        f"- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: {spec['c9_and_7_10_role']}",
        f"- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: {spec['physical_serialization_role']}",
        "",
        "### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)",
        "",
        *dilation_lines,
        "",
        "## 3. Scene Relations, Co-Present Coordinates & Involutions",
        "",
        "### How This Arises Within the Joint System",
        spec["exaptation_from_whole"],
        "",
        "### Co-Present Coordinates Across the Shared Scene",
        spec["exaptation_to_siblings"],
        "",
        "### Bitwise & Nine's-Complement Involutions",
        spec["countercorollary_law"],
        "",
        *bespoke_lines,
        *sec4_lines,
        *sec5_lines,
    ]
    return render_scene_sections(lines, spec)


def build_numeral_dossiers(
    dossiers_root: Path,
    ax_mod,
    bit_router_mod,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    ten_level_mod,
) -> list[str]:
    """Generate all 12 Numeral & Radix Dossiers (`NUMERALS/NUM_00..NUM_11`) and
    `NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`.
    Returns markdown table rows for `ALPHABET_DOSSIER_INDEX.md`.
    """
    num_dir = dossiers_root / "NUMERALS"
    num_dir.mkdir(parents=True, exist_ok=True)

    # Verify numeral_character_rows() and integer_h_prime_matrix() on live ax_mod
    num_rows = ax_mod.numeral_character_rows()
    assert len(num_rows) == 165
    h_mat = ax_mod.integer_h_prime_matrix()
    assert len(h_mat) == 16 and len(h_mat[0]) == 16

    num_char_stats = {"total": len(num_rows)}
    atlas_tuples: list[tuple[str, str, str, str, str]] = []
    index_rows: list[str] = []

    for idx, spec in enumerate(NUMERAL_SPECS, 1):
        md_text = render_numeral_dossier(
            spec=spec,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            ten_level_mod=ten_level_mod,
            num_char_stats=num_char_stats,
        )
        out_path = num_dir / spec["filename"]
        write_relativized_md(out_path, md_text, dossiers_root)
        sc0 = scene_cache[spec["primary_scenes"][0]]
        metrics_math = (
            f"$\\lvert K\\rvert={sc0['carrier_size']},\\; "
            f"\\lvert H(p)\\rvert={sc0['primary_horizon_min_max']},\\; "
            f"\\lvert N(R)\\rvert={sc0.get('shared_not_maybes_count', 0)}$"
        )
        metrics_str = f"`{', '.join(spec['primary_scenes'])}` ({metrics_math})"
        atlas_tuples.append(
            (spec["id"], spec["filename"], spec["symbol_display"], spec.get("short_title", spec["name"]), metrics_str)
        )
        d_int = spec["digit_int"]
        if d_int <= 9:
            cp = ord(str(d_int))
            cc = 0x7F ^ cp
            cc_col = f"`0x{cp:02X} ^ 0x7F = 0x{cc:02X} ('{chr(cc)}')`"
        elif d_int == 10:
            cc_col = "`'0'/'G' slot 15 & 16x16 unimodular H_16`"
        else:
            cc_col = "`W=142857 (attained) vs {0,3,6,9}; det X=7, det Y=-3`"
        index_rows.append(
            f"| {idx} | [`{spec['id']}`](NUMERALS/{spec['filename']}) | {spec['symbol_display']} | "
            f"{spec.get('short_title', spec['name'])} | `{', '.join(spec['primary_scenes'])}` | {cc_col} | "
            f"{metrics_math} |"
        )

    atlas_md = render_numeral_atlas(atlas_tuples)
    write_relativized_md(num_dir / "00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md", atlas_md, dossiers_root)
    return index_rows
