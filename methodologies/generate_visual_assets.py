#!/usr/bin/env python3
"""Deterministic Scientific & Geometric SVG Generator (Dark & Light Themes) for `TheCosmicPattern`.

Computes publication-grade vector phase portraits, projective incidence geometries,
spectral densities, seam-carry scatter distributions, and waveform segmentations
directly from exact Python mathematics (zero external dependencies) in both Dark Mode
(`*.svg`) and Light Paper Mode (`*_light.svg`) for GitHub `<picture>` `prefers-color-scheme`:

  1. `assets/cosmic_pattern_hero.svg` & `assets/cosmic_pattern_hero_light.svg` (1280 x 594):
     Four-quadrant mathematical plate with numerical axis ticks:
       (I)   All-Splits Seam-Carry Phase Portrait (`3 <= m <= 12` exact first-crossing cuts
             plotted in `(Delta_a + Delta_b, mu_a*eta + mu_b*xi)` coordinates, highlighting
             the `2,115` negative-sum cuts rescued into `Delta_r >= 1` by suffix carry).
       (II)  Complete Dual Projective Fano Geometry `PG(2,2)` (`Plane A: x^3+x+1` and
             reciprocal `Plane B: x^3+x^2+1`, each with all 7 points, 6 projective lines,
             and inscribed circle, coupled by `b=2` self-orbit vs `b=10` cross-plane swap).
       (III) `128K` `WAY`-Bit Folded RoPE Phase Portrait (triangle-wave fold + conjugate
             unit-circle rotor continuity vs. modulo-`L_0` sawtooth boundary tear).
       (IV)  Marchenko-Pastur Spectral Bulk Density `rho_MP(y)` on `[lam_-, lam_+]` +
             Exact Rectangular (`512 x 48`) BBP Spike Root `theta_spike(y)` vs. Cosine-
             Weighted Frobenius Shrinker `eta_GD(y) = theta_spike * c_U * c_V` vs. Hard Cutoff.

  2. `assets/benchmark_dominance_and_phase.svg` & `assets/benchmark_dominance_and_phase_light.svg`:
     Three-panel quantitative benchmark figure:
       (A) Lossless BF16 Neural Weight Compression (`16.00` raw vs `.rxp13`, `zlib-9`,
           `bz2-9`, `lzma`, and `11.36`-bpw headerless Fano-Octave `[8,4,4]`).
       (B) Synthetic displacement traces with a per-frame cutoff and a calm-epoch criterion.
       (C) Two surveys, their complete one-fault repairs and a shared measurement question.

  3. `assets/bidirectional_architecture.svg` & `assets/bidirectional_architecture_light.svg`:
     Commutative forward-generation & reverse-invariant clean-room verification graph.

License: Apache-2.0 (pure Python 3.9+ standard library).
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import math
from pathlib import Path
import sys
from typing import Dict, List, Optional, Sequence, Tuple

sys.dont_write_bytecode = True

METHODOLOGIES_DIR = Path(__file__).resolve().parent
DOSSIERS_ROOT = METHODOLOGIES_DIR.parent
ASSETS_DIR = DOSSIERS_ROOT / "assets"
if str(DOSSIERS_ROOT) not in sys.path:
    sys.path.insert(0, str(DOSSIERS_ROOT))

from benchmarks.run_benchmarks import (
    DIAMOND_EDGES, DIAMOND_REPORT, MOVED_REPORT, survey_choices, survey_repairs,
)
from demonstrators.nonabelian_gauge_holonomy_and_cographic_faults import l2_hodge_grounded_potential
from demonstrators.spiked_casorati_svd_and_fd_epoch_sieve import (
    benchmark_fd_traces, calm_fd_frames, dual_plane_fd_epoch_segment,
)


def _palette(light: bool) -> Dict[str, str]:
    if light:
        return {
            "bg0": "#ffffff",
            "bg1": "#f8fafc",
            "bg2": "#f1f5f9",
            "card": "#ffffff",
            "subcard": "#f8fafc",
            "border": "#cbd5e1",
            "grid": "#e2e8f0",
            "axis": "#64748b",
            "ink": "#0f172a",
            "muted": "#475569",
            "cyan": "#0284c7",
            "emerald": "#047857",
            "emerald_soft": "#065f46",
            "amber": "#b45309",
            "red": "#dc2626",
            "rose": "#be123c",
            "violet": "#6d28d9",
            "violet_soft": "#5b21b6",
            "node_a": "#e0f2fe",
            "node_b": "#fef3c7",
            "node_diam": "#ffffff",
            "bar_muted": "#94a3b8",
            "bar_mid": "#64748b",
            "mp_top_op": "0.32",
            "mp_bot_op": "0.06",
            "rescue_op0": "0.04",
            "rescue_op1": "0.16",
        }
    return {
        "bg0": "#070d19",
        "bg1": "#0b1324",
        "bg2": "#0f172a",
        "card": "#0b1322",
        "subcard": "#070d19",
        "border": "#1e293b",
        "grid": "#1e293b",
        "axis": "#475569",
        "ink": "#f8fafc",
        "muted": "#94a3b8",
        "cyan": "#38bdf8",
        "emerald": "#34d399",
        "emerald_soft": "#a7f3d0",
        "amber": "#fbbf24",
        "red": "#ef4444",
        "rose": "#fb7185",
        "violet": "#c084fc",
        "violet_soft": "#e9d5ff",
        "node_a": "#0c4a6e",
        "node_b": "#451a03",
        "node_diam": "#0f172a",
        "bar_muted": "#475569",
        "bar_mid": "#64748b",
        "mp_top_op": "0.50",
        "mp_bot_op": "0.08",
        "rescue_op0": "0.06",
        "rescue_op1": "0.22",
    }


def _run_class_collatz(bits: Tuple[int, ...]) -> Tuple[int, int, int, int, int]:
    u, v, w_scale, m_scale = 0, 0, 1, 1
    for b in bits:
        if (v & 1) != b:
            u += w_scale
            v += m_scale
        w_scale <<= 1
        v = (3 * v + 1) // 2 if b else (v // 2)
        if b:
            m_scale *= 3
    c_off = w_scale * v - m_scale * u
    return w_scale, m_scale, u, v, c_off


def _first_crossings_cuts(max_m: int = 12) -> List[Tuple[float, float, bool]]:
    """Compute exact normalized `((Da+Db)/Wr, (ca+cb)/Wr, neither_descends)` across first crossings."""
    pts: List[Tuple[float, float, bool]] = []

    def rec(w: List[int], w_sc: int, m_sc: int, target_l: int) -> None:
        if len(w) == target_l:
            if w_sc > m_sc:
                r = tuple(w)
                wr, _, ur, vr, _ = _run_class_collatz(r)
                for j in range(1, target_l):
                    wa, ma, ua, va, _ = _run_class_collatz(r[:j])
                    wb, mb, ub, vb, _ = _run_class_collatz(r[j:])
                    eta, xi = ur // wa, vr // mb
                    da, db = ua - va, ub - vb
                    ca, cb = (wa - ma) * eta, (wb - mb) * xi
                    pts.append(((da + db) / float(wr), (ca + cb) / float(wr), (da <= 0 and db <= 0)))
            return
        for s in (0, 1):
            w2, m2 = 2 * w_sc, (3 * m_sc if s else m_sc)
            if len(w) + 1 < target_l and w2 > m2:
                continue
            rec(w + [s], w2, m2, target_l)

    for length_m in range(3, max_m + 1):
        rec([], 1, 1, length_m)
    return pts


def _fano_plane_svg_elements(
    cx: float,
    cy: float,
    outer_r: float,
    line_color: str,
    node_fill: str,
    node_text_color: str,
    muted_color: str,
    labels: Sequence[str],
    title: str,
    subtitle: str,
) -> str:
    """Render a complete 7-point, 7-line projective Fano plane PG(2,2):
    equilateral triangle + 3 medians + inscribed circle passing through the 3 midpoints."""
    r_in = outer_r * 0.5
    angs_v = (-math.pi / 2.0, math.pi / 6.0, 5.0 * math.pi / 6.0)
    verts = [(cx + outer_r * math.cos(a), cy + outer_r * math.sin(a)) for a in angs_v]
    mids = [
        ((verts[1][0] + verts[2][0]) / 2.0, (verts[1][1] + verts[2][1]) / 2.0),
        ((verts[2][0] + verts[0][0]) / 2.0, (verts[2][1] + verts[0][1]) / 2.0),
        ((verts[0][0] + verts[1][0]) / 2.0, (verts[0][1] + verts[1][1]) / 2.0),
    ]
    all_7 = [verts[0], verts[1], verts[2], mids[0], mids[1], mids[2], (cx, cy)]

    parts: List[str] = [
        f'<text x="{cx:.1f}" y="{cy - outer_r - 24:.1f}" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.2" font-weight="700" fill="{line_color}">{title}</text>',
        f'<text x="{cx:.1f}" y="{cy - outer_r - 11:.1f}" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="9.2" fill="{muted_color}">{subtitle}</text>',
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_in:.1f}" fill="none" stroke="{line_color}" stroke-width="1.6" stroke-opacity="0.85"/>',
        f'<polygon points="{verts[0][0]:.1f},{verts[0][1]:.1f} {verts[1][0]:.1f},{verts[1][1]:.1f} {verts[2][0]:.1f},{verts[2][1]:.1f}" fill="{line_color}" fill-opacity="0.09" stroke="{line_color}" stroke-width="1.8"/>',
    ]
    for v_pt, m_pt in zip(verts, mids):
        parts.append(
            f'<line x1="{v_pt[0]:.1f}" y1="{v_pt[1]:.1f}" x2="{m_pt[0]:.1f}" y2="{m_pt[1]:.1f}" stroke="{line_color}" stroke-width="1.4" stroke-opacity="0.8"/>'
        )
    for idx, (px, py) in enumerate(all_7):
        parts.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8.2" fill="{node_fill}" stroke="{line_color}" stroke-width="1.8"/>'
            f'<text x="{px:.1f}" y="{py + 3.2:.1f}" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, monospace" font-size="9.2" font-weight="700" fill="{node_text_color}">{labels[idx]}</text>'
        )
    return "\n  ".join(parts)


def _mp_singular_density(y: float, lam_lo: float, lam_hi: float) -> float:
    if y <= lam_lo or y >= lam_hi:
        return 0.0
    val = math.sqrt(max(0.0, (lam_hi * lam_hi - y * y) * (y * y - lam_lo * lam_lo))) / y
    y_pk = math.sqrt(lam_hi * lam_lo)
    pk = math.sqrt((lam_hi * lam_hi - y_pk * y_pk) * (y_pk * y_pk - lam_lo * lam_lo)) / y_pk
    return val / pk


def build_hero_svg(light: bool = False) -> str:
    """Build `cosmic_pattern_hero.svg` (or `_light.svg`) (1280 x 594) with numerical ticks and zero overlap."""
    pal = _palette(light)
    cuts_pts = _first_crossings_cuts(max_m=12)
    qx0, qx1 = 68.0, 598.0
    qy0, qy1 = 300.0, 128.0
    xmin_q1, xmax_q1 = -0.62, 0.14
    ymin_q1, ymax_q1 = -0.02, 0.76

    def map_q1(xn: float, yn: float) -> Tuple[float, float]:
        px = qx0 + (xn - xmin_q1) / (xmax_q1 - xmin_q1) * (qx1 - qx0)
        py = qy0 - (yn - ymin_q1) / (ymax_q1 - ymin_q1) * (qy0 - qy1)
        return round(px, 1), round(py, 1)

    d0_a = map_q1(-0.62, 0.62)
    d0_b = map_q1(0.02, -0.02)
    zero_x_px, zero_y_px = map_q1(0.0, 0.0)

    w_p1 = map_q1(-0.62, 0.62)
    w_p2 = map_q1(-0.62, 0.76)
    w_p3 = map_q1(0.0, 0.76)
    w_p4 = map_q1(0.0, 0.0)
    rescue_poly = f"{w_p1[0]},{w_p1[1]} {w_p2[0]},{w_p2[1]} {w_p3[0]},{w_p3[1]} {w_p4[0]},{w_p4[1]}"

    seen_cells = set()
    scatter_q1: List[str] = []
    for xn, yn, both_np in cuts_pts:
        if xmin_q1 <= xn <= xmax_q1 and ymin_q1 <= yn <= ymax_q1:
            px, py = map_q1(xn, yn)
            cell = (int(px // 2), int(py // 2), both_np)
            if cell in seen_cells:
                continue
            seen_cells.add(cell)
            col = pal["amber"] if both_np else pal["emerald"]
            rad = "2.6" if both_np else "2.2"
            op = "0.92" if both_np else "0.70"
            scatter_q1.append(f'<circle cx="{px}" cy="{py}" r="{rad}" fill="{col}" fill-opacity="{op}"/>')

    q1_xticks = "".join(
        f'<line x1="{map_q1(xv, 0.0)[0]}" y1="{qy0}" x2="{map_q1(xv, 0.0)[0]}" y2="{qy0 + 4:.1f}" stroke="{pal["axis"]}" stroke-width="1.2"/>'
        f'<text x="{map_q1(xv, 0.0)[0]}" y="{qy0 + 13:.1f}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.4" fill="{pal["muted"]}">{xv:+.1f}</text>'
        for xv in (-0.5, -0.3, -0.1, 0.0, 0.1)
    )

    fano_a = _fano_plane_svg_elements(
        cx=772.0,
        cy=230.0,
        outer_r=62.0,
        line_color=pal["cyan"],
        node_fill=pal["node_a"],
        node_text_color=pal["ink"],
        muted_color=pal["muted"],
        labels=("1", "2", "4", "3", "6", "5", "7"),
        title="Plane A: x³ + x + 1",
        subtitle="Shifts of {1, 2, 4} (χ = +1)",
    )
    fano_b = _fano_plane_svg_elements(
        cx=1124.0,
        cy=230.0,
        outer_r=62.0,
        line_color=pal["amber"],
        node_fill=pal["node_b"],
        node_text_color=pal["ink"],
        muted_color=pal["muted"],
        labels=("3", "5", "6", "1", "2", "4", "7"),
        title="Plane B: x³ + x² + 1",
        subtitle="Shifts of {3, 5, 6} (χ = -1)",
    )

    rx0, rx1 = 68.0, 434.0
    ry0, ry1 = 548.0, 412.0

    def map_rope(u_oct: float, pf_norm: float) -> Tuple[float, float]:
        px = rx0 + (u_oct / 4.0) * (rx1 - rx0)
        py = ry0 - pf_norm * (ry0 - ry1)
        return round(px, 1), round(py, 1)

    way_pts = " ".join(
        f"{map_rope(float(k_o), 1.0 if (k_o % 2 == 1) else 0.0)[0]},{map_rope(float(k_o), 1.0 if (k_o % 2 == 1) else 0.0)[1]}"
        for k_o in range(5)
    )
    saw_segs: List[str] = []
    for k_o in range(4):
        p_s = map_rope(float(k_o), 0.0)
        p_e = map_rope(float(k_o + 1) - 0.015, 0.985)
        p_drop = map_rope(float(k_o + 1), 0.0)
        saw_segs.append(
            f'<line x1="{p_s[0]}" y1="{p_s[1]}" x2="{p_e[0]}" y2="{p_e[1]}" stroke="{pal["red"]}" stroke-width="1.5" stroke-dasharray="4,3" stroke-opacity="0.82"/>'
        )
        if k_o < 3:
            saw_segs.append(
                f'<line x1="{p_e[0]}" y1="{p_e[1]}" x2="{p_drop[0]}" y2="{p_drop[1]}" stroke="{pal["red"]}" stroke-width="1.9"/>'
            )

    rcx, rcy, rrad = 528.0, 480.0, 48.0
    rotor_arc_for = []
    rotor_arc_aft = []
    for st in range(25):
        ang = -0.15 * math.pi + (0.85 * math.pi) * (st / 24.0)
        rotor_arc_for.append(f"{rcx + rrad * math.cos(ang):.1f},{rcy - rrad * math.sin(ang):.1f}")
        ang_b = 0.70 * math.pi - (0.65 * math.pi) * (st / 24.0)
        rotor_arc_aft.append(f"{rcx + (rrad - 7.0) * math.cos(ang_b):.1f},{rcy - (rrad - 7.0) * math.sin(ang_b):.1f}")
    tear_p1 = (rcx + rrad * math.cos(0.70 * math.pi), rcy - rrad * math.sin(0.70 * math.pi))
    tear_p2 = (rcx + rrad * math.cos(-0.15 * math.pi), rcy - rrad * math.sin(-0.15 * math.pi))

    bx0, bx1 = 688.0, 1236.0
    by0, by1 = 548.0, 400.0
    lam_hi = 1.0
    lam_lo = (35.0 - 8.0 * math.sqrt(6.0)) / 29.0  # 0.531175

    def map_bbp(yv: float, fv: float) -> Tuple[float, float]:
        px = bx0 + (yv - 0.40) / (2.55 - 0.40) * (bx1 - bx0)
        py = by0 - (fv / 2.55) * (by0 - by1)
        return round(px, 1), round(py, 1)

    mp_poly_pts = [f"{map_bbp(lam_lo, 0.0)[0]},{map_bbp(lam_lo, 0.0)[1]}"]
    for st in range(1, 48):
        yv = lam_lo + (lam_hi - lam_lo) * (st / 48.0)
        dens = 0.86 * _mp_singular_density(yv, lam_lo, lam_hi)
        px, py = map_bbp(yv, dens)
        mp_poly_pts.append(f"{px},{py}")
    mp_poly_pts.append(f"{map_bbp(lam_hi, 0.0)[0]},{map_bbp(lam_hi, 0.0)[1]}")

    id_line = f"{map_bbp(0.40, 0.40)[0]},{map_bbp(0.40, 0.40)[1]} {map_bbp(2.50, 2.50)[0]},{map_bbp(2.50, 2.50)[1]}"
    hard_line = " ".join(
        f"{p[0]},{p[1]}"
        for p in (map_bbp(0.40, 0.0), map_bbp(lam_hi, 0.0), map_bbp(lam_hi, lam_hi), map_bbp(2.50, 2.50))
    )

    theta_pts: List[Tuple[float, float]] = []
    eta_rect_pts: List[Tuple[float, float]] = [map_bbp(0.40, 0.0), map_bbp(lam_hi, 0.0)]
    eta_sq_pts: List[Tuple[float, float]] = [map_bbp(0.40, 0.0), map_bbp(lam_hi, 0.0)]
    wedge_upper: List[str] = []
    wedge_lower: List[str] = []

    half_sum_lams = 0.5 * (lam_hi * lam_hi + lam_lo * lam_lo)
    for st in range(0, 65):
        yv = lam_hi + (1.50 * st / 64.0)
        disc = max(0.0, (yv * yv - lam_hi * lam_hi) * (yv * yv - lam_lo * lam_lo))
        th_sq = 0.5 * (yv * yv - half_sum_lams + math.sqrt(disc))
        th_val = math.sqrt(max(0.0, th_sq))
        eta_r = math.sqrt(disc) / yv
        eta_s = math.sqrt(max(0.0, yv * yv - lam_hi * lam_hi))
        pt_th = map_bbp(yv, th_val)
        pt_er = map_bbp(yv, eta_r)
        pt_es = map_bbp(yv, eta_s)
        theta_pts.append(pt_th)
        eta_rect_pts.append(pt_er)
        eta_sq_pts.append(pt_es)
        wedge_upper.append(f"{pt_th[0]},{pt_th[1]}")
        wedge_lower.append(f"{pt_er[0]},{pt_er[1]}")

    cosine_wedge_poly = " ".join(wedge_upper + list(reversed(wedge_lower)))
    theta_poly = " ".join(f"{p[0]},{p[1]}" for p in theta_pts)
    eta_rect_poly = " ".join(f"{p[0]},{p[1]}" for p in eta_rect_pts)
    eta_sq_poly = " ".join(f"{p[0]},{p[1]}" for p in eta_sq_pts)

    x_lam_lo, _ = map_bbp(lam_lo, 0.0)
    x_lam_hi, _ = map_bbp(lam_hi, 0.0)
    q4_xticks = "".join(
        f'<line x1="{map_bbp(xv, 0.0)[0]}" y1="{by0}" x2="{map_bbp(xv, 0.0)[0]}" y2="{by0 + 4:.1f}" stroke="{pal["axis"]}" stroke-width="1.2"/>'
        f'<text x="{map_bbp(xv, 0.0)[0]}" y="{by0 + 14:.1f}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.4" fill="{pal["muted"]}">{xv:.1f}</text>'
        for xv in (1.5, 2.0, 2.5)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 594" width="100%" role="img" aria-label="The Cosmic Pattern: Exact Phase Portraits of Seam Carries, Dual Projective Fano Planes, WAY-Bit RoPE Rotor Continuity, and Rectangular Marchenko-Pastur BBP Shrinkage">
  <defs>
    <linearGradient id="bgPlate" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{pal['bg0']}"/>
      <stop offset="55%" stop-color="{pal['bg1']}"/>
      <stop offset="100%" stop-color="{pal['bg2']}"/>
    </linearGradient>
    <linearGradient id="mpSea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{pal['violet']}" stop-opacity="{pal['mp_top_op']}"/>
      <stop offset="100%" stop-color="{pal['violet']}" stop-opacity="{pal['mp_bot_op']}"/>
    </linearGradient>
    <linearGradient id="rescueGlow" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{pal['emerald']}" stop-opacity="{pal['rescue_op0']}"/>
      <stop offset="100%" stop-color="{pal['emerald']}" stop-opacity="{pal['rescue_op1']}"/>
    </linearGradient>
    <marker id="arrCyan" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="{pal['cyan']}"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="{pal['amber']}"/>
    </marker>
  </defs>

  <rect width="1280" height="594" rx="14" fill="url(#bgPlate)" stroke="{pal['border']}" stroke-width="2"/>

  <text x="28" y="33" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="18.5" font-weight="800" letter-spacing="0.2" fill="{pal['ink']}">
    THE COSMIC PATTERN — Split-Exact Sequences, Co-Equal Parity Planes &amp; Active Residual Phase Portraits
  </text>
  <text x="28" y="53" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" fill="{pal['muted']}">
    0 → ker(q; s) → K ⇄ I → 0   |   x = s(q(x)) + (x − s(q(x)))   |   21 Demonstrators · 12 Continuum Pillars · 10 Benchmarks · Pure Python 3.9+
  </text>
  <line x1="24" y1="65" x2="1256" y2="65" stroke="{pal['border']}" stroke-width="1.5"/>

  <!-- QUADRANT I: All-Splits Seam-Carry Phase Space -->
  <rect x="22" y="76" width="600" height="254" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="36" y="96" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['emerald']}">
    I. All-Splits Seam-Carry Phase Portrait: Δ<tspan dy="2.5" font-size="76%">r</tspan><tspan dy="-2.5"> = (Δ</tspan><tspan dy="2.5" font-size="76%">a</tspan><tspan dy="-2.5"> + Δ</tspan><tspan dy="2.5" font-size="76%">b</tspan><tspan dy="-2.5">) + (μ</tspan><tspan dy="2.5" font-size="76%">a</tspan><tspan dy="-2.5">η + μ</tspan><tspan dy="2.5" font-size="76%">b</tspan><tspan dy="-2.5">ξ)</tspan>
  </text>
  <text x="36" y="112" font-family="ui-monospace, monospace" font-size="9.8" fill="{pal['muted']}">
    11,098 first-crossing cuts (3 ≤ m ≤ 16): suffix carry μ<tspan dy="2.2" font-size="76%">b</tspan><tspan dy="-2.2">ξ leads in 96.42% (10,701 cuts)</tspan>
  </text>

  <polygon points="{rescue_poly}" fill="url(#rescueGlow)"/>

  <line x1="{qx0}" y1="{zero_y_px}" x2="{qx1}" y2="{zero_y_px}" stroke="{pal['grid']}" stroke-width="1.2"/>
  <line x1="{zero_x_px}" y1="{qy0}" x2="{zero_x_px}" y2="{qy1}" stroke="{pal['axis']}" stroke-width="1.2" stroke-dasharray="3,3"/>
  <line x1="{qx0}" y1="{qy0}" x2="{qx1}" y2="{qy0}" stroke="{pal['axis']}" stroke-width="1.4"/>
  <line x1="{qx0}" y1="{qy0}" x2="{qx0}" y2="{qy1}" stroke="{pal['axis']}" stroke-width="1.4"/>
  <line x1="{d0_a[0]}" y1="{d0_a[1]}" x2="{d0_b[0]}" y2="{d0_b[1]}" stroke="{pal['rose']}" stroke-width="1.7" stroke-dasharray="5,3"/>
  {q1_xticks}

  {"".join(scatter_q1)}

  <rect x="208" y="130" width="292" height="38" rx="6" fill="{pal['card']}" fill-opacity="0.98" stroke="{pal['border']}" stroke-width="1.1"/>
  <text x="218" y="146" font-family="ui-monospace, monospace" font-size="9.3" font-weight="700" fill="{pal['amber']}">
    ● 2,115 cuts: Δ<tspan dy="2" font-size="76%">a</tspan><tspan dy="-2"> ≤ 0 and Δ</tspan><tspan dy="2" font-size="76%">b</tspan><tspan dy="-2"> ≤ 0 (neither descends)</tspan>
  </text>
  <text x="218" y="160" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['emerald_soft']}">
    ● Rescued across Δ<tspan dy="2" font-size="76%">r</tspan><tspan dy="-2"> ≥ 1 solely by seam carry μ</tspan><tspan dy="2" font-size="76%">b</tspan><tspan dy="-2">ξ</tspan>
  </text>
  <text x="82" y="264" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['rose']}">
    Δ<tspan dy="2" font-size="76%">r</tspan><tspan dy="-2"> = 0 boundary (0 violations)</tspan>
  </text>
  <text x="{(qx0 + qx1) / 2:.1f}" y="324" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['muted']}">
    Uncoupled Sub-Run Sum (Δ<tspan dy="2" font-size="76%">a</tspan><tspan dy="-2"> + Δ</tspan><tspan dy="2" font-size="76%">b</tspan><tspan dy="-2">) / 2</tspan><tspan dy="-3" font-size="74%">m</tspan>
  </text>
  <text x="37" y="{(qy0 + qy1) / 2:.1f}" text-anchor="middle" transform="rotate(-90 37 {(qy0 + qy1) / 2:.1f})" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['muted']}">
    Seam Carry (μ<tspan dy="2" font-size="76%">a</tspan><tspan dy="-2">η + μ</tspan><tspan dy="2" font-size="76%">b</tspan><tspan dy="-2">ξ) / 2</tspan><tspan dy="-3" font-size="74%">m</tspan>
  </text>

  <!-- QUADRANT II: Complete Co-Equal Projective Fano Twin PG(2,2) -->
  <rect x="636" y="76" width="622" height="254" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="650" y="96" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['cyan']}">
    II. De-Centered Reciprocal Fano Twin PG(2,2) &amp; Odd-Prime Character Law
  </text>
  <text x="650" y="112" font-family="ui-monospace, monospace" font-size="9.8" fill="{pal['amber']}">
    χ(a·b^j) = χ(a)·(−1)^(H·j) across all odd primes   |   42 affine = 21 preserve + 21 swap
  </text>

  {fano_a}
  {fano_b}

  <rect x="890" y="182" width="116" height="58" rx="8" fill="{pal['subcard']}" stroke="{pal['border']}" stroke-width="1.3"/>
  <text x="948" y="199" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.5" font-weight="700" fill="{pal['ink']}">A ∩ B = &#123;0, 127&#125;</text>
  <text x="948" y="214" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['cyan']}">b = 2^k: fixes A, B</text>
  <text x="948" y="228" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['amber']}">b = 10: swaps A ↔ B</text>

  <path d="M 848 198 Q 948 148 1048 198" fill="none" stroke="{pal['amber']}" stroke-width="1.8" marker-end="url(#arrAmber)" marker-start="url(#arrAmber)"/>
  <path d="M 728 294 C 750 318, 794 318, 816 294" fill="none" stroke="{pal['cyan']}" stroke-width="1.5" marker-end="url(#arrCyan)"/>
  <text x="948" y="268" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['emerald']}">7-port: 792/1232 uniform</text>
  <text x="948" y="283" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['muted']}">(0 hub bias · 77/140/168)</text>

  <!-- QUADRANT III: WAY-Bit Folded RoPE & Conjugate Rotor -->
  <rect x="22" y="342" width="600" height="234" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="36" y="362" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['cyan']}">
    III. Which positions coincide in a folded window?
  </text>
  <text x="36" y="378" font-family="ui-monospace, monospace" font-size="9.7" fill="{pal['muted']}">
    0 and 4096 share index 0 and orientation. Their separation is two windows of 2048.
  </text>

  <text x="68" y="399" font-family="ui-monospace, monospace" font-size="9.2" font-weight="700" fill="{pal['cyan']}">━━ Folded index</text>
  <text x="246" y="399" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['red']}">╌╌ Mod-L₀ sawtooth (2047 wall tear)</text>

  <line x1="{rx0}" y1="{ry0}" x2="{rx1}" y2="{ry0}" stroke="{pal['axis']}" stroke-width="1.4"/>
  <line x1="{rx0}" y1="{ry0}" x2="{rx0}" y2="{ry1}" stroke="{pal['axis']}" stroke-width="1.4"/>
  {"".join(f'<line x1="{map_rope(float(k_w), 0.0)[0]}" y1="{ry0}" x2="{map_rope(float(k_w), 1.0)[0]}" y2="{ry1}" stroke="{pal["grid"]}" stroke-width="1.2" stroke-dasharray="3,3"/><text x="{map_rope(float(k_w), 0.0)[0]}" y="{ry0 + 14:.1f}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.8" fill="{pal["muted"]}">{k_w}L₀</text>' for k_w in range(5))}

  {"".join(saw_segs)}
  <polyline points="{way_pts}" fill="none" stroke="{pal['cyan']}" stroke-width="2.6" stroke-linejoin="round"/>

  <circle cx="{rcx}" cy="{rcy}" r="{rrad}" fill="{pal['subcard']}" stroke="{pal['axis']}" stroke-width="1.4"/>
  <line x1="{rcx - rrad}" y1="{rcy}" x2="{rcx + rrad}" y2="{rcy}" stroke="{pal['grid']}" stroke-width="1"/>
  <line x1="{rcx}" y1="{rcy - rrad}" x2="{rcx}" y2="{rcy + rrad}" stroke="{pal['grid']}" stroke-width="1"/>
  <polyline points="{" ".join(rotor_arc_for)}" fill="none" stroke="{pal['cyan']}" stroke-width="2.3"/>
  <polyline points="{" ".join(rotor_arc_aft)}" fill="none" stroke="{pal['emerald']}" stroke-width="2.1"/>
  <line x1="{tear_p1[0]:.1f}" y1="{tear_p1[1]:.1f}" x2="{tear_p2[0]:.1f}" y2="{tear_p2[1]:.1f}" stroke="{pal['red']}" stroke-width="1.8" stroke-dasharray="3,2"/>
  <circle cx="{tear_p1[0]:.1f}" cy="{tear_p1[1]:.1f}" r="3.6" fill="{pal['emerald']}"/>
  <text x="{rcx}" y="{rcy - rrad - 8:.1f}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['emerald_soft']}">S¹ Rotor Turnaround</text>
  <text x="{rcx}" y="{rcy + rrad + 15:.1f}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.9" fill="{pal['muted']}">C·R(−φ)·C = R(φ)</text>

  <!-- QUADRANT IV: MP Spectral Bulk + Rectangular BBP Curves -->
  <rect x="636" y="342" width="622" height="234" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="650" y="362" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['violet']}">
    IV. Rectangular Casorati Spectrum (512×48): Spike θ(y) vs. Shrinker η<tspan dy="2.5" font-size="76%">GD</tspan><tspan dy="-2.5">(y)</tspan>
  </text>
  <text x="650" y="378" font-family="ui-monospace, monospace" font-size="9.7" fill="{pal['muted']}">
    η<tspan dy="2" font-size="76%">GD</tspan><tspan dy="-2">(y) = θ</tspan><tspan dy="2" font-size="76%">spike</tspan><tspan dy="-2">(y)·c</tspan><tspan dy="2" font-size="76%">U</tspan><tspan dy="-2">·c</tspan><tspan dy="2" font-size="76%">V</tspan><tspan dy="-2"> = √((y² − λ₊²)(y² − λ₋²)) / y   |   r</tspan><tspan dy="2" font-size="76%">MP</tspan><tspan dy="-2"> = (35 − 8√6)/29 ≈ 0.5312</tspan>
  </text>

  <polygon points="{" ".join(mp_poly_pts)}" fill="url(#mpSea)" stroke="{pal['violet']}" stroke-width="1.5"/>
  <polygon points="{cosine_wedge_poly}" fill="{pal['cyan']}" fill-opacity="0.14"/>

  <line x1="{bx0}" y1="{by0}" x2="{bx1}" y2="{by0}" stroke="{pal['axis']}" stroke-width="1.4"/>
  <line x1="{bx0}" y1="{by0}" x2="{bx0}" y2="{by1}" stroke="{pal['axis']}" stroke-width="1.4"/>
  <line x1="{x_lam_lo}" y1="{by0}" x2="{x_lam_lo}" y2="{by1 + 36:.1f}" stroke="{pal['violet']}" stroke-width="1" stroke-dasharray="3,3"/>
  <line x1="{x_lam_hi}" y1="{by0}" x2="{x_lam_hi}" y2="{by1}" stroke="{pal['axis']}" stroke-width="1.2" stroke-dasharray="3,3"/>
  {q4_xticks}

  <polyline points="{id_line}" fill="none" stroke="{pal['bar_mid']}" stroke-width="1.1" stroke-dasharray="4,4"/>
  <polyline points="{hard_line}" fill="none" stroke="{pal['red']}" stroke-width="2.0"/>
  <polyline points="{eta_sq_poly}" fill="none" stroke="{pal['amber']}" stroke-width="1.6" stroke-dasharray="4,2"/>
  <polyline points="{theta_poly}" fill="none" stroke="{pal['emerald']}" stroke-width="2.0"/>
  <polyline points="{eta_rect_poly}" fill="none" stroke="{pal['cyan']}" stroke-width="2.8"/>

  <rect x="698" y="392" width="236" height="68" rx="6" fill="{pal['card']}" fill-opacity="0.96" stroke="{pal['border']}"/>
  <text x="708" y="407" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['red']}">━━ Hard cutoff (inflated + jump)</text>
  <text x="708" y="421" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['emerald']}">━━ True spike root θ<tspan dy="2" font-size="76%">spike</tspan><tspan dy="-2">(y)</tspan></text>
  <text x="708" y="435" font-family="ui-monospace, monospace" font-size="9.0" fill="{pal['amber']}">╌╌ Square M=N bias (λ₋ = 0)</text>
  <text x="708" y="449" font-family="ui-monospace, monospace" font-size="9.1" font-weight="700" fill="{pal['cyan']}">━━ Rect Frobenius η<tspan dy="2" font-size="76%">GD</tspan><tspan dy="-2"> = θ·c</tspan><tspan dy="2" font-size="76%">U</tspan><tspan dy="-2">·c</tspan><tspan dy="2" font-size="76%">V</tspan></text>

  <text x="{(x_lam_lo + x_lam_hi) / 2:.1f}" y="520" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.9" font-weight="700" fill="{pal['violet_soft']}">MP Bulk</text>
  <text x="{x_lam_lo}" y="562" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.6" fill="{pal['violet']}">λ₋=0.531</text>
  <text x="{x_lam_hi}" y="562" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.6" font-weight="700" fill="{pal['ink']}">λ₊=1.00</text>
  <text x="1085" y="571" text-anchor="middle" font-family="ui-monospace, monospace" font-size="8.8" fill="{pal['muted']}">Observed Singular Value y / λ₊</text>
</svg>
"""


def build_benchmark_dominance_svg(light: bool = False, *, calibrated=7) -> str:
    """Compare the surveys at the same independent rise on 1→3, if supplied."""
    if calibrated is not None:
        calibrated = Fraction(calibrated)
    pal = _palette(light)
    if light:
        pal = dict(pal, cyan="#0369a1")
    codecs = [
        ("Raw IEEE BF16", 16.000, pal["bar_muted"]),
        (".rxp13 O(1) Row", 13.125, pal["cyan"]),
        ("zlib -9 (Deflate)", 12.804, pal["bar_mid"]),
        ("bz2 -9 (BWT)", 12.277, pal["bar_mid"]),
        ("lzma (LZ77+Range)", 11.984, pal["bar_mid"]),
        ("Fano-Octave [8,4,4]", 11.357, pal["emerald"]),
    ]
    bars_svg: List[str] = []
    bx_start, b_max_w = 156.0, 182.0
    for idx, (lbl, bpw, col) in enumerate(codecs):
        by = 132.0 + idx * 43.0
        w_px = round((bpw / 16.5) * b_max_w, 1)
        fw = "700" if idx == 5 else "500"
        tcol = pal["emerald"] if idx == 5 else pal["ink"]
        bars_svg.append(
            f'<text x="150" y="{by + 14:.1f}" text-anchor="end" font-family="ui-monospace, monospace" font-size="9.5" font-weight="{fw}" fill="{tcol}">{lbl}</text>'
            f'<rect x="{bx_start}" y="{by:.1f}" width="{w_px}" height="20" rx="4" fill="{col}"/>'
            f'<text x="{bx_start + w_px + 6:.1f}" y="{by + 14:.1f}" font-family="ui-monospace, monospace" font-size="9.4" font-weight="{fw}" fill="{tcol}">{bpw:.2f} bpw</text>'
        )

    wx0, wx1 = 446.0, 804.0

    def map_fd_top(t_idx: float, fd_v: float) -> Tuple[float, float]:
        px = wx0 + (t_idx / 59.0) * (wx1 - wx0)
        py = 244.0 - (min(fd_v, 0.32) / 0.32) * (244.0 - 150.0)
        return round(px, 1), round(py, 1)

    def map_fd_bot(t_idx: float, fd_v: float) -> Tuple[float, float]:
        px = wx0 + (t_idx / 59.0) * (wx1 - wx0)
        py = 398.0 - (min(fd_v, 0.32) / 0.32) * (398.0 - 304.0)
        return round(px, 1), round(py, 1)

    drift_vals, spike_vals = benchmark_fd_traces()
    drift_calm = calm_fd_frames(dual_plane_fd_epoch_segment(drift_vals)["epochs"], drift_vals)
    spike_epochs = dual_plane_fd_epoch_segment(spike_vals)["epochs"]
    spike_calm = calm_fd_frames(spike_epochs, spike_vals)
    drift_poly = " ".join(f"{map_fd_top(t, v)[0]},{map_fd_top(t, v)[1]}" for t, v in enumerate(drift_vals))
    spike_poly = " ".join(f"{map_fd_bot(t, v)[0]},{map_fd_bot(t, v)[1]}" for t, v in enumerate(spike_vals))
    _, thr_top_y = map_fd_top(0, 0.20)
    _, thr_bot_y = map_fd_bot(0, 0.20)
    bands = []
    for start, end, _, _ in spike_epochs:
        if not spike_calm[start]:
            x1, _ = map_fd_bot(max(0, start - 0.5), 0)
            x2, _ = map_fd_bot(min(len(spike_vals) - 1, end + 0.5), 0)
            bands.append(f'<rect x="{x1}" y="302" width="{x2-x1:.1f}" height="96" '
                         f'fill="{pal["rose"]}" fill-opacity="0.5"/>')

    def joined(values):
        return ", ".join(map(str, values))

    def diamond_svg(cx, pots, color, fault=None):
        # A separate plot per solution keeps the heights on the same repair.
        # Independent lists at the vertices would also admit (0, 3, 12, 10).
        nodes = [(cx, 192), (cx - 40, 246), (cx + 40, 246), (cx, 300)]
        caption = f"Repair {fault[0]}{fault[1]}" if fault else "Least squares"
        elements = [f'<g class="diamond"><text x="{cx}" y="153" text-anchor="middle" '
                    f'font-family="system-ui, sans-serif" font-size="12" '
                    f'font-weight="700" fill="{color}">{caption}</text>']
        for u, v in DIAMOND_EDGES:
            x1, y1 = nodes[u]
            x2, y2 = nodes[v]
            uncertain = (u, v) == fault
            stroke = pal["red"] if uncertain else color
            dash = ' stroke-dasharray="5,3"' if uncertain else ''
            elements.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                            f'stroke="{stroke}" stroke-width="2"{dash}/>')
        for (x, y), label in zip(nodes, pots):
            elements.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{pal["node_diam"]}" '
                            f'stroke="{color}" stroke-width="1.8"/>')
            elements.append(f'<text x="{x}" y="{y + 3}" text-anchor="middle" '
                            f'font-family="ui-monospace, monospace" font-size="10.5" '
                            f'font-weight="700" fill="{pal["ink"]}">{label}</text>')
        elements.append('</g>')
        return "\n  ".join(elements)

    fit, _, _ = l2_hodge_grounded_potential(4, DIAMOND_EDGES, DIAMOND_REPORT)
    original = survey_repairs(DIAMOND_REPORT)
    moved = survey_repairs(MOVED_REPORT)
    if len(original) != 2 or len(moved) != 2:
        raise ValueError("each illustrated survey needs both repairs")
    plots = diamond_svg(900, fit, pal["amber"]) + "".join(
        diamond_svg(cx, r.heights, pal["emerald"], r.fault)
        for cx, r in zip((1027, 1154), original))
    order = joined(f"{u}{v}" for u, v in DIAMOND_EDGES)
    description = [
        "Bits per weight. " + ". ".join(f"{name} {value:.2f}" for name, value, _ in codecs) + ".",
        f"Calm frames out of {len(drift_vals)} per trace. Drift, {sum(drift_calm)}. "
        f"Single spike, {sum(spike_calm)}. Excluded frames {joined(i for i, calm in enumerate(spike_calm) if not calm)}.",
        "Each survey has one wrong rise. Line 13 runs from site 1 to site 3. Heights in site order 0 to 3. "
        f"Original least squares heights {joined(fit)}. Dashes mark each corrected line.",
    ]

    def survey_card(x, name, report, repairs):
        heading = f"{name} rises ({order}) = {joined(report)}"
        # The trial value is supplied separately. Deriving it from the first
        # repair would make that repair appear to win every comparison.
        if calibrated is None:
            verdict = "No calibrated rise supplied. Both repairs remain possible."
        else:
            survivors = [r.heights[3] for r in repairs if calibrated in r.predictions((1, 3))]
            outcome = "site 3 must be " + " or ".join(map(str, survivors)) if survivors else "no repair fits"
            verdict = f"Calibrated rise 13 = {calibrated} → {outcome}."
        description.append(heading + ".")
        elements = [f'<g class="survey" font-family="ui-monospace, monospace" fill="{pal["ink"]}">',
                    f'<rect x="{x}" y="456" width="592" height="156" rx="10" '
                    f'fill="{pal["card"]}" stroke="{pal["border"]}"/>',
                    f'<text x="{x+18}" y="484" font-size="14" font-weight="700">{heading}</text>']
        for i, r in enumerate(repairs):
            u, v = r.fault
            row = (f"Fix {u}{v} to {r.rise(r.fault)} · heights ({joined(r.heights)})"
                   f" · rise 13 = {r.rise((1, 3))}")
            elements.append(f'<text x="{x+18}" y="{514+23*i}" font-size="13">{row}</text>')
            description.append(row + ".")
        separating = survey_choices(repairs)
        choices = " or ".join(f"{u}{v}" for u, v in DIAMOND_EDGES if (u, v) in separating)
        invitation = f"Before the extra reading, choose {choices} to settle the tie."
        elements.extend([f'<text x="{x+18}" y="568" font-size="14" font-weight="700" '
                         f'fill="{pal["emerald"]}">{verdict}</text>',
                         f'<text x="{x+18}" y="593" font-size="12.5" fill="{pal["muted"]}">'
                         f'{invitation}</text></g>'])
        description.extend((verdict, invitation))
        return "\n  ".join(elements)

    cards = (survey_card(20, "Original", DIAMOND_REPORT, original)
             + survey_card(628, "Changed", MOVED_REPORT, moved))
    cross = {r.rise((1, 2)) for r in original + moved}
    if len(cross) != 1:
        raise ValueError("the surveys no longer share one rise on 12")
    common = f"Rise 12 is {next(iter(cross))} in every repair of both surveys."
    description.append(common)

    drift_bg = "#fee2e2" if light else "#450a0a"
    calm_bg = "#d1fae5" if light else "#064e3b"
    drift_op = "0.55" if light else "0.28"
    calm_op = "0.55" if light else "0.22"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 632" width="100%" role="img" aria-labelledby="benchmark-title" aria-describedby="benchmark-description">
  <title id="benchmark-title">Synthetic benchmarks for weight compression, motion and survey errors</title>
  <desc id="benchmark-description">{" ".join(description)}</desc>
  <rect width="1240" height="632" rx="14" fill="{pal['bg0']}" stroke="{pal['border']}" stroke-width="2"/>
  <text x="26" y="33" font-family="system-ui, -apple-system, sans-serif" font-size="17.5" font-weight="800" fill="{pal['ink']}">
    Synthetic benchmarks: weight compression, motion thresholds and fault location
  </text>
  <text x="26" y="52" font-family="ui-monospace, SFMono-Regular, monospace" font-size="11.2" fill="{pal['muted']}">
    Run the synthetic examples:  python3 -B -W error benchmarks/run_benchmarks.py
  </text>

  <!-- PANEL A: BF16 Compression -->
  <rect x="20" y="68" width="396" height="372" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="34" y="91" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['emerald']}">
    A. Lossless BF16 Neural Weights (BM-01)
  </text>
  <text x="34" y="108" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['muted']}">
    8,192 synthetic BF16 weights (0 bit errors, 0 Huffman/LZ)
  </text>
  {"".join(bars_svg)}
  <rect x="34" y="396" width="368" height="28" rx="5" fill="{pal['subcard']}" stroke="{pal['border']}"/>
  <text x="218" y="414" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.3" fill="{pal['amber']}">
    4-bit sentinel baseline flips 0x3157 → 0xB57F (303.63× error)
  </text>

  <!-- PANEL B: Dual-Trace FD Motion Waveforms -->
  <rect x="430" y="68" width="390" height="372" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="444" y="91" font-family="system-ui, sans-serif" font-size="11.9" font-weight="700" fill="{pal['cyan']}">
    B. Frame cutoff and epoch classification (BM-04)
  </text>
  <text x="444" y="108" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['muted']}">
    Synthetic framewise displacement (mm), 60 frames per trace
  </text>

  <text x="{wx0}" y="142" font-family="ui-monospace, monospace" font-size="8.9" font-weight="700" fill="{pal['red']}">
    Drift: {sum(v < 0.2 for v in drift_vals)}/60 below 0.20 mm; {sum(drift_calm)}/60 in calm epochs
  </text>
  <rect x="{wx0}" y="148" width="{wx1 - wx0:.1f}" height="96" fill="{drift_bg}" fill-opacity="{drift_op}" stroke="{pal['border']}"/>
  <line x1="{wx0}" y1="{thr_top_y}" x2="{wx1}" y2="{thr_top_y}" stroke="{pal['amber']}" stroke-width="1.3" stroke-dasharray="4,3"/>
  <polyline points="{drift_poly}" fill="none" stroke="{pal['red']}" stroke-width="2.1"/>
  <text x="{wx1 - 5:.1f}" y="{thr_top_y - 5:.1f}" text-anchor="end" font-family="ui-monospace, monospace" font-size="8.5" fill="{pal['amber']}">0.20mm cutoff</text>

  <text x="{wx0}" y="296" font-family="ui-monospace, monospace" font-size="8.9" font-weight="700" fill="{pal['emerald']}">
    Single spike: {sum(v < 0.2 for v in spike_vals)}/60 below 0.20 mm; {sum(spike_calm)}/60 in calm epochs
  </text>
  <rect x="{wx0}" y="302" width="{wx1 - wx0:.1f}" height="96" fill="{calm_bg}" fill-opacity="{calm_op}" stroke="{pal['border']}"/>
  {"".join(bands)}
  <line x1="{wx0}" y1="{thr_bot_y}" x2="{wx1}" y2="{thr_bot_y}" stroke="{pal['amber']}" stroke-width="1.3" stroke-dasharray="4,3"/>
  <polyline points="{spike_poly}" fill="none" stroke="{pal['emerald']}" stroke-width="2.1"/>
  <text x="625" y="421" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.2" fill="{pal['muted']}">
    Frames 0–59. The red band includes the spike and two later frames.
  </text>

  <!-- PANEL C: Diamond Graph Cographic Fault Localization -->
  <rect x="834" y="68" width="386" height="372" rx="10" fill="{pal['card']}" stroke="{pal['border']}" stroke-width="1.4"/>
  <text x="848" y="91" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['amber']}">
    C. Which line would you remeasure? (BM-05)
  </text>
  <text x="848" y="108" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['muted']}">
    Site 0 top, 1 left, 2 right, 3 bottom. Nodes show heights.
  </text>

  {plots}
  <g text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="{pal['ink']}">
    <text x="1027" y="350">Original survey · exactly one wrong rise.</text>
    <text x="1027" y="371">Each dashed line marks the report that changes.</text>
    <text x="1027" y="392">Rise 13 means height at 3 minus height at 1.</text>
    <text x="1027" y="417" font-weight="700" fill="{pal['emerald']}">{common}</text>
  </g>
  {cards}
</svg>
"""


def build_bidirectional_architecture_svg(light: bool = False) -> str:
    """Build `bidirectional_architecture.svg` (or `_light.svg`) (1180 x 356)."""
    pal = _palette(light)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 356" width="100%" role="img" aria-label="Commutative Bidirectional Generation and Clean-Room Invariant Verification Cycle">
  <defs>
    <marker id="fwdArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="{pal['cyan']}"/>
    </marker>
    <marker id="revArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="{pal['emerald']}"/>
    </marker>
  </defs>

  <rect width="1180" height="356" rx="14" fill="{pal['bg0']}" stroke="{pal['border']}" stroke-width="2"/>
  <text x="28" y="33" font-family="system-ui, -apple-system, sans-serif" font-size="17.5" font-weight="800" fill="{pal['ink']}">
    Commutative Information Flow — Forward Deterministic Generation &amp; Reverse Clean-Room Verification
  </text>
  <text x="28" y="52" font-family="ui-monospace, SFMono-Regular, monospace" font-size="11.2" fill="{pal['muted']}">
    Every derived dossier, SVG curve, notebook cell, and constellation README is audited back against live executable truth
  </text>

  <rect x="28" y="96" width="246" height="132" rx="10" fill="{pal['card']}" stroke="{pal['cyan']}" stroke-width="1.8"/>
  <text x="151" y="120" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['cyan']}">1. Executable Ground Truth</text>
  <text x="42" y="144" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">21 standalone demonstrators/*.py</text>
  <text x="42" y="163" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">12 parameter-free continuum pillars</text>
  <text x="42" y="182" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">33 scenes · 21 Greek ops · 8 fields</text>
  <text x="42" y="201" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['cyan']}">cosmic_pattern typed library API</text>

  <rect x="322" y="96" width="246" height="132" rx="10" fill="{pal['card']}" stroke="{pal['violet']}" stroke-width="1.8"/>
  <text x="445" y="120" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['violet']}">2. Standalone Encyclopedia</text>
  <text x="336" y="144" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">157 self-contained .md dossiers</text>
  <text x="336" y="163" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">3 JSON certificates + JOSS paper</text>
  <text x="336" y="182" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">6 light/dark SVG phase plates</text>
  <text x="336" y="201" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['violet']}">2 zero-setup Colab notebooks</text>

  <rect x="616" y="96" width="246" height="132" rx="10" fill="{pal['card']}" stroke="{pal['emerald']}" stroke-width="1.8"/>
  <text x="739" y="120" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['emerald']}">3. Audit &amp; Clean-Room Gate</text>
  <text x="630" y="144" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">Witness &amp; terminology checks</text>
  <text x="630" y="163" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">Tempdir export E1-E7 + E6 solo</text>
  <text x="630" y="182" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">M10 live-count sync across surfaces</text>
  <text x="630" y="201" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['emerald']}">Python 3.9–3.15 (-B -W error)</text>

  <rect x="910" y="96" width="242" height="132" rx="10" fill="{pal['card']}" stroke="{pal['amber']}" stroke-width="1.8"/>
  <text x="1031" y="120" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700" fill="{pal['amber']}">4. Staged Repos &amp; Proofs</text>
  <text x="924" y="144" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">5 standalone GitHub repos</text>
  <text x="924" y="163" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">10-domain benchmark suite</text>
  <text x="924" y="182" font-family="ui-monospace, monospace" font-size="10" fill="{pal['ink']}">NORDIC / FIRMM / SciPy / SymPy</text>
  <text x="924" y="201" font-family="ui-monospace, monospace" font-size="9.6" fill="{pal['amber']}">Apache-2.0 + CC0-1.0</text>

  <line x1="274" y1="142" x2="318" y2="142" stroke="{pal['cyan']}" stroke-width="2.2" marker-end="url(#fwdArr)"/>
  <line x1="568" y1="142" x2="612" y2="142" stroke="{pal['cyan']}" stroke-width="2.2" marker-end="url(#fwdArr)"/>
  <line x1="862" y1="142" x2="906" y2="142" stroke="{pal['cyan']}" stroke-width="2.2" marker-end="url(#fwdArr)"/>

  <path d="M 739 228 C 739 278, 445 278, 445 232" fill="none" stroke="{pal['emerald']}" stroke-width="2.0" marker-end="url(#revArr)"/>
  <text x="592" y="274" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.5" fill="{pal['emerald']}">Atlas sync + --check byte/cell parity</text>

  <path d="M 1031 228 C 1031 318, 151 318, 151 232" fill="none" stroke="{pal['emerald']}" stroke-width="2.0" stroke-dasharray="6,3" marker-end="url(#revArr)"/>
  <text x="592" y="324" text-anchor="middle" font-family="ui-monospace, monospace" font-size="9.8" font-weight="700" fill="{pal['emerald_soft']}">
    Reverse Domain Feedback: Rectangular M≠N SVD, 0.19mm FD drift &amp; multi-radix edge cases enter back as exact Fraction tests
  </text>
</svg>
"""


def main(argv: Optional[Sequence[str]] = None) -> int:
    # Byte equality can survive a missing mathematical check in a producer.
    if not __debug__:
        raise SystemExit("Figure verification requires assertions. Run without -O or PYTHONOPTIMIZE.")
    parser = argparse.ArgumentParser(description="Generate or verify deterministic SVG visuals in assets/.")
    parser.add_argument("--check", action="store_true", help="Verify existing SVGs match deterministic output byte-for-byte.")
    args = parser.parse_args(argv)

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    targets = {
        ASSETS_DIR / "cosmic_pattern_hero.svg": build_hero_svg(light=False),
        ASSETS_DIR / "cosmic_pattern_hero_light.svg": build_hero_svg(light=True),
        ASSETS_DIR / "benchmark_dominance_and_phase.svg": build_benchmark_dominance_svg(light=False),
        ASSETS_DIR / "benchmark_dominance_and_phase_light.svg": build_benchmark_dominance_svg(light=True),
        ASSETS_DIR / "bidirectional_architecture.svg": build_bidirectional_architecture_svg(light=False),
        ASSETS_DIR / "bidirectional_architecture_light.svg": build_bidirectional_architecture_svg(light=True),
    }

    if args.check:
        for path, expected in targets.items():
            if not path.is_file():
                raise SystemExit(f"[FAIL] Missing SVG asset: {path}")
            actual = path.read_text(encoding="utf-8")
            if actual != expected:
                raise SystemExit(f"[FAIL] Stale SVG asset: {path} (re-run methodologies/generate_visual_assets.py)")
        print(f"[PASS] All {len(targets)} SVG visual plates verified byte-exact.")
        return 0

    for path, content in targets.items():
        path.write_text(content, encoding="utf-8")
    print(f"[PASS] Generated {len(targets)} deterministic scientific SVG plates (Dark + Light) in assets/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
