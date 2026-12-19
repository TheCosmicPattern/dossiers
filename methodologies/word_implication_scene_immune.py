#!/usr/bin/env python3
"""Word, Implication & Scene Immune System (`methodologies/word_implication_scene_immune.py`).

Maintains first-principles clarity and mathematical consistency across every active
dossier, guide, and atlas in `dossiers/`:

1. **Reference Scene Model (`Contain + Exclusion = Scene Context`)**:
   - In this finite verification chart, `(K, Omega)` is the declared set of candidates `K` and readings `Omega`
     held in mind at once. Around any placed instance `x in K`, active readings
     `J <= Omega` partition `K` simultaneously into:
       * Shared core `H(x; Omega)` (exact matches across all declared readings, or
         symmetry peers when `|H(x; Omega)| > 1`),
       * Look-alikes `U(x; J) = |H(x; J)| - |H(x; Omega)|` (distinct candidates matching
         `x` on `J` that differ on another reading in `Omega`),
       * Scene exclusions `E(x; J) = |K \\ H(x; J)|` (candidates in `K` ruled out by `J`,
         satisfying `U(x; J) + E(x; J) = M(x) = |K| - |H(x; Omega)|`), and
       * Unattained combinations `N(R) = (prod_j I_j) \\ A(R)` (output tuples never
         realized together by any candidate in `K`).

2. **Disjoint First-Principles Vocabulary (`LANG.1` Anti-Blur Ledger)**:
   - Similar-sounding mathematical terms (`remainder` vs. `section residual` vs.
     `step difference` vs. `composition cocycle` vs. `offset` vs. `unattained gap`;
     `scene` vs. `placed occurrence` vs. `reading`; `compatible family` vs. `chosen section`)
     keep strictly disjoint definitions and formulas, with zero insider project coinages
     (`Rosetta`, `SESSCII`, `HAR`, `BIN 1/2`, `Lawvere-Tierney`, `subtopos`, `Silversmith`,
     `Diamorph`, `Jewel`, `SHREDNOW`, `WONDERS`, `Pullback Bow`, `automorph_readhead`,
     `nucleation`, `fibration`) in active reader prose.

3. **No `"Gets From"` Chaining & No `"Dualitis"` (`S1a` & `DB01-DB14`)**:
   - Co-aspects of an equation or scene stand together on the same shared state space `K`:
     `Allowed_q(y) = {q(s) : s in K and p(s) = y}`. Residuals are unresolved distinctions
     within a reading—never objects emitted by one operator and "passed" or "handed" down
     a chain to another (`0` `"What Its Residual Enables"`, `0` `"Passed directly to"`,
     `0` `"gets from"` / `"hands to"`).
   - Multi-role scene relations (`3+` interacting coordinates) are never flattened into
     forced binary `"Dualities"` headings; genuine order-2 maps (`tau^2 = id`) are named
     accurately as *involutions*.

4. **Native grammatical and material participation**:
   - Motion, rest, agency, modality, scope, reference, conjunction, notation and their
     placement have the functions the actual scene warrants. A finite observation
     chart is not the field of fields. Shared material conditions, observers,
     instruments and the expression can themselves change native admissibility.
   - IMMUNE-4 identifies possible unsupported agency for source-context review.
     A lexical match alone cannot establish a false relation, and substituting a
     standing verb cannot repair one. Keep the actual sentence and its evidence.
     Neither a mechanically clean report nor absence of flagged verbs certifies
     comprehension or mathematical validity.

Evaluation Order (Immune Evaluation Order):
  1. Strip fenced code blocks and inline code/math tokens FIRST while retaining raw line text
     for structural heading and insider-jargon checks;
  2. Check `IMMUNE-1` (jargon antigens), `IMMUNE-2` (`"gets from"` / courier chaining),
     `IMMUNE-3` (forced binary `"dualitis"` headings), and `IMMUNE-4` (non-local agency verbs)
     NEXT across every active reader Markdown file;
  3. Cross-check `IMMUNE-5` (word-implication-scene consistency) against live `IMPLICATIVE_DOSSIER_ATLAS.json`
     metrics (`U`, `E`, `|N(R)|`, `|H(Omega)|`) BEFORE certifying repository release readiness.

Minimal Interface (Cross-Module Contract):
  - Pure Python 3.9+ standard library (`re`, `json`, `pathlib`, `argparse`). Reads `dossiers/`
    files and `IMPLICATIVE_DOSSIER_ATLAS.json` without mutating any external directory.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.dont_write_bytecode = True

METHODOLOGIES_DIR = Path(__file__).resolve().parent
DOSSIERS_ROOT = METHODOLOGIES_DIR.parent
NORMS_DIR = METHODOLOGIES_DIR / "norms_methods"


# =============================================================================
# 1. DISJOINT FIRST-PRINCIPLES VOCABULARY DIFFERENTIATION LEDGER (20 TERMS)
# =============================================================================

VOCABULARY_DIFFERENTIATION_LEDGER: Tuple[Tuple[str, str, str, str, str], ...] = (
    # (Cluster, Term, Plain-English Meaning, Defining Formula / Criterion, Distinct From)
    (
        "Scene & Context",
        "Scene (`K, Omega`)",
        "Everything held in mind at once: the candidate set `K` together with its declared readings `Omega` and compatibility equations.",
        r"$\mathcal{S} = (K,\, \{O_j : K \to I_j\}_{j \in \Omega})$",
        "Not a single reading `O_j`, and not a moving actor inside `K`.",
    ),
    (
        "Scene & Context",
        "Placed Occurrence (`x`)",
        "One concrete instance at its specific position or address inside `K` (two identical symbols at different positions are distinct occurrences).",
        r"$x \in K \quad (\text{address } i \ne i' \implies x_i \ne x_{i'})$",
        "Not the value or symbol type `O_j(x)` read off `x`.",
    ),
    (
        "Scene & Context",
        "Reading (`O(J; x)`)",
        "What a chosen subset of measurements or coordinates `J <= Omega` reports on `x`, together with all candidates in `K` sharing that report.",
        r"$H(x; J) = \{y \in K : O(J; y) = O(J; x)\}$",
        "Not a lossless copy of `x` whenever $\\lvert H(x; J)\\rvert > 1$.",
    ),
    (
        "Scene & Context",
        "Presentation (`Gamma_O`)",
        "The two-dimensional or linear arrangement of symbols on a page/stream paired with the occurrences they denote (`3x`, `a/b`, `x^k`, `x_i`, `[x]`).",
        r"$\Gamma_O = \{(x, (O_j(x))_{j \in \Omega}) : x \in K\}, \quad I - I^\top = 0$",
        "Left-to-right scan order on the page is layout, never causal order in `K`.",
    ),
    (
        "Difference & Omission",
        "Remainder (`r`)",
        "Position left inside one division block `[0, m)` alongside `q` completed blocks of `m`.",
        r"$b x = m q + r, \quad r \in \{0, \dots, m - 1\}$",
        "Not a general section residual or multi-step carry.",
    ),
    (
        "Difference & Omission",
        "Section Residual (`x - s(q(x))`)",
        "The coordinate of `x` omitted within the current scene when `q(x)` is represented by a chosen reference section `s(q(x))`.",
        r"$x = s(q(x)) + \bigl(x - s(q(x))\bigr), \quad q \circ s = \mathrm{id}$",
        "Stands on the same state `x` in the current scene, not a separate output.",
    ),
    (
        "Difference & Omission",
        "Step Difference (`Delta`)",
        "Change between two placed evaluations separated by a local step `d`.",
        r"$\Delta(x, d) = F(x + d) - F(x), \quad \Delta(x, d) + \Delta(x + d, -d) = 0$",
        "Requires subtraction on the target space; distinct from static set exclusion.",
    ),
    (
        "Difference & Omission",
        "Composition Cocycle (`kappa, Xi, R`)",
        "Exact discrepancy between evaluating a reading on a combined step and combining the separate step readings.",
        r"$\kappa_m(u, v) = q(u + v) - q(u) - q(v) \in \{0, 1\}$",
        "Vanishes on linear maps (`0` defects); nonzero where carry/rounding occurs.",
    ),
    (
        "Difference & Omission",
        "Offset (`C, beta`)",
        "Fixed constant shift separating an affine line, scale, or datum record from zero.",
        r"$W x_L - M x_0 = C, \quad R(x) = R_0(x) + \beta$",
        "Subtract datum `beta` before scaling `R(x)` (`a(R - beta) != aR - beta`).",
    ),
    (
        "Negation, Zero & Absence",
        "Look-Alike (`U(x; J)`)",
        "Count of candidates in `K` that match `x` on the current reading `J` while differing on another reading in `Omega`.",
        r"$U(x; J) = \lvert H(x; J)\rvert - \lvert H(x; \Omega)\rvert$",
        "Not an excluded state (`E`), and not a full-scene symmetry peer (`H(x; Omega)`).",
    ),
    (
        "Negation, Zero & Absence",
        "Scene Exclusion (`E(x; J)`)",
        "Count of candidates inside `K` ruled out because their reading `O(J; y)` differs from `O(J; x)`.",
        r"$E(x; J) = \lvert K \setminus H(x; J)\rvert, \quad U + E = M(x)$",
        "Depends on the declared scene `K`; never equal to a fixed-width bit flip.",
    ),
    (
        "Negation, Zero & Absence",
        "Register Bit-Flip (`0x7F ^ c`, `~x`)",
        "Inverting every bit inside a fixed binary width (`7`-bit ASCII cube or two's-complement integer).",
        r"$c \oplus \mathtt{0x7F} = 127 - c, \quad \sim x = -1 - x$",
        "Independent of any scene `K`; never interchangeable with `K \\ H(x; J)`.",
    ),
    (
        "Negation, Zero & Absence",
        "Unattained Gap (`g`, `N(R)`)",
        "An integer outside a numerical semigroup `<W, M>` or a combination of individual outputs never realized together on `K`.",
        r"$N(R) = \Bigl(\prod_{j \in J} I_j\Bigr) \setminus O(J; K)$",
        "$\\lvert N(R)\\rvert = 0$ means independent product channels; $\\lvert N(R)\\rvert > 0$ means shared constraint.",
    ),
    (
        "Negation, Zero & Absence",
        "Balanced Zero vs. Unavailable",
        "**Balanced zero** is an attained value `0` (`C y = 0`); **unavailable** means the reading is undefined at `x` (such as `1/0`).",
        r"$(1, 0) \;\ne\; (0, \mathrm{unavailable}) \;\ne\; \varnothing$",
        "Never coerce undefined inputs or empty solution sets `()` into numeric `0`.",
    ),
    (
        "Inverse & Selection",
        "Compatible Family (`O_J^-1(y)`)",
        "The full set of candidates in `K` consistent with observed reading `y`.",
        r"$F_J(y) = \{x \in K : O(J; x) = y\}$",
        "Retains all $\\lvert F_J(y)\\rvert$ possibilities without guessing among them.",
    ),
    (
        "Inverse & Selection",
        "Reference Section (`s(y)`)",
        "A declared rule choosing one canonical representative `s(y) in F_J(y)` per reading value `y` (`q(s(y)) = y`).",
        r"$s : I_p \hookrightarrow K, \quad q \circ s = \mathrm{id}_{I_p}$",
        "Choosing a section is a chart convention, not proof that `x == s(q(x))`.",
    ),
    (
        "Inverse & Selection",
        "Symmetry Peer (`H(x; Omega)`)",
        "Candidates in `K` agreeing with `x` across *all* declared readings `Omega` ($\\lvert H(x; \\Omega)\\rvert > 1$).",
        r"$H(x; \Omega) = \bigcap_{j \in \Omega} H(x; \{j\})$",
        "Cannot be split by those readings; further native conditions or distinctions may separate them.",
    ),
    (
        "Locality, Chart & Transition",
        "Local Transition (`x -> x'`)",
        "An actual step, carry, packet arrival, or state trajectory under its stated native conditions.",
        r"$x_{t+1} = T(x_t)$",
        "The display states a relation; what its expression does depends on its actual mathematical and grammatical participation.",
    ),
    (
        "Locality, Chart & Transition",
        "Chart / Section Change (`s -> s'`)",
        "Switching reference section or numeral radix while the underlying state `x` stays unchanged.",
        r"$\delta(s, s'; q(x)) = s(q(x)) - s'(q(x))$",
        "Moves the coordinate seam, not the underlying state `x`.",
    ),
    (
        "Locality, Chart & Transition",
        "Horizon (`H(x; J)` boundary)",
        "The co-alias limit where one local reading `J` treats distinct candidates as equal while wider readings separate them.",
        r"$y \in H(x; J) \setminus H(x; \Omega) \iff O(J; y) = O(J; x) \wedge O(\Omega; y) \ne O(\Omega; x)$",
        "An observational agreement boundary, not necessarily a geometric spatial edge.",
    ),
)


def render_vocabulary_differentiation_markdown() -> str:
    """Render the 20-row Disjoint First-Principles Vocabulary Differentiation Table in GFM."""
    lines = [
        "| Concept Cluster | Term | Plain-English Meaning | Defining Equation / Criterion | Never Confuse With |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for cluster, term, meaning, formula, guard in VOCABULARY_DIFFERENTIATION_LEDGER:
        lines.append(f"| **{cluster}** | **{term}** | {meaning} | {formula} | {guard} |")
    return "\n".join(lines)


# =============================================================================
# 2. FOUR IMMUNE GATES (JARGON, ANTI-CHAINING, ANTI-DUALITIS, LOCALITY VERBS)
# =============================================================================

# Gate IMMUNE-1: Insider / esoteric project coinages banned from active reader Markdown
IMMUNE_JARGON_ANTIGENS: Tuple[Tuple[str, re.Pattern[str], str], ...] = (
    ("jargon_rosetta", re.compile(r"\bRosetta\b"), "Use '7-bit complement pair' or 'cross-script code table'"),
    ("jargon_sesscii", re.compile(r"\bSESSCII\b"), "Use 'shifted 7-bit character chart'"),
    ("jargon_har_acronym", re.compile(r"\bHAR\b"), "Use 'cumulative parity-zero cut'"),
    ("jargon_bin_tier", re.compile(r"\bBIN\s*[12]\b"), "Use 'basis-independent invariant' vs. 'chart-specific coordinate'"),
    ("jargon_lawvere_tierney", re.compile(r"\bLawvere[–-]Tierney\b|\bLawvere\b"), "Use 'field scope & compatibility condition'"),
    ("jargon_subtopos", re.compile(r"\b[Ss]ubtopos\b|\b[Ss]ubtopoi\b"), "Use 'Functionality Field'"),
    ("jargon_silversmith", re.compile(r"\bSilversmith(?:\s+Unseed\s+Lens)?\b"), "Use 'mantissa-delta baseline unwrapper'"),
    ("jargon_diamorph", re.compile(r"\bDiamorph\b"), "Use 'hinge-aligned [8,4,4] packer'"),
    ("jargon_jewel", re.compile(r"\bJewel\b"), "Use 'bitplane exponent-winding'"),
    ("jargon_shrednow", re.compile(r"\bSHREDNOW\b"), "State the literal 8-letter word or omit insider tag"),
    ("jargon_wonders", re.compile(r"\bWONDERS\b"), "State the 7-to-8 code extension directly without insider tag"),
    ("jargon_pullback_bow", re.compile(r"\bPullback Bow\b"), "Use 'weight-and-overlap identity wt(u)+wt(v)-wt(u^v)=2*wt(u&v)'"),
    ("jargon_automorph_readhead", re.compile(r"\bautomorph_readhead\b"), "Use 'reversible 6-lane byte reader'"),
    ("jargon_nucleation", re.compile(r"\bnucleat(?:e|es|ed|ing|ion)\b", re.IGNORECASE), "Use 'marks', 'opens', 'defines', or rest verb 'stands at'"),
    ("jargon_fibration_bias", re.compile(r"\b[Ff]ibration\s+[Bb]ias\b|\bfibration\b"), "Use 'omitted-coordinate bias' or 'projection fiber'"),
)

# Gate IMMUNE-2: "Gets from" / courier / sequential-handoff chaining mentalities
IMMUNE_CHAINING_PATTERNS: Tuple[Tuple[str, re.Pattern[str], str], ...] = (
    ("chain_residual_enables", re.compile(r"What Its Residual Enables"), "Use 'Co-Present Coordinates Across the Shared Scene'"),
    ("chain_passed_directly", re.compile(r"Passed directly to"), "Use 'Distinguished on the same state by'"),
    ("chain_gets_from", re.compile(r"\b(?:gets?|got|getting)\s+(?:its\s+\w+\s+)?from\b", re.IGNORECASE), "State the shared equation directly without 'gets from'"),
    ("chain_hands_to", re.compile(r"\bhand(?:s|ed|ing)\b[^.\n]{0,60}\bto\b", re.IGNORECASE), "State simultaneous scene co-presence instead of 'handing to'"),
    ("chain_passes_residual_to", re.compile(r"\bpass(?:es|ed|ing)\s+(?:the\s+)?[^.\n]{0,40}(?:residual|remainder|defect|fiber)[^.\n]{0,30}\bto\b", re.IGNORECASE), "Residuals remain in the reading; nothing passes them down a chain"),
    ("chain_emits_residual", re.compile(r"\bemits?\s+(?:the\s+|an?\s+)?(?:reduced|residual|remainder|defect|cocycle|carry)", re.IGNORECASE), "Equations relate quantities simultaneously rather than 'emitting' residuals"),
    ("chain_sibling_handoff", re.compile(r"\bsibling_handoff\b|\b(?:Kernel|Residual)\s+Handoffs?\b", re.IGNORECASE), "Use 'Co-Present Scene Relation' instead of 'handoff'"),
)

# Gate IMMUNE-3: Forced binary "Dualitis" headings & structural labels
IMMUNE_DUALITIS_PATTERNS: Tuple[Tuple[str, re.Pattern[str], str], ...] = (
    ("dualitis_juxtaposed_heading", re.compile(r"Juxtaposed Latin\s*&\s*Greek Dualities"), "Use 'Multi-Role Scene Relations Across Latin, Greek & Symbolic Coordinates'"),
    ("dualitis_scene_duals_label", re.compile(r"Scene-Juxtaposed\s*&\s*Cross-Script Duals"), "Use 'Co-Present Roles in Shared Scenes'"),
    ("dualitis_sec3_heading", re.compile(r"^##\s+3\..*&\s*Dualities", re.MULTILINE), "Use 'Scene Relations, Co-Present Coordinates & Involutions'"),
    ("dualitis_subsec_heading", re.compile(r"###\s*(?:Dualities,\s*Involutions\s*&\s*Annihilators|Bitwise\s*&\s*Nine's-Complement Dualities)"), "Use 'Involutions, Complements & Annihilators' (reserve order-2 maps for 'involution')"),
    ("dualitis_codified_col", re.compile(r"Codified Duality\s*&\s*Kernel Handoff"), "Use 'Simultaneous Scene Equation & Retained Distinctions'"),
)

# IMMUNE-4: Candidate review, not a lexical verdict of nonlocal agency
IMMUNE_NONLOCAL_VERB_PATTERNS: Tuple[Tuple[str, re.Pattern[str], str], ...] = (
    ("nonlocal_governs", re.compile(r"\bgovern(?:s|ed|ing)?\b", re.IGNORECASE), "Use 'defining', 'holds across', 'applies to', 'is defined by', or 'stands on'"),
    ("nonlocal_enforces", re.compile(r"\benforc(?:e|es|ed|ing)\b", re.IGNORECASE), "Use 'satisfies', 'maintains', 'keeps', or 'requires'"),
    ("nonlocal_triggers", re.compile(r"\btrigger(?:s|ed|ing)?\b", re.IGNORECASE), "Use 'has nonzero syndrome', 'carries into', 'threshold', or 'corresponds to'"),
    ("nonlocal_supplies", re.compile(r"\bsuppl(?:y|ies|ying)\b", re.IGNORECASE), "Use 'records', 'holds', 'defines', or 'co-occurs with'"),
    ("nonlocal_recruits", re.compile(r"\brecruit(?:s|ed|ing)?\b", re.IGNORECASE), "Use 'uses' or 'places symbols across'"),
    ("nonlocal_protects", re.compile(r"\bprotect(?:s|ed|ing)?\b", re.IGNORECASE), "Use 'keeps distinct' or 'separates'"),
    ("nonlocal_dictates", re.compile(r"\bdictat(?:e|es|ed|ing)\b", re.IGNORECASE), "Use 'determines' or 'characterizes'"),
)


def _strip_inline_code_and_math(line: str) -> str:
    """Replace inline `` `...` `` and `$...$` spans with neutral placeholders so prose verbs
    and acronyms are checked strictly on natural-language prose."""
    s = re.sub(r"`[^`]*`", " CODE ", line)
    s = re.sub(r"\$\$[^$]*\$\$", " MATH ", s)
    s = re.sub(r"(?<!\\)\$[^$]*(?<!\\)\$", " MATH ", s)
    return s


def audit_word_implication_scene_immune(dossiers_root: Path = DOSSIERS_ROOT) -> Dict[str, Any]:
    """Run all five immune gates across every active reader Markdown file and role specification."""
    md_files: List[Path] = []
    for p in sorted(dossiers_root.rglob("*.md")):
        if any(part in ("Claude outputs", "__pycache__", ".git", ".director", "TEMPLATE") for part in p.parts):
            continue
        if p.name in ("AGENTS.md", "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md"):
            continue
        if p.relative_to(dossiers_root).as_posix().startswith("methodologies/"):
            continue
        md_files.append(p)

    jargon_hits: List[str] = []
    chaining_hits: List[str] = []
    dualitis_hits: List[str] = []
    nonlocal_verb_hits: List[str] = []
    scene_implication_hits: List[str] = []

    for p in md_files:
        rel = p.relative_to(dossiers_root).as_posix()
        txt = p.read_text(encoding="utf-8")
        in_fence = False
        for lineno, line in enumerate(txt.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            prose_only = _strip_inline_code_and_math(line)

            # IMMUNE-1: Insider / esoteric jargon (checked on full line except code identifiers if needed,
            # actually check full line so backticked `SESSCII` or `BIN 1` or `automorph_readhead` in prose is ALSO caught!)
            for name, pat, hint in IMMUNE_JARGON_ANTIGENS:
                if pat.search(line):
                    jargon_hits.append(f"{rel}:{lineno} [{name}] -> {hint}")

            # IMMUNE-2: "Gets from" & courier chaining
            for name, pat, hint in IMMUNE_CHAINING_PATTERNS:
                if pat.search(line):
                    chaining_hits.append(f"{rel}:{lineno} [{name}] -> {hint}")

            # IMMUNE-3: Forced binary "Dualitis" headings & labels
            for name, pat, hint in IMMUNE_DUALITIS_PATTERNS:
                if pat.search(line):
                    dualitis_hits.append(f"{rel}:{lineno} [{name}] -> {hint}")

            # IMMUNE-4: Non-local agency verbs on prose outside code/math
            for name, pat, hint in IMMUNE_NONLOCAL_VERB_PATTERNS:
                if pat.search(prose_only):
                    nonlocal_verb_hits.append(f"{rel}:{lineno} [{name}] Review actual scene and claim, not the token alone: {line.strip()}")

        # IMMUNE-5: File-level implication consistency checks on role dossiers
        if p.name.endswith("_DOSSIER.md"):
            sec1 = txt.split("## 2.")[0]
            if ("`E = 0`" in sec1 or "leaves **$E = 0$ excluded states**" in sec1) and "ruled out by Obs 1" in sec1:
                scene_implication_hits.append(
                    f"{rel}: claims E = 0 (zero excluded states) in Section 1 yet displays a witness row 'ruled out by Obs 1'"
                )
            if "**$U = 0$ unresolved aliases**" in sec1 and "**Unresolved Alias**" in sec1:
                scene_implication_hits.append(
                    f"{rel}: claims U = 0 at anchor yet displays an Unresolved Alias row in Section 1 witness table"
                )

    # Cross-check atlas role-to-scene implication consistency across all 139 roles
    atlas_path = NORMS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
    roles_checked = 0
    if atlas_path.exists():
        atlas = json.loads(atlas_path.read_text(encoding="utf-8"))
        roles = atlas.get("roles", {})
        scenes = atlas.get("scenes", {})
        roles_checked = len(roles)
        for rid, rinfo in sorted(roles.items()):
            ps_list = rinfo.get("primary_scenes") or []
            if not ps_list:
                scene_implication_hits.append(f"{rid}: missing primary scene binding")
                continue
            sc0 = scenes.get(ps_list[0])
            if sc0 is None:
                scene_implication_hits.append(f"{rid}: primary scene {ps_list[0]!r} missing from atlas scenes")
                continue
            u_min, u_max = sc0["unresolved_U_primary_min_max"]
            p_imp_f = sc0["primary_determines_further"]
            hj_min, hj_max = sc0["joint_horizon_min_max"]
            # Mathematical implication invariant: Obs 1 => Obs 2 globally iff U_max == 0 when |H(Omega)| == 1
            if hj_max == 1 and (p_imp_f != (u_max == 0)):
                scene_implication_hits.append(
                    f"{rid} ({ps_list[0]}): primary_determines_further={p_imp_f} contradicts u_max={u_max} at |H(Omega)|=1"
                )
            if u_min < 0 or u_max < u_min:
                scene_implication_hits.append(f"{rid} ({ps_list[0]}): invalid U range [{u_min}, {u_max}]")

    all_pass = (
        len(jargon_hits) == 0
        and len(chaining_hits) == 0
        and len(dualitis_hits) == 0
        and len(scene_implication_hits) == 0
    )

    return {
        "status": "PASS" if all_pass else "FAIL",
        "active_markdown_scanned": len(md_files),
        "atlas_roles_checked": roles_checked,
        "vocabulary_differentiation_terms": len(VOCABULARY_DIFFERENTIATION_LEDGER),
        "jargon_antigen_count": len(jargon_hits),
        "jargon_antigens": jargon_hits[:40],
        "chaining_mentality_count": len(chaining_hits),
        "chaining_mentalities": chaining_hits[:40],
        "dualitis_framing_count": len(dualitis_hits),
        "dualitis_framings": dualitis_hits[:40],
        "nonlocal_agency_review_status": "CANDIDATES" if nonlocal_verb_hits else "NO_LEXICAL_MATCHES",
        "nonlocal_agency_verb_count": len(nonlocal_verb_hits),
        "nonlocal_agency_verbs": nonlocal_verb_hits[:40],
        "scene_implication_mismatch_count": len(scene_implication_hits),
        "scene_implication_mismatches": scene_implication_hits[:40],
    }


def run_self_test() -> Dict[str, Any]:
    """Verify internal invariants of the Vocabulary Differentiation Ledger and immune regexes."""
    assert len(VOCABULARY_DIFFERENTIATION_LEDGER) == 20
    seen_terms = set()
    for cluster, term, meaning, formula, guard in VOCABULARY_DIFFERENTIATION_LEDGER:
        assert cluster and term and meaning and formula and guard
        assert term not in seen_terms, f"Duplicate term {term}"
        seen_terms.add(term)
        # Ensure the ledger's own plain-English definitions pass IMMUNE-1..4!
        prose = _strip_inline_code_and_math(meaning + " " + guard)
        for name, pat, _ in IMMUNE_JARGON_ANTIGENS:
            assert not pat.search(meaning + " " + guard), f"Self-test jargon {name} in {term}"
        for name, pat, _ in IMMUNE_CHAINING_PATTERNS:
            assert not pat.search(meaning + " " + guard), f"Self-test chaining {name} in {term}"
        # IMMUNE-4 is a contextual review cue, not a vocabulary prohibition.
    md_tbl = render_vocabulary_differentiation_markdown()
    assert len(md_tbl.splitlines()) == 22

    # In-memory adversarial fault-injection self-test ("A hash binds bytes, not truth"):
    # Verify that synthetic mutations across all 5 immune gates are deterministically caught,
    # while clean first-principles control prose passes with zero false positives.
    clean_control = (
        "## 3. Scene Relations, Co-Present Coordinates & Involutions\n"
        "On the declared scene K, quotient q(x) and section residual x - s(q(x)) stand co-present on x.\n"
        "Starting at u, a trajectory steps across the cut and lands at v.\n"
    )
    for _, pat, _ in IMMUNE_JARGON_ANTIGENS + IMMUNE_CHAINING_PATTERNS + IMMUNE_DUALITIS_PATTERNS:
        assert not pat.search(clean_control)
    for _, pat, _ in IMMUNE_NONLOCAL_VERB_PATTERNS:
        assert not pat.search(_strip_inline_code_and_math(clean_control))

    assert any(p.search("In canonical SESSCII, this Rosetta subtopos nucleates...") for _, p, _ in IMMUNE_JARGON_ANTIGENS)
    assert any(p.search("Observation 1 hands the residual directly to Observation 2.") for _, p, _ in IMMUNE_CHAINING_PATTERNS)
    assert any(p.search("## 3. Stand-Alone Invariants, Residual Handoffs & Dualities of WHO") for _, p, _ in IMMUNE_DUALITIS_PATTERNS)
    assert any(p.search(_strip_inline_code_and_math("The matrix governs the basis and enforces parity.")) for _, p, _ in IMMUNE_NONLOCAL_VERB_PATTERNS)
    # These legitimate uses are also caught: the shared actual conductance
    # requires equal log differences; a label alone does not imply that law.
    assert any(p.search("The actual shared material condition supplies the constraint.")
               for _, p, _ in IMMUNE_NONLOCAL_VERB_PATTERNS)
    assert any(p.search("A word supplies no thermal law on its own.")
               for _, p, _ in IMMUNE_NONLOCAL_VERB_PATTERNS)
    bad_sec1 = "## 1. Overview\nChecking Obs 1 leaves **$E = 0$ excluded states**.\n| x | 0 | 1 | **Excluded State** (ruled out by Obs 1) |\n## 2. Spec"
    s1 = bad_sec1.split("## 2.")[0]
    assert ("`E = 0`" in s1 or "leaves **$E = 0$ excluded states**" in s1) and "ruled out by Obs 1" in s1

    return {
        "status": "PASS",
        "vocabulary_terms_verified": len(VOCABULARY_DIFFERENTIATION_LEDGER),
        "jargon_rules": len(IMMUNE_JARGON_ANTIGENS),
        "chaining_rules": len(IMMUNE_CHAINING_PATTERNS),
        "dualitis_rules": len(IMMUNE_DUALITIS_PATTERNS),
        "nonlocal_verb_rules": len(IMMUNE_NONLOCAL_VERB_PATTERNS),
        "adversarial_fault_injections_verified": 5,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Word, Implication & Scene Immune System")
    parser.add_argument("--self-test", action="store_true", help="Run self-test on vocabulary ledger and rules")
    parser.add_argument("--audit-all", action="store_true", help="Audit all active Markdown files in dossiers/")
    parser.add_argument("--vocabulary-table", action="store_true", help="Print the 20-term GFM differentiation table")
    args = parser.parse_args(argv)

    if args.vocabulary_table:
        print(render_vocabulary_differentiation_markdown())
        return 0

    out: Dict[str, Any] = {}
    if args.self_test or not args.audit_all:
        out["self_test"] = run_self_test()
    if args.audit_all:
        out["immune_audit"] = audit_word_implication_scene_immune(DOSSIERS_ROOT)
        print(json.dumps(out, indent=2))
        return 0 if out["immune_audit"]["status"] == "PASS" else 1

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
