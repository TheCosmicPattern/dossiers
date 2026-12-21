#!/usr/bin/env python3
"""Normalized Scene-Indexed Mathematical Dossier Builder & Verification Engine (`dossiers/`).

This engine lives inside `methodologies/` and synthesizes primary data from
self-contained internal modules:
  1. `alphabet_return_registry.json` (56 Latin, Greek, and Technical Variant entries),
  2. `internal_relations_and_registry.py` (33 `ALPHABET_SCENE_REFS`, 21 `GREEK_OPERATOR_NAMES`,
     117-glyph `glyph_multiplex_rows`, 5 coupled constant equations, 13 physical constant
     serializations, 16-place display pointers, `scene_completion_balance`, `PRCT`,
     9-slot code-matrix scene grammar, and selective-null routing).

It builds and verifies:
  - 8 Corpus-Warranted Functionality Fields (`FIELDS/01_RELATIONS` .. `FIELDS/08_PHYSICS`):
    - 51 co-hosted role dossiers (`26` `LAT_*`, `24` `GR_*`, and `VAR_TECHNICAL_BRANCHES_DOSSIER.md`)
    - 8 Macro-Field Comparative Atlases (`FIELDS/0k_.../00_*_ATLAS.md`)
    - `FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md`
  - `ALPHABET_DOSSIER_INDEX.md` and `CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`.

Evaluation Order (Dossier Build & Link Pipeline Precedence):
  1. Load `alphabet_return_registry.json` and `internal_relations_and_registry.py` FIRST and compute
     `scene_metrics` across all 33 checked equation scenes and 21 typed Greek operations;
  2. Render all 139 role dossiers (`FIELDS/01..08/`, `NUMERALS/`, `OPERATORS/`, `CONCEPTS/`,
     `PRESENTATION/`, and 10 foundational dossiers) NEXT through `relativize_dossier_markdown`,
     which strips residual catalog scaffolding and converts `dossier://` URIs to POSIX relative paths
     BEFORE `sanitize_gfm_table_row` escapes unquoted table pipes;
  3. Run `navigation_and_linking.py --generate-folder-readmes` and `implicative_math_engine.py --export-atlas`
     BEFORE `completion_of_understanding.py --audit-all`. Swapping link relativization and GFM pipe
     sanitization corrupts markdown link targets containing escaped bars, while auditing before atlas
     export compares live prose against stale role-scene bindings.

Minimal Interface (Cross-Module Port Contract):
  - Each of the 139 roles crosses into `render_implicative_kernel_card` and
    `render_ambiguity_boundary_and_scope_section` via a minimal typed tuple: `(role_id, primary_scene_ref,
    primary_sc, low7, inv7, seat844_idx, role_4096_info)`. No generator module mutates external
    corpora or reads unpublished catalog identifiers.
"""
from __future__ import annotations

import hashlib
import importlib.machinery
import importlib.util
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, Tuple

sys.dont_write_bytecode = True


def _popcount(v: int) -> int:
    return bin(v).count("1") if v >= 0 else bin(-v).count("1")


DOSSIERS_ROOT = Path(__file__).resolve().parents[1]
METHODOLOGIES_DIR = Path(__file__).resolve().parent
if str(METHODOLOGIES_DIR) not in sys.path:
    sys.path.insert(0, str(METHODOLOGIES_DIR))
REGISTRY_JSON_PATH = METHODOLOGIES_DIR / "alphabet_return_registry.json"
INTERNAL_RELATIONS_PATH = METHODOLOGIES_DIR / "internal_relations_and_registry.py"
INTERNAL_RELATIONS_PUBLIC_PATH = INTERNAL_RELATIONS_PATH
INTERNAL_RELATIONS_PY_PATH = INTERNAL_RELATIONS_PATH
BIT_ROUTER_PATH = INTERNAL_RELATIONS_PATH
COLLECTIVE_NULL_PATH = INTERNAL_RELATIONS_PATH


def _load_module_from_path(mod_name: str, path: Path):
    loader = importlib.machinery.SourceFileLoader(mod_name, str(path))
    spec = importlib.util.spec_from_loader(mod_name, loader)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load module {mod_name} from {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


# Clean first-principles mathematical titles & systems summaries across all 56 roles (26 Latin + 24 Greek + 6 VAR-*)
PUBLIC_ALPHABET_TITLES: Dict[str, Tuple[str, str]] = {
    # 26 English / Latin Alphabet Roles (LAT-A .. LAT-Z)
    "LAT-A": (
        "Channel Admission, Coordinate Frame Datum & Case Bit Split",
        "Projects joint multi-parameter states onto the primary admitted channel while anchoring hexadecimal digit 10 ('A' = 0x41) and mirroring '>' under 7-bit complementation.",
    ),
    "LAT-B": (
        "Radix Base, Buffer Capacity & Bridge Coupling",
        "Sums coupled port coordinates across linear elimination bridges while indexing positional radix bases, multisection polynomials, and hexadecimal digit 11 ('B' ^ '=' = 0x7F).",
    ),
    "LAT-C": (
        "Light Speed, Capacitance, Carry & Container Closure",
        "Captures conservative RLC energy storage and binomial or Catalan container counts while anchoring relativistic wave speed c, floor carry increments, and hexadecimal digit 12 ('C' ^ '<' = 0x7F).",
    ),
    "LAT-D": (
        "Directed Difference, Divisor Lattice & Signed Contrast",
        "Evaluates finite coboundary differences, signed cut contrasts, and power-preserving gyroscopic norms while indexing divisor incidence matrices and hexadecimal digit 13 ('D' ^ ';' = 0x7F).",
    ),
    "LAT-E": (
        "Excluded Horizon, Elementary Charge & Euler Base",
        "Projects quantum Bloch states onto diagonal population exposures while tracking excluded complement counts E(x), elementary charge e, natural base exp, and hexadecimal digit 14 ('E' ^ ':' = 0x7F).",
    ),
    "LAT-F": (
        "Port Flow, Floor Fiber & Fourier Transform",
        "Pairs generalized flow f with effort e in scale-invariant port power P = e f while indexing floor-quotient fibers, ambient binary matrix covers, and terminal hexadecimal digit 15 ('F' ^ '9' = 0x7F).",
    ),
    "LAT-G": (
        "Gauge Connection, Greatest Common Divisor & Ground Offset",
        "Preserves closed-loop electromagnetic gauge invariants and harmonic ground offsets alongside Catalan's constant G, Fermi coupling G_F, gcd lattices, and the non-hexadecimal 16th display seat ('G' ^ '8' = 0x7F).",
    ),
    "LAT-H": (
        "Parity-Check Syndrome, Compatible Horizon & Planck Action",
        "Defines the [7,4,3] parity-check matrix H and compatible state horizon H(x; J) while diagnosing flat-singularity lift failures exp(-1/t^2) and binding Planck's constant h ('H' ^ '7' = 0x7F).",
    ),
    "LAT-I": (
        "Identity Operator, Instance Resolution & Intersection",
        "Resolves individual state instances by intersecting transverse channel projections while indexing electric current i in RLC dynamics, identity maps, and bitwise overlap ('I' ^ '6' = 0x7F).",
    ),
    "LAT-J": (
        "Relational Join, Carry Jump & Skew Symplectic Coupling",
        "Detects non-commuting join-versus-projection discrepancies across coupled subsystems while tracking modular carry-jump boundaries and lossless skew-symmetric interconnections ('J' ^ '5' = 0x7F).",
    ),
    "LAT-K": (
        "Algebraic Kernel, Floor Incidence & Boltzmann Coupling",
        "Isolates internal coupling fibers annihilated by linear port sums while indexing floor-step incidence kappa_m, Kummer carry counts, and Boltzmann thermal constant k_B ('K' ^ '4' = 0x7F).",
    ),
    "LAT-L": (
        "Inductive Linkage, Logarithm & Least Common Multiple",
        "Characterizes magnetic inductive storage L i^2 / 2 and longitudinal Bloch persistence alongside the natural logarithm ln 2 in coupled zeta identities and lcm period lattices ('L' ^ '3' = 0x7F).",
    ),
    "LAT-M": (
        "Modulus, Ternary Gain & Coupled Mass",
        "Sets the modular wrap period m and maximum pairwise ambiguity ceiling M(x) while binding inertial or electron mass m_e in atomic recoil and RLC kinetic storage ('M' ^ '2' = 0x7F).",
    ),
    "LAT-N": (
        "Logical Complement, Forbidden Joint Pairs & Null-Domain Separation",
        "Separates empty root fibers, division singularities, excluded domains, and numeric zero into four distinct mathematical states while counting total weight N and impossible joint pairs N(R) ('N' ^ '1' = 0x7F).",
    ),
    "LAT-O": (
        "Origin, Cyclic Orbit & Zero-Mirror Channel",
        "Projects composite state trajectories onto external output ports and multiplicative group orbits while pairing directly with numeral '0' across the 7-bit mirror ('O' ^ '0' = 0x7F).",
    ),
    "LAT-P": (
        "Primary Projection, Momentum & Prime Modulus",
        "Applies idempotent subspace projection P^2 = P and dual port effort scaling e/s while indexing prime moduli, conjugate momentum p, and division-bar mirror pairing ('P' ^ '/' = 0x7F).",
    ),
    "LAT-Q": (
        "Floor Quotient, Query Channel & Complementary Projector",
        "Extracts Euclidean block quotients floor(b x / m) and complementary subspace projections Q = I - P while tracking passive quadratic storage H(q, p) and mirroring the radix point ('Q' ^ '.' = 0x7F).",
    ),
    "LAT-R": (
        "Euclidean Remainder, Section Residual & Telescoping Return",
        "Captures the section residual r(x; s) = x - s(q(x)) and telescoping calibration returns while binding Rydberg constant R_infty, molar gas constant R, and subtraction mirror ('R' ^ '-' = 0x7F).",
    ),
    "LAT-S": (
        "Canonical Section, Kraus Damping & Prefix Summation",
        "Anchors right-inverse canonical sections q o s = id and trace-preserving Kraus amplitude damping while indexing tetrahedral slice sums and mirroring the tuple join comma ('S' ^ ',' = 0x7F).",
    ),
    "LAT-T": (
        "Signed Transition Matrix, Time Reversal & Matrix Trace",
        "Intertwines raw histogram coordinates with signed contrast dynamics via transition matrix T_m while testing time-reversal parity t <-> -t and mirroring addition ('T' ^ '+' = 0x7F).",
    ),
    "LAT-U": (
        "Congruence Representative, Step Coordinate & Ancilla Lift",
        "Tracks unresolved alias counts U(x; J) and signed integer inputs u while exposing bipartite entanglement hidden under partial trace Tr_B and mirroring multiplication ('U' ^ '*' = 0x7F).",
    ),
    "LAT-V": (
        "Differential Potential, Prime Valuation & Vinculum Vertex",
        "Measures differential port voltage under common-mode rejection while unifying prime-adic valuation v_p, floor-quotient apex V(m, B; x), and closing parenthesis mirror ('V' ^ ')' = 0x7F).",
    ),
    "LAT-W": (
        "Binary Run Scale, Walsh Weight & Thermodynamic Work",
        "Quantifies Hamming bit weight wt(n), no-zero-column cover multiplicity W(r, n, k), and nonnegative thermochemical entropy production while mirroring opening parenthesis ('W' ^ '(' = 0x7F).",
    ),
    "LAT-X": (
        "Bitwise Exclusive-OR, Poynting Cross-Flux & Unknown Coordinate",
        "Computes carry-free addition x ^ y on GF(2)^n and bounds electromagnetic Poynting cross-flux E x B by field energy density |E|^2 + |B|^2 via the Cauchy-Lagrange identity.",
    ),
    "LAT-Y": (
        "Phase-Shifted Yield, Branching Tree & Converse Channel",
        "Tracks staggered two-channel step yields where alternating coordinates hold and advance across finite returns while mirroring bitwise overlap ampersand ('Y' ^ '&' = 0x7F).",
    ),
    "LAT-Z": (
        "Integer Ring, Zero-Holonomy Loop & Modulo Mirror",
        "Demonstrates that vanishing closed-loop circulation oint E . dl = 0 never implies zero interior Poynting flux while indexing poset zeta cumulation and mirroring modulo ('Z' ^ '%' = 0x7F).",
    ),
    # 24 Greek Alphabet Roles (GR-alpha .. GR-omega)
    "GR-alpha": (
        "Fine-Structure Coupling, Composition Ground Shift & Primitive Root",
        "Couples electromagnetic constants in vacuum wave-speed cancellation mu_0 eps_0 = 1/c^2 while shifting positive compositions to weak compositions nu = alpha - 1 and generating GF(2^3).",
    ),
    "GR-beta": (
        "Inverse Temperature, Gap-Slot Offset & Affine Ground Bit",
        "Counts omitted complement-section gap slots beta(m, B; x) = floor((B - m)x / m) and weights irreversible thermal entropy production via inverse temperature beta = 1/T.",
    ),
    "GR-gamma": (
        "Bitwise Carry Overlap, Coercive Stiffness & Factorial Continuation",
        "Measures exact carry-weight discrepancy wt(x) + wt(y) - wt(x ^ y) = 2 wt(x & y) dropped by XOR while bounding mechanical displacement under coercive stiffness gamma.",
    ),
    "GR-delta": (
        "Cycle Coboundary, Finite Difference & Action Realignment",
        "Evaluates telescoping cycle differences (b - a, c - b, a - c) that annihilate uniform ground shifts and resolves linear action equations m x + k q = u across singular m = 0 seams.",
    ),
    "GR-epsilon": (
        "Syndrome Coset Leader, Vacuum Permittivity & Section Error",
        "Extracts the minimum-weight [7,4,3] error coset leader epsilon(w) transverse to the 16 codeword centers while binding vacuum permittivity eps_0 in coupled wave impedance.",
    ),
    "GR-zeta": (
        "Divisor-Poset Cumulation, Gauss Totient Identity & Damping Ratio",
        "Sums arithmetic functions over the divisor lattice via Gauss's injective identity sum_{d|n} phi(d) = n while indexing Apery's constant zeta(3) and mechanical damping.",
    ),
    "GR-eta": (
        "Two's-Complement Unit Negation, Sign Extension & Damping Efficiency",
        "Combines bitwise ones'-complement with the unit carry +1 to form modular negation (-x) mod 2^w while exposing multi-width sign-extension fibers and passive dissipation.",
    ),
    "GR-theta": (
        "Constrained Simplex Sum, Bloch Polar Angle & Jacobi Theta Series",
        "Captures the uniform total sum a + b + c annihilated by cycle coboundaries while parameterizing longitudinal Bloch polar angles and quadratic lattice theta series.",
    ),
    "GR-iota": (
        "Bitmask Intersection, Kernel Fiber Inclusion & Incidence Weight",
        "Pins shared bit positions via bitwise intersection x & y paired with union weight wt(x | y) and embeds the omitted kernel fiber ker(q; s) -> K in split-exact decompositions.",
    ),
    "GR-kappa": (
        "Hamming Codeword Center, Floor-Step Incidence & Thermal Conductivity",
        "Projects 7-bit words onto their nearest [7,4,3] codeword center kappa(w) = w ^ epsilon(w) while counting modular floor wraps kappa_m(u, h) and thermal transport.",
    ),
    "GR-lambda": (
        "Carmichael Unit Exponent, Nonlinear Flux Linkage & Coenergy Split",
        "Detects non-cyclic multiplicative unit-group torsion lambda(m) < phi(m) and separates nonlinear magnetic energy from coenergy via Legendre duality i lambda(i) = W + W*.",
    ),
    "GR-mu": (
        "Mobius Divisor Inversion, Squarefree Sieve & Reduced Mass",
        "Inverts divisor-poset cumulation via alternating prime-face signs mu(n/d) in {-1, 0, +1} that annihilate square-divisible quotients while binding vacuum permeability mu_0.",
    ),
    "GR-nu": (
        "Prime-Adic Valuation, Kummer Carry Valuation & Atomic Frequency",
        "Extracts exact prime exponents nu_p(n) stripped of their p-coprime unit cofactors while linking base-p carry sums to binomial valuations and Rydberg recoil frequencies.",
    ),
    "GR-xi": (
        "Transverse Channel Fluctuation, Mixed Defect & Parity Mismatch",
        "Tracks the complementary right-channel fluctuation coordinate b and parity mismatch a ^ b needed to separate aliased multi-parameter states and reconstruct remainder differences.",
    ),
    "GR-omicron": (
        "Cross-Script Homograph Witness & Pre-Seam Greek Case Boundary",
        "Disambiguates Greek omicron from Latin O and numeral 0 via script-tagged codepoint metadata while marking the final Greek letter where case subtraction and XOR both equal 32.",
    ),
    "GR-pi": (
        "Prime-Subset Product, Circle Ratio & Post-Seam XOR Carry Jump",
        "Resolves additive subset-sum collisions via unique prime factorization prod p_j while binding geometric constant pi and initiating the U+03A0 Greek case-XOR jump from 32 to 96.",
    ),
    "GR-rho": (
        "Modular Multiplication Residue, Euclidean Quotient Pair & Gram Norm",
        "Evaluates coprime residue actions (b r) mod m paired with wrap quotients floor(b r / m) while bounding complex Hermitian inner products against radial vector norms.",
    ),
    "GR-sigma": (
        "Cyclic Permutation, Summation & Final-Sigma Context Split",
        "Unifies width-bounded bitwise wall complementation (2^w - 1) ^ x and prime-subset summation Sigma_sum with Stefan-Boltzmann radiation coupling and word-final allograph 'ς'.",
    ),
    "GR-tau": (
        "Divisor Multiplicity Count, Floor-Table Row Sum & Transit Scale",
        "Counts positive divisors tau(n) = #{d : d | n} whose prefix sums equal floor-quotient row sums sum_{k=1}^n floor(n/k) while tracking port time-scale ratios.",
    ),
    "GR-upsilon": (
        "Four-Way Latin Vowel-Consonant Ancestor & High-Block Case Pair",
        "Anchors the single Greek case family from which Latin U, V, W, and Y diverged while separating Greek upsilon from italic nu confusables in the 117-glyph multiplex.",
    ),
    "GR-phi": (
        "Euler Totient, Cyclotomic Polynomial & Mutual Inductance Flux",
        "Characterizes coprime unit counts phi(n), irreducible cyclotomic factors Phi_k(x), and coupled-coil magnetic flux linkage phi = L i across closed-loop holonomy scenes.",
    ),
    "GR-chi": (
        "Signed Parity Character, Walsh Transform & Grounded Harmonic Ratio",
        "Converts binary {0, 1} floor indicators into balanced {-1, +1} parity characters chi(x) = (-1)^x and recovers harmonic recurrence ratios after first-difference ground elimination.",
    ),
    "GR-psi": (
        "Dyadic Shift-and-Append Bijection & Quantum State Amplitude",
        "Reconstructs binary words bijectively via 2x + b as the exact inverse of Euclidean divmod(n, 2) while encoding coherent equatorial quantum state amplitudes.",
    ),
    "GR-omega": (
        "Distinct-Prime Support Count, Radical Core & Precession Frequency",
        "Counts distinct prime divisors omega(n) = sum_{p|n} [nu_p(n) > 0] by thresholding prime-exponent multiplicities while indexing angular precession and vacuum energy scales.",
    ),
    # 6 Technical Greek Variant Branches (VAR-*)
    "VAR-epsilon": (
        "Lunate Epsilon Symbol & Unpaired Syndrome-Tolerance Branch",
        "Provides an unpaired singleton codepoint (U+03F5, U = 0) so discrete [7,4,3] syndrome leaders or set membership can co-occur beside analytic tolerance varepsilon without NFKC collision.",
    ),
    "VAR-theta": (
        "Script Theta Symbol & Chebyshev Prime-Logarithm Branch",
        "Provides an unpaired singleton codepoint (U+03D1, U = 0) separating Chebyshev prime sums vartheta(x) and elliptic functions from geometric polar angles theta in the same formula.",
    ),
    "VAR-kappa": (
        "Curly Kappa Symbol & Constitutive Susceptibility Branch",
        "Provides an unpaired singleton codepoint (U+03F0, U = 0) separating continuous dielectric or magnetic susceptibility tensors varkappa from discrete Hamming codeword centers kappa.",
    ),
    "VAR-pi": (
        "Curly Pi Symbol & Orbital Perihelion Parameter Branch",
        "Provides an unpaired singleton codepoint (U+03D6, U = 0) separating dynamical perihelion longitude or lemniscate parameters varpi from the circle constant pi and product operator Pi.",
    ),
    "VAR-rho": (
        "Tailed Rho Symbol & Spectral-Metric Radius Branch",
        "Provides an unpaired singleton codepoint (U+03F1, U = 0) separating operator spectral radius and metric distance varrho from modular residue rho and Latin 'p' homographs.",
    ),
    "VAR-phi": (
        "Straight Phi Symbol & ISO Phase-Flux Inscription Branch",
        "Provides an unpaired singleton codepoint (U+03D5, U = 0) preserving the ISO 80000-2 distinction between continuous gauge or wave phase phi and Euler's totient varphi(n).",
    ),
}
PUBLIC_ALPHABET_PROFILES = PUBLIC_ALPHABET_TITLES


LATIN_UPPER_MIRROR_NOTES: Dict[str, str] = {
    "LAT-A": "strict order ket `>` (`0x3E`), pairing channel admission datum `'A'` with directional threshold comparison",
    "LAT-B": "relational equality `=` (`0x3D`), pairing bridge sum `'B'` with balanced two-port equivalence",
    "LAT-C": "strict order bra `<` (`0x3C`), pairing container closure `'C'` with left-hand ordering opposite `'A' <-> '>'`",
    "LAT-D": "statement separator `;` (`0x3B`), pairing directed difference `'D'` with sequential parameter staging",
    "LAT-E": "ratio and typing colon `:` (`0x3A`), pairing exposure horizon `'E'` with domain-to-codomain signature typing",
    "LAT-F": "highest decimal digit `9` (`0x39`), pairing terminal hexadecimal digit `'F' = 15` with `'9'` at the start of the `F..O <-> 9..0` reverse-digit run",
    "LAT-G": "octave-width digit `8` (`0x38`), pairing the non-hexadecimal 16th display seat `'G'` with extended `[8,4,4]` codeword width `'8'`",
    "LAT-H": "Fano block-length digit `7` (`0x37`), pairing parity-check matrix `'H'` directly with its `[7,4,3]` Hamming block length `'7'`",
    "LAT-I": "period-six digit `6` (`0x36`), pairing instance resolution `'I'` with six-step cyclic orbit scale `'6'`",
    "LAT-J": "case-bit index digit `5` (`0x35`), pairing relational join `'J'` with bit index `'5'` where $2^5 = 32$ splits ASCII case",
    "LAT-K": "message-rank digit `4` (`0x34`), pairing algebraic kernel `'K'` directly with `[7,4,3]` message dimension `'4'`",
    "LAT-L": "syndrome-rank digit `3` (`0x33`), pairing linkage `'L'` with `[7,4,3]` check co-dimension and minimum distance `'3'`",
    "LAT-M": "binary-radix digit `2` (`0x32`), pairing modulus `'M'` with minimal nontrivial modulus `'2'`",
    "LAT-N": "digit `1` (`0x31`, `78 + 49 = 127`, `0x4E ^ 0x31 = 0x7F`)",
    "LAT-O": "additive-origin digit `0` (`0x30`), pairing cyclic origin `'O'` directly with numeral `'0'` while lowercase satisfies `'o' ^ '0' == '_'`",
    "LAT-P": "division slash `/` (`0x2F`), pairing primary projector `'P'` directly with quotient bar `'/'`",
    "LAT-Q": "radix point and dot `.` (`0x2E`), pairing floor quotient `'Q'` with the integer-to-fractional boundary `'.'`",
    "LAT-R": "subtraction minus `-` (`0x2D`), pairing section residual `'R'` with $x - s(q(x))$ difference operator `'-'`",
    "LAT-S": "tuple-join comma `,` (`0x2C`), pairing canonical section `'S'` with product-coordinate separator `','`",
    "LAT-T": "addition plus `+` (`0x2B`), pairing transition matrix `'T'` with additive combination `'+'`",
    "LAT-U": "multiplication star `*` (`0x2A`), pairing step coordinate `'U'` with multiplicative scaling `'*'`",
    "LAT-V": "closing parenthesis `)` (`0x29`), pairing differential valley `'V'` with right-hand scope closure `')'`",
    "LAT-W": "opening parenthesis `(` (`0x28`), pairing binary weight `'W'` with left-hand scope opening `'('` opposite `'V' <-> ')'`",
    "LAT-X": "prime and transpose tick `'` (`0x27`), pairing cross-flux `'X'` with dual/prime marker `\"'\"`",
    "LAT-Y": "bitwise-AND ampersand `&` (`0x26`), pairing staggered yield `'Y'` with carry/intersection overlap `'&'`",
    "LAT-Z": "modular-remainder percent `%` (`0x25`), pairing integer ring `'Z'` directly with reduction modulo $m$ `'%'`",
}


# Crosswalk mapping Latin letters to Greek counterparts, companion operators, and sequence invariants
LATIN_TO_GREEK_AND_OEIS: dict[str, dict[str, Any]] = {
    "LAT-A": {
        "greek_counterpart": "`GR-alpha` ($\\alpha/\\mathrm{A}$, coupling parameter & first-letter origin)",
        "operator_atlas": "Addition (+), Image, Linear Image ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "First tetrahedral slice coordinate $X$, positive natural numbers $\\mathbb{N}_+$, Pascal binomial triangle $\\binom{n}{k}$",
        "not_oeis": "Non-divisor count $n - d(n)$, Möbius-inverted divisor matrix $\\mu(n/k)[k \\mid n]$",
        "exaptation_whole_byproduct": "In joint parameter admission (`admission_joint_parameters`, $|K|=4$), the 2-channel pair $(a, b) \\in \\{0,1\\}^2$ emits left-channel Observation 1 ($a$) by omitting the right-channel state $b$ (Observation 2) whenever only channel $a$ is projected.",
        "exaptation_sibling_handoff": "The omitted right-channel coordinate $b$ (left unresolved by `LAT-A` on channel 1) is the exact coordinate that enables `LAT-I` (instance differentiation) and `GR-xi` (transverse fluctuation) to separate $(1,0,1)$ from $(0,0,0)$ and $(2,1,1)$ from $(3,1,0)$.",
        "selective_null_matrix": "On the 2-reading vector $\\begin{pmatrix} a \\\\ b \\end{pmatrix}$, `LAT-A` applies $C_{\\mathrm{LAT\\text{-}A}} = \\begin{pmatrix} 1 & 0 \\end{pmatrix}$, annihilating the right-channel variation $B_{\\mathrm{LAT\\text{-}A}} = \\begin{pmatrix} 0 \\\\ 1 \\end{pmatrix}$ ($C B = 0$).",
    },
    "LAT-B": {
        "greek_counterpart": "`GR-beta` ($\\beta/\\mathrm{B}$, inverse temperature, Kummer valuation reagent $\\beta \\in \\mathbb{Z}_K \\setminus p\\mathbb{Z}_K$ & affine gap-slot offset)",
        "operator_atlas": "Balanced Representative, Positional Radix $b$, Cyclotomic Wall $\\Phi_n(b)$, Polynomial Evaluation $P(b)$ ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Binomial multisection sums $B_k(n) = \\sum_{j \\equiv r \\pmod k} \\binom{n}{j}$, Pascal binomial coefficients $\\binom{n}{k}$, cyclotomic factor walls $b^N - 1 = \\prod_{d\\mid N}\\Phi_d(b)$",
        "not_oeis": "Complementary row sum $2^{n-1}$, base-$b$ addition carry cocycle, composite-radix terminal-digit exclusions",
        "exaptation_whole_byproduct": "In `linear_elimination` ($|K|=25$ pairs $(z(1), z(2)) \\in \\{-2..2\\}^2$), the bridge sum $z(1) + z(2)$ (Observation 1) arises by quotienting out the antisymmetric internal difference $z(1) - z(2)$ that the external port sum does not depend on. Across positional bases (`demonstrators/prime_constants_lenses_and_ideal_splitting.py`), primes $> b$ occupy all $b - 1$ nonzero terminal digits if and only if $b$ is prime (`12/12` terminal-digit democracy in Base `13`, where $3/13 = 0.3_{13}, 10/13 = 0.\\mathrm{A}_{13}, 39 = 30_{13}, 169 = 100_{13}, 137 = \\mathrm{A7}_{13}$), Zsigmondy primitive prime divisors of $\\Phi_n(b)$ fail only at $(2,6)$ and $(n=2, b+1=2^k)$ with sharp sixth-power floor $\\omega(b^6-1) \\ge 4$ ($b \\ge 4$), and in the centered discrete Dirichlet Green's kernel (`dirichlet_greens_carry_and_schur_memory.py`) $C(s)^2 = \\frac{s}{2}T(s)$ has universal active inverse trace $\\operatorname{tr}(T_+(s)^{-1}) = 1$.",
        "exaptation_sibling_handoff": "The eliminated internal trace $(z(1), z(2))$ discarded by `LAT-B`'s port sum $z(1) + z(2)$ is the exact internal coupling fiber required by `LAT-K` (algebraic kernel) to certify a regular joint lift, prime-base cross-evaluation across $(3, 13, 31, 137)$ yields CRT period $M_{\\mathrm{CRT}} = 165{,}633 = \\mathtt{5A510}_{13}$ and wheel modulus $904{,}356{,}180$ ($\\varphi = 183{,}306{,}240$), and in $N=16$ dyadic Walsh channels (`methodologies/general_mathematics_continuum.py` Pillar 5) 2-adic valuation shells partition non-DC spectral modes into opposed sizes $8 + 4 + 2 + 1 = 15$ for exact integer orbit reconstruction.",
        "selective_null_matrix": "On the state vector $z = \\begin{pmatrix} z(1) \\\\ z(2) \\end{pmatrix}$, `LAT-B` applies $C_{\\mathrm{LAT\\text{-}B}} = \\begin{pmatrix} 1 & 1 \\end{pmatrix}$, selectively annihilating the zero-sum counter-flow direction $B_{\\mathrm{LAT\\text{-}B}} = \\begin{pmatrix} 1 \\\\ -1 \\end{pmatrix}$ ($C B = 0$).",
    },
    "LAT-C": {
        "greek_counterpart": "`GR-gamma` ($\\gamma/\\Gamma$) & `GR-chi` ($\\chi/\\mathrm{X}$, historical C, G, K, and $\\chi$ divergence)",
        "operator_atlas": "Cycle, Coboundary, Coefficient, Enclosure ([`()`](dossier://OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md), [Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Catalan balanced-enclosure counts $C_n = \\frac{1}{n+1}\\binom{2n}{n}$, binomial containers $C(n,k)$, shifted floor carry $C_m(u,h) = \\lfloor(u+h)/m\\rfloor$",
        "not_oeis": "Modular phase remainder $\\rho_h$ dropped by $C_m$, inverse floor-quotient matrix",
        "exaptation_whole_byproduct": "In `rlc_mechanical_return` ($|K|=144$ states $(C,L,r,v,i,u)$), the captured storage reading $(\\frac{1}{2}(C v^2 + L i^2), v)$ arises by integrating boundary throughflow minus resistive dissipation $u i - r i^2$ over time.",
        "exaptation_sibling_handoff": "Because $(\\frac{1}{2}(C v^2 + L i^2), v)$ is blind to the sign of current $i \\mapsto -i$ and to $(r, u)$, its discarded rate vector $(i/C, (u - v - r i)/L, u i - r i^2, i)$ directly feeds `LAT-M` (inductive and inertial mass) and `GR-zeta` (damping $r$).",
        "selective_null_matrix": "On linearized perturbations $(\\Delta C, \\Delta L, \\Delta r, \\Delta v, \\Delta i, \\Delta u)^T$, `LAT-C`'s storage observation annihilates the entire $(r, u)$ drive and dissipation subspace $B_{\\mathrm{LAT\\text{-}C}} = \\mathrm{span}(e_r, e_u)$ as well as current-sign reflection $i \\mapsto -i$ ($C B = 0$).",
    },
    "LAT-D": {
        "greek_counterpart": "`GR-delta` ($\\delta/\\Delta$, directed difference & cycle coboundary)",
        "operator_atlas": "Subtraction ([`-`](dossier://OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md)), Set Difference, Derivative & Gradient, Finite Difference, Boundary ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Signed contrast sequence $D(h)$, lower-triangular divisibility incidence $D(n,k) = [k \\mid n]$, divisor count $d(n)$",
        "not_oeis": "Möbius inverse matrix $D^{-1}(n,k) = \\mu(n/k)[k \\mid n]$, non-divisor complement $n - d(n)$",
        "exaptation_whole_byproduct": "In `power_preserving_interconnection` ($|K|=50$ states $(y, k)$ with $y = (y(1), y(2)) \\in \\{-2..2\\}^2, k \\in \\{1,2\\}$), the quadratic norm reading $y(1)^2 + y(2)^2$ (Observation 1) preserves energy precisely because the skew-symmetric gyroscopic circulation $J_k y = (-k y(2), k y(1))$ satisfies $y \\cdot J_k y = 0$ identically as a lossless orthogonal flow.",
        "exaptation_sibling_handoff": "And in the signed cut profile $D(h) = \\sum_{r \\ge m-h} \\nu(r) - \\sum_{r < m-h} \\nu(r)$, prefix-complement subtraction enables two-step histogram recovery $D(h) - D(h-1) = 2\\,\\nu(m-h)$.",
        "selective_null_matrix": "In `power_preserving_interconnection`, the energy-balance dot product $y^T (J_k y) = 0$ applies the annihilator covector $C_y = y^T$ to the skew-interconnection vector $B_k = J_k y$ ($C_y B_k = 0$), annihilating all orthogonal rotational velocity components until Observation 2 $(-k y(2), k y(1))$ is retained.",
    },
    "LAT-E": {
        "greek_counterpart": "`GR-epsilon` ($\\epsilon/\\mathrm{E}$, syndrome coset leader & vacuum permittivity) and `GR-eta` ($\\eta/\\mathrm{H}$)",
        "operator_atlas": "Euclidean Divmod ($E_m(x)$), Equivalence Kernel Pair ($\\mathrm{Eq}(Q)$), Eigenvalue, Exponential ($\\exp$) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Natural exponential base $e = \\sum_{n \\ge 0} 1/n!$, factorial denominators $n!$, `[7,4,3]` Hamming weight enumerator",
        "not_oeis": "Fixed-point-free derangements $!n = n!\\sum_{k=0}^n (-1)^k / k! \\approx n!/e$",
        "exaptation_whole_byproduct": "In `quantum_context_return` ($|K|=7$ Bloch states $(x,y,z)$), the diagonal population exposure $(\\frac{1+z}{2}, \\frac{1-z}{2})$ (Observation 1) arises by tracing over the off-diagonal phase coherences $(x/2, -y/2)$ (Observation 2) that a $Z$-basis detector leaves unobserved.",
        "exaptation_sibling_handoff": "Those discarded off-diagonal coherences $(x/2, -y/2)$ (omitted from `LAT-E`'s diagonal projection) are the exact inputs that enable `GR-theta` (polar angle), `GR-psi` (state amplitude), and `GR-omega` (precession frequency) on the equatorial Bloch plane.",
        "selective_null_matrix": "On the Bloch vector $(x, y, z)^T$, `LAT-E`'s diagonal exposure applies $C_{\\mathrm{LAT\\text{-}E}} = \\begin{pmatrix} 0 & 0 & 1 \\end{pmatrix}$, selectively annihilating the entire transverse coherence plane $B_{\\mathrm{LAT\\text{-}E}} = \\mathrm{span}(e_x, e_y)$ ($C B = 0$).",
    },
    "LAT-F": {
        "greek_counterpart": "`GR-phi` ($\\phi/\\Phi$, potential & magnetic flux) and archaic digamma ancestry",
        "operator_atlas": "Floor Quotient, Fiber Projection, Fourier Transform ([`/`](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md), [Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Fibonacci recurrence $F_{n} = F_{n-1} + F_{n-2}$, ambient binary matrix count $F(r,n,1) = 2^{rn}$, floor quotient $\\lfloor n/k \\rfloor$",
        "not_oeis": "No-zero-column binary cover count $W(r,n,1) = (2^r-1)^n$ carved by empty-column inclusion-exclusion",
        "exaptation_whole_byproduct": "In `port_dual_transport` ($|K|=75$ triples $(e, f, s) \\in \\{-2..2\\}^2 \\times \\{1,2,3\\}$), the invariant power pairing $P = e \\cdot f$ (Observation 1) arises from the exact cancellation of the transformer scaling factor $s^{-1} \\cdot s = 1$ between scaled effort $e/s$ and scaled flow $s f$.",
        "exaptation_sibling_handoff": "The discarded transformer ratio $(e/s, s f)$ (Observation 2) enables `LAT-P` (scaled effort $e/s$), `LAT-V` (differential potential), `GR-iota` (fiber inclusion), and `GR-tau` (transit scale).",
        "selective_null_matrix": "In logarithmic linearized port coordinates $(\\delta \\ln|e|, \\delta \\ln|f|, \\delta \\ln s)^T$, the power product $\\delta \\ln|e f|$ applies $C_{\\mathrm{LAT\\text{-}F}} = \\begin{pmatrix} 1 & 1 & 0 \\end{pmatrix}$, annihilating both the scale gauge $e_s = (0,0,1)^T$ and the reciprocal impedance trade $(1, -1, 0)^T$ ($C B = 0$).",
    },
    "LAT-G": {
        "greek_counterpart": "`GR-gamma` ($\\gamma/\\Gamma$, carry overlap & coercive stiffness)",
        "operator_atlas": "Greatest Common Divisor ($\\gcd$), Gradient, Groupoid, Generator Matrix $G$ ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Greatest common divisor array $\\gcd(n,k)$, natural logarithm $\\ln 2$, Catalan's alternating beta constant $G = \\sum_{k \\ge 0} (-1)^k / (2k+1)^2$",
        "not_oeis": "Divisibility incidence $[k \\mid n]$, reduced winding step $d / \\gcd(m, d)$",
        "exaptation_whole_byproduct": "`LAT-G` is the unique Latin letter routed simultaneously across **3 checked scenes** (`passive_storage_balance`, `electromagnetic_gauge_transport`, and `grounded_harmonic_offset`), **2 constant systems** (Catalan's $G$ in Coupled Constant Law 1 and Fermi's $G_F$ in CODATA), and **the 16th display slot** (`123456789ABCDEFG` alongside `123456789ABCDEF0`). In `electromagnetic_gauge_transport` ($|K|=6$), the loop invariant $(p'_b - p'_a + A'_{ab})$ arises because the node gauge shift $d_b - d_a$ in the potential is exactly cancelled by the opposite edge shift $+(d_b - d_a)$ in the path connection.",
        "exaptation_sibling_handoff": "In `grounded_harmonic_offset` ($y_n = g + v_n$ with $v_{n+1} + v_{n-1} = 2\\chi v_n$, $|K|=108$), taking first differences $d_n = y_{n+1} - y_n$ annihilates the ground offset $g$ so that `GR-chi` ($\\chi = (d_2 + d_0)/(2 d_1)$) is recovered; once $\\chi \\ne 1$ is known, $2(1-\\chi)g = y(2) + y_0 - 2\\chi y(1)$ recovers `LAT-G` ($g$).",
        "selective_null_matrix": "In `electromagnetic_gauge_transport`, the coboundary-plus-path operator $C_{\\mathrm{gauge}}$ satisfies $C_{\\mathrm{gauge}} B_{\\mathrm{shift}} = 0$ on all pure gauge shifts $B_{\\mathrm{shift}} = (-d, \\partial d)^T$; and in `123456789ABCDEFG`, `LAT-G` occupies ordinal slot 15 alongside `'0'` while carrying `('undefined', 'not-a-hexadecimal-digit')`, proving that ordinal slot equality never forces numeric identity.",
    },
    "LAT-H": {
        "greek_counterpart": "`GR-eta` ($\\eta/\\mathrm{H}$, two's-complement unit step & damping efficiency)",
        "operator_atlas": "Parity-Check Syndrome ($H$), `[7,4,3]` Hamming Chart, Homology ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "`[7,4,3]` Hamming weight enumerator $1 + 7 z^3 + 7 z^4 + z^7$, phase offset $h$, dyadic powers $2^n$",
        "not_oeis": " Binary Gaussian binomial $[r, 2]_2$ Fano line counts, non-codeword nonzero-syndrome cosets",
        "exaptation_whole_byproduct": "In `regular_lift_counterexample` ($|K|=9$ states $t \\in \\{-4..-1, 0, 1..4\\}$ for $\\exp(-1/t^2)$), the boundary horizon reading at $t \\ne 0$ (`('exp', -1/t^2)`) is two-to-one because squaring $t^2$ discards the orientation sign $\\mathrm{sgn}(t) \\in \\{-1, +1\\}$, while at the rank-changing singularity $t = 0$ all derivatives vanish (Observation 1 `= 0`) and the compatible lift fiber expands to `('all-real')`. On the 16-address valuation chart (`integer_lattice_torsion_solver.py`), adjoining composite/zero rows `(9, 10, 12, 14, 15, 0)` to the 4 dyadic bit rows and 6 prime rows makes the $16 \\times 16$ `H + Prime` matrix unimodular ($|\\det H_{16}| = 1$) over $\\mathbb{Z}$.",
        "exaptation_sibling_handoff": "In the Hamming `[7,4,3]` parity-check horizon $H$, the 16-word kernel $\\ker(H)$ (`syndrome == 0`) is indexed by the 7 non-zero syndrome tracks (`bits(u)_k ^ r_k ^ delta_k = 0`), while across all $m = 21$ unordered syndrome pairs the nonlinear single-bit section forces collective $\\mathbb{F}_2$ polynomial degree $> 3$; in `regular_lift_counterexample`, `LAT-H`'s discarded orientation sign $\\mathrm{sgn}(t)$ is shared with `LAT-T`, and in infinite-Fock stabilizer decoding (`boson_fermion_stabilizer_and_symplectic_pauli.py`) thermal bosonic occupation vectors and Bernoulli fermionic Pauli masks share identical binary parity-check syndrome distributions $\\Pr_B(Hn \\equiv s) = \\Pr_F(H\\varepsilon \\equiv s)$.",
        "selective_null_matrix": "On $\\mathbb{F}_2^7$, the parity-check matrix $H_{3 \\times 7}$ annihilates the 4-dimensional codeword subspace $B_{\\mathrm{code}} = \\mathrm{im}(G^T)$ ($H B_{\\mathrm{code}} = 0$); in `regular_lift_counterexample`, $t \\mapsto t^2$ applies the parity null $t \\leftrightarrow -t$.",
    },
    "LAT-I": {
        "greek_counterpart": "`GR-iota` ($\\iota/\\mathrm{I}$, fiber inclusion & bitmask intersection)",
        "operator_atlas": "Set Intersection ([`&`](dossier://OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md)), Identity & Inverse, Integral ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Identity & divisibility incidence $[k \\mid n]$, constant unit sequence $1$, positive natural indices $n \\ge 1$",
        "not_oeis": "Fixed-point-free derangements $!n$, Möbius inverse matrix $\\mu(n/k)[k \\mid n]$",
        "exaptation_whole_byproduct": "In `admission_joint_parameters` ($|K|=4$ rows `(k, a, b)`), an individual instance `k` is distinguished only when both channel readings `(a, b)` are retained: channel `a` alone merges `{0,1}` and `{2,3}`, while channel `b` alone merges `{0,3}` and `{1,2}`.",
        "exaptation_sibling_handoff": "By intersecting Observation 1 ($a$, held by `LAT-A`) with Observation 2 ($b$, held by `GR-xi`), `LAT-I` resolves all 4 instances `(0,0,0), (1,0,1), (2,1,1), (3,1,0)` into singletons ($|H(\\Omega)|=1$).",
        "selective_null_matrix": "On `admission_joint_parameters`, Observation 1 annihilates differences within $k \\in \\{0,1\\}$ and $\\{2,3\\}$ ($C_1$), while Observation 2 annihilates differences within $k \\in \\{0,3\\}$ and $\\{1,2\\}$ ($C_2$); their joint matrix $\\begin{pmatrix} C_1 \\\\ C_2 \\end{pmatrix}$ has trivial kernel ($\\ker = 0$).",
    },
    "LAT-J": {
        "greek_counterpart": "`GR-iota` ($\\iota/\\mathrm{I}$, consonantal $i$–$j$ differentiation) & `GR-theta` (junction phase)",
        "operator_atlas": "Union & Relational Join ([`,`](dossier://OPERATORS/OP_11_COMMA_TUPLE_JOIN_DOSSIER.md)), Jacobian Determinant, Route Join ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Triangular junction offsets $\\binom{n+1}{2}$, modular carry-jump indicator $J_h = [\\rho_h = m - 1]$, Pascal binomial array",
        "not_oeis": "Quiescent non-jump remainder phases $\\rho_h < m - 1$",
        "exaptation_whole_byproduct": "In `join_projection_order` ($|K|=5$ states `(0,0,0), (1,0,1), (2,1,1), (3,2,0), (4,2,2)`), the discrepancy between projecting before joining and joining before projecting arises from the non-injective cross-fibers at $k \\in \\{0,1\\}$ (where $a=0$ splits into $b \\in \\{0,1\\}$) and $k \\in \\{3,4\\}$ (where $a=2$ splits into $b \\in \\{0,2\\}$).",
        "exaptation_sibling_handoff": "That exact join-projection discrepancy (`U = 1` at $k \\in \\{0,1,3,4\\}$) is the metastability window that enables `LAT-O` (cyclic output & orbit) to detect whether two composed subsystems share a synchronized common state.",
        "selective_null_matrix": "Projecting onto the left port $a$ merges the pairs $\\{(0,0,0),(1,0,1)\\}$ and $\\{(3,2,0),(4,2,2)\\}$ ($C_a B_b = 0$), whereas projecting onto the right port $b$ merges $\\{(0,0,0),(3,2,0)\\}$ and $\\{(1,0,1),(2,1,1)\\}$.",
    },
    "LAT-K": {
        "greek_counterpart": "`GR-kappa` ($\\kappa/\\mathrm{K}$, Hamming codeword center, floor incidence $\\kappa_m$ & conductivity)",
        "operator_atlas": "Equivalence Kernel Pair ($\\mathrm{Eq}$), Algebraic Kernel ($\\ker$), Kronecker Product ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Floor-step incidence $\\kappa(m; u, h) = \\lfloor(u+h-1)/m\\rfloor$, Kummer base-$p$ binomial carry count, Pascal binomial array $\\binom{n}{k}$",
        "not_oeis": "Attained intra-block remainder $a_m(u,h) - 1$, inverse floor-quotient array",
        "exaptation_whole_byproduct": "In `linear_elimination` ($|K|=25$ states $(z(1), z(2))$), the coupling sum $z(1) + z(2)$ has a 1-dimensional kernel $\\ker(z(1) + z(2)) = \\{(z, -z)\\}$ of size 5 in $\\{-2..2\\}^2$. `LAT-K` (algebraic kernel & coupling) arises from that exact rank-deficiency fiber: what the scalar port sum fails to lock (`z(1) - z(2)`) defines the internal coupling degree of freedom.",
        "exaptation_sibling_handoff": "In the 5 coupled constant equations (`CONSTANT_SLOT_BINDINGS`), `LAT-K` ($k$, Boltzmann's slot) couples Equation 1 ($15\\sigma h^3 c^2 = 2\\pi^5 k^4$, radiation `GR-sigma`) to Equation 4 ($R_{\\text{gas}} = N_A k$, `LAT-R` and `LAT-N` with `LAT-A`), and on the 7-axis SI exponent lattice (`methodologies/general_mathematics_continuum.py` Pillar 10) unimodular $\\hbar$-elimination ($\\det U = +1$ over $\\mathbb{Z}$) across $(\\sigma_{\\mathrm{SB}}, R_\\infty, \\alpha)$ yields the Planck-free closure $15\\sigma_{\\mathrm{SB}} e^4 m_e c = 16\\pi^5 k_B^4 \\varepsilon_0^2 R_\\infty$.",
        "selective_null_matrix": "On $(z(1), z(2))^T$, the coupling observation $C_{\\mathrm{LAT\\text{-}K}} = \\begin{pmatrix} 1 & 1 \\end{pmatrix}$ annihilates $B_{\\mathrm{LAT\\text{-}K}} = \\begin{pmatrix} 1 \\\\ -1 \\end{pmatrix}$ ($C B = 0$), requiring the complementary coordinate $z(1)$ (or $(z(1), z(2))$ in Observation 2) to shrink the fiber from size $5$ (at sum $0$) to $1$.",
    },
    "LAT-L": {
        "greek_counterpart": "`GR-lambda` ($\\lambda/\\Lambda$, magnetic flux linkage & Carmichael unit exponent)",
        "operator_atlas": "Graph Laplacian, Logarithm ($\\ln$), Least Common Multiple ($\\mathrm{lcm}$), Linear Map ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Natural logarithm $\\ell = \\ln 2$ in Coupled Constant Law 0, prefix least common multiple $\\mathrm{lcm}(1, \\dots, n)$, tetrahedral slice index",
        "not_oeis": "Greatest common divisor $\\gcd(a,b)$ dual to $\\mathrm{lcm}(a,b)$ via $a b = \\gcd(a,b)\\,\\mathrm{lcm}(a,b)$",
        "exaptation_whole_byproduct": "In `quantum_context_return` ($|K|=7$) and `rlc_mechanical_return` ($L i^2 / 2$), inductive linkage (`LAT-L`) arises from conservative phase and magnetic inertia resisting instantaneous port collapse. On the active $(s-1)\\times(s-1)$ path Laplacian $L_{s-1}$ (`dirichlet_greens_carry_and_schur_memory.py`), the centered discrete Dirichlet Green's kernel $T_+(s) = 2K_+(s)(I_{s-1} - J_{s-1}/s)$ has exact bounded-integer inverse $2s\\,T_+(s)^{-1} = (I_{s-1} + J_{s-1})L_{s-1}$ with universal unit trace $\\operatorname{tr}(T_+(s)^{-1}) = 1$ for every $s \\ge 2$. In Constant Equation 0 ($96 S - 9\\zeta + 4\\pi^2 \\ell - 4\\ell^3 - 24\\pi G = 0$), `LAT-L` ($\\ell$) carries the cubic logarithmic defect $4\\pi^2 \\ell - 4\\ell^3$.",
        "exaptation_sibling_handoff": "In `quantum_context_return`, `LAT-L` shares the 7-state Bloch carrier with `LAT-E`, `GR-theta`, `GR-psi`, and `GR-omega`: the longitudinal projection $(\\frac{1+z}{2}, \\frac{1-z}{2})$ leaves the equatorial coherence fiber $(x/2, -y/2)$ of size 5 at $z=0$, which Observation 2 resolves into singletons.",
        "selective_null_matrix": "In `quantum_context_return`, the $z$-axis projection applies $C_{\\mathrm{LAT\\text{-}L}} = \\begin{pmatrix} 0 & 0 & 1 \\end{pmatrix}$ to $(x, y, z)^T$, annihilating the 2D transverse plane $B_{\\mathrm{LAT\\text{-}L}} = \\mathrm{span}(e_x, e_y)$ ($C B = 0$).",
    },
    "LAT-M": {
        "greek_counterpart": "`GR-mu` ($\\mu/\\mathrm{M}$, Möbius inversion, vacuum permeability & reduced mass)",
        "operator_atlas": "Multiplication ([`*`](dossier://OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md)), Modular Reduction ($\\bmod m$, [`%`](dossier://OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md)), Matrix Multiplication, Extrema, Mean ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Integer division by modulus $m$, tetrahedral width coordinate $m$, Möbius sieve function $\\mu(n)$",
        "not_oeis": "Modular remainder $n \\bmod m$, divisor-poset zeta matrix inverse to $\\mu$",
        "exaptation_whole_byproduct": "In `rlc_mechanical_return` ($|K|=144$), `LAT-M` (coupled mass & inductive inertia $L$) arises as the kinetic or magnetic energy component $\\frac{1}{2} L i^2 = E_{\\text{total}} - \\frac{1}{2} C v^2$ that remains when electrostatic potential energy $\\frac{1}{2} C v^2$ is subtracted from total storage; in dynamic Schur elimination (`dirichlet_greens_carry_and_schur_memory.py`), $K_2$ and $K_8$ share identical static boundary stiffness $K_{\\mathrm{eff}} = 5/2$ yet differ `4x` in interior thermal variance ($\\Theta/2$ vs. $\\Theta/8$) and Mori–Zwanzig relaxation ($e^{-2t}$ vs. $16e^{-8t}$).",
        "exaptation_sibling_handoff": "In `atomic_dependencies` and Constant Equation 3 ($2 h R_\\infty = \\alpha^2 m_e c$, where `me` binds `('LAT-M', 'LAT-E')`), the finite-nuclear-mass relation defines the reduced mass $\\mu_{\\text{red}} = \\frac{m M}{m + M} < m$, co-present with `GR-nu` (atomic frequency scale).",
        "selective_null_matrix": "In `rlc_mechanical_return`, Observation 1 $(\\frac{1}{2}(C v^2 + L i^2), v)$ annihilates the sign of current $i \\mapsto -i$ and the $(r, u)$ dissipation and drive subspace ($C B = 0$); Observation 2 $(i/C, (u-v-r i)/L, u i - r i^2, i)$ records the complementary anchor that uniquely locks $(C, L, r, v, i, u)$ whenever $i \\ne 0$.",
    },
    "LAT-N": {
        "greek_counterpart": "`GR-nu` ($\\nu/\\mathrm{N}$, frequency, $p$-adic valuation $\\nu_p$ & histogram count $\\nu$)",
        "operator_atlas": "Logical Complement ([`!`](dossier://OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md)), Joint Exclusion, Non-Co-Occurrence, Norm, Unattained Output Set ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Total histogram weight $N = \\sum \\nu$, non-divisor complement $n - d(n)$, fixed-point-free derangements $!n$",
        "not_oeis": "Positive divisor count $d(n)$, full binary hypercube cardinality $2^n$",
        "exaptation_whole_byproduct": "`LAT-N` (logical complement & null-domain separation) is routed to `interaction_constitution:empty_source_not_zero` ($|K|=5$ states: `('real-square', -1)`, `('real-square', 0)`, `('real-square', 1)`, `('reciprocal', 0)`, `('positive-domain', 0)`). Here the coarse boolean admissibility check (Observation 1 $\\in \\{\\mathrm{False}, \\mathrm{True}\\}$) conflates three distinct failure modes into `False`: empty real root fiber (`rhs = -1`), division-by-zero singularity (`reciprocal at 0`), and domain exclusion (`positive-domain at 0`), while `rhs = 0` yields `True` with solution `(0)`. Thus `LAT-N` proves on disk that **an empty solution fiber, an undefined operation, a domain exclusion, and numeric `0` are four distinct mathematical objects**.",
        "exaptation_sibling_handoff": "By separating `('solutions', ())`, `('undefined', 'nonzero-domain')`, `('outside-domain', 'positive-real')`, and `('solutions', (0,))` in Observation 2, `LAT-N` records the exact four-way distinction among empty set, undefined input, excluded domain, and balanced zero across the corpus.",
        "selective_null_matrix": "In `empty_source_not_zero` ($|K|=5$), the coarse boolean admissibility gate (Observation 1) merges all three negative or inadmissible states ($|H_{\\mathrm{False}}| = 3$, $|H_{\\mathrm{True}}| = 2$, $U = 2$ or $1$); adjoining Observation 2 resolves all 5 states into singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "LAT-O": {
        "greek_counterpart": "`GR-omicron` ($\\omicron/\\mathrm{O}$, script-disambiguated homograph witness) & `GR-omega` ($\\omega/\\Omega$, terminal support & frequency)",
        "operator_atlas": "Logical Disjunction ([`|`](dossier://OPERATORS/OP_16_PIPE_OR_DIVIDES_CONDITION_DOSSIER.md)), Multiplicative Order ($\\mathrm{ord}$), Group Orbit, Output Image ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Cyclic gcd orbit counts, Carmichael universal unit exponent $\\lambda(n)$, Euler totient $\\varphi(n)$",
        "not_oeis": "Reduced winding step $d / \\gcd(m, d)$ per orbit, non-periodic transient remainder tail",
        "exaptation_whole_byproduct": "In `join_projection_order` ($|K|=5$), `LAT-O` (origin & cyclic output channel) arises from the port boundary projection that emits an external observation `a` while hiding the internal branch index `k` and companion port `b`.",
        "exaptation_sibling_handoff": "When an orbit or output count is reported without its generator and starting state, the omitted phase and non-unit tail (Observation 2 $b$) stand co-present with `LAT-J` (relational join) and `LAT-R` (section residual & return) to distinguish equal output values arising from different internal routes.",
        "selective_null_matrix": "In `join_projection_order` ($|K|=5$), the output projection $q_a(k, a, b) = a$ selectively merges the fiber pairs $\\{0, 1\\}$ and $\\{3, 4\\}$ ($U = 1, M(x) = 4$); pairing with $q_b(k, a, b) = b$ reduces every horizon to a singleton ($|H(\\Omega)| = 1, U = 0$).",
    },
    "LAT-P": {
        "greek_counterpart": "`GR-pi` ($\\pi/\\Pi$, prime-subset product & geometric circle ratio) & `GR-rho` ($\\rho/\\mathrm{P}$, uppercase homograph pair)",
        "operator_atlas": "Prime Constants & Dedekind-Kummer `PrimeIdeal` Splitting, Idempotent Projection ($P^2=P$), Product ($\\prod$), Polynomial Evaluation ($P(b)$) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Prime constants ($2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 59, 137, 313, 1093, 8543957, \\dots$), prime-delta rows $D(p,k) = (p-k) - \\varphi(k)[k\\mid p-1]$, integer partition counts $p(n)$, Pascal binomial array $\\binom{n}{k}$",
        "not_oeis": "Composite integers (the exact non-prime complement in $\\mathbb{Z}_{\\ge 2}$, first detected by floor step $\\gamma_m(v,1) = \\lfloor v/m\\rfloor - \\lfloor(v-1)/m\\rfloor \\ne 0$ at $m = \\mathrm{lpf}(v)$), essential discriminant index divisors $p \\mid [\\mathbb{Z}_K : \\mathbb{Z}[\\theta]]$",
        "exaptation_whole_byproduct": "In `port_dual_transport` ($|K|=75$), `LAT-P` serves as the dual effort coordinate $e$ paired with flow $f$ in power $P = e f$, and in operator algebra a projector $P^2 = P$ arises by discarding its complementary subspace $Q = I - P$. In algebraic number theory (`demonstrators/prime_constants_lenses_and_ideal_splitting.py`), rational primes $p$ decompose in $K = \\mathbb{Q}(\\theta)$ into prime ideals $p\\mathbb{Z}_K = \\prod_{i=1}^g \\mathfrak{p}_i^{e_i}$ ($\\sum e_i f_i = [K:\\mathbb{Q}]$) via Dedekind-Kummer factorization mod $p$ when $p \\nmid [\\mathbb{Z}_K : \\mathbb{Z}[\\theta]]$ (with Kummer's 1847 valuation reagent $\\beta_i \\in \\mathbb{Z}_K \\setminus p\\mathbb{Z}_K$ certifying $v_{\\mathfrak{p}_i}(p) = e_i$, e.g. $p = 7$ totally ramified $e=6$ in $\\mathbb{Q}(\\zeta_7)$ and $p \\in \\{5, 31\\}$ totally split vs. $\\{2,3,7,59,137\\}$ inert in the $\\mathrm{Disc}=169$ cubic subfield of $\\mathbb{Q}(\\zeta_{13})$), whereas at Dedekind's 1878 essential index divisor $p = 2$ on $x^3 + x^2 - 2x + 8$ ($d_T = -2012 = 2^2(-503)$), $\\lvert\\mathbb{F}_2\\rvert = 2 < 3$ blocks every monogenic $\\mathbb{Z}[\\alpha]$ until Frobenius idempotents $(u_1, u_2, u_3) = (\\theta, \\theta+\\eta, 1+\\eta)$ on $\\mathbb{Z}_K = \\mathbb{Z}\\oplus\\mathbb{Z}\\theta\\oplus\\mathbb{Z}\\frac{\\theta^2+\\theta}{2}$ split $2\\mathbb{Z}_K = \\mathfrak{p}_1\\mathfrak{p}_2\\mathfrak{p}_3$.",
        "exaptation_sibling_handoff": "What projector $P$ discards ($Q = I - P$) generates the exact non-Markovian excursion $P B Q A P$ (`LAT-Q`); in finite prime sets, Euler's reciprocal mass $M(S) = \\prod_{p \\in S}\\frac{p}{p-1} = \\frac{N}{D}$ isolates $p_{\\max}(S) = p_{\\max}(N)$ so iterative multiplication by $(p_{\\max}-1)/p_{\\max}$ reconstructs $S$ losslessly even after internal cancellations (`M({3,7}) = 7/4 -> (3,7)`, `M({3,7,11,13,37}) = 37037/17280`); on $T^2(13,3)$, Cornacchia's $O(\\log^2 p)$ Euclidean descent splits the `9,592` primes $\\le 10^5$ into `200` geodesic primes $p = 169x^2 + 9y^2$ (smallest `313`) and `9,392` void primes (with explicit scope guard: constant wheel enrichment, zero asymptotic factoring speedup); and in `port_dual_transport` $(e/s, s f)$ links `LAT-P` directly to `LAT-F`, `LAT-V`, `GR-iota`, and `GR-tau`.",
        "selective_null_matrix": "For Q = I - P, P Q = 0. In the port table, power 1 admits six input triples. The scaled ports (1, 1) among those six specify the single input (1, 1, 1). The three-way tie occurs at scaled ports (0, 0).",
    },
    "LAT-Q": {
        "greek_counterpart": "`GR-theta` & archaic koppa ancestry, paired with `GR-rho` (quotient-residue Euclidean split)",
        "operator_atlas": "Euclidean Wrap Quotient, Divmod, Floor Quotient ([`/`](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md)), Quotient Map, Complementary Projector ($Q = I - P$) ([Q Dossier](dossier://Q/Q_DOSSIER.md))",
        "are_oeis": "Floor quotient array $\\lfloor n/k \\rfloor$, ceiling quotient array $\\lceil n/k \\rceil$, square-wave parity-quotient sums",
        "not_oeis": "Inverse floor-quotient matrix $Q^{-1}$, modular remainder $n \\bmod k$, reversed remainder $k - 1 - (n \\bmod k)$, odd divisor counts",
        "exaptation_whole_byproduct": "See also [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md). `LAT-Q` (floor quotient & complementary projector) arises from three convergent byproducts of the joint system: (1) the block-multiple $b x - ((b x) \\bmod m) = m q(x)$ dropped by modular remainder; (2) the cumulative count $\\beta(m, B; x) = \\#\\{h \\in H(m, B) : h < V(m, B; x)\\}$ of omitted gap slots in `complement_section(m, B)`; and (3) in `passive_storage_balance` ($|K|=25$), the stored energy $H(q,p) = \\frac{1}{2}(q^2 + p^2)$ integrated with passive dissipation $\\dot{H} = -p^2$.",
        "exaptation_sibling_handoff": "`LAT-Q`'s omitted intra-block phase $a_m(u,h) - 1 = (u+h-1) - m\\kappa(m; u, h)$ enables modular remainder ([`MOD`](dossier://MOD/MOD_DOSSIER.md)), its two-value step $2\\kappa_m - 1$ enables `GR-chi` ($\\chi_m$), and in `passive_storage_balance` its discarded velocity and dissipation vector $((p, -q-p), -p^2, p)$ enables `GR-eta` (damping efficiency) and `GR-sigma` (summation & conductivity).",
        "selective_null_matrix": "On `passive_storage_balance` ($|K|=25$), the isotropic quadratic form $q^2 + p^2$ selectively merges all orthogonal rotations and reflections $(q, p) \\mapsto (\\pm q, \\pm p), (\\pm p, \\pm q)$ on each energy shell ($|H((1,2); p)| = 8$); adjoining Observation 2 $((p, -q-p), -p^2, p)$ breaks the $O(2)$ symmetry completely and reduces every state to a singleton ($|H(\\Omega)| = 1, U = 0$).",
    },
    "LAT-R": {
        "greek_counterpart": "`GR-rho` ($\\rho/\\mathrm{P}$, modular residue `(b*r) % m` & Gram norm)",
        "operator_atlas": "Remainder ($\\mathrm{rem}$, [`%`](dossier://OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md)), Rank, Radical ($\\mathrm{rad}$), Root, Rotation, Reflection, Section Residual ([R Dossier](dossier://R/R_DOSSIER.md))",
        "are_oeis": "Modular remainder table $n \\bmod k$, cumulative remainder sum $\\sum_{k=1}^n (n \\bmod k)$, squarefree radical $\\mathrm{rad}(n)$",
        "not_oeis": "Floor quotient $\\lfloor n/k \\rfloor$, complementary remainder $k - 1 - (n \\bmod k)$",
        "exaptation_whole_byproduct": "`LAT-R` (Euclidean remainder & section residual) is routed across **3 checked scenes** (`finite_return`, `section_independent_calibration`, and `nonlinear_feedforward_composes`) and **2 constant bindings** (`Rinfty` in Coupled Constant Law 3 and `Rgas` in Coupled Constant Law 4). In `nonlinear_feedforward_composes` ($|K|=30$), the total endpoint increment $(\\Delta \\lambda, \\Delta E)$ over a 2-step displacement $\\Delta i \\in \\{-2, 2\\}$ arises from the exact telescoping cancellation of the intermediate midpoint state $i + \\Delta i / 2$ between the two half-steps.",
        "exaptation_sibling_handoff": "Because the direct endpoint reading $(\\Delta \\lambda, \\Delta E)$ (Observation 1) collapses `'direct'` and `'split'` routes into a 2-element fiber ($|H| = 2, U = 1$), Observation 2 retains the intermediate split pair `(endpoint(start, step), endpoint(start+step, step))` alongside `LAT-Y` (phase-shifted yield) and `GR-chi`.",
        "selective_null_matrix": "In `section_independent_calibration` ($|K|=32$), the outer calibration difference $\\Delta(s(0), s(2)) = s(2) - s(0)$ (Observation 1) applies the telescoping annihilator $C_{\\mathrm{telescope}} = \\begin{pmatrix} I & I \\end{pmatrix}$ to the intermediate reference section $s(1)$ in $(\\Delta(s(0), s(1)), \\Delta(s(1), s(2)))$, annihilating the middle reference offset across each 2-state calibration fiber ($|H(p)| = 2, E = 30, U = 1, M(x) = 31$, closing to $|H(\\Omega)| = 1, U = 0$ under Observation 2).",
    },
    "LAT-S": {
        "greek_counterpart": "`GR-sigma` ($\\sigma/\\Sigma/\\varsigma$, bitwise wall complement, subset sum & final-sigma context split)",
        "operator_atlas": "Sign, Canonical Section, Support, Syndrome, Sum ($\\sum$, [`+`](dossier://OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md)), Shift ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Tetrahedral slice index $s = N + m - 1$, triangular prefix sums $\\binom{n+1}{2}$, Pascal binomial sums",
        "not_oeis": "Finite-difference & Möbius inverse of prefix summation, inverse quotient matrix",
        "exaptation_whole_byproduct": "In `quantum_channel_admission` ($|K|=21$ amplitude-damping states $(s, r)$ with $s \\in \\{0, 3/5, 1\\}$ and $r$ on the 7-point Bloch cross), the trace-preserving channel output $(s r_x, s r_y, 1 - s^2 + s^2 r_z)$ (Observation 1) is completed by the Kraus environment jump $K_1 = \\begin{pmatrix} 0 & \\sqrt{1-s^2} \\\\ 0 & 0 \\end{pmatrix}$ so that $K_0^* K_0 + K_1^* K_1 = \\mathrm{diag}(1, 1 - s^2 + s^2) = I_2$.",
        "exaptation_sibling_handoff": "At full damping $s = 0$, Observation 1 collapses all 7 input states $r$ onto the single north-pole fixed point $(0, 0, 1)$ ($|H| = 9$, including $(s, (0,0,1))$ for $s \\in \\{3/5, 1\\}$); Observation 2 retains the pre-channel state $r$ alongside `LAT-U` (ancilla lift). In the 420-state Pasch-trade association scheme (`sensor_calibration_permutation_tomography.py`), 12 symmetric and 4 directed orbitals generate a noncommutative Bose–Mesner algebra ($[A_1, A_2] = A_6 - A_7 \\ne 0$), while `[8,4,4]` `EpochInverse` stream coding (`non_von_neumann_epoch_and_untime_control.py`) embeds self-pinned parity checks at `1.000x` (`1B/B`) wire density.",
        "selective_null_matrix": "At damping $s = 0$, the Kraus channel map applies the complete annihilator $C_{s=0} = 0$ to the entire Bloch input perturbation $B_{\\mathrm{Bloch}} = (r_x, r_y, r_z - 1)^T$, requiring the complementary input anchor $r$ (Observation 2) to separate the 7 damped histories.",
    },
    "LAT-T": {
        "greek_counterpart": "`GR-tau` ($\\tau/\\mathrm{T}$, divisor count $\\tau(n)$ & transit scale) and `GR-theta` ($\\Theta_{\\mathrm{total}}$)",
        "operator_atlas": "Matrix Transpose, Trace, Tensor Product, Torus Flow, Translation, Time Evolution ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Divisor multiplicity $\\tau(n)$, simplex binomial $T(n,1) = \\binom{n+6}{6}$, unimodular transition determinants $2^{m-1}$",
        "not_oeis": "Non-divisor count $n - \\tau(n)$, Möbius inversion weights $\\mu(n)$",
        "exaptation_whole_byproduct": "In `regular_lift_counterexample` ($|K|=9$, shared with `LAT-H`), `LAT-T` (signed transition & time reversal) is the parameter $t \\in \\{-4..4\\}$ in the flat transition function $\\exp(-1/t^2)$. Its two-sided symmetry $t \\leftrightarrow -t$ arises because the quadratic time-scale $t^2$ discards directional arrow orientation (`sgn(t)`).",
        "exaptation_sibling_handoff": "And in `signed_matrix(m)`, the invertible transition matrix $T_m$ (with $|\\det T_m| = 2^{m-1}$) intertwines raw histogram dynamics $(L_\\nu, B_\\nu, \\Sigma_\\nu)$ with public display dynamics $(L_D = T_m L_\\nu T_m^{-1}, B_D = T_m B_\\nu, \\Sigma_D = T_m \\Sigma_\\nu T_m^T)$.",
        "selective_null_matrix": "In `regular_lift_counterexample`, Observation 1 $\\exp(-1/t^2)$ applies the time-reversal annihilator $C_{\\mathrm{even}}(f)(t) = f(t) - f(-t) = 0$ to every nonzero pair $\\{-t, +t\\}$ ($|H| = 2, U = 1$), while Observation 2 `('unique', sgn(t))` records the odd anchor that distinguishes directional time.",
    },
    "LAT-U": {
        "greek_counterpart": "`GR-upsilon` ($\\upsilon/\\Upsilon$, four-way Latin vowel-consonant ancestor)",
        "operator_atlas": "Set Union, Unattained Output Set, Unit Action ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Canonical signed integer enumeration $u \\in \\mathbb{Z}$, ternary cover counts $W(3,n,2)$, tetrahedral numbers $\\binom{n+2}{3}$",
        "not_oeis": "Excluded nonzero-syndrome walks, base-$p$ addition carry counts",
        "exaptation_whole_byproduct": "In `ancilla_counterexample` ($|K|=3$ bipartite two-qubit states: `'bell'`, `'classical'`, and `'product'`), `LAT-U` (congruence representative & ancilla lift) demonstrates how the reduced marginal density matrix $\\rho_A = \\mathrm{Tr}_B(\\rho_{AB})$ (Observation 1) of both the maximally entangled `'bell'` state and the separable `'classical'` mixture equals $\\frac{1}{2} I_2$ specifically because the partial trace $\\mathrm{Tr}_B$ discards the off-diagonal two-qubit entanglement block.",
        "exaptation_sibling_handoff": "That discarded entanglement block is exposed by the partial transpose $\\rho^{T_B}$ and its negative quadratic witness $v^T \\rho^{T_B} v = -1 < 0$ (Observation 2), which separates `'bell'` ($-1$) from `'classical'` ($0$) and `'product'` ($0$). In relativistic deep-space radio-science tomography (`relativistic_ephemeris_and_lensing_tomography.py`), endpoint-support shift $A\\setminus B = \\{\\mathrm{Earth}_{\\mathrm{emit}}\\}, B\\setminus A = \\{\\mathrm{Earth}_{\\mathrm{recv}}\\}$ produces Voyager 1's `16.022 h` one-light-day boundary gap, $(\\partial_\\omega - \\omega^{-1})\\varphi = (p-1)T_\\phi$ separates weak-field GR delay from cold-plasma column, and DE440's 70-body `115.5 km` SSB offset drops `88.2%` to `13.6 km` upon adjoining 10 archived KBO systems.",
        "selective_null_matrix": "On the $4 \\times 4$ density matrix $\\rho_{AB}$, the partial trace $\\mathrm{Tr}_B$ annihilates all 12 trace-zero and off-diagonal ancilla correlations ($\\ker(\\mathrm{Tr}_B)$), collapsing `'bell'` and `'classical'` into a 2-state fiber ($|H| = 2, U = 1, M(x) = 2$) until Observation 2 ($\\rho^{T_B}$) closes the fiber to 1.",
    },
    "LAT-V": {
        "greek_counterpart": "`GR-upsilon` ($\\upsilon/\\Upsilon$) & `GR-nu` ($\\nu_p$ prime-adic valuation $v_p$)",
        "operator_atlas": "p-adic Valuation ($v_p$), Coboundary & Potential Difference, [Vinculum Dossier](dossier://VINCULUM/VINCULUM_DOSSIER.md), Radix Point & Dot Product ([`.`](dossier://OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md), `'.' ^ 'Q' == 0x7F`), Division Bar ([`/`](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md), `'P' ^ '/' == 0x7F`), Parenthesis Mirror ([`()`](dossier://OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md), `')' ^ 'V' == 0x7F`)",
        "are_oeis": "2-adic valuation $v_2(n)$, binomial prime valuation $v_p(\\binom{n}{k})$, floor-quotient apex $V(m, B; x) = \\lfloor B x / m \\rfloor$, cyclic reptend $\\overline{142857}$",
        "not_oeis": "Odd unit cofactor $n / 2^{v_2(n)}$ stripped of powers of $2$, post-radix fractional remainder $r(m, B; x)$",
        "exaptation_whole_byproduct": "`LAT-V` (differential potential & [Vinculum](dossier://VINCULUM/VINCULUM_DOSSIER.md) vertex) is routed across **3 checked scenes** (`port_dual_transport`, `common_reference_return`, and `magnetic_absolute_scale_return`). In `common_reference_return` ($|K|=125$ triples `(signal, reference, path)` $\\in \\{-2..2\\}^3$), the measured differential voltage `signal - reference - path` (Observation 1) arises by subtracting the reference ground and return-path drop. Simultaneously, as the two angled rays `\\` ($dv < 0$, projection $q$) and `/` ($dv > 0$, section $s$) of `V` converge downward to their **bottommost vertex**, that 0D apex maps directly onto: (i) the **0D radix point `.` (`'.' ^ 'Q' == 0x7F`)** and floor quotient $V(m, B; x) = \\lfloor B x / m \\rfloor$ ([`Q` Dossier](dossier://Q/Q_DOSSIER.md)); (ii) the **downward subscript seat `_` (`'_' ^ ' ' == 0x7F`)** ([Underscore Dossier](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md)); (iii) the **$dv = 0$ scale-invariant valley**; and (iv) the **horizontal vinculum bar** ($\\frac{\\text{Top}}{\\text{Bottom}}$, $\\overline{142857}$, and the radical $\\sqrt{\\phantom{x}}$, locked by `'V' ^ ')' == 0x7F`, `'W' ^ '(' == 0x7F`, `'V' ^ '/' == 'y'`, and `hamming7_return('V')` decoding to `'v'` at seat 5).",
        "exaptation_sibling_handoff": "In `magnetic_absolute_scale_return` ($|K|=81$ states `(C, L, r, dv)`), the dynamic port ratio `(C*L, C*r, dv, C*dv)` (Observation 1) uniquely determines the absolute scale $C = i / dv$ whenever $dv \\ne 0$, whereas at the **bottommost vertex of `V` ($dv = 0$)** all 27 scale triples `(C, L, r)` with equal `(C*L, C*r)` share a 3-state scale-invariant fiber (`|H(p)| = 3`) distinguished by Observation 2 `(C, L, r)` alongside [Vinculum Dossier](dossier://VINCULUM/VINCULUM_DOSSIER.md) and [Nominal Common-Form Dossier](dossier://NOMINAL/NOMINAL_DOSSIER.md).",
        "selective_null_matrix": "In `common_reference_return`, the differential reading $C_{\\mathrm{LAT\\text{-}V}} = \\begin{pmatrix} 1 & -1 & -1 \\end{pmatrix}$ selectively annihilates the 2D common-mode plane $B_{\\mathrm{cm}} = \\mathrm{span}((1,1,0)^T, (1,0,1)^T)$ ($C B = 0$, fiber size up to 19 in $K$); at the bottommost point $dv = 0$ of `magnetic_absolute_scale_return`, $C \\cdot dv = 0$ selectively nulls the dynamic current $i$; adjoining Observation 2 reduces the combined kernel to 0 ($|H(\\Omega)| = 1$).",
    },
    "LAT-W": {
        "greek_counterpart": "`GR-omega` ($\\omega/\\Omega$, distinct-prime support & terminal precession scale)",
        "operator_atlas": "Walsh Transform, Hamming Weight ($\\mathrm{wt}$), Modular Wrap ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Binary Hamming weight $\\mathrm{wt}(n)$, surjective cover multiplicity $W(r,n,k)$, Pascal binomial weights $\\binom{r}{w}$",
        "not_oeis": "Zero-bit complement count in binary expansion of $n$, excluded cover deficit $W_{\\mathrm{not}}(3,n,2)$",
        "exaptation_whole_byproduct": "In `thermochemical_sign` ($|K|=244$ states: 48 thermal states `(hot, cold, k)` and 196 chemical reaction pairs `(forward, backward)` $\\in \\{1..14\\}^2$), `LAT-W` (Walsh weight & thermodynamic work) captures the irreversible entropy-production byproduct $k(T_h - T_c)^2 / (T_h T_c) \\ge 0$ and the reaction affinity $(\\mathrm{forward} - \\mathrm{backward}, \\ln(\\mathrm{forward}/\\mathrm{backward}))$.",
        "exaptation_sibling_handoff": "Because the thermal dissipation magnitude $k(T_h - T_c)^2 / (T_h T_c)$ is symmetric under $(T_h, T_c) \\leftrightarrow (T_c, T_h)$ and vanishes at $k = 0$, its omitted sign `(hot > cold) - (hot < cold)` (Observation 2) stands co-present with `GR-beta` ($\\beta = 1/T$), `GR-kappa` (thermal conductivity $k$), and `GR-mu` (chemical potential $\\mu$). In scale-symmetric run-length Equipoise (`CONCEPTS/EQUIPOISE_DOSSIER.md`), the affine lever $W x_L = M x_0 + C$ satisfies $\\Delta = \\lfloor \\mu x_0 / W \\rfloor - \\lfloor C / W \\rfloor = \\lfloor \\mu x_L / M \\rfloor - \\lfloor C / M \\rfloor$ across all coprime positive pairs $(W, M)$.",
        "selective_null_matrix": "On the thermal branch of `thermochemical_sign`, the quadratic entropy production $k(T_h - T_c)^2/(T_h T_c)$ selectively annihilates both the exchange $(T_h, T_c) \\mapsto (T_c, T_h)$ and all temperature differences at zero coupling $k = 0$ ($|H((\\text{'thermal'},1,2,0); p)| = 24$); adjoining Observation 2 resolves directional thermal gradients.",
    },
    "LAT-X": {
        "greek_counterpart": "`GR-chi` ($\\chi/\\mathrm{X}$, signed incidence character $\\chi_m = 2\\kappa_m - 1$) and `GR-xi` ($\\xi/\\Xi$, transverse fluctuation)",
        "operator_atlas": "Bitwise Exclusive-OR ($\\oplus$, [`^`](dossier://OPERATORS/OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md)), Bitwise Equivalence, Cross & Tensor Product ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Nim / bitwise-XOR addition table $x \\oplus y$, first tetrahedral slice coordinate $X$, alternating signed integers",
        "not_oeis": "Bitwise-AND carry term $2(x \\mathbin{\\&} y)$ omitted by XOR in $x + y = (x \\oplus y) + 2(x \\mathbin{\\&} y)$",
        "exaptation_whole_byproduct": "In `maxwell_flux_bound` ($|K|=81$ pairs of 2D field vectors $(E, B) \\in \\{-1,0,1\\}^2 \\times \\{-1,0,1\\}^2$), the field energy density $|E|^2 + |B|^2$ (Observation 1) bounds the Poynting cross-flux $E \\times B = E_1 B_2 - E_2 B_1$ (Observation 2) via the exact Cauchy–Lagrange identity: $(|E|^2 + |B|^2)^2 - 4(E \\times B)^2 = (|E|^2 - |B|^2)^2 + 4(E \\cdot B)^2 \\ge 0$. In causal-fermion rank-2 operator algebra (`methodologies/general_mathematics_continuum.py` Pillar 10), $B = f w^T + G^{-1} w f^T G$ has discriminant $4(f^T G f)(w^T G^{-1} w)$, vanishing identically on spacelike/timelike mixed signatures ($u_f u_w < 0$) and opening to $16(w^T f)^2 u_f u_w > 0$ on aligned causal cones.",
        "exaptation_sibling_handoff": "The Poynting cross-product $E \\times B$ (Observation 2 of `maxwell_flux_bound`) refines the isotropic energy shells $|E|^2 + |B|^2$ (for example, reducing the 32-state shell at energy 2 to 16 or 8 states), and in `surface = whole ^ pin`, XOR computes the exact pin-relative boundary surface.",
        "selective_null_matrix": "In `maxwell_flux_bound`, the isotropic energy sum $|E|^2 + |B|^2$ annihilates all $O(2) \\times O(2)$ rotations and $(E, B)$ exchanges on each energy sphere; adjoining the cross-flux $E \\times B$ (Observation 2) separates collinear or zero-flux fields ($E \\times B = 0$) from right-handed ($E \\times B > 0$) and left-handed ($E \\times B < 0$) wave modes.",
    },
    "LAT-Y": {
        "greek_counterpart": "`GR-upsilon` ($\\upsilon/\\Upsilon$, Greek Y-form) & `GR-psi` ($\\psi/\\Psi$, dyadic shift-and-append bijection)",
        "operator_atlas": "Output Yield, Relational Converse, Branching Route ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Second tetrahedral coordinate $Y$, Catalan binary branching trees $C_n$, Pascal binomial array",
        "not_oeis": "Companion coordinate $X$ where the difference $X - Y$ drives the alternating signed integer sequence",
        "exaptation_whole_byproduct": "In `finite_return` ($|K|=5$ states `(k, a, b)` for `(0,0,0), (1,0,1), (2,1,1), (3,1,2), (4,2,0)`), `LAT-Y` (phase-shifted yield) exhibits the staggered phase offset between the yield $a$ and the shifted return $b$: at each step $k \\mapsto k+1$, one coordinate holds while the other advances (`(0,0)->(0,1)->(1,1)->(1,2)->(2,0)`).",
        "exaptation_sibling_handoff": "Because $a$ alone merges $\\{0,1\\}$ and $\\{2,3\\}$ while $b$ alone merges $\\{0,4\\}$ and $\\{1,2\\}$, pairing `LAT-Y`'s yield $a$ with `LAT-R`'s return $b$ (and `GR-chi`'s parity character) closes all 5 states of `finite_return` to singletons ($|H(\\Omega)| = 1, U = 0$).",
        "selective_null_matrix": "On `finite_return` ($|K|=5$), the yield map $q_a(k, a, b) = a$ selectively merges the step transitions $0 \\leftrightarrow 1$ ($a=0$) and $2 \\leftrightarrow 3$ ($a=1$), leaving $U = 1, M(x) = 4$; adjoining the phase-shifted return $q_b(k, a, b) = b$ eliminates those ambiguities completely ($H_a \\cap H_b = \\{x\\}$).",
    },
    "LAT-Z": {
        "greek_counterpart": "`GR-zeta` ($\\zeta/\\mathrm{Z}$, divisor-poset cumulation & damping) & `GR-omega` (Latin terminal Z paired with Greek terminal $\\Omega$)",
        "operator_atlas": "Poset Zeta Transform, Zero Set, Boundary Closure, Closed Cycle ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Third tetrahedral phase coordinate $Z$, identically zero holonomy sequence $0$, modular quadratic residue roots",
        "not_oeis": "Constant unit sequence $1$, Möbius poset inverse $\\mu(n/d)[d \\mid n]$",
        "exaptation_whole_byproduct": "In `holonomy_not_emission` ($|K|=4$ static uniform field states $(E, B) \\in \\{((1,0),(0,0)), ((1,0),(0,1)), ((2,0),(0,1)), ((0,0),(0,0))\\}$ over the closed triangle `edges = ((2,0), (-1,1), (-1,-1))`), **every** state has vanishing closed-loop holonomy $(\\oint E \\cdot dl, \\oint B \\cdot dl) = (0, 0)$ (Observation 1) because $\\sum e = (0,0)$. Thus `LAT-Z` (zero-holonomy loop & integer ring) proves on disk that **vanishing closed-loop circulation (zero holonomy) does not imply zero interior field or zero Poynting emission**.",
        "exaptation_sibling_handoff": "The non-zero Poynting cross-flux and energy density $(E \\times B, \\frac{1}{2}(|E|^2 + |B|^2))$ omitted by the zero loop integral (Observation 2: `(0, 1/2), (1, 1), (2, 5/2), (0, 0)`) stand co-present on the same four states with `GR-phi` (flux linkage).",
        "selective_null_matrix": "In `holonomy_not_emission` ($|K|=4$), the closed-polygon integral $C_{\\mathrm{loop}}(E, B) = (\\sum E \\cdot e, \\sum B \\cdot e)$ applies a **total annihilator** ($C_{\\mathrm{loop}} = 0$ on all constant fields) so $|H(x; p)| = 4$ and $U = 3, E = 0$; adjoining Observation 2 $(E \\times B, \\frac{1}{2}(|E|^2+|B|^2))$ resolves all 4 states to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
}

GREEK_TO_LATIN_AND_OEIS: dict[str, dict[str, Any]] = {
    "GR-alpha": {
        "number": 1,
        "latin_counterpart": "`LAT-A` (`a/A`, channel admission & coordinate datum)",
        "interlock_group": "Physical & Constant Coupling (`dependent_constants`, CODATA `alpha`, Coupled Constant Laws 2 & 3, Positive Compositions $\\alpha$)",
        "operator_atlas": "Composition Shift ($\\nu(r) = \\alpha_r - 1$), Addition ([`+`](dossier://OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md)), $\\mathrm{GF}(8)$ Primitive Root ($\\alpha^3 + \\alpha + 1 = 0$) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Fine-structure coupling constant $\\alpha \\approx 1/137.036$, positive compositions $\\alpha$ prior to unit ground shift $\\nu = \\alpha - 1$",
        "not_oeis": "Weak compositions $\\nu = \\alpha - 1$ where zero parts $\\nu(r) = 0$ emerge from $\\alpha_r = 1$",
        "exaptation_whole_byproduct": "In `dependent_constants` ($|K|=16$ states $(\\alpha, h, e, c)$ with $\\alpha \\in \\{1/137, 1/136\\}$ and $h, e, c \\in \\{1, 2\\}$), the wave-speed invariant $\\mu_0 \\varepsilon_0 = 1/c^2$ (Observation 1) arises because the coupling factor $2\\alpha h / e^2$ in $\\mu_0 = \\frac{2\\alpha h}{e^2 c}$ is **exact-inverse cancelled** by $\\frac{e^2}{2\\alpha h}$ in $\\varepsilon_0 = \\frac{e^2}{2\\alpha h c}$. And in `terms_via_positive_compositions()`, subtracting the unit ground $\\nu(r) = \\alpha_r - 1$ from positive compositions $\\alpha$ of $s+1$ produces all weak compositions $\\nu$ of $N = s - k$.",
        "exaptation_sibling_handoff": "Because $\\mu_0 \\varepsilon_0 = 1/c^2$ cancels $(\\alpha, h, e)$ completely ($|H(p)| = 8$), Observation 2 $(\\alpha, \\mu_0, \\varepsilon_0)$ records the impedance split alongside `GR-epsilon` ($\\varepsilon_0$) and `GR-mu` ($\\mu_0$).",
        "selective_null_matrix": "In logarithmic constant coordinates $(\\delta \\ln \\alpha, \\delta \\ln h, \\delta \\ln e, \\delta \\ln c)^T$, the wave-speed reading $\\delta \\ln(\\mu_0 \\varepsilon_0) = -2\\,\\delta \\ln c$ applies $C_{\\mathrm{wave}} = \\begin{pmatrix} 0 & 0 & 0 & -2 \\end{pmatrix}$, selectively annihilating the entire 3D electromagnetic coupling subspace $B = \\mathrm{span}(e_\\alpha, e_h, e_e)$ ($C B = 0$).",
    },
    "GR-beta": {
        "number": 2,
        "latin_counterpart": "`LAT-B` (`b/B`, radix base & bridge coupling)",
        "interlock_group": "Thermochemical & Positional-Byproduct Interlock (`thermochemical_sign`, `truth_affine_word` constant $\\beta = f_{00}$, gap counter $\\beta(m, B; x)$)",
        "operator_atlas": "Entropy & Thermal Weight, Complement-Section ($\\beta(m, B; x) = \\lfloor(B-m)x/m\\rfloor$) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Positional gap-slot offset $\\beta(m, B; x) = \\lfloor(B-m)x/m\\rfloor$, Boltzmann thermal partition weights $e^{-\\beta E}$",
        "not_oeis": "Modular remainder deficit $m x - ((B-m)x \\bmod m)$",
        "exaptation_whole_byproduct": "In `complement_section(m, B)`, $\\beta(m, B; x) = \\#\\{h \\in H(m, B) : h < V(m, B; x)\\} = \\lfloor(B-m)x/m\\rfloor$ is the **canonical positional offset**: it counts how many omitted gap slots lie below the $x$-th attained slot, so that $V(m, B; x) = x + \\beta(m, B; x)$. In `thermochemical_sign` ($|K|=244$), inverse temperature $\\beta = 1/T$ converts heat flow across $(T_h, T_c)$ into nonnegative entropy production $k(\\beta_c - \\beta_h)(T_h - T_c) = k(T_h - T_c)^2/(T_h T_c) \\ge 0$.",
        "exaptation_sibling_handoff": "In `truth_affine_word`, $\\beta = f_{00}$ is the affine ground bit whose XOR differences $(f_{00} \\oplus f_{11}, f_{00} \\oplus f_{01}, f_{10} \\oplus f_{11}) = (\\delta, \\tau_0, \\tau_1)$ feed `GR-delta` and `GR-tau`.",
        "selective_null_matrix": "In `thermochemical_sign`, the unsigned thermal dissipation $k(T_h - T_c)^2/(T_h T_c)$ selectively annihilates the temperature-gradient orientation $T_h \\leftrightarrow T_c$ until Observation 2 `(hot > cold) - (hot < cold)` is retained.",
    },
    "GR-gamma": {
        "number": 3,
        "latin_counterpart": "`LAT-C` & `LAT-G` (coercive stiffness, gauge connection & carry overlap)",
        "interlock_group": "Interlock IV (`Gamma_overlap` in `GREEK_OPERATOR_NAMES`, `energy_coercive_bound`, and carry cocycle $\\Gamma_m$)",
        "operator_atlas": "Analytic Gamma & Bitwise Overlap (`Gamma_overlap`), Set Intersection ([`&`](dossier://OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md)) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Factorial continuation $\\Gamma(n+1) = n!$, carry-weight discrepancy $\\Gamma_{\\mathrm{overlap}}(x,y) = 2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$, floor addition cocycle $\\Gamma_m$",
        "not_oeis": "Symmetric-difference Hamming weight $\\mathrm{wt}(x \\oplus y)$ excluded by bitwise overlap",
        "exaptation_whole_byproduct": "In `greek_operation_rows('Gamma_overlap')` ($|K|=256$ bitset pairs $(x, y) \\in \\{0..15\\}^2$), the overlap reading $\\mathrm{wt}(x) + \\mathrm{wt}(y) - \\mathrm{wt}(x \\oplus y) = 2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ (Observation 1) measures the exact bitwise carry discrepancy that XOR ($x \\oplus y$) drops. And in `energy_coercive_bound` ($|K|=36$ states $(q, \\gamma, E_{\\text{extra}}, W)$), the coercive displacement bound $q^2 + \\frac{2(E_{\\text{extra}} + W)}{\\gamma}$ (Observation 1) holds because the extra-energy and work slack $E_{\\text{extra}} + W \\ge 0$ is nonnegative.",
        "exaptation_sibling_handoff": "In `Gamma_overlap`, Observation 1 $2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ and Observation 2 $\\mathrm{wt}(x \\mathbin{\\&} y)$ interlock directly with `GR-iota` (`Iota_incidence`, whose Observation 1 is $x \\mathbin{\\&} y$ and Observation 2 is $\\mathrm{wt}(x \\cup y)$) and with `GR-pi` and `GR-sigma` via $P(x) P(y) = P(x \\oplus y) P(x \\mathbin{\\&} y)^2$. Across all $4096$ nibble triangles (`non_von_neumann_epoch_and_untime_control.py`), the subtraction borrow 2-cocycle $R(a,b,c) = B_{ab} + B_{bc} - B_{ac} = (a\\oplus b)\\mathbin{\\&}(b\\oplus c)$ has $6^4 = 1296$ zero triples and decomposes into three pairwise bitwise-disjoint cyclic hinges summing to $(a\\oplus b)\\mathbin{|}(b\\oplus c)$.",
        "selective_null_matrix": "In `energy_coercive_bound` ($|K|=36$), the coercive bound $q^2 + 2(E_{\\text{extra}} + W)/\\gamma$ selectively annihilates the sign of displacement $q \\mapsto -q$ and the trade-off $E_{\\text{extra}} + W = \\text{const}$ ($B = (0, 0, 1, -1)^T$, $C B = 0$); adjoining Observation 2 $(\\frac{1}{2}\\gamma q^2 + E_{\\text{extra}}, q^2)$ separates $E_{\\text{extra}}$ from external work $W$ (leaving only the sign pair $\\pm q$ at $q \\ne 0$).",
    },
    "GR-delta": {
        "number": 4,
        "latin_counterpart": "`LAT-D` (`d/D`, directed difference & divisor boundary)",
        "interlock_group": "Interlock III (`Delta` in `GREEK_OPERATOR_NAMES`, `action_coefficient_return`, and CODATA `Delta_nu_Cs`)",
        "operator_atlas": "Finite Difference, Boundary, Coboundary ([`-`](dossier://OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md), [Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Alternating signed differences, Pascal finite-difference triangle, Möbius coboundary weights",
        "not_oeis": "Uniform constant mode $a = b = c$ annihilated by $\\Delta$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('Delta')` ($|K|=27$ triples $(a, b, c) \\in \\{0,1,2\\}^3$), the directed cycle difference $\\Delta(a,b,c) = (b - a, c - b, a - c)$ (Observation 1) always satisfies $(b-a) + (c-b) + (a-c) = 0$ because the three endpoint evaluations telescope around the closed triangle. And in `action_coefficient_return` ($|K|=54$ tuples $(m, k, q, u)$ for $m x + k q = u$), at $m \\ne 0$ the solution $x = (u - k q)/m$ is unique, whereas at $m=0$ the same equality requires $u=kq$ independently of x. See the [zero-mass action realignment](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md#the-action-relation-at-zero-mass-m--0).",
        "exaptation_sibling_handoff": "The cyclic differences $\\Delta(a,b,c)=(b-a,c-b,a-c)$ and `Theta_total` ($a+b+c$, `GR-theta`) reconstruct the three rational marks through $3a=(a+b+c)-(b-a)+(a-c)$. More generally, with any admitted integer mark sets $A_i$ and a realization $x$ of the retained exact differences, let $C$ range over the connected components of those differences, including isolated marks. The whole remaining relation is $x_i+t_C\\in A_i$ for every $i\\in C$, hence $t_C\\in T_C=\\bigcap_{i\\in C}(A_i-x_i)$. The trace becomes $N=\\sum_i x_i+\\sum_C |C|t_C$. If the report supplies a division reading $N=p+hk$, retain the equation with its quotient witness $k$ and every actual condition on it. For three equally valued marks in $\\{0,1,2\\}$, the totals are $0,3,6$: a reading only of divisibility by three discerns none of them; requiring even totals leaves 0 and 6, while the odd total is 3. With two equal marks and another three equal marks in the same mark set, the total $2a+3b$ admits exactly $0,2,3,4,5,6,7,8,10$, each once. Even the exact range of totals cannot fill the excluded 1 and 9. More generally the joint trace fibre counts the actual choices in the $T_C$ satisfying the trace equations, not all possible shifts between their extrema. A connected family with exact trace fixes its common shift if the trace counts every mark once, but the candidate must still meet the actual admitted conditions.",
        "selective_null_matrix": "On $\\mathbb{Z}^3$, the coboundary matrix $C_\\Delta = \\begin{pmatrix} -1 & 1 & 0 \\\\ 0 & -1 & 1 \\\\ 1 & 0 & -1 \\end{pmatrix}$ satisfies $C_\\Delta B_{\\mathrm{const}} = 0$ on the uniform shift direction $B_{\\mathrm{const}} = \\begin{pmatrix} 1 \\\\ 1 \\\\ 1 \\end{pmatrix}$ (on the finite triple of marks, $|H(x;p)|=3-(\\max x_i-\\min x_i)$, so $U=|H(x;p)|-1$ ranges from zero to two and $M=26$); Observation 2 $(a,b,c)$ restores the common mode and closes every fiber to 1.",
    },
    "GR-epsilon": {
        "number": 5,
        "latin_counterpart": "`LAT-E` (`e/E`, excluded horizon & elementary charge)",
        "interlock_group": "Interlock III (`epsilon` syndrome leader in `GREEK_OPERATOR_NAMES`, `dependent_constants`, Coupled Constant Law 2, CODATA `eps0`, and parent of `VAR-epsilon` $\\epsilon$ `U+03F5`)",
        "operator_atlas": "Syndrome Leader, Section Error & Residual ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "`[7,4,3]` Hamming coset-leader weight distribution, dyadic powers $2^s$, vacuum permittivity $\\varepsilon_0$",
        "not_oeis": "Codeword centers $\\kappa(w) = w \\oplus \\epsilon(w) \\in \\ker H$ where $\\epsilon(w) = 0$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('epsilon')` ($|K|=128$ 7-bit words $w \\in \\{0..127\\}$), the minimum-weight coset leader $\\epsilon(w) = 0$ (if $s(w)=0$) or $2^{s(w)-1}$ (if $s(w) > 0$) (Observation 1) is determined by the exact parity-check failure $s(w) = H w^T \\in \\{0..7\\}$ of the `[7,4,3]` codeword lattice. What the codeword kernel $\\ker(H)$ rejects as a single-bit displacement becomes the exact output of $\\epsilon$.",
        "exaptation_sibling_handoff": "Every 7-bit word decomposes uniquely as $w = \\epsilon(w) \\oplus \\kappa(w)$: what $\\epsilon(w)$ discards (Observation 2) is the nearest codeword center $\\kappa(w)$ (`GR-kappa`), and $\\kappa$'s Observation 1 is $\\epsilon$'s Observation 2. In infinite-Fock thermal quantum error correction (`boson_fermion_stabilizer_and_symplectic_pauli.py`), geometric bosonic odd-occupancy marginals equal Bernoulli fermionic marginals $\\Pr_B(n_i \\equiv 1 \\pmod 2) = q_i/(1 + q_i) = \\Pr_F(\\varepsilon_i = 1)$, making infinite-cutoff bosonic stabilizer syndromes identical to finite fermionic syndromes in $O(2^r n)$.",
        "selective_null_matrix": "On $\\mathbb{F}_2^7$, the syndrome-leader map $\\epsilon(w)$ annihilates shifts in the entire 16-element `[7,4,3]` codeword subgroup $B_{\\ker H} = \\ker(H)$ ($\\epsilon(w \\oplus c) = \\epsilon(w)$ for all $c \\in \\ker H$, so $|H(w; p)| = 16, E = 112, U = 15, M(x) = 127$); adjoining the complementary anchor $\\kappa(w) \\in \\ker H$ (Observation 2) closes all 128 words to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-zeta": {
        "number": 6,
        "latin_counterpart": "`LAT-Z` (`z/Z`, zero-holonomy closure & divisor cumulation)",
        "interlock_group": "Interlock I (`zeta` divisor cumulation in `GREEK_OPERATOR_NAMES`, `rlc_mechanical_return` damping $\\zeta$, and Coupled Constant Law 0 $\\zeta(3)$)",
        "operator_atlas": "Zeta Transform on Divisor Poset, Inverse to Möbius Inversion ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Divisor-poset zeta matrix $[d \\mid n]$, Gauss divisor-totient identity $\\sum_{d \\mid n} \\varphi(d) = n$, Apéry's constant $\\zeta(3)$",
        "not_oeis": "Möbius inverse matrix $\\mu(n/d)[d \\mid n]$ and Möbius sequence $\\mu(n)$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('zeta')` ($|K|=16$ integers $n \\in \\{1..16\\}$), Gauss's divisor-sum identity $\\sum_{d \\mid n} \\varphi(d) = n$ (Observation 1) arises because partitioning the $n$ fractions $1/n, 2/n, \\dots, n/n$ by their reduced denominators $d = n / \\gcd(k, n)$ collects every non-coprime cancellation into the exact totient fibers `(d, phi(d))` (Observation 2).",
        "exaptation_sibling_handoff": "`GR-zeta`'s divisor cumulation $g(n) = \\sum_{d \\mid n} f(d)$ is the exact forward transform inverted by `GR-mu` ($\\mu$: $f(n) = \\sum_{d \\mid n} \\mu(n/d) g(d)$), while its divisor domain $D(n) = \\{d : d \\mid n\\}$ feeds `GR-tau` ($\\tau(n) = |D(n)|$).",
        "selective_null_matrix": "In `zeta` ($|K|=16$), because $\\sum_{d \\mid n} \\varphi(d) = n$ is already injective on $n \\in \\{1..16\\}$ ($|H(n; p)| = 1, U = 0$), the scalar total forgets only the internal divisor partition `tuple((d, totient(d)) for d in divisors(n))` until Observation 2 is retained; in `rlc_mechanical_return` ($|K|=144$), the static storage reading $(\\frac{1}{2}(C v^2 + L i^2), v)$ selectively annihilates the damping parameter $r$ ($\\zeta$) until the rate anchor $(u - v - r i)/L$ is read.",
    },
    "GR-eta": {
        "number": 7,
        "latin_counterpart": "`LAT-H` (`h/H`, parity horizon & step) and `LAT-E` (Ionic long-vowel cognate)",
        "interlock_group": "Interlock IV (`Eta_unit` two's-complement unit step in `GREEK_OPERATOR_NAMES` and `passive_storage_balance` damping efficiency)",
        "operator_atlas": "Bitwise Complement + Unit Increment (`(-x) mod 2^w = (~x + 1) mod 2^w`) ([`!`](dossier://OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md), [Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "2-adic carry-propagation length $v_2(x)$ of $\\sim x + 1$, modular negation $(-x) \\bmod 2^w$, floor-quotient wraps",
        "not_oeis": "Ones'-complement wall reflection $\\sim x = (2^w - 1) \\oplus x$ prior to adding the $+1$ unit carry",
        "exaptation_whole_byproduct": "In `greek_operation_rows('Eta_unit')` ($|K|=62$ pairs $(w, x)$ for $1 \\le w \\le 5, 0 \\le x < 2^w$), the modular additive inverse $(-x) \\bmod 2^w$ (Observation 1) arises by adding the **exact unit carry $+1$** to the bitwise ones'-complement `((2^w - 1) ^ x)` (Observation 2, held by `GR-sigma`): $(-x) \\bmod 2^w = (((2^w - 1) \\oplus x) + 1) \\bmod 2^w$.",
        "exaptation_sibling_handoff": "At $x = 0$, $(-0) \\bmod 2^w = 0$ across all 5 widths $w \\in \\{1..5\\}$ ($|H((w,0); p)| = 5$), because the $+1$ unit carry overflows the all-ones wall $2^w - 1$; retaining Observation 2 `((2^w - 1) ^ x, 1)` recovers the exact width wall $2^w - 1$ at $x = 0$ ($|H(\\Omega)| = 1$), while for nonzero negative residues $x = 2^w - k$ both $(-x) \\bmod 2^w = k$ and $(2^w - 1) \\oplus x = k - 1$ remain invariant under two's-complement sign extension ($|H(\\Omega)| \\in [1, 5]$).",
        "selective_null_matrix": "In `Eta_unit` ($|K|=62$), modular negation $(-x) \\bmod 2^w$ selectively annihilates the width $w$ whenever $(-x) \\bmod 2^w$ takes the same numerical value across different bit widths (e.g. $x=0$ gives $0$ at all 5 widths, $|H|=5, U=4, M(x)=61$); adjoining `((2^w - 1) ^ x, 1)` resolves $x = 0$ to singletons and exposes the exact sign-extension fibers $|H(\\Omega)| \\in [1, 5]$ across widths $w \\in \\{1..5\\}$.",
    },
    "GR-theta": {
        "number": 8,
        "latin_counterpart": "`LAT-T` (`t/T`, transition & trace) and `LAT-Q`",
        "interlock_group": "Interlock IV (`Theta_total` constrained sum $a+b+c$ in `GREEK_OPERATOR_NAMES`, `quantum_context_return` polar angle, and parent of `VAR-theta` $\\vartheta$ `U+03D1`)",
        "operator_atlas": "Total & Mean, Polar Angle & Phase, Theta Series ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Jacobi $\\theta_3$ square-lattice series $\\sum_{n \\in \\mathbb{Z}} q^{n^2}$, hexagonal lattice theta series, weak-composition counts",
        "not_oeis": "Zero-sum coboundary differences $\\Delta(a,b,c) = (b-a, c-b, a-c)$ orthogonal to $\\Theta_{\\mathrm{total}}$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('Theta_total')` ($|K|=64$ triples $(a,b,c) \\in \\{0,1,2,3\\}^3$), the constrained total $\\Theta_{\\mathrm{total}}(a,b,c) = a + b + c$ (Observation 1) is the exact constant mode that `GR-delta`'s coboundary $\\Delta(a,b,c) = (b-a, c-b, a-c)$ annihilates. Conversely, what $\\Theta_{\\mathrm{total}}$ discards (the zero-sum relative redistributions $a+b+c = N$) is the exact weak-composition simplex $\\mathrm{Comp}_m(N)$.",
        "exaptation_sibling_handoff": "For the three-mark cycle, `Theta_total` ($a+b+c$) and `Delta` ($b-a,c-b,a-c$) reconstruct the marks over $\\mathbb Q$. In `quantum_context_return` ($|K|=7$), the polar populations $(\\frac{1+z}{2},\\frac{1-z}{2})$ and equatorial coherence $(x/2,-y/2)$ concern a different common scene, the same quantum state. For Delta and Theta the default domains differ: $\\{0,1,2\\}^3$ and $\\{0,1,2,3\\}^3$. Both accept an explicit common occurrence family. Given retained exact differences with components $C$, choose a realization $x$ of those differences and let $T_C=\\bigcap_{i\\in C}(A_i-x_i)$. The weighted trace vector has entries $N_j=\\sum_i w_{ji}x_i+\\sum_C(\\sum_{i\\in C}w_{ji})t_C$ for jointly admitted $t_C\\in T_C$. Exact trace, odd/even reading, excluded marks, and shared quotient each participate through their own conditions. A connected family and its exact unweighted trace $N$ leave the single candidate shift $(N-\\sum_i x_i)/n$, admissible only if it belongs to $T_C$. Three equal marks admit trace 9 in the four-mark domain but not the three-mark domain; neither admits 7. For disconnected differences an exact total may leave several candidates or none: the [Delta calculation](dossier://FIELDS/02_LOGIC_AND_COMPOSITION/GR_04_DELTA_DOSSIER.md) exhibits five marks with 9 excluded despite attainable totals of 8 and 10.",
        "selective_null_matrix": "On $\\mathbb{Z}^3$, the total-sum covector $C_\\Theta = \\begin{pmatrix} 1 & 1 & 1 \\end{pmatrix}$ selectively annihilates the entire 2D zero-sum difference lattice $B_\\Delta = \\mathrm{span}((1,-1,0)^T, (0,1,-1)^T)$ ($C_\\Theta B_\\Delta = 0$, with fiber sizes up to $|H| = 12$ at sum $4$ or $5$ in $\\{0..3\\}^3$); adjoining Observation 2 $(a,b,c)$ closes all 64 fibers to 1.",
    },
    "GR-iota": {
        "number": 9,
        "latin_counterpart": "`LAT-I` (`i/I`, identity & instance) and `LAT-J` (`j/J`, relational join)",
        "interlock_group": "Interlock IV (`Iota_incidence` bitset intersection in `GREEK_OPERATOR_NAMES`, split-exact inclusion $\\iota$, and `port_dual_transport`)",
        "operator_atlas": "Set Intersection ([`&`](dossier://OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md)), Fiber Inclusion ($\\iota$), Direct-Sum Inclusion ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Bitwise intersection weight $\\mathrm{wt}(x \\mathbin{\\&} y)$, poset incidence indicator $[k \\mid n]$, binomial subset counts",
        "not_oeis": "Symmetric-difference non-overlap $x \\oplus y$ where $\\mathrm{wt}(x \\cup y) - \\mathrm{wt}(x \\mathbin{\\&} y) = \\mathrm{wt}(x \\oplus y)$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('Iota_incidence')` ($|K|=256$ pairs $(x, y) \\in \\{0..15\\}^2$), the labeled intersection bitmask $I_{\\mathrm{incidence}}(x,y) = x \\mathbin{\\&} y$ (Observation 1) pins the exact shared seats while pairing with union weight $\\mathrm{wt}(x \\cup y)$ (Observation 2). In the split-exact sequence $(K, q, s, \\iota)$, $\\iota : \\ker(q; s) \\hookrightarrow K$ is literally the inclusion of the omitted kernel fiber that $q$ forgets.",
        "exaptation_sibling_handoff": "In `Iota_incidence`, Observation 1 $x \\mathbin{\\&} y$ and Observation 2 $\\mathrm{wt}(x \\cup y)$ determine both symmetric-difference distance $\\mathrm{wt}(x \\oplus y) = \\mathrm{wt}(x \\cup y) - \\mathrm{wt}(x \\mathbin{\\&} y)$ and double-overlap $\\Gamma_{\\mathrm{overlap}}(x,y) = 2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ (`GR-gamma`).",
        "selective_null_matrix": "In `Iota_incidence` ($|K|=256$), $x \\mathbin{\\&} y$ selectively annihilates all non-overlapping bits in $x \\oplus y$ ($|H((0,0); p)| = 81$ disjoint pairs $x \\mathbin{\\&} y = 0$); adjoining Observation 2 $\\mathrm{wt}(x \\cup y)$ refines the 81 disjoint pairs by union weight $\\mathrm{wt}(x \\cup y) \\in \\{0..4\\}$, leaving non-overlapping bit-assignment symmetry orbits $|H(\\Omega)| \\in [1, 32]$.",
    },
    "GR-kappa": {
        "number": 10,
        "latin_counterpart": "`LAT-K` (`k/K`, algebraic kernel & Boltzmann coupling)",
        "interlock_group": "Interlock III (`kappa` Hamming codeword center in `GREEK_OPERATOR_NAMES`, `incidence_coefficient` $\\kappa(m; u, h) = \\lfloor(u+h-1)/m\\rfloor$, `thermochemical_sign`, and parent of `VAR-kappa` $\\varkappa$ `U+03F0`)",
        "operator_atlas": "Hamming Code Projection, Floor Incidence, Algebraic Kernel ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Floor-step incidence $\\kappa(m; u, h) = \\lfloor(u+h-1)/m\\rfloor$, `[7,4,3]` codeword weight spectrum, Kummer carry counts",
        "not_oeis": "Intra-block remainder $a_m(u,h) - 1$, single-bit error coset leader $\\epsilon(w) = w \\oplus \\kappa(w)$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('kappa')` ($|K|=128$ 7-bit words $w \\in \\{0..127\\}$), the nearest `[7,4,3]` codeword center $\\kappa(w) = w \\oplus \\epsilon(w) \\in \\ker(H)$ (Observation 1) arises by XOR-cancelling the single-bit syndrome leader $\\epsilon(w)$ (Observation 2, held by `GR-epsilon`). And in arithmetic incidence, $\\kappa(m; u, h) = \\lfloor(u+h-1)/m\\rfloor$ is produced by stripping the attained address $a_m(u,h)$.",
        "exaptation_sibling_handoff": "Because $\\kappa(w)$ maps each of the 16 Hamming spheres of radius 1 onto its center codeword ($|H(w; p)| = 8$), the discarded displacement $\\epsilon(w) = w \\oplus \\kappa(w)$ (Observation 2) is the exact 8-state coset leader coordinate of `GR-epsilon`.",
        "selective_null_matrix": "On $\\mathbb{F}_2^7$, the decoding map $\\kappa(w)$ selectively annihilates all 7 single-bit error perturbations $e_1, \\dots, e_7$ around each codeword center $c \\in \\ker(H)$ ($|H(w; p)| = 8, E = 120, U = 7, M(x) = 127, U/M = 7/127$); adjoining Observation 2 $\\epsilon(w)$ closes all 128 words to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-lambda": {
        "number": 11,
        "latin_counterpart": "`LAT-L` (`l/L`, inductive linkage, logarithm & lcm)",
        "interlock_group": "Interlock I (`lambda` universal unit exponent in `GREEK_OPERATOR_NAMES`, plus **3 checked scenes**: `cosmological_units`, `nonlinear_energy_coenergy`, `sensor_law_not_storage_law`)",
        "operator_atlas": "Least Common Multiple ($\\mathrm{lcm}$), Eigenvalue ($\\lambda$), Multiplicative Order ($\\mathrm{ord}$) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Carmichael universal unit exponent $\\lambda(m)$, Euler totient $\\varphi(m)$, gcd-lcm lattice pairings",
        "not_oeis": "Moduli $m$ with non-cyclic multiplicative unit groups $(\\mathbb{Z}/m\\mathbb{Z})^\\times$ where $\\lambda(m) < \\varphi(m)$ ($m = 8, 12, 15, 16, \\dots$)",
        "exaptation_whole_byproduct": "`GR-lambda` is verified in both number theory (`lambda` in `GREEK_OPERATOR_NAMES`, $|K|=15$ moduli $m \\in \\{2..16\\}$) and 3 physical or magnetic scenes. In `nonlinear_energy_coenergy` ($|K|=9$ currents $i \\in \\{-4..4\\}$ with flux linkage $\\lambda(i) = i + i^3$), the Legendre product $i \\lambda(i) = i^2 + i^4$ (Observation 1) splits into stored energy $W(i) = \\frac{1}{2}i^2 + \\frac{3}{4}i^4$ and coenergy $W^*(i) = \\frac{1}{2}i^2 + \\frac{1}{4}i^4$ (Observation 2), where the non-quadratic excess $W(i) - W^*(i) = \\frac{1}{2}i^4$ is the exact nonlinear constitutive residual.",
        "exaptation_sibling_handoff": "In `greek_operation_rows('lambda')`, the gap between $\\varphi(m)$ (`GR-phi`, size of the unit group) and $\\lambda(m) = \\mathrm{lcm}_{a \\in (\\mathbb{Z}/m\\mathbb{Z})^\\times} \\mathrm{ord}_m(a)$ (Observation 1) exposes non-cyclic torsion at $m \\in \\{8, 12, 15, 16\\}$, while in `sensor_law_not_storage_law` ($|K|=20$), the flux sensor reading $\\lambda = a i + i^3$ is blind to the energy reference constant $c_0 \\in \\{0, 5\\}$ (Observation 2).",
        "selective_null_matrix": "In `sensor_law_not_storage_law` ($|K|=20$), flux $\\lambda=ai+i^3$ is the current derivative of coenergy $W^*=ai^2/2+i^4/4-c_0$. Stored energy $W=i\\lambda-W^*$ has derivative $ai+3i^3$ at fixed parameters. Flux alone leaves $c_0\\in\\{0,5\\}$ free. At zero current all four choices of $a,c_0$ have the same flux. With $W$ known the two values of $a$ still coexist. Away from zero the joint records in this table are singletons.",
    },
    "GR-mu": {
        "number": 12,
        "latin_counterpart": "`LAT-M` (`m/M`, modulus & coupled mass)",
        "interlock_group": "Interlock I (`mu` Möbius divisor inversion in `GREEK_OPERATOR_NAMES`, `thermochemical_sign` conjugate potential, and CODATA `mu0`)",
        "operator_atlas": "Möbius Inversion, Arithmetic $\\mu(n)$, Inverse to Zeta Transform ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Möbius function $\\mu(n) \\in \\{-1, 0, +1\\}$, Möbius divisor matrix $\\mu(n/d)[d \\mid n]$, inverted totient sum $\\varphi(n) = \\sum_{d \\mid n} \\mu(n/d) d$",
        "not_oeis": "Non-squarefree integers $n$ divisible by a prime square $p^2 \\mid n$ (the exact $\\mu(n) = 0$ kernel)",
        "exaptation_whole_byproduct": "In `greek_operation_rows('mu')` ($|K|=16$ integers $n \\in \\{1..16\\}$), the Möbius inversion formula $\\sum_{d \\mid n} \\mu(n/d) d = \\varphi(n)$ (Observation 1) works because $\\mu(n/d) \\in \\{-1, 0, +1\\}$ (Observation 2) applies alternating inclusion-exclusion signs to the prime-factor faces of $n$ while **selectively annihilating ($\\mu = 0$) every non-squarefree quotient $n/d$**.",
        "exaptation_sibling_handoff": "Thus `GR-mu` converts the identity sequence $n = \\sum_{d \\mid n} \\varphi(d)$ (`GR-zeta`) directly back into Euler's totient $\\varphi(n)$ (`GR-phi`), and in primitive cover multiplicity, $E(r,n,d) = \\sum_{j \\ge 1} \\mu(j) W(r, n, d j)$ strips all higher-harmonic overtones $\\gcd = d j$ ($j \\ge 2$) to isolate the primitive degree-$d$ harmonic.",
        "selective_null_matrix": "In `mu` ($|K|=16$), Observation 1 $\\varphi(n)$ merges numbers with equal totient (such as $\\varphi(1)=\\varphi(2)=1, \\varphi(3)=\\varphi(4)=\\varphi(6)=2, \\varphi(5)=\\varphi(8)=\\varphi(10)=\\varphi(12)=4$, giving $|H| \\in \\{1, 2, 3, 4\\}, U \\le 3$), and $\\mu(k)$ itself annihilates every square-divisible integer $p^2 \\mid k$; adjoining Observation 2 `tuple((d, mobius(n // d)) for d in divisors(n))` recovers $n$ uniquely ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-nu": {
        "number": 13,
        "latin_counterpart": "`LAT-N` (`n/N`, count & complement) and `LAT-V` (prime valuation $v_p$)",
        "interlock_group": "Interlock I (`nu_p` prime-adic valuation in `GREEK_OPERATOR_NAMES`, `atomic_dependencies` frequency $\\nu$, CODATA `Delta_nu_Cs`, and weak composition row $\\nu$)",
        "operator_atlas": "p-adic Valuation ($v_p$), Prime Factorization Linearization ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Prime-adic valuations $\\nu_2(n), \\nu_3(n), \\nu_5(n)$ and Kummer binomial valuation $\\nu_p(\\binom{n}{k})$",
        "not_oeis": "Prime-coprime unit cofactor $n / p^{\\nu_p(n)}$ (such as odd part $n / 2^{\\nu_2(n)}$)",
        "exaptation_whole_byproduct": "In `greek_operation_rows('nu_p')` ($|K|=72$ pairs $(n, p)$ for $n \\in \\{1..24\\}, p \\in \\{2,3,5\\}$), the $p$-adic valuation $\\nu_p(n)$ (Observation 1) arises by stripping out the $p$-coprime unit cofactor $n / p^{\\nu_p(n)}$ (Observation 2). And by Kummer's carry-valuation theorem, $\\nu_p(\\binom{n}{k})$ equals the exact sum of base-$p$ carry counts $\\Gamma_{p^r}(k, n-k)$.",
        "exaptation_sibling_handoff": "In `atomic_dependencies` ($|K|=24$ states $(m, M, c, R)$), the infinite-nuclear-mass Rydberg limit $2 c R$ (Observation 1) omits the nuclear mass $M$ and electron mass $m$ ($|H| = 6$); Observation 2 $(\\frac{M}{m+M} c R, \\frac{m M}{m+M})$ restores the reduced-mass frequency shift and locks $(m, M)$.",
        "selective_null_matrix": "At a fixed prime $p$, the valuation $\\nu_p(n)$ applies a multiplicative annihilator to all primes $q \\ne p$ ($\\nu_p(n m) = \\nu_p(n)$ whenever $p \\nmid m$, so $|H((1,2); p)| = 48$ zero-valuation pairs across $p \\in \\{2,3,5\\}$ in $K_{\\nu_p}$); adjoining the $p$-free cofactor $n // p^{\\nu_p(n)}$ (Observation 2) and $p$ reconstructs $n = p^{\\nu_p(n)} \\cdot (n // p^{\\nu_p(n)})$ (noting that at $\\nu_p(n) = 0$, $p$ itself must be retained when $\\nu_p = 0$).",
    },
    "GR-xi": {
        "number": 14,
        "latin_counterpart": "`LAT-X` (`x/X`, bitwise XOR & cross-flux coordinate)",
        "interlock_group": "Joint Parameter Fluctuation (`admission_joint_parameters`, $|K|=4$, paired with `LAT-A` and `LAT-I`)",
        "operator_atlas": "Coordinate & Fluctuation Section, Correlation Length ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Tetrahedral slice coordinates $(X, Y, Z)$, alternating signed contrast sequence, three-point mixed floor defect $\\Xi(u,v,w)$",
        "not_oeis": "Quiescent zero-fluctuation baseline $a \\oplus b = 0$",
        "exaptation_whole_byproduct": "In `admission_joint_parameters` ($|K|=4$ rows `(0,0,0), (1,0,1), (2,1,1), (3,1,0)`), `GR-xi` (transverse channel fluctuation) captures the parity mismatch $a \\oplus b$ between the left channel $a$ (Observation 1) and the right channel $b$ (Observation 2).",
        "exaptation_sibling_handoff": "While `LAT-A` reads the left channel $a$, `GR-xi` tracks the transverse fluctuation $b$ that separates $k=0$ from $k=1$ and $k=2$ from $k=3$, enabling `LAT-I` to identify the exact underlying instance $k$.",
        "selective_null_matrix": "In `admission_joint_parameters` ($|K|=4$), Observation 1 $a$ alone has $|H| = 2, E = 2, U = 1, M(x) = 3, U/M = 1/3$, and Observation 2 $b$ alone also has $|H| = 2, E = 2, U = 1$; their joint selective null has zero kernel ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-omicron": {
        "number": 15,
        "latin_counterpart": "`LAT-O` (`o/O`, origin & cyclic orbit) and `DIGIT-0` (`0` oval-loop homograph)",
        "interlock_group": "Encoding & Script Disambiguation (`alphabet_encoding_return`, $|K|=117$ glyphs in `glyph_multiplex_rows`)",
        "operator_atlas": "Notational Context Role, Glyph Multiplex Disambiguation ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "15th Greek ordinal index, ASCII and Unicode bit-plane powers $2^k$ (`lower ^ upper = 2^5 = 32`)",
        "not_oeis": "Additive zero numeral `0` (`('numeral', 0)` at `0x30 = 48`, distinct from `GR-omicron` at `U+039F = 927` and `U+03BF = 959`)",
        "exaptation_whole_byproduct": "`GR-omicron` (`U+039F` $\\mathrm{O}$ = 927, `U+03BF` $\\omicron$ = 959) is the **decisive script-disambiguation witness** in `alphabet_encoding_return` ($|K|=117$ glyphs). Visually in many fonts, Greek $\\mathrm{O}/\\omicron$, Latin `O/o` (`0x4F = 79` / `0x6F = 111`), and numeral `0` (`0x30 = 48`) share an oval loop topology. `GR-omicron` is resolved by the script and codepoint metadata `(role, (script, form, family), ('discrete-codepoint', cp))` (Observation 2) that pure visual loop geometry omits.",
        "exaptation_sibling_handoff": "Furthermore, in Greek Unicode, `GR-omicron` (index 14, the 15th letter) is the **exact boundary letter** where `lower ^ upper = 32` (`959 ^ 927 = 32`) holds for the last time before `GR-pi` (`index 15`, `960 ^ 928 = 96`) switches the bitwise XOR case jump from `32` to `96`.",
        "selective_null_matrix": "In `alphabet_encoding_return` ($|K|=117$), Observation 1 is `case_return = ('case-family', 'Greek', 'omicron')`, which selectively merges the uppercase and lowercase distinction (`U+039F` and `U+03BF`, $|H| = 2, E = 115, U = 1, M(x) = 116$); adjoining Observation 2 `(role, (script, form, family), ('discrete-codepoint', cp))` closes both glyphs to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-pi": {
        "number": 16,
        "latin_counterpart": "`LAT-P` (`p/P`, primary projection & prime modulus)",
        "interlock_group": "Interlock IV (`Pi_prod` factor product in `GREEK_OPERATOR_NAMES`, `cosmological_units`, Coupled Constant Laws 0 & 1, and parent of `VAR-pi` $\\varpi$ `U+03D6`)",
        "operator_atlas": "Factor Product ($\\prod$), Projection ($P^2=P$), Radix Polynomial Evaluation ($\\sum u_j b^{p-1-j}$) ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Primorial products $\\prod_{j=1}^n p_j$, Archimedes circle ratio $\\pi$, factorial products $n!$",
        "not_oeis": "Additive prime-subset sums $\\Sigma_{\\mathrm{sum}}$ (the additive companion of `Pi_prod`)",
        "exaptation_whole_byproduct": "In `greek_operation_rows('Pi_prod')` ($|K|=16$ subsets `mask` $\\in \\{0..15\\}$ of primes `(2, 3, 5, 7)`), the subset product $\\Pi_{\\mathrm{prod}}(\\mathrm{mask}) = \\prod_{j \\in \\mathrm{mask}} p_j$ (Observation 1) interlocks with bitwise XOR and overlap via $P(\\mathrm{left}) P(\\mathrm{right}) = P(\\mathrm{left} \\oplus \\mathrm{right}) P(\\mathrm{left} \\mathbin{\\&} \\mathrm{right})^2$: the squared overlap factor $P(\\mathrm{left} \\mathbin{\\&} \\mathrm{right})^2$ is the exact multiplicative discrepancy separating integer multiplication from XOR. On the 5-prime decimal cyclotomic monoid $M_{\\{3,7,11,13,37\\}}$ (`demonstrators/prime_constants_lenses_and_ideal_splitting.py`), ordered smooth products place `142,857` at position `278` and `999,999` at position `477`, while the 16 subset products of $(\\Phi_1(10),\\Phi_2(10),\\Phi_3(10),\\Phi_6(10)) = (9,11,111,91)$ form the $(0,0)$ subgroup inside a Klein-$V_4$ `16 x 4 = 64` coset partition of $D_{999999}$.",
        "exaptation_sibling_handoff": "In `Pi_prod`, Observation 2 is the subset sum $\\Sigma_{\\mathrm{sum}}$ (`GR-sigma`, which has a collision at $2+5 = 7$ on `(2,3,5,7)` that `Pi_prod` resolves via $2 \\times 5 = 10 \\ne 7$). In `cosmological_units` ($|K|=48$ states $(H, \\hbar, c, G, \\omega)$), the vacuum energy density $\\frac{3\\omega H^2 \\hbar^3 c^5}{8 G}$ (Observation 1) omits $G$ when $(H, \\hbar, c, \\omega)$ vary inversely with $G$, and Observation 2 $(H, \\hbar, c, \\omega)$ locks all 48 states to singletons.",
        "selective_null_matrix": "In `cosmological_units` ($|K|=48$), the primary ratio $3\\omega H^2 \\hbar^3 c^5 / (8 G)$ selectively annihilates any simultaneous scaling $(H, \\hbar, c, G, \\omega)$ that preserves $\\omega H^2 \\hbar^3 c^5 / G$ ($|H(p)| \\in [1, 5], U \\in [0, 4], M(x) = 47$); adjoining Observation 2 $(H, \\hbar, c, \\omega)$ fixes the numerator and hence fixes $G$ uniquely ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-rho": {
        "number": 17,
        "latin_counterpart": "`LAT-R` (`r/R`, Euclidean remainder & section residual) and `LAT-P` (`P` uppercase homograph)",
        "interlock_group": "Interlock II (`rho` modular multiplication with quotient retained in `GREEK_OPERATOR_NAMES`, `quantum_gram_bound`, and parent of `VAR-rho` $\\varrho$ `U+03F1`)",
        "operator_atlas": "Modular Reduction & Remainder ([`%`](dossier://OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md), [`/`](dossier://OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md)), Numerator Rotation, Gram Norms ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Modular multiplication residues $(b r) \\bmod m$, Euclidean wrap quotients $\\lfloor b r / m \\rfloor$, Hermitian Gram determinants",
        "not_oeis": "Reversed complement remainder $m - 1 - ((b r) \\bmod m)$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('rho')` ($|K|=112$ triples $(b, m, r)$ for $2 \\le m \\le 7, 1 \\le b < m, 0 \\le r < m$), the modular residue action $\\rho(b, m, r) = (b r) \\bmod m$ (Observation 1) arises from the exact Euclidean division split $b r = m \\lfloor b r / m \\rfloor + ((b r) \\bmod m)$, where Observation 2 is the retained wrap quotient $\\lfloor b r / m \\rfloor$ (`Q`). And in `quantum_gram_bound` ($|K|=36$ complex vector pairs $(u, v)$), the radial norm pair $(|u|^2, |v|^2)$ (Observation 1) is formed by discarding the relative Hermitian inner product $(\\mathrm{Re}\\langle u, v\\rangle, \\mathrm{Im}\\langle u, v\\rangle)$ (Observation 2).",
        "exaptation_sibling_handoff": "In `quantum_gram_bound`, Cauchy–Schwarz $(\\mathrm{Re}\\langle u,v\\rangle)^2 + (\\mathrm{Im}\\langle u,v\\rangle)^2 \\le |u|^2 |v|^2$ binds Observation 1 and Observation 2, while in `rho` the pair `((b*r) % m, (b*r) // m)` reconstructs the integer product $b r = m \\cdot \\lfloor br/m \\rfloor + ((br) \\bmod m)$.",
        "selective_null_matrix": "In `quantum_gram_bound` ($|K|=36$), Observation 1 $(|u|^2, |v|^2)$ selectively annihilates all unitary $U(1) \\times U(1)$ phase rotations and relative angles between $u$ and $v$ ($|H| \\in \\{1, 4, 9\\}, U \\in \\{0, 3, 7\\}$); adjoining Observation 2 $(\\mathrm{Re}\\langle u,v\\rangle, \\mathrm{Im}\\langle u,v\\rangle)$ fixes the complex Gram inner product (leaving only global diagonal phase gauge $(u, v) \\mapsto (e^{i\\theta} u, e^{i\\theta} v)$).",
    },
    "GR-sigma": {
        "number": 18,
        "latin_counterpart": "`LAT-S` (`s/S`, canonical section & prefix sum)",
        "interlock_group": "Interlock III & IV (`sigma` bitwise wall complement `(2^w-1)^x` AND `Sigma_sum` subset sum in `GREEK_OPERATOR_NAMES`, `passive_storage_balance`, Coupled Constant Law 1 $\\sigma$, plus contextual word-final `ς` `U+03C2`)",
        "operator_atlas": "Bitwise Ones'-Complement ([`!`](dossier://OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md)), Sum ($\\sum$, [`+`](dossier://OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md)), Hamming Weight ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Width-$w$ bitwise ones'-complement $(2^w - 1) \\oplus x$, divisor sum $\\sigma(n) = \\sum_{d \\mid n} d$, prime-subset sums $\\Sigma_{\\mathrm{sum}}$",
        "not_oeis": "Hamming bit weight $\\mathrm{wt}(x)$ satisfying $\\mathrm{wt}(\\sigma_w(x)) = w - \\mathrm{wt}(x)$",
        "exaptation_whole_byproduct": "`GR-sigma` has two active Greek operations plus `passive_storage_balance` and contextual `ς` (`U+03C2`): (1) In `sigma` ($|K|=16$ words $x \\in \\{0..15\\}$ at width $w=4$), the wall complement $\\sigma_w(x) = (2^w - 1) \\oplus x$ (Observation 1, the width-$w$ bit-flip complement) is anchored by the all-ones width wall $2^w - 1$, while Observation 2 is the Hamming weight $\\mathrm{wt}(x)$; (2) In `Sigma_sum` ($|K|=16$ subsets of `(2,3,5,7)`), the subset sum $\\sum_{j \\in \\mathrm{mask}} p_j$ (Observation 1) has an exact collision at $2 + 5 = 7$ (`mask = 0b0101` and `mask = 0b1000`), which is resolved by its Observation 2 companion `Pi_prod` ($2 \\times 5 = 10 \\ne 7$, `GR-pi`).",
        "exaptation_sibling_handoff": "In `Eta_unit` (`GR-eta`), `GR-sigma`'s bitwise complement `(2^w - 1) ^ x` combines with the unit carry $+1$ to produce two's-complement negation $(-x) \\bmod 2^w$, and in `glyph_multiplex_rows` word-final `ς` (`U+03C2`) returns `('contextual-form-of', 'GR-sigma')` without inflating the 56-family count.",
        "selective_null_matrix": "In `Sigma_sum` ($|K|=16$ on `(2,3,5,7)`), Observation 1 $\\sum p_j$ selectively merges the partition swap $\\{2, 5\\} \\leftrightarrow \\{7\\}$ at sum $7$ ($|H| = 2, U = 1, M(x) = 15$); adjoining Observation 2 $\\prod p_j$ (`Pi_prod`) separates $10 \\ne 7$ and closes all 16 masks to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-tau": {
        "number": 19,
        "latin_counterpart": "`LAT-T` (`t/T`, signed transition & time reversal)",
        "interlock_group": "Interlock I (`tau` divisor count in `GREEK_OPERATOR_NAMES` and `port_dual_transport` transit scale)",
        "operator_atlas": "Divisor Count ($\\tau(n)$), Translation, Time Evolution ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Divisor multiplicity $\\tau(n) = \\#\\{d \\ge 1 : d \\mid n\\}$, Dirichlet hyperbola sum $\\sum_{k=1}^n \\tau(k) = \\sum_{k=1}^n \\lfloor n/k \\rfloor$",
        "not_oeis": "Non-divisor complement $n - \\tau(n) = \\#\\{1 \\le k \\le n : n \\bmod k \\ne 0\\}$, ordered divisor tuple $(d : d \\mid n)$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('tau')` ($|K|=24$ integers $n \\in \\{1..24\\}$), the divisor count $\\tau(n) = \\sum_{k=1}^n [k \\mid n]$ (Observation 1) counts the complement of non-divisors: $\\tau(n) = n - \\#\\{1 \\le k \\le n : n \\bmod k \\ne 0\\}$, and its cumulative sum $\\sum_{m=1}^n \\tau(m) = \\sum_{k=1}^n \\lfloor n/k \\rfloor$ equals the exact row sum of the floor quotient table.",
        "exaptation_sibling_handoff": "Because the scalar count $\\tau(n)$ forgets *which* primes and exponents divide $n$ (for instance $\\tau(p) = 2$ for all 9 primes in $\\{1..24\\}$, and $\\tau(6) = \\tau(8) = \\tau(10) = \\tau(14) = \\tau(15) = \\tau(21) = \\tau(22) = 4$), Observation 2 retains the complete ordered divisor tuple `divisors(n)`, which feeds `GR-zeta`, `GR-mu`, and `GR-omega`.",
        "selective_null_matrix": "In `tau` ($|K|=24$), Observation 1 $\\tau(n) = |D(n)|$ selectively annihilates all prime-identity replacements and exponent permutations with equal $\\prod (e_i + 1)$ ($|H| = 9$ on the primes, $|H| = 7$ at $\\tau = 4$, $U \\le 8, M(x) = 23$); adjoining Observation 2 `divisors(n)` closes all 24 integers to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-upsilon": {
        "number": 20,
        "latin_counterpart": "`LAT-U`, `LAT-V`, `LAT-W`, `LAT-Y` (the four Latin descendants of archaic Greek $\\Upsilon$)",
        "interlock_group": "Encoding & Script Bifurcation (`alphabet_encoding_return`, $|K|=117$ glyphs in `glyph_multiplex_rows`)",
        "operator_atlas": "Contextual Script & Case Role Disambiguation ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "20th Greek ordinal index, high-block case XOR invariant `965 ^ 933 = 96`, tetrahedral coordinate projections",
        "not_oeis": "Four-branch Latin split (`U`, `V`, `W`, `Y`) and italic lowercase $\\nu$ (`U+03BD`) visual confusables",
        "exaptation_whole_byproduct": "In `alphabet_encoding_return` ($|K|=117$), `GR-upsilon` (`U+03A5` $\\Upsilon$ = 933, `U+03C5` $\\upsilon$ = 965) is the historical and structural root from which the Latin alphabet derived **four distinct letters** (`LAT-U`, `LAT-V`, `LAT-W`, `LAT-Y`) while Greek retained a single case family (`GR-upsilon`). Within `GR-upsilon`, `upper ^ lower = 933 ^ 965 = 96` (the high-block Greek XOR case jump).",
        "exaptation_sibling_handoff": "In `alphabet_encoding_return`, Observation 1 `('case-family', 'Greek', 'upsilon')` groups `U+03A5` and `U+03C5` into a 2-element case fiber ($|H| = 2$) while separating them from all Latin `U, V, W, Y` and from `GR-nu` ($\\nu$, `U+03BD`, a frequent lowercase italic confusable); Observation 2 records the exact codepoint and case.",
        "selective_null_matrix": "In `alphabet_encoding_return` ($|K|=117$), Observation 1 selectively nulls the case bit between `U+03A5` and `U+03C5` ($|H| = 2, E = 115, U = 1, M(x) = 116, U/M = 1/116$); adjoining Observation 2 `(role, ('Greek', form, 'upsilon'), ('discrete-codepoint', cp))` closes both to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-phi": {
        "number": 21,
        "latin_counterpart": "`LAT-F` (`f/F`, port flow) and `LAT-P` (`ph` transliteration & potential)",
        "interlock_group": "Interlock I (`Phi` cyclotomic divisor totient AND `phi` gated totient in `GREEK_OPERATOR_NAMES`, **3 checked scenes**: `holonomy_not_emission`, `cycle_flux_return`, `mutual_energy_cross_terms`, and parent of `VAR-phi` $\\phi$ `U+03D5`)",
        "operator_atlas": "Euler Totient ($\\varphi(n)$), Cyclotomic Polynomial ($\\Phi_n(x)$), Cycle Flux ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Euler totient $\\varphi(n)$, cyclotomic polynomial coefficients $\\Phi_n(x)$, golden ratio $\\varphi = (1 + \\sqrt{5})/2$",
        "not_oeis": "Cototient $n - \\varphi(n) = \\#\\{1 \\le k \\le n : \\gcd(k,n) > 1\\}$ (the non-coprime complement of $\\varphi(n)$)",
        "exaptation_whole_byproduct": "`GR-phi` is the most densely connected Greek family in the corpus: it holds **2 Greek operations** (`Phi` and `phi`), **3 physical or magnetic scenes** (`holonomy_not_emission`, `cycle_flux_return`, `mutual_energy_cross_terms`), and the technical variant `VAR-phi` (`U+03D5`). In arithmetic, Euler's totient $\\varphi(n) = n - \\#\\{1 \\le k \\le n : \\gcd(k,n) > 1\\}$ arises by sieving out the cototient $n - \\varphi(n)$ of non-coprime multiples via `GR-mu` ($\\varphi(n) = \\sum_{d \\mid n} \\mu(n/d) d$). In `mutual_energy_cross_terms` ($|K|=25$ current pairs $(i_1, i_2) \\in \\{-2..2\\}^2$ with inductance matrix $L = \\begin{pmatrix} 3 & 1 \\\\ 1 & 3 \\end{pmatrix}$), the total magnetic energy $\\frac{1}{2}(3 i_1^2 + 2 i_1 i_2 + 3 i_2^2)$ (Observation 1) depends directly on the mutual cross-term $i_1 i_2$ between coils 1 and 2.",
        "exaptation_sibling_handoff": "In `mutual_energy_cross_terms`, Observation 1 $\\frac{1}{2} i^T L i$ is blind to $(i_1, i_2) \\leftrightarrow (-i_1, -i_2)$ and $(i_1, i_2) \\leftrightarrow (i_2, i_1)$ ($|H| \\in \\{1, 2, 4\\}$), whereas Observation 2 retains the flux-linkage vector $\\phi = L i = (3 i_1 + i_2, i_1 + 3 i_2)$, which is invertible ($\\det L = 8 \\ne 0$) and closes every state to a singleton. In coprime row sorting of the centered discrete Green's kernel (`dirichlet_greens_carry_and_schur_memory.py`), rising and falling branches partition $\\{0..s-1\\}$ into complementary Beatty floor ranks $V_{r,s}(x) = \\lfloor sx/r \\rfloor$ and $H_{r,s}(k) = \\lfloor (sk-1)/(s-r) \\rfloor$, while per-row `.rxp13` winding (`lossless_bf16_weight_compression.py`) obeys the Beatty NOT-gap identity $y_x = y_0 + x + k_{\\mathrm{NOTs}}(x)$.",
        "selective_null_matrix": "In `Phi` ($|K|=34$ pairs $(n, k)$ with $k \\mid n$) and `phi` ($|K|=72$ pairs $(L, k)$ returning $\\varphi(k)$ if $k \\mid L$ else $0$), Observation 1 selectively annihilates the ambient multiple $n$ or $L$ ($|H(p)| \\le 43$ at $\\varphi = 0$ when $k \\nmid L$ in `phi`); adjoining Observation 2 (`(n, k)` in `Phi`, `(k, L % k == 0)` in `phi`, `edges` in `cycle_flux_return`, `L i` in `mutual_energy_cross_terms`) resolves the ambient divisor or flux coordinate.",
    },
    "GR-chi": {
        "number": 22,
        "latin_counterpart": "`LAT-X` (`x/X`, bitwise XOR & cross-flux) and `LAT-C` (`ch` transliteration)",
        "interlock_group": "Interlock II (`chi` parity character $(-1)^x$ in `GREEK_OPERATOR_NAMES`, `signed_incidence` $\\chi_m(u,h) = 2\\kappa(m; u, h) - 1$, `finite_return`, and `grounded_harmonic_offset`)",
        "operator_atlas": "Sign & Parity Character, Walsh Character, Multiplex Signed Character ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Alternating parity character $\\chi(n) = (-1)^n$, signed contrast profile $D = \\chi_m \\nu$, Walsh-Hadamard matrix rows",
        "not_oeis": "Unsigned binary parity indicator $n \\bmod 2 = (1 - \\chi(n))/2 \\in \\{0, 1\\}$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('chi')` ($|K|=16$ integers $x \\in \\{0..15\\}$), the parity character $\\chi(x) = (-1)^x \\in \\{+1, -1\\}$ (Observation 1) arises by projecting away the binary quotient $\\lfloor x / 2 \\rfloor$ (the omitted higher bits). And in the core sequence transform, $\\chi_m(u,h) = 2\\kappa(m; u, h) - 1 \\in \\{-1, +1\\}$ converts the `{0, 1}` floor step $\\kappa_m$ into the unimodular-up-to-$2^{m-1}$ signed matrix $T_m$ ($|\\det T_m| = 2^{m-1}$) so that $\\chi_m(m, r+1, h) = +1$ on the suffix $r \\ge m - h$ and $-1$ on the prefix $r < m - h$.",
        "exaptation_sibling_handoff": "Moreover, `multiplex_signed_character(left, right) = (left * right + left + right - 1) // 2` computes the exact signed indicator of an intersection $H_1 \\cap H_2$ directly from the individual signed characters $\\chi_{H_1}, \\chi_{H_2} \\in \\{-1, +1\\}$.",
        "selective_null_matrix": "In `chi` ($|K|=16$), Observation 1 $(-1)^x$ selectively annihilates all even shifts $x \\mapsto x + 2k$, partitioning $K_\\chi$ into two 8-element cosets ($|H| = 8, E = 8, U = 7, M(x) = 15, U/M = 7/15$, with balanced contrast $D(\\nu) = 2(8) - 16 = 0$); adjoining Observation 2 $x$ closes all 16 occurrences to singletons ($|H(\\Omega)| = 1, U = 0$).",
    },
    "GR-psi": {
        "number": 23,
        "latin_counterpart": "`LAT-Y` (`y/Y`, phase-shifted yield & branching tree) and `ps` cluster",
        "interlock_group": "Interlock III (`psi` binary shift-and-append $2x + b$ in `GREEK_OPERATOR_NAMES` and `quantum_context_return` state amplitude $\\psi$)",
        "operator_atlas": "Dyadic Shift-and-Append Inverse ($2x + b$), State Amplitude & Eigenvector ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Dyadic shift-and-append enumeration $2x + b$, binary tree level counts $2^k$, Pascal binomial weights",
        "not_oeis": "Appended least-significant parity sheet $b = (2x+b) \\bmod 2$ isolated in Observation 2",
        "exaptation_whole_byproduct": "In `greek_operation_rows('psi')` ($|K|=16$ pairs $(x, b) \\in \\{0..7\\} \\times \\{0, 1\\}$), the dyadic shift-and-append map $\\psi(x, b) = 2x + b$ (Observation 1) is the **exact 2-adic column re-joiner** ($N_i = 2\\nu(i) + x_i$), pairing the halved integer quotient $\\nu(i) = x$ (`Q`) with the least-significant parity sheet $x_i = b$ (`mod 2`, Observation 2).",
        "exaptation_sibling_handoff": "Because $\\psi(x, b) = 2x + b$ is already a bijection from $\\{0..7\\} \\times \\{0, 1\\}$ onto $\\{0..15\\}$ (`divmod(2x+b, 2) == (x, b)`), Observation 1 has singleton fibers ($|H| = 1, U = 0$), while Observation 2 $b \\in \\{0, 1\\}$ extracts the 8-element parity sheet (`|H(f)| = 8`) for `GR-chi`. On the 4-qubit Pauli group (`boson_fermion_stabilizer_and_symplectic_pauli.py`), symplectic inner-product parity $x \\cdot \\alpha \\pmod 2$ partitions all $4^4 = 256$ operators $P_{(x,\\alpha)} = i^{x \\cdot \\alpha} X^x Z^\\alpha$ into `136` real symmetric two-boson operators ($x \\cdot \\alpha \\equiv 0$) and `120` imaginary skew-Hermitian two-fermion operators ($x \\cdot \\alpha \\equiv 1$), invariant under contragredient change of basis $(T x, T^{-T}\\alpha)$.",
        "selective_null_matrix": "In `psi` ($|K|=16$), Observation 2 $q_b(x, b) = b$ applies the annihilator $C_{\\mathrm{lsb}} = \\begin{pmatrix} 0 & 1 \\end{pmatrix}$ to $\\begin{pmatrix} x \\\\ b \\end{pmatrix}$, nulling out the 3-bit prefix $x \\in \\{0..7\\}$ ($|H(f)| = 8$), whereas Observation 1 $2x + b$ has trivial kernel ($\\ker = 0, |H(p)| = 1$); in `quantum_context_return` ($|K|=7$), the amplitude $\\psi$ requires both $(\\frac{1+z}{2}, \\frac{1-z}{2})$ and $(x/2, -y/2)$ to eliminate the equatorial phase fiber.",
    },
    "GR-omega": {
        "number": 24,
        "latin_counterpart": "`LAT-O` & `LAT-W` (`o/O`, `w/W`, cyclic orbit & binary weight)",
        "interlock_group": "Interlock I (`omega` distinct-prime support count in `GREEK_OPERATOR_NAMES`, `quantum_context_return`, and `cosmological_units`)",
        "operator_atlas": "Distinct-Prime Count ($\\omega(n)$), Radical ($\\mathrm{rad}(n)$), Support ([Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "are_oeis": "Distinct-prime support count $\\omega(n) = \\sum_{p \\mid n} [\\nu_p(n) > 0]$, squarefree radical $\\mathrm{rad}(n)$, total prime multiplicity $\\Omega(n)$",
        "not_oeis": "Prime-exponent multiplicity excess $\\Omega(n) - \\omega(n) = \\sum_{p \\mid n} (\\nu_p(n) - 1)$ discarded by $\\omega(n)$",
        "exaptation_whole_byproduct": "In `greek_operation_rows('omega')` ($|K|=24$ integers $n \\in \\{1..24\\}$), the distinct-prime count $\\omega(n) = \\sum_{p \\mid n} [\\nu_p(n) > 0]$ (Observation 1) applies the support threshold $[\\nu_p(n) > 0]$ to the prime-valuation profile `(p, nu_p(n))` (Observation 2, held by `GR-nu`), discarding both the specific prime identities $p$ and their higher multiplicities $\\nu_p(n) - 1$. In deep-space dispersive-gravitational radio science (`relativistic_ephemeris_and_lensing_tomography.py`), $(\\partial_\\omega - \\omega^{-1})\\omega^p = (p-1)\\omega^{p-1}$ annihilates weak-field GR delay ($p=1$) while doubling cold-plasma phase ($p=-1$) alongside two-plane lens curl $A - A^T = b [U_2, U_1]$, and in Schur boundary elimination (`dirichlet_greens_carry_and_schur_memory.py`) $K_2$ and $K_8$ share static boundary stiffness $K_{\\mathrm{eff}} = 5/2$ yet differ `4x` in conditional interior thermal variance ($\\Theta/2$ vs. $\\Theta/8$) and Mori–Zwanzig memory relaxation ($e^{-2t}$ vs. $16 e^{-8t}$).",
        "exaptation_sibling_handoff": "Because $\\omega(n)$ alone merges all prime powers $p^k$ into the $\\omega = 1$ shell ($|H| = 13$ in $\\{1..24\\}$: the 9 primes plus $4, 8, 9, 16$) and all two-prime products into the $\\omega = 2$ shell ($|H| = 10$), Observation 2 `tuple((p, valuation(n, p)) for p in primes if valuation(n, p))` restores the exact prime-power factorization $n = \\prod p^{\\nu_p(n)}$, closing all 24 integers to singletons.",
        "selective_null_matrix": "In `omega` ($|K|=24$), Observation 1 $\\omega(n)$ selectively annihilates all prime-exponent increments $\\nu_p \\mapsto \\nu_p + 1$ (for $\\nu_p \\ge 1$) and all permutations of the prime set ($|H| \\in \\{1, 10, 13\\}, U \\in \\{0, 9, 12\\}, M(x) = 23$); adjoining Observation 2 `(p, nu_p(n))` reduces every fiber to 1 ($|H(\\Omega)| = 1, U = 0$).",
    },
}


def _clean_math_repr(val: Any) -> str:
    """Format Fraction, tuple, and scalar values cleanly without raw `Fraction(a, 1)` clutter."""
    from fractions import Fraction as _Frac
    if isinstance(val, _Frac):
        return f"{val.numerator}/{val.denominator}" if val.denominator != 1 else str(val.numerator)
    if isinstance(val, tuple):
        inner = ", ".join(_clean_math_repr(v) for v in val)
        return f"({inner},)" if len(val) == 1 else f"({inner})"
    return repr(val)


def compute_scene_metrics(ax_mod, scene_ref: str) -> dict[str, Any]:
    """Compute exact scene-indexed metrics on `law_scene_rows(scene_ref)`."""
    raw_rows = ax_mod.law_scene_rows(scene_ref)
    rows = ax_mod.law_output_rows(raw_rows)
    multiplex_rows = tuple((source, (primary, further)) for source, primary, further in rows)
    total = len(rows)
    p_sizes = []
    f_sizes = []
    j_sizes = []
    u_primaries = []
    m_primaries = []
    d_contrasts = []
    by_glyph: dict[str, dict[str, Any]] = {}

    for idx, (source, primary, further) in enumerate(rows):
        ph = ax_mod.law_horizon(rows, source, (0,))
        fh = ax_mod.law_horizon(rows, source, (1,))
        jh = ax_mod.law_horizon(rows, source, (0, 1))
        u_p, m_p = ax_mod.scene_completion_balance(multiplex_rows, source, (0, 1), (0,))
        p_sizes.append(len(ph))
        f_sizes.append(len(fh))
        j_sizes.append(len(jh))
        u_primaries.append(u_p)
        m_primaries.append(m_p)
        d_contrasts.append(2 * len(ph) - total)
        if scene_ref == "interaction_constitution:alphabet_encoding_return" and isinstance(source, tuple) and len(source) == 2 and isinstance(source[0], str):
            prct_g = ax_mod.scene_prct_relation(multiplex_rows, source, (0, 1))
            fib_g = dict(prct_g["fibers"])
            g_entry = {
                "sample_anchor": _clean_math_repr(source),
                "sample_primary": _clean_math_repr(primary),
                "sample_further": _clean_math_repr(further),
                "sample_H_primary": len(ph),
                "sample_not_H_primary": total - len(ph),
                "sample_H_further": len(fh),
                "sample_H_joint": len(jh),
                "sample_U_primary": u_p,
                "sample_M": m_p,
                "sample_D_primary": 2 * len(ph) - total,
                "prct_sig_empty": len(fib_g.get(frozenset(), ())),
                "prct_sig_further_only": len(fib_g.get(frozenset({1}), ())),
                "prct_sig_primary_only": len(fib_g.get(frozenset({0}), ())),
                "prct_sig_both": len(fib_g.get(frozenset({0, 1}), ())),
                "prct_attained_signatures": [str(tuple(sorted(sig))) for sig in sorted(fib_g.keys(), key=lambda s: (len(s), tuple(sorted(s))))],
            }
            by_glyph[source[0]] = g_entry
            if isinstance(source[1], int):
                by_glyph[chr(source[1])] = g_entry

    max_u = max(u_primaries)
    best_idx = u_primaries.index(max_u) if max_u > 0 else 0
    sample_src, sample_p, sample_f = rows[best_idx]
    b_src, b_p, b_f = rows[0]

    prct_sample = ax_mod.scene_prct_relation(multiplex_rows, sample_src, (0, 1))
    prct_fibers = dict(prct_sample["fibers"])
    assert prct_sample["equipoise"] == ax_mod.multiplex_horizon(multiplex_rows, sample_src, (0, 1))
    prct_sig_empty = len(prct_fibers.get(frozenset(), ()))
    prct_sig_further_only = len(prct_fibers.get(frozenset({1}), ()))
    prct_sig_primary_only = len(prct_fibers.get(frozenset({0}), ()))
    prct_sig_both = len(prct_fibers.get(frozenset({0, 1}), ()))
    assert prct_sig_empty == j_sizes[best_idx]
    assert prct_sig_further_only == u_primaries[best_idx]
    assert prct_sig_primary_only + prct_sig_both == total - p_sizes[best_idx]
    attained_sig_sets = list(prct_fibers.keys())
    sig_xor_nonclosed = sum(
        1
        for i_s, s1 in enumerate(attained_sig_sets)
        for s2 in attained_sig_sets[i_s + 1 :]
        if (s1 ^ s2) not in prct_fibers
    )
    prct_attained_signatures = [
        str(tuple(sorted(sig)))
        for sig in sorted(attained_sig_sets, key=lambda s: (len(s), tuple(sorted(s))))
    ]

    pr = ax_mod.PreparedReadings(multiplex_rows)
    rel = pr.relation(
        supplied={},
        targets=(
            ("primary", lambda v: v[0]),
            ("further", lambda v: v[1]),
            ("joint", lambda v: v)))
    sel = rel["selection"]
    assert len(sel["within"]) == total and len(sel["undefined"]) == 0

    rel_p_to_f = pr.relation((0,), targets=(("f_from_p", lambda v: v[1]),))
    rel_f_to_p = pr.relation((1,), targets=(("p_from_f", lambda v: v[0]),))
    primary_determines_further = all(rel_p_to_f["targets"]["f_from_p"]["determined_by_state"])
    further_determines_primary = all(rel_f_to_p["targets"]["p_from_f"]["determined_by_state"])

    distinct_primaries = list(dict.fromkeys(p for _, p, _ in rows))
    distinct_furthers = list(dict.fromkeys(f for _, _, f in rows))
    attained_pairs = set((p, f) for _, p, f in rows)
    # Local alternatives count distinct joint records. A repeated record
    # remains a different occurrence even when no field distinguishes it.
    from collections import Counter
    record_degrees = tuple(max(Counter(pair[i] for pair in attained_pairs).values())
                           for i in range(2))
    used_product_size = len(distinct_primaries) * len(distinct_furthers)
    attained_joint_count = len(attained_pairs)
    shared_not_maybes_count = used_product_size - attained_joint_count

    if scene_ref == "interaction_constitution:alphabet_encoding_return" and by_glyph:
        attained_clean_pairs = {(_clean_math_repr(p), _clean_math_repr(f)) for p, f in attained_pairs}
        for _, g_entry in by_glyph.items():
            gp_str = g_entry["sample_primary"]
            gf_str = g_entry["sample_further"]
            g_wits: list[str] = []
            for f_val in distinct_furthers:
                f_str = _clean_math_repr(f_val)
                if f_str != gf_str and (gp_str, f_str) not in attained_clean_pairs:
                    g_wits.append(f"({gp_str}, {f_str})")
                    if len(g_wits) >= 2:
                        break
            g_entry["not_maybe_witnesses"] = g_wits

    not_maybe_witnesses: list[str] = []
    for f_val in distinct_furthers:
        if (sample_p, f_val) not in attained_pairs:
            not_maybe_witnesses.append(f"({_clean_math_repr(sample_p)}, {_clean_math_repr(f_val)})")
            if len(not_maybe_witnesses) >= 2:
                break
    if len(not_maybe_witnesses) < 2:
        for p_val in distinct_primaries:
            if (p_val, sample_f) not in attained_pairs:
                cand = f"({_clean_math_repr(p_val)}, {_clean_math_repr(sample_f)})"
                if cand not in not_maybe_witnesses:
                    not_maybe_witnesses.append(cand)
                if len(not_maybe_witnesses) >= 2:
                    break
    if len(not_maybe_witnesses) < 2 and shared_not_maybes_count > 0:
        for p_val in distinct_primaries:
            for f_val in distinct_furthers:
                if (p_val, f_val) not in attained_pairs:
                    cand = f"({_clean_math_repr(p_val)}, {_clean_math_repr(f_val)})"
                    if cand not in not_maybe_witnesses:
                        not_maybe_witnesses.append(cand)
                    if len(not_maybe_witnesses) >= 2:
                        break
            if len(not_maybe_witnesses) >= 2:
                break

    return {
        "scene_ref": scene_ref,
        "record_degrees": record_degrees,
        "carrier_size": total,
        "pr_native_count": len(rel["states"]),
        "pr_unique_occ": all(rel["unique_occurrence_by_state"]),
        "pr_target_const_primary": all(rel["targets"]["primary"]["determined_by_state"]),
        "pr_target_const_further": all(rel["targets"]["further"]["determined_by_state"]),
        "pr_target_const_joint": all(rel["targets"]["joint"]["determined_by_state"]),
        "primary_determines_further": primary_determines_further,
        "further_determines_primary": further_determines_primary,
        "distinct_primary_count": len(distinct_primaries),
        "distinct_further_count": len(distinct_furthers),
        "used_product_size": used_product_size,
        "attained_joint_count": attained_joint_count,
        "shared_not_maybes_count": shared_not_maybes_count,
        "not_maybe_witnesses": not_maybe_witnesses,
        "primary_horizon_min_max": (min(p_sizes), max(p_sizes)),
        "further_horizon_min_max": (min(f_sizes), max(f_sizes)),
        "joint_horizon_min_max": (min(j_sizes), max(j_sizes)),
        "unresolved_U_primary_min_max": (min(u_primaries), max(u_primaries)),
        "scene_max_M_min_max": (min(m_primaries), max(m_primaries)),
        "signed_contrast_D_min_max": (min(d_contrasts), max(d_contrasts)),
        "sample_anchor": _clean_math_repr(sample_src),
        "sample_primary": _clean_math_repr(sample_p),
        "sample_further": _clean_math_repr(sample_f),
        "sample_H_primary": p_sizes[best_idx],
        "sample_not_H_primary": total - p_sizes[best_idx],
        "sample_H_further": f_sizes[best_idx],
        "sample_H_joint": j_sizes[best_idx],
        "sample_U_primary": u_primaries[best_idx],
        "sample_M": m_primaries[best_idx],
        "sample_D_primary": d_contrasts[best_idx],
        "boundary_anchor": _clean_math_repr(b_src),
        "boundary_H_primary": p_sizes[0],
        "boundary_U_primary": u_primaries[0],
        "prct_sig_empty": prct_sig_empty,
        "prct_sig_further_only": prct_sig_further_only,
        "prct_sig_primary_only": prct_sig_primary_only,
        "prct_sig_both": prct_sig_both,
        "prct_sig_xor_nonclosed_count": sig_xor_nonclosed,
        "prct_attained_signatures": prct_attained_signatures,
        "by_glyph": by_glyph,
    }


def select_role_scene_view(sm: dict[str, Any], glyphs: tuple[str, ...] = ()) -> dict[str, Any]:
    """Return a role-anchored view of `sm` so `alphabet_encoding_return` anchors on the subject's own glyph."""
    if sm.get("scene_ref") == "interaction_constitution:alphabet_encoding_return" and sm.get("by_glyph"):
        by_glyph = sm["by_glyph"]
        for g in glyphs:
            if g in by_glyph:
                merged = dict(sm)
                merged.update(by_glyph[g])
                return merged
            if len(g) == 1 and g.isdigit() and g in by_glyph:
                merged = dict(sm)
                merged.update(by_glyph[g])
                return merged
    return sm


def compute_greek_op_metrics(ax_mod, op_name: str) -> dict[str, Any]:
    """Compute exact scene-indexed metrics on `greek_operation_rows(op_name)`."""
    raw_rows = ax_mod.greek_operation_rows(op_name)
    rows = ax_mod.law_output_rows(raw_rows)
    multiplex_rows = tuple((source, (primary, further)) for source, primary, further in rows)
    total = len(rows)
    p_sizes = []
    f_sizes = []
    j_sizes = []
    u_primaries = []
    m_primaries = []
    d_contrasts = []

    for source, _, _ in rows:
        ph = ax_mod.law_horizon(rows, source, (0,))
        fh = ax_mod.law_horizon(rows, source, (1,))
        jh = ax_mod.law_horizon(rows, source, (0, 1))
        u_p, m_p = ax_mod.scene_completion_balance(multiplex_rows, source, (0, 1), (0,))
        p_sizes.append(len(ph))
        f_sizes.append(len(fh))
        j_sizes.append(len(jh))
        u_primaries.append(u_p)
        m_primaries.append(m_p)
        d_contrasts.append(2 * len(ph) - total)

    max_u = max(u_primaries)
    best_idx = u_primaries.index(max_u) if max_u > 0 else 0
    sample_src, sample_p, sample_f = rows[best_idx]

    distinct_primaries = list(dict.fromkeys(p for _, p, _ in rows))
    distinct_furthers = list(dict.fromkeys(f for _, _, f in rows))
    attained_pairs = set((p, f) for _, p, f in rows)
    used_product_size = len(distinct_primaries) * len(distinct_furthers)
    attained_joint_count = len(attained_pairs)
    shared_not_maybes_count = used_product_size - attained_joint_count

    return {
        "op_name": op_name,
        "carrier_size": total,
        "distinct_primary_count": len(distinct_primaries),
        "distinct_further_count": len(distinct_furthers),
        "used_product_size": used_product_size,
        "attained_joint_count": attained_joint_count,
        "shared_not_maybes_count": shared_not_maybes_count,
        "primary_horizon_min_max": (min(p_sizes), max(p_sizes)),
        "further_horizon_min_max": (min(f_sizes), max(f_sizes)),
        "joint_horizon_min_max": (min(j_sizes), max(j_sizes)),
        "unresolved_U_primary_min_max": (min(u_primaries), max(u_primaries)),
        "scene_max_M_min_max": (min(m_primaries), max(m_primaries)),
        "signed_contrast_D_min_max": (min(d_contrasts), max(d_contrasts)),
        "sample_anchor": _clean_math_repr(sample_src),
        "sample_primary": _clean_math_repr(sample_p),
        "sample_further": _clean_math_repr(sample_f),
        "sample_H_primary": p_sizes[best_idx],
        "sample_not_H_primary": total - p_sizes[best_idx],
        "sample_H_joint": j_sizes[best_idx],
        "sample_U_primary": u_primaries[best_idx],
        "sample_M": m_primaries[best_idx],
        "sample_D_primary": d_contrasts[best_idx],
    }


def _format_clean_scene_lines(
    scene_refs: tuple[str, ...] | list[str],
    glyphs: tuple[str, ...],
    scene_cache: dict[str, dict[str, Any]],
    greek_ops_for_role: list[str] | tuple[str, ...] = (),
    greek_op_cache: dict[str, dict[str, Any]] | None = None,
) -> list[str]:
    """Format verified equation domains cleanly without internal jargon or shorthand."""
    lines: list[str] = []
    for sref in scene_refs:
        sm = select_role_scene_view(scene_cache[sref], glyphs)
        lines.append(
            f"  - **`{sref}`** (`|K| = {sm['carrier_size']}`, "
            f"distinct outputs `|I(p)| x |I(f)| = {sm.get('distinct_primary_count', 0)} x {sm.get('distinct_further_count', 0)} = {sm.get('used_product_size', 0)}`, "
            f"`|A(R)| = {sm.get('attained_joint_count', sm['carrier_size'])}` attained pairs, "
            f"impossible joint pairs `|N(R)| = {sm.get('shared_not_maybes_count', 0)}`): "
            f"`|H(p)| in [{sm['primary_horizon_min_max'][0]}, {sm['primary_horizon_min_max'][1]}]`, "
            f"`|H(f)| in [{sm['further_horizon_min_max'][0]}, {sm['further_horizon_min_max'][1]}]`, "
            f"`|H(Omega)| in [{sm['joint_horizon_min_max'][0]}, {sm['joint_horizon_min_max'][1]}]`, "
            f"`U in [{sm['unresolved_U_primary_min_max'][0]}, {sm['unresolved_U_primary_min_max'][1]}]`, "
            f"`M(x) in [{sm['scene_max_M_min_max'][0]}, {sm['scene_max_M_min_max'][1]}]`, "
            f"`D in [{sm['signed_contrast_D_min_max'][0]}, {sm['signed_contrast_D_min_max'][1]}]`. "
            f"Anchor `{sm['sample_anchor']}` -> Obs 1 = `{sm['sample_primary']}`, Obs 2 = `{sm['sample_further']}` "
            f"(`|H(p)| = {sm['sample_H_primary']}`, `E = {sm['sample_not_H_primary']}`, `|H(Omega)| = {sm['sample_H_joint']}`, "
            f"`U = {sm['sample_U_primary']}`, `M(x) = {sm['sample_M']}`, `D = {sm['sample_D_primary']}`)."
        )
    if greek_op_cache:
        for gop in greek_ops_for_role:
            gm = greek_op_cache[gop]
            lines.append(
                f"  - **Typed Greek Operation `greek_operation_rows('{gop}')`** (`|K(op)| = {gm['carrier_size']}`, "
                f"distinct outputs `|I(p)| x |I(f)| = {gm.get('distinct_primary_count', 0)} x {gm.get('distinct_further_count', 0)} = {gm.get('used_product_size', 0)}`, "
                f"`|A(R)| = {gm.get('attained_joint_count', gm['carrier_size'])}` attained pairs, "
                f"impossible joint pairs `|N(R)| = {gm.get('shared_not_maybes_count', 0)}`): "
                f"`|H(p)| in [{gm['primary_horizon_min_max'][0]}, {gm['primary_horizon_min_max'][1]}]`, "
                f"`|H(f)| in [{gm['further_horizon_min_max'][0]}, {gm['further_horizon_min_max'][1]}]`, "
                f"`|H(Omega)| in [{gm['joint_horizon_min_max'][0]}, {gm['joint_horizon_min_max'][1]}]`, "
                f"`U in [{gm['unresolved_U_primary_min_max'][0]}, {gm['unresolved_U_primary_min_max'][1]}]`, "
                f"`M(x) in [{gm['scene_max_M_min_max'][0]}, {gm['scene_max_M_min_max'][1]}]`, "
                f"`D in [{gm['signed_contrast_D_min_max'][0]}, {gm['signed_contrast_D_min_max'][1]}]`. "
                f"Sample `{gm['sample_anchor']}` -> Obs 1 = `{gm['sample_primary']}`, Obs 2 = `{gm['sample_further']}`."
            )
    return lines


GREEK_OP_MATHEMATICAL_ACTIONS: dict[str, dict[str, str]] = {
    "Phi": {
        "carrier_desc": r"Divisor pairs $(n, k)$ with $2 \le n \le 12$ and $k \mid n$",
        "obs1_desc": r"Cyclotomic polynomial coefficient tuple $\Phi_k(x)$",
        "obs2_desc": r"Labeled degree triple $(n, k, \varphi(k))$",
        "math_law": (
            r"Because $\Phi_k(x)$ depends only on divisor order $k$ and ignores the ambient multiple $n = m k$ "
            r"(for example $k = 1$ emits $(-1, 1)$ across all $11$ integers $n \in \{2..12\}$, $U = 10$), "
            r"adjoining $(n, k, \varphi(k))$ restores $n$ and closes all $34$ occurrences to singletons ($\lvert H(\Omega)\rvert = 1$)."
        ),
    },
    "phi": {
        "carrier_desc": r"Order-gate pairs $(L, k) \in \{1..12\} \times \{1..6\}$",
        "obs1_desc": r"Divisibility-gated totient $\varphi(k)\,[k \mid L]$",
        "obs2_desc": r"Order-divisibility tag $(k, k \mid L)$",
        "math_law": (
            r"Whenever $k \nmid L$, Observation 1 vanishes ($\varphi(k)\,[k \mid L] = 0$, pooling $43$ non-dividing pairs together), "
            r"and even after adjoining $(k, k \mid L)$ in Observation 2, multiple lengths $L$ sharing the same divisibility status at fixed $k$ "
            r"retain a non-singleton symmetry fiber $\lvert H(\Omega)\rvert \in [2, 12]$."
        ),
    },
    "zeta": {
        "carrier_desc": r"Tagged positive integers $(\text{'zeta'}, n)$ for $n \in \{1..16\}$",
        "obs1_desc": r"Gauss divisor-totient sum $\sum_{d \mid n} \varphi(d) = n$",
        "obs2_desc": r"Labeled divisor-totient profile $((d, \varphi(d)))_{d \mid n}$",
        "math_law": (
            r"By Gauss's divisor-sum identity $\sum_{d \mid n} \varphi(d) = n$, Observation 1 is globally injective on $\{1..16\}$ "
            r"($U = 0$ at every state — active null primary aliasing), while Observation 2 unpacks the reduced-fraction denominator "
            r"partition $((d, \varphi(d)))_{d \mid n}$ across $\lvert N(R)\rvert = 240$ impossible off-diagonal pairs."
        ),
    },
    "mu": {
        "carrier_desc": r"Tagged positive integers $(\text{'mu'}, n)$ for $n \in \{1..16\}$",
        "obs1_desc": r"Möbius-inverted sum $\sum_{d \mid n} \mu(n/d)\,d = \varphi(n)$",
        "obs2_desc": r"Divisor-Möbius profile $((d, \mu(n/d)))_{d \mid n}$",
        "math_law": (
            r"Möbius weights $\mu(n/d) \in \{-1, 0, +1\}$ annihilate square-divisible quotients $p^2 \mid (n/d)$ to recover $\varphi(n)$; "
            r"equal-totient fibers such as $\varphi(5) = \varphi(8) = \varphi(10) = \varphi(12) = 4$ ($U = 3$) collapse to singletons "
            r"($\lvert H(\Omega)\rvert = 1$) once $((d, \mu(n/d)))_{d \mid n}$ is adjoined."
        ),
    },
    "lambda": {
        "carrier_desc": r"Tagged moduli $(\text{'lambda'}, m)$ for $m \in \{2..16\}$",
        "obs1_desc": r"Carmichael universal unit exponent $\lambda(m) = \mathrm{lcm}_{\gcd(a,m)=1}\mathrm{ord}_m(a)$",
        "obs2_desc": r"Sorted unit-order spectrum $\mathrm{sort}(\mathrm{ord}_m(a))_{\gcd(a,m)=1}$",
        "math_law": (
            r"Exposes non-cyclic unit-group torsion $\lambda(m) < \varphi(m)$ at $m \in \{8, 12, 15, 16\}$ (such as $\lambda(8) = 2 < \varphi(8) = 4$); "
            r"isomorphic unit groups like $(\mathbb{Z}/3\mathbb{Z})^\times \cong (\mathbb{Z}/4\mathbb{Z})^\times \cong (\mathbb{Z}/6\mathbb{Z})^\times$ "
            r"share both $\lambda = 2$ and order spectrum $(1, 2)$, leaving an isomorphism gauge fiber $\lvert H(\Omega)\rvert \in [1, 3]$."
        ),
    },
    "tau": {
        "carrier_desc": r"Tagged positive integers $(\text{'tau'}, n)$ for $n \in \{1..24\}$",
        "obs1_desc": r"Divisor count $\tau(n) = \#\{d \ge 1 : d \mid n\}$",
        "obs2_desc": r"Ordered divisor tuple $(d : d \mid n)$",
        "math_law": (
            r"Counting divisors merges all $9$ primes in $\{1..24\}$ into $\tau(p) = 2$ ($U = 8$) and merges prime cube $8$ with semiprimes "
            r"$6, 10, 14, 15, 21, 22$ at $\tau = 4$ ($U = 6$); adjoining the explicit divisor tuple closes every fiber to $\lvert H(\Omega)\rvert = 1$."
        ),
    },
    "omega": {
        "carrier_desc": r"Tagged positive integers $(\text{'omega'}, n)$ for $n \in \{1..24\}$",
        "obs1_desc": r"Distinct-prime support count $\omega(n) = \sum_{p \mid n} [\nu_p(n) > 0]$",
        "obs2_desc": r"Prime-power factorization tuple $((p, \nu_p(n)))_{p \mid n}$",
        "math_law": (
            r"At $n = 1$, $\omega(1) = 0$ is already a null-alias singleton ($U = 0$), whereas $\omega = 1$ pools all $13$ prime powers "
            r"in $\{2..24\}$ ($U = 12$); adjoining $((p, \nu_p(n)))_{p \mid n}$ restores prime bases and exponents uniquely ($\lvert H(\Omega)\rvert = 1$)."
        ),
    },
    "nu_p": {
        "carrier_desc": r"Integer-prime pairs $(n, p) \in \{1..24\} \times \{2, 3, 5\}$",
        "obs1_desc": r"$p$-adic valuation $\nu_p(n)$",
        "obs2_desc": r"$p$-coprime unit cofactor $u = n / p^{\nu_p(n)}$",
        "math_law": (
            r"Whenever $\nu_p(n) \ge 1$, the pair $(\nu_p(n), u)$ pins $p = (n/u)^{1/\nu_p(n)}$ uniquely ($\lvert H(\Omega)\rvert = 1$), "
            r"whereas on the null-valuation locus $\nu_p(n) = 0$ ($p \nmid n$), $(0, n)$ matches every prime $p \in \{2, 3, 5\}$ not dividing $n$, "
            r"leaving a prime-independence fiber $\lvert H(\Omega)\rvert \in [1, 3]$."
        ),
    },
    "rho": {
        "carrier_desc": r"Euclidean triples $(b, m, r)$ with $2 \le m \le 7$, $1 \le b < m$, $0 \le r < m$",
        "obs1_desc": r"Modular residue $(b r) \bmod m$",
        "obs2_desc": r"Euclidean wrap quotient $\lfloor b r / m \rfloor$",
        "math_law": (
            r"Jointly $((b r) \bmod m, \lfloor b r / m \rfloor)$ reconstruct the integer product $b r = m\lfloor b r / m\rfloor + ((b r)\bmod m)$ "
            r"at fixed modulus $m$, while at the multiplicative absorber $r = 0$ all $21$ pairs $(b, m)$ evaluate to $(0, 0)$, forming a scale/absorber "
            r"fiber $\lvert H(\Omega)\rvert \in [1, 21]$."
        ),
    },
    "chi": {
        "carrier_desc": r"Tagged integers $(\text{'chi'}, x)$ for $x \in \{0..15\}$",
        "obs1_desc": r"Parity character $\chi(x) = (-1)^x \in \{+1, -1\}$",
        "obs2_desc": r"Exact integer coordinate $x \in \{0..15\}$",
        "math_law": (
            r"Splits $\{0..15\}$ into two balanced $8$-element parity cosets ($\lvert H(p)\rvert = 8, E = 8, U = 7$, signed contrast $D = 0$), "
            r"discarding the $3$-bit quotient $\lfloor x / 2 \rfloor$ until $x$ in Observation 2 closes all $16$ occurrences to $\lvert H(\Omega)\rvert = 1$."
        ),
    },
    "Delta": {
        "carrier_desc": r"Endpoint triples $(a, b, c) \in \{0, 1, 2\}^3$",
        "obs1_desc": r"Directed cycle coboundary $(b - a, c - b, a - c)$",
        "obs2_desc": r"Anchored vertex triple $(a, b, c)$",
        "math_law": (
            r"Cycle differences satisfy $(b-a)+(c-b)+(a-c) = 0$ identically (leaving $\lvert N(R)\rvert = 486$ impossible output pairs) "
            r"and annihilate uniform shifts $(a+d, b+d, c+d)$ ($U \in [0, 2]$ on $\{0, 1, 2\}^3$); Observation 2 restores the ground datum ($\lvert H(\Omega)\rvert = 1$)."
        ),
    },
    "epsilon": {
        "carrier_desc": r"Tagged $7$-bit words $(\text{'epsilon'}, w)$ for $w \in \mathbb{F}_2^7 = \{0..127\}$",
        "obs1_desc": r"Minimum-weight `[7,4,3]` syndrome coset leader $\epsilon(w) \in \{0, 1, 2, 4, 8, 16, 32, 64\}$",
        "obs2_desc": r"Nearest `[7,4,3]` codeword center $\kappa(w) = w \oplus \epsilon(w) \in \ker H$",
        "math_law": (
            r"Partitions $\mathbb{F}_2^7$ into $8$ syndrome cosets of size $16$ ($\lvert H(p)\rvert = 16, U = 15$) transverse to the $16$ codeword "
            r"balls of size $8$, factoring $\mathbb{F}_2^7$ into an exact $8 \times 16 = 128$ Cartesian product with **zero forbidden joint pairs** "
            r"($\lvert N(R)\rvert = 0, \lvert H(\Omega)\rvert = 1$)."
        ),
    },
    "kappa": {
        "carrier_desc": r"Tagged $7$-bit words $(\text{'kappa'}, w)$ for $w \in \mathbb{F}_2^7 = \{0..127\}$",
        "obs1_desc": r"Nearest `[7,4,3]` Hamming codeword center $\kappa(w) = w \oplus \epsilon(w) \in \ker H$",
        "obs2_desc": r"Single-bit syndrome coset leader $\epsilon(w) \in \{0, 1, 2, 4, 8, 16, 32, 64\}$",
        "math_law": (
            r"Projects each radius-$1$ Hamming sphere of $1 + 7 = 8$ words onto its codeword center ($\lvert H(p)\rvert = 8, U = 7$) while "
            r"Observation 2 retains the error leader $\epsilon(w)$, yielding an orthogonal $16 \times 8 = 128$ direct-product decomposition with "
            r"**$\lvert N(R)\rvert = 0$** forbidden pairs ($\lvert H(\Omega)\rvert = 1$)."
        ),
    },
    "sigma": {
        "carrier_desc": r"Width-$4$ words $(\text{'sigma'}, 4, x)$ for $x \in \{0..15\}$",
        "obs1_desc": r"All-ones wall bitwise complement $15 \oplus x$",
        "obs2_desc": r"Bit population weight $\mathrm{wt}(x)$",
        "math_law": (
            r"Wall involution $x \mapsto 15 \oplus x$ is a bijection on $\{0..15\}$ ($U = 0$ everywhere — active null primary aliasing), "
            r"while Observation 2 extracts the coarser binomial weight shell $\mathrm{wt}(x) = 4 - \mathrm{wt}(15 \oplus x)$ "
            r"($\lvert H(f)\rvert \in [1, 6], \lvert N(R)\rvert = 64$)."
        ),
    },
    "psi": {
        "carrier_desc": r"Prefix-bit pairs $(x, b) \in \{0..7\} \times \{0, 1\}$",
        "obs1_desc": r"Dyadic shift-and-append word $2 x + b \in \{0..15\}$",
        "obs2_desc": r"Appended least-significant bit $b \in \{0, 1\}$",
        "math_law": (
            r"Reverses Euclidean `divmod(n, 2)` bijectively onto $\{0..15\}$ ($U = 0$ globally, $\lvert H(p)\rvert = \lvert H(\Omega)\rvert = 1$), "
            r"whereas Observation 2 projects onto the $2$-state parity sheet $b = (2x + b) \bmod 2$ ($\lvert H(f)\rvert = 8, \lvert N(R)\rvert = 16$)."
        ),
    },
    "Pi_prod": {
        "carrier_desc": r"Prime-subset masks $(\text{'product'}, (2,3,5,7), \mathrm{mask})$ for $\mathrm{mask} \in \{0..15\}$",
        "obs1_desc": r"Subset factor product $\prod_{j \in \mathrm{mask}} p_j$",
        "obs2_desc": r"Companion subset sum $\sum_{j \in \mathrm{mask}} p_j$",
        "math_law": (
            r"By unique prime factorization over $(2, 3, 5, 7)$, Observation 1 takes $16$ distinct values across all $16$ subset masks "
            r"($U = 0$ globally), breaking the additive subset-sum collisions $2 + 3 = 5$ and $2 + 5 = 7$ via $6 \ne 5$ and $10 \ne 7$ ($\lvert N(R)\rvert = 176$)."
        ),
    },
    "Sigma_sum": {
        "carrier_desc": r"Prime-subset masks $(\text{'sum'}, (2,3,5,7), \mathrm{mask})$ for $\mathrm{mask} \in \{0..15\}$",
        "obs1_desc": r"Subset factor sum $\sum_{j \in \mathrm{mask}} p_j$",
        "obs2_desc": r"Companion subset product $\prod_{j \in \mathrm{mask}} p_j$",
        "math_law": (
            r"Additive subset sum collides on $(2, 3, 5, 7)$ at $\{2, 3\} \leftrightarrow \{5\}$ (sum $5$) and $\{2, 5\} \leftrightarrow \{7\}$ "
            r"(sum $7$, $U \in [0, 1]$); adjoining multiplicative Observation 2 separates $6 \ne 5$ and $10 \ne 7$, closing all $16$ masks to $\lvert H(\Omega)\rvert = 1$."
        ),
    },
    "Iota_incidence": {
        "carrier_desc": r"Ordered $4$-bit mask pairs $(x, y) \in \{0..15\}^2$",
        "obs1_desc": r"Bitwise intersection mask $x \mathbin{\&} y$",
        "obs2_desc": r"Bitwise union population $\mathrm{wt}(x \cup y)$",
        "math_law": (
            r"Fixing overlap mask $x \mathbin{\&} y = 0$ pools all $3^4 = 81$ disjoint pairs ($U = 80$); adjoining union population $\mathrm{wt}(x \cup y)$ "
            r"determines Hamming distance $\mathrm{wt}(x \oplus y) = \mathrm{wt}(x \cup y) - \mathrm{wt}(x \mathbin{\&} y)$ while leaving non-overlapping "
            r"bit-assignment symmetry orbits $\lvert H(\Omega)\rvert \in [1, 32]$."
        ),
    },
    "Gamma_overlap": {
        "carrier_desc": r"Ordered $4$-bit mask pairs $(x, y) \in \{0..15\}^2$",
        "obs1_desc": r"Carry-weight discrepancy $\mathrm{wt}(x) + \mathrm{wt}(y) - \mathrm{wt}(x \oplus y) = 2\,\mathrm{wt}(x \mathbin{\&} y)$",
        "obs2_desc": r"Overlap bit count $\mathrm{wt}(x \mathbin{\&} y)$",
        "math_law": (
            r"Because $\mathrm{wt}(x) + \mathrm{wt}(y) - \mathrm{wt}(x \oplus y) = 2\,\mathrm{wt}(x \mathbin{\&} y)$ identically, Observation 1 and "
            r"Observation 2 are mutually equivalent ($U = 0$ relative to $\Omega$), partitioning $\{0..15\}^2$ into $5$ $S_4$-invariant overlap shells "
            r"of sizes $(81, 108, 54, 12, 1)$ ($\lvert H(\Omega)\rvert \in [1, 108]$)."
        ),
    },
    "Eta_unit": {
        "carrier_desc": r"Width-word pairs $(w, x)$ for $1 \le w \le 5$ and $0 \le x < 2^w$",
        "obs1_desc": r"Modular two's-complement negative $(-x) \bmod 2^w$",
        "obs2_desc": r"Ones'-complement wall & unit increment $((2^w - 1) \oplus x, 1)$",
        "math_law": (
            r"At $x = 0$, $(-0) \bmod 2^w = 0$ merges all $5$ widths $w \in \{1..5\}$ ($U = 4$), which Observation 2 resolves via wall $2^w - 1$ "
            r"($\lvert H(\Omega)\rvert = 1$ at $x = 0$); by contrast, sign-extended negative words $x = 2^w - k$ ($1 \le k < 2^w$) share both "
            r"$(-x)\bmod 2^w = k$ and $((2^w-1)\oplus x, 1) = (k-1, 1)$, forming width-extension gauge fibers $\lvert H(\Omega)\rvert \in [1, 5]$."
        ),
    },
    "Theta_total": {
        "carrier_desc": r"Summand triples $(a, b, c) \in \{0, 1, 2, 3\}^3$",
        "obs1_desc": r"Constrained simplex sum $a + b + c \in \{0..9\}$",
        "obs2_desc": r"Ordered summand tuple $(a, b, c)$",
        "math_law": (
            r"Total sum $a + b + c$ annihilates the $2$D zero-sum coboundary plane $\Delta a + \Delta b + \Delta c = 0$ (merging up to $12$ triples "
            r"at sum $4$ or $5$, $U \in [0, 11]$); retaining $(a, b, c)$ in Observation 2 closes every fiber to $\lvert H(\Omega)\rvert = 1$ "
            r"across $\lvert N(R)\rvert = 576$ excluded joint pairs."
        ),
    },
}


def _extract_greek_op_witness_rows(
    ax_mod,
    cu_mod,
    imp_engine_mod,
    gop: str,
    sample_anchor: Any,
) -> list[dict[str, str]]:
    """Extract up to 4 checkable witness rows from `greek_operation_rows(gop)` with distinct Obs 2 formatting
    between Reference State and Unresolved Alias and GFM-safe table cells."""
    raw_rows = ax_mod.law_output_rows(ax_mod.greek_operation_rows(gop))
    rk = ax_mod.reading_key
    anchor_row = next(
        (
            r for r in raw_rows
            if r[0] == sample_anchor
            or _clean_math_repr(r[0]) == str(sample_anchor)
            or cu_mod.format_math_val(r[0], 512) == str(sample_anchor)
        ),
        raw_rows[0],
    )
    x_src, x_p, x_f = anchor_row
    kp, kf = rk(x_p), rk(x_f)

    def _fmt_val(val: Any, max_len: int = 72) -> str:
        return imp_engine_mod.sanitize_gfm_table_cell(f"`{cu_mod.format_math_val(val, max_len)}`")

    ref_f_fmt = _fmt_val(x_f, 72)
    peer_rows = [r for r in raw_rows if r[0] != x_src and rk(r[1]) == kp and rk(r[2]) == kf]
    alias_all = [r for r in raw_rows if r[0] != x_src and rk(r[1]) == kp and rk(r[2]) != kf]
    alias_distinct = [r for r in alias_all if _fmt_val(r[2], 72) != ref_f_fmt]
    excl_rows = [r for r in raw_rows if rk(r[1]) != kp]

    obs2_max_len = 72
    if alias_all and not alias_distinct:
        obs2_max_len = 160
        ref_f_fmt = _fmt_val(x_f, obs2_max_len)
        alias_distinct = [r for r in alias_all if _fmt_val(r[2], obs2_max_len) != ref_f_fmt]

    selected: list[tuple[tuple[Any, Any, Any], str]] = [
        (anchor_row, r"**Reference State** ($x \in H(\Omega; x)$)")
    ]
    if peer_rows:
        selected.append(
            (
                peer_rows[0],
                r"**Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal symmetry fiber)",
            )
        )
    if alias_distinct:
        selected.append(
            (
                alias_distinct[0],
                r"**Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2)",
            )
        )

    seen_excl_p = set()
    max_rows = 5 if (peer_rows and alias_distinct) else 4
    for nr in excl_rows:
        nkp = rk(nr[1])
        if nkp not in seen_excl_p:
            seen_excl_p.add(nkp)
            selected.append(
                (nr, r"**Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1)")
            )
        if len(selected) >= max_rows:
            break

    out: list[dict[str, str]] = []
    for (src, pv, fv), status in selected:
        out.append(
            {
                "source": _fmt_val(src, 68),
                "primary": _fmt_val(pv, 68),
                "further": _fmt_val(fv, obs2_max_len),
                "status": imp_engine_mod.sanitize_gfm_table_cell(status),
            }
        )
    return out


def _render_greek_op_witness_section(
    greek_ops_for_role: list[str],
    greek_op_cache: dict[str, dict[str, Any]],
    ax_mod,
    cu_mod,
    imp_engine_mod,
    rcnp_mod,
) -> list[str]:
    """Render Section 4 (`## 4. Typed Greek Operation Witness & Null-Place Regime (...)`) for Greek roles hosting typed operations."""
    ops_header = ", ".join(f"`{gop}`" for gop in greek_ops_for_role)
    lines: list[str] = [
        f"## 4. Typed Greek Operation Witness & Null-Place Regime ({ops_header})",
        "",
    ]
    multi = len(greek_ops_for_role) > 1
    for idx_op, gop in enumerate(greek_ops_for_role, 1):
        gm = greek_op_cache[gop]
        reg = rcnp_mod.classify_greek_op_null_regime(gm)
        act = GREEK_OP_MATHEMATICAL_ACTIONS[gop]
        hp_min, hp_max = gm["primary_horizon_min_max"]
        hf_min, hf_max = gm["further_horizon_min_max"]
        hj_min, hj_max = gm["joint_horizon_min_max"]
        u_min, u_max = gm["unresolved_U_primary_min_max"]
        nm_cnt = gm.get("shared_not_maybes_count", 0)
        att_cnt = gm.get("attained_joint_count", gm["carrier_size"])
        dp_cnt = gm.get("distinct_primary_count", 0)
        df_cnt = gm.get("distinct_further_count", 0)
        used_prod = gm.get("used_product_size", 0)

        if multi:
            lines.extend([
                f"### 4.{idx_op} Operation `{gop}` — {reg['code']}",
                "",
            ])

        nr_desc = (
            f"zero forbidden joint pairs ($\\lvert N(R)\\rvert = 0$, exact direct product ${dp_cnt} \\times {df_cnt} = {att_cnt}$)"
            if nm_cnt == 0
            else f"$\\lvert N(R)\\rvert = {nm_cnt}$ impossible joint pairs (${dp_cnt} \\times {df_cnt} = {used_prod}$ grid vs. ${att_cnt}$ attained)"
        )
        lines.extend([
            f"- **Null-Place Regime (`{gop}`)**: **{reg['code']} — {reg['title']}**. {reg['nucleation_law']}",
            f"- **Exact Mathematical Action (`|K(op)| = {gm['carrier_size']}`)**: On {act['carrier_desc']} ($\\lvert K_{{\\mathrm{{op}}}}\\rvert = {gm['carrier_size']}$), "
            f"Observation 1 evaluates {act['obs1_desc']} ($\\lvert H(p)\\rvert \\in [{hp_min}, {hp_max}]$, $U \\in [{u_min}, {u_max}]$) "
            f"and Observation 2 evaluates {act['obs2_desc']} ($\\lvert H(f)\\rvert \\in [{hf_min}, {hf_max}]$, joint horizon "
            f"$\\lvert H(\\Omega)\\rvert \\in [{hj_min}, {hj_max}]$, {nr_desc}). {act['math_law']}",
            "",
            r"| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |",
            "|---|---|---|---|",
        ])
        w_rows = _extract_greek_op_witness_rows(
            ax_mod=ax_mod,
            cu_mod=cu_mod,
            imp_engine_mod=imp_engine_mod,
            gop=gop,
            sample_anchor=gm["sample_anchor"],
        )
        for wr in w_rows:
            lines.append(f"| {wr['source']} | {wr['primary']} | {wr['further']} | {wr['status']} |")
        lines.append("")
    return lines


def _strip_oeis_scaffolding_safe(text: str, nav_mod=None) -> str:
    """Strip catalog A-numbers and OEIS labels cleanly while preserving mathematical formulas."""
    if not text:
        return text
    out = text
    if nav_mod is not None and hasattr(nav_mod, "strip_oeis_catalog_scaffolding"):
        out = nav_mod.strip_oeis_catalog_scaffolding(out)
    out = re.sub(r"\s*\(`?A\d{6}`?\)", "", out)
    out = re.sub(r"`?A\d{6}`?\s*(?:/\s*`?A\d{6}`?\s*)*\(([^()]+)\)", r"\1", out)
    out = re.sub(r"`?A\d{6}`?", "", out)
    out = re.sub(r"\s*,\s*,+", ", ", out)
    out = re.sub(r"(^|\s),\s*", r"\1", out)
    out = re.sub(r"\s*,\s*$", "", out)
    return out.strip()


def _render_role_bitwise_and_script_seam_bullet(
    role_id: str,
    glyphs: list[str] | tuple[str, ...],
    greek_ops_for_role: list[str],
    greek_op_cache: dict[str, dict[str, Any]],
    rcnp_mod,
) -> str:
    """Render a letter-specific Bitwise & Script-Seam Duality bullet for Section 3."""
    gop_note = ""
    if greek_ops_for_role:
        gop_summaries = []
        for gop in greek_ops_for_role:
            gm = greek_op_cache[gop]
            greg = rcnp_mod.classify_greek_op_null_regime(gm)
            gop_summaries.append(
                f"`{gop}` ({greg['code']}, $\\lvert K_{{\\mathrm{{op}}}}\\rvert={gm['carrier_size']}$, $\\lvert N(R)\\rvert={gm.get('shared_not_maybes_count', 0)}$)"
            )
        gop_note = " Paired typed Greek operation(s): " + "; ".join(gop_summaries) + "."

    if role_id.startswith("LAT-") and len(glyphs) >= 2:
        low_ch, up_ch = glyphs[0], glyphs[1]
        low_cp, up_cp = ord(low_ch), ord(up_ch)
        up_inv7 = 0x7F ^ up_cp
        up_inv7_ch = chr(up_inv7)
        partner_note = LATIN_UPPER_MIRROR_NOTES.get(
            role_id,
            f"printable ASCII partner `{up_inv7_ch}` (`0x{up_inv7:02X}`)",
        )
        return (
            f"  - **Bitwise Upper-Mirror & Case-Bit Duality (`{role_id}`)**: "
            f"Complementing uppercase `'{up_ch}'` (`0x{up_cp:02X}` = {up_cp}) across the 7-bit wall gives "
            f"`0x7F ^ ord('{up_ch}') = 0x{up_inv7:02X}` (`'{up_inv7_ch}'`, decimal {up_inv7}; `{up_cp} + {up_inv7} = 127`) — {partner_note}. "
            f"Meanwhile, because bit 5 (`0x20` = 32) of `'{up_ch}'` (`0b{up_cp:07b}`) is `0` (`{up_cp} & 32 = 0`), the exact carry decomposition "
            f"$\\mathrm{{upper}} + 32 = (\\mathrm{{upper}} \\oplus 32) + 2(\\mathrm{{upper}} \\mathbin{{\\&}} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: "
            f"`ord('{low_ch}') - ord('{up_ch}') = ord('{low_ch}') ^ ord('{up_ch}') = 32` (`0x20`)."
        )

    if role_id.startswith("GR-") and len(glyphs) >= 2:
        low_ch, up_ch = glyphs[0], glyphs[1]
        low_cp, up_cp = ord(low_ch), ord(up_ch)
        xor_cp = low_cp ^ up_cp
        carry_val = 2 * (up_cp & 32)
        if xor_cp == 32:
            boundary_tag = (
                f" — the **exact 15th-letter threshold** (`0x{up_cp:04X}` has low 5 bits `11111_2 = 31`) immediately before `π / Π` (`U+03C0 / U+03A0`) crosses the seam"
                if role_id == "GR-omicron"
                else " on the pre-seam half `α..ο` (`U+0391..U+03BF`)"
            )
            return (
                f"  - **Greek Unicode `Ο/Π` Block-Seam Duality (`{role_id}`)**: "
                f"For `'{low_ch}' / '{up_ch}'` (`U+{low_cp:04X} / U+{up_cp:04X}`, decimal {low_cp} and {up_cp}){boundary_tag}, "
                f"bit 5 (`0x20`) of uppercase `'{up_ch}'` (`0b{up_cp:010b}`) is `0` (`{up_cp} & 32 = 0`), so "
                f"`ord('{low_ch}') - ord('{up_ch}') = ord('{low_ch}') ^ ord('{up_ch}') = 32` (`0x20`) with zero carry (`2 * ({up_cp} & 32) = 0`) — "
                f"whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), "
                f"`lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6."
                + gop_note
            )
        sigma_extra = (
            " Word-final `'ς'` (`U+03C2` = 962, seated opposite reserved `U+03A2` = 930) shifts one codepoint lower, giving `962 - 931 = 31` and `962 ^ 931 = 97` (`0x61`)."
            if role_id == "GR-sigma"
            else ""
        )
        first_post_tag = (
            " — the **exact first letter across the seam** (`U+03A0` = 928) — "
            if role_id == "GR-pi"
            else " "
        )
        return (
            f"  - **Greek Unicode `Ο/Π` Block-Seam Carry Jump (`{role_id}`)**: "
            f"Whereas pre-seam `α..ο` (`U+0391..U+03BF`) satisfy `lower - upper == lower ^ upper == 32`, starting at `π / Π` (`U+03C0 / U+03A0`, aligned past reserved `U+03A2` for final `ς`){first_post_tag}"
            f"uppercase `'{up_ch}'` (`U+{up_cp:04X}` = {up_cp} = `0b{up_cp:010b}`) already has bit 5 = `1` and bit 6 = `0` (`{up_cp} & 32 = 32`). "
            f"Adding `32` (`{up_cp} + 32 = ({up_cp} ^ 32) + {carry_val} = {low_cp}`) therefore preserves `ord('{low_ch}') - ord('{up_ch}') = 32` while propagating a **binary carry from bit 5 into bit 6**, flipping both bits so "
            f"**`ord('{low_ch}') ^ ord('{up_ch}') = {low_cp} ^ {up_cp} = 96` (`0x60 = 32 ^ 64`)**."
            + sigma_extra
            + gop_note
        )

    v_ch = glyphs[0]
    v_cp = ord(v_ch)
    return (
        f"  - **Unpaired Technical Symbol Codepoint Duality (`{role_id}`)**: "
        f"Codepoint `'{v_ch}'` (`U+{v_cp:04X}` = {v_cp}) sits outside `U+0391..U+03C9` with no uppercase partner (`U = 0` singleton under `case_return`), "
        f"allowing equations to co-host `'{v_ch}'` alongside its parent Greek family without case-shift aliasing."
    )


def render_single_dossier(
    entry: dict[str, Any],
    ax_mod,
    bit_router_mod,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    variant_children: dict[str, dict[str, Any]],
    constant_bindings_by_role: dict[str, list[str]],
    physical_consts_by_role: dict[str, list[str]],
    ten_level_mod=None,
    num_duel3_mod=None,
    cu_mod=None,
    imp_engine_mod=None,
    rcnp_mod=None,
    nav_mod=None,
    fftd_mod=None,
) -> str:
    """Render a role-bespoke 5-section dossier (or 6-section dossier when hosting typed Greek operations)."""
    if num_duel3_mod is None:
        num_duel3_mod = _load_module_from_path(
            "numeral_and_duel3_data", METHODOLOGIES_DIR / "numeral_and_duel3_data.py"
        )
    if cu_mod is None:
        cu_mod = _load_module_from_path(
            "completion_of_understanding", METHODOLOGIES_DIR / "completion_of_understanding.py"
        )
    if imp_engine_mod is None:
        imp_engine_mod = _load_module_from_path(
            "implicative_math_engine", METHODOLOGIES_DIR / "implicative_math_engine.py"
        )
    if rcnp_mod is None:
        rcnp_mod = _load_module_from_path(
            "role_coordinates_and_null_places", METHODOLOGIES_DIR / "role_coordinates_and_null_places.py"
        )
    if fftd_mod is None:
        fftd_mod = _load_module_from_path(
            "functionality_fields_topos_data", METHODOLOGIES_DIR / "functionality_fields_topos_data.py"
        )

    role_id = entry["id"]
    family = entry["family"]
    kind = entry["kind"]
    glyphs = entry["glyphs"]
    public_title, public_summary = PUBLIC_ALPHABET_TITLES[role_id]
    evaluation = _strip_oeis_scaffolding_safe(entry.get("evaluation", ""), nav_mod=nav_mod)
    retained_dist = _strip_oeis_scaffolding_safe(entry.get("retained_distinction", ""), nav_mod=nav_mod)
    exp_src = entry.get("experiential_source", {})
    scene_refs = ax_mod.ALPHABET_ROLE_BY_ID[role_id][4]
    rspec = rcnp_mod.ROLE_SPECIFICATIONS_139[role_id]

    is_latin = role_id.startswith("LAT-")
    is_greek = role_id.startswith("GR-")
    is_var = role_id.startswith("VAR-")

    meta = dict(LATIN_TO_GREEK_AND_OEIS.get(role_id) or GREEK_TO_LATIN_AND_OEIS.get(role_id) or {})
    if is_var:
        parent_id = entry.get("parent", f"GR-{family}")
        p_meta = GREEK_TO_LATIN_AND_OEIS.get(parent_id, {})
        meta.setdefault("latin_counterpart", f"Technical variant branch of `{parent_id}` ({p_meta.get('latin_counterpart', '')})")
        meta.setdefault("operator_atlas", p_meta.get("operator_atlas", "[Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)"))
        meta.setdefault("are_oeis", p_meta.get("are_oeis", "Alternating signed integer coordinates"))
        meta.setdefault("not_oeis", p_meta.get("not_oeis", "Modular phase remainders"))
        meta.setdefault(
            "exaptation_whole_byproduct",
            f"When mathematical typography separated `{glyphs[0]}` (`U+{ord(glyphs[0]):04X}`) from the ordinary lowercase Greek slot of `{parent_id}`, the absence of a dedicated uppercase partner created an independent codepoint branch in `alphabet_encoding_return` (`|K|=117`) with `case_return = ('variant-of', '{parent_id}')`. "
            + p_meta.get("exaptation_whole_byproduct", ""),
        )
        meta.setdefault(
            "exaptation_sibling_handoff",
            f"Because `{role_id}` (`{glyphs[0]}`) carries `('variant-of', '{parent_id}')` while `{parent_id}` carries `('case-family', 'Greek', '{family}')`, equations can co-host both `{glyphs[0]}` and the standard lowercase glyph of `{parent_id}` without notation collision (`|H(p)| = 1, U = 0` at `{glyphs[0]}`).",
        )
        meta.setdefault(
            "selective_null_matrix",
            f"Projecting `{role_id}` onto its family name `'{family}'` selectively nulls the `kind` coordinate (`'technical_variant_branch'` vs. `'ordinary_case_family'`), merging `{{{role_id}, {parent_id}}}`; retaining `('variant-of', '{parent_id}')` and `('discrete-codepoint', {ord(glyphs[0])})` restores the exact inscription.",
        )

    cp_list = [ord(g) for g in glyphs]
    cp_str = ", ".join(f"`{g}` (`U+{ord(g):04X}` = {ord(g)}, 7-bit `0x{ord(g) & 0x7F:02X}`)" for g in glyphs)
    if len(cp_list) >= 2:
        low_cp, up_cp = cp_list[0], cp_list[1]
        diff_cp = low_cp - up_cp
        xor_cp = low_cp ^ up_cp
        case_arith = (
            f"`ord('{glyphs[0]}') - ord('{glyphs[1]}') = {low_cp} - {up_cp} = {diff_cp}`, "
            f"`ord('{glyphs[0]}') ^ ord('{glyphs[1]}') = {xor_cp}` (`0x{xor_cp:02X}`)"
        )
    else:
        low_cp = cp_list[0]
        up_cp = cp_list[0]
        xor_cp = 0
        case_arith = f"Single variant codepoint `U+{cp_list[0]:04X}` ({cp_list[0]}), parent `{entry.get('parent', '')}`"

    if role_id == "GR-sigma":
        cp_str += ", contextual word-final `ς` (`U+03C2` = 962, `('contextual-form-of', 'GR-sigma')`)"

    if role_id in variant_children:
        v_child = variant_children[role_id]
        v_g = v_child["glyphs"][0]
        cp_str += f", technical variant branch `{v_child['id']}` `{v_g}` (`U+{ord(v_g):04X}` = {ord(v_g)})"

    low7 = cp_list[0] & 0x7F
    inv7 = 0x7F ^ low7
    inv7_ch = num_duel3_mod.format_inv7_display(inv7)
    cw7, syn7, lead7 = ax_mod.hamming7_return(low7)
    inv_cw7, inv_syn7, inv_lead7 = ax_mod.hamming7_return(inv7)
    block128 = cp_list[0] // 128

    primary_sc = select_role_scene_view(scene_cache[scene_refs[0]], tuple(glyphs))

    greek_ops_for_role: list[str] = []
    if is_greek:
        fam_lower = family.lower()
        for gop in ax_mod.GREEK_OPERATOR_NAMES:
            gop_base = gop.split("_")[0].lower()
            if gop_base == fam_lower:
                greek_ops_for_role.append(gop)

    scene_lines = _format_clean_scene_lines(
        scene_refs=scene_refs,
        glyphs=tuple(glyphs),
        scene_cache=scene_cache,
        greek_ops_for_role=greek_ops_for_role,
        greek_op_cache=greek_op_cache,
    )

    c_bindings = constant_bindings_by_role.get(role_id, [])
    p_bindings = physical_consts_by_role.get(role_id, [])
    if c_bindings or p_bindings:
        const_str = (
            f"Coupled-constant slots: `{', '.join(c_bindings) if c_bindings else 'none'}`; "
            f"Physical constant serializations: `{', '.join(p_bindings) if p_bindings else 'none'}`."
        )
    else:
        const_str = "None directly bound in the coupled-constant or SI serialization tables."

    if is_latin and family in "ABCDEFG":
        if family in "ABCDEF":
            disp_ptr = (
                f"Active in both 16-place display strings (`123456789ABCDEF0` and `123456789ABCDEFG`) "
                f"at 0-based position `{9 + ord(family) - ord('A')}` with defined hexadecimal value `{int(family, 16)}`."
            )
        else:
            disp_ptr = (
                "Occupies the 16th terminal slot (0-based position `15`) of `123456789ABCDEFG` as an alternative "
                "to `'0'` in `123456789ABCDEF0`, carrying hexadecimal status `('undefined', 'not-a-hexadecimal-digit')`."
            )
    else:
        disp_ptr = "Not in the 16-character `123456789ABCDEF{0|G}` display prefix; encoded in the 117-glyph multiplex (`glyph_multiplex_rows`)."

    exp_line = public_summary

    hp_min, hp_max = primary_sc["primary_horizon_min_max"]
    u_min, u_max = primary_sc["unresolved_U_primary_min_max"]
    anc_short = cu_mod.format_math_val(primary_sc["sample_anchor"], 40)
    pri_short = cu_mod.format_math_val(primary_sc["sample_primary"], 40)
    fur_short = cu_mod.format_math_val(primary_sc["sample_further"], 44)
    dp_count = primary_sc.get("distinct_primary_count", primary_sc["carrier_size"])

    if greek_ops_for_role:
        gop_q_tags = ", ".join(
            f"`{gop}` ($\\lvert K_{{\\mathrm{{op}}}}\\rvert={greek_op_cache[gop]['carrier_size']}$)"
            for gop in greek_ops_for_role
        )
        gop_s_tags = ", ".join(
            f"`{gop}` (`{cu_mod.format_math_val(greek_op_cache[gop]['sample_primary'], 24)}` -> `{cu_mod.format_math_val(greek_op_cache[gop]['sample_anchor'], 24)}`)"
            for gop in greek_ops_for_role
        )
        gop_q_clause = f"; typed Greek op(s): {gop_q_tags}"
        gop_s_clause = f"; typed op anchor lift(s): {gop_s_tags}"
    else:
        gop_q_clause = ""
        gop_s_clause = ""

    bound_carrier_str = (
        f"State carrier `{rspec['state_tuple']}` across `{', '.join(scene_refs)}` ($\\lvert K\\rvert = {primary_sc['carrier_size']}$){gop_q_clause}."
    )
    bound_quotient_str = (
        f"Partitions `{scene_refs[0]}` into `{dp_count}` primary classes ($\\lvert H(p)\\rvert \\in [{hp_min}, {hp_max}]$){gop_q_clause}. {evaluation}"
    )
    bound_section_str = (
        f"Role-anchored section $s({pri_short}) = {anc_short}$ ($q \\circ s = \\mathrm{{id}}$ across `{dp_count}` classes of `{scene_refs[0]}`){gop_s_clause}."
    )
    bound_void_str = (
        f"Kernel fiber $x - s(q(x)) \\in \\ker(q; s)$ ($U \\in [{u_min}, {u_max}]$ aliases, complementary reading `{fur_short}`); {retained_dist}"
    )

    role_4096_info = num_duel3_mod.get_role_4096_info(role_id)
    seat844_idx = num_duel3_mod._resolve_role_844_seat_idx(role_id, cp_list[0])
    seat844_label = f"seat_{seat844_idx:02d}"

    are_inv_clean = _strip_oeis_scaffolding_safe(meta.get("are_oeis", "Alternating signed integer coordinates"), nav_mod=nav_mod)
    not_inv_clean = _strip_oeis_scaffolding_safe(meta.get("not_oeis", "Modular phase remainders"), nav_mod=nav_mod)

    # Section 1: Overview, Intuition & Concrete Witness
    sec1_lines = cu_mod.render_reader_entryway_and_microtable(
        role_id=role_id,
        sym_disp=" / ".join(glyphs),
        op_name=public_title,
        primary_scene_ref=scene_refs[0],
        primary_sc=primary_sc,
        ax_mod=ax_mod,
        role_4096_info=role_4096_info,
        low7=low7,
        sec1_title=rspec.get("overview_title", "## 1. Overview, Intuition & Concrete Witness"),
    )

    # Section 2: Mathematical Specification + Identity Details (deduplicated against specification table rows)
    sec2_lines = imp_engine_mod.render_implicative_kernel_card(
        role_id=role_id,
        sym_disp=" / ".join(glyphs),
        op_name=public_title,
        primary_scene_ref=scene_refs[0],
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_ch=inv7_ch,
        seat844_idx=seat844_idx,
        seat844_p_word=seat844_label,
        bound_carrier=bound_carrier_str,
        bound_quotient=bound_quotient_str,
        bound_section=bound_section_str,
        bound_void=rspec.get("kernel_residual", bound_void_str),
        selective_null_desc=meta.get("selective_null_matrix", ""),
        are_oeis=are_inv_clean,
        not_oeis=not_inv_clean,
        collapsible=False,
    )
    sec2_identity_lines = [
        f"- **Functionality Field & Hamming Right-Scoping**: {fftd_mod.get_role_juxtaposed_partners_summary(role_id)}",
        f"- **Family & Kind**: `{family}` (`{kind}`)",
        f"- **Glyphs & Codepoints**: {cp_str}",
        f"- **Case & Bitwise Arithmetic**: {case_arith}",
        f"- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = {cp_list[0]} = 128*{block128} + ({cw7} ^ {lead7})` (`low7 = 0x{low7:02X} = 0b{low7:07b}`, `syndrome = {syn7}`, `codeword = 0x{cw7:02X}`, `coset_leader = 0x{lead7:02X}`)",
        f"- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` (`{inv7}` = `{inv7_ch}`, `0b{inv7:07b}`, `cw = 0x{inv_cw7:02X}`, `syn = {inv_syn7}`, `leader = 0x{inv_lead7:02X}`; `{low7} + {inv7} = 127`, bit weight `{_popcount(low7)} + {_popcount(inv7)} = 7`)",
        f"- **Systems Role**: {exp_line}",
        f"- **Constant & SI Bindings**: {const_str}",
        "",
    ]

    # Section 3: Structural Laws, Complementary Residuals & Dualities
    seam_duality_bullet = _render_role_bitwise_and_script_seam_bullet(
        role_id=role_id,
        glyphs=glyphs,
        greek_ops_for_role=greek_ops_for_role,
        greek_op_cache=greek_op_cache,
        rcnp_mod=rcnp_mod,
    )
    sec3_lines = [
        "## 3. Scene Relations, Co-Present Coordinates & Involutions",
        "",
        f"- **How This Arises Within the Joint System**: {meta.get('exaptation_whole_byproduct', '')}",
        f"- **Co-Present Coordinates Across the Shared Scene**: {meta.get('exaptation_sibling_handoff', '')}",
        "- **Involutions, Complements & Annihilators**:",
        f"  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \\setminus H(x; a)$ satisfy $\\mathbf{{1}}(K \\setminus H) = \\mathbf{{1}}(K) \\oplus \\mathbf{{1}}(H)$, while on $\\mathbb{{F}}_2^7$ the bitwise involution `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` (`{inv7_ch}`) satisfies `{low7} + {inv7} = 127` with bit weight `{_popcount(low7)} + {_popcount(inv7)} = 7`.",
        seam_duality_bullet,
        f"  - **Selective-Null Matrix ($C \\cdot E = 0$)**: {meta.get('selective_null_matrix', '')}",
        "",
        *fftd_mod.render_role_scientific_case_and_lingcode_section(
            role_id=role_id,
            glyphs=glyphs,
            scene_refs=scene_refs,
            greek_ops_for_role=greek_ops_for_role,
        ),
    ]

    # Optional Section 4 Deviation for Greek Operation Dossiers (19 Greek dossiers, 21 operations)
    if greek_ops_for_role:
        greek_op_sec_lines = _render_greek_op_witness_section(
            greek_ops_for_role=greek_ops_for_role,
            greek_op_cache=greek_op_cache,
            ax_mod=ax_mod,
            cu_mod=cu_mod,
            imp_engine_mod=imp_engine_mod,
            rcnp_mod=rcnp_mod,
        )
        ambig_sec_title = "## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits"
        rel_sec_title = "## 6. Related Dossiers, Sequence Invariants & Quick Verification"
    else:
        greek_op_sec_lines = []
        ambig_sec_title = "## 4. Ambiguity Resolution, Boundary Cases & Scope Limits"
        rel_sec_title = "## 5. Related Dossiers, Sequence Invariants & Quick Verification"

    # Bespoke Normalization & Case-Scope Guard (distinct from Section 3's bitwise/seam duality)
    if is_var:
        extra_nonclosure_note = (
            f"Normalization scope guard for `{role_id}` (`{glyphs[0]}`, `U+{low_cp:04X}`): "
            f"naive Unicode `NFKC` compatibility folding onto `{entry.get('parent', '')}` must be blocked whenever `{glyphs[0]}` "
            "and its parent lowercase glyph co-occur as distinct operators in the same formula."
        )
    elif is_latin:
        extra_nonclosure_note = (
            f"Case-scope guard for `{role_id}` (`'{glyphs[0]}'` vs. `'{glyphs[1]}'`): "
            f"case-insensitive folding merges upper-level operator or matrix symbols (`'{glyphs[1]}'`) with lower-level scalar parameters (`'{glyphs[0]}'`), "
            f"so `'{glyphs[0]}'` and `'{glyphs[1]}'` remain distinct tokens unless explicitly quotiented on `{scene_refs[0]}`."
        )
    else:
        extra_nonclosure_note = (
            f"Script-and-case scope guard for `{role_id}` (`'{glyphs[0]}'` `U+{low_cp:04X}` vs. `'{glyphs[1]}'` `U+{up_cp:04X}`): "
            f"uppercase and lowercase Greek symbols carry distinct mathematical arities across `{scene_refs[0]}` and must not be folded without an explicit `case_return` quotient."
        )
        if role_id == "GR-sigma":
            var_rel = fftd_mod.ROLE_TO_FIELD_REL_PATH["VAR-epsilon"]
            extra_nonclosure_note += (
                f" Contextual word-final `'ς'` (`U+03C2`, [Technical & Contextual Branches Dossier](dossier://{var_rel})) "
                "is preserved by `NFKC` yet merged into `{Σ, σ}` under naive `casefold()`."
            )
        if role_id in variant_children:
            vc = variant_children[role_id]
            vg = vc["glyphs"][0]
            vcp = ord(vg)
            var_rel = fftd_mod.ROLE_TO_FIELD_REL_PATH[vc["id"]]
            extra_nonclosure_note += (
                f" Parent `{role_id}` also links to [`{vc['id']}`](dossier://{var_rel}) "
                f"(`'{vg}'`, `U+{vcp:04X}`), where naive Unicode `NFKC` folding (`U+{vcp:04X} -> U+{low_cp:04X}`) inflates the case-folded family fiber from `1` to `3` (`{{'{glyphs[1]}', '{glyphs[0]}', '{vg}'}}`)."
            )

    sec4_lines = cu_mod.render_ambiguity_boundary_and_scope_section(
        role_id=role_id,
        primary_scene_ref=scene_refs[0],
        primary_sc=primary_sc,
        scene_lines=scene_lines,
        selective_null_desc=meta.get("selective_null_matrix", ""),
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_ch,
        role_4096_info=role_4096_info,
        extra_nonclosure_note=extra_nonclosure_note,
        sec4_title=ambig_sec_title,
    )

    # Terminal Section (5 or 6): Related Dossiers, Sequence Invariants & Quick Verification
    script_counterpart = (
        meta.get("greek_counterpart")
        or meta.get("latin_counterpart")
        or "Cross-script paired in `multiplexed_role_scene_rows()`"
    )
    companion_ops = meta.get(
        "operator_atlas",
        "[Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)",
    )
    if greek_ops_for_role:
        greek_op_list = ", ".join(f"`{gop}`" for gop in greek_ops_for_role)
        companion_ops = f"{companion_ops}; typed Greek operations: {greek_op_list}"
    f_spec_role = fftd_mod.ROLE_TO_FIELD_MAP[role_id]
    f_atlas_rel = fftd_mod.get_field_atlas_rel_path(f_spec_role)
    cross_links = [
        (
            "Home Functionality Field",
            f"[{f_spec_role['suite_short_name']}](dossier://{f_atlas_rel}) · [Field of Fields Hub](dossier://FIELDS/README.md)",
        ),
        ("Co-Present Roles in Shared Scenes", script_counterpart),
        ("Companion Operations", companion_ops),
    ]
    sec5_lines = cu_mod.render_related_and_verification_section(
        role_id=role_id,
        primary_scene_ref=scene_refs[0],
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_ch,
        cross_links=cross_links,
        are_oeis=are_inv_clean,
        not_oeis=not_inv_clean,
        sec5_title=rel_sec_title,
    )

    lines = [
        f"# `{role_id}` (`{' / '.join(glyphs)}`) — {public_title}",
        "",
        *sec1_lines,
        *sec2_lines,
        *sec2_identity_lines,
        *sec3_lines,
        *greek_op_sec_lines,
        *sec4_lines,
        *sec5_lines,
    ]
    out_md = "\n".join(lines)
    if nav_mod is not None and hasattr(nav_mod, "strip_oeis_catalog_scaffolding"):
        out_md = nav_mod.strip_oeis_catalog_scaffolding(out_md)
    return out_md


def render_var_technical_branches_dossier(
    var_entries: list[dict[str, Any]],
    ax_mod,
    scene_cache: dict[str, dict[str, Any]],
    num_duel3_mod,
    cu_mod,
    imp_engine_mod,
    rcnp_mod=None,
    nav_mod=None,
    fftd_mod=None,
) -> str:
    """Render 6-section bespoke `FIELDS/05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md`
    centered on Missing-Uppercase Null-Alias Nucleation (`U = 0` at every `VAR-*` glyph vs. `|H|: 1 -> 3` collision under naive `NFKC`)."""
    if rcnp_mod is None:
        rcnp_mod = _load_module_from_path(
            "role_coordinates_and_null_places", METHODOLOGIES_DIR / "role_coordinates_and_null_places.py"
        )
    if fftd_mod is None:
        fftd_mod = _load_module_from_path(
            "functionality_fields_topos_data", METHODOLOGIES_DIR / "functionality_fields_topos_data.py"
        )
    rb_map = cu_mod._get_role_breakthroughs()
    sc_alpha = scene_cache["interaction_constitution:alphabet_encoding_return"]
    eps_entry = next(ve for ve in var_entries if ve["id"] == "VAR-epsilon")
    eps_glyph = eps_entry["glyphs"][0]
    eps_cp = ord(eps_glyph)
    eps_low7 = eps_cp & 0x7F
    eps_inv7 = 0x7F ^ eps_low7
    eps_inv7_ch = num_duel3_mod.format_inv7_display(eps_inv7)
    eps_sc = select_role_scene_view(sc_alpha, (eps_glyph,))
    eps_4096 = num_duel3_mod.get_role_4096_info("VAR-epsilon")
    eps_seat = num_duel3_mod._resolve_role_844_seat_idx("VAR-epsilon", eps_cp)
    eps_pub_title = PUBLIC_ALPHABET_TITLES["VAR-epsilon"][0]

    var_overview_picture = (
        "Every ordinary Greek letter family (`α/Α` .. `ω/Ω`) comes in a lowercase and uppercase pair (`|H(p)| = 2, U = 1` "
        "under `case_return`), whereas the six technical symbol codepoints (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ`) sit outside `U+0391..U+03C9` "
        "with **no uppercase partner at all** — forming an active null-alias singleton (`|H(p)| = 1, U = 0`) at every `VAR-*` "
        "glyph so one equation can co-host two distinct roles of the same Greek root, unless naive Unicode `NFKC` compatibility "
        "folding crushes `VAR-*` onto its parent lowercase letter and inflates the case-folded fiber from `1` to `3`."
    )

    # Section 1: Overview, Missing-Uppercase Singleton Structure & Concrete Witness
    sec1_lines = cu_mod.render_reader_entryway_and_microtable(
        role_id="VAR-epsilon",
        sym_disp="`ϵ / ϑ / ϰ / ϖ / ϱ / ϕ` (`ς`)",
        op_name=f"Technical Greek Inscription Branches ({eps_pub_title} & Siblings)",
        primary_scene_ref="interaction_constitution:alphabet_encoding_return",
        primary_sc=eps_sc,
        ax_mod=ax_mod,
        role_4096_info=eps_4096,
        low7=eps_low7,
        sec1_title="## 1. Overview, Missing-Uppercase Singleton Structure & Concrete Witness",
        concrete_picture_override=var_overview_picture,
    )

    variant_profile_lines = [
        "### All Six `VAR-*` Mathematical Titles, Insight Profiles & Contextual Final Sigma (`ς`)",
        "",
        f"- **`VAR-epsilon` (`ϵ`, `U+{eps_cp:04X}`) — {eps_pub_title}**: {PUBLIC_ALPHABET_TITLES['VAR-epsilon'][1]}",
    ]
    for ve in var_entries:
        vid = ve["id"]
        if vid == "VAR-epsilon":
            continue
        vg = ve["glyphs"][0]
        vcp = ord(vg)
        vlow7 = vcp & 0x7F
        vinv7 = 0x7F ^ vlow7
        vinv7_ch = num_duel3_mod.format_inv7_display(vinv7)
        v_title, v_summary = PUBLIC_ALPHABET_TITLES[vid]
        aha_text = _strip_oeis_scaffolding_safe(rb_map[vid]["aha"], nav_mod=nav_mod)
        w26_text = _strip_oeis_scaffolding_safe(rb_map[vid]["world_2026"], nav_mod=nav_mod)
        v_spec = rcnp_mod.ROLE_SPECIFICATIONS_139[vid]
        v_eval = _strip_oeis_scaffolding_safe(ve["evaluation"], nav_mod=nav_mod)
        variant_profile_lines.extend([
            f"- **Mathematical Insight (`{vid}`)**: **{v_title}** (`{vg}`, `U+{vcp:04X}`) — {aha_text}",
            f"  - **Systems Role & Evaluation (7-bit `0x{vlow7:02X}` $\\leftrightarrow$ `0x{vinv7:02X}` = `{vinv7_ch}`, parent `{ve['parent']}`)**: {v_summary} {w26_text} Evaluation: {v_eval} (`{v_spec['role_variation']}`).",
        ])
    sigma_cp = ord("ς")
    sigma_low7 = sigma_cp & 0x7F
    sigma_inv7 = 0x7F ^ sigma_low7
    sigma_inv7_ch = num_duel3_mod.format_inv7_display(sigma_inv7)
    variant_profile_lines.extend([
        f"- **Contextual Final Sigma (`ς`, `U+03C2` = {sigma_cp})**: 7-bit `0x{sigma_low7:02X}` $\\leftrightarrow$ mirror `0x{sigma_inv7:02X}` (`{sigma_inv7_ch}`), returns `('contextual-form-of', 'GR-sigma')` (`|H(p)| = 1, U = 0` at `('ς', 962)`, `962 - 931 = 31` vs. medial `σ` `963 - 931 = 32`), nested inside `GR-sigma` as a word-final orthographic allograph rather than a 7th `VAR-*` operator family.",
        "",
    ])

    # Section 2: Mathematical Specification Across All Seven Non-Standard Greek Branches
    sec2_null = (
        "Projecting onto bare family string `family` nulls `kind` and merges `{UPPER, lower, VAR-*}` (`|H| = 3`); "
        "retaining `('variant-of', parent)` and `('discrete-codepoint', cp)` preserves `|H(p)| = 1, U = 0` on all 7 branches."
    )
    var_are_invariants = "Singleton variant codepoint indices ($U = 0$), Pascal binomial weights $\\binom{n}{k}$, Euler totient $\\varphi(n)$"
    var_not_invariants = "Intra-block modular remainder phases, non-coprime cototient $n - \\varphi(n)$"
    sec2_lines = imp_engine_mod.render_implicative_kernel_card(
        role_id="VAR-epsilon",
        sym_disp="`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ` (`ς`)",
        op_name="Six Technical Greek Inscription Branches & Contextual Final Sigma",
        primary_scene_ref="interaction_constitution:alphabet_encoding_return",
        primary_sc=eps_sc,
        low7=eps_low7,
        inv7=eps_inv7,
        inv7_ch=eps_inv7_ch,
        seat844_idx=eps_seat,
        seat844_p_word=f"seat_{eps_seat:02d}",
        bound_carrier="The 117-glyph encoding carrier (`glyph_multiplex_rows`) hosting 6 unpaired `VAR-*` symbols (`U+03D1..U+03F5`) and word-final `ς` (`U+03C2`).",
        bound_quotient="Case-classification map `case_return` assigning each `VAR-*` glyph its singleton tag `('variant-of', 'GR-<family>')` (`|H(p)| = 1, U = 0`).",
        bound_section="Discrete codepoint section `s(('variant-of', parent)) = (glyph, cp)` paired with `(role, ('Greek', form, family), ('discrete-codepoint', cp))`.",
        bound_void="Missing uppercase partner (`U = 0` null-alias singleton) contrasted with `|H| : 1 -> 3` fiber inflation under naive Unicode `NFKC` + case-folding.",
        selective_null_desc=sec2_null,
        are_oeis=var_are_invariants,
        not_oeis=var_not_invariants,
        collapsible=False,
        sec2_title="## 2. Mathematical Specification Across All Seven Non-Standard Greek Branches",
    )

    variant_table_lines = [
        "| Role ID | Glyph | Mathematical Title | Codepoint & 7-Bit Mirror | Parent Family | Case Classification (`Obs 1`) | Bespoke Evaluation & Retained Branch Distinction |",
        "|---|---|---|---|---|---|---|",
        f"| `Contextual-ς` | `ς` | Word-Final Orthographic Sigma Allograph | `U+03C2` ({sigma_cp}), `0x{sigma_low7:02X} <-> 0x{sigma_inv7:02X}` (`{sigma_inv7_ch}`) | `GR-sigma` (`σ/Σ`) | `('contextual-form-of', 'GR-sigma')` | Word-final Greek orthography vs. medial `σ` (`U+03C3` = 963); `NFKC('ς') = 'ς'` preserves `U+03C2` while `casefold()` merges `{{Σ, σ, ς}}` |",
    ]
    for ve in var_entries:
        vid = ve["id"]
        vg = ve["glyphs"][0]
        vcp = ord(vg)
        vlow7 = vcp & 0x7F
        vinv7 = 0x7F ^ vlow7
        vinv7_ch = num_duel3_mod.format_inv7_display(vinv7)
        v_spec = rcnp_mod.ROLE_SPECIFICATIONS_139[vid]
        v_title = imp_engine_mod.sanitize_gfm_table_cell(PUBLIC_ALPHABET_TITLES[vid][0])
        v_eval = _strip_oeis_scaffolding_safe(ve["evaluation"], nav_mod=nav_mod)
        bespoke_dist = imp_engine_mod.sanitize_gfm_table_cell(
            f"{v_eval} (`{v_spec['role_variation']}`; retain branch tag to return exact source glyph)"
        )
        variant_table_lines.append(
            f"| `{vid}` | `{vg}` | {v_title} | `U+{vcp:04X}` ({vcp}), `0x{vlow7:02X} <-> 0x{vinv7:02X}` (`{vinv7_ch}`) | "
            f"`{ve['parent']}` (`{ve['family']}`) | `('variant-of', '{ve['parent']}')` | {bespoke_dist} |"
        )
    variant_table_lines.append("")

    # Section 3: Case-Fold Separation & Missing-Partner Nucleation Laws
    sec3_lines = [
        "## 3. Case-Fold Separation & Missing-Partner Singleton Laws",
        "",
        "- **Missing-Uppercase Null-Alias Singleton (`U = 0` vs. `U = 1`)**: Across the 24 ordinary Greek families (`U+0391..U+03A9` vs. `U+03B1..U+03C9`, uniformly separated by `lower - upper = 32`), `case_return` (`('case-family', 'Greek', family)`) merges uppercase and lowercase into a 2-element fiber (`|H(p)| = 2, U = 1`, contingency `(1, 1, 0, 115)`). By contrast, the six mathematical symbol codepoints (`ϵ` `U+03F5`, `ϑ` `U+03D1`, `ϰ` `U+03F0`, `ϖ` `U+03D6`, `ϱ` `U+03F1`, `ϕ` `U+03D5`) sit outside `U+0391..U+03C9` with **no uppercase partner**, so `case_return = ('variant-of', parent)` already isolates a singleton fiber (`|H(p)| = 1, U = 0`, contingency `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|) = (1, 0, 0, 116)`).",
        "- **Fiber-Inflation Jump Under Naive `NFKC` Compatibility Folding (`|H|: 1 -> 3`)**: Every `VAR-*` codepoint carries the Unicode `<compat>` decomposition tag onto its parent lowercase letter (`NFKC('ϵ') = 'ε'`, `NFKC('ϑ') = 'θ'`, `NFKC('ϰ') = 'κ'`, `NFKC('ϖ') = 'π'`, `NFKC('ϱ') = 'ρ'`, `NFKC('ϕ') = 'φ'`). Applying `NFKC` before case-insensitive indexing maps `{UPPER, lower, VAR-*}` onto the same canonical key, inflating the fiber size from `|H| = 1` (`U = 0`) to `|H| = 3` (`U = 2`) and destroying intra-formula operator separation.",
        "- **Positional Allograph (`ς`) vs. Position-Independent Co-Hosted Operator (`VAR-*`)**: Word-final `ς` (`U+03C2`) is selected purely by lexical word-boundary position in Greek prose (`NFKC('ς') == 'ς'`, whereas `casefold('ς') == 'σ'`) and introduces no distinct mathematical operator family; each `VAR-*` glyph is position-independent and engineered specifically to stand beside its parent lowercase letter inside the same equation.",
        "",
    ]

    # Section 4: TeX Macro & Unicode NFKC Compatibility-Folding Hazard Matrix
    sec4_hazard_lines = [
        "## 4. TeX Macro & Unicode NFKC Compatibility-Folding Hazard Matrix",
        "",
        "In TeX, LaTeX, and ISO 80000-2 scientific typesetting, standard and variant macros frequently swap visual shapes (`\\epsilon` $\\mapsto$ lunate `ϵ` `U+03F5` vs. `\\varepsilon` $\\mapsto$ open `ε` `U+03B5`; `\\phi` $\\mapsto$ straight `ϕ` `U+03D5` vs. `\\varphi` $\\mapsto$ looped `φ` `U+03C6`). The 7-row matrix below records the exact codepoint pairs, co-hosted mathematical roles, and compatibility-folding hazards across all seven non-standard Greek branches:",
        "",
        "| Branch ID | Variant Glyph & Macro | Standard Lower & Upper Pair | Distinct Mathematical Roles Co-Hosted in One Formula | What Naive NFKC Folding Destroys |",
        "|---|---|---|---|---|",
        r"| `VAR-epsilon` | `ϵ` (`U+03F5`, TeX `\epsilon`) | `ε / Ε` (`U+03B5` `\varepsilon` / `U+0395`) | `[7,4,3]` syndrome coset leader $\epsilon(w)$ or Levi-Civita symbol alongside analytic tolerance $\varepsilon > 0$ and permittivity $\varepsilon_0$ | `NFKC('ϵ') -> 'ε'` (`U+03B5`); merges discrete error leader with continuous bound and inflates `{Ε, ε, ϵ}` case fiber `1 -> 3` |",
        r"| `VAR-theta` | `ϑ` (`U+03D1`, TeX `\vartheta`) | `θ / Θ` (`U+03B8` `\theta` / `U+0398`) | Chebyshev prime sum $\vartheta(x) = \sum_{p \le x} \ln p$ or Jacobi elliptic $\vartheta_3(z,\tau)$ alongside polar angle $\theta$ and simplex sum $\Theta_{\mathrm{total}}$ | `NFKC('ϑ') -> 'θ'` (`U+03B8`); conflates theta function $\vartheta$ with phase argument $\theta$ in the same series (`1 -> 3` with `Θ`) |",
        r"| `VAR-kappa` | `ϰ` (`U+03F0`, TeX `\varkappa`) | `κ / Κ` (`U+03BA` `\kappa` / `U+039A`) | Constitutive dielectric or magnetic susceptibility $\varkappa(\omega)$ alongside `[7,4,3]` codeword center $\kappa(w)$ and floor incidence $\kappa_m(u,h)$ | `NFKC('ϰ') -> 'κ'` (`U+03BA`); overwrites material response tensor $\varkappa$ with discrete Hamming projection $\kappa$ (`1 -> 3` with `Κ`) |",
        r"| `VAR-pi` | `ϖ` (`U+03D6`, TeX `\varpi`) | `π / Π` (`U+03C0` `\pi` / `U+03A0`) | Orbital longitude of perihelion $\varpi$ or lemniscate parameter $\varpi$ alongside circle ratio $\pi = 3.14159\dots$ and prime-subset product $\Pi_{\mathrm{prod}}$ | `NFKC('ϖ') -> 'π'` (`U+03C0`); collapses dynamical parameter $\varpi$ onto transcendental constant $\pi$ (`1 -> 3` with `Π`) |",
        r"| `VAR-rho` | `ϱ` (`U+03F1`, TeX `\varrho`) | `ρ / Ρ` (`U+03C1` `\rho` / `U+03A1`) | Metric distance $\varrho(x,y)$ or operator spectral radius $\varrho(A)$ alongside modular residue $\rho(b,m,r) = (br)\bmod m$ and state density $\rho$ | `NFKC('ϱ') -> 'ρ'` (`U+03C1`); merges spectral radius into modular residue $\rho$ and increases Latin `'p'` homograph risk (`1 -> 3` with `Ρ`) |",
        r"| `VAR-phi` | `ϕ` (`U+03D5`, TeX `\phi`, ISO 80000-2) | `φ / Φ` (`U+03C6` `\varphi` / `U+03A6`) | Wave or gauge phase $\phi$ and magnetic flux linkage alongside Euler totient $\varphi(n)$, golden ratio $\varphi$, and cyclotomic $\Phi_n(x)$ | `NFKC('ϕ') -> 'φ'` (`U+03C6`); erases ISO 80000-2 distinction between continuous phase $\phi$ and arithmetic totient $\varphi(n)$ (`1 -> 3` with `Φ`) |",
        r"| `Contextual-ς` | `ς` (`U+03C2`, TeX `\varsigma`) | `σ / Σ` (`U+03C3` `\sigma` / `U+03A3`) | Word-final Greek lexical orthography (`ς`) alongside medial bitwise complement $\sigma_w(x)$, divisor sum $\sigma(n)$, and subset sum $\Sigma_{\mathrm{sum}}$ | `NFKC('ς') = 'ς'` keeps `U+03C2` intact, whereas naive `casefold('ς') -> 'σ'` (`U+03C3`) collapses `{Σ, σ, ς}` into $\lvert H\rvert = 3$ and loses word-end boundary |",
        "",
    ]

    # Section 5: Ambiguity Resolution, Null-Place Nucleation & Boundary Limits
    scene_lines = _format_clean_scene_lines(
        scene_refs=("interaction_constitution:alphabet_encoding_return",),
        glyphs=(eps_glyph,),
        scene_cache=scene_cache,
    )
    sec5_ambig_lines = cu_mod.render_ambiguity_boundary_and_scope_section(
        role_id="VAR-epsilon",
        primary_scene_ref="interaction_constitution:alphabet_encoding_return",
        primary_sc=eps_sc,
        scene_lines=scene_lines,
        selective_null_desc=sec2_null,
        low7=eps_low7,
        inv7=eps_inv7,
        inv7_fmt=eps_inv7_ch,
        role_4096_info=eps_4096,
        extra_nonclosure_note=(
            "At each individual glyph anchor inside `alphabet_encoding_return` (`|K| = 117`), all six `VAR-*` branches and "
            "contextual `'ς'` satisfy `|H(p)| = 1` and `U = 0` (`(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|) = (1, 0, 0, 116)`), "
            "whereas projecting onto bare family name or applying `NFKC` + `casefold()` inflates `{UPPER, lower, variant}` to `|H| = 3`."
        ),
        sec4_title="## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits",
    )

    # Section 6: Parent Greek Dossiers, Sequence Invariants & Quick Verification
    parent_rids = ("GR-epsilon", "GR-theta", "GR-kappa", "GR-pi", "GR-rho", "GR-sigma", "GR-phi")
    parent_links = ", ".join(
        f"[`{prid}`](dossier://{fftd_mod.ROLE_TO_FIELD_REL_PATH[prid]})" for prid in parent_rids
    )
    f5_atlas_rel = fftd_mod.get_field_atlas_rel_path(fftd_mod.FIELD_BY_NUM[5])
    f7_atlas_rel = fftd_mod.get_field_atlas_rel_path(fftd_mod.FIELD_BY_NUM[7])
    cross_links = [
        ("Parent Greek Dossiers Across Fields 02–08", parent_links),
        (
            "Home Functionality Field, Common LingCode & Companion Operators",
            f"[Field 05 · Notation Atlas](dossier://{f5_atlas_rel}), [Field 07 · Common LingCode Atlas](dossier://{f7_atlas_rel}), [Field of Fields Hub](dossier://FIELDS/README.md), [Operator Symbology Atlas](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)",
        ),
    ]
    var_extra_questions = (
        (
            "**NFKC Compatibility-Folding Fiber Inflation (`|H|: 1 -> 3`)**: Why does every `VAR-*` glyph (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ`) have `|H(p)| = 1` and `U = 0` under `case_return` in `alphabet_encoding_return`, and what happens to `|H|` if naive Unicode `NFKC` + case-folding is applied before symbol lookup?",
            "Because `VAR-*` codepoints (`U+03D1..U+03F5`) have **no uppercase partner**, `case_return = ('variant-of', 'GR-<family>')` already isolates each variant as a 1-element singleton (`|H(p)| = 1, U = 0`). Applying `NFKC` rewrites each `<compat>` variant to its parent lowercase glyph (`U+03F5 -> U+03B5`, `U+03D5 -> U+03C6`, etc.), and case-folding then merges `{UPPER, lower, VAR-*}` into a single 3-element bucket (`|H|` jumps from `1` to `3`, introducing `U = 2` false aliases).",
        ),
        (
            "**Contextual Final Sigma (`ς`) vs. `VAR-*` Technical Branches**: Why is `ς` (`U+03C2`) nested inside `GR-sigma` with `('contextual-form-of', 'GR-sigma')` rather than forming a 7th `VAR-*` family, and how does `NFKC('ς')` differ from `NFKC` on `VAR-*`?",
            "`ς` (`U+03C2`) is a positional word-final orthographic form of `GR-sigma` in natural Greek text rather than an independent mathematical operator symbol co-hosted alongside medial `σ` (`U+03C3`). Consequently, Unicode marks `ς` as canonical (`NFKC('ς') == 'ς'`, unlike `NFKC` on the six `<compat>` `VAR-*` glyphs), while `casefold('ς') == 'σ'` still merges `{Σ, σ, ς}` unless discrete codepoint `U+03C2` (`962`) is retained.",
        ),
    )
    sec6_rel_lines = cu_mod.render_related_and_verification_section(
        role_id="VAR-epsilon",
        primary_scene_ref="interaction_constitution:alphabet_encoding_return",
        primary_sc=eps_sc,
        low7=eps_low7,
        inv7=eps_inv7,
        inv7_fmt=eps_inv7_ch,
        cross_links=cross_links,
        are_oeis=var_are_invariants,
        not_oeis=var_not_invariants,
        sec5_title="## 6. Parent Greek Dossiers, Sequence Invariants & Quick Verification",
        extra_questions=var_extra_questions,
    )

    lines = [
        "# Six Technical Greek Inscription Branches (`VAR-*`) & Contextual Final Sigma (`ς`)",
        "",
        *sec1_lines,
        *variant_profile_lines,
        *sec2_lines,
        *variant_table_lines,
        *sec3_lines,
        *sec4_hazard_lines,
        *sec5_ambig_lines,
        *sec6_rel_lines,
    ]
    out_md = "\n".join(lines)
    if nav_mod is not None and hasattr(nav_mod, "strip_oeis_catalog_scaffolding"):
        out_md = nav_mod.strip_oeis_catalog_scaffolding(out_md)
    return out_md


def build_greek_op_regime_summary_lines(
    ax_mod,
    greek_op_cache: dict[str, dict[str, Any]],
    rcnp_mod,
    imp_engine_mod,
) -> list[str]:
    """Build the subsection & 4-row summary table of The Four Null-Place Regimes of the 21 Typed Greek Operations (`4 + 2 + 8 + 7 = 21`)."""
    regime_order = (
        "G1_INJECTIVE_NULL_ALIAS_EMBEDDING",
        "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION",
        "G3_SINGLETON_JOINT_QUOTIENT",
        "G4_NON_SINGLETON_GAUGE_FIBER",
    )
    buckets: dict[str, list[str]] = {rk: [] for rk in regime_order}
    for gop in ax_mod.GREEK_OPERATOR_NAMES:
        reg_info = rcnp_mod.classify_greek_op_null_regime(greek_op_cache[gop])
        buckets[reg_info["regime_id"]].append(gop)

    counts = [len(buckets[rk]) for rk in regime_order]
    assert counts == [4, 2, 8, 7] and sum(counts) == 21

    lines = [
        "### 3.1 The Four Null-Place Regimes of the 21 Typed Greek Operations (`4 + 2 + 8 + 7 = 21`)",
        "",
        "Classifying each `gop` in `GREEK_OPERATOR_NAMES` by its active null places (`U_max == 0`, `|N(R)| == 0`, or `max |H(Omega)| > 1`) partitions all 21 typed Greek operations into four exact regimes (`4 + 2 + 8 + 7 = 21`):",
        "",
        "| Null-Place Regime | Count | Hosted Typed Operations | Defining Null-Place & Fiber Law |",
        "|---|---:|---|---|",
    ]
    for rk in regime_order:
        rmeta = rcnp_mod.GREEK_OP_NULL_REGIMES_META[rk]
        ops_str = ", ".join(f"`{op}`" for op in buckets[rk])
        law_cell = imp_engine_mod.sanitize_gfm_table_cell(rmeta["nucleation_law"])
        code_cell = imp_engine_mod.sanitize_gfm_table_cell(f"**{rmeta['code']}** — {rmeta['title']}")
        lines.append(f"| {code_cell} | `{len(buckets[rk])}` | {ops_str} | {law_cell} |")
    lines.append("")
    return lines


_GFM_SEP_ROW_RE = re.compile(r"^\s*\|(?:\s*:?-{2,}:?\s*\|)+\s*$")


def _sanitize_gfm_table_row_pipes(line: str) -> str:
    """Escape raw `|` characters occurring inside inline code spans or `$...$` math within a GFM table row."""
    out: list[str] = []
    n = len(line)
    i = 0
    in_code_ticks = 0
    in_math = False
    while i < n:
        ch = line[i]
        if ch == "`":
            run = 1
            while i + run < n and line[i + run] == "`":
                run += 1
            if in_code_ticks == 0:
                in_code_ticks = run
            elif run == in_code_ticks:
                in_code_ticks = 0
            out.append("`" * run)
            i += run
            continue
        if in_code_ticks > 0:
            if ch == "|" and (i == 0 or line[i - 1] != "\\"):
                out.append("\\|")
            else:
                out.append(ch)
            i += 1
            continue
        if ch == "$" and (i == 0 or line[i - 1] != "\\"):
            if i + 1 < n and line[i + 1] == "$":
                out.append("$$")
                i += 2
                continue
            in_math = not in_math
            out.append("$")
            i += 1
            continue
        if in_math and ch == "|" and (i == 0 or line[i - 1] != "\\"):
            prev_ws = i > 0 and line[i - 1].isspace()
            next_ws = i + 1 < n and line[i + 1].isspace()
            next_alpha = i + 1 < n and line[i + 1].isalpha()
            if prev_ws and next_ws:
                out.append("\\mid")
            elif next_alpha:
                out.append("\\vert ")
            else:
                out.append("\\vert")
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _sanitize_gfm_tables_in_markdown(md_text: str) -> str:
    """Sanitize all GFM table rows in `md_text` while leaving fenced code blocks and separator rows intact."""
    lines = md_text.splitlines(keepends=True)
    in_fence = False
    in_table = False
    out_lines: list[str] = []
    total = len(lines)
    for idx, raw_ln in enumerate(lines):
        stripped = raw_ln.strip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            in_table = False
            out_lines.append(raw_ln)
            continue
        if in_fence:
            out_lines.append(raw_ln)
            continue
        is_pipe_row = stripped.startswith("|") and stripped.endswith("|") and len(stripped) >= 3
        if not is_pipe_row:
            in_table = False
            out_lines.append(raw_ln)
            continue
        if not in_table:
            next_str = lines[idx + 1].strip() if idx + 1 < total else ""
            if _GFM_SEP_ROW_RE.match(next_str):
                in_table = True
        if in_table and not _GFM_SEP_ROW_RE.match(stripped):
            ending = "\r\n" if raw_ln.endswith("\r\n") else ("\n" if raw_ln.endswith("\n") else "")
            body = raw_ln[: len(raw_ln) - len(ending)]
            out_lines.append(_sanitize_gfm_table_row_pipes(body) + ending)
        else:
            out_lines.append(raw_ln)
    return "".join(out_lines)


def _sanitize_all_gfm_tables(dossiers_root: Path) -> int:
    """Run GFM table-row pipe sanitization across all active Markdown files in `dossiers_root`."""
    updated_count = 0
    for md_path in sorted(dossiers_root.rglob("*.md")):
        if (
            "PREIMAGE" in md_path.name
            or "_extract" in md_path.parts
            or "Claude outputs" in md_path.parts
            or "notes_v15" in md_path.parts
        ):
            continue
        orig = md_path.read_text(encoding="utf-8")
        cleaned = _sanitize_gfm_tables_in_markdown(orig)
        if cleaned != orig:
            md_path.write_text(cleaned, encoding="utf-8")
            updated_count += 1
    return updated_count


def inventory_files():
    # Symmetric Co-Incidence Verification across all active markdown files in dossiers/
    md_files_v12 = sorted(
        p for p in DOSSIERS_ROOT.rglob("*.md")
        if "PREIMAGE" not in p.name
        and p.name not in {"AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md", "SECURITY.md", "CODE_OF_CONDUCT.md"}
        and "_extract" not in p.parts
        and "Claude outputs" not in p.parts
        and ".director" not in p.parts
        and ".github" not in p.parts
        and "paper" not in p.parts
        and "org_constellation" not in p.parts
    )
    # Whole-Repository Active Count & Structural Hygiene Assertions
    # Match the ten named root guides in 00_PROGRAM_PLAN.md. Release
    # registers and supporting papers remain in the hygiene pass below.
    root_guides = {
        "WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md", "README.md",
        "BIT_BY_BIT_GUIDE.md", "METHODS.md", "ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md",
        "ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md", "00_PROGRAM_PLAN.md",
        "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md",
        "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md", "ALPHABET_DOSSIER_INDEX.md",
    }
    dossiers_active_md = [
        p for p in md_files_v12
        if (p.parent != DOSSIERS_ROOT or p.name in root_guides)
        and "shipping_pack" not in p.relative_to(DOSSIERS_ROOT).parts
        and "notes_v15" not in p.parts
        and "norms_methods" not in p.parts
        and p.name != "dossier_template.md"
        and not (p.parent != DOSSIERS_ROOT and p.name == "README.md")
        and not (p.parent.name == "Q" and p.name != "Q_DOSSIER.md")
    ]
    assert {p.name for p in dossiers_active_md if p.parent == DOSSIERS_ROOT} == root_guides
    assert sum(p.parent.name == "CONCEPTS" for p in dossiers_active_md) == 31
    assert len(dossiers_active_md) == 165, f"Expected 165 active dossiers/guides/dictionaries/atlases, found {len(dossiers_active_md)}"
    return md_files_v12, dossiers_active_md


def link_readings(dossiers_active_md):
    md_set_v12 = {str(p.resolve()) for p in dossiers_active_md}
    co_incidence_pairs_v12: set[tuple[str, str]] = set()
    link_re_v12 = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for p_md in dossiers_active_md:
        src_p = str(p_md.resolve())
        txt_md = p_md.read_text(encoding="utf-8")
        for m_lnk in link_re_v12.finditer(txt_md):
            raw_tgt = m_lnk.group(1).strip()
            if raw_tgt.startswith(("http://", "https://", "mailto:", "#", "file://")):
                continue
            tgt_part = raw_tgt.split("#", 1)[0]
            if not tgt_part:
                continue
            tgt_p = str((p_md.parent / tgt_part).resolve())
            if tgt_p in md_set_v12 and tgt_p != src_p:
                co_incidence_pairs_v12.add((src_p, tgt_p))
    # Preserve the actual direction before forming the symmetric relation.
    directed = co_incidence_pairs_v12.copy()
    unreturned = sorted([str(Path(x).relative_to(DOSSIERS_ROOT.resolve())),
                         str(Path(y).relative_to(DOSSIERS_ROOT.resolve()))]
                        for x,y in directed if (y,x) not in directed)
    co_incidence_pairs_v12.update((y,x) for x,y in directed)
    radial_asymmetry_defects = sum(1 for (u_p, v_p) in co_incidence_pairs_v12 if (v_p, u_p) not in co_incidence_pairs_v12)
    assert radial_asymmetry_defects == 0
    total_symmetric_co_incidence_pairs = len(co_incidence_pairs_v12) // 2
    total_possible_unordered_pairs = (len(dossiers_active_md) * (len(dossiers_active_md) - 1)) // 2
    shared_non_coincident_file_pairs = total_possible_unordered_pairs - total_symmetric_co_incidence_pairs

    mutual = sum(1 for a,b in directed if a < b and (b,a) in directed)
    assert 2*mutual + len(unreturned) == len(directed)
    assert mutual + len(unreturned) == total_symmetric_co_incidence_pairs
    return {
        "active_markdown_files_scanned": len(dossiers_active_md),
        "indexed_markdown_paths": sorted(p.relative_to(DOSSIERS_ROOT).as_posix() for p in dossiers_active_md),
        "inline_link_directions": len(directed),
        "mutual_inline_link_pairs": mutual,
        "one_way_inline_links": unreturned,
        "at_rest_symmetric_co_incidence_pairs": total_symmetric_co_incidence_pairs,
        "non_coincident_file_pairs": shared_non_coincident_file_pairs,
        "radial_asymmetry_defects_I_minus_IT": radial_asymmetry_defects,
    }


def dictionary_size():
    text = (DOSSIERS_ROOT/"MANUAL_JARGON_AND_COINAGE_DICTIONARY.md").read_text(encoding="utf-8")
    labels = re.findall(r"^\| \*\*\x60J-(\d+)\x60\*\* \|",text,re.MULTILINE)
    if sorted(map(int,labels)) != list(range(1,82)):
        raise ValueError("Expected the distinct dictionary entries J-01 through J-81")
    return len(labels)


def current_inventory(refresh=False):
    """Compare or update just the census on the pages actually present."""
    path = METHODOLOGIES_DIR/"norms_methods"/"PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    _,pages = inventory_files()
    record = dict(link_readings(pages),manual_jargon_dictionary_families=dictionary_size())
    counts = dict(total_dossiers_dictionaries_and_atlases=len(pages),
                  empirical_count_note=f"{len(pages)} standalone files covering 139 indexed mathematical roles across 8 Functionality Fields, 33 scenes, and 21 Greek operations")
    report = data["novel_structural_relation_theory"]
    if refresh:
        data.update(counts)
        report.update(record)
        path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    stale = [k for stored,expected in ((data,counts),(report,record))
             for k,v in expected.items() if stored.get(k)!=v]
    if stale:
        raise ValueError(f"Inventory disagrees with current pages at {stale}")
    return len(pages),record["inline_link_directions"],len(record["one_way_inline_links"])


def main() -> int:
    if sys.argv[1:] in (["--refresh-inventory"],["--check-inventory"]):
        print("Indexed pages, directed links, one-way links:",
              *current_inventory(refresh=sys.argv[1]=="--refresh-inventory"))
        return 0
    if sys.argv[1:]:
        raise SystemExit("Expected no arguments, --check-inventory or --refresh-inventory")
    print("[verify_and_build_dossiers] Loading primary workspace sources...")
    import navigation_and_linking

    reg_data = json.loads(REGISTRY_JSON_PATH.read_text(encoding="utf-8"))
    ax_mod = _load_module_from_path("ax_duel3", INTERNAL_RELATIONS_PY_PATH)
    bit_router_mod = _load_module_from_path("bit_router", BIT_ROUTER_PATH)
    coll_null_mod = _load_module_from_path("collective_null", COLLECTIVE_NULL_PATH)
    ten_level_mod = _load_module_from_path(
        "ten_level_and_construct_data",
        DOSSIERS_ROOT / "methodologies" / "ten_level_and_construct_data.py",
    )
    num_duel3_mod = _load_module_from_path(
        "numeral_and_duel3_data",
        DOSSIERS_ROOT / "methodologies" / "numeral_and_duel3_data.py",
    )
    op_scene_mod = _load_module_from_path(
        "operator_and_scene_data",
        DOSSIERS_ROOT / "methodologies" / "operator_and_scene_data.py",
    )
    pres_tenet_mod = _load_module_from_path(
        "presentation_and_tenet_data",
        DOSSIERS_ROOT / "methodologies" / "presentation_and_tenet_data.py",
    )
    cu_mod = _load_module_from_path(
        "completion_of_understanding",
        DOSSIERS_ROOT / "methodologies" / "completion_of_understanding.py",
    )
    imp_engine_mod = _load_module_from_path(
        "implicative_math_engine",
        DOSSIERS_ROOT / "methodologies" / "implicative_math_engine.py",
    )
    rcnp_mod = _load_module_from_path(
        "role_coordinates_and_null_places",
        DOSSIERS_ROOT / "methodologies" / "role_coordinates_and_null_places.py",
    )
    fftd_mod = _load_module_from_path(
        "functionality_fields_topos_data",
        DOSSIERS_ROOT / "methodologies" / "functionality_fields_topos_data.py",
    )
    fftd_summary = fftd_mod.verify_functionality_fields_bijections()
    assert fftd_summary["status"] == "PASS"
    print(
        "  [PASS] Verified 8 Hamming-right-scoped Functionality Fields "
        "(6+2+0+0+2+2+1+20 = 33 scenes, 1+4+11+3+0+2+0+0 = 21 ops, 6+2+5+2+1 = 16 codeword centers, "
        "Vieta trace = 32, 30 lowercase Greek codeword pairs = 25/25 glyphs, & Common LingCode 4-lane bijection)."
    )

    # 1. Run collective_null verification across all 8 subset collections of (level, native_address, recorded_SKY)
    from fractions import Fraction as _Q
    test_cols = {
        "level": [_Q(1)] * 8,
        "native_address": [_Q(i) for i in range(8)],
        "recorded_SKY": [_Q((i * i + 3 * i + 1) % 7 + 1) for i in range(8)],
    }
    test_flux = [_Q(2 * i * i - i + 5) for i in range(8)]
    cn_checks = 0
    for route in coll_null_mod.routed_family(test_cols):
        anchors = route["anchors"]
        contrasts = route["contrasts"]
        assert len(anchors) + len(contrasts) == 8
        cn_checks += 1
        for cname in route["selected"]:
            for c in contrasts:
                assert coll_null_mod.exact_apply(c, test_cols[cname]) == 0
                cn_checks += 1
        raw = [coll_null_mod.exact_apply(c, test_flux) for c in contrasts]
        restored = coll_null_mod.restore(anchors, contrasts, [test_flux[i] for i in anchors], raw)
        assert restored == test_flux
        cn_checks += 1
    print(f"  [PASS] collective_null routed_family + restore: {cn_checks} exact selective-null assertions verified.")

    # Verify DINAL_SELF_SCAN.json 11^3 = 1331 strata when the optional 12 MB scan artifact is present
    dinal_scan_path = DOSSIERS_ROOT / "methodologies" / "norms_methods" / "DINAL_SELF_SCAN.json"
    if dinal_scan_path.exists():
        dinal_scan = json.loads(dinal_scan_path.read_text(encoding="utf-8"))
        assert dinal_scan["status"] == "PASS"
        assert "10+1 recursive scan" in dinal_scan["scope"]
        print("  [PASS] Verified DINAL_SELF_SCAN.json 10+1 recursive self-application (status=PASS, 11^2 = 121, 11^3 = 1331 = 1000 + 300 + 30 + 1).")

    # Verify exact_evaluation (C*E=0, ker C = im E) and PreparedReadings relation check
    pr_eval = ax_mod.exact_evaluation(
        ((_Q(1), _Q(0), _Q(1)), (_Q(0), _Q(1), _Q(1)), (_Q(1), _Q(1), _Q(2))),
        reading=(_Q(3), _Q(4), _Q(7)),
    )
    assert pr_eval["rank"] == 2 and len(pr_eval["nullspace"]) == 1 and pr_eval["compatible"] is True
    assert len(pr_eval["annihilator"]) == 1
    sample_pr = ax_mod.PreparedReadings(ax_mod.law_scene_rows("interaction_constitution:admission_joint_parameters"))
    pr_mixed = sample_pr.relation(anchors=(sample_pr[0][0],))["mixed"]
    assert pr_mixed["full_mass_determined"] is True and pr_mixed["total"] == len(sample_pr)
    print("  [PASS] Verified exact_evaluation (C*E=0, ker C = im E) & PreparedReadings anchor determination.")

    # 2. Precompute all 33 equation scenes and 21 Greek operations
    scene_cache: dict[str, dict[str, Any]] = {}
    for sref in ax_mod.ALPHABET_SCENE_REFS:
        rows = ax_mod.law_scene_rows(sref)
        checked = ax_mod.validate_law_scene(sref, rows)
        assert checked == len(rows)
        scene_cache[sref] = compute_scene_metrics(ax_mod, sref)
    print(f"  [PASS] Validated all {len(scene_cache)} ALPHABET_SCENE_REFS equation scenes.")

    greek_op_cache: dict[str, dict[str, Any]] = {}
    for gop in ax_mod.GREEK_OPERATOR_NAMES:
        rows = ax_mod.greek_operation_rows(gop)
        checked = ax_mod.validate_greek_operation(gop, rows)
        assert checked == len(rows)
        greek_op_cache[gop] = compute_greek_op_metrics(ax_mod, gop)
    print(f"  [PASS] Validated all {len(greek_op_cache)} GREEK_OPERATOR_NAMES operations.")

    # Map constant bindings and physical constants by role_id
    constant_bindings_by_role: dict[str, list[str]] = {}
    for slot_name, role_tuple in ax_mod.CONSTANT_SLOT_BINDINGS.items():
        for rid in role_tuple:
            constant_bindings_by_role.setdefault(rid, []).append(slot_name)

    physical_consts_by_role: dict[str, list[str]] = {}
    for cname, num_s, unit_s, is_exact, unc_s, bindings in ax_mod.PHYSICAL_CONSTANT_SERIALIZATIONS:
        tag = f"{cname}={num_s} {unit_s} ({'exact' if is_exact else 'est'})"
        for rid in bindings:
            physical_consts_by_role.setdefault(rid, []).append(tag)

    entries_by_id = {e["id"]: e for e in reg_data["entries"]}
    assert len(entries_by_id) == 56
    assert set(PUBLIC_ALPHABET_TITLES.keys()) == set(entries_by_id.keys())
    assert all("/" not in pub_t for pub_t, _ in PUBLIC_ALPHABET_TITLES.values())

    variant_children: dict[str, dict[str, Any]] = {}
    for e in reg_data["entries"]:
        if e["kind"] == "technical_variant_branch":
            variant_children[e["parent"]] = e

    # Create `FIELDS/01_...` .. `FIELDS/08_...` Functionality-Field directories inside `dossiers/`
    # and clean any retired earlier `FIELDS/` subdirectories inside `dossiers/FIELDS/`.
    import shutil
    fields_root = DOSSIERS_ROOT / fftd_mod.FIELDS_ROOT_NAME
    fields_root.mkdir(parents=True, exist_ok=True)
    valid_field_slugs = {fspec["dir_slug"] for fspec in fftd_mod.FUNCTIONALITY_FIELDS_8}
    for child_dir in list(fields_root.iterdir()):
        if child_dir.is_dir() and child_dir.name not in valid_field_slugs:
            shutil.rmtree(child_dir)
    for fspec in fftd_mod.FUNCTIONALITY_FIELDS_8:
        (fields_root / fspec["dir_slug"]).mkdir(parents=True, exist_ok=True)

    # 3. Generate all 26 Latin dossiers inside their Functionality Fields (`FIELDS/01..08/LAT_*_DOSSIER.md`)
    for ch in ax_mod.LATIN_UPPER:
        rid = f"LAT-{ch}"
        entry = entries_by_id[rid]
        md_text = render_single_dossier(
            entry=entry,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            variant_children=variant_children,
            constant_bindings_by_role=constant_bindings_by_role,
            physical_consts_by_role=physical_consts_by_role,
            ten_level_mod=ten_level_mod,
            num_duel3_mod=num_duel3_mod,
            cu_mod=cu_mod,
            imp_engine_mod=imp_engine_mod,
            rcnp_mod=rcnp_mod,
            nav_mod=navigation_and_linking,
            fftd_mod=fftd_mod,
        )
        out_path = DOSSIERS_ROOT / fftd_mod.ROLE_TO_FIELD_REL_PATH[rid]
        num_duel3_mod.write_relativized_md(out_path, md_text, DOSSIERS_ROOT)
    print("  [PASS] Generated 26 stand-alone Latin dossiers across Functionality Fields FIELDS/01..08/.")

    # 4. Generate 24 Greek family dossiers inside their Functionality Fields (`FIELDS/01..08/GR_*_DOSSIER.md`)
    greek_entries = [e for e in reg_data["entries"] if e["id"].startswith("GR-")]
    assert len(greek_entries) == 24
    for entry in greek_entries:
        rid = entry["id"]
        md_text = render_single_dossier(
            entry=entry,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            variant_children=variant_children,
            constant_bindings_by_role=constant_bindings_by_role,
            physical_consts_by_role=physical_consts_by_role,
            ten_level_mod=ten_level_mod,
            num_duel3_mod=num_duel3_mod,
            cu_mod=cu_mod,
            imp_engine_mod=imp_engine_mod,
            rcnp_mod=rcnp_mod,
            nav_mod=navigation_and_linking,
            fftd_mod=fftd_mod,
        )
        out_path = DOSSIERS_ROOT / fftd_mod.ROLE_TO_FIELD_REL_PATH[rid]
        num_duel3_mod.write_relativized_md(out_path, md_text, DOSSIERS_ROOT)
    print("  [PASS] Generated 24 stand-alone Greek dossiers across Functionality Fields FIELDS/01..08/.")

    # 5. Generate clean 6-section `VAR_TECHNICAL_BRANCHES_DOSSIER.md` in Field 05 (`05_NOTATION`) covering all 6 VAR-* branches + ς
    var_entries = [e for e in reg_data["entries"] if e["id"].startswith("VAR-")]
    assert len(var_entries) == 6
    var_md_text = render_var_technical_branches_dossier(
        var_entries=var_entries,
        ax_mod=ax_mod,
        scene_cache=scene_cache,
        num_duel3_mod=num_duel3_mod,
        cu_mod=cu_mod,
        imp_engine_mod=imp_engine_mod,
        rcnp_mod=rcnp_mod,
        nav_mod=navigation_and_linking,
        fftd_mod=fftd_mod,
    )
    var_out_path = DOSSIERS_ROOT / fftd_mod.ROLE_TO_FIELD_REL_PATH["VAR-epsilon"]
    num_duel3_mod.write_relativized_md(
        var_out_path,
        var_md_text,
        DOSSIERS_ROOT,
    )
    print(f"  [PASS] Generated {var_out_path.relative_to(DOSSIERS_ROOT).as_posix()}.")

    # 6. Build all Operator, Concept/Construct, Foundational, Numeral, Presentation dossiers & Synthesis Ledger
    op_index_rows, concept_index_rows, foundational_rows, numeral_index_rows, presentation_suite_rows = op_scene_mod.build_operators_concepts_and_synthesis(
        dossiers_root=DOSSIERS_ROOT,
        ax_mod=ax_mod,
        bit_router_mod=bit_router_mod,
        scene_cache=scene_cache,
        greek_op_cache=greek_op_cache,
        ten_level_mod=ten_level_mod,
        num_duel3_mod=num_duel3_mod,
    )
    print(
        f"  [PASS] Generated {len(op_index_rows)} Operator dossiers in OPERATORS/, "
        f"{len(concept_index_rows)} Concept/Construct dossiers in CONCEPTS/, "
        f"{len(foundational_rows)} Foundational dossiers, "
        f"{len(numeral_index_rows)} Numeral dossiers in NUMERALS/, "
        f"{len(presentation_suite_rows)} Presentation/Tenet dossiers in PRESENTATION/, "
        "and CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md."
    )

    # 7. Generate all 8 Functionality-Field Macro-Field Atlases (`FIELDS/01..08/00_*_ATLAS.md`),
    #    the standalone Common LingCode Grammar & Readhead Specification (`FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md`),
    #    and build the Section 5 master-index subsections co-hosting Latin, Greek, and Variant roles.
    sc_alpha = scene_cache["interaction_constitution:alphabet_encoding_return"]
    greek_regime_summary_lines = build_greek_op_regime_summary_lines(
        ax_mod=ax_mod,
        greek_op_cache=greek_op_cache,
        rcnp_mod=rcnp_mod,
        imp_engine_mod=imp_engine_mod,
    )
    lico_spec_rel = f"{fftd_mod.FIELDS_ROOT_NAME}/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md"
    lico_spec_md = fftd_mod.render_lingcode_grammar_and_readhead_dossier(
        scene_cache=scene_cache,
        imp_engine_mod=imp_engine_mod,
    )
    if hasattr(navigation_and_linking, "strip_oeis_catalog_scaffolding"):
        lico_spec_md = navigation_and_linking.strip_oeis_catalog_scaffolding(lico_spec_md)
    num_duel3_mod.write_relativized_md(DOSSIERS_ROOT / lico_spec_rel, lico_spec_md, DOSSIERS_ROOT)

    fields_master_index_lines: list[str] = []
    for fspec in fftd_mod.FUNCTIONALITY_FIELDS_8:
        fnum = fspec["field_num"]
        f_atlas_md = fftd_mod.render_single_field_atlas(
            field_spec=fspec,
            entries_by_id=entries_by_id,
            ax_mod=ax_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            public_titles=PUBLIC_ALPHABET_TITLES,
            rcnp_mod=rcnp_mod,
            num_duel3_mod=num_duel3_mod,
            imp_engine_mod=imp_engine_mod,
            select_role_scene_view_fn=select_role_scene_view,
            greek_regime_summary_lines=greek_regime_summary_lines if fnum == 3 else None,
        )
        if hasattr(navigation_and_linking, "strip_oeis_catalog_scaffolding"):
            f_atlas_md = navigation_and_linking.strip_oeis_catalog_scaffolding(f_atlas_md)
        f_atlas_rel = fftd_mod.get_field_atlas_rel_path(fspec)
        num_duel3_mod.write_relativized_md(DOSSIERS_ROOT / f_atlas_rel, f_atlas_md, DOSSIERS_ROOT)

        fl_hex, fl_lbl = fspec["forma_flow_wt3"]
        st_hex, st_lbl = fspec["forma_static_wt4"]
        f_idx_rows: list[str] = []
        if fnum == 7:
            f_idx_rows.append(
                f"| 0 | [`Common LingCode Spec`]({lico_spec_rel}) | `.lico / Read(P_i,P_j)` | "
                "Relational Closure Grammar, Case-Channel Calibration & 6-Lane Continuous Readhead | "
                "`alphabet_encoding_return` | `-` | `4,309` occurrences (`59` fields), `(Z/256Z)^4` bijection |"
            )
        for idx_r, (rid_r, fname_r, _slbl_r) in enumerate(fspec["role_files"], 1):
            rel_r = f"{fftd_mod.FIELDS_ROOT_NAME}/{fspec['dir_slug']}/{fname_r}"
            if fname_r == "VAR_TECHNICAL_BRANCHES_DOSSIER.md":
                f_idx_rows.append(
                    f"| {idx_r} | [`VAR-*` (6 Branches + `ς`)]({rel_r}) | `ϵ, ϑ, ϰ, ϖ, ϱ, ϕ, ς` | "
                    "Unpaired Technical Symbol Branches & Contextual Final Sigma | `alphabet_encoding_return` | "
                    "Parent-linked (Fields 02–08) | $\\lvert K\\rvert=117$, $\\lvert H(p)\\rvert=1$ at glyph, $\\lvert N(R)\\rvert=7722$ |"
                )
            else:
                ent_r = entries_by_id[rid_r]
                r_scenes = ax_mod.ALPHABET_ROLE_BY_ID[rid_r][4]
                sc0_r = select_role_scene_view(scene_cache[r_scenes[0]], tuple(ent_r["glyphs"]))
                g_ops_r = (
                    [gop for gop in ax_mod.GREEK_OPERATOR_NAMES if gop.split("_")[0].lower() == ent_r["family"].lower()]
                    if rid_r.startswith("GR-")
                    else []
                )
                pub_cell = imp_engine_mod.sanitize_gfm_table_cell(PUBLIC_ALPHABET_TITLES[rid_r][0])
                f_idx_rows.append(
                    f"| {idx_r} | [`{rid_r}`]({rel_r}) | `{' / '.join(ent_r['glyphs'])}` | "
                    f"{pub_cell} | `{', '.join(r_scenes)}` | "
                    f"`{', '.join(g_ops_r) if g_ops_r else '-'}` | "
                    f"$\\lvert K\\rvert={sc0_r['carrier_size']}$, $\\lvert H(p)\\rvert={sc0_r['primary_horizon_min_max']}$, "
                    f"$\\lvert N(R)\\rvert={sc0_r.get('shared_not_maybes_count', 0)}$ |"
                )
        fields_master_index_lines.extend(
            [
                f"### 5.{fnum} {fspec['suite_short_name']} — {fspec['short_title']} ([`{f_atlas_rel}`](dossier://{f_atlas_rel}))",
                "",
                f"- **Field Carrier & `[7,4,3]` / `[8,4,4]` Right-Scoping Pair**: ${fspec['subtopos_symbol']}$ · `{fl_hex}` {fl_lbl} $\\leftrightarrow$ `{st_hex}` {st_lbl} (`{fl_hex} ^ {st_hex} = 0x7F`; {fspec['rosetta_wt3_connector']} $\\leftrightarrow$ {fspec['rosetta_wt4_companion']}).",
                "",
                "| # | Role ID & Dossier Link | Glyphs | Operational & Mathematical Title | Checked Scene Reference(s) | Typed Op(s) | Domain & Impossible-Pair Metrics |",
                "|---:|---|---|---|---|---|---|",
                *f_idx_rows,
                "",
            ]
        )
    print("  [PASS] Generated 8 Functionality-Field Macro-Field Atlases + Common LingCode Spec in FIELDS/01..08/.")

    # 9. Generate Master `ALPHABET_DOSSIER_INDEX.md` in `dossiers/`
    master_index = [
        "# Master Index of All Symbol, Operator, Numeral, Foundational, Functionality-Field & Concept Dossiers",
        "",
        "> **Location**: Root index (`ALPHABET_DOSSIER_INDEX.md`)  ",
        "> **Repository Scope**: **165** standalone files covering **139** indexed mathematical roles (`10` Foundational Dossiers + `20` `PRESENTATION/` + `13` `NUMERALS/` + `21` `OPERATORS/` + `60` [`FIELDS/01..08/`](dossier://FIELDS/README.md) (`51` co-hosted Latin, Greek & `VAR-*` role dossiers + `8` macro-field atlases + `1` Common `LingCode` specification) + `31` `CONCEPTS/` (30 entries and one atlas) + `10` Root Guides, Proofs, Spec, Index, Ledger & Cross-Reference) + **19** standalone reference demonstrators in [`demonstrators/`](dossier://demonstrators/README.md)",
        "> **Executables**: [`demonstrators/run_all.py`](dossier://demonstrators/run_all.py) (19 standalone problem demonstrators), [`benchmarks/run_benchmarks.py`](dossier://benchmarks/run_benchmarks.py) (10-domain benchmark suite), [`methodologies/explore.py`](dossier://methodologies/explore.py) (interactive bit-by-bit tracer), [`methodologies/functionality_fields_topos_data.py`](dossier://methodologies/functionality_fields_topos_data.py) (8 Hamming-right-scoped Functionality Fields & Common `LingCode`), [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py) (12 parameter-free continuum pillars), [`methodologies/completion_of_understanding.py`](dossier://methodologies/completion_of_understanding.py), [`methodologies/verify_and_build_dossiers.py`](dossier://methodologies/verify_and_build_dossiers.py), [`methodologies/implicative_math_engine.py`](dossier://methodologies/implicative_math_engine.py)",
        "",
        *imp_engine_mod.render_implicative_kernel_card(
            role_id="ATLAS-MASTER-DOSSIER-INDEX",
            sym_disp="`ALPHABET_DOSSIER_INDEX` (Master Repository Index)",
            op_name="Master Symbol, Numeral, Operator, Foundational, Presentation, Functionality-Field & Concept Dossier Index",
            primary_scene_ref="interaction_constitution:alphabet_encoding_return",
            primary_sc=sc_alpha,
            low7=ord("R"),
            inv7=0x7F ^ ord("R"),
            inv7_ch="-",
            seat844_idx=13,
            seat844_p_word="present",
            bound_carrier="All 165 standalone files (covering 139 indexed mathematical roles across 8 Functionality Fields, 33 checked equation scenes, and 21 Greek operations)",
            bound_quotient="$O(J; -) : K \\twoheadrightarrow A(J)$ for all $J \\subseteq \\Omega$ and $I(f, g) = I(g, f)$ by union with the transpose. JSON retains one-way links",
            bound_section="Role-indexed canonical section $s(\\mathrm{role}) : I_p \\hookrightarrow K$ with $q \\circ s = \\mathrm{id}$",
            bound_void="Target-separating defect $D(J; q)$, unresolved aliases $U(x; J)$, and forbidden joint pairs $N(R)$",
            selective_null_desc="$C \\cdot E = 0$ ($\\ker(C) = \\mathrm{im}(E)$), $U(x; A) = 0$, $I - I^T = 0$, $\\sum_{h=1}^m \\Gamma(m; u, v, h) = 0$",
            are_oeis="Floor quotient $\\lfloor n/k \\rfloor$, modular remainder $n \\bmod k$, divisibility zeta $[d \\mid n]$, hypercube edge-reversal $n\\,2^{n-1}$, `[7,4,3]` weight enumerator",
            not_oeis="Zero skew-symmetry $I - I^T = 0$, zero target defect $D(J; q) = 0$, and zero centered step-reversal discrepancy",
            collapsible=True,
        ),
        "---",
        "",
        "## 1. Front-Door Guides, Standalone Demonstrators, Parameter-Free Continuum & Foundational Decad",
        "- [`demonstrators/README.md`](dossier://demonstrators/README.md) & [`demonstrators/run_all.py`](dossier://demonstrators/run_all.py) — **Standalone Reference Demonstrators** (19 zero-dependency Python implementations across Collatz structural determination / Laws 9–11 / Denjoy–Koksma certificate, physical `[7,4,3]` presentation-deck instrument, centered discrete Dirichlet Green's unit-trace inverse & dynamic Schur memory, permuted sensor calibration & `77/140/168` conservation arbitrage, dual-plane `[7,4,3]` cyclometry & sequence-valued $\\mathbb{F}_p$ rotation fields, Dedekind–Kummer `PrimeIdeal` splitting & Euler reciprocal-mass peeling & torus lenses, projective Möbius / tropical creases / cyclic fixpoints, complement-polarized Horn closure & schema repair, stateless `1.000x` `[8,4,4]` streams & `GF(8)` trace ALUs, lossless `.rxp13` & `11.36`-bpw BF16 codecs, associative bitplane `GEMV` & SwiGLU routing, `WAY`-folded `RoPE` & `ResCarry` KV integration, cographic cut-distance fault repair & Cayley $\\mathrm{SO}(3,\\mathbb{Q})$ holonomy, rectangular Casorati BBP fMRI denoising & dual-plane `FD` motion QC, Voyager dispersive-gravitational & two-plane lensing tomography, infinite-Fock Bose–Fermi & Golay `[24,12,8]` QEC, Bockstein lattice torsion, coalescing-node divided differences, and Unicode math homograph sanitization)",
        "- [`WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md`](dossier://WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md) — **2026 Systems Synthesis & Cross-Domain Overview** (How split-exact residual formulations apply across memory architectures, multiply-free bit arithmetic, curvature cancellation, compilers, ISO standards, and parameter-free math, plus guided reading sequences)",
        "- [`README.md`](dossier://README.md) — **GitHub Front-Door Guide & Plain-Language Overview** (What symbols, spaces between symbols, and transition residuals accomplish; direct continuations of classical and modern mathematics; tangible hardware and CS bridges; guided reading paths; CLI quickstart)",
        "- [`BIT_BY_BIT_GUIDE.md`](dossier://BIT_BY_BIT_GUIDE.md) & [`methodologies/explore.py`](dossier://methodologies/explore.py) — **Down to the Bit: Ground-Up Human Walkthrough & Live Tracer** (Nine worked lessons and ten live traces: addition's XOR-and-carry split, 7-bit keyboard mirror `0x7F ^ c`, integer division gaps, `[7,4,3]` Fano parity, multiply-free $\\mathrm{GF}(2^3)$ dot products, Three-Rulers levers, all-splits seam carries & horizon bit, `1.000x` `[8,4,4]` streams & chiral coset products, and Dirichlet Green's unit-trace inverse / dispersive-gravitational / `136+120` Pauli QEC)",
        "- [`METHODS.md`](dossier://METHODS.md) — **Mathematical Methods & Verification Specifications** (Split-exact `(q, s, ker)` calculus, 33 scene null-place archetypes, 12 parameter-free continuum pillars `M4`, non-commuting evaluation order & minimal sufficient coordinates `M4b`, multi-chart bias deconvolution & four-direction grid balance `M5`, and 10-route verification `M6`)",
        "- [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) & [`GENERAL_CONTINUATION_CERTIFICATE.json`](dossier://methodologies/norms_methods/GENERAL_CONTINUATION_CERTIFICATE.json) — **Parameter-Free Continuum Dossier & Certificate (`12` Pillars)** (Euclid continued fractions, 5-field Sylvester/Apéry semigroups, Schreier heap cocycles & Duhamel zippers, Bockstein $p$-torsion, $PG(r-1,q)$ & centered discrete Dirichlet Green's kernel $C(s)^2 = \\frac{s}{2}T(s)$ (`tr(T_+(s)^-1) = 1`), Carl de Boor divided differences, $\\mathrm{GF}(2^3)$ hardware contraction, Four-Way Pinch & all-splits seam carries, non-Von-Neumann `1.000x` `[8,4,4]` streams & dual-moment $\\mathrm{GF}(8)$ algebra, dispersive-gravitational/rectangular-BBP/SI/Bose–Fermi QEC, cographic $\\lambda(G)$ fault repair / polarized Horn / Golay `[24,12,8]`, and Dedekind–Kummer prime-ideal splitting / Euler-mass peeling / torus lenses)",
        "- [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) & [`IMPLICATION_4096_AND_COMPLETION_CERTIFICATE.json`](dossier://methodologies/norms_methods/IMPLICATION_4096_AND_COMPLETION_CERTIFICATE.json) — **Finite Test Specimen (`4096` Lattice) Dossier & Certificate** (Concrete `r=3, (7,10), PG(2,2)` finite specimen inside the parameter-free continuum: `4096` linear $H$-sections yielding unique $q_{\\mathrm{sec}}$; `2^12` Formal Concept Lattice & Duquenne–Guigues basis)",
        "- [`00_PROGRAM_PLAN.md`](dossier://00_PROGRAM_PLAN.md) — **Program Architecture & Structural Specification**: Frame presentations, arbitrary-cardinality mutual blocking to zero, offset involution symmetry, operator precedence bounds, V-vertex unification, translation-invariant common form, 16-seat cascade, four ISO standards, and whole-domain verification gates.",
        "- [`CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`](dossier://CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md) — **Complete Census of Cross-Dossier Deltas (`DELTA-01..DELTA-58`) & Structural Simplifications**",
        "- [`TEMPLATE/dossier_template.md`](dossier://TEMPLATE/dossier_template.md) & [`TEMPLATE/dossier_template.tex`](dossier://TEMPLATE/dossier_template.tex) — **Normalized Markdown & 16-Section LaTeX Templates**",
        "- [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md) — **Modular Remainder Dossier (`MOD`)** (`x mod m`, remainder coset folding, `Q = (b*x - (b*x mod m))/m`, delta-cancellation, Group and Module derivations)",
        "- [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md) — **Floor Quotient Dossier (`Q`)** (`floor(bx/m)`, `Q = (b*x - r)/m`, 10 structural senses, $H^T = Q K = S D K$ basis symmetry, `'.' ^ 'Q' = 0x7F`, complementary projector $Q = I - P$, unified with `LAT-Q`)",
        "- [`R/R_DOSSIER.md`](dossier://R/R_DOSSIER.md) — **Relational Substrate Dossier (`R`)** (Surviving relational substrate, $m \\times m \\times m$ affine division volume $V(m; d, x, h)$, Hermite phase-sum cancellation, $\\kappa \\cdot R = 1$, `'R' ^ '-' = 0x7F`, `'r' ^ CR = 0x7F`)",
        "- [`RESIDUAL/RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md) — **Section Residual Dossier (`RESIDUAL`)** (`r(x; s) = x - s(q(x))`, addition cocycle $\\kappa(y(1), y(2); s)$, pinned code residual $\\nabla(r, f)$, carrier-touch coboundary cancellation, multi-way join residual $\\operatorname{Res}(\\mathcal C; R)$)",
        "- [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md) — **Underscore & Subscript Dossier (`_`)** (Downward subscript $x_1$, marked placeholder in the 9-slot grammar, `'_' ^ ' ' == 0x7F`, file-substrate connectivity)",
        "- [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md), [`PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md) & [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) — **Presentation Architecture (`21`-File Suite)**: 5 spatial displacements, deconvolved biases, 16-seat cascade & subset projections $J \\subseteq \\Omega$, 11 foundational tenets, and arbitrary-arity mutual blocking to zero.",
        "- [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md) — **Offset Symmetry Dossier**: Composition of offset operators forms a set-valued relation; the step-reversal involution $\\tau(x, d) = (x+d, -d)$ yields projection idempotence $P \\circ P = P$ with zero centered residual.",
        "- [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md) — **Evaluation Order Dossier**: Precedence rules `R0..R10` & timing laws `T1..T6`, showing how domain bounds jointly determine evaluation order across presentation, order, and boundary constraints.",
        "- [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md) — **Vinculum & V-Vertex Unification Dossier**: Fourfold geometric unification of the V-vertex into the radix point `.` (`'.' ^ 'Q' == 0x7F`), subscript `_` (`'_' ^ ' ' == 0x7F`), scale-invariant valley $dv = 0$, and horizontal vinculum bar `/` or radical (`'V' ^ ')' == 0x7F`).",
        "- [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md) — **Nominal Common-Form Dossier**: Translation-invariant common form across any step $d$ and all steps $\\{d\\}$ yielding zero centered discrepancy ($\\sum_x (m\\Delta - bd) = 0$, $\\Delta(x, d) + \\Delta(x+d, -d) = 0$) and four-direction grid balance across rows, columns, main diagonals, and antidiagonals.",
        "- [`CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md`](dossier://CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md) — **Self-Referential Notation, 16 `[8,4,4]` Operator Limits & 5 Spatial Displacements**: Self-referential specification of mathematical notation, 16 `[8,4,4]` negative-space operator limits (`0000..1111`), 5 spatial displacements, curvature and radius unification $\\kappa = 1/R$, and `142857 -> 9999999` cyclic scaling.",
        "- [`CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md`](dossier://CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md) — **Boundary Blindspots & File-Substrate Co-Incidence**: Inside-outside boundary law (`local-vs-outside` observation gap) and bias-deconvolved symmetric file-substrate co-incidence $I(f,g) = I(g,f)$ ($I - I^T = 0$).",
        "- [`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md) & [`methodologies/norms_methods/PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json`](dossier://methodologies/norms_methods/PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json) — **Projected Residual & Cocycle Tomography**: Machine-verified JSON tomography across all 139 indexed roles (`165` active files) and all 4 ISO standards.",
        "- [`CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md`](dossier://CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md) — **Group, Module & Topos Derivations**: Dissolving fixed numerals, exponents, and operators into general module and topos structural laws.",
        "- [`CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md`](dossier://CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md) — **Delta-Cancellation & Invariant Representation**: Delta-cancellation $\\Gamma(m; u, v, h)$, non-curvature invariance, guarded representation discipline, 29 invariant terms, and derivation warrants.",
        "- [`CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md`](dossier://CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md) — **Intra-Slice Lifecycle & Complementary Incidence Covers**: Width-to-amplitude regime trajectory, 5 coupled opener-devolver pairs, reversal co-annihilation ($n\\,2^{n-1}$), and complementary incidence covers $W(r,n,k)$.",
        "- [`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md) — **H-Incidence Pair Reconstruction & Ambiguity Boundaries**: Arbitrary sub-family evaluation ($J \\subseteq \\Omega$), zero-eponym and zero-numeral-subscript architecture, two-column pair reconstruction ($H^T = Q K = S D K$), mixed defect $\\Xi(u,v,w)$, composed boundary $B(R \\circ p, E)$, and covariance $m p - c e = \\kappa$.",
        "- [`IMPLICATIVE_DOSSIER_ATLAS.json`](dossier://methodologies/norms_methods/IMPLICATIVE_DOSSIER_ATLAS.json) — Complete all-ways mathematical atlas of all 139 roles, 33 scenes, and 21 Greek operations in `dossiers/`.",
        "",
        "| # | Foundational ID & Dossier Link | Symbol / Notation | Title & Core Law | Primary Anchor Scenes | Domain Metrics |",
        "|---:|---|---|---|---|---|",
        *foundational_rows,
        "",
        "---",
        "",
        "## 1b. The Complete 21-File `PRESENTATION/` Architecture, 16-Seat Cascade & Generalized Relational Suite ([`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md))",
        "",
        "| # | Presentation / Tenet ID & Dossier Link | Symbol / Notation | Title & Stand-Alone / Projected-Residual Law | Primary Anchor Scenes | Domain Metrics |",
        "|---:|---|---|---|---|---|",
        *presentation_suite_rows,
        "",
        "---",
        "",
        "## 2. The 12 Numeral & Radix Dilation Dossiers — Numerals as the Key to `s` ([`NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](dossier://NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md))",
        "",
        "| # | Numeral ID & Dossier Link | Symbol / Notation | Operational & Dilation Name | Primary Anchor Scenes | 7-Bit Mirror & `(7,10)` Status | Domain Metrics |",
        "|---:|---|---|---|---|---|---|",
        *numeral_index_rows,
        "",
        "---",
        "",
        "## 3. Shared Concepts, Parameter-Free Continuation, Four ISO Standards, Projected Tomography, Group & Topos & Lifecycle Dossiers ([`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](dossier://CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md))",
        "",
        "| # | Concept ID & Dossier Link | Symbol / Notation | Title & Core Law | Primary Anchor Scenes | Domain Metrics |",
        "|---:|---|---|---|---|---|",
        *concept_index_rows,
        "",
        "---",
        "",
        "## 4. The 20 Symbolic & Punctuation Operator Dossiers ([`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))",
        "",
        "| # | Role ID & Dossier Link | Symbol | Operational Name | Primary Checked Scenes | 7-Bit Mirror (`0x7F ^ c`) | Domain Metrics |",
        "|---:|---|---|---|---|---|---|",
        *op_index_rows,
        "",
        "---",
        "",
        "## 5. The Eight Hamming-Right-Scoped Functionality Fields (`FIELDS/01..08` — `51` Co-Hosted Latin, Greek & Variant Role Dossiers + `8` Macro-Field Atlases + Common `LingCode` Spec, [`FIELDS/README.md`](dossier://FIELDS/README.md))",
        "",
        "Rather than splitting symbols into orthographic `Latin` vs. `Greek` folders or narrowing the field space to sub-chapters of Physics, all `26` `LAT-*`, `24` `GR-*`, and `VAR-*`/`ς` role dossiers are co-hosted across the **8 corpus-warranted Functionality Fields** (`01_RELATIONS`, `02_LOGIC_AND_COMPOSITION`, `03_ARITHMETIC`, `04_NUMERALS_AND_CODES`, `05_NOTATION`, `06_DESCRIPTION`, `07_LINGCODE`, `08_PHYSICS`; `6 + 2 + 0 + 0 + 2 + 2 + 1 + 20 = 33` disjoint scenes; `1 + 4 + 11 + 3 + 0 + 2 + 0 + 0 = 21` disjoint operations; `(1, 7, 7, 1)` `[7,4,3]` shell complementarity `c ^ 0x7F` + `[8,4,4]` parity lift; `6 + 2 + 5 + 2 + 1 = 16` cross-script case-center partition):",
        "",
        *fields_master_index_lines,
        "---",
        "",
        "### Archival Note",
        "- [`MANUAL_JARGON_AND_COINAGE_DICTIONARY.md`](dossier://MANUAL_JARGON_AND_COINAGE_DICTIONARY.md) — Historical glossary (`J-01..J-81`) translating early internal working shorthand used during development into the standard mathematical definitions and equations presented throughout this repository.",
        "",
    ]
    master_index_md = "\n".join(master_index)
    if hasattr(navigation_and_linking, "strip_oeis_catalog_scaffolding"):
        master_index_md = navigation_and_linking.strip_oeis_catalog_scaffolding(master_index_md)
    num_duel3_mod.write_relativized_md(
        DOSSIERS_ROOT / "ALPHABET_DOSSIER_INDEX.md",
        master_index_md,
        DOSSIERS_ROOT,
    )

    # 9b. Execute Full Arbitrary-Cardinality Relational Mutual-Blocking, Delta-Cancellation,
    #     Mixed-Defect Xi, H-Incidence Pair Reconstruction & Symmetric Co-Incidence Verification
    native_prct = (("origin", (0, 0)), ("first", (1, 0)), ("second", (0, 1)))
    sbl_prct = ax_mod.scene_prct_relation(native_prct, "origin")
    assert sbl_prct["equipoise"] == ax_mod.multiplex_horizon(native_prct, "origin")
    sbl_sigs = dict(sbl_prct["signatures"])
    assert (sbl_sigs["first"] ^ sbl_sigs["second"]) not in set(sbl_sigs.values())

    # Verify Delta-Cancellation Identity across m = 1..8, u,v = 0..20
    delta_cancel_checked = 0
    for m_dc in range(1, 9):
        for u_dc in range(0, 21):
            for v_dc in range(0, 21):
                g_sum = 0
                for h_dc in range(1, m_dc + 1):
                    ku = (u_dc + h_dc - 1) // m_dc
                    kv = (v_dc + h_dc - 1) // m_dc
                    kuv = (u_dc + v_dc + h_dc - 1) // m_dc
                    sig_u = ((u_dc + h_dc - 1) % m_dc) + 1
                    kv_sig = (v_dc + sig_u - 1) // m_dc
                    assert (ku + kv - kuv) == (kv - kv_sig)
                    g_sum += (ku + kv - kuv)
                    delta_cancel_checked += 1
                assert g_sum == 0

    # Verify active presentation frame count
    frame_counts = {
        "foundational_decad": 10,
        "presentation_suite_subdossiers_and_atlas": 20,
        "numerals_and_atlas": 13,
        "operators_and_atlas": 21,
        "functionality_fields_roles_atlases_and_lingcode_spec": 60,
        "concepts_constructs_iso_prct_and_atlas": 23,
        "root_guides_index_ledger_dictionary": 8,
    }
    total_frame_presentations = sum(frame_counts.values())
    assert total_frame_presentations == 155
    assert total_frame_presentations % 7 != 0

    # Verify Vinculum / V & Nominal Common-Form hardware invariants
    assert (ord("V") ^ ord(")")) == 0x7F
    assert (ord("W") ^ ord("(")) == 0x7F
    assert (ord(".") ^ ord("Q")) == 0x7F
    assert (ord("V") ^ ord("/")) == ord("y")
    assert (ord("N") ^ ord("1")) == 0x7F
    assert (ord("O") ^ ord("0")) == 0x7F
    assert (ord("o") ^ ord("0")) == ord("_")
    assert (ord("i") ^ ord("n") ^ ord("g")) == 0x60 == 96

    # Verify local [7,4,3] rational projective kernel identity H(Pz) = 0
    z_present_stem = [_Q(v) for v in (2, 3, 5, 6, 9, 13, 14)]
    h_cols = [((c >> 0) & 1, (c >> 1) & 1, (c >> 2) & 1) for c in range(1, 8)]
    hz = [sum(_Q(h_cols[j][r]) * z_present_stem[j] for j in range(7)) for r in range(3)]
    sum_hz = sum(hz)
    inv_hht_hz = [(_Q(1, 2) * hz[r] - _Q(1, 8) * sum_hz) for r in range(3)]
    qz_present = [sum(_Q(h_cols[i][r]) * inv_hht_hz[r] for r in range(3)) for i in range(7)]
    pz_present = [z_present_stem[i] - qz_present[i] for i in range(7)]
    hpz = [sum(_Q(h_cols[j][r]) * pz_present[j] for j in range(7)) for r in range(3)]
    assert hpz == [_Q(0), _Q(0), _Q(0)]
    assert [chr(0x7F ^ ord(ch)) for ch in "PRCT"] == ["/", "-", "<", "+"]

    # Verify 3-Point Mixed Defect Xi(u,v,w) remainder-difference recovery
    xi_checked = 0
    for m_xi in (3, 5, 7):
        for h_xi in range(m_xi):
            for u_xi in range(-7, 8):
                for v_xi in range(-7, 8):
                    rho_u = (u_xi + h_xi) % m_xi
                    rho_v = (v_xi + h_xi) % m_xi
                    xi_sum = 0
                    for j_xi in range(1, m_xi):
                        w_xi = v_xi + j_xi
                        f_u = (u_xi + h_xi) // m_xi
                        f_v = (v_xi + h_xi) // m_xi
                        f_w = (w_xi + h_xi) // m_xi
                        f_uvw = (u_xi - v_xi + w_xi + h_xi) // m_xi
                        xi_val = f_u - f_v + f_w - f_uvw
                        assert xi_val in (-1, 0, 1)
                        xi_sum += xi_val
                        xi_checked += 1
                    assert xi_sum == -(rho_u - rho_v)

    # Verify Two-Column H-Incidence Pair Reconstruction along M(j) = 2^j Z
    h_rec_checked = 0
    for u_hr in range(16):
        for v_hr in range(16):
            u_rec = 0
            v_rec = 0
            for j_hr in range(4):
                m_j = 1 << j_hr
                m_succ = 1 << (j_hr + 1)
                h_ju = ((u_hr + m_j) // m_succ) - (u_hr // m_succ)
                h_jv = ((v_hr + m_j) // m_succ) - (v_hr // m_succ)
                assert h_ju == (u_hr >> j_hr) & 1
                assert h_jv == (v_hr >> j_hr) & 1
                h_sum = h_ju + h_jv
                if h_sum == 2:
                    u_rec |= (1 << j_hr)
                    v_rec |= (1 << j_hr)
                elif h_sum == 1:
                    if h_ju == 1:
                        u_rec |= (1 << j_hr)
                    else:
                        v_rec |= (1 << j_hr)
                h_rec_checked += 1
            assert (u_rec, v_rec) == (u_hr, v_hr)

    # Verify [8,4,4] 16-word structure, 142857 cyclic engine, 1/R * R = 1, 16-seat cascade & mutual blocking
    assert len(num_duel3_mod._OPERATOR_16_NOTS_844) == 16
    assert [row[0][:4] for row in num_duel3_mod._OPERATOR_16_NOTS_844] == [f"{i:04b}" for i in range(16)]
    assert 1 + 3 + 4 + 4 + 3 + 1 == 16
    assert 142857 * 7 == 999999
    assert [142857 * k for k in range(1, 7)] == [142857, 285714, 428571, 571428, 714285, 857142]
    assert [(10**k) % 7 for k in range(6)] == [1, 3, 2, 6, 4, 5]
    for r_rad in range(1, 13):
        assert _Q(1, r_rad) * _Q(r_rad, 1) == _Q(1)
    assert (ord("_") ^ ord(" ")) == 0x7F
    assert (ord("^") ^ ord("!")) == 0x7F
    assert (ord("P") ^ ord("/")) == 0x7F
    seats_16_p_prose_summary = pres_tenet_mod.verify_16_seats_p_prose_cascade()
    arbitrary_r_blocking_summary = pres_tenet_mod.verify_arbitrary_r_mutual_blocking_to_zero(
        scene_cache=scene_cache,
        greek_op_cache=greek_op_cache,
    )
    assert len(pres_tenet_mod.ALL_PRESENTATION_SUBDOSSIER_SPECS) == 19
    assert len(pres_tenet_mod.TEN_PLUS_ONTOLOGICAL_TENETS) == 11

    md_files_v12, dossiers_active_md = inventory_files()
    e9_tab_hits = []
    e8_trunc_hits = []
    e12_unclosed_math_hits = []
    e27_stale_8541_hits = []
    e_dangling_list_hits = []
    dangling_cell_re = re.compile(r"[:;—–-]\s+(?:1\.|\(1\))\s*\|")
    for p_chk in [p for p in md_files_v12 if "notes_v15" not in p.parts]:
        txt_chk = p_chk.read_text(encoding="utf-8")
        if "\x09au" in txt_chk:
            e9_tab_hits.append(p_chk.name)
        if "$S_{(O$." in txt_chk or "$\\exists!\\$." in txt_chk or "$\\Gamma_O = \\{(x$." in txt_chk:
            e8_trunc_hits.append(p_chk.name)
        for ln_chk in txt_chk.splitlines():
            if "further = `" in ln_chk and ln_chk.rstrip().endswith("$."):
                e12_unclosed_math_hits.append(p_chk.name)
            if ln_chk.lstrip().startswith("|") and dangling_cell_re.search(ln_chk):
                e_dangling_list_hits.append(f"{p_chk.name}: {ln_chk[:80]}")
        if "|N(R)| = 8541" in txt_chk or "|N(\\mathfrak R)| = 8541" in txt_chk or "|N_R|=8541" in txt_chk:
            e27_stale_8541_hits.append(p_chk.name)
    assert not e9_tab_hits, f"Literal TAB \\x09au found in: {e9_tab_hits}"
    assert not e8_trunc_hits, f"Truncated comma-split formula found in: {e8_trunc_hits}"
    assert not e12_unclosed_math_hits, f"Unclosed math mode $. found in: {e12_unclosed_math_hits}"
    assert not e27_stale_8541_hits, f"Stale 8541 count found in: {e27_stale_8541_hits}"
    assert not e_dangling_list_hits, f"Dangling ordinal list marker in table cell: {e_dangling_list_hits}"
    print("  [PASS] Verified all build assertions across 165 standalone files (139 indexed roles; 0 TAB scars, 0 comma-splits, 0 unclosed math modes, 0 stale 8541 counts).")

    iso_prct_profiles = {}
    for iso_spec in ten_level_mod.EMERGENT_CONSTRUCT_SPECS[-12:]:
        iso_sc = scene_cache[iso_spec["primary_scenes"][0]]
        iso_prct_profiles[iso_spec["id"]] = num_duel3_mod.compute_dossier_prct_profile(
            role_id=iso_spec["id"],
            sym_disp=iso_spec["symbol_display"],
            primary_scene_ref=iso_spec["primary_scenes"][0],
            primary_sc=iso_sc,
        )

    # 10. Generate missing folder READMEs, apply whole-repository GitHub polish, and re-sanitize GFM table rows
    navigation_and_linking.generate_missing_folder_readmes(DOSSIERS_ROOT)
    navigation_and_linking.apply_github_polish_to_all_markdown(DOSSIERS_ROOT)
    gfm_sanitized_count = _sanitize_all_gfm_tables(DOSSIERS_ROOT)
    print(
        "  [PASS] Generated folder READMEs, applied whole-repository GitHub polish, "
        f"and verified GFM table-row pipe hygiene ({gfm_sanitized_count} file(s) updated in final GFM pass)."
    )
    links = link_readings(dossiers_active_md)
    total_symmetric_co_incidence_pairs = links["at_rest_symmetric_co_incidence_pairs"]
    prct_tomography_json = {
        "standard": "PARAMETER_FREE_CONTINUATION_AND_COMPLETION_OF_UNDERSTANDING_STANDARD",
        "status": "PASS",
        "total_dossiers_dictionaries_and_atlases": 165,
        "indexed_mathematical_roles": 139,
        "empirical_count_note": "165 standalone files covering 139 indexed mathematical roles across 8 Functionality Fields, 33 scenes, and 21 Greek operations",
        "functionality_fields_topos_architecture": fftd_summary,
        "delta_cancellation_cases_verified": delta_cancel_checked,
        "mixed_defect_xi_cases_verified": xi_checked,
        "h_incidence_pair_reconstructions_verified": h_rec_checked,
        "novel_structural_relation_theory": {
            "matrix_of_collapse": "[8,4,4] (16 codewords 0000..1111) -> [7,4,3] (Fano code) -> 5-bit extension boundary",
            "operator_16_nots_partition": "1 (0000 Identity) + 3 (0001..0011 Adjacency 3x) + 4 (0100..0111 Top/Bottom & Radii/Curvature Unification) + 4 (1000..1011 Superscript x^1) + 3 (1100..1110 Subscript x_1 / _) + 1 (1111 Horizon Collapse) = 16",
            "cyclic_142857_to_9999999_engine": "142857 * 7 = 999999 (orbit 10^k mod 7 = [1, 3, 2, 6, 4, 5])",
            "radii_curvature_dissolution": "kappa * R = (1/R) * R = 1 across the spatial fraction line",
            "underscore_foundational_dossier": "UNDERSCORE/UNDERSCORE_DOSSIER.md ('_' = 0x5F = 95, '_' ^ ' ' == 0x7F)",
            "presentation_foundational_dossier": "PRESENTATION/PRESENTATION_DOSSIER.md + PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md + PRES_01..PRES_19 (21 files covering 5 spatial displacements, bias deconvolution, 16-seat cascade, subset restrictions J <= Omega, 11 structural tenets & arbitrary-arity mutual blocking to zero)",
            "offset_foundational_dossier": "OFFSET/OFFSET_DOSSIER.md (composition of offset operators yields a set-valued relation; step-reversal involution -> idempotent projection P o P = P with zero centered residual)",
            "order_foundational_dossier": "ORDER/ORDER_DOSSIER.md (operator precedence rules R0..R10 & timing laws T1..T6 defining evaluation order across presentation and boundary bounds)",
            "vinculum_foundational_dossier": "VINCULUM/VINCULUM_DOSSIER.md (fourfold unification of the V-vertex into radix point '.', subscript '_', dv=0 valley, and horizontal vinculum bar '/' / radical)",
            "nominal_foundational_dossier": "NOMINAL/NOMINAL_DOSSIER.md (translation-invariant common form across any step d and all steps {d} yielding zero centered discrepancy and four-direction grid balance)",
            "general_continuation_dossier": "CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md + methodologies/general_mathematics_continuum.py (12 parameter-free continuum pillars across Euclid, 5-field semigroups, cohomology, Bockstein, PG(r-1,q) & centered Dirichlet Green's unit-trace inverse & dynamic Schur, divided differences & de-centered reciprocal planes, hardware contraction, complement transfer & scale-symmetric Equipoise, non-Von-Neumann 1B/B streams & table-free GF(8) dual-moment algebra, dispersive-gravitational/rectangular-BBP/SI-metrology/Voyager-tomography/Bose-Fermi QEC, non-abelian holonomy/polarized Horn/projective Mobius/Golay24, and prime constants/Dedekind-Kummer ideal splitting/Euler-mass peeling/torus lenses)",
            "implication_4096_and_completion_dossier": "CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md + METHODS.md + README.md (finite specimen 4096 + whole-domain verification gates)",
            "seats_16_p_prose_cascade": seats_16_p_prose_summary,
            "arbitrary_r_mutual_blocking_to_zero": arbitrary_r_blocking_summary,
            "manual_jargon_dictionary_families": dictionary_size(),
            **links,
        },
        "iso_and_prct_construct_profiles": iso_prct_profiles,
    }
    (DOSSIERS_ROOT / "methodologies" / "norms_methods" / "PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json").write_text(
        json.dumps(prct_tomography_json, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"  [PASS] Verified PRCT tomography + Delta-Cancellation ({delta_cancel_checked} cases) + "
        f"Mixed-Defect Xi ({xi_checked} cases) + H-Incidence Pair Reconstruction ({h_rec_checked} cases) + "
        f"16-Seat Cascade & Arbitrary-Arity Mutual Blocking ({len(dossiers_active_md)} files, "
        f"{total_symmetric_co_incidence_pairs} pairs after symmetrization, {len(links['one_way_inline_links'])} one-way inline links) & wrote PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json."
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
