# `CONCEPT-DUAL-COORDINATE-ATLAS` — 2D Atlas of 7-Bit Complements (`0x7F ^ c`), `[7,4,3]`/`[8,4,4]` Codewords & Script Seams

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Split-Exact Hub (Q / MOD / R / RESIDUAL)](SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md) \| [2D Syntax, Order & Equilibrium Guide](NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md) →
<!-- COSMIC-NAV-TOP -->

> **Why This Hub Exists**: Instead of hunting across 83 separate character dossiers (`FIELDS/`, `OPERATORS/`, `NUMERALS/`), this 2D atlas places all 7-bit complement pairs (`0x7F ^ c`), `[7,4,3]` codewords, and script seams side by side so every adjacency is visible at once.

## 1. Overview & Misunderstanding Addressed

- **Misunderstanding Addressed**: Reading symbol dossiers one letter at a time hides the exact involutions linking operators (`'9:;<=>'`), uppercase Latin (`'FEDCBA'`), numerals (`'0..9'`), and Greek case shifts (`0x20` vs. `0x60`).
- **Space Bridged**: Bridges 7-bit ASCII complementation (`c <-> 0x7F ^ c`, `c + c' = 127`, `wt(c) + wt(c') = 7`), `[7,4,3]` Fano parity (`1 + 7 + 7 + 1 = 16` codewords), and Unicode Greek/variant case seams on one 2D map.
- **Concrete Picture**: Fold the 7-bit ASCII table `[0..127]` in half around `63.5`: every symbol on the lower half (`'0..9'`, `':;<=>'`, `'.'`, `'*'`, `'-'`, `' '`) lands on its exact structural partner in the upper half (`'O..F'`, `'EDCBA'`, `'Q'`, `'U'`, `'R'`, `'_'`).
  - **Reason:** Keeping `0x7F ^ c` alongside `[7,4,3]` syndromes separates bitwise register complements from carrier exclusion `K \ H(x; a)` and exposes contiguous register ladders like `'9:;<=>' <-> 'FEDCBA'`.
  - **Failing Twin:** Applying naive `casefold()` or `NFKC` across scripts collapses `'ς'` onto `'σ'`, `'ϵ'` onto `'ε'`, and assumes Greek follows Latin's uniform `0x20` XOR rule past `Π` (`0x60`).

## 2. The Contiguous `'9 : ; < = >'` $\leftrightarrow$ `'F E D C B A'` Ladder & Key Operator Mirrors

| Lower 7-Bit `c` | Symbol | Complement `0x7F ^ c` | Partner | Roles juxtaposed in this chart (not implied by XOR) |
|---|---|---|---|---|
| `0x20` (`32`) | `' '` (Space) | `0x5F` (`95`) | `'_'` | Delimiter space $\leftrightarrow$ subscript/slot blank (`cw 0x00 <-> 0x7F`) |
| `0x21` (`33`) | `'!'` | `0x5E` (`94`) | `'^'` | Carrier complement `!` $\leftrightarrow$ bitwise difference `XOR` |
| `0x25` (`37`) | `'%'` | `0x5A` (`90`) | `'Z'` | Cyclic remainder `mod` $\leftrightarrow$ cyclic zero closure `Z` |
| `0x26` (`38`) | `'&'` | `0x59` (`89`) | `'Y'` | Overlap meet `&` $\leftrightarrow$ yield/branching `Y` |
| `0x2A` (`42`) | `'*'` | `0x55` (`85`) | `'U'` | Alternating `[7,4,3]` codewords `0b0101010 <-> 0b1010101` |
| `0x2B` (`43`) | `'+'` | `0x54` (`84`) | `'T'` | Addition `+` $\leftrightarrow$ step map / trace `T` |
| `0x2C` (`44`) | `','` | `0x53` (`83`) | `'S'` | Tuple join `,` $\leftrightarrow$ canonical section `S` |
| `0x2D` (`45`) | `'-'` | `0x52` (`82`) | `'R'` | Directed difference `-` $\leftrightarrow$ relational substrate `R` (`cw=c`) |
| `0x2E` (`46`) | `'.'` | `0x51` (`81`) | `'Q'` | Radix seam `.` $\leftrightarrow$ floor quotient `Q` |
| `0x2F` (`47`) | `'/'` | `0x50` (`80`) | `'P'` | Ratio `/` $\leftrightarrow$ projection `P` |
| `0x39..0x3E` (`57..62`) | `'9 : ; < = >'` | `0x46..0x41` (`70..65`) | `'F E D C B A'` | **6-step contiguous mirror**: ceiling `'9'<->'F'`, binder `':'<->'E'`, header `';'<->'D'`, bra `'<'<->'C'`, balance `'='<->'B'`, ket `'>'<->'A'` |

The [general rotation and carry proof](https://github.com/TheCosmicPattern/axioms/blob/main/relations/grammar_scripts_and_operator_dissolution.md) explains why parity completes the width-seven rotation reading but fails to do so for a single even-length orbit. The [arbitrary-length carry law](https://github.com/TheCosmicPattern/axioms/blob/main/relations/grammar_scripts_and_operator_dissolution.md) also distinguishes the actual Greek case seam from an unrestricted two-bit claim.

## 3. Eight Functionality Fields (`[7,4,3]` `1 + 7 + 7 + 1 = 16` Shell) & Script Seam

- **Fields `01..07` (`wt-3 <-> wt-4` Fano pairs)**: `01_RELATIONS` (`'R'<->'-'`), `02_LOGIC_AND_COMPOSITION` (`'*'<->'U'`), `03_ARITHMETIC` (`'4'<->'K'`), `04_NUMERALS_AND_CODES` (`Ι<->'f'`), `05_NOTATION` (`'a'<->Ξ`), `06_DESCRIPTION` (`'L'<->'3'`), `07_LINGCODE` (`η<->'x'`).
- **Field `08_PHYSICS` (`[8,4,4]` envelope)**: `0x00` (`VACUUM`) $\leftrightarrow$ `0x7F` (`WHOLE`).
- **Greek Carry Seam & Technical Variants**: ASCII Latin `A..Z` / `a..z` obey `lower - upper == lower ^ upper == 0x20`; Greek obeys `lower ^ upper == 0x20` on `Α..Ο` (`15` pairs), jumps to **`0x60`** on `Π..Ω` (`9` pairs past reserved `U+03A2`), and `Σ ^ ς = 0x61`, while the `6` technical glyphs (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ`) sit caseless at `U = 0` (`NFKC` collapses `1 -> 3`).

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Split-Exact Hub (Q / MOD / R / RESIDUAL)](SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [2D Syntax, Order & Equilibrium Guide](NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md) →
<!-- COSMIC-NAV-BOTTOM -->
