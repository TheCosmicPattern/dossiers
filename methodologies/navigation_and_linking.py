#!/usr/bin/env python3
"""GitHub Navigation, Role Auto-Linking, De-OEIS Mathematical Sanitizer & MathJax Guard.

Standard-library only, compatible with Python 3.9 through 3.15+.
Enforces the core presentation standards for `https://github.com/TheCosmicPattern`:
  1. Zero external sequence-catalog coupling (`0` `A\\d{6}` catalog codes in public prose;
     every sequence or invariant stated by its own closed-form mathematical formula).
  2. Universal relative Markdown hyperlinks across all 139 indexed roles (`0` dead-end spans).
  3. Top & Bottom GitHub sequential navigation bars (`Overview · Demonstrators · Master Index · Suite · <- Prev | Next ->`).
  4. GitHub MathJax block-math safety (blank lines around standalone `$$...$$` outside fences).
  5. Rendered `README.md` landing pages in every subdirectory so no GitHub folder click hits a bare tree.

Evaluation Order (Markdown Finalization Stage Order):
  In `finalize_markdown_for_github(md_text, out_md_path, dossiers_root)`:
  1. Strip catalog scaffolding FIRST while preserving fenced code blocks;
  2. Convert backtick-wrapped LaTeX spans (`` `\\alpha` `` -> `$\\alpha$`) NEXT before auto-linking
     role tokens (`LAT-Q`, `GR-omega`, `OP-SLASH`), so role auto-linking never wraps inside math;
  3. Inject blank lines around standalone `$$...$$` display-math blocks BEFORE prepending/appending
     `<!-- COSMIC-NAV-TOP -->` and `<!-- COSMIC-NAV-BOTTOM -->` sequential navigation bars.

Minimal Interface (Portable Relative Addressing):
  - Every cross-link resolves strictly via `os.path.relpath(target_abs, start=out_md_path.parent)`
    against `ROLE_TO_PATH_139`, requiring `0` hardcoded domain names or filesystem roots.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import sys
from typing import Dict, List, Optional, Sequence, Tuple


DOSSIERS_ROOT = Path(__file__).resolve().parents[1]
_METHODOLOGIES_DIR = Path(__file__).resolve().parent
if str(_METHODOLOGIES_DIR) not in sys.path:
    sys.path.insert(0, str(_METHODOLOGIES_DIR))
import functionality_fields_topos_data as fftd

# =============================================================================
# 1. CANONICAL 139-ROLE -> RELATIVE POSIX PATH MAP
# =============================================================================

ROLE_TO_PATH_139: Dict[str, str] = {
    "FOUNDATIONAL-MOD": "MOD/MOD_DOSSIER.md",
    "FOUNDATIONAL-Q": "Q/Q_DOSSIER.md",
    "FOUNDATIONAL-R": "R/R_DOSSIER.md",
    "FOUNDATIONAL-RESIDUAL": "RESIDUAL/RESIDUAL_DOSSIER.md",
    "FOUNDATIONAL-UNDERSCORE": "UNDERSCORE/UNDERSCORE_DOSSIER.md",
    "FOUNDATIONAL-PRESENTATION": "PRESENTATION/PRESENTATION_DOSSIER.md",
    "FOUNDATIONAL-OFFSET": "OFFSET/OFFSET_DOSSIER.md",
    "FOUNDATIONAL-ORDER": "ORDER/ORDER_DOSSIER.md",
    "FOUNDATIONAL-VINCULUM": "VINCULUM/VINCULUM_DOSSIER.md",
    "FOUNDATIONAL-NOMINAL": "NOMINAL/NOMINAL_DOSSIER.md",
    "PRES-01-ADJACENCY-3X": "PRESENTATION/PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md",
    "PRES-02-SPATIAL-LINE": "PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md",
    "PRES-03-SUPERSCRIPT-ONE": "PRESENTATION/PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md",
    "PRES-04-SUBSCRIPT-ONE": "PRESENTATION/PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md",
    "PRES-05-OPERATOR-MASK-APERTURE": "PRESENTATION/PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md",
    "PRES-06-FIVE-MASKED-BIASES": "PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md",
    "PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE": "PRESENTATION/PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md",
    "PRES-08-INSTANTIATION-WHO": "PRESENTATION/PRES_08_INSTANTIATION_WHO_DOSSIER.md",
    "PRES-09-DISTINCTION-WHAT": "PRESENTATION/PRES_09_DISTINCTION_WHAT_DOSSIER.md",
    "PRES-10-PRESENCE-AND-ORDER-WHEN": "PRESENTATION/PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md",
    "PRES-11-PRESENTATION-AND-LOCUS-WHERE": "PRESENTATION/PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md",
    "PRES-12-CAUSATION-AND-WARRANT-WHY": "PRESENTATION/PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md",
    "PRES-13-MEDIATION-AND-OPERATION-HOW": "PRESENTATION/PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md",
    "PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY": "PRESENTATION/PRES_14_OPTION_AND_ORIENTATION_WHICH_WAY_DOSSIER.md",
    "PRES-15-RELATION-AND-COINCIDENCE-WITH-AND": "PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md",
    "PRES-16-EXCLUSION-AND-ALIASING-NOT-NT": "PRESENTATION/PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md",
    "PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR": "PRESENTATION/PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md",
    "PRES-18-CONTINUATION-AND-SCOPE-PLUS4-PRCT": "PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md",
    "PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO": "PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md",
    "DIGIT-0": "NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md",
    "DIGIT-1": "NUMERALS/NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md",
    "DIGIT-2": "NUMERALS/NUM_02_TWO_BINARY_DOUBLING_AND_PARITY_DOSSIER.md",
    "DIGIT-3": "NUMERALS/NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md",
    "DIGIT-4": "NUMERALS/NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md",
    "DIGIT-5": "NUMERALS/NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md",
    "DIGIT-6": "NUMERALS/NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md",
    "DIGIT-7": "NUMERALS/NUM_07_SEVEN_HAMMING_LOCUS_AND_REPTEND_PRIME_DOSSIER.md",
    "DIGIT-8": "NUMERALS/NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md",
    "DIGIT-9": "NUMERALS/NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md",
    "NUM-HEX-BRIDGE": "NUMERALS/NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md",
    "NUM-REPTEND-RADIX": "NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md",
    "OP-PAREN": "OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md",
    "OP-MINUS": "OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md",
    "OP-PLUS": "OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md",
    "OP-STAR": "OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md",
    "OP-SLASH": "OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md",
    "OP-AMPERSAND": "OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md",
    "OP-CARET": "OPERATORS/OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md",
    "OP-PERCENT": "OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md",
    "OP-BANG": "OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md",
    "OP-QUESTION": "OPERATORS/OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md",
    "OP-COMMA": "OPERATORS/OP_11_COMMA_TUPLE_JOIN_DOSSIER.md",
    "OP-COLON": "OPERATORS/OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md",
    "OP-NORM-SCENE": "OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md",
    "OP-LT": "OPERATORS/OP_14_LT_ORDER_BRA_DOSSIER.md",
    "OP-GT": "OPERATORS/OP_15_GT_ORDER_KET_DOSSIER.md",
    "OP-PIPE": "OPERATORS/OP_16_PIPE_OR_DIVIDES_CONDITION_DOSSIER.md",
    "OP-EQUAL": "OPERATORS/OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md",
    "OP-DOT": "OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md",
    "OP-SEMICOLON": "OPERATORS/OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md",
    "OP-UNDERSCORE-SCRIPT": "OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md",
    **fftd.ROLE_TO_FIELD_REL_PATH,
    "CONCEPT-GENERAL-CONTINUATION": "CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md",
    "CONCEPT-4096-COMPLETION": "CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md",
    "CONCEPT-SCENE": "CONCEPTS/SCENE_DOSSIER.md",
    "CONCEPT-INDEX": "CONCEPTS/INDEX_DOSSIER.md",
    "CONCEPT-EQUIPOISE": "CONCEPTS/EQUIPOISE_DOSSIER.md",
    "CONCEPT-PRCT": "CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md",
    "CONCEPT-DTT-TOPOS-GROUP-MODULE": "CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md",
    "CONCEPT-AT-REST-WARDING": "CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md",
    "CONCEPT-LIFECYCLE-AND-MUTUAL-NOT": "CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md",
    "CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY": "CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md",
    "CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS": "CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md",
    "CONCEPT-SUBSTRATE-BLINDSPOT-AND-JARGON-CODEX": "CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md",
    "CONCEPT-GF": "CONCEPTS/GF_DOSSIER.md",
    "CONCEPT-LOG": "CONCEPTS/LOG_DOSSIER.md",
    "CONCEPT-PI": "CONCEPTS/PI_DOSSIER.md",
    "CONCEPT-EXP-ZETA-MU": "CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md",
    "CONCEPT-FOURIER-WALSH-TRIG": "CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md",
    "CONCEPT-LINEAR-ARITHMETIC": "CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md",
    "CONCEPT-MATHML": "CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md",
    "CONCEPT-ISO80000-TYPOGRAPHY": "CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md",
    "CONCEPT-X3D-SCENE": "CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md",
    "CONCEPT-STEP-BREP": "CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md",
}

# Short foundational aliases frequently used in prose (e.g. `RESIDUAL`, `VINCULUM`)
EXTRA_PROSE_ALIASES: Dict[str, str] = {
    "MOD": "MOD/MOD_DOSSIER.md",
    "RESIDUAL": "RESIDUAL/RESIDUAL_DOSSIER.md",
    "UNDERSCORE": "UNDERSCORE/UNDERSCORE_DOSSIER.md",
    "OFFSET": "OFFSET/OFFSET_DOSSIER.md",
    "ORDER": "ORDER/ORDER_DOSSIER.md",
    "VINCULUM": "VINCULUM/VINCULUM_DOSSIER.md",
    "NOMINAL": "NOMINAL/NOMINAL_DOSSIER.md",
}

# Ordered suites for sequential `<- Prev | Next ->` GitHub browsing
SUITES_ORDERED: List[Tuple[str, str, str, List[Tuple[str, str]]]] = [
    (
        "Core Guides",
        "README.md",
        "Logic · Arithmetic · Description",
        [
            ("WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md", "Corpus Synthesis"),
            ("BIT_BY_BIT_GUIDE.md", "Bit-by-Bit Guide"),
            ("METHODS.md", "Methods & Proofs"),
            ("00_PROGRAM_PLAN.md", "Architecture"),
            ("ALPHABET_DOSSIER_INDEX.md", "Master Index"),
            ("CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md", "Synthesis Ledger"),
            ("MANUAL_JARGON_AND_COINAGE_DICTIONARY.md", "Provenance Archive"),
        ],
    ),
    (
        "Foundational Core",
        "ALPHABET_DOSSIER_INDEX.md",
        "Arithmetic · Logic · Description",
        [
            ("MOD/MOD_DOSSIER.md", "MOD (%)"),
            ("Q/Q_DOSSIER.md", "Q (Quotient)"),
            ("R/R_DOSSIER.md", "R (Relation)"),
            ("RESIDUAL/RESIDUAL_DOSSIER.md", "RESIDUAL"),
            ("UNDERSCORE/UNDERSCORE_DOSSIER.md", "UNDERSCORE (_)"),
            ("PRESENTATION/PRESENTATION_DOSSIER.md", "PRESENTATION"),
            ("OFFSET/OFFSET_DOSSIER.md", "OFFSET"),
            ("ORDER/ORDER_DOSSIER.md", "ORDER"),
            ("VINCULUM/VINCULUM_DOSSIER.md", "VINCULUM"),
            ("NOMINAL/NOMINAL_DOSSIER.md", "NOMINAL"),
        ],
    ),
    (
        "2D Presentation & Tenets",
        "PRESENTATION/README.md",
        "Description · Logic",
        [
            ("PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md", "Presentation Atlas"),
            ("PRESENTATION/PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md", "PRES-01 Adjacency"),
            ("PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md", "PRES-02 Fraction Bar"),
            ("PRESENTATION/PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md", "PRES-03 Superscript"),
            ("PRESENTATION/PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md", "PRES-04 Subscript"),
            ("PRESENTATION/PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md", "PRES-05 Enclosure"),
            ("PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md", "PRES-06 Bias Split"),
            ("PRESENTATION/PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md", "PRES-07 16 Seats"),
            ("PRESENTATION/PRES_08_INSTANTIATION_WHO_DOSSIER.md", "PRES-08 Who"),
            ("PRESENTATION/PRES_09_DISTINCTION_WHAT_DOSSIER.md", "PRES-09 What"),
            ("PRESENTATION/PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md", "PRES-10 When"),
            ("PRESENTATION/PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md", "PRES-11 Where"),
            ("PRESENTATION/PRES_12_CAUSATION_AND-WARRANT-WHY".replace("-WARRANT-WHY", "_WARRANT_WHY_DOSSIER.md"), "PRES-12 Why"),
            ("PRESENTATION/PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md", "PRES-13 How"),
            ("PRESENTATION/PRES_14_OPTION_AND_ORIENTATION_WHICH_WAY_DOSSIER.md", "PRES-14 Which Way"),
            ("PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md", "PRES-15 With / And"),
            ("PRESENTATION/PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md", "PRES-16 Not / Alias"),
            ("PRESENTATION/PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md", "PRES-17 Whether / Or"),
            ("PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md", "PRES-18 Scope & PRCT"),
            ("PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md", "PRES-19 Mutual Blocking"),
        ],
    ),
    (
        "Numerals & Radix",
        "NUMERALS/README.md",
        "Arithmetic · Description",
        [
            ("NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md", "Numerals Atlas"),
            ("NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md", "Digit 0"),
            ("NUMERALS/NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md", "Digit 1"),
            ("NUMERALS/NUM_02_TWO_BINARY_DOUBLING_AND_PARITY_DOSSIER.md", "Digit 2"),
            ("NUMERALS/NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md", "Digit 3"),
            ("NUMERALS/NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md", "Digit 4"),
            ("NUMERALS/NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md", "Digit 5"),
            ("NUMERALS/NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md", "Digit 6"),
            ("NUMERALS/NUM_07_SEVEN_HAMMING_LOCUS_AND_REPTEND_PRIME_DOSSIER.md", "Digit 7"),
            ("NUMERALS/NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md", "Digit 8"),
            ("NUMERALS/NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md", "Digit 9"),
            ("NUMERALS/NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md", "Hex 0..F / G"),
            ("NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md", "Reptend 142857"),
        ],
    ),
    (
        "Operators & Punctuation",
        "OPERATORS/README.md",
        "Logic · Arithmetic · Description",
        [
            ("OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md", "Operators Atlas"),
            ("OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md", "OP-01 ( )"),
            ("OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md", "OP-02 -"),
            ("OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md", "OP-03 +"),
            ("OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md", "OP-04 *"),
            ("OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md", "OP-05 /"),
            ("OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md", "OP-06 &"),
            ("OPERATORS/OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md", "OP-07 ^"),
            ("OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md", "OP-08 %"),
            ("OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md", "OP-09 !"),
            ("OPERATORS/OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md", "OP-10 ?"),
            ("OPERATORS/OP_11_COMMA_TUPLE_JOIN_DOSSIER.md", "OP-11 ,"),
            ("OPERATORS/OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md", "OP-12 :"),
            ("OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md", "OP-13 //s"),
            ("OPERATORS/OP_14_LT_ORDER_BRA_DOSSIER.md", "OP-14 <"),
            ("OPERATORS/OP_15_GT_ORDER_KET_DOSSIER.md", "OP-15 >"),
            ("OPERATORS/OP_16_PIPE_OR_DIVIDES_CONDITION_DOSSIER.md", "OP-16 (Pipe)"),
            ("OPERATORS/OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md", "OP-17 ="),
            ("OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md", "OP-18 ."),
            ("OPERATORS/OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md", "OP-19 ;"),
            ("OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md", "OP-20 _"),
        ],
    ),
    (
        "Concepts & Continuum",
        "CONCEPTS/README.md",
        "Logic · Arithmetic · Description",
        [
            ("CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md", "Concepts Atlas"),
            ("CONCEPTS/SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md", "Split-Exact Hub (Q / MOD / R / RESIDUAL)"),
            ("CONCEPTS/DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md", "Dual-Coordinate 7-Bit & Script Atlas"),
            ("CONCEPTS/NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md", "2D Syntax, Order & Equilibrium Guide"),
            ("CONCEPTS/ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md", "Which observations can hold together?"),
            ("CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md", "Continuum Pillars"),
            ("CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md", "4096 Lattice"),
            ("CONCEPTS/SCENE_DOSSIER.md", "Scene (33 Domains)"),
            ("CONCEPTS/INDEX_DOSSIER.md", "Index & Bijection"),
            ("CONCEPTS/EQUIPOISE_DOSSIER.md", "Equipoise"),
            ("CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md", "PRCT Cocycle"),
            ("CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md", "DTT & Topos"),
            ("CONCEPTS/COLLATZ_STANDALONE_STRUCTURAL_AND_CARRY_DOSSIER.md", "Collatz Standalone"),
            ("CONCEPTS/CERTIFIED_INTERVALS_CAUSAL_DO_AND_ARROW_KKT_DOSSIER.md", "Certified Intervals & Arrow"),
            ("CONCEPTS/SPECTRAL_INERTIA_SACHS_HOLONOMY_AND_LAGUERRE_HANKEL_DOSSIER.md", "Spectral Inertia & Holonomy"),
            ("CONCEPTS/TOPOLOGY_RESIDUES_PDECFL_AND_GALOIS_RINGS_DOSSIER.md", "Topology, Residues, CFL & Rings"),
            ("CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md", "At-Rest Warding"),
            ("CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md", "Slice Lifecycle"),
            ("CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md", "H-Reconstruction"),
            ("CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md", "16 Operator Limits"),
            ("CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md", "Boundary Blindspots"),
            ("CONCEPTS/GF_DOSSIER.md", "Galois Fields GF(q)"),
            ("CONCEPTS/LOG_DOSSIER.md", "Logarithm & Drift"),
            ("CONCEPTS/PI_DOSSIER.md", "Pi & Products"),
            ("CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md", "Exp / Zeta / Mu"),
            ("CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md", "Fourier & Walsh"),
            ("CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md", "Linear & Torsion"),
            ("CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md", "ISO MathML"),
            ("CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md", "ISO 80000-2"),
            ("CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md", "ISO X3D"),
            ("CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md", "ISO STEP B-Rep"),
        ],
    ),
    *fftd.get_fields_ordered_suites(),
]

assert len(ROLE_TO_PATH_139) == 139, f"Expected 139 roles in ROLE_TO_PATH_139, got {len(ROLE_TO_PATH_139)}"


# =============================================================================
# 2. DE-OEIS / A-NUMBER MATHEMATICAL SEQUENCE TRANSLATOR
# =============================================================================

_BARE_ANUM_BY_INT: Dict[int, str] = {
    10766: "Euclidean floor-quotient triangle $\\lfloor n/k \\rfloor$",
    48158: "Euclidean remainder triangle $n \\bmod k$",
    51731: "divisibility incidence matrix $[k \\mid n]$",
    4: "identically zero invariant $0$",
    12: "unit constant sequence $1$",
    27: "positive integers $n \\ge 1$",
    35: "binary parity $n \\bmod 2$",
    40: "prime numbers $p_n$",
    79: "powers of two $2^n$",
    108: "Catalan numbers $C_n = \\frac{1}{n+1}\\binom{2n}{n}$",
    142: "factorials $n!$",
    217: "triangular numbers $\\binom{n+1}{2}$",
    244: "powers of three $3^n$",
    265: "odd part $n / 2^{\\nu_2(n)}$",
    302: "powers of four $4^n$",
    351: "powers of five $5^n$",
    396: "even/perfect divisor sums",
    400: "powers of six $6^n$",
    420: "powers of seven $7^n$",
    616: "irreducible threshold functions",
    984: "central binomial coefficients $\\binom{2n}{n}$",
    1006: "Motzkin paths",
    1018: "powers of eight $8^n$",
    1019: "powers of nine $9^n$",
    1057: "alternating signed integers $0, 1, -1, 2, -2, \\dots$",
    1477: "nonnegative integers $n \\ge 0$",
    1651: "integers coprime to $3$ ($3k \\pm 1$)",
    1787: "dyadic slice sum $s \\cdot 2^{s-1}$",
    1792: "dyadic slice length $(s+2)2^{s-1}$",
    2283: "repunit walls $10^n - 1$",
    2371: "multiplicative order $\\mathrm{ord}_p(10)$",
    2697: "couple torque $n \\cdot 4^{n-1}$",
    3592: "terminating decimal denominators $2^a 5^b$",
    3673: "fine-structure continued-fraction numerators",
    3987: "bitwise XOR table $x \\oplus y$",
    4198: "bitwise AND table $x \\mathbin{\\&} y$",
    5408: "odd integers $2n + 1$",
    5600: "fine-structure continued-fraction denominators",
    5664: "convergent numerators of $\\log_2 3$",
    7310: "integers coprime to $6$ ($6k \\pm 1$)",
    7318: "Pascal binomial triangle $\\binom{n}{k}$",
    7814: "2-adic valuation $\\nu_2(n)$",
    7949: "3-adic valuation $\\nu_3(n)$",
    7953: "decimal digit sum $s_{10}(n)$",
    8585: "multiples of three $3n$",
    8586: "multiples of four $4n$",
    8587: "multiples of five $5n$",
    8588: "multiples of six $6n$",
    8589: "multiples of seven $7n$",
    8590: "multiples of eight $8n$",
    10051: "prime indicator $[n \\text{ prime}]$",
    10872: "fixed-modulus remainders $n \\bmod 3$",
    10876: "mod-7 remainders $n \\bmod 7$",
    10879: "decimal unit digits $n \\bmod 10$",
    10888: "decimal digital root",
    14261: "integers with odd decimal digits only",
    15552: "linear recurrence step counts",
    19298: "shifted divisor-excess counts",
    20806: "cyclic reptend digits of $1/7$ ($1, 4, 2, 8, 5, 7$)",
    47229: "integers not divisible by $9$",
    47233: "integers not divisible by $4$",
    47253: "integers not divisible by $5$",
    47304: "integers not divisible by $7$",
    47400: "integers not divisible by $8$",
    49820: "non-divisor count $n - d(n)$",
    51626: "decimal preperiod length of $1/n$",
    53644: "7-adic valuation $\\nu_7(n)$",
    54525: "Möbius inversion matrix $\\mu(n/k)$",
    54531: "coprime incidence $[\\gcd(n, k) = 1]$",
    56556: "first tetrahedral slice coordinate",
    56557: "second tetrahedral slice coordinate",
    56558: "third tetrahedral slice coordinate",
    63171: "balanced Dyck words",
    102370: "bitwise complement involution",
    109502: "unit-cover incidence weights $W(r, n, 1)$",
    112765: "5-adic valuation $\\nu_5(n)$",
    123706: "inverse floor-quotient threshold",
    124734: "positive compositions $\\alpha_i = \\nu_i + 1$",
    124735: "weak compositions $\\nu_i \\ge 0$",
    124774: "offset carry cocycle $c(m, b; x, d)$",
    245789: "pair-cover incidence $W(2, n, 2)$",
    271427: "triad-cover incidence $W(3, n, 2)$",
    286628: "reflected remainder $k - 1 - (n \\bmod k)$",
    340030: "extended Hamming $[8,4,4]$ coset weight enumerator",
    343915: "symmetric two-column incidence counts",
}
_BARE_ANUM_REPLACEMENTS: Dict[str, str] = {
    f"A{k:06d}": v for k, v in _BARE_ANUM_BY_INT.items()
}
_MATHRM_TRIANGLE_REPLACEMENTS: Tuple[Tuple[str, str], ...] = (
    (f"\\mathrm{{A{10766:06d}}}(n, k)", r"\lfloor n/k \rfloor"),
    (f"\\mathrm{{A{48158:06d}}}(n, k)", r"(n \bmod k)"),
    (f"\\mathrm{{A{51731:06d}}}(n, k)", r"[k \mid n]"),
)

_OEIS_LINK_RE = re.compile(r"\[`?(A\d{6})`?\]\(https?://oeis\.org/A\d{6}\)")
_ANUM_GROUP_WITH_PAREN_RE = re.compile(
    r"(?:`A\d{6}`(?:\s*(?:/|–|-|,)\s*`A\d{6}`)*)\s*\(([^()\n]+(?:\([^()\n]*\)[^()\n]*)*)\)"
)
_BACKTICKED_ANUM_RE = re.compile(r"`(A\d{6})`")
_BARE_ANUM_RE = re.compile(r"\b(A\d{6})\b")


def strip_oeis_catalog_scaffolding(text: str) -> str:
    """Replace all `A\\d{6}` catalog codes and OEIS-submission phrasing with self-standing
    closed-form mathematical descriptions (`0` unapproved or external A-file dependencies)."""
    if not text:
        return text
    s = text
    # 1. Replace `[Axxxxxx](https://oeis.org/Axxxxxx)` with `` `Axxxxxx` `` so uniform rules apply
    s = _OEIS_LINK_RE.sub(r"`\1`", s)
    # 2. Replace triangle operator macros inside LaTeX formulas
    for old_macro, new_macro in _MATHRM_TRIANGLE_REPLACEMENTS:
        s = s.replace(old_macro, new_macro)
    # 3. Unwrap `` `Axxxxxx` (actual mathematical description) `` -> `actual mathematical description`
    s = _ANUM_GROUP_WITH_PAREN_RE.sub(r"\1", s)
    # 4. Replace remaining backticked `` `Axxxxxx` `` via mathematical dictionary
    def _sub_bt(m: re.Match[str]) -> str:
        code = m.group(1)
        return _BARE_ANUM_REPLACEMENTS.get(code, "exact integer invariant sequence")

    s = _BACKTICKED_ANUM_RE.sub(_sub_bt, s)
    # 5. Replace any remaining bare `A\d{6}` tokens (excluding `A0_SINGLETON` etc., which have `_`)
    def _sub_bare(m: re.Match[str]) -> str:
        code = m.group(1)
        return _BARE_ANUM_REPLACEMENTS.get(code, "integer invariant sequence")

    s = _BARE_ANUM_RE.sub(_sub_bare, s)
    # 6. Clean OEIS-submission phrasing into general mathematical phrasing
    s = s.replace("OEIS Bridges & CLI Lookup", "Closed-Form Invariants & Live CLI")
    s = s.replace("Direct OEIS Sequence Bridges", "Primary Integer & Combinatorial Invariants")
    s = s.replace("Complementary / Kernel OEIS Bridges", "Complementary & Kernel Invariants")
    s = s.replace("OEIS Sequence Bridges", "Integer & Combinatorial Invariants")
    s = s.replace("OEIS Bridges", "Mathematical Invariants")
    s = s.replace("OEIS Secondary Offset `5`", "Quinary Midpoint Offset `5`")
    s = s.replace("OEIS Secondary Offset", "Quinary Midpoint Offset")
    s = s.replace("OEIS offset `0, 5`", "coupled offset pair `(0, 5)`")
    s = s.replace("OEIS Record Tag", "Structured Header Tag")
    s = s.replace("OEIS sequences", "integer sequences")
    s = s.replace("OEIS sequence", "integer sequence")
    s = s.replace("A11_CORE_OEIS_BRIDGES", "A11_STAIRCASE_OR_SLICE_INVARIANT")
    # Clean occasional double commas or `sequence least-base...`
    s = re.sub(r"\bsequence\s+least-base relational family sequence", "least-base relational family sequence", s)
    return s


# =============================================================================
# 3. AUTOMATIC RELATIVE HYPERLINKING ACROSS ALL 139 ROLES
# =============================================================================

_ALL_LINKABLE_IDS: Dict[str, str] = {**EXTRA_PROSE_ALIASES, **ROLE_TO_PATH_139}
_SORTED_IDS = sorted(_ALL_LINKABLE_IDS.keys(), key=len, reverse=True)
_ROLE_CODE_SPAN_RE = re.compile(
    r"(?<!\[)`(" + "|".join(re.escape(k) for k in _SORTED_IDS) + r")`(?![\]`])"
)


def _rel_link(from_rel_path: str, to_rel_path: str) -> str:
    from_dir = os.path.dirname(from_rel_path) or "."
    return Path(os.path.relpath(to_rel_path, start=from_dir)).as_posix()


def autolink_roles_in_markdown(md_text: str, current_rel_path: str) -> str:
    """Turn unlinked `` `ROLE-ID` `` spans into clickable relative GitHub links (outside code fences,
    headings, `<summary>` lines, and self-references)."""
    out_lines: List[str] = []
    in_fence = False
    for line in md_text.splitlines():
        st = line.strip()
        if st.startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if (
            in_fence
            or line.startswith("#")
            or "<summary>" in line
            or line.startswith("- **Mathematical Insight")
            or line.startswith("| **Identifier")
            or line.startswith("| **1. Identifier")
            or line.startswith("| Condition Kind |")
            or line.startswith("| Mathematical Dimension |")
        ):
            out_lines.append(line)
            continue

        def _repl(m: re.Match[str]) -> str:
            rid = m.group(1)
            target_rel = _ALL_LINKABLE_IDS[rid]
            if target_rel == current_rel_path:
                return m.group(0)
            # Do not nest inside an existing Markdown link `[... `ROLE` ...](...)`
            prefix = line[: m.start()]
            open_b = prefix.rfind("[")
            close_b = prefix.rfind("]")
            if open_b > close_b:
                return m.group(0)
            if current_rel_path.startswith((
                "org_constellation/dot-github/",
                "org_constellation/the-cosmic-pattern/",
                "org_constellation/complement-and-carry/",
                "org_constellation/ascii-hamming-silicon/",
            )):
                return f"[`{rid}`](https://github.com/TheCosmicPattern/dossiers/blob/main/{target_rel})"
            rel_href = _rel_link(current_rel_path, target_rel)
            return f"[`{rid}`]({rel_href})"

        out_lines.append(_ROLE_CODE_SPAN_RE.sub(_repl, line))
    return "\n".join(out_lines)


# =============================================================================
# 4. GITHUB MATHJAX & INLINE-CODE LATEX SAFETY PASS
# =============================================================================

_BT_LATEX_CMD_RE = re.compile(
    r"\\(?:setminus|lfloor|rfloor|lceil|rceil|binom|equiv|Omega|Delta|Gamma|Sigma|Theta|Phi|Psi|Lambda|Pi|"
    r"alpha|beta|gamma|delta|varepsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|"
    r"varphi|chi|psi|omega|frac|cdot|times|oplus|bigoplus|otimes|prod|sum|cap|cup|bigcap|bigcup|subseteq|supseteq|mapsto|"
    r"to|in|notin|le|ge|ne|approx|pmod|bmod|text|mathrm|mathbb|mathcal|lvert|rvert|mid|twoheadrightarrow|"
    r"hookrightarrow|rightleftarrows)\b"
)


def fix_raw_latex_in_backticks(md_text: str) -> str:
    """Convert inline backtick spans that accidentally trap LaTeX formulas (such as ``|H(\\Omega)| > 1``
    or ``$\\lvert K\\rvert = 117$``) into clean GFM-safe `$...$` math spans while leaving fenced code
    blocks and intentional TeX macro quotes (e.g. ``TeX `\\varepsilon` ``) untouched."""

    def _fix_span(match: re.Match[str]) -> str:
        inner = match.group(1)
        s_trim = inner.strip()
        if s_trim.startswith("$") and s_trim.endswith("$") and s_trim.count("$") == 2:
            return s_trim
        # Keep intentional single-macro TeX name quotes such as `\varepsilon` or `\phi`
        if re.fullmatch(r"\\[A-Za-z]+(?:\{[A-Za-z0-9]+\})?", s_trim):
            return match.group(0)
        if not _BT_LATEX_CMD_RE.search(inner):
            return match.group(0)
        # Convert unescaped absolute-value bars `|...|` to `\lvert ...\rvert` so GFM tables never split
        math_inner = inner
        prev = None
        while prev != math_inner:
            prev = math_inner
            math_inner = re.sub(r"(?<!\\)\|([^|\n]+?)(?<!\\)\|", r"\\lvert \1\\rvert", math_inner)
        math_inner = re.sub(r"(?<!\\)\|", r"\\mid ", math_inner)
        math_inner = re.sub(r"(?<!\\)\brad\(", r"\\mathrm{rad}(", math_inner)
        return f"${math_inner}$"

    out_lines: List[str] = []
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue
        out_lines.append(re.sub(r"`([^`\n]+)`", _fix_span, line))
    return "\n".join(out_lines)


def _split_outside_backticks_display_math(line: str) -> List[Tuple[str, str]]:
    """Split `line` into `('text', ...)` and `('math', '$$...$$')` tokens without splitting
    anything inside inline code backticks `` `...` ``."""
    tokens: List[Tuple[str, str]] = []
    buf: List[str] = []
    in_bt = False
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == "`":
            in_bt = not in_bt
            buf.append(ch)
            i += 1
            continue
        if not in_bt and line[i : i + 2] == "$$":
            end = line.find("$$", i + 2)
            if end != -1:
                if buf:
                    tokens.append(("text", "".join(buf)))
                    buf = []
                tokens.append(("math", line[i : end + 2]))
                i = end + 2
                continue
        buf.append(ch)
        i += 1
    if buf:
        tokens.append(("text", "".join(buf)))
    return tokens


def ensure_github_mathjax_safety(md_text: str) -> str:
    """Ensure every `$$...$$` display math block sits on its own standalone line (preserving list
    body indentation) surrounded by blank lines outside fenced code blocks, tables, and blockquotes
    so GitHub's cmark-gfm + MathJax parser renders `\begin{aligned}` and multi-term display math cleanly."""
    lines = md_text.splitlines()
    out: List[str] = []
    in_fence = False
    for idx, line in enumerate(lines):
        st = line.strip()
        if st.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence or st.startswith("|") or st.startswith(">"):
            out.append(line)
            continue
        if st.startswith("$$") and st.endswith("$$") and st.count("$$") == 2 and len(st) >= 4:
            lead_ws = line[: len(line) - len(line.lstrip())]
            if out and out[-1].strip() != "" and not out[-1].strip().startswith(">"):
                out.append("")
            out.append(lead_ws + st)
            if idx + 1 < len(lines) and lines[idx + 1].strip() != "":
                out.append("")
            continue
        tokens = _split_outside_backticks_display_math(line)
        if any(kind == "math" for kind, _ in tokens):
            m_list = re.match(r"^(\s*(?:[-*+]|\d+\.)\s+)", line)
            body_indent = (" " * len(m_list.group(1))) if m_list else line[: len(line) - len(line.lstrip())]
            # Absorb lone leading punctuation right after $$...$$ into the closing $$ so no stray '.' sits alone
            norm_tokens: List[Tuple[str, str]] = []
            for kind, val in tokens:
                if (
                    kind == "text"
                    and norm_tokens
                    and norm_tokens[-1][0] == "math"
                ):
                    m_punct = re.match(r"^\s*([.,;])(?:\s+(.*))?$", val)
                    if m_punct:
                        prev_m = norm_tokens[-1][1]
                        norm_tokens[-1] = ("math", prev_m[:-2].rstrip() + m_punct.group(1) + "$$")
                        val = m_punct.group(2) or ""
                norm_tokens.append((kind, val))
            first_emitted = False
            for kind, val in norm_tokens:
                if kind == "text":
                    if not val.strip():
                        continue
                    if not first_emitted:
                        out.append(val.rstrip())
                        first_emitted = True
                    else:
                        out.append(body_indent + val.strip())
                else:
                    if out and out[-1].strip() != "":
                        out.append("")
                    out.append(body_indent + val.strip())
                    out.append("")
                    first_emitted = True
        else:
            out.append(line)
    # Collapse consecutive blank lines down to a single blank line
    cleaned: List[str] = []
    blank_run = 0
    for ln in out:
        if ln.strip() == "":
            blank_run += 1
            if blank_run <= 1:
                cleaned.append("")
        else:
            blank_run = 0
            cleaned.append(ln)
    return "\n".join(cleaned) + "\n"


# =============================================================================
# 5. SEQUENTIAL TOP & BOTTOM GITHUB NAVIGATION BARS
# =============================================================================

_NAV_INDEX_CACHE: Optional[Dict[str, Dict[str, str]]] = None


def _build_nav_lookup() -> Dict[str, Dict[str, str]]:
    global _NAV_INDEX_CACHE
    if _NAV_INDEX_CACHE is not None:
        return _NAV_INDEX_CACHE
    nav: Dict[str, Dict[str, str]] = {}
    for suite_name, suite_home, pillar_tag, items in SUITES_ORDERED:
        n = len(items)
        for i, (rel_p, short_lbl) in enumerate(items):
            prev_p, prev_lbl = items[(i - 1) % n]
            next_p, next_lbl = items[(i + 1) % n]
            nav[rel_p] = {
                "suite_name": suite_name,
                "suite_home": suite_home,
                "pillar_tag": pillar_tag,
                "short_label": short_lbl,
                "prev_path": prev_p,
                "prev_label": prev_lbl,
                "next_path": next_p,
                "next_label": next_lbl,
            }
    _NAV_INDEX_CACHE = nav
    return nav


_TOP_NAV_MARKER = "<!-- COSMIC-NAV-TOP -->"
_BOT_NAV_MARKER = "<!-- COSMIC-NAV-BOTTOM -->"


def strip_existing_nav_bars(md_text: str) -> str:
    """Remove previously injected top/bottom nav blocks so regeneration is 100% idempotent."""
    s = re.sub(
        r"\n?" + re.escape(_TOP_NAV_MARKER) + r".*?" + re.escape(_TOP_NAV_MARKER) + r"\n?",
        "\n",
        md_text,
        flags=re.DOTALL,
    )
    s = re.sub(
        r"\n?" + re.escape(_BOT_NAV_MARKER) + r".*?" + re.escape(_BOT_NAV_MARKER) + r"\s*\Z",
        "\n",
        s,
        flags=re.DOTALL,
    )
    return s


def inject_github_navigation_bars(md_text: str, current_rel_path: str) -> str:
    """Inject clean, compact, single-line Top & Bottom GitHub architectural navigation bars."""
    if current_rel_path in {
        "README.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "SECURITY.md",
        "CODE_OF_CONDUCT.md",
        "paper/paper.md",
    } or current_rel_path.startswith((
        ".github/",
        "TEMPLATE/",
        "demonstrators/",
        "methodologies/norms_methods/",
        "org_constellation/dot-github/",
        "org_constellation/the-cosmic-pattern/",
        "org_constellation/complement-and-carry/",
        "org_constellation/ascii-hamming-silicon/",
    )):
        return md_text
    cleaned = strip_existing_nav_bars(md_text)
    nav_map = _build_nav_lookup()
    home_href = _rel_link(current_rel_path, "README.md")
    demo_href = _rel_link(current_rel_path, "demonstrators/README.md")
    idx_href = _rel_link(current_rel_path, "ALPHABET_DOSSIER_INDEX.md")

    if current_rel_path in nav_map:
        info = nav_map[current_rel_path]
        suite_href = _rel_link(current_rel_path, info["suite_home"])
        prev_href = _rel_link(current_rel_path, info["prev_path"])
        next_href = _rel_link(current_rel_path, info["next_path"])
        suite_part = (
            f" · **[{info['suite_name']}]({suite_href})**"
            if info["suite_home"] not in (current_rel_path, "README.md", "ALPHABET_DOSSIER_INDEX.md")
            else f" · **{info['suite_name']}**"
        )
        top_bar = (
            f"{_TOP_NAV_MARKER}\n"
            f"> **[Overview]({home_href})** · **[Demonstrators]({demo_href})** · **[Master Index]({idx_href})**{suite_part}"
            f" · ← [{info['prev_label']}]({prev_href}) \\| [{info['next_label']}]({next_href}) →\n"
            f"{_TOP_NAV_MARKER}"
        )
        bot_bar = (
            f"\n{_BOT_NAV_MARKER}\n"
            f"---\n\n"
            f"**Navigate**: ← [{info['prev_label']}]({prev_href})"
            f" · **[{info['suite_name']}]({suite_href})**"
            f" · **[Demonstrators]({demo_href})**"
            f" · **[Master Index]({idx_href})**"
            f" · **[Overview]({home_href})**"
            f" · [{info['next_label']}]({next_href}) →\n"
            f"{_BOT_NAV_MARKER}\n"
        )
    else:
        # Folder README.md or auxiliary guide
        top_bar = (
            f"{_TOP_NAV_MARKER}\n"
            f"> **[Overview]({home_href})** · **[Demonstrators]({demo_href})** · **[Master Index]({idx_href})**"
            f" · **[Bit-by-Bit Guide]({_rel_link(current_rel_path, 'BIT_BY_BIT_GUIDE.md')})**"
            f" · **[Methods]({_rel_link(current_rel_path, 'METHODS.md')})**\n"
            f"{_TOP_NAV_MARKER}"
        )
        bot_bar = (
            f"\n{_BOT_NAV_MARKER}\n"
            f"---\n\n"
            f"**Navigate**: **[Overview]({home_href})**"
            f" · **[Demonstrators]({demo_href})**"
            f" · **[Master Index]({idx_href})**"
            f" · **[Bit-by-Bit Guide]({_rel_link(current_rel_path, 'BIT_BY_BIT_GUIDE.md')})**"
            f" · **[Continuum Pillars]({_rel_link(current_rel_path, 'CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md')})**\n"
            f"{_BOT_NAV_MARKER}\n"
        )

    lines = cleaned.splitlines()
    if lines and lines[0].startswith("# "):
        assembled = "\n".join([lines[0], "", top_bar, *lines[1:]])
    else:
        assembled = top_bar + "\n\n" + cleaned
    return assembled.rstrip() + "\n" + bot_bar


def finalize_markdown_for_github(
    md_text: str,
    out_md_path: Path,
    dossiers_root: Path = DOSSIERS_ROOT,
) -> str:
    """Master pipeline applied to every active Markdown file:
      1. Strip OEIS / A-file scaffolding & convert A-codes to closed-form math;
      2. Auto-link all 139 role IDs to relative POSIX paths;
      3. Inject Top & Bottom GitHub navigation bars (`README.md` gets bottom/clean polish);
      4. Enforce GitHub MathJax blank-line safety around `$$...$$`.
    """
    rel = out_md_path.resolve().relative_to(dossiers_root.resolve()).as_posix()
    if rel == "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md":
        # Preserve historical provenance text while adding navigation & stripping any catalog A-codes
        step1 = _BARE_ANUM_RE.sub("least-base family sequence a(n)", md_text)
        step2 = autolink_roles_in_markdown(step1, rel)
        step3 = inject_github_navigation_bars(step2, rel)
        return ensure_github_mathjax_safety(fix_raw_latex_in_backticks(step3))

    step1 = strip_oeis_catalog_scaffolding(md_text)
    step2 = autolink_roles_in_markdown(step1, rel)
    step3 = inject_github_navigation_bars(step2, rel)
    return ensure_github_mathjax_safety(fix_raw_latex_in_backticks(step3))


# =============================================================================
# 6. FOLDER `README.md` GENERATOR FOR ALL 16 SUBDIRECTORIES
# =============================================================================

_FOUNDATIONAL_FOLDER_CARDS: Dict[str, Tuple[str, str, str, str]] = {
    "MOD": (
        "`MOD` (`%`) — Remainder, Period Folding & Quotient Kernel",
        "MOD_DOSSIER.md",
        "Dividing `30` by `7` retains remainder `2` and projects `28 = 7 * 4` into the kernel $7\\mathbb{Z}$ — the exact multiple that [`Q`](../Q/Q_DOSSIER.md) divides by `7` to recover `4`. Signed bitwise complement `~z = -1 - z` paired with `divmod(x, 2)` yields `(3x + 1)/2` on odd integers without auxiliary parameters.",
        "`'%' (0x25) ^ 'Z' (0x5A) == 0x7F` — modulo maps under 7-bit complement to the integer ring symbol $\\mathbb{Z}$.",
    ),
    "Q": (
        "`Q` (`floor(bx/m)`) — Floor Quotient Staircase & Kept Multiples",
        "Q_DOSSIER.md",
        "The floor quotient $q(m, b; x) = \\lfloor bx/m \\rfloor = (bx - r)/m$ counts completed period windings while its omitted integers trace the gap set of the numerical semigroup $\\langle m, b \\rangle$.",
        "`'Q' (0x51) ^ '.' (0x2E) == 0x7F` — Quotient pairs under 7-bit complement with the Radix Point `.`.",
    ),
    "R": (
        "`R` — Relational Substrate, Affine Division Sheet & Curvature Reciprocity",
        "R_DOSSIER.md",
        "Unifies Euclidean remainders, relational state subsets $R \\subseteq I_1 \\times I_2$, and curvature-radius reciprocity $\\kappa \\cdot R = 1$ across Hermite's identity $\\sum_{h=0}^{m-1} \\lfloor x + h/m \\rfloor = \\lfloor mx \\rfloor$.",
        "`'R' (0x52) ^ '-' (0x2D) == 0x7F` — Relation/Remainder pairs under 7-bit complement with Subtraction `-`.",
    ),
    "RESIDUAL": (
        "`RESIDUAL` — Section Fiber `x - s(q(x))` & Non-Commuting Zippers",
        "RESIDUAL_DOSSIER.md",
        "A reading determines its attained fibres. When $q$ is an additive quotient, a section $s$ gives $x=s(q(x))+(x-s(q(x)))$ with residual in $\\ker q$; additive splitting requires an additive section. The dossier also derives the transition relation $R_{u \\gg v}=R_v D_u+S_v R_u$ under its linear hypotheses.",
        "Changing a section alters residual coordinates without changing the quotient reading; the addition cocycle changes by a coboundary.",
    ),
    "UNDERSCORE": (
        "`UNDERSCORE` (`_`) — Covariant Subscript Seat & Explicit Blank Slot",
        "UNDERSCORE_DOSSIER.md",
        "Distinguishes an unfilled template slot `____` (`unavailable`) from numeric `0`, while anchoring downward subscript addressing $x_i$ (`1100..1110` in `[8,4,4]`) so distinct occurrences sharing an output value remain separated.",
        "`'_' (0x5F) ^ ' ' (0x20) == 0x7F` — the underscore is the 7-bit bitwise complement of the space character.",
    ),
    "OFFSET": (
        "`OFFSET` — Step-Reversal Symmetry, Complement Duality, Horizon Bit & All-Splits Carries",
        "OFFSET_DOSSIER.md",
        "Reversing a step $(x, d) \\mapsto (x+d, -d)$ cancels centered bias, complement offsets satisfy $Z - C = \\mu$ and $\\Delta + \\bar{\\Delta} = \\mu$, the horizon bit $\\delta = ((C + 3^k u) \\gg m) \\mathbin{\\&} 1$ selects the unique alias via $3^k \\Delta \\equiv \\mu\\delta - C \\pmod{2\\mu}$, and interior cuts obey $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$.",
        "Four-point quotient stencil $\\Xi(u,v,w)$ recovers modular remainder differences using addition and subtraction alone.",
    ),
    "ORDER": (
        "`ORDER` — Bounded Precedence (`R0..R10`), Non-Commutativity & Schur Memory",
        "ORDER_DOSSIER.md",
        "Syntactic `PEMDAS` reaches a boundary under integer floor division ($\\lfloor b \\lfloor x/m \\rfloor \\rfloor \\ne \\lfloor bx/m \\rfloor$) and relational joins (`project(R join S) != project(R) join project(S)`), while eliminated-interior memory $\\int_0^\\infty C e^{-Dt} C^T dt$ equals static Schur elimination $C D^{-1} C^T$.",
        "Commutator $\\lfloor bx/m \\rfloor - b\\lfloor x/m \\rfloor = \\lfloor b(x \\bmod m)/m \\rfloor$ equals the floor quotient of the inner remainder.",
    ),
    "VINCULUM": (
        "`VINCULUM` — V-Vertex Unification of `.`, `_`, `/`, and Radicals",
        "VINCULUM_DOSSIER.md",
        "Establishes how the 0D radix point `.`, downward subscript `_`, horizontal fraction bar `/`, and radical overbar $\\sqrt{\\cdots}$ arise as four geometric projections of the `dv = 0` turnaround vertex.",
        "`')' (0x29) ^ 'V' (0x56) == 0x7F` and `'(' (0x28) ^ 'W' (0x57) == 0x7F` (`V` and `W` complement `)` and `(`).",
    ),
    "NOMINAL": (
        "`NOMINAL` — Equilibrium Form (`lhs - rhs = 0`) & Four-Direction Grid Balance",
        "NOMINAL_DOSSIER.md",
        "Separates standing equilibrium equations ($\\mathrm{lhs} - \\mathrm{rhs} = 0$) from step-indexed state transitions ($x_{t+1} = T(x_t)$) while establishing four-direction centered grid balance $\\sum_{x=0}^{m-1}(m\\Delta(m,b;x,d) - bd) = 0$ and reversal cancellation $\\Delta(x, d) + \\Delta(x+d, -d) = 0$.",
        "Main-diagonal step differences $\\Delta(m, b; n, d) = q(d) + c(n, d)$ and antidiagonal sums $\\Sigma(m, b; n, s-n) = q(s) - c(n, s-n)$ are exact $+c / -c$ carry duals.",
    ),
}

def _suite_items_by_home(suite_home: str) -> List[Tuple[str, str]]:
    for _sname, shome, _ptag, sitems in SUITES_ORDERED:
        if shome == suite_home:
            return sitems
    raise KeyError(f"Suite home {suite_home!r} not found in SUITES_ORDERED")


_SUBFOLDER_READMES: List[Tuple[str, str, str, List[str], List[Tuple[str, str]]]] = [
    (
        "OPERATORS",
        "Symbolic Operators & Punctuation (`20` Dossiers) — Split-Exact Algebraic Grammar",
        "00_OPERATOR_SYMBOLOGY_ATLAS.md",
        [
            "Integer addition splits into carry-free XOR plus shifted overlap (`x + y = (x ^ y) + 2*(x & y)`), `%` and `/` decompose integers into remainder and quotient, and `!` acts relative to a declared carrier $K \\setminus H$.",
            "Parentheses `( )` bracket non-associative seams (`project(R join S) != project(R) join project(S)`), while inverted `)(` marks the boundary between adjacent scopes.",
            "Seven-bit complementation reverses itself. Of twenty roles, fifteen have uppercase complements. The caret and exclamation mark exchange codes. Complementing the slash twice recovers its spelling while leaving its role open.",
        ],
        [(rel.split("/", 1)[1], lbl) for rel, lbl in _suite_items_by_home("OPERATORS/README.md")[1:]],
    ),
    (
        "NUMERALS",
        "Numerals (`0..9`), Hexadecimal `0/G` Seam & Reptend `142857` (`12` Dossiers)",
        "00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md",
        [
            "ASCII digits `'0'..'9'` (`0x30..0x39`) carry **no case partner (`U = 0` null case aliasing)** and map under `0x7F ^ c` in reverse order onto `'O'..'F'` (`'0' <-> 'O'`, `'7' <-> 'H'`, `'9' <-> 'F'`).",
            "Evaluating $\\lfloor 10x/7 \\rfloor$ for $x = 0..6$ attains `{0, 1, 2, 4, 5, 7, 8}` and omits **`{3, 6, 9}` at thirds `1/3, 2/3, 1`**, linking `[7,4,3]`, `[8,4,4]`, and `[10,6,4]`.",
            "The expansion $1/7 = 0.\\overline{142857}$ traverses the 6-face Petrie equator of a standard 6-sided die (`1 -> 3 -> 2 -> 6 -> 4 -> 5`, opposite faces summing to `7`), and the reciprocal mask `280 / d` restores the even DFT modes nulled by `142 + 857 = 999`.",
        ],
        [(rel.split("/", 1)[1], lbl) for rel, lbl in _suite_items_by_home("NUMERALS/README.md")[1:]],
    ),
    (
        "PRESENTATION",
        "2D Presentation Geometry, 16-Seat Parity Cube & 10x10 Self-Return Suite (`20` Dossiers)",
        "00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md",
        [
            "Two-dimensional mathematical notation partitions into **5 spatial displacements** — adjacency `3x`, horizontal fraction bar $\\frac{a}{b}$, upward superscript $x^k$, downward subscript $x_i$, and enclosing aperture `( ... )` — across the 16 codewords of `[8,4,4]` (`1 + 3 + 4 + 4 + 3 + 1 = 16`).",
            "Distinguishes **Motion** inside a scene ($x \\mapsto T(x)$) from **Rest** in standing relations ($\\mathrm{lhs} - \\mathrm{rhs} = 0$), removing traversal-order artifacts.",
            "Evaluates all 10 diagnostic aspects (`Who, What, When, Where, Why, How, Which way, With/And, Excluded/Alias, Whether/Or`) across a verified 100-cell self-return matrix.",
        ],
        [("PRESENTATION_DOSSIER.md", "`FOUNDATIONAL-PRESENTATION`")]
        + [(rel.split("/", 1)[1], lbl) for rel, lbl in _suite_items_by_home("PRESENTATION/README.md")[1:]],
    ),
    (
        "CONCEPTS",
        "Cross-Domain Concepts, 12 Continuum Pillars, Null-Place Scenes & ISO Standards (`30` Dossiers)",
        "00_SCENE_AND_INDEX_ATLAS.md",
        [
            "Establishes **12 parameter-free theorem pillars** across arbitrary moduli $(m, b)$, projective spaces $PG(r-1, q)$, discrete Dirichlet Green's kernels $C(s)^2 = \\frac{s}{2}T(s)$ ($\\operatorname{tr}(T_+(s)^{-1}) = 1$), Carl de Boor divided differences, Bockstein $p$-torsion, two's-complement `3x + 1` transfer, Four-Way Pinch & All-Splits `96.4%` seam-carry structure, `1.000x` `[8,4,4]` `EpochInverse` stream transducers & dual-moment $\\mathrm{GF}(8)$ ALUs, dispersive-gravitational/rectangular-BBP/SI/Bose–Fermi QEC, cographic $\\lambda(G)$ fault repair / polarized Horn closure / Golay `[24,12,8]`, and Dedekind–Kummer prime-ideal splitting / Euler-mass peeling / torus lenses.",
            "Classifies all **33 verified equation scenes** into **5 Null-Place Archetypes (`1 + 1 + 4 + 16 + 11 = 33`)** and proves why 3-cell scenes fail Boolean XOR closure via Lagrange's theorem.",
            "Couples exact algebraic tomography (`PRCT` across $S_7$: `30` $\\mathbb{F}_2$ kernels / `172` subspaces vs. `840` rational projectors, `4,680 / 4,680` $n$-hop Schreier Fano-line cocycle triples) with **4 international standards** (`MathML`, `ISO 80000-2`, `X3D`, `STEP B-Rep`).",
        ],
        [(rel.split("/", 1)[1], lbl) for rel, lbl in _suite_items_by_home("CONCEPTS/README.md")[1:]],
    ),
]


def generate_missing_folder_readmes(dossiers_root: Path = DOSSIERS_ROOT) -> List[str]:
    """Generate clean, GitHub-rendered `README.md` landing pages for managed dossier subdirectories.
    Never overwrites `demonstrators/README.md` (maintained as a standalone demonstrator suite)."""
    written: List[str] = []

    # 1. Single-dossier foundational folders (`demonstrators/` is never touched here)
    for folder, (title, target_md, key_identity, bit_fact) in sorted(_FOUNDATIONAL_FOLDER_CARDS.items()):
        if folder == "demonstrators":
            continue
        fdir = dossiers_root / folder
        if not fdir.is_dir():
            continue
        out_p = fdir / "README.md"
        body = "\n".join(
            [
                f"# {title}",
                "",
                f"**Standalone Dossier**: **[`{folder}/{target_md}`]({target_md})**",
                "",
                "## Key Identities & Structural Properties",
                "",
                f"- **Key Identity**: {key_identity}",
                f"- **7-Bit Complement & Invariant**: {bit_fact}",
                f"- **CLI Query**: `python3 methodologies/implicative_math_engine.py --lookup \"FOUNDATIONAL-{folder}\"`",
                "",
            ]
        )
        final_md = finalize_markdown_for_github(body, out_p, dossiers_root)
        out_p.write_text(final_md, encoding="utf-8")
        written.append(out_p.relative_to(dossiers_root).as_posix())

    # 2. Multi-file suite folders (`OPERATORS`, `NUMERALS`, `PRESENTATION`, `CONCEPTS`)
    for folder, title, atlas_md, identities, file_list in _SUBFOLDER_READMES:
        if folder == "demonstrators":
            continue
        fdir = dossiers_root / folder
        if not fdir.is_dir():
            continue
        out_p = fdir / "README.md"
        grid_lines = [
            "| # | Dossier | File |",
            "|---:|---|---|",
        ]
        for idx, (md_file, label) in enumerate(file_list, 1):
            lbl_fmt = label if label.startswith("`") else f"`{label}`"
            grid_lines.append(f"| `{idx}` | {lbl_fmt} | [`{md_file}`]({md_file}) |")
        introduction = f"**Comparative Atlas**: **[`{folder}/{atlas_md}`]({atlas_md})**"
        if folder == "CONCEPTS":
            introduction = (
                "Which observations hold together? [Spaces and digits can identify an unknown radix]"
                "(../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#what-can-the-spaces-and-digits-discern-together). "
                "In a different setting, [shared readings distinguish feasible fault patterns when every cut meets the stated bound]"
                "(https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md). "
                f"The [comparative atlas]({atlas_md}) indexes the underlying examples."
            )
        body = "\n".join(
            [
                f"# {title}",
                "",
                introduction,
                "",
                "## Key Identities & Structural Properties",
                "",
                *[f"- {h}" for h in identities],
                "",
                f"## Dossiers in `{folder}/` ({len(file_list)})",
                "",
                *grid_lines,
                "",
            ]
        )
        final_md = finalize_markdown_for_github(body, out_p, dossiers_root)
        out_p.write_text(final_md, encoding="utf-8")
        written.append(out_p.relative_to(dossiers_root).as_posix())

    # 2b. `FIELDS/README.md` (Field of Fields hub) + 8 Functionality-Field subfolder `README.md`s
    fields_root = dossiers_root / fftd.FIELDS_ROOT_NAME
    if fields_root.is_dir():
        fields_hub_p = fields_root / "README.md"
        fields_hub_md = finalize_markdown_for_github(
            fftd.render_fields_master_readme(), fields_hub_p, dossiers_root
        )
        fields_hub_p.write_text(fields_hub_md, encoding="utf-8")
        written.append(fields_hub_p.relative_to(dossiers_root).as_posix())

        for fspec in fftd.FUNCTIONALITY_FIELDS_8:
            fnum = fspec["field_num"]
            fslug = fspec["dir_slug"]
            fsub_dir = fields_root / fslug
            if not fsub_dir.is_dir():
                continue
            fsub_out = fsub_dir / "README.md"
            atlas_fn = fspec["atlas_filename"]
            fl_hex, fl_lbl = fspec["forma_flow_wt3"]
            st_hex, st_lbl = fspec["forma_static_wt4"]
            fgrid_lines = [
                "| # | Role | File |",
                "|---:|---|---|",
            ]
            if fnum == 7:
                fgrid_lines.append(
                    "| `0` | `Common LingCode` (Grammar, Case-Channel & 6-Lane Readhead Spec) | [`01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md`](01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md) |"
                )
            for idx, (rid, md_fn, short_lbl) in enumerate(fspec["role_files"], 1):
                lbl_disp = "`VAR-*` & `ς`" if md_fn == "VAR_TECHNICAL_BRANCHES_DOSSIER.md" else f"`{rid}` ({short_lbl.split(' ', 1)[-1].strip('()')})"
                fgrid_lines.append(f"| `{idx}` | {lbl_disp} | [`{md_fn}`]({md_fn}) |")
            fsub_body = "\n".join(
                [
                    f"# {fspec['suite_short_name']} (`{fspec['field_id']}`) — {fspec['short_title']}",
                    "",
                    f"**Macro-Field Comparative Atlas**: **[`{atlas_fn}`]({atlas_fn})** · **[Field of Fields Hub](../README.md)**",
                    "",
                    "## Field Scope & Hamming Right-Scoping",
                    "",
                    f"- **Field Scope & Compatibility Condition (${fspec['subtopos_symbol']}$)**: {fspec['lawvere_tierney_modality']}",
                    f"- **`[7,4,3]` / `[8,4,4]` Right-Scoping Pair**: `{fl_hex}` ({fl_lbl}; {fspec['rosetta_wt3_connector']}) $\\leftrightarrow$ `{st_hex}` ({st_lbl}; {fspec['rosetta_wt4_companion']}, `{fl_hex} ^ {st_hex} = 0x7F`).",
                    f"- **Complementary Axis Pair**: {fspec['counter_corollary_pair']}.",
                    *([f"- **Hosted Equation Scenes (`{len(fspec['hosted_scenes'])}`)**: `{', '.join(fspec['hosted_scenes'])}`."] if fspec["hosted_scenes"] else []),
                    *([f"- **Hosted Typed Operations (`{len(fspec['hosted_greek_ops'])}`)**: `{', '.join(fspec['hosted_greek_ops'])}`."] if fspec["hosted_greek_ops"] else []),
                    "",
                    f"## Co-Hosted Role Dossiers in `FIELDS/{fslug}/` ({len(fspec['role_files']) + (1 if fnum == 7 else 0)})",
                    "",
                    *fgrid_lines,
                    "",
                ]
            )
            fsub_final = finalize_markdown_for_github(fsub_body, fsub_out, dossiers_root)
            fsub_out.write_text(fsub_final, encoding="utf-8")
            written.append(fsub_out.relative_to(dossiers_root).as_posix())

    # 3. `methodologies/README.md` — Verification Engines, CLI Reference & Architecture
    meth_out = dossiers_root / "methodologies" / "README.md"
    meth_body = "\n".join(
        [
            "# Verification Engines, Interactive Tracers & Data Architecture (`methodologies/`)",
            "",
            "All mathematical identities, finite-domain scene checks, and lattice certificates in this repository execute deterministically in **Python `3.9+` using the standard library only** (`0` third-party dependencies), released under the **`Apache-2.0` license**. For all **19** standalone reference modules across number theory, Dedekind–Kummer prime ideals, physical `[7,4,3]` presentation instruments, discrete Green's kernels, stream journaling, lossless weight compression, quantized linear algebra, medical imaging SVD, relativistic radio science, quantum error correction, and computer algebra, see **[`../demonstrators/README.md`](../demonstrators/README.md)**.",
            "",
            "## Verification & CLI Entry Points",
            "",
            "```bash",
            "# 1. Run all 10 bit-level & physics mathematical traces:",
            "python3 methodologies/explore.py --all",
            "",
            "# 2. Run all 19 standalone domain demonstrators & 10 benchmarks:",
            "python3 demonstrators/run_all.py",
            "python3 benchmarks/run_benchmarks.py",
            "",
            "# 3. Verify all 12 parameter-free continuum pillars & export certificate:",
            "python3 methodologies/general_mathematics_continuum.py --self-test --export-json",
            "",
            "# 4. Query any of the 139 mathematical roles, symbols, scenes, or [8,4,4] parity seats:",
            "python3 methodologies/implicative_math_engine.py --lookup \"LAT-Q\"",
            "python3 methodologies/implicative_math_engine.py --intertwine \"LAT-Q\" \"OP-DOT\"",
            "",
            "# 5. Run the terminology/witness consistency verifier, whole-repository audit & clean-room gate (incl. E6 standalone):",
            "python3 methodologies/word_implication_scene_immune.py --self-test --audit-all",
            "python3 methodologies/completion_of_understanding.py --self-test --export-json --audit-all",
            "python3 methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom",
            "```",
            "",
            "## Module Map",
            "",
            "| Module | Responsibility |",
            "|---|---|",
            "| [`../demonstrators/README.md`](../demonstrators/README.md) | **19** standalone domain demonstrators (`Apache-2.0`). |",
            "| [`explore.py`](explore.py) | CLI mathematical tracers (`add-xor`, `ascii`, `division`, `fano`, `dot-product`, `three-rulers`, `all-splits`, `horizon-bit`, `epoch-stream`, `physics-quantum`). |",
            "| [`word_implication_scene_immune.py`](word_implication_scene_immune.py) | **20-Term Disjoint Terminology Ledger** & automated witness-count consistency verifier against `IMPLICATIVE_DOSSIER_ATLAS.json`. |",
            "| [`general_mathematics_continuum.py`](general_mathematics_continuum.py) | Exact integer & `Fraction` verifiers for all **12 Parameter-Free Continuum Pillars**. |",
            "| [`functionality_fields_topos_data.py`](functionality_fields_topos_data.py) | Eight Hamming-right-scoped **Functionality Fields (`FIELDS/01..08`)**, Vieta Galois trace (`=32`), SI case-space squares, `16`-codeword cross-script case-center partition, and Common `LingCode` 4-lane readhead. |",
            "| [`implicative_math_engine.py`](implicative_math_engine.py) | Finite-relation implication engine ($D(J; q) = E(J) \\setminus E(\\{q\\})$), 33-scene & 21-Greek-op evaluator, and CLI lookup. |",
            "| [`role_coordinates_and_null_places.py`](role_coordinates_and_null_places.py) | Coordinate projections $O(\\text{role}; x)$, isolated-projection vs. split-exact contrasts, and Null-Place classifiers across all 139 roles & 33 scenes. |",
            "| [`completion_of_understanding.py`](completion_of_understanding.py) | 12-attribute (`4096`) Duquenne-Guigues implication basis, witness microtable extractor, and whole-repository Markdown/GFM/link/math auditor. |",
            "| [`navigation_and_linking.py`](navigation_and_linking.py) | Relative role auto-linking, sequential `<- Prev \\| Next ->` navigation bars, folder `README.md` builder, and MathJax block-spacing guard. |",
            "| [`verify_and_build_dossiers.py`](verify_and_build_dossiers.py) | Deterministic builder synchronizing all standalone dossiers, atlases, and JSON certificates. |",
            "| [`toybox/`](toybox/tb09_mod_dossier.py) | Self-contained verification scripts (`tb09`..`tb12`) testing individual dossier identities. |",
            "",
        ]
    )
    meth_final = finalize_markdown_for_github(meth_body, meth_out, dossiers_root)
    meth_out.write_text(meth_final, encoding="utf-8")
    written.append(meth_out.relative_to(dossiers_root).as_posix())
    return written


def apply_github_polish_to_all_markdown(dossiers_root: Path = DOSSIERS_ROOT) -> int:
    """Apply `finalize_markdown_for_github` across every active `.md` file in `dossiers_root`."""
    count = 0
    for p in sorted(dossiers_root.rglob("*.md")):
        if any(part in ("Claude outputs", "__pycache__", ".git", ".github", ".director", "TEMPLATE", "norms_methods") for part in p.parts):
            continue
        if p.name in ("AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "paper.md"):
            continue
        orig = p.read_text(encoding="utf-8")
        updated = finalize_markdown_for_github(orig, p, dossiers_root)
        if updated != orig:
            p.write_text(updated, encoding="utf-8")
        count += 1
    return count


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="GitHub Navigation, Auto-Linking & De-OEIS Sanitizer")
    parser.add_argument("--generate-folder-readmes", action="store_true", help="Create/refresh README.md in all 16 subdirectories")
    parser.add_argument("--apply-all", action="store_true", help="Polish all active Markdown files for GitHub")
    args = parser.parse_args(argv)
    if args.generate_folder_readmes:
        w = generate_missing_folder_readmes(DOSSIERS_ROOT)
        print(f"Generated {len(w)} folder README.md files.")
    if args.apply_all:
        n = apply_github_polish_to_all_markdown(DOSSIERS_ROOT)
        print(f"Polished {n} active Markdown files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
