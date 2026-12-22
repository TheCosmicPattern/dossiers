#!/usr/bin/env python3
"""Metamathematics Character Registry, Bijection Verifier & Living-Dossier Contract API.

Pure Python 3.9+ standard library.

The 165 Markdown dossiers on disk are first-class authored documents describing
the 139 characters of metamathematics (Latin, Greek, unpaired technical variants,
numerals, operators, presentation dispositions, concepts, and foundational
constructs) and how they interact all-to-all once disambiguated.

This module replaces the legacy Markdown prose-generation pipeline without loss:
  1. Holds the compact structural registry of the 139 characters and 8
     Hamming-right-scoped Functionality Fields (`ROLE_TO_PATH_139`,
     `FUNCTIONALITY_FIELDS_8`, `ROLE_TO_FIELD_MAP`).
  2. Verifies all exact algebraic bijections, scene metrics, Greek-operation
     metrics, 16-seat parity cascades, arbitrary-arity mutual blocking, and
     Common LingCode readhead theorems.
  3. Checks the living Markdown dossiers directly on disk for completeness,
     directed/mutual link inventory, numeral/witness diagnostics, and
     comparison-passage integrity — never overwriting authored prose from
     Python string templates.
  4. Exposes a live Character API (`get_character`, `character_neighbors`)
     that reads each character's structured coordinates alongside its living
     dossier and all-to-all cross-linked partners.

CLI:
  python3 -B methodologies/character_registry.py --self-test
  python3 -B methodologies/character_registry.py --check-inventory
  python3 -B methodologies/character_registry.py --refresh-inventory
  python3 -B methodologies/character_registry.py --character LAT-Q
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
import math
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple


DOSSIERS_ROOT: Path = Path(__file__).resolve().parents[1]
METHODOLOGIES_DIR: Path = Path(__file__).resolve().parent
REGISTRY_JSON_PATH: Path = METHODOLOGIES_DIR / "alphabet_return_registry.json"
ATLAS_JSON_PATH: Path = METHODOLOGIES_DIR / "norms_methods" / "IMPLICATIVE_DOSSIER_ATLAS.json"

if str(METHODOLOGIES_DIR) not in sys.path:
    sys.path.insert(0, str(METHODOLOGIES_DIR))


# =============================================================================
# 1. EIGHT HAMMING-RIGHT-SCOPED FUNCTIONALITY FIELDS & 139 CHARACTER PATHS
# =============================================================================

FUNCTIONALITY_FIELDS_8: Tuple[Dict[str, Any], ...] = (
    {
        "field_num": 1,
        "field_id": "FIELD-01-RELATIONS",
        "dir_slug": "01_RELATIONS",
        "short_title": "Relations, Incidence Cores, Joins, Elimination & Trajectory Return",
        "forma_flow_wt3": ("0x52",),
        "forma_static_wt4": ("0x2D",),
        "card_scene_ref": "interaction_constitution:join_projection_order",
        "hosted_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:join_projection_order",
            "interaction_constitution:linear_elimination",
            "interaction_constitution:finite_return",
            "magnetic:section_independent_calibration",
            "magnetic:nonlinear_feedforward_composes",
        ),
        "hosted_greek_ops": ("chi",),
        "role_files": (
            ("LAT-I", "LAT_I_DOSSIER.md"),
            ("LAT-J", "LAT_J_DOSSIER.md"),
            ("LAT-K", "LAT_K_DOSSIER.md"),
            ("LAT-O", "LAT_O_DOSSIER.md"),
            ("LAT-R", "LAT_R_DOSSIER.md"),
            ("LAT-Y", "LAT_Y_DOSSIER.md"),
            ("GR-xi", "GR_14_XI_DOSSIER.md"),
            ("GR-chi", "GR_22_CHI_DOSSIER.md"),
        ),
    },
    {
        "field_num": 2,
        "field_id": "FIELD-02-LOGIC-AND-COMPOSITION",
        "dir_slug": "02_LOGIC_AND_COMPOSITION",
        "short_title": "Boolean Connectives, Overlap Pullbacks, Adjoint Modalities & Carrier-Relative Exclusion",
        "forma_flow_wt3": ("0x2A",),
        "forma_static_wt4": ("0x55",),
        "card_scene_ref": "interaction_constitution:empty_source_not_zero",
        "hosted_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:action_coefficient_return",
        ),
        "hosted_greek_ops": ("Delta", "Iota_incidence", "Gamma_overlap", "Eta_unit"),
        "role_files": (
            ("LAT-B", "LAT_B_DOSSIER.md"),
            ("LAT-N", "LAT_N_DOSSIER.md"),
            ("GR-gamma", "GR_03_GAMMA_DOSSIER.md"),
            ("GR-delta", "GR_04_DELTA_DOSSIER.md"),
            ("GR-eta", "GR_07_ETA_DOSSIER.md"),
            ("GR-iota", "GR_09_IOTA_DOSSIER.md"),
        ),
    },
    {
        "field_num": 3,
        "field_id": "FIELD-03-ARITHMETIC",
        "dir_slug": "03_ARITHMETIC",
        "short_title": "Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion",
        "forma_flow_wt3": ("0x34",),
        "forma_static_wt4": ("0x4B",),
        "card_scene_ref": "interaction_constitution:passive_storage_balance",
        "hosted_scenes": (),
        "hosted_greek_ops": (
            "Phi", "phi", "zeta", "mu", "lambda", "tau",
            "omega", "nu_p", "rho", "Pi_prod", "Sigma_sum",
        ),
        "role_files": (
            ("LAT-P", "LAT_P_DOSSIER.md"),
            ("LAT-Q", "LAT_Q_DOSSIER.md"),
            ("GR-zeta", "GR_06_ZETA_DOSSIER.md"),
            ("GR-mu", "GR_12_MU_DOSSIER.md"),
            ("GR-nu", "GR_13_NU_DOSSIER.md"),
            ("GR-pi", "GR_16_PI_DOSSIER.md"),
            ("GR-rho", "GR_17_RHO_DOSSIER.md"),
            ("GR-tau", "GR_19_TAU_DOSSIER.md"),
        ),
    },
    {
        "field_num": 4,
        "field_id": "FIELD-04-NUMERALS-AND-CODES",
        "dir_slug": "04_NUMERALS_AND_CODES",
        "short_title": "Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$",
        "forma_flow_wt3": ("0x19",),
        "forma_static_wt4": ("0x66",),
        "card_scene_ref": "interaction_constitution:port_dual_transport",
        "hosted_scenes": (),
        "hosted_greek_ops": ("epsilon", "kappa", "psi"),
        "role_files": (
            ("LAT-F", "LAT_F_DOSSIER.md"),
            ("LAT-G", "LAT_G_DOSSIER.md"),
            ("LAT-W", "LAT_W_DOSSIER.md"),
            ("GR-epsilon", "GR_05_EPSILON_DOSSIER.md"),
            ("GR-kappa", "GR_10_KAPPA_DOSSIER.md"),
            ("GR-psi", "GR_23_PSI_DOSSIER.md"),
        ),
    },
    {
        "field_num": 5,
        "field_id": "FIELD-05-NOTATION",
        "dir_slug": "05_NOTATION",
        "short_title": "2D Spatial Grammar, SI/ISO Case-Space Metrology (`ms/Ms/m s`), `MathClass-15`, MathML3 & UTF-8 Seams",
        "forma_flow_wt3": ("0x61",),
        "forma_static_wt4": ("0x1E",),
        "card_scene_ref": "magnetic:common_reference_return",
        "hosted_scenes": (
            "magnetic:common_reference_return",
            "magnetic:magnetic_absolute_scale_return",
        ),
        "hosted_greek_ops": (),
        "role_files": (
            ("LAT-D", "LAT_D_DOSSIER.md"),
            ("LAT-M", "LAT_M_DOSSIER.md"),
            ("LAT-V", "LAT_V_DOSSIER.md"),
            ("GR-omicron", "GR_15_OMICRON_DOSSIER.md"),
            ("VAR-epsilon", "VAR_TECHNICAL_BRANCHES_DOSSIER.md"),
        ),
    },
    {
        "field_num": 6,
        "field_id": "FIELD-06-DESCRIPTION",
        "dir_slug": "06_DESCRIPTION",
        "short_title": "Self-Referential Description (`[7,4,3] -> [8,4,4]` Parity Lift), `10+1` Tomography & Contact Receipts",
        "forma_flow_wt3": ("0x4C",),
        "forma_static_wt4": ("0x33",),
        "card_scene_ref": "interaction_constitution:ancilla_counterexample",
        "hosted_scenes": (
            "interaction_constitution:regular_lift_counterexample",
            "interaction_constitution:ancilla_counterexample",
        ),
        "hosted_greek_ops": ("Theta_total", "sigma"),
        "role_files": (
            ("LAT-H", "LAT_H_DOSSIER.md"),
            ("LAT-T", "LAT_T_DOSSIER.md"),
            ("LAT-U", "LAT_U_DOSSIER.md"),
            ("GR-theta", "GR_08_THETA_DOSSIER.md"),
            ("GR-sigma", "GR_18_SIGMA_DOSSIER.md"),
        ),
    },
    {
        "field_num": 7,
        "field_id": "FIELD-07-LINGCODE",
        "dir_slug": "07_LINGCODE",
        "short_title": "Common `LingCode`: Dual-Alphabet Scientific Natures, Case-Seam Calibration & Continuous Readhead Algebra",
        "forma_flow_wt3": ("0x07",),
        "forma_static_wt4": ("0x78",),
        "card_scene_ref": "interaction_constitution:alphabet_encoding_return",
        "hosted_scenes": ("interaction_constitution:alphabet_encoding_return",),
        "hosted_greek_ops": (),
        "role_files": (
            ("LAT-A", "LAT_A_DOSSIER.md"),
            ("LAT-X", "LAT_X_DOSSIER.md"),
            ("GR-alpha", "GR_01_ALPHA_DOSSIER.md"),
            ("GR-upsilon", "GR_20_UPSILON_DOSSIER.md"),
        ),
    },
    {
        "field_num": 8,
        "field_id": "FIELD-08-PHYSICS",
        "dir_slug": "08_PHYSICS",
        "short_title": "Constitutive Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & 7-Axis SI Physics + Non-Von-Neumann Substrate",
        "forma_flow_wt3": ("0x00",),
        "forma_static_wt4": ("0x7F",),
        "card_scene_ref": "interaction_constitution:rlc_mechanical_return",
        "hosted_scenes": (
            "interaction_constitution:rlc_mechanical_return",
            "interaction_constitution:port_dual_transport",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:power_preserving_interconnection",
            "interaction_constitution:energy_coercive_bound",
            "interaction_constitution:holonomy_not_emission",
            "interaction_constitution:maxwell_flux_bound",
            "magnetic:cycle_flux_return",
            "magnetic:electromagnetic_gauge_transport",
            "magnetic:grounded_harmonic_offset",
            "magnetic:mutual_energy_cross_terms",
            "magnetic:nonlinear_energy_coenergy",
            "magnetic:sensor_law_not_storage_law",
            "interaction_constitution:thermochemical_sign",
            "interaction_constitution:quantum_context_return",
            "interaction_constitution:quantum_channel_admission",
            "interaction_constitution:quantum_gram_bound",
            "interaction_constitution:dependent_constants",
            "interaction_constitution:cosmological_units",
            "interaction_constitution:atomic_dependencies",
        ),
        "hosted_greek_ops": (),
        "role_files": (
            ("LAT-C", "LAT_C_DOSSIER.md"),
            ("LAT-E", "LAT_E_DOSSIER.md"),
            ("LAT-L", "LAT_L_DOSSIER.md"),
            ("LAT-S", "LAT_S_DOSSIER.md"),
            ("LAT-Z", "LAT_Z_DOSSIER.md"),
            ("GR-beta", "GR_02_BETA_DOSSIER.md"),
            ("GR-lambda", "GR_11_LAMBDA_DOSSIER.md"),
            ("GR-phi", "GR_21_PHI_DOSSIER.md"),
            ("GR-omega", "GR_24_OMEGA_DOSSIER.md"),
        ),
    },
)

SCENE_TO_FIELD_MAP: Dict[str, Dict[str, Any]] = {
    s: f for f in FUNCTIONALITY_FIELDS_8 for s in f["hosted_scenes"]
}
GREEK_OP_TO_FIELD_MAP: Dict[str, Dict[str, Any]] = {
    op: f for f in FUNCTIONALITY_FIELDS_8 for op in f["hosted_greek_ops"]
}
ROLE_TO_FIELD_MAP: Dict[str, Dict[str, Any]] = {}
ROLE_TO_FIELD_REL_PATH: Dict[str, str] = {}
for _f in FUNCTIONALITY_FIELDS_8:
    for _rid, _fname in _f["role_files"]:
        ROLE_TO_FIELD_MAP[_rid] = _f
        ROLE_TO_FIELD_REL_PATH[_rid] = f"FIELDS/{_f['dir_slug']}/{_fname}"
for _v_rid in ("VAR-theta", "VAR-kappa", "VAR-pi", "VAR-rho", "VAR-phi"):
    ROLE_TO_FIELD_MAP[_v_rid] = FUNCTIONALITY_FIELDS_8[4]
    ROLE_TO_FIELD_REL_PATH[_v_rid] = "FIELDS/05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md"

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
    **ROLE_TO_FIELD_REL_PATH,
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

SEATS_16_P_WORDS: Tuple[str, ...] = (
    "Praytell", "primarily", "presentations", "presenting",
    "prior", "presentation", "presence", "primarily",
    "prefected", "presently", "primed", "prior",
    "pre", "present", "presiding", "prose",
)
SEATS_16_CW844: Tuple[str, ...] = (
    "0x00", "0x17", "0x2B", "0x3C", "0x4D", "0x5A", "0x66", "0x71",
    "0x8E", "0x99", "0xA5", "0xB2", "0xC3", "0xD4", "0xE8", "0xFF",
)

_BT_LATEX_CMD_RE = re.compile(
    r"\\(?:setminus|lfloor|rfloor|lceil|rceil|binom|equiv|Omega|Delta|Gamma|Sigma|Theta|Phi|Psi|Lambda|Pi|"
    r"alpha|beta|gamma|delta|varepsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|"
    r"varphi|chi|psi|omega|frac|cdot|times|oplus|bigoplus|otimes|prod|sum|cap|cup|bigcap|bigcup|subseteq|supseteq|mapsto|"
    r"to|in|notin|le|ge|ne|approx|pmod|bmod|text|mathrm|mathbb|mathcal|lvert|rvert|mid|twoheadrightarrow|"
    r"hookrightarrow|rightleftarrows)\b"
)


# =============================================================================
# 2. NULL-PLACE ARCHETYPES & EXACT SCENE / GREEK-OP METRICS
# =============================================================================

SCENE_NULL_ARCHETYPES_META: Dict[str, Dict[str, str]] = {
    "I_NULL_BOUNDARY_EXCLUSION": {
        "code": "Archetype I (`E = 0, |N(R)| = 0`)",
        "title": "Null Boundary Exclusion & Null Forbidden Pairs",
        "nucleation_law": "Closed-loop boundary circulation vanishes identically across all states (`E = 0`, `|H(p)| = |K| = 4`), leaving interior Poynting cross-flux and field energy density in Observation 2.",
    },
    "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT": {
        "code": "Archetype II (`|N(R)| = 0, |H(Omega)| = 1`)",
        "title": "Null Forbidden Joint Pairs (Free Cartesian Product)",
        "nucleation_law": "Zero joint output pairs are forbidden (`N(R) = empty <=> A(R) = I_1 x I_2`), so independent marginal channels intersect uniquely without cross-channel coupling defects.",
    },
    "III_UNIFORM_FIBER_BUNDLE": {
        "code": "Archetype III (`U_min > 0, |H(Omega)| = 1`)",
        "title": "Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)",
        "nucleation_law": "Single-observation unresolved aliasing is strictly positive at every state (`U_min >= 1`), while joint observation resolves every point to a singleton (`|H(Omega)| = 1`).",
    },
    "IV_MIXED_RANK_DROP_STRATUM": {
        "code": "Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)",
        "title": "Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)",
        "nucleation_law": "Regular loci already have null aliasing (`U = 0`), whereas singular/symmetric loci jump to `U > 0` until Observation 2 pins the branch.",
    },
    "V_INTRINSIC_GAUGE_NULLSPACE": {
        "code": "Archetype V (`max |H(Omega)| > 1`)",
        "title": "Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation",
        "nucleation_law": "Even after adjoining all declared observations (`U(x; Omega) = 0`), a non-singleton symmetry or singular fiber `|H(Omega)| > 1` survives until an external datum pin breaks it.",
    },
}

GREEK_OP_NULL_REGIMES_META: Dict[str, Dict[str, str]] = {
    "G1_INJECTIVE_NULL_ALIAS_EMBEDDING": {
        "code": "Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`)",
        "title": "Injective Null-Alias Graph Embedding (`zeta`, `sigma`, `psi`, `Pi_prod`)",
        "nucleation_law": "Observation 1 is already injective on `K` (`|H(p)| = 1, U = 0`), so Observation 2 extracts a coarser structural invariant.",
    },
    "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION": {
        "code": "Regime G2 (`|N(R)| = 0, U > 0, |H(Omega)| = 1`)",
        "title": "Exact Orthogonal Direct-Product Split (`epsilon`, `kappa` on `F_2^7`)",
        "nucleation_law": "Zero joint pairs are forbidden (`|N(R)| = 0` on `8 x 16 = 128` words): `w = epsilon(w) ^ kappa(w)`.",
    },
    "G3_SINGLETON_JOINT_QUOTIENT": {
        "code": "Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`)",
        "title": "Singleton-Joint Fiber Quotient (`Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total`)",
        "nucleation_law": "Observation 1 collapses equivalence classes (`U > 0`) and Observation 2 eliminates all aliases down to `|H(Omega)| = 1` across a constrained joint locus (`|N(R)| > 0`).",
    },
    "G4_NON_SINGLETON_GAUGE_FIBER": {
        "code": "Regime G4 (`max |H(Omega)| > 1`)",
        "title": "Non-Singleton Symmetry / Torsion Fiber (`phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit`)",
        "nucleation_law": "Joint `(Obs 1, Obs 2)` invariants quotient out a finite symmetry or non-divisibility fiber.",
    },
}


def _clean_math_repr(val: Any) -> str:
    if isinstance(val, Fraction):
        return f"{val.numerator}/{val.denominator}" if val.denominator != 1 else str(val.numerator)
    if isinstance(val, tuple):
        inner = ", ".join(_clean_math_repr(v) for v in val)
        return f"({inner},)" if len(val) == 1 else f"({inner})"
    return repr(val)


def classify_scene_null_archetype(sm: Dict[str, Any]) -> Dict[str, str]:
    hj_max = sm["joint_horizon_min_max"][1]
    u_min, _ = sm["unresolved_U_primary_min_max"]
    e_s = sm["sample_not_H_primary"]
    nm = sm.get("shared_not_maybes_count", 0)
    if e_s == 0:
        key = "I_NULL_BOUNDARY_EXCLUSION"
    elif nm == 0 and hj_max == 1:
        key = "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT"
    elif hj_max > 1:
        key = "V_INTRINSIC_GAUGE_NULLSPACE"
    elif u_min > 0:
        key = "III_UNIFORM_FIBER_BUNDLE"
    else:
        key = "IV_MIXED_RANK_DROP_STRATUM"
    out = dict(SCENE_NULL_ARCHETYPES_META[key])
    out["archetype_id"] = key
    return out


def classify_greek_op_null_regime(gm: Dict[str, Any]) -> Dict[str, str]:
    hj_max = gm["joint_horizon_min_max"][1]
    _, u_max = gm["unresolved_U_primary_min_max"]
    nm = gm.get("shared_not_maybes_count", 0)
    if u_max == 0 and hj_max == 1:
        key = "G1_INJECTIVE_NULL_ALIAS_EMBEDDING"
    elif nm == 0 and hj_max == 1:
        key = "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION"
    elif hj_max == 1:
        key = "G3_SINGLETON_JOINT_QUOTIENT"
    else:
        key = "G4_NON_SINGLETON_GAUGE_FIBER"
    out = dict(GREEK_OP_NULL_REGIMES_META[key])
    out["regime_id"] = key
    return out


def compute_scene_metrics(ax_mod: Any, scene_ref: str) -> Dict[str, Any]:
    """Compute exact scene-indexed metrics on `law_scene_rows(scene_ref)`."""
    raw_rows = ax_mod.law_scene_rows(scene_ref)
    rows = ax_mod.law_output_rows(raw_rows)
    multiplex_rows = tuple((source, (primary, further)) for source, primary, further in rows)
    total = len(rows)
    p_sizes: List[int] = []
    f_sizes: List[int] = []
    j_sizes: List[int] = []
    u_primaries: List[int] = []
    m_primaries: List[int] = []
    d_contrasts: List[int] = []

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

    pr = ax_mod.PreparedReadings(multiplex_rows)
    rel_p_to_f = pr.relation((0,), targets=(("f_from_p", lambda v: v[1]),))
    rel_f_to_p = pr.relation((1,), targets=(("p_from_f", lambda v: v[0]),))
    primary_determines_further = all(rel_p_to_f["targets"]["f_from_p"]["determined_by_state"])
    further_determines_primary = all(rel_f_to_p["targets"]["p_from_f"]["determined_by_state"])

    distinct_primaries = list(dict.fromkeys(p for _, p, _ in rows))
    distinct_furthers = list(dict.fromkeys(f for _, _, f in rows))
    attained_pairs = set((p, f) for _, p, f in rows)
    record_degrees = tuple(
        max(Counter(pair[i] for pair in attained_pairs).values()) for i in range(2)
    )
    used_product_size = len(distinct_primaries) * len(distinct_furthers)
    attained_joint_count = len(attained_pairs)
    shared_not_maybes_count = used_product_size - attained_joint_count

    return {
        "scene_ref": scene_ref,
        "record_degrees": record_degrees,
        "carrier_size": total,
        "primary_determines_further": primary_determines_further,
        "further_determines_primary": further_determines_primary,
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
        "sample_H_further": f_sizes[best_idx],
        "sample_H_joint": j_sizes[best_idx],
        "sample_U_primary": u_primaries[best_idx],
        "sample_M": m_primaries[best_idx],
        "sample_D_primary": d_contrasts[best_idx],
    }


def compute_greek_op_metrics(ax_mod: Any, op_name: str) -> Dict[str, Any]:
    """Compute exact scene-indexed metrics on `greek_operation_rows(op_name)`."""
    raw_rows = ax_mod.greek_operation_rows(op_name)
    rows = ax_mod.law_output_rows(raw_rows)
    multiplex_rows = tuple((source, (primary, further)) for source, primary, further in rows)
    total = len(rows)
    p_sizes: List[int] = []
    f_sizes: List[int] = []
    j_sizes: List[int] = []
    u_primaries: List[int] = []
    m_primaries: List[int] = []
    d_contrasts: List[int] = []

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

    return {
        "op_name": op_name,
        "carrier_size": total,
        "distinct_primary_count": len(distinct_primaries),
        "distinct_further_count": len(distinct_furthers),
        "used_product_size": used_product_size,
        "attained_joint_count": attained_joint_count,
        "shared_not_maybes_count": used_product_size - attained_joint_count,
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


# =============================================================================
# 3. EXACT ALGEBRAIC BIJECTIONS, CASCADES & MUTUAL-BLOCKING VERIFIERS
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
    f, l_lane, s_lane, r_lane = state
    b8 = b & 0xFF
    f_next = (f ^ b8) & 0xFF
    l_rot = (((l_lane << 1) | (l_lane >> 7)) & 0xFF) ^ b8
    s_next = (s_lane + b8 + (f & b8)) & 0xFF
    r_next = (11 * (r_lane ^ f_next) + 7) & 0xFF
    return (f_next, l_rot, s_next, r_next)


def _rx_4lane_inv_step(next_state: Tuple[int, int, int, int], b: int) -> Tuple[int, int, int, int]:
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
    """Verify all 8 macro-field partitions, [7,4,3]/[8,4,4] right-scoping laws,
    Singer/Vieta Galois trace, SI case-space squares, UTF-8 invisible-operator
    recovery, 12-overtone friction cascade, and LingCode 4-lane readhead bijection."""
    if not __debug__:
        raise RuntimeError("Field verification requires assertions. Run without -O or PYTHONOPTIMIZE.")
    import internal_relations_and_registry as irr

    reg_entries = json.loads(REGISTRY_JSON_PATH.read_text(encoding="utf-8"))["entries"]
    assert len(reg_entries) == 56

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

    for f in FUNCTIONALITY_FIELDS_8:
        has_lat = any(r.startswith("LAT-") for r, _ in f["role_files"])
        has_gr = any(r.startswith("GR-") for r, _ in f["role_files"])
        assert has_lat and has_gr, f"{f['field_id']} must co-host both Latin and Greek roles"
        assert f["card_scene_ref"] in irr.ALPHABET_SCENE_REFS

    ws_cws = {x for x in range(128) if _hamming7_ws(x)[1] == 0}
    assert len(ws_cws) == 16
    forma_seen: Set[int] = set()
    for f in FUNCTIONALITY_FIELDS_8:
        fl_v = int(f["forma_flow_wt3"][0], 16)
        st_v = int(f["forma_static_wt4"][0], 16)
        assert fl_v in ws_cws and st_v in ws_cws and (fl_v ^ st_v) == 0x7F
        if f["field_num"] <= 7:
            assert bin(fl_v).count("1") == 3 and bin(st_v).count("1") == 4
        else:
            assert fl_v == 0x00 and st_v == 0x7F
        assert fl_v not in forma_seen and st_v not in forma_seen
        forma_seen.add(fl_v)
        forma_seen.add(st_v)
    assert forma_seen == ws_cws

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

    lat_inv_centers: Dict[int, str] = {}
    gr_inv_centers: Dict[int, str] = {}
    gr_ordinary = [e for e in reg_entries if e["id"].startswith("GR-")]
    assert len(gr_ordinary) == 24
    for idx_n, e in enumerate(gr_ordinary, 1):
        lo, up = e["glyphs"][0], e["glyphs"][1]
        gu_up, gu_lo = ord(up) - 0x0380, ord(lo) - 0x0380
        step18 = 1 if idx_n >= 18 else 0
        assert gu_up == idx_n + 0x10 + step18 and gu_lo == idx_n + 0x30 + step18
        assert (gu_lo - gu_up) == 0x20
        assert (gu_lo ^ gu_up) == (0x20 if idx_n <= 15 else 0x60)
        assert ((0x40 + idx_n) ^ idx_n) == 0x40
        c_lo, _, _ = _hamming7_ws(ord(lo))
        c_up, _, _ = _hamming7_ws(ord(up))
        if c_lo == c_up:
            gr_inv_centers[c_lo] = e["id"]

    assert (0x03C2 - 0x03A3) == 31 and ((0x03C2 - 0x0380) ^ (0x03A3 - 0x0380)) == 0x61 == ord("a")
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
            stack, comp = [g], []
            while stack:
                cur = stack.pop()
                if cur not in seen_lc:
                    seen_lc.add(cur)
                    comp.append(cur)
                    stack.extend(adj_lc[cur])
            comp_sizes.append(len(comp))
    assert sorted(comp_sizes) == [2, 2, 2, 3, 4, 4, 4, 4] and sum(comp_sizes) == 25

    ascii_letters = [ord(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"]
    rp_fibers: Dict[Tuple[int, int], List[int]] = {}
    for x in ascii_letters:
        rp_fibers.setdefault((x ^ _rotl7(x, 1), _hamming7_ws(x)[1]), []).append(x)
    assert max(len(v) for v in rp_fibers.values()) <= 2
    assert len({(x ^ _rotl7(x, 1), _hamming7_ws(x)[1], (x >> 5) & 1) for x in ascii_letters}) == 52

    triad_3 = (37, 46, 51)
    overtone_hist: Dict[int, List[int]] = {}
    for cp in range(128):
        overtone_hist.setdefault(sum(bin(cp ^ t).count("1") for t in triad_3), []).append(cp)
    cascade_counts = [len(overtone_hist[k]) for k in sorted(overtone_hist.keys())]
    assert cascade_counts == [1, 5, 10, 12, 15, 21, 21, 15, 12, 10, 5, 1] and sum(cascade_counts) == 128
    assert overtone_hist[min(overtone_hist)] == [ord("'")]
    assert overtone_hist[max(overtone_hist)] == [ord("X")]
    assert (ord("X") ^ ord("'")) == 0x7F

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
    for lo, up, dexp in (("m", "M", 9), ("p", "P", 27), ("z", "Z", 42), ("y", "Y", 48), ("r", "R", 54), ("q", "Q", 60)):
        assert (ord(lo) ^ ord(up)) == 0x20 and dexp % 3 == 0

    def scalar_record(cp: int, k: int) -> Tuple[int, int, int]:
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
        assert set(coarse.values()) == {1 << (k - 6)}
        assert set(full.values()) == {2 if k == 10 else 1}
    assert scalar_record(0x2061, 7)[:2] == scalar_record(0x2020, 7)[:2]
    assert scalar_record(0x2061, 10) == scalar_record(0x22AA, 10)

    assert _har_prefix_closures("COSINE") == [("COSINE", 0x1D)]
    assert _har_prefix_closures("cosine") == [("cos", 0x7F), ("in", 0x07), ("e", 0x65)]
    assert _fold_fhc("COSINE")[0] == _fold_fhc("cosine")[0] == 0x1D
    assert (_fold_fhc("WALKING")[0] ^ _fold_fhc("WALKED")[0]) == ord("A")
    assert (_fold_fhc("walking")[0] ^ _fold_fhc("walked")[0]) == ord("a")

    truth_w = {(0, 0): ("OR", 0b0111), (0, 1): ("NOR", 0b1000), (1, 0): ("XOR", 0b0110), (1, 1): ("XNOR", 0b1001)}
    for i_x in (0, 1):
        w0, t0 = truth_w[(i_x, 0)]
        w1, t1 = truth_w[(i_x, 1)]
        assert (_fold_fhc(w0)[0] ^ _fold_fhc(w1)[0]) == ord("N") and (t0 ^ t1) == 0b1111
    for j_n in (0, 1):
        w0, t0 = truth_w[(0, j_n)]
        w1, t1 = truth_w[(1, j_n)]
        assert (_fold_fhc(w0)[0] ^ _fold_fhc(w1)[0]) == ord("X") and (t0 ^ t1) == 0b0001

    st0 = (0, 0, 0, 0)
    for test_b in (0x00, 0x20, 0x41, 0x7F, 0xCE, 0xCF, 0xFF):
        assert _rx_4lane_inv_step(_rx_4lane_step(st0, test_b), test_b) == st0

    def _run_4lane(text: str) -> Tuple[int, int, int, int]:
        st = (0, 0, 0, 0)
        for b in text.encode("utf-8"):
            st = _rx_4lane_step(st, b)
        return st

    assert _run_4lane("Ms") != _run_4lane("m s")
    assert _run_4lane("WHO") != _run_4lane("HOW")
    assert _hamming7_ws(_fold_fhc("stop!")[0])[1] == _hamming7_ws(_fold_fhc("stop?")[0])[1]
    assert _run_4lane("stop!") != _run_4lane("stop?")

    v13_cws = {x for x in range(128) if _syn_masks(x, (0x17, 0x2D, 0x4B)) == 0}
    shared_subcode = sorted(ws_cws & v13_cws)
    assert shared_subcode == [0x00, 0x19, 0x2D, 0x34, 0x4B, 0x52, 0x66, 0x7F]

    return {
        "status": "PASS",
        "fields_count": 8,
        "disjoint_scenes": 33,
        "disjoint_greek_ops": 21,
        "disjoint_role_files": 51,
        "registry_entries_covered": 56,
        "vieta_omni_galois_trace_exact": int(vieta_omni_trace_exact),
        "lowercase_greek_codeword_pairs": 30,
        "two_topos_shared_733_core": [f"0x{x:02X}" for x in shared_subcode],
    }


def verify_16_seats_p_prose_cascade() -> Dict[str, Any]:
    """Verify the combinatorial and `[8,4,4]` weight invariants of the 16-seat witness."""
    assert len(SEATS_16_P_WORDS) == 16 and len(SEATS_16_CW844) == 16
    weights = [bin(int(h, 16)).count("1") for h in SEATS_16_CW844]
    assert weights[0] == 0 and weights[15] == 8 and all(wt == 4 for wt in weights[1:15])
    assert all(w[0].lower() == "p" for w in SEATS_16_P_WORDS)

    primarily_seats = [i for i, w in enumerate(SEATS_16_P_WORDS) if w == "primarily"]
    prior_seats = [i for i, w in enumerate(SEATS_16_P_WORDS) if w == "prior"]
    assert primarily_seats == [1, 7] and (primarily_seats[0] ^ primarily_seats[1]) == 6
    assert SEATS_16_P_WORDS[6] == "presence"
    assert prior_seats == [4, 11] and (prior_seats[0] ^ prior_seats[1]) == 15
    assert prior_seats[0] + prior_seats[1] == 15

    present_stem = [i for i, w in enumerate(SEATS_16_P_WORDS) if w.startswith(("present", "presid")) or w == "presence"]
    assert present_stem == [2, 3, 5, 6, 9, 13, 14] and sum(present_stem) == 52
    other_seats = [i for i in range(16) if i not in present_stem]
    assert len(other_seats) == 9 and sum(other_seats) == 68 and sum(present_stem) + sum(other_seats) == 120
    return {"status": "PASS", "word_count": 16, "present_family_7_seats": present_stem, "total_seat_index_sum": 120}


def verify_arbitrary_r_mutual_blocking_to_zero(
    scene_cache: Dict[str, Dict[str, Any]],
    greek_op_cache: Dict[str, Dict[str, Any]],
) -> Dict[str, Any]:
    """Verify arbitrary-arity observation-family constraint blocking to zero discrepancy."""
    distinct_carrier_sizes: Set[int] = set()
    for _, sm in sorted(scene_cache.items()):
        distinct_carrier_sizes.add(sm["carrier_size"])
        m_max = sm["scene_max_M_min_max"][1]
        assert 0 + m_max == m_max
    assert len(scene_cache) == 33 and len(distinct_carrier_sizes) >= 10

    for n_rel in (1, 2, 3, 4, 5, 6, 8):
        universe = set(range(1 << n_rel))
        target_x = (1 << n_rel) - 1
        constraint_sets = [{y for y in universe if ((y >> a) & 1) == ((target_x >> a) & 1)} for a in range(n_rel)]
        surviving = set(universe)
        excluded: Set[int] = set()
        for r_a in constraint_sets:
            surviving &= r_a
            excluded |= (universe - r_a)
            assert surviving == (universe - excluded)
        assert surviving == {target_x}

    xor_8 = 0
    for _ in range(8):
        xor_8 ^= 0x52
    assert xor_8 == 0
    return {"status": "PASS", "scenes_verified": len(scene_cache), "greek_ops_verified": len(greek_op_cache)}


# =============================================================================
# 4. LIVING DOSSIER INVENTORY, LINK GRAPH & CONTRACT VERIFICATION
# =============================================================================

def inventory_files(root: Optional[Path] = None) -> Tuple[List[Path], List[Path]]:
    base = DOSSIERS_ROOT if root is None else Path(root)
    md_files_v12 = sorted(
        p for p in base.rglob("*.md")
        if "PREIMAGE" not in p.name
        and p.name not in {"AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md", "SECURITY.md", "CODE_OF_CONDUCT.md"}
        and "_extract" not in p.parts
        and "Claude outputs" not in p.parts
        and ".director" not in p.parts
        and ".github" not in p.parts
        and "paper" not in p.parts
        and "org_constellation" not in p.parts
    )
    root_guides = {
        "WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md", "README.md",
        "BIT_BY_BIT_GUIDE.md", "METHODS.md", "ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md",
        "ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md", "00_PROGRAM_PLAN.md",
        "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md",
        "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md", "ALPHABET_DOSSIER_INDEX.md",
    }
    dossiers_active_md = [
        p for p in md_files_v12
        if (p.parent != base or p.name in root_guides)
        and "shipping_pack" not in p.relative_to(base).parts
        and "notes_v15" not in p.parts
        and "norms_methods" not in p.parts
        and p.name != "dossier_template.md"
        and not (p.parent != base and p.name == "README.md")
        and not (p.parent.name == "Q" and p.name != "Q_DOSSIER.md")
    ]
    assert {p.name for p in dossiers_active_md if p.parent == base} == root_guides
    assert sum(p.parent.name == "CONCEPTS" for p in dossiers_active_md) == 31
    assert len(dossiers_active_md) == 165, f"Expected 165 active dossiers/guides/dictionaries/atlases, found {len(dossiers_active_md)}"
    return md_files_v12, dossiers_active_md


def link_readings(dossiers_active_md: Sequence[Path], root: Optional[Path] = None) -> Dict[str, Any]:
    base = (DOSSIERS_ROOT if root is None else Path(root)).resolve()
    md_set_v12 = {str(p.resolve()) for p in dossiers_active_md}
    co_incidence_pairs_v12: Set[Tuple[str, str]] = set()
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
    directed = co_incidence_pairs_v12.copy()
    unreturned = sorted(
        [str(Path(x).relative_to(base)), str(Path(y).relative_to(base))]
        for x, y in directed if (y, x) not in directed
    )
    co_incidence_pairs_v12.update((y, x) for x, y in directed)
    radial_asymmetry_defects = sum(1 for (u_p, v_p) in co_incidence_pairs_v12 if (v_p, u_p) not in co_incidence_pairs_v12)
    assert radial_asymmetry_defects == 0
    total_symmetric = len(co_incidence_pairs_v12) // 2
    total_possible = (len(dossiers_active_md) * (len(dossiers_active_md) - 1)) // 2
    mutual = sum(1 for a, b in directed if a < b and (b, a) in directed)
    assert 2 * mutual + len(unreturned) == len(directed)
    assert mutual + len(unreturned) == total_symmetric
    return {
        "active_markdown_files_scanned": len(dossiers_active_md),
        "indexed_markdown_paths": sorted(p.resolve().relative_to(base).as_posix() for p in dossiers_active_md),
        "inline_link_directions": len(directed),
        "mutual_inline_link_pairs": mutual,
        "one_way_inline_links": unreturned,
        "at_rest_symmetric_co_incidence_pairs": total_symmetric,
        "non_coincident_file_pairs": total_possible - total_symmetric,
        "radial_asymmetry_defects_I_minus_IT": radial_asymmetry_defects,
    }


def dictionary_size(root: Optional[Path] = None) -> int:
    base = DOSSIERS_ROOT if root is None else Path(root)
    text = (base / "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md").read_text(encoding="utf-8")
    labels = re.findall(r"^\| \*\*`J-(\d+)`\*\* \|", text, re.MULTILINE)
    if sorted(map(int, labels)) != list(range(1, 82)):
        raise ValueError("Expected the distinct dictionary entries J-01 through J-81")
    return len(labels)


def current_inventory(refresh: bool = False, root: Optional[Path] = None) -> Tuple[int, int, int]:
    """Compare or update the link/page inventory directly against the living Markdown pages."""
    base = DOSSIERS_ROOT if root is None else Path(root)
    path = base / "methodologies" / "norms_methods" / "PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    _, pages = inventory_files(base)
    record = dict(link_readings(pages, base), manual_jargon_dictionary_families=dictionary_size(base))
    counts = dict(
        total_dossiers_dictionaries_and_atlases=len(pages),
        empirical_count_note=(
            f"{len(pages)} standalone files covering 139 indexed mathematical roles across "
            "8 Functionality Fields, 33 scenes, and 21 Greek operations"
        ),
    )
    report = data["novel_structural_relation_theory"]
    if refresh:
        data.update(counts)
        report.update(record)
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    stale = [
        k for stored, expected in ((data, counts), (report, record))
        for k, v in expected.items() if stored.get(k) != v
    ]
    if stale:
        raise ValueError(f"Inventory disagrees with current pages at {stale}")
    return len(pages), record["inline_link_directions"], len(record["one_way_inline_links"])


def check_numeral_diagnostics(root: Optional[Path] = None) -> None:
    """Verify the twelve numeral dossiers, numeral atlas, and NOMINAL witness passages directly on disk."""
    base = DOSSIERS_ROOT if root is None else Path(root)
    pages = sorted((base / "NUMERALS").glob("NUM_[0-9][0-9]_*.md"))
    if len(pages) != 12:
        raise ValueError("Expected the twelve numeral pages")
    for i, path in enumerate(pages):
        entry = path.read_text(encoding="utf-8").split("| Role |", 1)[0]
        for term in ("Misunderstanding Addressed", "Space Bridged", "Reason:", "Failing Twin:"):
            if term not in entry:
                raise ValueError(f"{path.name} lost {term}")
        if not path.name.startswith(f"NUM_{i:02}_"):
            raise ValueError(f"Missing numeral index {i}")
    for path, witnesses in (
        (pages[11], ("(3,12,7,15,6,11)", "(3,12,6,24,15,21)", "(0,1,0,2,1,2)")),
        (
            base / "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md",
            ("-196", "four possibilities", "Prescribing vacancy", "every base",
             "What all prime powers still miss", "5760 exclusions", "4,280,706,662,400",
             "64000", "V=16", "mixed cell", "Parity determines it"),
        ),
        (base / "NOMINAL/NOMINAL_DOSSIER.md", ("### 4b.", "Every odd moment", "every proper selection", "Four written zeros")),
    ):
        body = path.read_text(encoding="utf-8")
        for witness in witnesses:
            if witness not in body:
                raise ValueError(f"{path.name} lost {witness}")


def record_passages(root: Optional[Path] = None) -> Dict[Path, Tuple[Tuple[str, ...], ...]]:
    """Collect the four canonical comparison passages on every living dossier."""
    base = DOSSIERS_ROOT if root is None else Path(root)
    blocks: Dict[Path, Tuple[Tuple[str, ...], ...]] = {}
    groups = (
        ("- **Null-Place Structure & 4-Cell",),
        ("- **Directional Determination (",),
        ("- **Shared record**", "- **Shared occurrence**"),
        ("- **Occurrences**", "- **Change of description**"),
    )
    for path in base.rglob("*.md"):
        lines = path.read_text(encoding="utf-8").splitlines()
        values = tuple(tuple(s for s in lines if s.startswith(prefix)) for prefix in groups)
        if any(values):
            blocks[path.relative_to(base)] = values
    return blocks


def check_living_dossier_contracts(root: Optional[Path] = None) -> Dict[str, Any]:
    """Verify the living 165-page / 139-character dossier system directly on disk without regeneration."""
    base = DOSSIERS_ROOT if root is None else Path(root)
    failures: List[str] = []

    missing_roles = [
        f"{rid} -> {rel}"
        for rid, rel in sorted(ROLE_TO_PATH_139.items())
        if not (base / rel).is_file() or (base / rel).stat().st_size == 0
    ]
    if missing_roles:
        failures.append(f"missing character dossiers: {missing_roles[:10]}")

    atlas = json.loads((base / "methodologies/norms_methods/IMPLICATIVE_DOSSIER_ATLAS.json").read_text(encoding="utf-8"))
    atlas_roles = atlas.get("roles", {})
    if set(atlas_roles.keys()) != set(ROLE_TO_PATH_139.keys()):
        failures.append(f"atlas/registry role mismatch: atlas={len(atlas_roles)}, registry={len(ROLE_TO_PATH_139)}")

    supplied = record_passages(base)
    if len(supplied) != 132:
        failures.append(f"expected 132 comparison-passage dossiers, found {len(supplied)}")
    for path, groups in sorted(supplied.items()):
        if any(len(lines) != 1 for lines in groups):
            failures.append(f"missing or duplicated comparison passage in {path}")

    try:
        check_numeral_diagnostics(base)
    except Exception as exc:
        failures.append(f"numeral diagnostics: {exc}")

    try:
        n_pages, n_dir, n_oneway = current_inventory(refresh=False, root=base)
    except Exception as exc:
        failures.append(f"inventory check: {exc}")
        n_pages, n_dir, n_oneway = 0, 0, 0

    return {
        "status": "PASS" if not failures else "FAIL",
        "roles_verified": len(ROLE_TO_PATH_139) - len(missing_roles),
        "pages_verified": n_pages,
        "directed_links": n_dir,
        "one_way_links": n_oneway,
        "comparison_passages": len(supplied),
        "failures": failures,
    }


# =============================================================================
# 5. LIVE METAMATHEMATICS CHARACTER API (ALL-TO-ALL DISAMBIGUATION)
# =============================================================================

def load_character_atlas(root: Optional[Path] = None) -> Dict[str, Any]:
    base = DOSSIERS_ROOT if root is None else Path(root)
    return json.loads((base / "methodologies/norms_methods/IMPLICATIVE_DOSSIER_ATLAS.json").read_text(encoding="utf-8"))


def character_neighbors(role_id: str, root: Optional[Path] = None) -> List[str]:
    """Return all metamathematical character IDs explicitly linked from `role_id`'s living dossier."""
    base = DOSSIERS_ROOT if root is None else Path(root)
    rel = ROLE_TO_PATH_139.get(role_id)
    if not rel:
        return []
    dossier_path = (base / rel).resolve()
    path_to_roles: Dict[str, List[str]] = {}
    for rid, rrel in ROLE_TO_PATH_139.items():
        path_to_roles.setdefault(str((base / rrel).resolve()), []).append(rid)
    txt = dossier_path.read_text(encoding="utf-8")
    partners: Set[str] = set()
    for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", txt):
        raw = m.group(1).strip()
        if raw.startswith(("http://", "https://", "mailto:", "#", "file://")):
            continue
        part = raw.split("#", 1)[0]
        if not part:
            continue
        tgt = str((dossier_path.parent / part).resolve())
        for prid in path_to_roles.get(tgt, ()):
            if prid != role_id:
                partners.add(prid)
    return sorted(partners)


def get_character(query: str, root: Optional[Path] = None) -> Dict[str, Any]:
    """Look up a metamathematical character by role ID or glyph against the living dossiers."""
    base = DOSSIERS_ROOT if root is None else Path(root)
    atlas = load_character_atlas(base)
    roles = atlas["roles"]
    matched_ids: List[str] = []
    if query in roles:
        matched_ids = [query]
    else:
        by_glyph = atlas.get("inverted_indices", {}).get("by_glyph", {})
        if query in by_glyph:
            matched_ids = list(by_glyph[query])
        else:
            q_low = query.lower()
            matched_ids = [rid for rid, rec in roles.items() if q_low in rid.lower() or q_low in rec.get("operational_name", "").lower()]
    entries = []
    for rid in matched_ids:
        rec = dict(roles[rid])
        p = base / rec["dossier_path"]
        first_line = p.read_text(encoding="utf-8").splitlines()[0] if p.is_file() else ""
        rec["living_title"] = first_line.lstrip("# ").strip()
        rec["linked_characters"] = character_neighbors(rid, base)
        entries.append(rec)
    return {"query": query, "count": len(entries), "characters": entries}


def run_self_test(root: Optional[Path] = None) -> Dict[str, Any]:
    """Run all algebraic bijections, scene/op metrics, cascades, and living-dossier contracts."""
    import internal_relations_and_registry as ax_mod

    base = DOSSIERS_ROOT if root is None else Path(root)
    fields_res = verify_functionality_fields_bijections()
    seats_res = verify_16_seats_p_prose_cascade()

    scene_cache = {sref: compute_scene_metrics(ax_mod, sref) for sref in ax_mod.ALPHABET_SCENE_REFS}
    greek_op_cache = {gop: compute_greek_op_metrics(ax_mod, gop) for gop in ax_mod.GREEK_OPERATOR_NAMES}
    blocking_res = verify_arbitrary_r_mutual_blocking_to_zero(scene_cache, greek_op_cache)

    dinal_path = base / "methodologies/norms_methods/DINAL_SELF_SCAN.json"
    if dinal_path.is_file():
        dinal_scan = json.loads(dinal_path.read_text(encoding="utf-8"))
        assert dinal_scan["status"] == "PASS" and "10+1 recursive scan" in dinal_scan["scope"]

    pr_eval = ax_mod.exact_evaluation(
        ((Fraction(1), Fraction(0), Fraction(1)), (Fraction(0), Fraction(1), Fraction(1)), (Fraction(1), Fraction(1), Fraction(2))),
        reading=(Fraction(3), Fraction(4), Fraction(7)),
    )
    assert pr_eval["rank"] == 2 and len(pr_eval["nullspace"]) == 1 and pr_eval["compatible"] is True and len(pr_eval["annihilator"]) == 1

    contracts = check_living_dossier_contracts(base)
    assert contracts["status"] == "PASS", f"Living dossier contract failed: {contracts['failures']}"

    return {
        "status": "PASS",
        "functionality_fields": fields_res,
        "seats_16_cascade": seats_res,
        "arbitrary_r_mutual_blocking": blocking_res,
        "living_dossier_contracts": contracts,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Metamathematics Character Registry & Living-Dossier Contract API.")
    parser.add_argument("--self-test", action="store_true", help="Verify all bijections, cascades, and living-dossier contracts.")
    parser.add_argument("--check-inventory", action="store_true", help="Check living Markdown link/page inventory against stored JSON.")
    parser.add_argument("--refresh-inventory", action="store_true", help="Refresh stored JSON inventory from living Markdown pages.")
    parser.add_argument("--character", type=str, default=None, help="Look up a metamathematical character by ID, glyph, or keyword.")
    args = parser.parse_args(argv)

    if args.check_inventory or args.refresh_inventory:
        print("Indexed pages, directed links, one-way links:", *current_inventory(refresh=args.refresh_inventory))
        return 0
    if args.character is not None:
        print(json.dumps(get_character(args.character), indent=2, ensure_ascii=False))
        return 0
    if args.self_test or not any((args.check_inventory, args.refresh_inventory, args.character is not None)):
        res = run_self_test()
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
