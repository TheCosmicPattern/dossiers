# Standalone Dossier Baseline & Null-Place Deviation Guide

Every dossier in this repository provides a **self-contained, first-principles mathematical reference** (`5` baseline sections, expanding freely to `6–10` sections wherever a concept's own structure or **null places** demand bespoke treatment) without relying on any external glossary.

## When & How Dossiers Deviate From the Baseline (Allowing Null Places to Nucleate)

Never stamp contradictory boilerplate across a null place—let the vanishing quantity shape both the witness table and the section layout:
1. **Agreement at the anchor**. When U vanishes, every match on the selected readings agrees on the complete record. Omit the unresolved row. Count the occurrences sharing that record separately.
2. **Null Boundary Exclusion (`E = 0`, e.g. `LAT-Z` and `GR-phi` on `holonomy_not_emission`)**: Omit `Excluded State` rows—closed-loop circulation vanishes on *all* states, nucleating interior Poynting flux $E \times B$ in Observation 2.
3. **Full support**. Every combination occurs when $A(R)=I_1\times I_2$. Statistical independence also requires a distribution and a factorization.
4. **Repeated records**. At an anchor with multiple joint matches include another occurrence and explain the difference. A symmetry claim needs a transformation and the laws it preserves.
5. **Bespoke Multi-Section Expansions (`6–10` sections)**: Dossiers hosting typed Greek operations (`GR-*`), multi-branch families (`VAR_TECHNICAL_BRANCHES`), the 33-scene / 21-operation partitions (`SCENE`), the 16 operator null-capabilities (`PRESENTATION`), the $10 \times 10$ self-return matrix (`PRES_08..18`), four-direction grid balance (`NOMINAL`), or multi-projection foundational laws (`MOD`, `Q`, `OFFSET`) add dedicated middle sections (`## 4.`, `## 5.`, ...) before their boundary and verification sections.

---

## Header & Executable Specification Summary

```markdown
# <TITLE> (<CODE_ID>)

> **Quick Lookup**: `python3 methodologies/implicative_math_engine.py --lookup "<ROLE_ID>"`
> **Companion Specification**: [Repository Front Door](../README.md)
```

---

## `## 1. Overview, Intuition & Concrete Witness`

- **Plain-English Intuition (`<ROLE_ID>`)**: Concise 2-sentence explanation of what the concept/symbol actually computes or constrains, why standard notation hides it, and its 2026 mathematical/engineering application.
- `- **Mathematical Insight (<ROLE_ID>)**: <role-specific insight sentence>`
- **Four-Row Concrete Witness Table** evaluated in the role's primary mathematical scene:

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `...` | `...` | `...` | **Reference State** (one occurrence in the joint class) |
| `...` | *(same primary)* | *(strictly distinct secondary)* | **Unresolved Alias** (matches Observation 1; separated by Observation 2) |
| `...` | `...` | `...` | **Repeated record** (different occurrence with identical readings) |
| `...` | *(strictly distinct)* | `...` | **Excluded State** (ruled out on declared carrier $K$) |

---

## `## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)`

Specify the domain, available observations, retained distinctions, exclusions, scope and executable example. A section selects a representative. State what information permits recovery of the occurrence. For a split linear quotient with linear section the decomposition is

$$0 \longrightarrow \ker q \stackrel{\iota}{\longrightarrow} K \underset{s}{\stackrel{q}{\rightleftarrows}} I(p) \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

---

## `## 3. Structural & Cross-Domain Mechanics`

- Exact derivations, algebraic/analytic formulas, matrix identities, and arbitrary-parameter generalizations (`(m, b)`, $PG(r-1, q)$, $\mathbb{Z}$, $\mathbb{Q}[x]$, $K_n$).
- Multi-scene incidence and symmetry properties across rows, columns, diagonals, and antidiagonals.

---

## `## 4. Ambiguity Resolution, Boundary Cases & Scope Limits`

- Joint multi-lens determination (`E(p)`, `E(f)`, `E({p, f})`, and regime `Mutual Equivalence` / `Strict Coarsening` / `Strict Refinement` / `Transverse Complementarity`).
- **Shared record and occurrences**. Who can distinguish which occurrences, with what evidence, while other conditions vary? Show how the joint exclusions restrict the possibilities. Derive any order from the actual operation. For a claimed minimum exhibit both an unavoidable conflict and a construction that works across all allowed circumstances. See [SCENE §1](../CONCEPTS/SCENE_DOSSIER.md#one-record-under-changing-conditions).
- `### Distinct Negative, Zero & Boundary Conditions` — explicitly distinguishing:
  1. Carrier Complement (`Excluded`, $K \setminus H(x; J)$),
  2. Unresolved Aliases (`Look-Alikes`, $H(x; J) \setminus H(x; \Omega)$),
  3. Forbidden Joint Pairs ($(\prod_j I(j)) \setminus O(J; K)$),
  4. Balanced Zero ($C \cdot y = 0$),
  5. Quotient kernel residual in the linear setting ($x - s(q(x)) \in \ker q$),
  6. Out-of-Domain / Unavailable (`(0, unavailable)`),
  7. Bitwise Complement (`0x7F ^ c`) & 12-bit Concept Lattice / Domain-Extension Guard ($K \hookrightarrow K'$).

---

## `## 5. Related Dossiers, Sequence Invariants & Quick Verification`

- Direct cross-links to related foundational, operator, numeral, alphabet, and continuum dossiers.
- Exact closed-form integer sequence invariants and explicit non-conflation notes.
- `### Quick Verification Questions` — three quantitative questions with worked answers inside `<details><summary>Worked Solutions</summary> ... </details>`.
