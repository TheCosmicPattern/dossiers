#!/usr/bin/env python3
r"""Corpus-Warranted Macro-Fields ('Field of Fields'), Scientific Case Laws & Common LingCode Engine.

Organizes the `dossiers/` repository across **eight irreducible Functionality Fields**
(`FIELDS/01_RELATIONS` through `FIELDS/08_PHYSICS`), combining relational algebra, logic,
arithmetic, coding theory, notation/SI metrology, parity-lifted description, cross-script
`LingCode` readhead algebra, and constitutive physics:

  01. `01_RELATIONS`              -- Incidence Cores, Split-Exact Quotients, Joins & Equipoise
  02. `02_LOGIC_AND_COMPOSITION`  -- Boolean Connectives, Overlap Pullbacks, Modalities & Exclusion
  03. `03_ARITHMETIC`             -- Balanced Staircases, Multiplicative Sieves, Prime Laws & Torsion
  04. `04_NUMERALS_AND_CODES`     -- Positional Carry Towers, Reptend Cycles, [7,4,3]/[8,4,4] & GF(q)
  05. `05_NOTATION`               -- 2D Spatial Grammar, SI/ISO Case-Space Metrology, MathML3 & UTF-8
  06. `06_DESCRIPTION`            -- [7,4,3]->[8,4,4] Parity Description, 10+1 Tomography & Receipts
  07. `07_LINGCODE`               -- Common LingCode: Dual-Alphabet Natures, Case Seams & Readhead Algebra
  08. `08_PHYSICS`                -- Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & SI Physics

Evaluation Order (Macro-Field Right-Scoping & Multi-Lane Readhead Precedence):
  1. Right-scope each Functionality Field's carrier, observation map, and silent complement axes
     FIRST (`[7,4,3]` `wt-3 <-> wt-4` complement pairs `c ^ 0x7F` + `[8,4,4]` `0x00 <-> 0x7F`
     overall-parity envelope) BEFORE cross-walking Latin or Greek symbols across disciplines.
     Treating Physics sub-chapters as the whole field space crowds out Relations, Logic, Arithmetic,
     Codes, Notation, Description, and Common LingCode; overclaiming a silent axis `j` yields a
     nonzero Hamming syndrome `H(c ^ e_j)^T = H_col(j) != 0`.
  2. Separate multi-byte UTF-8 seams, `<compat>` technical variants (`U+03D1..U+03F5`), contextual
     final sigma (`U+03C2`), and typeface/unit grammar FIRST before applying `NFKC`, `casefold()`,
     or single-byte XOR (`0x20`). On ordinary Greek `U+0391..U+03C9`, integer subtraction
     `lower - upper == 32` is constant across all 24 pairs, whereas bitwise XOR jumps at the
     `Omicron/Pi` binary carry seam (`0x20` on `Alpha..Omicron` vs. `0x60` on `Pi..Omega`, and
     `0x61` on `Sigma <-> varsigma`).
  3. Evaluate sequential multi-lane interval states `(F, L, S, R)` (reversible 6-lane byte reader) FIRST
     before collapsing to commutative byte XOR `F`: single-byte XOR merges `Ms` (`10^6 s`) with
     `m s` (`m*s`) at `(F=62, H=6, c=30)` and merges `COSINE` with `cosine` at `F=0x1D`, whereas
     internal cumulative parity-zero cuts (`cos -> 0x7F`, `in -> 0x07`) and lane `(L, S, R)`
     separate every order, case, and space-run configuration.

Minimal Interface (Cross-Field Pullback & Functional-Alphabet Port Budgets):
  - Two fields `E_1` and `E_2` couple strictly through explicit adjoint pullback intertwiners
    `epsilon_2(T x, c') = epsilon_1(x, T^# c')` without conflating distinct physical or algebraic roles
    of a shared glyph (such as `mu` in Moebius inversion, vacuum permeability `mu_0`, chemical
    potential `mu`, and SI micro `u/mu`).
  - Functional-alphabet closure `R_P(x) = (x ^ P(x), H_A(x))` closes all `52` ASCII letter case
    forms with exactly `1` seat bit, and the 4-lane continuous readhead step on
    `(Z/256Z)^4` is inverted losslessly per byte via `11 * 163 === 1 (mod 256)`.

Standard-library only, compatible with Python 3.9 through 3.15+.
License: Apache-2.0
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
import json
import math
from pathlib import Path
import sys
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

sys.dont_write_bytecode = True

FIELDS_ROOT_NAME = "FIELDS"


# =============================================================================
# 1. BESPOKE SCIENTIFIC NATURES, CASE CONSIDERATIONS & LINGCODE PROFILES (56)
# =============================================================================
# Maps every Latin (`LAT-A..Z`), Greek (`GR-alpha..omega`), and technical variant
# (`VAR-*`) entry to:
#   (uppercase_scientific_nature, lowercase_scientific_nature, case_and_lingcode_law)

SCIENTIFIC_CASE_AND_LINGCODE_PROFILES: Dict[str, Tuple[str, str, str]] = {
    # --- 26 Latin Families (`LAT-A` .. `LAT-Z`) ---
    "LAT-A": (
        "Vector potential $\\mathbf{A}$, scalar area $A$, upright SI ampere $\\mathrm{A}$, matrix operator $A$, and composite coupling count $A$",
        "Acceleration $a$, lattice spacing $a$, channel admission coordinate $a$, and `[7,4,3]` codeword `'a' = 0x61`",
        "Case-invariant `[7,4,3]` center `0x61` (`'A'=0x41, s=6` $\\leftrightarrow$ `'a'=0x61, s=0`), shared across scripts with Greek `Ρ/ρ`; in `LingCode` morphology, `F(STEM+'ING') ^ F(STEM+'ED') = 'A'` (`0x41`, lowercase `'a'` `0x61`) for every stem.",
    ),
    "LAT-B": (
        "Magnetic flux density $\\mathbf{B}$, Binet Beta integral $\\mathrm{B}(x,y)$, Boolean algebra carrier $B$, and positional base $B$ (prime-democratic terminal digits iff $B$ is prime; Base-`13` exact terminating $3/13 = 0.3_{13}, 10/13 = 0.\\mathrm{A}_{13}$)",
        "Radix base $b$, affine ground bit $b$, impact parameter $b$, Zsigmondy cyclotomic wall $\\Phi_n(b)$ (`exceptions (2,6) and n=2, b+1=2^k`), and `[8,4,4]` free null value $b = f(000)$",
        "`'B'=0x42 (s=5, c=0x52)` vs. `'b'=0x62 (s=3, c=0x66)`: case bit `0x20` shifts basin center `'R' <-> 'f'`; in `G_U`, `0x42 = 'B'` is the exact 7-bit twin of Greek word-final `ς` (`U+03C2`), while prime-base `(3, 13, 31, 137)` cross-evaluation locks `M_CRT = 165,633 = 5A510_13`.",
    ),
    "LAT-C": (
        "Capacitance $C$ (`Cv^2/2`), heat capacity $C_V$, upright coulomb $\\mathrm{C}$, Celsius `°C` (`t = T - T_0`), and Hamming code $C$",
        "Vacuum wave speed $c = (\\mu_0\\varepsilon_0)^{-1/2}$, specific heat capacity $c$, concentration $c$, and codeword vector $c \\in \\ker H$",
        "`'C'=0x43 (s=4, c=0x4B)` vs. `'c'=0x63 (s=2, c=0x61)`: intensive specific $c$ vs. extensive $C = m c$; in `G_U`, `0x43 = 'C'` is the exact 7-bit twin of medial Greek `σ` (`U+03C3`), while `'c'=0x63` closes the `H/G matrix` spacing triangle `0x0F ^ 0x6C = 0x63`.",
    ),
    "LAT-D": (
        "Electric displacement $\\mathbf{D}$, spatial rendering dimension $D = 3$ (chart-specific coordinate), diffusion tensor $D$, and differential operator $D$",
        "Discrete Hamming minimum distance $d = 3$ (basis-independent invariant), upright differential $\\mathrm{d}x$ (`ISO 80000-2`), divisor $d \\mid n$, and step offset $d$",
        "`'D'=0x44 (s=4, c=0x4C)` vs. `'d'=0x64 (s=2, c=0x66)`: `LingCode` strictly separates basis-independent minimum distance `d` from ambient chart dimension $D = \\Phi_6 - \\Phi_2$; in `G_U`, `0x44 = 'D'` is the 7-bit twin of Greek `τ` (`U+03C4`) and transport delta `0x34 ^ 0x70 = 0x44`.",
    ),
    "LAT-E": (
        "Electric field $\\mathbf{E}$, irradiance $E(t)$ (`W m^-2`), total energy $E$, expectation $\\mathbb{E}$, and SI prefix exa $\\mathrm{E}$ (`10^{18}`)",
        "Elementary charge $e$, upright Euler base $\\mathrm{e} = \\exp(1)$ (`ISO 80000-2`), port effort $e$, and coset leader $e_s$",
        "SymPy `PREFIXES['E']` collides with `S.Exp1` under naive case-folding; in the shifted 7-bit character chart, `'E' = 0x45` (`AGENT`) is the exact 7-bit twin of lowercase Greek `υ` (`U+03C5`), and `'e SP t'` maps under the step transducer to `0x26 = '&'`.",
    ),
    "LAT-F": (
        "Mechanical/Lorentz force $\\mathbf{F}$, Helmholtz free energy $F = U - TS$, upright farad $\\mathrm{F}$, Faraday constant $F = N_A e$, and cumulative antiderivative $F(t)$",
        "Port flow $f$ (dual to effort $e$ in $P = ef$), frequency $f$, Boolean function $f : \\mathbb{F}_2^r \\to W$, and `[7,4,3]` codeword `'f' = 0x66`",
        "Case-invariant `[7,4,3]` center `0x66` (`'F'=0x46, s=6` $\\leftrightarrow$ `'f'=0x66, s=0`), shared across scripts with Greek `Φ/φ` (`G_U(φ) = 0x46 = 'F'`) and hexadecimal nibble ceiling `0xF = 15`.",
    ),
    "LAT-G": (
        "Newtonian gravitational constant $G$, Gibbs free energy $G$, linear code generator matrix $G$, conductance $G$, and 16th display-fork marker `'G'`",
        "One-bound floor step $g(n) = \\lfloor b n / m \\rfloor$, metric tensor $g_{\\mu\\nu}$, local gravity $g$, and primitive polynomial $g(x) = 1 + x + x^3$",
        "`'G' ^ '8' = 0x7F` pairs `G` with `[8,4,4]` cube `8`; in `G_U`, `0x47 = 'G'` is the 7-bit twin of Greek `χ` (`U+03C7`), and in IPA transcription, `G -> dʒi` vs. `H -> eɪtʃ` exhibits asymmetric `R^k` tie-duplication.",
    ),
    "LAT-H": (
        "Parity-check matrix $H$, Hamiltonian $H(q,p)$, magnetic field strength $\\mathbf{H}$, radiant exposure $H_{[a,b]} = \\int_a^b E(t)\\,\\mathrm{d}t$, enthalpy $H$, and upright henry $\\mathrm{H}$",
        "Planck constant $h$ (`U+210E` $h$ vs. `U+210F` $\\hbar$), step/window phase $h \\in \\{1..m\\}$, and pinned linear contact $h_p(f)$",
        "`'H' ^ '7' = 0x7F` bridges `[7,4,3]` (`'7'` low nibble `0111`) to `[8,4,4]` (`'H'` low nibble `1000`); C++ `chrono` satisfies `F('%R') ^ F('%H:%M') = 0x48 = 'H'`, 8-letter parity words pivot on `'H'` (`0x48`), and `G_U(ψ) = 0x48 = 'H'`.",
    ),
    "LAT-I": (
        "Identity operator $I$, electric current dimension $\\mathrm{I}$, moment of inertia $I$, mutual information $I(X;Y)$, and Roman unit `I`",
        "Instantaneous electric current $i = C\\,\\mathrm{d}v/\\mathrm{d}t$, upright imaginary unit $\\mathrm{i}^2 = -1$ (`ISO 80000-2`), and discrete index $i$",
        "`'I' ^ '6' = 0x7F` maps onto shared `[7,3,3]` codewords `'K' (0x4B)` and `'4' (0x34)`; `'I'=9` is the Latin vowel-gear pivot (`1, 5, 9, 15, 21`), and `G_U(ω) = 0x49 = 'I'`.",
    ),
    "LAT-J": (
        "Current density $\\mathbf{J}$, Jacobian matrix $J_F$, upright joule $\\mathrm{J}$, luminous intensity dimension $\\mathrm{J}$, Bessel $J_\\nu$, and `COSMOS` involution $J$",
        "Unit current/flux density $j$, imaginary unit $j$ in electrical engineering (`v = Z j`), and idempotent closure operator $j \\circ j = j$",
        "`'J' ^ '5' = 0x7F` and `'J' ^ ',' = 0x66` (`',' = 0x2C` comma join lands `'J'` directly on `[7,4,3]` codeword `0x66`), coupling tuple join `,` to `join_projection_order`.",
    ),
    "LAT-K": (
        "State carrier $K$, upright kelvin $\\mathrm{K}$, kinetic energy $K$, bulk modulus $K$, complete graph $K_n$, and `[7,4,3]` codeword `'K' = 0x4B`",
        "Boltzmann constant $k_B$, wavevector magnitude $k = 2\\pi/\\lambda$, spring/thermal stiffness $k$, coverage factor $k$ in $U = k u$, and message dimension $k = 4$",
        "Case-invariant `[7,4,3]` center `0x4B` (`'K'=0x4B, s=0` in shared `[7,3,3]` core $\\leftrightarrow$ `'k'=0x6B, s=6`), paired with `'4'`/`δ` (`0x34`) via `'K' ^ '4' = 0x7F` and hex nibble differential `'E' ^ 0x0E = 0x4B`.",
    ),
    "LAT-L": (
        "Lagrangian $L = T - V$, inductance $L$ (`Li^2/2`), length dimension $\\mathrm{L}$, graph Laplacian $L$, litre $\\mathrm{L}$, principal/multivalued $\\mathrm{Ln}\\,z$, and codeword `'L' = 0x4C`",
        "Logarithmic constant $\\ell = \\ln 2$, orbital angular momentum $l$, litre $\\mathrm{l}$ (`l ^ L = 0x20` with zero SI scale change), and dynamic `rx` lane $L$",
        "Case-invariant `[7,4,3]` center `0x4C` (`'L'=0x4C, s=0` $\\leftrightarrow$ `'l'=0x6C, s=6`), paired across `0x7F` with `'3'`/`γ` (`0x33`); SI permits both `l` and `L` for $10^{-3}\\,\\mathrm{m}^3$, refuting naive case-to-scale descent.",
    ),
    "LAT-M": (
        "Molar mass $M(X) = N_A m(X)$, SI prefix mega $\\mathrm{M}$ (`10^6`), magnetization $\\mathbf{M}$, mutual inductance $M$, mass dimension $\\mathrm{M}$, and cyclic difference $M(w)$",
        "Elementary/particle mass $m$, SI base unit metre $\\mathrm{m}$ & prefix milli $\\mathrm{m}$ (`10^{-3}`), modulus $m$, and magnetic dipole moment $\\mathbf{m}$",
        "Canonical SI case-vs-space benchmark: `ms` ($10^{-3}\\,\\mathrm{s}$), `Ms` ($10^6\\,\\mathrm{s}$), `m s` ($\\mathrm{m}\\cdot\\mathrm{s}$, colliding with `Ms` at `(F=62, H=6, c=30)`), and grammatically invalid standalone prefix `M s`.",
    ),
    "LAT-N": (
        "Avogadro constant $N_A$, upright newton $\\mathrm{N}$, amount-of-substance dimension $\\mathrm{N}$, total sample count $N$, and Boolean negation modulator `'N'` (`0x4E`)",
        "Integer/quantum index $n$, refractive index $n$, molar amount $n$, number density $n = N/V$, and code blocklength $n = 2^r - 1$",
        "`'N' ^ '1' = 0x7F`; in Boolean word algebra, inserting `'N'` (`AND->NAND`, `OR->NOR`, `XOR->XNOR`) shifts ASCII fold by `0x4E` and truth table by `1111` (`TRUE`), while `LingCode` separates annihilated exclusion (`P_X R P_X`) from complementary-block exclusion (`E_X R E_X`).",
    ),
    "LAT-O": (
        "Asymptotic Big-$O$ bound $O(f)$, orthogonal group $O(n)$, origin $O$, observable family $O(J; -)$, and `[7,4,3]` code rung `'O'`",
        "Little-$o$ asymptotic bound $o(f)$, bitwise overlap $o = u \\mathbin{\\&} v$ in `u + v = (u ^ v) + 2o`, and multiplicative order $\\mathrm{ord}_m(b)$",
        "`'O' ^ '0' = 0x7F` and `'o' ^ '0' = '_'` (`0x5F`); requires script-aware UTF-8 / `MathClass` separation from Greek Omicron `Ο/ο` (`U+039F/U+03BF`) and digit `0` (`0x30`).",
    ),
    "LAT-P": (
        "Idempotent projector $P^2 = P$, active power $P = ef$, pressure $P$, polarization $\\mathbf{P}$, SI prefix peta $\\mathrm{P}$ (`10^{15}`), probability $\\mathbb{P}$, and Dedekind-Kummer number-field `PrimeIdeal` $\\mathfrak{p}_i \\mid p\\mathbb{Z}_K$",
        "Canonical momentum $p$, prime constant $p \\in \\{2,3,5,7,11,13,17,19,23,29,31,37,59,137,313,1093,8543957,\\dots\\}$, SI prefix pico $\\mathrm{p}$ (`10^{-12}`, $\\Delta\\exp = 27$ vs. `P`), and overall `[8,4,4]` parity bit $p_8$",
        "`'P' ^ '/' = 0x7F` pairs projector `P` with quotient bar `/`; in UTF-8 homograph sanitization, `'P'` (`0x50`) separates from Greek `Ρ` (`U+03A1`), Cyrillic `Р` (`U+0420`), and low-7 aliases `Ő, ϐ, ≐`, while top-prime peeling of $M(S) = \\prod_{p\\in S}\\frac{p}{p-1}$ recovers $S$ uniquely.",
    ),
    "LAT-Q": (
        "Complementary projector $Q = I - P$, electric charge $Q$, heat transfer $Q$, quality factor $Q$, rational field $\\mathbb{Q}$, and SI prefix quetta $\\mathrm{Q}$ (`10^{30}`)",
        "Generalized position $q$, Euclidean floor quotient $q = \\lfloor bx/m \\rfloor$, prime power $q = p^e$ in $\\mathbb{F}_q$, SI prefix quecto $\\mathrm{q}$ (`10^{-30}`, $\\Delta\\exp = 60$), and shifted 7-bit codeword `'q' = 0x71` (`PLACEMENT`)",
        "`'Q' ^ '.' = 0x7F` locks floor quotient `Q` directly to radix point `.`; in cumulative parity-zero segmentation, `QOSINE` (`'C' ^ 'Q' = 0x12`) cuts as `QO | SINE`, avoiding SymPy `abc` single-letter collisions.",
    ),
    "LAT-R": (
        "Molar gas constant $R = N_A k_B$, Rydberg constant $R_\\infty$, electrical resistance $R$, curvature scalar $R$, relational substrate $R$, SI prefix ronna $\\mathrm{R}$ (`10^{27}`), and codeword `'R' = 0x52`",
        "Radial/ Euclidean remainder $r = bx - m g(x)$, parity redundancy $r = 3$, SI prefix ronto $\\mathrm{r}$ (`10^{-27}`, $\\Delta\\exp = 54$), and unattained whole-facing relation `r` in `rX <-> xR`",
        "Case-invariant `[7,4,3]` center `0x52` (`'R'=0x52, s=0` in shared `[7,3,3]` core $\\leftrightarrow$ `'r'=0x72, s=6`), paired with `'-'` (`0x2D`) via `'R' ^ '-' = 0x7F`; in purified `LingCode`, `rX <-> xR` serializes nonlocal `r` vs. retained local `R`.",
    ),
    "LAT-S": (
        "Thermodynamic entropy $S = k_B \\ln \\Omega$, classical action $S = \\int L\\,\\mathrm{d}t$, Poynting vector $\\mathbf{S}$, upright siemens $\\mathrm{S}$, and `MathClass` Space tag `'S'` (`0x53`)",
        "Canonical section $s : I \\hookrightarrow K$ ($q \\circ s = \\mathrm{id}$), upright SI base unit second $\\mathrm{s}$, Laplace frequency $s$, Kraus damping $s$, and tetrahedral slice index $s$",
        "`'S' ^ ',' = 0x7F` pairs summation/slice `S` with tuple comma `,`; in the reversible 6-lane byte reader, lane `S` tracks carry-accumulated sum `(S + b + (F & b)) mod 256`, separating space runs `0` vs. `4` where `(F, L)` has period 4.",
    ),
    "LAT-T": (
        "Thermodynamic temperature $T$ (in `K`), kinetic energy $T$, time dimension $\\mathrm{T}$, upright tesla $\\mathrm{T}$, matrix transpose $A^\\top$, and SI prefix tera $\\mathrm{T}$ (`10^{12}`)",
        "Time coordinate $t$, Celsius temperature $t = T - T_0$ (`T_0 = 273.15 K`, SI §2.3.1), and packing/correction radius $t = 1$",
        "SI §2.3.1 mandates both case separation (`t` Celsius vs. `T` Kelvin) and space separation (`30.2 °C` valid vs. `30.2°C` invalid); `'T' ^ '+' = 0x7F` pairs transition `T` with additive `+`.",
    ),
    "LAT-U": (
        "Internal/potential energy $U$, expanded measurement uncertainty $U(x) = k\\,u(x)$ (SI §5.4.5), unitary operator $U^* U = I$, and `[7,4,3]` LENS codeword `'U' = 0x55`",
        "Standard measurement uncertainty $u(x)$ (SI §5.4.5), canonical integer coordinate $u \\in \\mathbb{Z}$, atomic mass unit $\\mathrm{u}$ (`Da`), and C++ ASCII micro fallback `us` ($10^{-6}\\,\\mathrm{s}$)",
        "Case-invariant `[7,4,3]` center `0x55` (`'U'=0x55, s=0` $\\leftrightarrow$ `'u'=0x75, s=6`), paired with `'*'` (`0x2A`) via `'U' ^ '*' = 0x7F`; C++ `1us` forms a 3-carrier micro triangle with `U+00B5 µs` and `U+03BC μs`.",
    ),
    "LAT-V": (
        "Electric potential $V$, upright volt $\\mathrm{V}$, volume $V$, potential energy $V(q)$, and fourfold Vinculum apex $V(m,B;x) = \\lfloor Bx/m \\rfloor$",
        "Instantaneous voltage $v(t)$, velocity $\\mathbf{v}$, $p$-adic valuation $v_p(n)$, and 7-bit token vector $v \\in \\mathbb{F}_2^7$",
        "`'V' ^ ')' = 0x7F` (paired with `'W' ^ '(' = 0x7F`) and `'V' ^ '/' = 'y'`; unifies downward rays into radix point `.`, subscript `_`, $dv=0$ valley, and vinculum `/`.",
    ),
    "LAT-W": (
        "Mechanical/thermodynamic work $W$, upright watt $\\mathrm{W}$, Lambert $W$ function, Walsh-Hadamard transform $W$, repunit wall $W = b^n - 1$, and `[8,4,4]` overall-parity lift `'W'`",
        "Binary Hamming weight $\\mathrm{wt}(w)$, word/width parameter $w$, and angular frequency variable $w$",
        "`'W' ^ '(' = 0x7F` and `'W' ^ 'H' = 0x1F` (`US` unit separator); `'W'` (`111`) represents the 3-axis sum `e + r + s` lifting `[7,4,3]` to `[8,4,4]`.",
    ),
    "LAT-X": (
        "Random variable $X$, reactance $X$ in $Z = R + \\mathrm{j}X$, polynomial indeterminate $X$ in $\\Phi_n(X)$, Boolean overlap-killer `'X'` (`0x58`), and Zone-4 peak `'X'`",
        "State/spatial coordinate $x \\in K$, mole fraction $x_i$, local distinguishability marker `x` in `rX <-> xR`, and `[7,4,3]` HORIZON codeword `'x' = 0x78`",
        "Case-invariant `[7,4,3]` center `0x78` (`'X'=0x58, s=6` $\\leftrightarrow$ `'x'=0x78, s=0`), paired with `0x07` via `'x' ^ 0x07 = 0x7F`; in Boolean words, inserting `'X'` (`OR->XOR`, `NOR->XNOR`) removes the $uv$ overlap (`+ 0001`), while `'X'` sits at maximum 12-overtone distance `11` (`'X' ^ '\\'' = 0x7F`).",
    ),
    "LAT-Y": (
        "Admittance $Y = G + \\mathrm{j}B = Z^{-1}$, SI prefix yotta $\\mathrm{Y}$ (`10^{24}`), spherical harmonic $Y_\\ell^m$, and output space $Y$",
        "Phase-shifted yield coordinate $y$, SI prefix yocto $\\mathrm{y}$ (`10^{-24}`, $\\Delta\\exp = 48$ vs. `Y`), and received channel word $y$",
        "`'Y' ^ '&' = 0x7F` pairs output yield `Y` with bitwise overlap `&` (`0x26`); SymPy's binary prefixes (`Ki..Ei`) hardcode `'Y'` as symbol in legacy tables.",
    ),
    "LAT-Z": (
        "Partition function $Z = \\sum \\mathrm{e}^{-\\beta E}$, electrical/wave impedance $Z$, atomic number $Z$, integer ring $\\mathbb{Z}$, and SI prefix zetta $\\mathrm{Z}$ (`10^{21}`)",
        "Complex variable $z = x + \\mathrm{i}y$, cosmological redshift $z$, longitudinal Bloch coordinate $z$, and SI prefix zepto $\\mathrm{z}$ (`10^{-21}`, $\\Delta\\exp = 42$ vs. `Z`)",
        "`'Z' ^ '%' = 0x7F` pairs cyclic closure `Z` with modular `%` (`0x25`); `'Z'` (`0x5A`, ordinal 26) bounds the 26-letter ASCII block before the 6 post-`Z` structural slots `0x5B..0x60` (`[`, backslash, `]`, `^`, `_`, grave accent).",
    ),

    # --- 24 Ordinary Greek Families (`GR-alpha` .. `GR-omega`) ---
    "GR-alpha": (
        "Uppercase Alpha `Α` (`U+0391`, `G_U = 0x11`): Milesian numeral `1` header and Latin `'A'` homograph counterpart",
        "Lowercase alpha `α` (`U+03B1`, `G_U = 0x31 = '1'`): fine-structure constant $\\alpha \\approx 1/137.036$, polarizability $\\alpha$, positive composition $\\alpha_i = \\nu_i + 1$, and $\\mathbb{F}_8$ root $\\alpha^3 + \\alpha + 1 = 0$",
        "Pre-seam Greek pair #1 (`0x31 - 0x11 = 0x31 ^ 0x11 = 0x20`, zero bit-5 carry); in Unicode scalar arithmetic, `α (0x03B1) + '&' (0x0026) = ϗ (0x03D7)` (Greek kai ampersand), and `{α, ζ, ω}` forms the unique isolated $K_3$ codeword triangle in lowercase Greek.",
    ),
    "GR-beta": (
        "Uppercase Beta `Β` (`U+0392`, `G_U = 0x12`): Binet-Legendre Eulerian Beta integral $\\mathrm{B}(x,y) = \\Gamma(x)\\Gamma(y)/\\Gamma(x+y)$",
        "Lowercase beta `β` (`U+03B2`, `G_U = 0x32 = '2'`): inverse temperature $\\beta = (k_B T)^{-1}$, relativistic velocity ratio $\\beta = v/c$, affine ground bit $\\beta = f_{00}$, and positional gap counter $\\beta(m,B;x) = \\lfloor(B-m)x/m\\rfloor$",
        "Pre-seam pair #2 (`XOR = 0x20`); SymPy `abc.beta` overwrites top-level `beta(x,y)`, while `U+03D0 ϐ` (`GREEK BETA SYMBOL`) masks to `0x50 = 'P'` under naive `cp & 0x7F` and `{β, ε}` forms a `0x07` codeword dyad.",
    ),
    "GR-gamma": (
        "Uppercase Gamma `Γ` (`U+0393`, `G_U = 0x13`): Legendre continuous factorial $\\Gamma(s) = \\int_0^\\infty t^{s-1}\\mathrm{e}^{-t}\\,\\mathrm{d}t$, Christoffel connection $\\Gamma^\\lambda_{\\mu\\nu}$, carry cocycle $\\Gamma_m$, and `Gamma_overlap` $2\\,\\mathrm{wt}(x\\mathbin{\\&}y)$",
        "Lowercase gamma `γ` (`U+03B3`, `G_U = 0x33 = '3'`): Euler-Mascheroni constant $\\gamma \\approx 0.5772$, Lorentz factor $\\gamma = (1-\\beta^2)^{-1/2}$, photon $\\gamma$, coercive stiffness $\\gamma$, and `[7,4,3]` codeword `0x33`",
        "Case-invariant `[7,4,3]` center `0x33` (`'3'`, paired across `0x7F` with `'L' = 0x4C`); pre-seam `XOR = 0x20`, `{γ, δ}` forms a `0x07` codeword dyad (`0x33 ^ 0x34 = 0x07`), and DLMF/SymPy separate function `Γ(z)` from constant `γ` (`EulerGamma`).",
    ),
    "GR-delta": (
        "Uppercase Delta `Δ` (`U+0394`, `G_U = 0x14`, distinct from `U+2206 ∆` INCREMENT): macro finite difference $\\Delta x$, cycle coboundary $\\Delta(a,b,c)$, Laplacian $\\Delta = \\nabla^2$, and parity-check weight $\\Delta$",
        "Lowercase delta `δ` (`U+03B4`, `G_U = 0x34 = '4'`): Kronecker $\\delta_{ij}$, Dirac impulse $\\delta(x)$, variational $\\delta S = 0$, single-bit error vector, and shared `[7,3,3]` codeword `0x34`",
        "Case-invariant `[7,4,3]` center `0x34` (`'4'`, shared `[7,3,3]` codeword across both standard and shifted 7-bit charts, with `F('142857') ^ F('999') = 0x34`); pre-seam `Δ ^ δ = 0x20` flips `d=1` `Δ` directly onto `d=0` codeword `δ`.",
    ),
    "GR-epsilon": (
        "Uppercase Epsilon `Ε` (`U+0395`, `G_U = 0x15`): classical energy/expectation header and Latin `'E'` homograph counterpart",
        "Lowercase epsilon `ε` (`U+03B5`, `G_U = 0x35 = '5'`, co-hosted with lunate `VAR-epsilon` `ϵ` `U+03F5`): vacuum permittivity $\\varepsilon_0$, analytic bound $\\varepsilon > 0$, strain tensor $\\varepsilon_{ij}$, and `[7,4,3]` syndrome coset leader $\\epsilon(w)$",
        "Pre-seam `XOR = 0x20`; parent of `VAR-epsilon` (`ϵ` `U+03F5`, TeX `\\epsilon` vs. `\\varepsilon`), where naive `NFKC` + `casefold()` collapses `{Ε, ε, ϵ}` (`|H|: 1 -> 3`), erasing discrete coset-leader vs. continuous permittivity separation.",
    ),
    "GR-zeta": (
        "Uppercase Zeta `Ζ` (`U+0396`, `G_U = 0x16`): Latin `'Z'` homograph counterpart",
        "Lowercase zeta `ζ` (`U+03B6`, `G_U = 0x36 = '6'`): Riemann/Hurwitz zeta $\\zeta(s)$, divisor-poset cumulation $(\\zeta f)(n) = \\sum_{d\\mid n} f(d)$ (inverse to $\\mu$), damping ratio $\\zeta$, complex variable $\\zeta$, and the explicit formula read off the origin as residue $-$ archimedean $-$ chain $-$ non-chain over the divisor poset (the non-chain sum vanishing exactly for Euler products)",
        "Pre-seam `XOR = 0x20`; under `hamming7_return`, `0x36` (`'6'`) decodes at `s=2` to shared `[7,3,3]` codeword `0x34` (`'4'`/`δ`), and `{α, ζ, ω}` forms the closed `0x07/0x78/0x7F` codeword $K_3$ triangle.",
    ),
    "GR-eta": (
        "Uppercase Eta `Η` (`U+0397`, `G_U = 0x17`): Boltzmann $H$-theorem capital Eta, shifted 7-bit `0x17` (`PROCESS`) codeword, and `Eta_unit` width-complement operator",
        "Lowercase eta `η` (`U+03B7`, `G_U = 0x37 = '7'`): thermodynamic/quantum efficiency $\\eta$, Hurwitz/Dirichlet $\\eta(s,a)$, dynamic viscosity $\\eta$, Minkowski metric $\\eta_{\\mu\\nu}$, and Dedekind $\\eta(\\tau)$",
        "Pre-seam `XOR = 0x20`; SymPy `latex.py` drops the second argument `a` of Hurwitz `η(s,a)`, co-aliasing disjoint values (`ETA_ARGUMENT_BOUND_RETURN`), while `G_pos(η) = 0x07` is the unique ordinal Greek `[7,4,3]` codeword.",
    ),
    "GR-theta": (
        "Uppercase Theta `Θ` (`U+0398`, `G_U = 0x18`, plus `U+03F4 ϴ`): SI thermodynamic temperature dimension $\\Theta$ (`dim Q = T^α L^β M^γ I^δ Θ^ε N^ζ J^η`), Big-$\\Theta$ tight bound, Heaviside step $\\Theta(t)$, and `Theta_total` simplex sum $a+b+c$",
        "Lowercase theta `θ` (`U+03B8`, `G_U = 0x38 = '8'`, co-hosted with `VAR-theta` `ϑ` `U+03D1`): polar/Bloch phase angle $\\theta$, potential temperature $\\theta$, and Jacobi/Chebyshev $\\vartheta(x) = \\sum_{p\\le x}\\ln p$",
        "Pre-seam `XOR = 0x20`; `0x38` (`'8'`) decodes at `s=7` to `[7,4,3]` HORIZON codeword `0x78` (`'x'`), and parent `GR-theta` keeps `VAR-theta` (`ϑ` `U+03D1`) distinct from `NFKC` series-vs-argument collapse.",
    ),
    "GR-iota": (
        "Uppercase Iota `Ι` (`U+0399`, `G_U = 0x19`): `Iota_incidence` bitwise mask intersection/union operator and shared `[7,3,3]` `[7,4,3]` SIGNAL codeword `0x19`",
        "Lowercase iota `ι` (`U+03B9`, `G_U = 0x39 = '9'`): canonical subspace/monomorphism inclusion $\\iota : A \\hookrightarrow X$, interior product $\\iota_X \\omega$, and port current scaling",
        "Case-invariant `[7,4,3]` center `0x19` (`Ι=0x19, s=0` in shared `[7,3,3]` core $\\leftrightarrow$ `ι=0x39, s=6`), paired across `0x7F` with `'f'`/`Φ` (`0x66`); completes the `'1'..'9'` (`α..ι`) Greek-digit ASCII alignment.",
    ),
    "GR-kappa": (
        "Uppercase Kappa `Κ` (`U+039A`, `G_U = 0x1A`): Latin `'K'` homograph counterpart",
        "Lowercase kappa `κ` (`U+03BA`, `G_U = 0x3A = ':'`, co-hosted with `VAR-kappa` `ϰ` `U+03F0`): `[7,4,3]` nearest-codeword projector $\\kappa(w) = w \\oplus \\epsilon(w)$, section carry cocycle $\\kappa(a,b)$, curvature $\\kappa = 1/R$, thermal conductivity $\\kappa$, and Marcus transmission $\\kappa_{\\mathrm{ET}}$",
        "Pre-seam `XOR = 0x20`; in the shifted 7-bit character chart, `G_U(κ) = 0x3A = ':'` is an exact `d=0` codeword (`CONTEXT`), pairing scene-type colon `:` directly with codeword projection $\\kappa$, while `VAR-kappa` (`ϰ`) separates susceptibility.",
    ),
    "GR-lambda": (
        "Uppercase Lambda `Λ` (`U+039B`, `G_U = 0x1B`): cosmological constant $\\Lambda$, spectral eigenvalue matrix $\\Lambda$, von Mangoldt function $\\Lambda(n)$, and exterior algebra $\\Lambda^k V$",
        "Lowercase lambda `λ` (`U+03BB`, `G_U = 0x3B = ';'`): wavelength $\\lambda = c/\\nu$, Carmichael exponent $\\lambda_C(n)$ & Liouville $\\lambda_L(n)$ (`λ_C(n) - λ_L(n) = n <=> n prime`), magnetic flux linkage $\\lambda(i)$, and Church $\\lambda$-abstraction",
        "Pre-seam `XOR = 0x20`; `G_U(λ) = 0x3B = ';'` matches `LingCode` primary countercorrelational `COMPARE` (`;`), while SymPy spells `lamda` to evade Python's reserved keyword `lambda`.",
    ),
    "GR-mu": (
        "Uppercase Mu `Μ` (`U+039C`, `G_U = 0x1C` = `FS` file separator): common `upper()` target of both Greek `μ` (`U+03BC`) and SI micro sign `µ` (`U+00B5`)",
        "Lowercase mu `μ` (`U+03BC`, `G_U = 0x3C = '<'`): Moebius inversion $\\mu(n)$ (inverse to $\\zeta$), vacuum permeability $\\mu_0$, chemical potential $\\mu = \\partial G/\\partial N$, reduced mass $\\mu = mM/(m+M)$, and SI prefix micro `μ` (`10^{-6}`)",
        "Pre-seam `XOR = 0x20`; forms the non-invertible 3-carrier micro triangle (`U+00B5 µ`, `U+03BC μ`, C++ `U+0075 u` in `1us`), where `NFKC('µ') -> 'μ'` shifts `MathClass` from `N` to `A`.",
    ),
    "GR-nu": (
        "Uppercase Nu `Ν` (`U+039D`, `G_U = 0x1D` = `GS` group separator): Latin `'N'` homograph counterpart",
        "Lowercase nu `ν` (`U+03BD`, `G_U = 0x3D = '='`): radiation frequency $\\nu$ ($E = h\\nu$), $p$-adic valuation $\\nu_p(n)$ (Kummer carries $\\nu_p(\\binom{a+b}{a})$), weak composition $\\nu_r = \\alpha_r - 1$, kinematic viscosity $\\nu$, and stoichiometric coefficient $\\nu_i$",
        "Pre-seam `XOR = 0x20`; `G_U(ν) = 0x3D = '='` aligns frequency/valuation `ν` with raw coordinate equality `=`, while `0x1D` (`GS`) is the terminal XOR fold of both `COSINE` and `cosine`.",
    ),
    "GR-xi": (
        "Uppercase Xi `Ξ` (`U+039E`, `G_U = 0x1E` = `RS` record separator): grand canonical partition function $\\Xi$, Riemann completed $\\Xi(s)$, cascade baryon $\\Xi$, and `[7,4,3]` METHOD codeword `0x1E`",
        "Lowercase xi `ξ` (`U+03BE`, `G_U = 0x3E = '>'`): correlation length $\\xi$, extent of reaction $\\xi$ ($\\mathrm{d}n_i = \\nu_i\\,\\mathrm{d}\\xi$), transverse channel parameter $\\xi$, and coupling prime $\\xi = 59$",
        "Case-invariant `[7,4,3]` center `0x1E` (`Ξ=0x1E, s=0` $\\leftrightarrow$ `ξ=0x3E, s=6`), paired across `0x7F` with `'a'`/`Ρ` (`0x61`); `0x1E = '!' ^ '?'` is the silent punctuation codeword and `COSMOS` orthography-IPA square defect `0x20 ^ 0x3E = 0x1E`.",
    ),
    "GR-omicron": (
        "Uppercase Omicron `Ο` (`U+039F`, `G_U = 0x1F` = `US` unit separator): **15th-letter pre-seam ceiling** (`low5 = 11111_2 = 31`) and script-disambiguated homograph witness against Latin `'O'` (`0x4F`) & `'0'` (`0x30`)",
        "Lowercase omicron `ο` (`U+03BF`, `G_U = 0x3F = '?'`): pre-seam ceiling lowercase glyph (`0x3F - 0x1F = 0x3F ^ 0x1F = 0x20`) and homograph benchmark against Latin `'o'` (`0x6F`)",
        "**Exact Binary Seam Threshold**: `Ο/ο` (`U+039F/U+03BF`) is the last Greek pair with bit 5 clear in uppercase (`XOR = 0x20`, UTF-8 `CE 9F / CE BF`); the next letter `Π/π` (`U+03A0/U+03C0`) carries from bit 5 into bit 6 (`XOR = 0x60`, UTF-8 `CE A0 / CF 80`).",
    ),
    "GR-pi": (
        "Uppercase Pi `Π` (`U+03A0`, `G_U = 0x20 = ' '`, distinct from `U+220F ∏` N-ARY PRODUCT): multiplicative product aggregator $\\Pi_{i=1}^n$, `Pi_prod` prime-subset product, osmotic pressure $\\Pi$, and Legendre's 3rd elliptic integral $\\Pi$",
        "Lowercase pi `π` (`U+03C0`, `G_U = 0x40 = '@'`, co-hosted with `VAR-pi` `ϖ` `U+03D6`): Archimedes circle ratio $\\pi$, prime-counting function $\\pi(x)$, canonical momentum density $\\pi$, and `[7,4,3]` `0x00` coset partner",
        "**First Post-Seam Carry Pair**: `ord('π') - ord('Π') = 32`, yet **`0x40 ^ 0x20 = 0x60` (`96`)** because `Π` already has bit 5 = `1` (`0x20 = SP`) and carries into bit 6 (`@`), while both `Π` (`s=6`) and `π` (`s=7`) share case-invariant `[7,4,3]` center `0x00`.",
    ),
    "GR-rho": (
        "Uppercase Rho `Ρ` (`U+03A1`, `G_U = 0x21 = '!'`): Latin `'P'` (`0x50`) & Cyrillic `'Р'` (`U+0420`) visual homograph benchmark",
        "Lowercase rho `ρ` (`U+03C1`, `G_U = 0x41 = 'A'`, co-hosted with `VAR-rho` `ϱ` `U+03F1`): modular residue $\\rho = (br)\\bmod m$, quantum density matrix $\\rho$ ($\\rho \\ge 0, \\mathrm{Tr}\\,\\rho = 1$), charge/mass density $\\rho$, and UTF-8 byte-vs-scalar residual $\\rho = S \\oplus U$",
        "Post-seam case-invariant `[7,4,3]` center `0x61` (`Ρ=0x21='!', s=7` $\\leftrightarrow$ `ρ=0x41='A', s=6`, `XOR = 0x60`), shared directly with Latin `A/a` (`0x61`), while `VAR-rho` (`ϱ`) separates spectral radius $\\varrho(A)$.",
    ),
    "GR-sigma": (
        "Uppercase Sigma `Σ` (`U+03A3`, `G_U = 0x23 = '#'`, past reserved `U+03A2`, distinct from `U+2211 ∑`): additive summation $\\Sigma$, `Sigma_sum` subset sum, covariance matrix $\\Sigma$, alphabet $\\Sigma$, and shifted 7-bit `0x23` (`MOMENT`) codeword",
        "Lowercase medial `σ` (`U+03C3`, `G_U = 0x43 = 'C'`) & word-final `ς` (`U+03C2`, `G_U = 0x42 = 'B'`): Stefan-Boltzmann $\\sigma_{\\mathrm{SB}}$, Pauli matrices $\\sigma_{x,y,z}$, divisor sum $\\sigma_k(n)$, conductivity $\\sigma$, standard deviation $\\sigma$, and wall involution $\\sigma_w(x) = (2^w-1)\\oplus x$",
        "**Three-State Contextual & Post-Seam Split**: `G_U` jumps `+1` at `[n >= 18]` past unassigned `U+03A2`; `σ ^ Σ = 0x60` (`+32`), whereas word-final `ς` (`U+03C2`, opposite `U+03A2`) has `ς - Σ = 31` and **`ς ^ Σ = 0x61 = 'a'`** (`upper({σ, ς}) = Σ` is 2-to-1 non-invertible without word boundary).",
    ),
    "GR-tau": (
        "Uppercase Tau `Τ` (`U+03A4`, `G_U = 0x24 = '$'`): mechanical tension/traction header and `StateField` `$`-view (`0x24`) twin",
        "Lowercase tau `τ` (`U+03C4`, `G_U = 0x44 = 'D'`): divisor count $\\tau(n) = \\sum_{d\\mid n} 1$, proper time / relaxation lifetime $\\tau$, mechanical torque $\\tau$, Ramanujan $\\tau(n)$, and step-reversal involution $\\tau(x,d) = (x+d, -d)$",
        "Post-seam `XOR = 0x60` (`Τ=0x24='$', s=5, c=0x34` $\\leftrightarrow$ `τ=0x44='D', s=4, c=0x4C`); `LingCode` strictly separates arithmetic divisor count $\\tau(6)=4$ from kinetic lifetime $\\tau = 1/k$.",
    ),
    "GR-upsilon": (
        "Uppercase Upsilon `Υ` (`U+03A5`, `G_U = 0x25 = '%'`, plus `U+03D2 ϒ` hooked symbol): Latin `{U, V, W, Y}` historical divergence root, bottomonium $\\Upsilon$, and `StateField` `%`-view (`0x25`) twin",
        "Lowercase upsilon `υ` (`U+03C5`, `G_U = 0x45 = 'E'`): four-way Latin vowel/semivowel/consonant ancestor in `alphabet_encoding_return` and shifted 7-bit `0x45` (`AGENT`) codeword",
        "Post-seam `XOR = 0x60` (`0x25='%'` $\\leftrightarrow$ `0x45='E'`); anchors `alphabet_encoding_return` (`|K|=117`) by proving one historical root diverges into four non-collapsible modern roles `{LAT-U, LAT-V, LAT-W, LAT-Y}`.",
    ),
    "GR-phi": (
        "Uppercase Phi `Φ` (`U+03A6`, `G_U = 0x26 = '&'`): magnetic flux $\\Phi = \\int \\mathbf{B}\\cdot\\mathrm{d}\\mathbf{A}$, cyclotomic polynomial $\\Phi_n(X)$ (`X^n - 1 = \\prod_{d\\mid n}\\Phi_d(X)`), work function $\\Phi$, and Gaussian CDF $\\Phi(z)$",
        "Lowercase phi `φ` (`U+03C6`, `G_U = 0x46 = 'F'`, co-hosted with straight `VAR-phi` `ϕ` `U+03D5`): Euler totient $\\varphi(n) = \\deg\\Phi_n$, electrostatic scalar potential $\\varphi$, golden ratio $\\varphi$, and wave/gauge phase $\\phi$",
        "Post-seam case-invariant `[7,4,3]` center `0x66` (`Φ=0x26='&', s=7` $\\leftrightarrow$ `φ=0x46='F', s=6`, `XOR = 0x60`), shared with Latin `F/f` (`0x66`); `G_U(Φ) = 0x26 = '&'`, while ISO 80000-2 separates looped `φ` (`U+03C6`) from straight `ϕ` (`U+03D5`, `VAR-phi`).",
    ),
    "GR-chi": (
        "Uppercase Chi `Χ` (`U+03A7`, `G_U = 0x27 = '\\''`): Latin `'X'` homograph benchmark and chart-specific single-quote (`0x27`, 12-overtone centroid) 7-bit twin",
        "Lowercase chi `χ` (`U+03C7`, `G_U = 0x47 = 'G'`): Dirichlet/parity character $\\chi(x) = (-1)^x$, Euler characteristic $\\chi(M)$, electric/magnetic susceptibility $\\chi_{e,m}$, and indicator $\\chi_A$",
        "Post-seam case-invariant `[7,4,3]` center `0x07` (`Χ=0x27, s=6` $\\leftrightarrow$ `χ=0x47='G', s=7`, `XOR = 0x60`), paired across `0x7F` with `'x'` (`0x78`), locking `χ/Χ` directly to the `0x07 <-> 0x78` `LingCode` axis split.",
    ),
    "GR-psi": (
        "Uppercase Psi `Ψ` (`U+03A8`, `G_U = 0x28 = '('`): multiparticle quantum state $\\Psi$, polygamma/digamma header, and stream function $\\Psi$",
        "Lowercase psi `ψ` (`U+03C8`, `G_U = 0x48 = 'H'`): single-particle wavefunction $\\psi$, `psi` dyadic shift-and-append bijection $(x,b)\\mapsto 2x+b$, Chebyshev $\\psi(x) = \\sum_{p^k\\le x}\\ln p$, and corner-adjacency spinor",
        "Post-seam `XOR = 0x60` (`0x28='('` $\\leftrightarrow$ `0x48='H'`), pairing enclosure opener `'('` with parity-check `'H'`, while `{η, ψ}` (`0x37 ^ 0x48 = 0x7F`) forms an exact 7-bit complement pair in lowercase Greek.",
    ),
    "GR-omega": (
        "Uppercase Omega `Ω` (`U+03A9`, `G_U = 0x29 = ')'`, canonical target of `U+2126 Ω` OHM SIGN under NFC/NFD): upright SI unit ohm $\\mathrm{\\Omega}$, italic solid angle $\\Omega$, microcanonical multiplicity $\\Omega(E)$, sample/observable carrier $\\Omega$, and prime-factor multiplicity $\\Omega(n)$",
        "Lowercase omega `ω` (`U+03C9`, `G_U = 0x49 = 'I'`): angular frequency $\\omega = 2\\pi\\nu$, distinct-prime support $\\omega(n) = \\sum_{p\\mid n} 1$, symplectic/differential $k$-form $\\omega$, and primitive root of unity $\\omega_n$",
        "Terminal post-seam pair #24 (`XOR = 0x60`, `0x29=')'` $\\leftrightarrow$ `0x49='I'`); `Ω (0x03A9) + '&' (0x0026) = Ϗ (0x03CF)` (uppercase kai), `U+2126 Ω` canonically decomposes to `U+03A9 Ω` (`PRIMARY_STANDARDS`), and `{α, ζ, ω}` closes the `K_3` codeword triangle.",
    ),

    # --- 6 Unpaired Technical Greek Symbol Branches (`VAR-*`) ---
    "VAR-epsilon": (
        "No uppercase codepoint partner (`U = 0` singleton under `case_return`; parent `GR-epsilon` `Ε` `U+0395`)",
        "Lunate epsilon symbol `ϵ` (`U+03F5`, TeX `\\epsilon`): discrete `[7,4,3]` coset leader $\\epsilon(w)$, set membership stylization, or Levi-Civita tensor co-hosted beside analytic $\\varepsilon$ (`U+03B5`)",
        "`NFKC('ϵ') -> 'ε'` (`U+03B5`): compatibility folding + `casefold()` inflates `{Ε, ε, ϵ}` from `|H|=1` (`U=0`) to `|H|=3` (`U=2`).",
    ),
    "VAR-theta": (
        "No uppercase codepoint partner (`U = 0` singleton under `case_return`; parent `GR-theta` `Θ` `U+0398`)",
        "Curly theta symbol `ϑ` (`U+03D1`, TeX `\\vartheta`): Chebyshev prime sum $\\vartheta(x)$ and Jacobi theta $\\vartheta_3(z,\\tau)$ co-hosted beside geometric angle $\\theta$ (`U+03B8`)",
        "`NFKC('ϑ') -> 'θ'` (`U+03B8`): compatibility folding conflates function symbol `ϑ` with phase argument `θ` inside the same formula.",
    ),
    "VAR-kappa": (
        "No uppercase codepoint partner (`U = 0` singleton under `case_return`; parent `GR-kappa` `Κ` `U+039A`)",
        "Cursive kappa symbol `ϰ` (`U+03F0`, TeX `\\varkappa`): dielectric/magnetic susceptibility $\\varkappa(\\omega)$ co-hosted beside `[7,4,3]` codeword center $\\kappa(w)$ (`U+03BA`)",
        "`NFKC('ϰ') -> 'κ'` (`U+03BA`): compatibility folding overwrites constitutive response tensor `ϰ` with discrete Hamming center `κ`.",
    ),
    "VAR-pi": (
        "No uppercase codepoint partner (`U = 0` singleton under `case_return`; parent `GR-pi` `Π` `U+03A0`)",
        "Curly/lemniscate pi symbol `ϖ` (`U+03D6`, TeX `\\varpi`): longitude of perihelion $\\varpi$ or fluid vorticity/pressure parameter co-hosted beside circle constant $\\pi$ (`U+03C0`)",
        "`NFKC('ϖ') -> 'π'` (`U+03C0`): compatibility folding collapses dynamical orbital parameter `ϖ` onto transcendental constant `π`.",
    ),
    "VAR-rho": (
        "No uppercase codepoint partner (`U = 0` singleton under `case_return`; parent `GR-rho` `Ρ` `U+03A1`)",
        "Tailed rho symbol `ϱ` (`U+03F1`, TeX `\\varrho`): metric distance $\\varrho(x,y)$ or spectral radius $\\varrho(A)$ co-hosted beside modular residue/density $\\rho$ (`U+03C1`)",
        "`NFKC('ϱ') -> 'ρ'` (`U+03C1`): compatibility folding merges operator spectral radius `ϱ(A)` into modular residue `ρ`.",
    ),
    "VAR-phi": (
        "No uppercase codepoint partner (`U = 0` singleton under `case_return`; parent `GR-phi` `Φ` `U+03A6`)",
        "Straight phi symbol `ϕ` (`U+03D5`, TeX `\\phi`, `ISO 80000-2`): continuous wave/gauge phase $\\phi(t)$ co-hosted beside Euler totient $\\varphi(n)$ (`U+03C6`)",
        "`NFKC('ϕ') -> 'φ'` (`U+03C6`) and Python PEP-3131 `ast.parse('ϕ(t) + φ(n)')` silently merge two distinct functions into one AST identifier unless guarded.",
    ),
}


# =============================================================================
# 2. EIGHT CORPUS-WARRANTED MACRO-FIELDS (`FIELDS/01_RELATIONS .. 08_PHYSICS`)
# =============================================================================
# Right-scoped by the 16 codewords of `H = (0x55, 0x66, 0x78)`:
#   - Fields 01..07 occupy the 7 disjoint `wt-3 <-> wt-4` Fano complement pairs (`c ^ 0x7F`, d_H = 7);
#   - Field 08 (`08_PHYSICS`) occupies the `wt-0 <-> wt-7` (`0x00 <-> 0x7F`) vacuum/whole envelope
#     lifted to self-dual `[8,4,4]` (`C_8 = C_8^\perp`), housing all 20 constitutive physical scenes
#     across 5 internal physical sub-regimes (`8a..8e`).

FUNCTIONALITY_FIELDS_8: Tuple[Dict[str, Any], ...] = (
    # -------------------------------------------------------------------------
    # FIELD 01: RELATIONS
    # -------------------------------------------------------------------------
    {
        "field_num": 1,
        "field_id": "FIELD-01-RELATIONS",
        "dir_slug": "01_RELATIONS",
        "suite_short_name": "Field 01 · Relations",
        "short_title": "Relations, Incidence Cores, Joins, Elimination & Trajectory Return",
        "atlas_filename": "00_RELATIONS_ATLAS.md",
        "atlas_short_label": "Field 01 Atlas",
        "atlas_role_id": "ATLAS-FIELD-01-RELATIONS",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{rel}}",
        "forma_flow_wt3": ("0x52", "STATE `'R'` (bits `{1:WHAT, 3:WHO, 6:WHY}`)"),
        "forma_static_wt4": ("0x2D", "CAUSE `'-'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 5:HOW}`)"),
        "rosetta_wt3_connector": "`STATE` (`'R' = 0x52`, shared `[7,3,3]` core)",
        "rosetta_wt4_companion": "`CAUSE` (`'-' = 0x2D`, shared `[7,3,3]` core)",
        "counter_corollary_pair": "`WHAT (010) <-> WHICH (101)` (Relational Incidence vs. Projection Fiber)",
        "anchor_low7": 0x52,  # 'R'
        "seat844_idx": 1,
        "card_scene_ref": "interaction_constitution:join_projection_order",
        "rr_proof_families": (
            "Cartesian cleavage Box(R) = R + (J_F\\R) + (Box\\J_F) and split-exact sequence 0 -> ker(q;s) -> K <-> I -> 0",
            "Complete-graph K_7 relational incidence: C(7,2) = 21 binary edges and their [7,4,3] parity fibers",
            "Join-before-projection pi(R_1 |x| R_2) != pi(R_1) |x| pi(R_2), linear elimination, calibration coboundaries & feedforward",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{rel}}$: separates realized common-source incidence $R \subseteq \prod_i I_i$ from "
            r"impossible Cartesian box pairs $N(R) = (\prod_i I_i) \setminus R$, maintains join-before-projection "
            r"$\pi_{AC}(R_{AB} \bowtie R_{BC}) \subsetneq \pi_A(R_{AB}) \times \pi_C(R_{BC})$, and tracks telescoping calibration & feedforward coboundaries."
        ),
        "hosted_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:join_projection_order",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:finite_return",
            "magnetic:section_independent_calibration",
            "magnetic:nonlinear_feedforward_composes",
        ),
        "hosted_greek_ops": ("chi",),
        "peer_corpus_links": (
            "**Foundational Dossiers**: [`R/R_DOSSIER.md`](dossier://R/R_DOSSIER.md), [`RESIDUAL/RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md), [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md)",
            "**Symbolic Operators**: [`=` (`OP-EQUAL`)](dossier://OPERATORS/OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md), [`,` (`OP-COMMA`)](dossier://OPERATORS/OP_11_COMMA_TUPLE_JOIN_DOSSIER.md), [`:` (`OP-COLON`)](dossier://OPERATORS/OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md), [`;` (`OP-SEMICOLON`)](dossier://OPERATORS/OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md), [`//s` (`OP-NORM-SCENE`)](dossier://OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md)",
            "**Concept Dossiers**: [`SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md), [`INDEX_DOSSIER.md`](dossier://CONCEPTS/INDEX_DOSSIER.md), [`EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md), [`H_INCIDENCE_PAIR_RECONSTRUCTION`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md), [`AT_REST_NON_CURVATURE`](dossier://CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md), [`SLICE_LIFECYCLE`](dossier://CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md)",
            "**Standalone Demonstrator**: [`sensor_calibration_permutation_tomography.py`](dossier://demonstrators/sensor_calibration_permutation_tomography.py) (`420`-state noncommutative Pasch-trade association scheme, $[A_1, A_2] = A_6 - A_7 \\ne 0$, & PRCT increasing permutations)",
        ),
        "role_files": (
            ("LAT-I", "LAT_I_DOSSIER.md", "LAT-I (i/I)"),
            ("LAT-J", "LAT_J_DOSSIER.md", "LAT-J (j/J)"),
            ("LAT-K", "LAT_K_DOSSIER.md", "LAT-K (k/K)"),
            ("LAT-O", "LAT_O_DOSSIER.md", "LAT-O (o/O)"),
            ("LAT-R", "LAT_R_DOSSIER.md", "LAT-R (r/R)"),
            ("LAT-Y", "LAT_Y_DOSSIER.md", "LAT-Y (y/Y)"),
            ("GR-xi", "GR_14_XI_DOSSIER.md", "GR-14 (ξ/Ξ)"),
            ("GR-chi", "GR_22_CHI_DOSSIER.md", "GR-22 (χ/Χ)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "`LAT-I` (`i/I` joint intersection) $\\leftrightarrow$ `GR-xi` (`ξ/Ξ` transverse channel) + `LAT-A`",
                "`admission_joint_parameters` (`|K|=4`)",
                "Channel $a$ merges $\\{0,1\\},\\{2,3\\}$ while transverse channel $b$ (`GR-xi`) merges $\\{0,3\\},\\{1,2\\}$; their intersection (`LAT-I`) resolves all $4$ states (`|H(\\Omega)| = 1`).",
            ),
            (
                "`LAT-J` (`j/J` relational join $\\bowtie$) $\\leftrightarrow$ `LAT-O` (`o/O` projection image & orbit)",
                "`join_projection_order` (`|K|=5`)",
                "Projecting marginals before joining fabricates phantom pairs ($\\pi(R_1)\\bowtie\\pi(R_2) \\supsetneq \\pi(R_1\\bowtie R_2)$); common-source incidence on $K$ eliminates false joins.",
            ),
            (
                "`LAT-K` (`k/K` kernel $\\ker(z_1+z_2)$) $\\leftrightarrow$ `LAT-B` (`b/B` bridge elimination)",
                "`linear_elimination` (`|K|=25`)",
                "Scalar sum $z_1 + z_2$ annihilates the $5$-state anti-diagonal kernel $\\{(z,-z)\\}$; retaining $z_1$ splits every sum fiber to a singleton.",
            ),
            (
                "`LAT-R` (`r/R` relational return) $\\leftrightarrow$ `LAT-Y` (`y/Y` staggered yield) $\\leftrightarrow$ `GR-chi` (`χ/Χ` parity character)",
                "`finite_return` (`|K|=5`), `section_independent_calibration` (`|K|=32`), `nonlinear_feedforward_composes` (`|K|=30`)",
                "Staggered yield $a$ and return $b$ alternate holds across $k \\mapsto k+1$, `GR-chi` ($\\chi(x)=(-1)^x$) separates even/odd steps, and outer calibration $\\Delta(s_0,s_2) = s_2 - s_0$ telescopes intermediate $s_1$.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 02 (`02_LOGIC_AND_COMPOSITION`)**: Kernel inclusion $\\mathrm{Eq}(p) \\subseteq \\mathrm{Eq}(q)$ induces the adjoint quantifier triple $\\exists_p \\dashv p^* \\dashv \\forall_p$ and the $2^{12}=4096$ Formal Concept Lattice.",
            "To **Field 06 (`06_DESCRIPTION`)**: Relational horizon fibers $H(x; J)$ and relative complement $E(x; J)$ satisfy $U(x; J) + E(x; J) = \\lvert K\\rvert - \\lvert H(x; \\Omega)\\rvert$ in PRCT tomography.",
            "To **Field 07 (`07_LINGCODE`)**: `'R'` (`0x52`) and `'-'` (`0x2D`) sit in both standard and shifted 7-bit `[7,4,3]` charts, anchoring `.lico` forward route `--` and `rX <-> xR` return serialization.",
            "To **Field 08 (`08_PHYSICS`)**: `LAT-K` ($k_B$) and `LAT-R` ($R_{\\mathrm{gas}} = N_A k_B, R_\\infty$) couple statistical mechanics to atomic spectroscopy.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 02: LOGIC AND COMPOSITION
    # -------------------------------------------------------------------------
    {
        "field_num": 2,
        "field_id": "FIELD-02-LOGIC-AND-COMPOSITION",
        "dir_slug": "02_LOGIC_AND_COMPOSITION",
        "suite_short_name": "Field 02 · Logic & Composition",
        "short_title": "Boolean Connectives, Overlap Pullbacks, Adjoint Modalities & Carrier-Relative Exclusion",
        "atlas_filename": "00_LOGIC_AND_COMPOSITION_ATLAS.md",
        "atlas_short_label": "Field 02 Atlas",
        "atlas_role_id": "ATLAS-FIELD-02-LOGIC-AND-COMPOSITION",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{log}}",
        "forma_flow_wt3": ("0x2A", "FRAME `'*'` (bits `{1:WHAT, 3:WHO, 5:HOW}`)"),
        "forma_static_wt4": ("0x55", "LENS `'U'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 6:WHY}`)"),
        "rosetta_wt3_connector": "`FRAME` (`'*' = 0x2A`, multiplicative/intersection frame)",
        "rosetta_wt4_companion": "`LENS` (`'U' = 0x55`, alternating parity mask `01010101`)",
        "counter_corollary_pair": "`WHO (111) <-> NOW (000)` (Self-Reference Fixed Point $\\mathrm{cor}^2 = \\mathrm{cor}$ vs. Null Origin)",
        "anchor_low7": 0x2A,  # '*'
        "seat844_idx": 2,
        "card_scene_ref": "interaction_constitution:empty_source_not_zero",
        "rr_proof_families": (
            "Pullback overlap identity wt(u) + wt(v) - wt(u^v) = 2*wt(u&v) and relational composition",
            "254 + 2 = 256 three-input Boolean exclusion field and 16-function [8,4,4] NOR route-preserving coset",
            "K_6 15-edge Boolean torsor, X^i N^j OR word modulation, and finite idempotent self-reference (cor^2 = cor)",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{log}}$: separates four distinct negative/zero states (`empty root fiber`, `undefined reciprocal`, "
            r"`excluded domain`, `balanced 0`), distinguishes annihilated projection ($P_X R P_X$) from complementary-block restriction ($E_X R E_X$), "
            r"and closes Boolean XOR differences through the carry/overlap bow $u + v = (u \oplus v) + 2(u \mathbin{\&} v)$."
        ),
        "hosted_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:action_coefficient_return",
        ),
        "hosted_greek_ops": (
            "Delta",
            "Iota_incidence",
            "Gamma_overlap",
            "Eta_unit",
        ),
        "peer_corpus_links": (
            "**Presentation Logic Suite**: [`PRES_15` (`WITH / AND`)](dossier://PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md), [`PRES_16` (`Not / Unresolved`)](dossier://PRESENTATION/PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md), [`PRES_17` (`WHETHER / OR`)](dossier://PRESENTATION/PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md), [`PRES_19` (`Mutual Blocking to Zero`)](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md)",
            "**Symbolic Operators**: [`()` (`OP-PAREN`)](dossier://OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md), [`&` (`OP-AMPERSAND`)](dossier://OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md), [`^` (`OP-CARET`)](dossier://OPERATORS/OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md), [`|` (`OP-PIPE`)](dossier://OPERATORS/OP_16_PIPE_OR_DIVIDES_CONDITION_DOSSIER.md), [`!` (`OP-BANG`)](dossier://OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md), [`?` (`OP-QUESTION`)](dossier://OPERATORS/OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md), [`<` (`OP-LT`)](dossier://OPERATORS/OP_14_LT_ORDER_BRA_DOSSIER.md), [`>` (`OP-GT`)](dossier://OPERATORS/OP_15_GT_ORDER_KET_DOSSIER.md)",
            "**Concept Dossiers**: [`IMPLICATION_4096_AND_COMPLETION`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) (`2^{12}=4096` FCA & `16`-rule Duquenne-Guigues basis), [`DTT_TOPOS_AUGMENTATION`](dossier://CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md)",
        ),
        "role_files": (
            ("LAT-B", "LAT_B_DOSSIER.md", "LAT-B (b/B)"),
            ("LAT-N", "LAT_N_DOSSIER.md", "LAT-N (n/N)"),
            ("GR-gamma", "GR_03_GAMMA_DOSSIER.md", "GR-03 (γ/Γ)"),
            ("GR-delta", "GR_04_DELTA_DOSSIER.md", "GR-04 (δ/Δ)"),
            ("GR-eta", "GR_07_ETA_DOSSIER.md", "GR-07 (η/Η)"),
            ("GR-iota", "GR_09_IOTA_DOSSIER.md", "GR-09 (ι/Ι)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "`LAT-N` (`n/N` 4-way exclusion & `'N'`-modulation) $\\leftrightarrow$ `GR-eta` (`η/Η` `Eta_unit` two's/ones'-complement wall)",
                "`empty_source_not_zero` (`|K|=5`) + `Eta_unit` (`|K|=62`)",
                "Coarse boolean `False` conflates empty root set, division-by-zero, and excluded domain (`LAT-N`), while `Eta_unit` separates $(-x)\\bmod 2^w$ from ones'-complement wall $(2^w-1)\\oplus x$.",
            ),
            (
                "`GR-delta` (`δ/Δ` `Delta` coboundary & solvability bifurcation) $\\leftrightarrow$ `GR-theta` (`Theta_total`)",
                "`action_coefficient_return` (`|K|=54`) + `Delta` (`|K|=27`)",
                "At $m x + k q = u$, $m=0$ bifurcates into `'all-real'` ($u=kq$) vs. `'empty'` ($u\\ne kq$); cycle coboundary $(b-a,c-b,a-c)$ pairs with $a+b+c$ via $3a = (a+b+c)-(b-a)+(a-c)$.",
            ),
            (
                "`GR-gamma` (`γ/Γ` `Gamma_overlap` $2\\,\\mathrm{wt}(x\\mathbin{\\&}y)$) $\\leftrightarrow$ `GR-iota` (`ι/Ι` `Iota_incidence` $x\\mathbin{\\&}y$ vs. $\\mathrm{wt}(x\\cup y)$)",
                "Weight-and-overlap identity (`|K|=256`) + `LAT-B` Boolean carrier",
                "$\\mathrm{wt}(x) + \\mathrm{wt}(y) - \\mathrm{wt}(x \\oplus y) = 2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ retains the exact bitwise carry overlap dropped by pure XOR.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 03 (`03_ARITHMETIC`)**: Bitwise carry overlap $o = x \\mathbin{\\&} y$ connects XOR $d = x \\oplus y$ with integer addition $x + y = d + 2o$ and cyclotomic factor product $\\Pi(x)\\Pi(y) = \\Pi(d)\\Pi(o)^2$.",
            "To **Field 07 (`07_LINGCODE`)**: On `{AND, NAND, OR, NOR, XOR, XNOR}`, spelling operators `'X'` (`+0x58`, `+0001`) and `'N'` (`+0x4E`, `+1111`) commute homomorphically on $\\mathbb{F}_2^4$ truth tables (`w_{ij} = X^i N^j OR`).",
            "To **Field 08 (`08_PHYSICS`)**: `GR-gamma` also characterizes `energy_coercive_bound` ($q^2 + 2(E_{\\mathrm{extra}}+W)/\\gamma$) and `GR-iota` characterizes `port_dual_transport` current scaling.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 03: ARITHMETIC
    # -------------------------------------------------------------------------
    {
        "field_num": 3,
        "field_id": "FIELD-03-ARITHMETIC",
        "dir_slug": "03_ARITHMETIC",
        "suite_short_name": "Field 03 · Arithmetic",
        "short_title": "Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion",
        "atlas_filename": "00_ARITHMETIC_ATLAS.md",
        "atlas_short_label": "Field 03 Atlas",
        "atlas_role_id": "ATLAS-FIELD-03-ARITHMETIC",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{arith}}",
        "forma_flow_wt3": ("0x34", "EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`)"),
        "forma_static_wt4": ("0x4B", "PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`)"),
        "rosetta_wt3_connector": "`OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core)",
        "rosetta_wt4_companion": "`ACTION` (`'K' = 0x4B`, floor-step kernel $\\kappa_m$ shared `[7,3,3]` core)",
        "counter_corollary_pair": "`WHEN (100) <-> HOW (011)` (Additive Step Count vs. Multiplicative Sieve Factorization)",
        "anchor_low7": 0x34,  # '4' / delta
        "seat844_idx": 3,
        "card_scene_ref": "interaction_constitution:passive_storage_balance",
        "rr_proof_families": (
            "OneObjectWindow (g(n) = floor(bn/m), r(n) = bn - m*g(n), 2.5D (T,D) window & P1/P2/P3 bijections)",
            "Carmichael vs Liouville primality witness (lambda_C(n) - lambda_L(n) = n <=> n prime; S(B)=S(4)=111 vs P(B)=9009 != 111)",
            "Exact Singer-Vieta Galois trace Tr(OMNI) = 32 = 2^5, Bockstein p-torsion, and Collatz seam-carry determination",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{arith}}$: derives quotient $g(n) = \lfloor b n / m \rfloor$ and remainder $r(n) = b n - m g(n)$ "
            r"from a single multiple-counting bound without primitive `mod`/`floor`, inverts divisor cumulation $\zeta$ by "
            r"Möbius $\mu$, and separates additive co-aliases ($\Sigma(B)=\Sigma(4)=111$) by unique prime factorization ($\Pi(B)=9009 \ne 111$)."
        ),
        "hosted_scenes": (),
        "hosted_greek_ops": (
            "Phi",
            "phi",
            "zeta",
            "mu",
            "lambda",
            "tau",
            "omega",
            "nu_p",
            "rho",
            "Pi_prod",
            "Sigma_sum",
        ),
        "peer_corpus_links": (
            "**Foundational Dossiers**: [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md) (`P1/P2/P3` one-object projections & `H^T = QK = SDK`), [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md)",
            "**Symbolic Operators**: [`-` (`OP-MINUS`)](dossier://OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md), [`+` (`OP-PLUS`)](dossier://OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md), [`*` (`OP-STAR`)](dossier://OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md), [`/` (`OP-SLASH`)](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md), [`%` (`OP-PERCENT`)](dossier://OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md)",
            "**Concept Dossiers**: [`GENERAL_CONTINUATION`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md), [`LINEAR_AND_ARITHMETIC_CONSTRUCTS`](dossier://CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md), [`EXP_ZETA_MOBIUS_DOSSIER.md`](dossier://CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md), [`LOG_DOSSIER.md`](dossier://CONCEPTS/LOG_DOSSIER.md), [`PI_DOSSIER.md`](dossier://CONCEPTS/PI_DOSSIER.md)",
            "**Standalone Demonstrators**: [`prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py), [`collatz_seam_carry_and_horizon_bit.py`](dossier://demonstrators/collatz_seam_carry_and_horizon_bit.py), [`integer_lattice_torsion_solver.py`](dossier://demonstrators/integer_lattice_torsion_solver.py), [`coalescing_nodes_divided_differences.py`](dossier://demonstrators/coalescing_nodes_divided_differences.py)",
        ),
        "role_files": (
            ("LAT-P", "LAT_P_DOSSIER.md", "LAT-P (p/P)"),
            ("LAT-Q", "LAT_Q_DOSSIER.md", "LAT-Q (q/Q)"),
            ("GR-zeta", "GR_06_ZETA_DOSSIER.md", "GR-06 (ζ/Ζ)"),
            ("GR-mu", "GR_12_MU_DOSSIER.md", "GR-12 (μ/Μ)"),
            ("GR-nu", "GR_13_NU_DOSSIER.md", "GR-13 (ν/Ν)"),
            ("GR-pi", "GR_16_PI_DOSSIER.md", "GR-16 (π/Π)"),
            ("GR-rho", "GR_17_RHO_DOSSIER.md", "GR-17 (ρ/Ρ)"),
            ("GR-tau", "GR_19_TAU_DOSSIER.md", "GR-19 (τ/Τ)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "`LAT-Q` (`q/Q` floor quotient $\\lfloor br/m \\rfloor$) $\\leftrightarrow$ `GR-rho` (`ρ/Ρ` `rho` residue $(br)\\bmod m$)",
                "`OneObjectWindow` `(m, b)` + `rho` (`|K|=112`)",
                "Jointly $(\\lfloor br/m\\rfloor, (br)\\bmod m)$ reconstruct $br = m\\lfloor br/m\\rfloor + ((br)\\bmod m)$ without primitive `mod`, while absorber $r=0$ pools all $21$ pairs $(b,m)$.",
            ),
            (
                "`GR-zeta` (`ζ/Ζ` divisor cumulation $\\zeta$) $\\leftrightarrow$ `GR-mu` (`μ/Μ` Möbius exactification $\\mu$)",
                "`zeta` (`|K|=16`) $\\leftrightarrow$ `mu` (`|K|=16`)",
                "$C(n) = \\sum_{d\\mid n} E(d) \\iff E(n) = \\sum_{d\\mid n} \\mu(n/d) C(d)$: $\\mu \\in \\{-1,0,+1\\}$ annihilates square-divisible quotients and closes equal-totient fibers $\\varphi \\in \\{4\\}$ to singletons.",
            ),
            (
                "`LAT-P` (`p/P` primes, `PrimeIdeal` splitting & Euler mass $M(S)$) $\\leftrightarrow$ `GR-pi` (`π/Π` `Pi_prod` $\\prod p_j$) $\\leftrightarrow$ `GR-Sigma_sum` ($\\sum p_j$)",
                "`Pi_prod` (`|K|=16`), `Sigma_sum` (`|K|=16`), Euler Mass $M(S) = \\prod \\frac{p}{p-1}$ & Dedekind-Kummer Splitting",
                "Additive subset sum collides at $2+3=5$, $2+5=7$, and $\\Sigma(B)=\\Sigma(4)=X^2+X+1$, whereas factor product separates $6\\ne 5$, $10\\ne 7$, $\\Pi(B)=9009\\ne 111$; top-prime peeling on $M(S)=N/D$ recovers $S$ uniquely ($M(\\{3,7,11,13,37\\})=37037/17280$), and Frobenius idempotents on $\\mathbb{Z}_K$ split essential index divisors ($p=2$ in $x^3+x^2-2x+8$).",
            ),
            (
                "`GR-nu` (`ν/Ν` $p$-adic valuation $\\nu_p(\\Phi_n(b))$) $\\leftrightarrow$ `GR-tau` (`τ/Τ` divisor count $\\tau(n)$) + `lambda` (`T(n,k)` census) / `omega`",
                "`nu_p` (`|K|=72`), `tau` (`|K|=24`), Unit-Group Census $T(n,k)$ & Prime-Delta $D(p,k)$",
                "Cyclotomic valuations $\\nu_p(\\Phi_n(b))$ satisfy weighted wall incidence with sharp floor $\\omega(b^6-1)\\ge 4$ ($b\\ge 4$), $\\tau(q^r-q)=\\frac{q^r-1}{q-1}-r$ isolates $(q,r)\\in\\{(2,3),(13,2),(25,2)\\}$, unit-order census $T(n,k)$ forbids $(0,1)$ transitions ($k\\ge 2$), and $D(p,k)=(p-k)-\\varphi(k)[k\\mid p-1]$ sums to $(p-1)(p-2)/2$.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 04 (`04_NUMERALS_AND_CODES`)**: At $X = b = 10, n = 6$, cyclotomic factors $(\\Phi_1,\\Phi_2,\\Phi_3,\\Phi_6) = (9,11,111,91)$ multiply to the decimal reptend wall $999{,}999 = 7 \\times 142{,}857$.",
            "To **Field 05 (`05_NOTATION`)**: `GR-mu` (`μ` `U+03BC`) bridges number-theoretic Möbius $\\mu(n)$ to SI micro (`U+00B5 µ` / `1us`) via explicit field-tagged `LingCode` occurrences.",
            "To **Field 08 (`08_PHYSICS`)**: `LAT-P` ($P = ef$), `LAT-Q` ($\\frac{1}{2}(q^2+p^2)$), `GR-zeta` (RLC damping), `GR-mu` ($\\mu_0$ & chemical potential), `GR-nu` (`atomic_dependencies` $E=h\\nu$), `GR-pi` (`cosmological_units`), `GR-rho` (`quantum_gram_bound`), and `GR-tau` (`port_dual_transport`) retain their full constitutive physics scenes.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 04: NUMERALS AND CODES
    # -------------------------------------------------------------------------
    {
        "field_num": 4,
        "field_id": "FIELD-04-NUMERALS-AND-CODES",
        "dir_slug": "04_NUMERALS_AND_CODES",
        "suite_short_name": "Field 04 · Numerals & Codes",
        "short_title": "Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$",
        "atlas_filename": "00_NUMERALS_AND_CODES_ATLAS.md",
        "atlas_short_label": "Field 04 Atlas",
        "atlas_role_id": "ATLAS-FIELD-04-NUMERALS-AND-CODES",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{code}}",
        "forma_flow_wt3": ("0x19", "SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`)"),
        "forma_static_wt4": ("0x66", "SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`)"),
        "rosetta_wt3_connector": "`PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core)",
        "rosetta_wt4_companion": "`INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core)",
        "counter_corollary_pair": "`WHERE (001) <-> WHY (110)` (Codeword Locus $\\kappa(w)$ vs. Syndrome Coset Leader $\\epsilon(w)$)",
        "anchor_low7": 0x66,  # 'f'
        "seat844_idx": 4,
        "card_scene_ref": "interaction_constitution:port_dual_transport",
        "rr_proof_families": (
            "Six-face [7,4,3] uniqueness (2^r = r + 5 => r = 3; 4/7 column-weight equals code rate)",
            "Exact sequence 0 -> ker B -> ker H_vec -> ker H_proj -> 0 over F_q^r (coinciding iff q = 2) and spatial hex H=3E6D2A, V=7159FB",
            "Shifted 7-bit BF16/F16 Protocol (c(b) = 8b + p(b), Cov(b,p)=0, R^2 = 5440/5461) & [8,4,4]->[1] parity-extension tower",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{code}}$: factors $\mathbb{F}_2^7$ orthogonally into $16 \times 8 = 128$ via nearest codeword "
            r"$\kappa(w) \in \ker H$ and coset leader $\epsilon(w)$ (`|N(R)| = 0`), tracks nonlinear section carry "
            r"$\kappa(a,b) = e(a)\oplus e(b)\oplus e(a\oplus b)$ vs. unique shift-equivariant linear section $q_{\mathrm{sec}}$, "
            r"and separates projective from vector parity codes for $q > 2$."
        ),
        "hosted_scenes": (),
        "hosted_greek_ops": (
            "epsilon",
            "kappa",
            "psi",
        ),
        "peer_corpus_links": (
            "**Numerals Suite (`13` Files)**: [`NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](dossier://NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md), [`DIGIT-0`..`DIGIT-9`](dossier://NUMERALS/README.md), [`NUM_10` (`Hex 0..F / G`)](dossier://NUMERALS/NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md), [`NUM_11` (`Reptend 142857`)](dossier://NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md)",
            "**Concepts & Operators**: [`GF_DOSSIER.md`](dossier://CONCEPTS/GF_DOSSIER.md), [`FOURIER_WALSH_TRIG_DOSSIER.md`](dossier://CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md), [`.` (`OP-DOT`)](dossier://OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md)",
            "**Standalone Demonstrators**: [`spectral_deconvolution_and_secded_stream.py`](dossier://demonstrators/spectral_deconvolution_and_secded_stream.py), [`lossless_bf16_weight_compression.py`](dossier://demonstrators/lossless_bf16_weight_compression.py), [`multiply_free_quantized_matmul.py`](dossier://demonstrators/multiply_free_quantized_matmul.py)",
        ),
        "role_files": (
            ("LAT-F", "LAT_F_DOSSIER.md", "LAT-F (f/F)"),
            ("LAT-G", "LAT_G_DOSSIER.md", "LAT-G (g/G)"),
            ("LAT-W", "LAT_W_DOSSIER.md", "LAT-W (w/W)"),
            ("GR-epsilon", "GR_05_EPSILON_DOSSIER.md", "GR-05 (ε/Ε)"),
            ("GR-kappa", "GR_10_KAPPA_DOSSIER.md", "GR-10 (κ/Κ)"),
            ("GR-psi", "GR_23_PSI_DOSSIER.md", "GR-23 (ψ/Ψ)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "`GR-kappa` (`κ/Κ` codeword center $\\kappa(w)$) $\\leftrightarrow$ `GR-epsilon` (`ε/Ε` coset leader $\\epsilon(w)$)",
                "`kappa` (`|K|=128`) $\\leftrightarrow$ `epsilon` (`|K|=128`)",
                "Every $w \\in \\mathbb{F}_2^7$ decomposes uniquely as $w = \\kappa(w) \\oplus \\epsilon(w)$ ($16$ balls of size $8$ transverse to $8$ syndrome cosets of size $16$, $\\lvert N(R)\\rvert = 0$).",
            ),
            (
                "`LAT-F` (`f/F` hex ceiling `15` & $\\mathbb{F}_q$) $\\leftrightarrow$ `LAT-G` (`g/G` generator matrix $G$ & 16th-slot `'G'`)",
                "`123456789ABCDEF{0|G}` + Spatial Hex",
                "`'A'..'F'` carry defined hex values `10..15` (generated as negative mod-16 flows between `142857` digits), whereas `'G'` vs. `'0'` at index `15` separates ordinal seat from numeral value.",
            ),
            (
                "`LAT-W` (`w/W` Hamming weight $\\mathrm{wt}$ & `[8,4,4]` parity lift) $\\leftrightarrow$ `GR-psi` (`ψ/Ψ` `psi` dyadic append $2x+b$)",
                "`psi` (`|K|=16`) + `[8,4,4]` `RM(1,3)` Walsh Spectrum",
                "Dyadic shift $2x+b$ builds binary words bit-by-bit (`U=0`), while Walsh transform $(-1)^{u\\cdot w}$ maps `[7,4,3]` `(1,7,7,1)` onto `[7,3,4]` `(1,0,7,0)` (`MacWilliams`).",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 06 (`06_DESCRIPTION`)**: Appending `LAT-W` parity bit $p_8 = \\mathrm{wt}(v)\\bmod 2$ lifts `[7,4,3]` to self-dual `[8,4,4]`.",
            "To **Field 07 (`07_LINGCODE`)**: In Base16 ASCII, only nibbles `A` (`0x0A <-> 'A'`) and `E` (`0x0E <-> 'E'`) have $H_{\\mathrm{std}}$-null embedding difference `0x4B` (`'K'`).",
            "To **Field 08 (`08_PHYSICS`)**: `LAT-F` (`port_dual_transport`), `LAT-G` (gauge transport & passive storage), `LAT-W` (`thermochemical_sign`), `GR-epsilon` ($\\varepsilon_0$), `GR-kappa` (thermal conductivity), and `GR-psi` (`quantum_context_return`) retain all physical laws.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 05: NOTATION
    # -------------------------------------------------------------------------
    {
        "field_num": 5,
        "field_id": "FIELD-05-NOTATION",
        "dir_slug": "05_NOTATION",
        "suite_short_name": "Field 05 · Notation",
        "short_title": "2D Spatial Grammar, SI/ISO Case-Space Metrology (`ms/Ms/m s`), `MathClass-15`, MathML3 & UTF-8 Seams",
        "atlas_filename": "00_NOTATION_ATLAS.md",
        "atlas_short_label": "Field 05 Atlas",
        "atlas_role_id": "ATLAS-FIELD-05-NOTATION",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{not}}",
        "forma_flow_wt3": ("0x61", "FORM `'a'` / `Ρ` (bits `{0:WHERE, 5:HOW, 6:WHY}`)"),
        "forma_static_wt4": ("0x1E", "METHOD `Ξ` (bits `{1:WHAT, 2:WHEN, 3:WHO, 4:WHICH}`)"),
        "rosetta_wt3_connector": "`FORM` (`'a' = 0x61`, shared Latin/Greek case-invariant center)",
        "rosetta_wt4_companion": "`METHOD` (`0x1E = Ξ = '!' ^ '?'`, silent terminal punctuation codeword)",
        "counter_corollary_pair": "`WHAT (010) <-> WHICH (101)` (Surface Glyph/Byte Carrier vs. Dimensional/Operator Grammar)",
        "anchor_low7": 0x61,  # 'a'
        "seat844_idx": 5,
        "card_scene_ref": "magnetic:common_reference_return",
        "rr_proof_families": (
            "RFC 20 8x16 ASCII aperture, Unicode MathClass-15 (2,763 mathematical characters), and omitted-codepoint carrier tracking",
            "SI Brochure v4.01 & NIST SP 811 / ISO 80000-2 metrology (ms/Ms/m s/M s square, 6 opposite-case SI prefix pairs, u/mu micro triplet)",
            "MathML3 invisible operators U+2061..2064 (B, U, H(S)) recovery via ker = {0, 0x41} and U+2044 fraction slash",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{not}}$: proves raw case/space bytes (`0x20`) and Unicode compatibility folds (`NFKC`) "
            r"cannot be evaluated without their 2D spatial displacement, typeface posture (italic variable vs. upright "
            r"unit/constant vs. bold tensor), SI prefix-attachment grammar, and UTF-8 continuation invariants."
        ),
        "hosted_scenes": (
            "magnetic:common_reference_return",
            "magnetic:magnetic_absolute_scale_return",
        ),
        "hosted_greek_ops": (),
        "peer_corpus_links": (
            "**Foundational & Spatial Grammar**: [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md), [`PRES_01`..`PRES_05` (5 Spatial Displacements)](dossier://PRESENTATION/README.md), [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md), [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md), [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md)",
            "**Four ISO Standards Dossiers**: [`ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION`](dossier://CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md), [`MATHML_PRESENTATION_AND_CONTENT`](dossier://CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md), [`X3D_SCENE_GRAPH`](dossier://CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md), [`STEP_BREP_TOPOLOGY`](dossier://CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md)",
            "**Standalone Demonstrator**: [`unicode_math_homograph_sanitizer.py`](dossier://demonstrators/unicode_math_homograph_sanitizer.py) (UTF-8 `1B/B` `EpochInverse`, `VAR-*` AST guard, SI `ms/Ms/m s/M s` square, `U+2061..2064` recovery & `LingCode` calibration)",
        ),
        "role_files": (
            ("LAT-D", "LAT_D_DOSSIER.md", "LAT-D (d/D)"),
            ("LAT-M", "LAT_M_DOSSIER.md", "LAT-M (m/M)"),
            ("LAT-V", "LAT_V_DOSSIER.md", "LAT-V (v/V)"),
            ("GR-omicron", "GR_15_OMICRON_DOSSIER.md", "GR-15 (ο/Ο)"),
            ("VAR-epsilon", "VAR_TECHNICAL_BRANCHES_DOSSIER.md", "VAR-* (6 Variants & ς)"),
        ),
        "extra_var_roles": (
            "VAR-theta",
            "VAR-kappa",
            "VAR-pi",
            "VAR-rho",
            "VAR-phi",
        ),
        "juxtaposed_dualities": (
            (
                "`LAT-M` (`m/M` milli/metre vs. mega/molar) $\\leftrightarrow$ Space `0x20` (`ms, Ms, m s, M s`)",
                "SI Brochure v4.01 Case-Space Square",
                "Case toggle (`m <-> M`) and space insertion (`SP = 0x20`) share raw byte `0x20`, making `Ms` ($10^6\\,\\mathrm{s}$) and `m s` ($\\mathrm{m}\\cdot\\mathrm{s}$) co-alias on `(F=62, H=6, c=30)` despite quotient $10^{-6}\\,\\mathrm{m}$, while standalone `M s` is invalid.",
            ),
            (
                "`GR-omicron` (`ο/Ο` `U+039F/03BF`) $\\leftrightarrow$ `VAR-*` (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ` + `ς`)",
                "`alphabet_encoding_return` (`|K|=117`) + UTF-8 Homograph & `NFKC` Guard",
                "`GR-omicron` marks the exact 15th-letter pre-seam ceiling (`XOR = 0x20`) and script-separates Greek `ο/Ο` from Latin `o/O` & `0`, while `VAR-*` (`U=0` caseless singletons) block `NFKC` `1 -> 3` intra-formula operator collapse.",
            ),
            (
                "`LAT-V` (`v/V` differential datum & fourfold V-vertex) $\\leftrightarrow$ `LAT-D` (`d/D` upright `d` vs. $d=3/D=3$)",
                "`common_reference_return` (`|K|=125`), `magnetic_absolute_scale_return` (`|K|=81`)",
                "Differential voltage `signal - reference - path` annihilates the 2D common-mode plane, while at the $dv=0$ V-vertex (`'.' ^ 'Q' = 0x7F`, `'V' ^ ')' = 0x7F`) dynamic current nulls out unless static datum `(C,L,r)` is retained.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 06 (`06_DESCRIPTION`)**: Five 2D spatial displacements (`Adjacency`, `Vinculum`, `Superscript`, `Subscript`, `Enclosure`) map onto the `1 + 3 + 4 + 4 + 3 + 1 = 16` `[8,4,4]` operator-limit partition.",
            "To **Field 07 (`07_LINGCODE`)**. Compare `cos x`, `cos\u2061x` and `cosx`. The middle expression contains U+2061. For a three-byte UTF-8 scalar c, let B be the prefix after removing k low bits, U the low seven bits of the XOR of its bytes and H the standard syndrome of its low seven scalar bits. At k = 6, B and U already suffice. At k = 7, U+2061 and U+2020 coincide in B and U. Their XOR is 0x41, with syndrome 6. At k = 9 the changes preserving B and U are generated by 0x41, 0x82 and 0x104. Each toggles matching positions of the last two bytes. Their syndromes 6, 2 and 3 are independent over the binary field. All eight candidates are therefore separated. At k = 10 even H agrees for U+2061 and U+22AA. Recovering a scalar still leaves its use in the expression to be established.",
            "To **Field 08 (`08_PHYSICS`)**: `LAT-D` (`power_preserving_interconnection` $e_1 f_1 + e_2 f_2 = 0$), `LAT-M` (`rlc_mechanical_return`), and `LAT-V` (`port_dual_transport`) anchor physical port metrology.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 06: DESCRIPTION
    # -------------------------------------------------------------------------
    {
        "field_num": 6,
        "field_id": "FIELD-06-DESCRIPTION",
        "dir_slug": "06_DESCRIPTION",
        "suite_short_name": "Field 06 · Description",
        "short_title": "Self-Referential Description (`[7,4,3] -> [8,4,4]` Parity Lift), `10+1` Tomography & Contact Receipts",
        "atlas_filename": "00_DESCRIPTION_ATLAS.md",
        "atlas_short_label": "Field 06 Atlas",
        "atlas_role_id": "ATLAS-FIELD-06-DESCRIPTION",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{desc}}",
        "forma_flow_wt3": ("0x4C", "CHANNEL `'L'` (bits `{2:WHEN, 3:WHO, 6:WHY}`)"),
        "forma_static_wt4": ("0x33", "FIELD `'3'` / `γ` (bits `{0:WHERE, 1:WHAT, 4:WHICH, 5:HOW}`)"),
        "rosetta_wt3_connector": "`CHANNEL` (`'L' = 0x4C`, logarithmic/channel aperture)",
        "rosetta_wt4_companion": "`FIELD` (`'3' = γ = 0x33`, 3-check syndrome surface)",
        "counter_corollary_pair": "`WHO (111) <-> NOW (000)` (Local Marginal Observer vs. Ancilla/Global Parity Completion)",
        "anchor_low7": 0x4C,  # 'L'
        "seat844_idx": 6,
        "card_scene_ref": "interaction_constitution:ancilla_counterexample",
        "rr_proof_families": (
            "Overall parity wt(v) mod 2 lifting [7,4,3] edge differences to self-dual [8,4,4] (C_8 = C_8^perp)",
            "10+1 recursive interrogative self-scan (11^2 = 121, 11^3 = 1331) and PRCT interval tomography",
            "[8,4,4] contact receipt Q_p(f) = (kappa(f), h_p(f)), moving-pin cross term (p+q) (x) Delta kappa, and isosbestic vs isoclinic separation",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{desc}}$: treats mathematical description itself as a formal carrier $\Gamma_O$, lifts "
            r"`[7,4,3]` edge differences (`64` `{v, v ^ 0x7F}` pairs) to `128` unique states by adjoining overall "
            r"parity $p_8 = \mathrm{wt}(v)\bmod 2$ (`[8,4,4]`), and resolves local-vs-outside marginal blindspots "
            r"($\mathrm{Tr}_B(\rho_{AB}) = \frac{1}{2}I_2$ and $\exp(-1/t^2)$) via retained complementary witnesses."
        ),
        "hosted_scenes": (
            "interaction_constitution:regular_lift_counterexample",
            "interaction_constitution:ancilla_counterexample",
        ),
        "hosted_greek_ops": (
            "Theta_total",
            "sigma",
        ),
        "peer_corpus_links": (
            "**Foundational & Interrogative Suite**: [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md), [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md), [`PRES_06`..`PRES_14` & `PRES_18` (`WHO..WHICH WAY` + `PRCT`)](dossier://PRESENTATION/README.md)",
            "**Concept Dossiers**: [`DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS`](dossier://CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md), [`PRCT_TOMOGRAPHY_AND_COCYCLE`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), [`SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT`](dossier://CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md)",
            "**Standalone Demonstrator**: [`rope_way_extrapolation_and_barycentric_kv.py`](dossier://demonstrators/rope_way_extrapolation_and_barycentric_kv.py) (`WAY`-bit phase folding & exact barycentric KV summary)",
        ),
        "role_files": (
            ("LAT-H", "LAT_H_DOSSIER.md", "LAT-H (h/H)"),
            ("LAT-T", "LAT_T_DOSSIER.md", "LAT-T (t/T)"),
            ("LAT-U", "LAT_U_DOSSIER.md", "LAT-U (u/U)"),
            ("GR-theta", "GR_08_THETA_DOSSIER.md", "GR-08 (θ/Θ)"),
            ("GR-sigma", "GR_18_SIGMA_DOSSIER.md", "GR-18 (σ/Σ/ς)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "`LAT-H` (`h/H` horizon & `'H' ^ '7' = 0x7F`) $\\leftrightarrow$ `LAT-T` (`t/T` directional time `sgn(t)`)",
                "`regular_lift_counterexample` (`|K|=9`)",
                "Smooth flat $\\exp(-1/t^2)$ annihilates $t \\leftrightarrow -t$ (`|H|=2, U=1` for $t\\ne 0$), proving $C^\\infty$ smoothness does not determine directional orientation without `sgn(t)`; `'H'` (`0x48`) holds the 8th `[8,4,4]` description parity bit.",
            ),
            (
                "`LAT-U` (`u/U` marginal partial trace vs. expanded uncertainty $U = ku$) $\\leftrightarrow$ Ancilla $\\rho^{T_B}$",
                "`ancilla_counterexample` (`|K|=3`) + SI §5.4.5",
                "Local marginal $\\mathrm{Tr}_B(\\rho_{AB}) = \\frac{1}{2}I_2$ makes maximally entangled `'bell'` indistinguishable from separable `'classical'` until partial transpose $v^\\top \\rho^{T_B} v = -1 < 0$ exposes nonlocal entanglement.",
            ),
            (
                "`GR-theta` (`θ/Θ` `Theta_total` simplex total) $\\leftrightarrow$ `GR-sigma` (`σ/Σ/ς` wall complement $15\\oplus x$ & context boundary)",
                "`Theta_total` (`|K|=64`), `sigma` (`|K|=16`) & `[8,4,4]` Contact Receipt",
                "Wall involution $15\\oplus x$ (`U=0`) pairs complementary weight shells $\\mathrm{wt}(x) + \\mathrm{wt}(15\\oplus x) = 4$, while moving-pin receipt co-change satisfies $\\Delta h = (p+q)\\otimes\\Delta\\kappa$.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 01 (`01_RELATIONS`)**: Symmetric file-substrate co-incidence $I(f,g) = I(g,f)$ ($I - I^\\top = 0$) audits the repository's own cross-link graph without directional bias.",
            "To **Field 07 (`07_LINGCODE`)**: The `8` universal interrogative glyphs (`○ NOW, ● WHEN, ◇ WHERE, □ WHAT, ⊂ WHICH, ∵ WHY, ∿ HOW, ⊙ WHO`) and `10` movable `Read(P_i, P_j)` interval jobs evaluate `10+1` coordinates directly on byte streams.",
            "To **Field 08 (`08_PHYSICS`)**: `GR-sigma` ($\\sigma_{\\mathrm{SB}}$ in Coupled Law 1 & `passive_storage_balance`) and `GR-theta` (`quantum_context_return` Bloch phase) connect observer tomography to radiative & quantum physics.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 07: COMMON LINGCODE
    # -------------------------------------------------------------------------
    {
        "field_num": 7,
        "field_id": "FIELD-07-LINGCODE",
        "dir_slug": "07_LINGCODE",
        "suite_short_name": "Field 07 · Common LingCode",
        "short_title": "Common `LingCode`: Dual-Alphabet Scientific Natures, Case-Seam Calibration & Continuous Readhead Algebra",
        "atlas_filename": "00_COMMON_LINGCODE_ATLAS.md",
        "atlas_short_label": "Field 07 Atlas",
        "atlas_role_id": "ATLAS-FIELD-07-LINGCODE",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{lico}}",
        "forma_flow_wt3": ("0x07", "IMPULSE `η` / `χ`-center (bits `{0:WHERE, 1:WHAT, 2:WHEN}`)"),
        "forma_static_wt4": ("0x78", "HORIZON `'x'` (bits `{3:WHO, 4:WHICH, 5:HOW, 6:WHY}`)"),
        "rosetta_wt3_connector": "`IMPULSE` (`0x07 = 0b0000111`, `{WHERE, WHAT, WHEN}` / `in` parity-zero closure)",
        "rosetta_wt4_companion": "`HORIZON` (`'x' = 0x78 = 0b1111000`, `{WHO, WHICH, HOW, WHY}` / `xR` locus)",
        "counter_corollary_pair": "`0x07 ({WHERE,WHAT,WHEN}) <-> 0x78 ({WHO,WHICH,HOW,WHY})` (Exact `0x7F` Cross-Head & Greek `K_4` Partition)",
        "anchor_low7": 0x78,  # 'x'
        "seat844_idx": 7,
        "card_scene_ref": "interaction_constitution:alphabet_encoding_return",
        "rr_proof_families": (
            "4-layer [7->4->metric->3] fold ([+3,-4,+4,-3]=0), Cysouw interrogative closure, and zero-lexical-fealty symbol binding",
            "Greek/ASCII case-seam calibration (Latin 0x20 vs Greek Pi/pi 0x20->0x60 carry seam, R_P(x) 52-letter 1-bit closure, 12-overtone cascade)",
            "Cross-script relational occurrence index (4,309 relational forms across 59 fields; 248 Greek/Latin bindings) & reversible 6-lane byte reader",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{lico}}$: preserves every discipline's native Latin and Greek symbols with zero lexical "
            r"fealty while attaching exact `[7,4,3]`/`[8,4,4]` coordinates, case-seam carry laws (`0x20` vs. `0x60`/`0x61`), "
            r"6-lane bijective interval states `Read(P_i, P_j)`, and situated `RECEIVE / THROUGH / YIELDS / RETAIN_INVERSE / RETAIN_RESIDUAL` forms."
        ),
        "hosted_scenes": (
            "interaction_constitution:alphabet_encoding_return",
        ),
        "hosted_greek_ops": (),
        "peer_corpus_links": (
            "**Companion Specification in `07_LINGCODE/`**: [`01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md`](dossier://FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md) (3 chronological strata `.lico -> v10 -> 6-lane byte reader`, 21 geometric ASCII operators + `@#$%` `StateField`, 6-lane `(F,L,S,R,D,prev)` bijection, `COSINE/cosine`, `4`-gear `H/G matrix` spacing & `rX <-> xR`)",
            "**Provenance & Cross-Dossier Synthesis**: [`CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`](dossier://CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md), [`MANUAL_JARGON_AND_COINAGE_DICTIONARY.md`](dossier://MANUAL_JARGON_AND_COINAGE_DICTIONARY.md)",
            "**Standalone Demonstrators**: [`unicode_math_homograph_sanitizer.py`](dossier://demonstrators/unicode_math_homograph_sanitizer.py) & [`non_von_neumann_epoch_and_untime_control.py`](dossier://demonstrators/non_von_neumann_epoch_and_untime_control.py)",
        ),
        "role_files": (
            ("LAT-A", "LAT_A_DOSSIER.md", "LAT-A (a/A)"),
            ("LAT-X", "LAT_X_DOSSIER.md", "LAT-X (x/X)"),
            ("GR-alpha", "GR_01_ALPHA_DOSSIER.md", "GR-01 (α/Α)"),
            ("GR-upsilon", "GR_20_UPSILON_DOSSIER.md", "GR-20 (υ/Υ)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "`LAT-A..Z` (`0x40 ^ n`, `XOR = 0x20`) $\\leftrightarrow$ `GR-alpha..omega` (`G_pos` `WHO` bit `0x40` & `G_U` `Π/π` `0x20 -> 0x60` seam)",
                "`alphabet_encoding_return` (`|K|=117`) + Cross-Script Case-Seam Calibration",
                "Positional Latin and Greek differ uniformly by `0x40` (`WHO`), while Unicode `G_U` shifts case XOR from `0x20` (`Α..Ο`) to `0x60` (`Π..Ω`) and `0x61` (`Σ <-> ς`), partitioning all `16` `[7,4,3]` centers as `6 + 2 + 5 + 2 + 1 = 16`.",
            ),
            (
                "`LAT-A` (`a/A`, `-ING ^ -ED = 'A'/'a'`) $\\leftrightarrow$ `LAT-X` (`x/X`, `0x78` HORIZON & `rX <-> xR`)",
                "12-Overtone Friction Cascade + Morphological & Semidirect Word Algebra",
                "Zone-2 lowercase letters (`a,b,d,k,m,n,s,u,v`) sit at the operator-neutral centroid as value variables, whereas Zone-4 uppercase letters peak at `'X'` (`'X' ^ '\\'' = 0x7F`) as rigid declarations/types; `cosine` has cumulative parity-zero cuts at `cos -> 0x7F` and `in -> 0x07` while `COSINE` stays open.",
            ),
            (
                "`GR-upsilon` (`υ/Υ` `{U,V,W,Y}` root) $\\leftrightarrow$ `GR-alpha` (`α/Α` `'1'` & `α + & = ϗ`)",
                "Cross-Script Divergence & `4,309`-Occurrence Relational `LingCode` Compiler",
                "Historical `GR-upsilon` diverges into four distinct Latin roles `{U,V,W,Y}` (`|N(R)| = 7722`), proving cross-script unification requires situated `FIELD / RECEIVE / THROUGH / YIELDS / RETAIN_INVERSE / RETAIN_RESIDUAL` forms rather than 1-to-1 transliteration.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **All Seven Peer Macro-Fields (`01..06, 08`)**: `00_COMMON_LINGCODE_ATLAS.md` indexes all `56` Latin, Greek, and Variant registry entries across their standard scientific natures, case considerations, `[7,4,3]` parity coordinates, and home dossiers.",
            "To **Field 02 (`02_LOGIC_AND_COMPOSITION`) & Field 05 (`05_NOTATION`)**: Resolves `word!` vs. `word?` (`'!' ^ '?' = 0x1E in ker H_std`) and `Ms` vs. `m s` via the bijective 6-lane `(F, L, S, R, residual, prev)` readhead.",
        ),
    },

    # -------------------------------------------------------------------------
    # FIELD 08: PHYSICS
    # -------------------------------------------------------------------------
    {
        "field_num": 8,
        "field_id": "FIELD-08-PHYSICS",
        "dir_slug": "08_PHYSICS",
        "suite_short_name": "Field 08 · Physics",
        "short_title": "Constitutive Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & 7-Axis SI Physics + Non-Von-Neumann Substrate",
        "atlas_filename": "00_PHYSICS_ATLAS.md",
        "atlas_short_label": "Field 08 Atlas",
        "atlas_role_id": "ATLAS-FIELD-08-PHYSICS",
        "subtopos_symbol": r"\mathcal{E}_{\mathrm{phys}}",
        "forma_flow_wt3": ("0x00", "ORIGIN `NUL` (`0000000`, wt-0 vacuum / passive equilibrium datum)"),
        "forma_static_wt4": ("0x7F", "WHOLE `DEL` (`1111111`, wt-7 all-axes conservation closure + `[8,4,4]` $C_8 = C_8^\\perp$)"),
        "rosetta_wt3_connector": "`VACUUM / ORIGIN` (`0x00 = 0000000`, zero-holonomy & passive equilibrium)",
        "rosetta_wt4_companion": "`EMBEDDED / WHOLE` (`0x7F = 1111111`, 7-axis SI & `[8,4,4]` conservation closure)",
        "counter_corollary_pair": "`0x00 (Vacuum Datum) <-> 0x7F (All-Axes Conservation) + [8,4,4] Parity` (5 Internal Regimes `8a..8e`)",
        "anchor_low7": 0x43,  # 'C'
        "seat844_idx": 0,
        "card_scene_ref": "interaction_constitution:rlc_mechanical_return",
        "rr_proof_families": (
            "20 constitutive physical scenes across 5 regimes (Port-Hamiltonian, Gauge/EM, Thermochemical, Quantum/Kraus, 7-axis SI)",
            "Continuum Pillars 5/9/10 (tr(T_+(s)^-1) = 1 Green's inverse, dynamic Schur 4x memory, unimodular hbar-elimination 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf)",
            "Explicit epistemic boundary separating proven constitutive/SI/Voyager/QEC laws from falsified SN Ia / W-Z scaling hypotheses",
        ),
        "lawvere_tierney_modality": (
            r"$j_{\mathrm{phys}}$: unifies all 20 constitutive physical equation scenes across **5 internal regimes** "
            r"— **`8a` Port-Hamiltonian Effort/Flow/Storage (`5`)**, **`8b` Gauge Holonomy/Maxwell/Magnetic Coenergy (`8`)**, "
            r"**`8c` Thermochemical Affinity & Entropy Production (`1`)**, **`8d` Quantum Coherence, Kraus Channels & Gram Bounds (`3`)**, "
            r"and **`8e` 7-Axis SI Constant Lattice (`3`)** — maintaining exact energy/entropy/Poynting/CPTP bounds and explicit empirical falsification gates."
        ),
        "hosted_scenes": (
            # 8a: Port-Hamiltonian Effort, Flow, Passive Storage & Damping (5)
            "interaction_constitution:rlc_mechanical_return",
            "interaction_constitution:port_dual_transport",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:power_preserving_interconnection",
            "interaction_constitution:energy_coercive_bound",
            # 8b: Gauge Holonomy, Maxwell Poynting Flux & Magnetic Coenergy (8)
            "interaction_constitution:holonomy_not_emission",
            "interaction_constitution:maxwell_flux_bound",
            "magnetic:cycle_flux_return",
            "magnetic:electromagnetic_gauge_transport",
            "magnetic:grounded_harmonic_offset",
            "magnetic:mutual_energy_cross_terms",
            "magnetic:nonlinear_energy_coenergy",
            "magnetic:sensor_law_not_storage_law",
            # 8c: Thermochemical Affinity & Entropy Production (1)
            "interaction_constitution:thermochemical_sign",
            # 8d: Quantum Coherence, Kraus Channels & Gram Geometry (3)
            "interaction_constitution:quantum_context_return",
            "interaction_constitution:quantum_channel_admission",
            "interaction_constitution:quantum_gram_bound",
            # 8e: 7-Axis SI Constant Lattice & Atomic/Cosmological Couplings (3)
            "interaction_constitution:dependent_constants",
            "interaction_constitution:cosmological_units",
            "interaction_constitution:atomic_dependencies",
        ),
        "hosted_greek_ops": (),
        "peer_corpus_links": (
            "**Standalone Physics & Non-Von-Neumann Demonstrators**: [`dirichlet_greens_carry_and_schur_memory.py`](dossier://demonstrators/dirichlet_greens_carry_and_schur_memory.py) ($\\operatorname{tr}(T_+(s)^{-1})=1$ & `4x` dynamic Schur memory), [`relativistic_ephemeris_and_lensing_tomography.py`](dossier://demonstrators/relativistic_ephemeris_and_lensing_tomography.py) (Voyager `16.022 h` light-day boundary, dispersive-GR $(\\partial_\\omega - \\omega^{-1})\\varphi$ & `88.2%` KBO SSB residual drop), [`boson_fermion_stabilizer_and_symplectic_pauli.py`](dossier://demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py) (`136 + 120 = 256` two-qubit Paulis & infinite-Fock Bose-Fermi QEC), [`non_von_neumann_epoch_and_untime_control.py`](dossier://demonstrators/non_von_neumann_epoch_and_untime_control.py) (`1.000x` `[8,4,4]` stream & table-free $\\mathbb{F}_8$ ALU)",
            "**Continuum & Metrology Pillars**: [`GENERAL_CONTINUATION`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) (Pillars 5, 9, 10), [`ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION`](dossier://CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md)",
        ),
        "role_files": (
            ("LAT-C", "LAT_C_DOSSIER.md", "LAT-C (c/C)"),
            ("LAT-E", "LAT_E_DOSSIER.md", "LAT-E (e/E)"),
            ("LAT-L", "LAT_L_DOSSIER.md", "LAT-L (l/L)"),
            ("LAT-S", "LAT_S_DOSSIER.md", "LAT-S (s/S)"),
            ("LAT-Z", "LAT_Z_DOSSIER.md", "LAT-Z (z/Z)"),
            ("GR-beta", "GR_02_BETA_DOSSIER.md", "GR-02 (β/Β)"),
            ("GR-lambda", "GR_11_LAMBDA_DOSSIER.md", "GR-11 (λ/Λ)"),
            ("GR-phi", "GR_21_PHI_DOSSIER.md", "GR-21 (φ/Φ)"),
            ("GR-omega", "GR_24_OMEGA_DOSSIER.md", "GR-24 (ω/Ω)"),
        ),
        "extra_var_roles": (),
        "juxtaposed_dualities": (
            (
                "**`8a` Port-Hamiltonian**: `LAT-C` ($Cv^2/2$) + `LAT-L` ($Li^2/2$) + `LAT-M` $\\leftrightarrow$ `GR-zeta` (damping) + `GR-eta` / `GR-sigma` (`-p^2`)",
                "`rlc_mechanical_return` (`|K|=144`), `port_dual_transport` (`|K|=75`), `passive_storage_balance` (`|K|=25`), `power_preserving_interconnection` (`|K|=50`), `energy_coercive_bound` (`|K|=36`)",
                "Instantaneous stored energy $E = \\frac{1}{2}(Cv^2 + Li^2)$ hides current sign $\\pm i$ and $(r,u)$ dissipation until trajectory derivatives $(i/C, (u-v-ri)/L, ui-ri^2, i)$ close the port.",
            ),
            (
                "**`8b` Gauge, Maxwell & Coenergy**: `LAT-Z` ($\\oint E\\cdot\\mathrm{d}l = 0$) + `LAT-X` ($E\\times B$) + `LAT-G` $\\leftrightarrow$ `GR-phi` ($\\Phi$) + `GR-lambda` ($\\lambda(i)$)",
                "`holonomy_not_emission` (`|K|=4`), `maxwell_flux_bound` (`|K|=81`), `cycle_flux_return` (`|K|=27`), `nonlinear_energy_coenergy` (`|K|=9`), `sensor_law_not_storage_law` (`|K|=20`)",
                "Zero loop circulation $\\oint E\\cdot\\mathrm{d}l = 0$ does not imply zero Poynting emission $E\\times B$ ($(\\lvert E\\rvert^2 + \\lvert B\\rvert^2)^2 - 4(E\\times B)^2 \\ge 0$), and nonlinear $W(i) \\ne W^*(i)$ satisfies $W + W^* = i\\,\\lambda(i)$.",
            ),
            (
                "**`8c` Thermochemical & Schur**: `GR-beta` ($\\beta = 1/T$) $\\leftrightarrow$ `LAT-W` (entropy production) + `GR-kappa` + `GR-mu` ($\\mu$)",
                "`thermochemical_sign` (`|K|=244`) + Dynamic Schur Memory (`K_2` vs. `K_8`)",
                "Unsigned dissipation $k(T_h-T_c)^2/(T_h T_c) \\ge 0$ hides gradient sign `hot <=> cold`, while $K_2$ and $K_8$ share static stiffness $5/2$ yet differ `4x` in thermal variance ($\\Theta/2$ vs. $\\Theta/8$).",
            ),
            (
                "**`8d` Quantum & QEC**: `LAT-E` + `LAT-L` + `LAT-S` (Kraus $K_0^*K_0+K_1^*K_1=I_2$) $\\leftrightarrow$ `GR-omega` ($\\omega$) + `GR-theta` + `GR-psi` + `GR-rho`",
                "`quantum_context_return` (`|K|=7`), `quantum_channel_admission` (`|K|=21`), `quantum_gram_bound` (`|K|=36`)",
                "Projective $z$-measurement collapses the $5$-state equatorial Bloch fiber $(x/2,-y/2)$, and damping $s=0$ maps all $7$ states to $(0,0,1)$ (`|H|=9`) unless pre-channel state or Kraus jump $K_1$ is retained.",
            ),
            (
                "**`8e` 7-Axis SI Constant Lattice**: `LAT-C` ($c$) + `LAT-E` ($e$) $\\leftrightarrow$ `GR-alpha` ($\\alpha$) + `GR-epsilon` ($\\varepsilon_0$) + `GR-mu` ($\\mu_0$) + `LAT-K` ($k_B$)",
                "`dependent_constants` (`|K|=16`), `cosmological_units` (`|K|=48`), `atomic_dependencies` (`|K|=24`)",
                "In $\\mu_0\\varepsilon_0 = 1/c^2$, coupling $2\\alpha h/e^2$ cancels identically (`|H(p)|=8`), and unimodular $\\hbar$-elimination ($\\det U = +1$ over $\\mathbb{Z}$) yields $15\\sigma_{\\mathrm{SB}} e^4 m_e c = 16\\pi^5 k_B^4 \\varepsilon_0^2 R_\\infty$.",
            ),
        ),
        "cross_field_pullbacks": (
            "To **Field 03 (`03_ARITHMETIC`)**: `GR-phi` bridges magnetic flux $\\Phi$ to cyclotomic/totient $(\\Phi_n, \\varphi)$, `GR-lambda` bridges coenergy $\\lambda(i)$ & $\\Lambda$ to Carmichael $\\lambda_C(n)$, and `GR-omega` bridges precession $\\omega$ to prime breadth $\\omega(n)$.",
            "To **Field 05 (`05_NOTATION`)**: All 7 SI base units (`s, m, kg, A, K, mol, cd`) and coherent derived units (`F, H, V, W, J, N, C, S, T, Ω`) obey NIST SP 811 upright roman vs. italic quantity posture.",
            "**Epistemic Audit Gate**: Retains proven algebraic, constitutive, unimodular SI, Voyager dispersive-GR, and QEC theorems (basis-independent & chart-verified), while explicitly recording that early running-coupling $\\alpha$ numerology was withdrawn and `W/Z` apparatus-scaling was falsified at $43\\sigma$.",
        ),
    },
)

# Alias so any external caller importing `FUNCTIONALITY_FIELDS_7` continues to work seamlessly
FUNCTIONALITY_FIELDS_7 = FUNCTIONALITY_FIELDS_8


# =============================================================================
# 3. DERIVED SINGLE-SOURCE-OF-TRUTH MAPS (`ROLE_TO_FIELD_MAP`, `ROLE_TO_FIELD_REL_PATH`)
# =============================================================================

FIELD_BY_NUM: Dict[int, Dict[str, Any]] = {f["field_num"]: f for f in FUNCTIONALITY_FIELDS_8}
FIELD_BY_ID: Dict[str, Dict[str, Any]] = {f["field_id"]: f for f in FUNCTIONALITY_FIELDS_8}
SCENE_TO_FIELD_MAP: Dict[str, Dict[str, Any]] = {}
GREEK_OP_TO_FIELD_MAP: Dict[str, Dict[str, Any]] = {}
ROLE_TO_FIELD_MAP: Dict[str, Dict[str, Any]] = {}
ROLE_TO_FIELD_REL_PATH: Dict[str, str] = {}

for _f in FUNCTIONALITY_FIELDS_8:
    for _sc in _f["hosted_scenes"]:
        assert _sc not in SCENE_TO_FIELD_MAP, f"Duplicate scene {_sc}"
        SCENE_TO_FIELD_MAP[_sc] = _f
    for _gop in _f["hosted_greek_ops"]:
        assert _gop not in GREEK_OP_TO_FIELD_MAP, f"Duplicate Greek op {_gop}"
        GREEK_OP_TO_FIELD_MAP[_gop] = _f
    for _rid, _fname, _lbl in _f["role_files"]:
        assert _rid not in ROLE_TO_FIELD_MAP, f"Duplicate role {_rid}"
        ROLE_TO_FIELD_MAP[_rid] = _f
        ROLE_TO_FIELD_REL_PATH[_rid] = f"{FIELDS_ROOT_NAME}/{_f['dir_slug']}/{_fname}"
    for _vrid in _f["extra_var_roles"]:
        assert _vrid not in ROLE_TO_FIELD_MAP, f"Duplicate var role {_vrid}"
        ROLE_TO_FIELD_MAP[_vrid] = _f
        ROLE_TO_FIELD_REL_PATH[_vrid] = f"{FIELDS_ROOT_NAME}/{_f['dir_slug']}/VAR_TECHNICAL_BRANCHES_DOSSIER.md"


def get_field_atlas_rel_path(field_spec: Dict[str, Any]) -> str:
    return f"{FIELDS_ROOT_NAME}/{field_spec['dir_slug']}/{field_spec['atlas_filename']}"


def get_fields_ordered_suites() -> List[Tuple[str, str, str, List[Tuple[str, str]]]]:
    """Return the 8 `SUITES_ORDERED` tuples for `navigation_and_linking.py`."""
    suites: List[Tuple[str, str, str, List[Tuple[str, str]]]] = []
    for f in FUNCTIONALITY_FIELDS_8:
        folder_readme = f"{FIELDS_ROOT_NAME}/{f['dir_slug']}/README.md"
        atlas_rel = get_field_atlas_rel_path(f)
        items: List[Tuple[str, str]] = [(atlas_rel, f["atlas_short_label"])]
        if f["field_num"] == 7:
            items.append(
                (
                    f"{FIELDS_ROOT_NAME}/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md",
                    "LingCode Grammar & Readhead",
                )
            )
        for _rid, fname, short_lbl in f["role_files"]:
            items.append((f"{FIELDS_ROOT_NAME}/{f['dir_slug']}/{fname}", short_lbl))
        suites.append((f["suite_short_name"], folder_readme, "Logic · Arithmetic · Description", items))
    return suites


def get_role_juxtaposed_partners_summary(role_id: str) -> str:
    """Return a concise Markdown summary of a role's Functionality Field, Hamming right-scoping pair,
    and co-hosted peers for inclusion in individual role dossiers."""
    f = ROLE_TO_FIELD_MAP[role_id]
    atlas_uri = f"dossier://{get_field_atlas_rel_path(f)}"
    peer_links: List[str] = []
    for prid, pfname, _plbl in f["role_files"]:
        if prid == role_id:
            continue
        if role_id.startswith("VAR-") and pfname == "VAR_TECHNICAL_BRANCHES_DOSSIER.md":
            continue
        peer_uri = f"dossier://{FIELDS_ROOT_NAME}/{f['dir_slug']}/{pfname}"
        peer_links.append(f"[`{prid}`]({peer_uri})")
    peers_str = ", ".join(peer_links)
    fl_hex, fl_lbl = f["forma_flow_wt3"]
    st_hex, st_lbl = f["forma_static_wt4"]
    return (
        f"**[{f['suite_short_name']}]({atlas_uri})** (${f['subtopos_symbol']}$ — {f['short_title']}; "
        f"`[7,4,3]`/`[8,4,4]` right-scoping pair `{fl_hex}` {fl_lbl} $\\leftrightarrow$ `{st_hex}` {st_lbl}, "
        f"7-bit complement shell {f['rosetta_wt3_connector']} $\\leftrightarrow$ {f['rosetta_wt4_companion']}; "
        f"co-hosted field peers: {peers_str})"
    )


# Results carried into a role's dossier from another work of the corpus, rendered after the role's
# scientific-natures block.  Each entry is the subsection's Markdown, line by line, so a rebuild keeps it.
ROLE_CARRIED_RESULTS: Dict[str, List[str]] = {
    "GR-zeta": [
        '### One Sum Read Off the Origin: Residue, Archimedean, Chain, Non-Chain (2026-12-10)',
        '',
        "The derivation is given here in full; the fuller setting is Theorem E(d) of the monograph *Relational Distinction*, and the numbers are computed by [`verify_relational_arithmetic.py`](https://github.com/TheCosmicPattern/axioms/blob/main/verification/verify_relational_arithmetic.py) in the axioms repository (`RA1`–`RA5`). It is rendered from this role's entry in `ROLE_CARRIED_RESULTS` in `methodologies/functionality_fields_topos_data.py`, so a rebuild keeps it; the statement is also kept in the monograph and in [`relations/residual_transport_and_compactification_walls.md`](https://github.com/TheCosmicPattern/axioms/blob/main/relations/residual_transport_and_compactification_walls.md) §3 of the axioms repository. The divisor poset of this dossier reads the analytic $\\zeta$ as follows. For a test $k = f \\ast f^\\#$ supported in $[-2\\varepsilon, 2\\varepsilon]$ and a lag $L > 2\\varepsilon$, Weil's explicit formula for a completed Dirichlet pair is",
        '',
        '$$S(L) \\;=\\; R(L) \\;-\\; A(L) \\;-\\; P^{\\mathrm{chain}}(L) \\;-\\; P^{\\mathrm{non\\text{-}chain}}(L), \\qquad P(L) \\;=\\; \\sum_{n \\ge 2}\\Lambda_c(n)\\,n^{-1/2}\\,k(\\log n - L),$$',
        '',
        'where $P$ is divided by whether the divisor interval $[1, n]$ is a chain (a prime power) or not, $A(L) = \\sum_a\\int e^{-2au}k(u - L)(1 - e^{-2u})^{-1}\\,du$ over the gamma shifts $a$, and $R(L) = 2\\cosh(L/2)F(\\tfrac12)F(-\\tfrac12)$ times the order of the pole.',
        '',
        "- **Why the sum splits this way.** With $g = k(\\cdot - L)$ and $G(w) = e^{wL}F(w)F(-w)$, integrate $G\\cdot\\Lambda'/\\Lambda(\\tfrac12 + w)$ around a strip $\\lvert\\mathrm{Re}\\,w\\rvert \\le b$: the residues give $S(L)$ minus $G(\\tfrac12) + G(-\\tfrac12) = R(L)$. The functional equation folds the left line onto the right, where $\\Lambda'/\\Lambda$ is constants $+\\ \\tfrac12\\sum_a\\psi(\\tfrac w2 + a) - \\sum_n\\Lambda_c(n)n^{-1/2 - w}$. Fourier inversion makes a constant read $g(0)$, makes $n^{-w}$ read $g(\\pm\\log n)$, and through $\\tfrac12(\\psi(\\tfrac w2 + a) - \\psi(a)) = \\int_0^\\infty e^{-2au}(1 - e^{-wu})(1 - e^{-2u})^{-1}du$ (both sides $\\pi/2$ at $a = \\tfrac14$, $w = 1$) makes the digamma read $g$ against $e^{-2au}/(1 - e^{-2u})$. Because $g$ vanishes at $0$ and on the negative axis, every constant and the whole dual side drop, leaving $-A - P$: off the origin the zeros are read from one side of the functional equation only.",
        '- **What each term is.** $R$ is the pole read through the test; $A$ is the real place; $P^{\\mathrm{chain}}$ is the sum over single-place chains of the poset; $P^{\\mathrm{non\\text{-}chain}}$ is the sum over integers with incomparable divisors, which vanishes exactly for Euler products ($\\Lambda_c$ supported on chains).',
        "- **What can be removed and what stays.** A test $f = h'' - h/4$ has $F(w) = (w^2 - \\tfrac14)H(w)$, so $R \\equiv 0$. $\\lvert A(L)\\rvert \\le \\lVert k\\rVert_1\\sum_a e^{-2a(L - 2\\varepsilon)}/(1 - e^{-2(L - 2\\varepsilon)})$, which is $O(e^{-L/2})$ for $\\zeta$ ($a = \\tfrac14$). The chain sum is not removed: it is the remainder the zeros are read from.",
        '- **Failing twin.** For the Davenport–Heilbronn function with $\\varepsilon = 0.3$, in units of the diagonal entry, the chain part alone reaches at most $0.4032$ and its $16 \\times 16$ Toeplitz form has least eigenvalue $+0.2785$; the full sum, chain plus non-chain, reaches $2.6470$ and its least eigenvalue is $-2.7346$ (check `RA3` of the verifier). The non-chain term is where the broken Euler product sits.',
    ],
}


def render_role_scientific_case_and_lingcode_section(
    role_id: str,
    glyphs: Sequence[str],
    scene_refs: Sequence[str],
    greek_ops_for_role: Sequence[str],
) -> List[str]:
    """Render a bespoke subsection inside every `LAT_*` / `GR_*` dossier connecting its
    uppercase/lowercase scientific natures, case-seam mechanics, and Common `LingCode` role."""
    up_nat, low_nat, case_lico_law = SCIENTIFIC_CASE_AND_LINGCODE_PROFILES[role_id]
    home_f = ROLE_TO_FIELD_MAP[role_id]
    home_atlas = get_field_atlas_rel_path(home_f)
    lico_atlas = get_field_atlas_rel_path(FIELD_BY_NUM[7])
    lico_spec = f"{FIELDS_ROOT_NAME}/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md"

    cross_scenes = []
    for sref in scene_refs:
        sf = SCENE_TO_FIELD_MAP[sref]
        cross_scenes.append(
            f"`{sref}` ([{sf['suite_short_name']}](dossier://{get_field_atlas_rel_path(sf)}))"
        )
    cross_ops = []
    for gop in greek_ops_for_role:
        gf = GREEK_OP_TO_FIELD_MAP[gop]
        cross_ops.append(
            f"`{gop}` ([{gf['suite_short_name']}](dossier://{get_field_atlas_rel_path(gf)}))"
        )

    bridge_parts = [f"Home macro-field: **[{home_f['suite_short_name']}](dossier://{home_atlas})**"]
    if cross_scenes:
        bridge_parts.append("equation scene(s): " + ", ".join(cross_scenes))
    if cross_ops:
        bridge_parts.append("typed operation(s): " + ", ".join(cross_ops))
    bridge_line = "; ".join(bridge_parts) + "."

    return [
        f"### Scientific Natures, Case Considerations & Common `LingCode` (`{' / '.join(glyphs)}`)",
        "",
        f"- **Uppercase Scientific & Structural Nature**: {up_nat}.",
        f"- **Lowercase Scientific & Local Nature**: {low_nat}.",
        f"- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](dossier://{lico_atlas}) · [LingCode Spec](dossier://{lico_spec}))**: {case_lico_law}",
        f"- **Cross-Field Pullback Placement**: {bridge_line}",
        "",
    ] + list(ROLE_CARRIED_RESULTS.get(role_id, []))


# =============================================================================
# 4. EXACT MACHINE-VERIFIED THEOREMS FOR MACRO-FIELDS, CASE SEAMS & LINGCODE
# =============================================================================

def _syn_masks(v: int, masks: Tuple[int, int, int]) -> int:
    return sum(((bin(v & m).count("1") & 1) << i) for i, m in enumerate(masks))


def _hamming7_ws(v: int) -> Tuple[int, int, int]:
    v7 = v & 0x7F
    s = _syn_masks(v7, (0x55, 0x66, 0x78))
    lead = 0 if s == 0 else (1 << (s - 1))
    return (v7 ^ lead, s, lead)


def _rotl7(v7: int, shift: int = 1) -> int:
    w = v7 & 0x7F
    s = shift % 7
    return w if s == 0 else (((w << s) | (w >> (7 - s))) & 0x7F)


def _rx_4lane_step(state: Tuple[int, int, int, int], b: int) -> Tuple[int, int, int, int]:
    """Bijective 4-lane continuous readhead step `(F, L, S, R) -> (F', L', S', R')` on `(Z/256Z)^4`."""
    f, l_lane, s_lane, r_lane = state
    b8 = b & 0xFF
    f_next = (f ^ b8) & 0xFF
    l_rot = (((l_lane << 1) | (l_lane >> 7)) & 0xFF) ^ b8
    s_next = (s_lane + b8 + (f & b8)) & 0xFF
    r_next = (11 * (r_lane ^ f_next) + 7) & 0xFF
    return (f_next, l_rot, s_next, r_next)


def _rx_4lane_inv_step(next_state: Tuple[int, int, int, int], b: int) -> Tuple[int, int, int, int]:
    """Exact inverse of `_rx_4lane_step` using `11 * 163 === 1 (mod 256)`."""
    f_next, l_next, s_next, r_next = next_state
    b8 = b & 0xFF
    f_prev = (f_next ^ b8) & 0xFF
    l_tmp = (l_next ^ b8) & 0xFF
    l_prev = ((l_tmp >> 1) | ((l_tmp & 1) << 7)) & 0xFF
    s_prev = (s_next - b8 - (f_prev & b8)) & 0xFF
    r_xor_fn = (163 * ((r_next - 7) & 0xFF)) & 0xFF
    r_prev = (r_xor_fn ^ f_next) & 0xFF
    return (f_prev, l_prev, s_prev, r_prev)


def _har_prefix_closures(word: str) -> List[Tuple[str, int]]:
    """Segment `word` at every zero-syndrome (`H_std == 0`) cumulative XOR closure."""
    segs: List[Tuple[str, int]] = []
    acc = 0
    buf: List[str] = []
    for ch in word:
        acc ^= ord(ch) & 0x7F
        buf.append(ch)
        if _hamming7_ws(acc)[1] == 0:
            segs.append(("".join(buf), acc))
            acc = 0
            buf = []
    if buf:
        segs.append(("".join(buf), acc))
    return segs


def verify_functionality_fields_bijections() -> Dict[str, Any]:
    """Exhaustively verify all macro-field partitions, [7,4,3]/[8,4,4] right-scoping laws,
    early-2026 Singer Vieta Galois trace, SI case-space squares, UTF-8 invisible-operator
    recovery, functional-alphabet 1-bit closure, 12-overtone friction cascade, and LingCode
    continuous readhead theorems."""
    if not __debug__:
        raise RuntimeError("Field verification requires assertions. Run without -O or PYTHONOPTIMIZE.")
    import internal_relations_and_registry as irr

    reg_path = Path(__file__).resolve().parent / "alphabet_return_registry.json"
    reg_entries = json.loads(reg_path.read_text(encoding="utf-8"))["entries"]
    assert len(reg_entries) == 56
    assert set(SCIENTIFIC_CASE_AND_LINGCODE_PROFILES.keys()) == {e["id"] for e in reg_entries}

    # 1. Exact disjoint partition across the 8 Corpus-Warranted Macro-Fields:
    #    - 33 scenes: 6 + 2 + 0 + 0 + 2 + 2 + 1 + 20 = 33
    #    - 21 Greek ops: 1 + 4 + 11 + 3 + 0 + 2 + 0 + 0 = 21
    #    - 51 role files (56 registry entries): 8 + 6 + 8 + 6 + 5 + 5 + 4 + 9 = 51
    assert len(FUNCTIONALITY_FIELDS_8) == 8
    scene_counts = [len(f["hosted_scenes"]) for f in FUNCTIONALITY_FIELDS_8]
    assert scene_counts == [6, 2, 0, 0, 2, 2, 1, 20] and sum(scene_counts) == 33
    assert set(SCENE_TO_FIELD_MAP.keys()) == set(irr.ALPHABET_SCENE_REFS)

    gop_counts = [len(f["hosted_greek_ops"]) for f in FUNCTIONALITY_FIELDS_8]
    assert gop_counts == [1, 4, 11, 3, 0, 2, 0, 0] and sum(gop_counts) == 21
    assert set(GREEK_OP_TO_FIELD_MAP.keys()) == set(irr.GREEK_OPERATOR_NAMES)

    file_counts = [len(f["role_files"]) for f in FUNCTIONALITY_FIELDS_8]
    assert file_counts == [8, 6, 8, 6, 5, 5, 4, 9] and sum(file_counts) == 51
    assert len(set(ROLE_TO_FIELD_REL_PATH.values())) == 51
    assert set(ROLE_TO_FIELD_MAP.keys()) == {e["id"] for e in reg_entries}

    # Every single one of the 8 macro-fields co-hosts BOTH Latin and Greek role dossiers!
    for f in FUNCTIONALITY_FIELDS_8:
        has_lat = any(r.startswith("LAT-") for r, _, _ in f["role_files"])
        has_gr = any(r.startswith("GR-") for r, _, _ in f["role_files"])
        assert has_lat and has_gr, f"{f['field_id']} must co-host both Latin and Greek roles"
        assert f["card_scene_ref"] in irr.ALPHABET_SCENE_REFS

    # 2. Verify all 8 Macro-Fields partition the 16 [7,4,3] codewords into 8 exact `c ^ 0x7F` pairs:
    #    - Fields 01..07 = the 7 `wt-3 <-> wt-4` Fano complement pairs
    #    - Field 08      = the `wt-0 <-> wt-7` (`0x00 <-> 0x7F`) envelope pair!
    ws_cws = {x for x in range(128) if _hamming7_ws(x)[1] == 0}
    assert len(ws_cws) == 16
    forma_seen: Set[int] = set()
    for f in FUNCTIONALITY_FIELDS_8:
        fl_v = int(f["forma_flow_wt3"][0], 16)
        st_v = int(f["forma_static_wt4"][0], 16)
        assert fl_v in ws_cws and st_v in ws_cws
        assert (fl_v ^ st_v) == 0x7F
        if f["field_num"] <= 7:
            assert bin(fl_v).count("1") == 3 and bin(st_v).count("1") == 4
        else:
            assert fl_v == 0x00 and st_v == 0x7F
        assert fl_v not in forma_seen and st_v not in forma_seen
        forma_seen.add(fl_v)
        forma_seen.add(st_v)
    assert forma_seen == ws_cws

    # 3. Overclaim Syndrome Law (`s(c ^ e_j) == j + 1`) & [8,4,4] Description Parity Lift:
    for cw in sorted(ws_cws):
        for bit_idx in range(7):
            _, syn, lead = _hamming7_ws(cw ^ (1 << bit_idx))
            assert syn == bit_idx + 1 and lead == (1 << bit_idx)

    fano_edges = list(combinations(range(7), 2))
    assert len(fano_edges) == 21
    lifted_states = {
        (tuple(((st >> u) & 1) ^ ((st >> v) & 1) for u, v in fano_edges), bin(st).count("1") & 1)
        for st in range(128)
    }
    assert len(lifted_states) == 128

    # 4. Singer/Vieta Exact Galois Trace Theorem:
    #    For j = 1..6, 1 / (1 - 13 / (13 + 3*cos(2*pi*j/13)))
    #      = (13 + 3*cos(2*pi*j/13)) / (3*cos(2*pi*j/13)) = 1 + (13/3)*sec(2*pi*j/13).
    #    Over the 6 distinct values x_j = cos(2*pi*j/13) (roots of 64x^6 + 32x^5 - 80x^4 - 32x^3 + 24x^2 + 6x - 1 = 0,
    #    where e_5 / e_6 = 6 / (-1) => sum_{j=1}^6 (1 / x_j) = -e_5 / e_6 = +6),
    #    sum_{j=1}^6 [1 + (13/3)*(1/x_j)] = 6 + (13/3)*6 = 6 + 26 = 32 = 2^5 exact integer.
    #    Verify both algebraically (exact Fraction from minimal polynomial of 2*cos(2*pi/13))
    #    and numerically to 1e-12:
    #    Minimal polynomial of u = 2*cos(2*pi/13): u^6 + u^5 - 5*u^4 - 4*u^3 + 6*u^2 + 3*u - 1 = 0.
    #    Since x_j = u_j / 2, sum(1/x_j) = 2 * sum(1/u_j) = 2 * (-c_1 / c_0) = 2 * (-3 / -1) = 6.
    c0_u, c1_u = Fraction(-1), Fraction(3)
    sum_inv_xj = Fraction(2) * (-c1_u / c0_u)
    assert sum_inv_xj == Fraction(6)
    vieta_omni_trace_exact = Fraction(6) + Fraction(13, 3) * sum_inv_xj
    assert vieta_omni_trace_exact == Fraction(32)
    vieta_num = sum(
        1.0 / (1.0 - 13.0 / (13.0 + 3.0 * math.cos(2.0 * math.pi * j / 13.0)))
        for j in range(1, 7)
    )
    assert abs(vieta_num - 32.0) < 1e-11

    # 5. Cross-Script 16-Codeword Case-Center Partition (`6 + 2 + 5 + 2 + 1 = 16`)
    #    & Greek `G_pos` vs `G_U` (`[n >= 18]` step + `0x20` vs `0x60` vs `0x61` seam):
    lat_inv_centers: Dict[int, str] = {}
    gr_inv_centers: Dict[int, str] = {}
    gr_ordinary = [e for e in reg_entries if e["id"].startswith("GR-")]
    assert len(gr_ordinary) == 24
    for idx_n, e in enumerate(gr_ordinary, 1):
        lo, up = e["glyphs"][0], e["glyphs"][1]
        gu_up = ord(up) - 0x0380
        gu_lo = ord(lo) - 0x0380
        step18 = 1 if idx_n >= 18 else 0
        assert gu_up == idx_n + 0x10 + step18
        assert gu_lo == idx_n + 0x30 + step18
        assert (gu_lo - gu_up) == 0x20
        expected_xor = 0x20 if idx_n <= 15 else 0x60
        assert (gu_lo ^ gu_up) == expected_xor
        # Positional `WHO` bit 0x40 separation against uppercase Latin A..X:
        assert ((0x40 + idx_n) ^ idx_n) == 0x40
        c_lo, _, _ = _hamming7_ws(ord(lo))
        c_up, _, _ = _hamming7_ws(ord(up))
        if c_lo == c_up:
            gr_inv_centers[c_lo] = e["id"]

    # Word-final sigma `ς` (`U+03C2`) vs `Σ` (`U+03A3`):
    assert (0x03C2 - 0x03A3) == 31 and ((0x03C2 - 0x0380) ^ (0x03A3 - 0x0380)) == 0x61 == ord("a")
    # Greek Kai (`ϗ U+03D7` / `Ϗ U+03CF`) & ASCII `&` (`0x26`):
    assert (0x03B1 + 0x0026) == 0x03D7 and (0x03A9 + 0x0026) == 0x03CF

    for e in reg_entries:
        if e["id"].startswith("LAT-"):
            lo, up = e["glyphs"][0], e["glyphs"][1]
            assert (ord(lo) - ord(up)) == (ord(lo) ^ ord(up)) == 0x20
            c_lo, _, _ = _hamming7_ws(ord(lo))
            c_up, _, _ = _hamming7_ws(ord(up))
            if c_lo == c_up:
                lat_inv_centers[c_lo] = e["id"]

    shared_centers = set(lat_inv_centers) & set(gr_inv_centers)
    greek_only_centers = set(gr_inv_centers) - set(lat_inv_centers)
    latin_only_centers = set(lat_inv_centers) - set(gr_inv_centers)
    assert shared_centers == {0x61, 0x66}
    assert len(greek_only_centers) == 6 and len(latin_only_centers) == 5
    assert (greek_only_centers | shared_centers | latin_only_centers | {0x2A, 0x2D} | {0x7F}) == ws_cws

    # 6. 30 Lowercase Greek XOR Codeword Pairs (`{0x07: 11, 0x78: 9, 0x7F: 10}`) -> `4 K_4 + 1 K_3 + 3 K_2 = 25`:
    lc_greek = [(chr(cp), cp & 0x7F) for cp in range(0x03B1, 0x03CA)]
    assert len(lc_greek) == 25
    by_cw_diff: Dict[int, int] = {}
    adj_lc: Dict[str, List[str]] = {g: [] for g, _ in lc_greek}
    for i in range(25):
        for j in range(i + 1, 25):
            diff = lc_greek[i][1] ^ lc_greek[j][1]
            if diff in ws_cws:
                by_cw_diff[diff] = by_cw_diff.get(diff, 0) + 1
                adj_lc[lc_greek[i][0]].append(lc_greek[j][0])
                adj_lc[lc_greek[j][0]].append(lc_greek[i][0])
    assert sum(by_cw_diff.values()) == 30 and by_cw_diff == {0x07: 11, 0x78: 9, 0x7F: 10}
    seen_lc: Set[str] = set()
    comp_sizes: List[int] = []
    for g, _ in lc_greek:
        if g not in seen_lc:
            stack = [g]
            comp: List[str] = []
            while stack:
                cur = stack.pop()
                if cur not in seen_lc:
                    seen_lc.add(cur)
                    comp.append(cur)
                    stack.extend(adj_lc[cur])
            comp_sizes.append(len(comp))
    assert sorted(comp_sizes) == [2, 2, 2, 3, 4, 4, 4, 4] and sum(comp_sizes) == 25

    # 7. Functional-Alphabet 1-Bit Case Closure:
    #    Check exact map `(x ^ rotl7(x, 1), syn_std(x))` on all 52 ASCII letters (`A..Z` + `a..z`):
    ascii_letters = [ord(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"]
    rp_fibers: Dict[Tuple[int, int], List[int]] = {}
    for x in ascii_letters:
        key = (x ^ _rotl7(x, 1), _hamming7_ws(x)[1])
        rp_fibers.setdefault(key, []).append(x)
    # Every fiber has size <= 2, so 1 seat bit closes all 52 ASCII letters:
    assert max(len(v) for v in rp_fibers.values()) <= 2
    assert len({(x ^ _rotl7(x, 1), _hamming7_ws(x)[1], (x >> 5) & 1) for x in ascii_letters}) == 52

    # 8. 12-Overtone Friction Cascade on F_2^7 (`0..127`, sum=128) & Printable ASCII (`32..126`, sum=95)
    #    around `(%, ., 3) = (37, 46, 51)`: unique min `'\''` (d=5) <-> unique max `'X'` (d=16, 39^88=127):
    triad_3 = (37, 46, 51)
    overtone_hist: Dict[int, List[int]] = {}
    for cp in range(128):
        d_sum = sum(bin(cp ^ t).count("1") for t in triad_3)
        overtone_hist.setdefault(d_sum, []).append(cp)
    cascade_counts = [len(overtone_hist[k]) for k in sorted(overtone_hist.keys())]
    assert cascade_counts == [1, 5, 10, 12, 15, 21, 21, 15, 12, 10, 5, 1] and sum(cascade_counts) == 128
    assert overtone_hist[min(overtone_hist.keys())] == [ord("'")]
    assert overtone_hist[max(overtone_hist.keys())] == [ord("X")]
    assert (ord("X") ^ ord("'")) == 0x7F

    # 9. SI Case-vs-Space Commutative Square (`ms`, `Ms`, `m s`, `M s`)
    #    & 6 Opposite-Case SI Prefix Pairs (`m/M, p/P, z/Z, y/Y, r/R, q/Q`):
    def _fold_fhc(s: str) -> Tuple[int, int, int]:
        f_val = 0
        for ch in s:
            f_val ^= ord(ch) & 0x7F
        cw, syn, _ = _hamming7_ws(f_val)
        return (f_val, syn, cw)

    assert _fold_fhc("Ms") == _fold_fhc("m s") == (62, 6, 30)
    assert _fold_fhc("ms") == _fold_fhc("M s") == (30, 0, 30)
    assert _fold_fhc("1ms") == _fold_fhc("1 m s") == (47, 2, 45)
    assert _fold_fhc("1 ms") == (15, 4, 7)
    si_case_pairs = (("m", "M", 9), ("p", "P", 27), ("z", "Z", 42), ("y", "Y", 48), ("r", "R", 54), ("q", "Q", 60))
    assert all((ord(lo) ^ ord(up)) == 0x20 and dexp % 3 == 0 for lo, up, dexp in si_case_pairs)

    # 10. Vary the prefix on the same scalars. Count all witnesses in
    # each fibre independently of the inverse in the standalone demo.
    from collections import Counter
    def scalar_record(cp, k):
        a, b, c = chr(cp).encode("utf-8")
        return cp >> k, (a ^ b ^ c) & 127, _hamming7_ws(cp)[1]

    for k in range(6, 11):
        coarse, full = Counter(), Counter()
        for cp in range(0x800, 0x10000):
            if 0xD800 <= cp < 0xE000:
                continue
            key = scalar_record(cp, k)
            coarse[key[:2]] += 1
            full[key] += 1
        assert sum(full.values()) == 61440
        assert set(coarse.values()) == {1 << (k-6)}
        assert set(full.values()) == {2 if k == 10 else 1}
    assert scalar_record(0x2061, 7)[:2] == scalar_record(0x2020, 7)[:2]
    assert scalar_record(0x2061, 10) == scalar_record(0x22AA, 10)

    # 11. LingCode HAR Case Segmentation, 4-Gear `H/G matrix` Spacing,
    #     Boolean `X^i N^j OR` Modulation, `-ING ^ -ED = 'A'`, & 4-Lane Bijection:
    assert _har_prefix_closures("COSINE") == [("COSINE", 0x1D)]
    assert _har_prefix_closures("cosine") == [("cos", 0x7F), ("in", 0x07), ("e", 0x65)]
    assert (_fold_fhc("COSINE")[0] == _fold_fhc("cosine")[0] == 0x1D)
    assert (_fold_fhc("WALKING")[0] ^ _fold_fhc("WALKED")[0]) == ord("A")
    assert (_fold_fhc("walking")[0] ^ _fold_fhc("walked")[0]) == ord("a")

    # Boolean `X^i N^j OR` homomorphic word modulation on F_2^4 truth tables `(00, 01, 10, 11)`:
    truth_w = {
        (0, 0): ("OR", 0b0111),
        (0, 1): ("NOR", 0b1000),
        (1, 0): ("XOR", 0b0110),
        (1, 1): ("XNOR", 0b1001),
    }
    for i_x in (0, 1):
        w0, t0 = truth_w[(i_x, 0)]
        w1, t1 = truth_w[(i_x, 1)]
        assert (_fold_fhc(w0)[0] ^ _fold_fhc(w1)[0]) == ord("N") and (t0 ^ t1) == 0b1111
    for j_n in (0, 1):
        w0, t0 = truth_w[(0, j_n)]
        w1, t1 = truth_w[(1, j_n)]
        assert (_fold_fhc(w0)[0] ^ _fold_fhc(w1)[0]) == ord("X") and (t0 ^ t1) == 0b0001

    # 4-lane continuous readhead bijection & distinction of `Ms` vs `m s` and `word!` vs `word?`:
    st0 = (0, 0, 0, 0)
    for test_b in (0x00, 0x20, 0x41, 0x7F, 0xCE, 0xCF, 0xFF):
        st1 = _rx_4lane_step(st0, test_b)
        assert _rx_4lane_inv_step(st1, test_b) == st0

    def _run_4lane(text: str) -> Tuple[int, int, int, int]:
        st = (0, 0, 0, 0)
        for b in text.encode("utf-8"):
            st = _rx_4lane_step(st, b)
        return st

    assert _run_4lane("Ms") != _run_4lane("m s")
    assert _run_4lane("WHO") != _run_4lane("HOW")
    assert (_hamming7_ws(_fold_fhc("stop!")[0])[1] == _hamming7_ws(_fold_fhc("stop?")[0])[1])
    assert _run_4lane("stop!") != _run_4lane("stop?")

    # 12. Two-Topos `[7,3,3]` Shared Subcode (`standard_lsb` cap `sesscii_lsb`):
    v13_cws = {x for x in range(128) if _syn_masks(x, (0x17, 0x2D, 0x4B)) == 0}
    shared_subcode = sorted(ws_cws & v13_cws)
    assert shared_subcode == [0x00, 0x19, 0x2D, 0x34, 0x4B, 0x52, 0x66, 0x7F]

    return {
        "status": "PASS",
        "fields_count": 8,
        "macro_fields": [f["dir_slug"] for f in FUNCTIONALITY_FIELDS_8],
        "disjoint_scenes": 33,
        "scene_counts_by_field": scene_counts,
        "disjoint_greek_ops": 21,
        "greek_op_counts_by_field": gop_counts,
        "disjoint_role_files": 51,
        "role_file_counts_by_field": file_counts,
        "registry_entries_covered": 56,
        "vieta_omni_galois_trace_exact": int(vieta_omni_trace_exact),
        "case_invariant_partition_16": {
            "greek_only_6": [f"0x{x:02X}" for x in sorted(greek_only_centers)],
            "shared_latin_greek_2": [f"0x{x:02X}" for x in sorted(shared_centers)],
            "latin_only_5": [f"0x{x:02X}" for x in sorted(latin_only_centers)],
            "operator_centers_2": ["0x2A ('*')", "0x2D ('-')"],
            "ceiling_1": ["0x7F"],
        },
        "lowercase_greek_codeword_pairs": 30,
        "lowercase_greek_coset_components": "4 K_4 quartets + 1 {alpha,zeta,omega} K_3 + 3 K_2 dyads = 25/25 glyphs",
        "overtone_12_cascade": cascade_counts,
        "si_case_space_square_verified": True,
        "utf8_mathml_invisible_op_recovery_verified": True,
        "lingcode_4lane_bijection_verified": True,
        "two_topos_shared_733_core": [f"0x{x:02X}" for x in shared_subcode],
    }


# =============================================================================
# 5. BESPOKE RENDERERS FOR `FIELDS/README.md`, 8 MACRO-FIELD ATLASES & LINGCODE SPEC
# =============================================================================

def _build_56_entry_lingcode_crosswalk_lines(
    entries_by_id: Dict[str, Dict[str, Any]],
    imp_engine_mod: Any,
) -> List[str]:
    """Build the complete 56-entry Latin + Greek + Variant Scientific-Nature, Case-Seam & LingCode Master Table
    for `FIELDS/07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md`."""
    rows: List[str] = []
    ordered_ids = (
        [f"LAT-{ch}" for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
        + [e["id"] for e in entries_by_id.values() if e["id"].startswith("GR-")]
        + [e["id"] for e in entries_by_id.values() if e["id"].startswith("VAR-")]
    )
    for idx, rid in enumerate(ordered_ids, 1):
        e = entries_by_id[rid]
        glyphs = " / ".join(e["glyphs"])
        if rid == "GR-sigma" and "ς" not in glyphs:
            glyphs += " / ς"
        f_home = ROLE_TO_FIELD_MAP[rid]
        rel_link = f"dossier://{ROLE_TO_FIELD_REL_PATH[rid]}"
        up_nat, low_nat, case_law = SCIENTIFIC_CASE_AND_LINGCODE_PROFILES[rid]
        c_lo, s_lo, _ = _hamming7_ws(ord(e["glyphs"][0]))
        if len(e["glyphs"]) >= 2:
            c_up, s_up, _ = _hamming7_ws(ord(e["glyphs"][1]))
            xor_v = (ord(e["glyphs"][0]) & 0x7F) ^ (ord(e["glyphs"][1]) & 0x7F)
            cw_cell = f"`0x{c_lo:02X}`/`0x{c_up:02X}` (`Δ^=0x{xor_v:02X}`)"
        else:
            cw_cell = f"`0x{c_lo:02X}` (`s={s_lo}`, `U=0`)"
        rows.append(
            f"| {idx} | [`{rid}`]({rel_link}) (`{glyphs}`) | "
            f"[{f_home['suite_short_name']}](dossier://{get_field_atlas_rel_path(f_home)}) | "
            f"{cw_cell} | "
            f"{imp_engine_mod.sanitize_gfm_table_cell(up_nat)} | "
            f"{imp_engine_mod.sanitize_gfm_table_cell(low_nat)} | "
            f"{imp_engine_mod.sanitize_gfm_table_cell(case_law)} |"
        )
    return [
        "## 4. Complete 56-Entry Latin, Greek & Variant Scientific-Nature, Case-Seam & `LingCode` Master Crosswalk",
        "",
        "Every Latin (`a/A..z/Z`), Greek (`α/Α..ω/Ω` + `ς`), and unpaired technical variant (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ`) entry retains its standard scientific uppercase and lowercase meanings across all 8 Functionality Fields while converging into Common `LingCode` through its exact 7-bit codeword/syndrome coordinates and case-carry seam:",
        "",
        "| # | Role & Glyphs | Home Functionality Field | `[7,4,3]` Centers & Case XOR | Uppercase Scientific Nature | Lowercase Scientific Nature | Case-Seam & `LingCode` Calibration Law |",
        "|---:|---|---|---|---|---|---|",
        *rows,
        "",
    ]


def render_lingcode_grammar_and_readhead_dossier(
    scene_cache: Dict[str, Dict[str, Any]],
    imp_engine_mod: Any,
) -> str:
    """Render `FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md` —
    the standalone technical specification of Common `LingCode` across all 3 corpus strata."""
    sc_alpha = scene_cache["interaction_constitution:alphabet_encoding_return"]
    card = imp_engine_mod.render_implicative_kernel_card(
        role_id="SPEC-COMMON-LINGCODE-GRAMMAR-AND-READHEAD",
        sym_disp="`.lico` / `LingCode` / `Read(P_i, P_j)`",
        op_name="Common LingCode Grammar, 21 Geometric ASCII Operators, Case-Seam Algebra & 6-Lane Continuous Readhead",
        primary_scene_ref="interaction_constitution:alphabet_encoding_return",
        primary_sc=sc_alpha,
        low7=0x78,
        inv7=0x07,
        inv7_ch="BEL",
        seat844_idx=7,
        seat844_p_word="seat_07",
        bound_carrier="4,309 situated relational occurrences across 59 fields (248 Greek/Latin bindings across 29 alphabet fields) + 6-lane byte carrier (Z/256Z)^4 x (Z/256Z)^2",
        bound_quotient="4-layer pipeline 7D TOKEN -> 4D RELATION -> GEOMETRIC -> 3D PARITY (fold deltas [+3, -4, +4, -3] = 0) & pure relational RECEIVE/THROUGH/YIELDS",
        bound_section="Bijective 4-lane step (F, L, S, R) -> (F', L', S', R') inverted via 11 * 163 === 1 (mod 256) + [8,4,4] high-vs-parity residual",
        bound_void="Stateless 1-char lookup blindness (`WHO` vs `HOW`, `Ms` vs `m s`, `COSINE` vs `cosine`, `word!` vs `word?`) & retracted early prototype space-collapse ghosts",
        selective_null_desc="H_std('!' ^ '?') = H_std(0x1E) = 0 (terminal punctuation syndrome blindness resolved by lane R and scene-scope channel)",
        are_oeis="[7,4,3] weight enumerator 1 + 7z^3 + 7z^4 + z^7, 12-overtone cascade 1,5,10,12,15,21,21,15,12,10,5,1, |GL(3,2)| = 168",
        not_oeis="Zero pipeline fold sum (+3 - 4 + 4 - 3 = 0) and zero single-byte syndrome delta across H_std-codeword suffixes (-ING ^ -ED ^ 0x20 = 0x61)",
        collapsible=True,
    )

    return "\n".join(
        [
            "# Common `LingCode` — Relational Closure Grammar, Case-Channel Calibration & Continuous Readhead Specification",
            "",
            "> **Location**: `FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md` · **Companion Atlas**: **[`00_COMMON_LINGCODE_ATLAS.md`](dossier://FIELDS/07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md)** · **[Field of Fields Hub](dossier://FIELDS/README.md)**  ",
            "> **Executable Verification**: [`demonstrators/unicode_math_homograph_sanitizer.py`](dossier://demonstrators/unicode_math_homograph_sanitizer.py) & [`methodologies/functionality_fields_topos_data.py`](dossier://methodologies/functionality_fields_topos_data.py)",
            "",
            *card,
            "## 1. Three Chronological & Architectural Strata of `LingCode`",
            "",
            "Across the corpus, `LingCode` (`Ling/code` / `.lico` / `lingcode_relational_forms.py`) is **not an imperative programming language with coined replacement words**; it is a **zero-lexical-fealty relational closure algebra and coordinate-transported symbol readhead** that allows every discipline to keep its native Latin and Greek notation while computing exact cross-field incidence, case-carry residuals, and inverse preimages:",
            "",
            "1. **Stratum I — `.lico` Relational Closure Grammar (`.ling.lico`, `.math.lico`, `.sci.lico`)**:",
            "   - Every statement is bounded by its declared carrier (`PWD == existence boundary`) with **bidirectional filename–body parity** (`<observer-prefix><directional-relation-suffix>.lico`).",
            "   - Strictly separates **primitives** (`TIME, NOW, SELF, POINT, LINE, PLANE, BOUNDARY, COMPOSITION, CONTAINMENT, COMPLEMENT, RELATION`) from **regime-opening allowances** (`LET` opens a virtualized hypothesis scope rather than mutating a memory slot; `IF` evaluates conditional restriction).",
            "   - **Dual Case-Channel Register**: `lowercase` encodes the local/experiential/variable register (`@local`, matching Zone-2 of the 12-overtone ASCII friction cascade), whereas `UPPERCASE` encodes the quantified/structural/declaration register (`0x00..0x7F` codewords, `MAKE`, `COMPARE`, matching Zone-4 peaking at `'X' = 0x58`).",
            "2. **Stratum II — `LingCode v10` Four-Layer `[7,4,3]` Architecture & Basis-Invariance Discipline**:",
            "   - Forced by the unique zero-surplus Hamming fixed point $2^r = r + 5 \\implies r = 3$ ($n - (r + d + t) = 7 - (3 + 3 + 1) = 0$), $|\\mathcal{C}| = 16$, $\\mathcal{C}^\\perp = [7,3,4] \\subset \\mathcal{C}$, and $|\\mathbb{F}_2^7 \\rtimes \\operatorname{GL}(3,2)| = 128 \\times 168 = 21{,}504$.",
            "   - **Pipeline Fold Conservation (`[+3, -4, +4, -3] = 0`)**: `4D RELATION` $\\xrightarrow{+3}$ `7D TOKEN` $\\xrightarrow{-4}$ `3D PARITY` $\\xrightarrow{+4}$ `7D LIFT` $\\xrightarrow{-3}$ `4D PROJECTION`.",
            "   - **Null-Plane Identity**: Every nonzero codeword $c \\in \\mathcal{C}$ satisfies $\\Delta(c) + \\mathrm{NullCount}(c) = r = 3$ (`wt 3`: $1+2=3$; `wt 4`: $2+1=3$; `wt 7`: $3+0=3$).",
            "   - **Quotation Invariance Tiers**: Single quotes `'...'` denote chart-specific representations (specific $G/H$ column labels), whereas double quotes `\"...\"` denote basis-independent $\\operatorname{GL}(3,2)$-invariant theorems.",
            "3. **Stratum III — Reversible 6-Lane Byte Reader & Pure Relational Compiler (`4,309` Forms)**:",
            "   - Replaces stateless 1-character lookup tables (which conflate anagrams `WHO` vs. `HOW` and collapse `Ms` vs. `m s`) with **lossless interval occurrences `Read(P_i, P_j)`** over the 6-lane continuous byte state `(F, L, S, R, residual, previous)`:",
            "",
            "$$F' = F \\oplus b, \\quad L' = \\operatorname{rotl}_8(L, 1) \\oplus b, \\quad S' = (S + b + (F \\mathbin{\\&} b)) \\bmod 256, \\quad R' = (11(R \\oplus F') + 7) \\bmod 256.$$",
            "",
            "   - Because $11 \\times 163 \\equiv 1 \\pmod{256}$, $(F, L, S, R) \\mapsto (F', L', S', R')$ is an **exact bijection on $(\\mathbb{Z}/256\\mathbb{Z})^4$ for every byte $b$**, while `[8,4,4]` `high_vs_parity_residual = ((b >> 7) & 1) ^ parity7(cw7)` reconstructs all 256 octets without conflating UTF-8 continuation bits (`0x80..0xBF`) with parity.",
            "   - Compiles **4,309 situated forms across 59 fields** (`248` Greek/Latin alphabet bindings across `29` alphabet fields) using explicit `FIELD / OCCURRENCE / RECEIVE / FROM / THROUGH / YIELDS / RETAIN_INVERSE / RETAIN_RESIDUAL` clauses.",
            "",
            "---",
            "",
            "## 2. Geometric ASCII Operators, `@#$%` `StateField` Views & Universal Interrogative Glyphs",
            "",
            "| Token | Hex (`7-bit`) | `LingCode` Role | Exact Algebraic Action on $\\mathbb{F}_2^7$ / Multi-Lane Stream |",
            "|---|---|---|---|",
            "| `;` | `0x3B` (`0111011`) | **Primary `COMPARE`** | Computes Fano collinear 3rd point $\\mathrm{third\\_point}(A, B)$; shares `0x3B` with Greek `G_U(λ)`. |",
            "| `=` | `0x3D` (`0111101`) | Equipoise `=_R` | Coordinate equality with retained residual; shares `0x3D` with Greek `G_U(ν)`. |",
            "| Backslash (`0x5C`) | `0x5C` (`1011100`) | **Syndrome Escape** | Projects 7D token to 3D syndrome $\\backslash v = H v^\\top \\in \\mathbb{F}_2^3$; shifted 7-bit `SCENE` codeword. |",
            "| `!` / `?` | `0x21` / `0x3F` | Complement / Probe | `!` flips $v \\oplus \\mathtt{0x7F}$; `'!' ^ '?' = 0x1E` ($\\in \\ker H_{\\mathrm{std}}$, separated by lane `R` and scope). |",
            "| `--` / `::` | `0x2D^2` / `0x3A^2` | Forward / Bi-Route | Both self-cancel to `0x00` at byte 2, whereas `--` has parity-zero closure at byte 1 (`H(0x2D)=0`) while `::` stays open (`H(0x3A)=5`). |",
            "| `'` vs. `\"` | `0x27` vs. `0x22` | Chart vs. Invariant | `'...'` = single-chart local coordinate (`0x27` = 12-overtone centroid, `'X' ^ '\\'' = 0x7F`); `\"...\"` = $\\operatorname{GL}(3,2)$ invariant. |",
            "| `@ # $ %` | `40 23 24 25` | **`StateField` Views** | `@` raw 7 bits; `#` syndrome+pos (`0x23 = Σ`); `$` basin+msg (`0x24 = Τ`); `%` axes (`0x25 = Υ`). **`#(v)` + `$(v)` invert all 128 states.** |",
            "| `○ ● ◇ □ ⊂ ∵ ∿ ⊙` | `000..111` | **8 Universal Glyphs** | `○ NOW (000)`, simples `● WHEN (001), ◇ WHERE (010), □ WHAT (100)`, compounds `⊂ WHICH (011), ∵ WHY (101), ∿ HOW (110)`, `⊙ WHO (111)` (`WHEN^HOW = WHERE^WHY = WHAT^WHICH = 111`). |",
            "",
            "---",
            "",
            "## 3. Seven Machine-Verified Case, Space, Word-Modulation & Cross-Script Laws",
            "",
            "1. **Latin `0x20` Coincidence vs. Greek `Π/π` `0x20 -> 0x60` Binary Carry Seam**:",
            "   - For all 26 ASCII Latin letters (`n = 1..26`), $E_{\\mathrm{upper}}(n) = \\mathtt{0x40} \\oplus n$ and $E_{\\mathrm{lower}}(n) = \\mathtt{0x60} \\oplus n$, so subtraction and XOR coincide (`lower - upper = lower ^ upper = 0x20`).",
            "   - For the 24 ordinary Greek letters under `G_U(c) = ord(c) - 0x0380` ($G_U = n + \\mathtt{0x10}/\\mathtt{0x30} + [n \\ge 18]$), `lower - upper = 0x20` holds everywhere, **but XOR splits at `Ο/ο -> Π/π`**: `Α..Ο` (`n=1..15`) have `XOR = 0x20` (UTF-8 `CE`), `Π..Ω` (`n=16..24`) exhibit bit-5-to-bit-6 carry **`XOR = 0x60`** (splitting UTF-8 `CE A0..A9` vs. `CF 80..89` with 2-byte folded delta `0x21 = '!'`), and word-final `ς` (`U+03C2`) has **`ς ^ Σ = 0x61 = 'a'`**.",
            "2. **Functional-Alphabet 1-Bit Closure & 12-Overtone Friction Cascade**:",
            "   - $R_P(x) = (x \\oplus \\operatorname{rotl}_7(x, 1), H_{\\mathrm{std}}(x))$ has maximum fiber size $2$ across all $52$ ASCII letters, so **1 case-seat bit closes the entire 52-letter alphabet**.",
            "   - Summing Hamming distances to the operator/digit codeword triad `(%, ., 3) = (37, 46, 51)` across printable ASCII yields `1, 5, 10, 12, 15, 21, 21, 15, 12, 10, 5, 1`, placing **pure lowercase variables** (`a,b,d,k,m,n,s,u,v`) at the operator-neutral centroid (Zone 2) and **uppercase declarations/types** (`A..Z`, peaking at `'X'`) at maximum detune (Zone 4).",
            "3. **Case/Space `0x20` Conservation & Cumulative Parity-Zero Segmentation**:",
            "   - `COSINE` and `cosine` share even-length terminal XOR fold `0x1D`, yet `COSINE` has **zero** internal cumulative parity-zero cuts whereas `cosine` segments into **`cos -> 0x7F`** (`1111111`), **`in -> 0x07`** (`0000111`), and `e -> 0x65`. In `COSMOS` vs. `C O S M O S`, orthography (`Δ = 0x20`) and IPA (`ˈkɑzmoʊs -> si oʊ ɛs ɛm oʊ ɛs`, `Δ = 0x3E`) form a co-change square with codeword defect `0x20 ^ 0x3E = 0x1E`.",
            "4. **Homomorphic Boolean Word Modulation & Morphological Invariance**:",
            "   - Over `{OR, NOR, XOR, XNOR}`, $w_{ij} = \\mathrm{X}^i\\mathrm{N}^j\\mathrm{OR}$ acts homomorphically on truth tables: `'N'` (`0x4E`) negates (`^ 1111`) and `'X'` (`0x58`) strips the $uv$ overlap (`^ 0001`).",
            "   - For **every** English stem, `F(STEM + 'ING') ^ F(STEM + 'ED') = 0x41 = 'A'` (lowercase `0x61 = 'a'`), and routing `'e SP t'` through the native step transducer yields `shadow = 0x26 = '&'` (Latin *et*).",
            "5. **Purified `rX <-> xR` Non-Commutative Return Serialization**:",
            "   - Rejecting metaphysical case polarity, purified `LingCode` pairs whole-facing unattained relation `rX` against locally operational retained relation `xR` (`rX != xR`, juxtaposition $\\ne$ multiplication), preserving source preimages across all 8 Functionality Fields.",
            "",
            "---",
            "",
            "## 4. Explicit Audit Boundaries: Retracted Early Prototypes vs. Certified Laws",
            "",
            "- **Retracted early prototypes**: Early space-collapse drafts (`WHO <-> WHOM` English case inflection treated as $\\mathbb{F}_2^3$ symmetry, color/force labels, false `'zero-failure'` claims on weight-2 errors), an early uniform-`0x20` Greek case-toggle assumption (refuted at `Π..Ω`, where bit 5 carries into bit 6 to give `0x60`), and an ad hoc nonlinear `d_min = 1` basin list (superseded by linear `[7,4,3]` parity charts `standard_lsb`, `rx_cyclic_lsb`, and `sesscii_lsb`).",
            "- **Certified (Basis-Independent & Chart-Verified)**: All identities above execute deterministically with zero external dependencies in [`functionality_fields_topos_data.py --self-test`](dossier://methodologies/functionality_fields_topos_data.py) and [`unicode_math_homograph_sanitizer.py`](dossier://demonstrators/unicode_math_homograph_sanitizer.py).",
            "",
        ]
    )


def render_single_field_atlas(
    field_spec: Dict[str, Any],
    entries_by_id: Dict[str, Dict[str, Any]],
    ax_mod: Any,
    scene_cache: Dict[str, Dict[str, Any]],
    greek_op_cache: Dict[str, Dict[str, Any]],
    public_titles: Dict[str, Tuple[str, str]],
    rcnp_mod: Any,
    num_duel3_mod: Any,
    imp_engine_mod: Any,
    select_role_scene_view_fn: Any,
    greek_regime_summary_lines: Optional[List[str]] = None,
) -> str:
    """Render the standalone `00_*_ATLAS.md` for one of the 8 Corpus-Warranted Functionality Fields."""
    fnum = field_spec["field_num"]
    fid = field_spec["field_id"]
    fslug = field_spec["dir_slug"]
    primary_scene_ref = field_spec["card_scene_ref"]
    primary_sc = scene_cache[primary_scene_ref]
    low7 = field_spec["anchor_low7"] & 0x7F
    inv7 = 0x7F ^ low7
    inv7_ch = num_duel3_mod.format_inv7_display(inv7)
    fl_hex, fl_lbl = field_spec["forma_flow_wt3"]
    st_hex, st_lbl = field_spec["forma_static_wt4"]

    # Build role navigation table rows for this field
    role_rows: List[str] = []
    for idx, (rid, fname, _short_lbl) in enumerate(field_spec["role_files"], 1):
        if fname == "VAR_TECHNICAL_BRANCHES_DOSSIER.md":
            role_rows.append(
                f"| {idx} | [`VAR-*` (6 Branches + `ς`)]({fname}) | `ϵ, ϑ, ϰ, ϖ, ϱ, ϕ, ς` | "
                "Caseless Technical Symbol Branches (`U = 0`) & Word-Final Sigma | "
                "`alphabet_encoding_return` | Parent-linked across Fields 02–08 | "
                "$\\lvert K\\rvert=117$, $\\lvert H(p)\\rvert=1$ at glyph, $\\lvert N(R)\\rvert=7722$ |"
            )
            continue
        entry = entries_by_id[rid]
        glyph_str = " / ".join(entry["glyphs"])
        role_scenes = ax_mod.ALPHABET_ROLE_BY_ID[rid][4]
        sc0 = select_role_scene_view_fn(scene_cache[role_scenes[0]], tuple(entry["glyphs"]))
        fam_lower = entry["family"].lower()
        g_ops = (
            [gop for gop in ax_mod.GREEK_OPERATOR_NAMES if gop.split("_")[0].lower() == fam_lower]
            if rid.startswith("GR-")
            else []
        )
        lo_g, up_g = entry["glyphs"][0], entry["glyphs"][1]
        c_lo, s_lo, _ = _hamming7_ws(ord(lo_g))
        c_up, s_up, _ = _hamming7_ws(ord(up_g))
        case_tag = (
            f"Case-invariant `0x{c_lo:02X}` (`syn {s_lo}<->{s_up}`)"
            if c_lo == c_up
            else f"`0x{c_lo:02X}` (`s={s_lo}`) / `0x{c_up:02X}` (`s={s_up}`)"
        )
        if g_ops:
            case_tag += f"; ops: `{', '.join(g_ops)}`"
        pub_title = imp_engine_mod.sanitize_gfm_table_cell(public_titles[rid][0])
        role_rows.append(
            f"| {idx} | [`{rid}`]({fname}) | `{glyph_str}` | {pub_title} | "
            f"`{', '.join(role_scenes)}` | {case_tag} | "
            f"$\\lvert K\\rvert={sc0['carrier_size']}$, $\\lvert H(p)\\rvert={sc0['primary_horizon_min_max']}$, "
            f"$\\lvert N(R)\\rvert={sc0.get('shared_not_maybes_count', 0)}$ |"
        )

    # Build juxtaposed duality rows
    duality_rows: List[str] = []
    for pair_lbl, sc_lbl, law_txt in field_spec["juxtaposed_dualities"]:
        duality_rows.append(
            f"| {imp_engine_mod.sanitize_gfm_table_cell(pair_lbl)} | "
            f"{imp_engine_mod.sanitize_gfm_table_cell(sc_lbl)} | "
            f"{imp_engine_mod.sanitize_gfm_table_cell(law_txt)} |"
        )

    # Optional hosted equation scenes table
    scene_block_lines: List[str] = []
    if field_spec["hosted_scenes"]:
        scene_rows: List[str] = []
        for s_idx, sref in enumerate(field_spec["hosted_scenes"], 1):
            sm = scene_cache[sref]
            arch_info = rcnp_mod.classify_scene_null_archetype(sm)
            arch_code = imp_engine_mod.sanitize_gfm_table_cell(arch_info["code"])
            scene_rows.append(
                f"| {s_idx} | `{sref}` | {arch_code} | `{sm['carrier_size']}` | "
                f"`{sm['primary_horizon_min_max']}` | `{sm['joint_horizon_min_max']}` | "
                f"`{sm['unresolved_U_primary_min_max']}` | `{sm.get('shared_not_maybes_count', 0)}` |"
            )
        scene_block_lines = [
            f"### Hosted Equation Scenes in Field {fnum:02d} (`{len(field_spec['hosted_scenes'])}` of `33`)",
            "",
            "| # | Scene Reference | Null-Place Archetype | $\\lvert K\\rvert$ | $\\lvert H(p)\\rvert$ | $\\lvert H(\\Omega)\\rvert$ | `U(Obs 1)` | Impossible Pairs $\\lvert N(R)\\rvert$ |",
            "|---:|---|---|---:|---|---|---|---:|",
            *scene_rows,
            "",
        ]

    # Optional typed operations table
    sec_dossiers_num = 3
    gop_section_lines: List[str] = []
    if field_spec["hosted_greek_ops"]:
        gop_rows: List[str] = []
        for g_idx, gop in enumerate(field_spec["hosted_greek_ops"], 1):
            gm = greek_op_cache[gop]
            greg = rcnp_mod.classify_greek_op_null_regime(gm)["regime_id"].split("_", 1)[0]
            gop_rows.append(
                f"| {g_idx} | `{gop}` | `{greg}` | `{gm['carrier_size']}` | `{gm['primary_horizon_min_max']}` | "
                f"`{gm['further_horizon_min_max']}` | `{gm['joint_horizon_min_max']}` | "
                f"`{gm['unresolved_U_primary_min_max']}` | `{gm.get('shared_not_maybes_count', 0)}` | "
                f"`{gm['sample_anchor']} -> ({gm['sample_primary']}, {gm['sample_further']})` |"
            )
        gop_section_lines = [
            f"## 3. Typed Operations Hosted in Field {fnum:02d} (`{len(field_spec['hosted_greek_ops'])}` of `21`)",
            "",
            "| # | Operation | Null Regime | $\\lvert K(\\mathrm{op})\\rvert$ | $\\lvert H(p)\\rvert$ | $\\lvert H(f)\\rvert$ | $\\lvert H(\\Omega)\\rvert$ | `U(Obs 1)` | Impossible Pairs $\\lvert N(R)\\rvert$ | Sample Anchor -> `(Obs 1, Obs 2)` |",
            "|---:|---|---|---:|---|---|---|---|---:|---|",
            *gop_rows,
            "",
        ]
        if fnum == 3 and greek_regime_summary_lines:
            gop_section_lines.extend(greek_regime_summary_lines)
        sec_dossiers_num = 4

    extra_lingcode_lines: List[str] = []
    if fnum == 7:
        extra_lingcode_lines = _build_56_entry_lingcode_crosswalk_lines(entries_by_id, imp_engine_mod)

    card_lines = imp_engine_mod.render_implicative_kernel_card(
        role_id=field_spec["atlas_role_id"],
        sym_disp=f"`{fid}` (${field_spec['subtopos_symbol']}$)",
        op_name=f"Field {fnum:02d} Macro-Field Atlas — {field_spec['short_title']}",
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_ch=inv7_ch,
        seat844_idx=field_spec["seat844_idx"],
        seat844_p_word=f"seat_{field_spec['seat844_idx']:02d}",
        bound_carrier=(
            f"{len(field_spec['role_files'])} co-hosted Latin/Greek/Variant dossiers, "
            f"{len(field_spec['hosted_scenes'])} hosted scene(s), and {len(field_spec['hosted_greek_ops'])} hosted typed operation(s)"
        ),
        bound_quotient=field_spec["lawvere_tierney_modality"],
        bound_section=(
            f"Right-scoped `[7,4,3]`/`[8,4,4]` complement pair `{fl_hex}` ({fl_lbl}) $\\leftrightarrow$ `{st_hex}` ({st_lbl}) "
            f"with `{fl_hex} ^ {st_hex} = 0x7F` ($H c^\\top = 0$)"
        ),
        bound_void=(
            f"Complementary axis pair {field_spec['counter_corollary_pair']}; silent axes held in "
            f"{field_spec['rosetta_wt4_companion']} and cross-field pullback intertwiners"
        ),
        selective_null_desc=(
            f"$H c^\\top = 0$ on active support; overclaiming silent axis $j$ yields nonzero syndrome $H(c \\oplus e_j)^\\top = H_{{\\mathrm{{col}}}}(j) \\ne 0$"
        ),
        are_oeis="Floor quotient $\\lfloor n/k \\rfloor$, modular remainder $n \\bmod k$, divisibility incidence $[d \\mid n]$, `[7,4,3]` weight enumerator $1 + 7z^3 + 7z^4 + z^7$",
        not_oeis="Zero overclaim syndrome $H c^\\top = 0$ on right-scoped active axes; zero closed-loop coboundary $\\oint \\Delta = 0$",
        collapsible=True,
    )

    lines = [
        f"# Functionality Field {fnum:02d} (`{fid}`) — {field_spec['short_title']}",
        "",
        f"> **Location**: `{FIELDS_ROOT_NAME}/{fslug}/` · **Field Carrier**: ${field_spec['subtopos_symbol']}$ · **[Field of Fields Hub](dossier://{FIELDS_ROOT_NAME}/README.md)** · **[Common `LingCode` Crosswalk](dossier://{FIELDS_ROOT_NAME}/07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md)**  ",
        f"> **`[7,4,3]` / `[8,4,4]` Right-Scoping Pair**: `{fl_hex}` {fl_lbl} $\\leftrightarrow$ `{st_hex}` {st_lbl} (`{fl_hex} ^ {st_hex} = 0x7F`) · **7-Bit Complement Shell**: {field_spec['rosetta_wt3_connector']} $\\leftrightarrow$ {field_spec['rosetta_wt4_companion']}",
        "",
        *card_lines,
        "## 1. Corpus Warrants, Field Scope Condition & Hamming Right-Scoping",
        "",
        f"- **Field Scope & Compatibility Condition (${field_spec['subtopos_symbol']}$)**: {field_spec['lawvere_tierney_modality']}",
        f"- **Primary Corpus Warrants**: `{'; '.join(field_spec['rr_proof_families'])}`.",
        f"- **Hamming `[7,4,3]` / `[8,4,4]` Right-Scoping**: Field {fnum:02d} pairs `{fl_hex}` ({fl_lbl}; {field_spec['rosetta_wt3_connector']}) with its exact 7-bit complement `{st_hex}` ({st_lbl}; {field_spec['rosetta_wt4_companion']}, `{fl_hex} ^ {st_hex} = 0x7F`). Overclaiming an unclaimed axis $j$ yields nonzero syndrome $s = H(c \\oplus e_j)^\\top = H_{{\\mathrm{{col}}}}(j) \\ne 0$, while lifting to self-dual `[8,4,4]` ($C_8 = C_8^\\perp$) separates 1-bit displacements from 2-bit boundary aliases.",
        f"- **Complementary Axis Pair**: {field_spec['counter_corollary_pair']}.",
        "",
        "### Co-Inhabiting Foundational, Operator, Numeral, Presentation, Concept & Demonstrator Modules",
        *[f"- {plink}" for plink in field_spec["peer_corpus_links"]],
        "",
        "### Cross-Field Pullback Intertwiners ($\\epsilon_2(Tx, c') = \\epsilon_1(x, T^\\sharp c')$)",
        *[f"- {pb}" for pb in field_spec["cross_field_pullbacks"]],
        "",
        "## 2. Multi-Role Scene Relations Across Latin, Greek & Symbolic Coordinates",
        "",
        "| Co-Present Roles in the Scene | Standardized Relation, Scene or Law | Simultaneous Scene Equation & Retained Distinctions |",
        "|---|---|---|",
        *duality_rows,
        "",
        *scene_block_lines,
        *gop_section_lines,
        f"## {sec_dossiers_num}. Co-Hosted Latin, Greek & Variant Role Dossiers in Field {fnum:02d} (`{len(field_spec['role_files'])}` Files)",
        "",
        "| # | Role ID & Dossier Link | Glyphs | Functional & Mathematical Title | Checked Scene(s) | `[7,4,3]` Case-Center & Typed Ops | Domain & Impossible-Pair Metrics |",
        "|---:|---|---|---|---|---|---|",
        *role_rows,
        "",
        *extra_lingcode_lines,
    ]
    return "\n".join(lines)


def render_fields_master_readme() -> str:
    """Render `dossiers/FIELDS/README.md` — the GitHub landing page for the 8 Corpus-Warranted
    Functionality Fields right-scoped by `[7,4,3]` / `[8,4,4]` Hamming relations and unified in Common `LingCode`."""
    summary = verify_functionality_fields_bijections()
    field_table_rows: List[str] = []
    for f in FUNCTIONALITY_FIELDS_8:
        fnum = f["field_num"]
        fslug = f["dir_slug"]
        atlas_rel = f"{fslug}/{f['atlas_filename']}"
        fl_hex, _ = f["forma_flow_wt3"]
        st_hex, _ = f["forma_static_wt4"]
        lat_cnt = sum(1 for r, _, _ in f["role_files"] if r.startswith("LAT-"))
        gr_cnt = sum(1 for r, _, _ in f["role_files"] if r.startswith("GR-"))
        var_str = " + `VAR-*`/`ς`" if f["extra_var_roles"] else ""
        roles_preview = ", ".join(f"[`{r}`]({fslug}/{fn})" for r, fn, _ in f["role_files"])
        if fnum == 7:
            roles_preview = (
                f"[`LingCode Spec`]({fslug}/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md), "
                + roles_preview
            )
        field_table_rows.append(
            f"| **`0{fnum}`** | **[`{f['suite_short_name']}`]({atlas_rel})**<br>`{fslug}/` | "
            f"`{fl_hex} <-> {st_hex}`<br>{f['rosetta_wt3_connector'].split(' (')[0]} $\\leftrightarrow$ {f['rosetta_wt4_companion'].split(' (')[0]} | "
            f"`{len(f['hosted_scenes'])}` scenes · `{len(f['hosted_greek_ops'])}` ops · `{lat_cnt}` Latin + `{gr_cnt}` Greek{var_str} | "
            f"{roles_preview} |"
        )

    return "\n".join(
        [
            "# Field of Fields (`FIELDS/01..08`) — Eight Hamming-Right-Scoped Macro-Fields, Scientific Case Laws & Common `LingCode`",
            "",
            "These 60 files include 51 role dossiers, eight atlases and one grammar. The index connects 139 roles, 33 equation scenes, 21 operations, 19 demonstrations and 12 collections of mathematical arguments.",
            "",
            "Why eight addresses? Complementing all seven bits preserves this code and fixes no word. The sixteen words therefore give eight orbits. Assigning topics to those orbits is an editorial choice. A topic may depend on several others. Each proposed projection, section and comparison below needs its own definitions and proof.",
            "",
            "$$\\mathcal{E}_F \\;=\\; \\mathrm{Sh}(\\mathcal{C}_F, J_F), \\qquad 0 \\longrightarrow \\ker(q_F; s_F) \\stackrel{\\iota}{\\longrightarrow} K_F \\underset{s_F}{\\stackrel{q_F}{\\rightleftarrows}} I_F \\longrightarrow 0, \\qquad \\epsilon_2(Tx, c') \\;=\\; \\epsilon_1(x, T^\\sharp c').$$",
            "",
            "---",
            "",
            "## 1. Addresses and roles in mathematical notation",
            "",
            "1. **Eight Peer Macro-Fields Right-Scoped by `1 + 7 + 7 + 1 = 16` (`[7,4,3]`) & `[8,4,4]` Parity**:",
            "   - **Fields `01..07`** occupy the **seven disjoint `wt-3 <-> wt-4` Fano complement pairs** (`c ^ 0x7F`, $d_H = 7$): **Relations** (`0x52 'R' <-> 0x2D '-'`), **Logic & Composition** (`0x2A '*' <-> 0x55 'U'`), **Arithmetic** (`0x34 '4'/δ <-> 0x4B 'K'`), **Numerals & Codes** (`0x19 Ι <-> 0x66 'f'/Φ`), **Notation** (`0x61 'a'/Ρ <-> 0x1E Ξ`), **Description** (`0x4C 'L' <-> 0x33 '3'/γ`), and **Common `LingCode`** (`0x07 η <-> 0x78 'x'`). Overclaiming a silent axis $j$ yields nonzero syndrome $H(c \\oplus e_j)^\\top = H_{\\mathrm{col}}(j) \\ne 0$.",
            "   - **Field `08` (`08_PHYSICS`)** occupies the **`0x00 <-> 0x7F` vacuum/whole conservation envelope** lifted to self-dual `[8,4,4]` ($C_8 = C_8^\\perp$), housing **all `20` constitutive physical scenes** cleanly inside 5 internal physical regimes (`8a` Port-Hamiltonian, `8b` Gauge/EM/Coenergy, `8c` Thermochemical/Schur, `8d` Quantum/Kraus/QEC, `8e` 7-Axis SI Constants) without crowding out its seven mathematical and linguistic peers.",
            "   - **Co-Equal `[7,4,3]` Chart Intertwiner $\\Phi_{\\mathrm{syn}}$ (Zero Primary-Source Hierarchy)**: Any two full-rank $3\\times 7$ `PG(2,2)` parity-check matrices (such as column-lexicographic $H_{\\mathrm{lex}} = (\\mathtt{0x55}, \\mathtt{0x66}, \\mathtt{0x78})$ with column syndromes $(1,2,3,4,5,6,7)$ and systematic $H_{\\mathrm{sys}}$ with column syndromes $(1,2,4,3,5,6,7)$) intertwine bijectively via the unique column permutation $\\Phi_{\\mathrm{syn}}$ matching identical syndrome columns ($H_{\\mathrm{sys}}\\,P_{\\Phi_{\\mathrm{syn}}} = H_{\\mathrm{lex}}$, fixing `WHAT` at $s = 2$). Neither chart is a mathematical parent of the other.",
            "2. **Case, spacing and meaning**",
            "   - In unit notation `ms` is a millisecond, `Ms` a megasecond and `m s` a metre times a second. In `M s` the prefix `M` stands alone and has no unit to modify. Elsewhere an uppercase letter can name an operator or an element. Its role depends on the formula and its conventions.",
            "   - On 7-bit carriers, all 26 ASCII Latin pairs satisfy `lower - upper = lower ^ upper = 0x20`, whereas ordinary Greek `G_U` (`ord(c) - 0x0380`) satisfies `lower - upper = 0x20` everywhere **but jumps in bitwise XOR at the `Ο/ο -> Π/π` binary carry seam**: `0x20` on `Α..Ο` (`15` pairs), **`0x60` on `Π..Ω` (`9` pairs)**, and **`0x61 = 'a'` on `Σ <-> ς`**, while unpaired `<compat>` variants (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ`) sit at `U = 0` to prevent intra-formula collision.",
            "3. **Cross-Script `16`-Codeword Partition & Common `LingCode` Convergence ([`07_LINGCODE`](07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md))**:",
            f"   - Neither script alone spans the 16 `[7,4,3]` centers: **`6` Greek-only** (`{', '.join(summary['case_invariant_partition_16']['greek_only_6'])}`) + **`2` Shared** (`{', '.join(summary['case_invariant_partition_16']['shared_latin_greek_2'])}`: `A/a, Ρ/ρ` at `0x61` and `F/f, Φ/φ` at `0x66`) + **`5` Latin-only** (`{', '.join(summary['case_invariant_partition_16']['latin_only_5'])}`) + **`2` ASCII operators** (`'*'=0x2A, '-'=0x2D`) + **`0x7F`** = **`16`**, while `30` lowercase Greek codeword XOR pairs (`11` at `0x07`, `9` at `0x78`, `10` at `0x7F`) partition all `25` glyphs into `4 K_4 + 1 K_3 + 3 K_2 = 25`.",
            "   - [Common LingCode](07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md) tracks 4,309 occurrences across 59 fields. At a known byte the four state updates can be reversed. The six entries also include the residual and previous byte. Reconstructing the earlier values of these entries requires separate evidence.",
            "",
            "---",
            "",
            "## 2. Directory of the Eight Functionality Fields (`FIELDS/01..08`)",
            "",
            "| Field | Macro-Field & Comparative Atlas | `[7,4,3]` / `[8,4,4]` Pair | Hosted Scenes, Ops & Co-Hosted Roles | Role Dossiers & Specifications in Folder |",
            "|---:|---|---|---|---|",
            *field_table_rows,
            "",
            "---",
            "",
            "## 3. CLI Verification & Cross-Field Lookup",
            "",
            "```bash",
            "# Verify the eight field bijections, Vieta trace, SI case squares and the four reversible byte lanes for a known byte. The six-lane record also retains residual and previous.",
            "python3 -B -W error methodologies/functionality_fields_topos_data.py --self-test",
            "",
            "# Run the standalone UTF-8 Homograph, SI Case-Space & LingCode Readhead Demonstrator:",
            "python3 -B -W error demonstrators/unicode_math_homograph_sanitizer.py",
            "",
            "# Look up any Latin, Greek, or Variant role and its cross-field intertwiners:",
            "python3 methodologies/implicative_math_engine.py --lookup \"LAT-M\"",
            "python3 methodologies/implicative_math_engine.py --lookup \"GR-sigma\"",
            "python3 methodologies/implicative_math_engine.py --intertwine \"LAT-Q\" \"GR-rho\"",
            "```",
            "",
            "---",
            "",
            "## 4. Returning from the decimal field",
            "",
            "The values of floor(10r/7) for r from 0 to 6 exclude 3, 6 and 9. Reflection through d ↦ 9−d exchanges 9 and 0 while leaving 3 and 6 tied by membership. Which translations exclude each digit? For 3 the starts are {0,4,7}. For 6 they are {0,3,7}. The sum of the excluding starts is 3d−18 modulo ten. This identifies every digit. With a common unknown shift the differences still identify every relative displacement.",
            "",
            "Including the endpoint at r = 7 gives jumps of two at steps 3, 5 and 7. Their bitwise XOR is 1. Toggle step 1 and take the complement among the seven steps to obtain {2,4,6}. Flipping one bit changes the syndrome. Re-encoding a changed message preserves it. In [the timing example](../org_constellation/ascii-hamming-silicon/README.md#what-the-preceding-byte-can-establish), even the exact set of affected lanes leaves the signed timing changes undetermined.",
            "",
            "The [bridge and its inverses](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md) give the five positive and five negative directions, the restricted two-dimensional negative sector and the four-symbol extension at positions 3 and 6. Its binary words return the sixteen extended Hamming words. A binary length-ten code of distance four cannot carry six bits.",
            "",
        ]
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify 8 Corpus-Warranted Functionality Fields, Scientific Case Laws & Common LingCode Bijections"
    )
    parser.add_argument("--self-test", action="store_true", help="Run exhaustive Functionality-Field & LingCode verification")
    parser.parse_args(argv)
    res = verify_functionality_fields_bijections()
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
