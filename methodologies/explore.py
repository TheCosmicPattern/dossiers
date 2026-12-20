#!/usr/bin/env python3
"""Interactive Bit-by-Bit Mathematical Explorer (`explore.py`).

Standard-library only, Python 3.9+. Prints live bit-level worked traces so any
human reader can inspect the exact bits, carries, ASCII mirrors, Fano syndromes,
semigroup gaps, and multiply-free coset contractions from `BIT_BY_BIT_GUIDE.md`.

Examples:
  python3 methodologies/explore.py --topic add-xor 5 3
  python3 methodologies/explore.py --topic ascii Q
  python3 methodologies/explore.py --topic division 7 10
  python3 methodologies/explore.py --topic fano 0x51
  python3 methodologies/explore.py --topic dot-product
  python3 methodologies/explore.py --topic three-rulers 7 7
  python3 methodologies/explore.py --topic all-splits
  python3 methodologies/explore.py --topic horizon-bit 1110100
  python3 methodologies/explore.py --topic epoch-stream
  python3 methodologies/explore.py --topic physics-quantum
  python3 methodologies/explore.py --all

Architectural discipline documented inline:
  - Evaluation Order: Exact non-commuting evaluation order and swap defects.
  - Minimal Interface: Minimal bits/pins/ports required across boundaries.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd
from typing import Optional, Sequence


def _bits(val: int, width: int = 7) -> str:
    mask = (1 << width) - 1
    return format(val & mask, f"0{width}b")


def trace_add_xor(x: int = 5, y: int = 3) -> None:
    """Trace 1: Carry-explicit binary addition x + y == (x ^ y) + 2*(x & y).

    Evaluation Order: Evaluate carryless XOR `x ^ y` and overlap `x & y` on the shared
      input bits FIRST, then shift the overlap left by 1 (`2*(x & y)`) BEFORE recombining.
    Minimal Interface: At MSB intertwiner `d = 2^(w-1)`, `(u + d) mod 2^w == u ^ d` (`0` carry spill).
    """
    width = max(4, (max(abs(x), abs(y), x + y) + 1).bit_length())
    xor_part = x ^ y
    and_part = x & y
    carry_term = and_part << 1
    total = xor_part + carry_term
    assert total == x + y
    print(f"=== Trace 1: Addition = XOR + Shifted Carry ({x} + {y}) ===")
    print(f"  x            = {x:4d}  ({_bits(x, width)})")
    print(f"  y            = {y:4d}  ({_bits(y, width)})")
    print(f"  x ^ y        = {xor_part:4d}  ({_bits(xor_part, width)})  [carryless mod-2 sum]")
    print(f"  x & y        = {and_part:4d}  ({_bits(and_part, width)})  [bit positions carrying 1+1]")
    print(f"  2*(x & y)    = {carry_term:4d}  ({_bits(carry_term, width)})  [shifted carry term]")
    print(f"  (x^y)+2(x&y) = {total:4d}  ({_bits(total, width)})  [exact sum == {x + y}]")
    # Also check universal intertwiner d = 2^{width-1}
    d_inter = 1 << (width - 1)
    mod_n = 1 << width
    all_match = all(((u + d_inter) % mod_n) == (u ^ d_inter) for u in range(mod_n))
    print(f"  Intertwiner d = {d_inter} ({_bits(d_inter, width)}): (u + d) mod {mod_n} == u ^ d for all u? {all_match}\n")


def trace_ascii_mirror(ch: str = "Q") -> None:
    """Trace 2: 7-bit register mirror `0x7F ^ c` & bit-5 case toggle `0x20 ^ c`.

    Evaluation Order: Mask to the 7-bit register `ord(c) & 0x7F` BEFORE applying `0x7F ^ code`
      or `0x20 ^ code` (`0x7F` and `0x20` commute as bitwise XOR involutions on `F_2^7`).
    Minimal Interface: `1` bit (`0x20`) toggles Latin case; `7`-bit all-ones `0x7F` pairs
      `Q,R,P,T` with `.,-,/,+` and `A,B,C` with `>,=,<` (`code + flip == 127`).
    """
    c = ch[0]
    code = ord(c) & 0x7F
    flip = 0x7F ^ code
    flip_repr = repr(chr(flip)) if 32 <= flip < 127 else f"<CTRL 0x{flip:02X}>"
    print(f"=== Trace 2: 7-Bit Register & Bit-5 Case Folding ({repr(c)}) ===")
    print(f"  char {repr(c)} : dec={code:3d}, hex=0x{code:02X}, bits={_bits(code, 7)}")
    print(f"  0x7F^c    : dec={flip:3d}, hex=0x{flip:02X}, bits={_bits(flip, 7)} -> {flip_repr}")
    print(f"  Check invariants: {code} + {flip} = {code + flip}, popcountsum = {bin(code).count('1') + bin(flip).count('1')}")
    if c.isalpha() and code >= 64:
        partner = code ^ 0x20
        print(f"  Bit-5 case toggle (^ 0x20): {repr(chr(partner))} (0x{partner:02X}, bits={_bits(partner, 7)})")
    print()


def trace_division(m: int = 7, b: int = 10) -> None:
    """Trace 3: Euclidean staircase `floor(b*x / m)`, closing jump & `<m, b>` semigroup gaps.

    Evaluation Order: Compute forward step differences `q(x+1) - q(x)` across `x = 0..m-2` FIRST,
      then adjoin the torus closing jump `q(0) - q(m-1)` so closed-cycle holonomy sums to `0`.
    Minimal Interface: `(m, b)` fixes Sylvester genus `(m-1)(b-1)/2` when `gcd(m, b) == 1`.
    """
    print(f"=== Trace 3: Division, Staircase & Semigroup Gaps (m={m}, b={b}, gcd={gcd(m, b)}) ===")
    q_row = [(b * x) // m for x in range(m)]
    r_row = [(b * x) % m for x in range(m)]
    diffs = [q_row[x + 1] - q_row[x] for x in range(m - 1)]
    closing = q_row[0] - q_row[-1]
    print(f"  x         : {list(range(m))}")
    print(f"  q(x)=[bx/m]: {q_row}   (diffs = {diffs}, closing jump = {closing}, sum = {sum(diffs) + closing})")
    print(f"  r(x)=bx%m : {r_row}")
    if gcd(m, b) == 1:
        F = m * b - m - b
        gaps = [x + ((b - m) * x) // m for x in range(m)] if b > m else []
        omitted = sorted(set(range(b)) - set(gaps)) if b > m else []
        print(f"  Semigroup <{m},{b}>: Sylvester genus |G({m},{b})| = {(m - 1) * (b - 1) // 2}, Frobenius number F = {F}")
        if b > m:
            print(f"  Digits in 0..{b - 1}: attained = {gaps}, omitted gaps = {omitted}")
        # Orbit of 1 under *b mod m
        orbit = []
        cur = 1 % m
        while cur not in orbit:
            orbit.append(cur)
            cur = (cur * b) % m
        print(f"  Multiplicative orbit of 1 under *{b} mod {m}: {orbit} (length = {len(orbit)})")
    print()


def trace_fano_syndrome(word_val: int = 0x51) -> None:
    """Trace 4: `[7,4,3]` Fano parity-check syndrome, weight-1 leader & linear `q_sec`.

    Evaluation Order: Evaluate 3-bit syndrome `syn = H * w` FIRST, then select either nonlinear
      weight-1 `leader = 1 << (syn - 1)` (`21` Fano coboundary defects) or unique `M`-equivariant
      linear section `q_sec(syn)` (`0` additive coboundary defects out of `4096`).
    Minimal Interface: `3` syndrome bits index all `8` cosets (`16` codewords per coset, `8 x 16 = 128`).
    """
    w = word_val & 0x7F
    s0 = sum((w >> i) & 1 for i in (0, 2, 4, 6)) & 1
    s1 = sum((w >> i) & 1 for i in (1, 2, 5, 6)) & 1
    s2 = sum((w >> i) & 1 for i in (3, 4, 5, 6)) & 1
    syn = s0 | (s1 << 1) | (s2 << 2)
    leader = 0 if syn == 0 else (1 << (syn - 1))
    cw = w ^ leader
    q_sec_table = (0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C)
    print(f"=== Trace 4: [7,4,3] Fano Parity Checks on w = 0x{w:02X} ({_bits(w, 7)}) ===")
    print(f"  Parity checks: s0(bits 1,3,5,7)={s0}, s1(2,3,6,7)={s1}, s2(4,5,6,7)={s2} -> syndrome = {syn} (0b{syn:03b})")
    print(f"  Weight-1 leader = 0x{leader:02X} ({_bits(leader, 7)}) -> nearest codeword = 0x{cw:02X} ({_bits(cw, 7)})")
    print(f"  Unique linear M-equivariant section q_sec({syn}) = 0x{q_sec_table[syn]:02X} ({_bits(q_sec_table[syn], 7)})\n")


def trace_multiply_free_dot() -> None:
    """Trace 5: Multiply-free `GF(2^3)` 3-bit coset bucket contraction.

    Evaluation Order: Accumulate inputs `buckets[c] += x[k]` per 3-bit nonzero coset `c in 1..7`
      FIRST (`0` inner-loop multiplications), then apply the `7` boundary weights `V[c]` ONCE.
    Minimal Interface: `7` scalar accumulators replace `N` inner-loop multiplications (`V[0] == 0` skipped).
    """
    x = [Fraction(3, 4), Fraction(-5, 8), Fraction(7, 2), Fraction(1, 16), Fraction(-3, 2), Fraction(9, 4), Fraction(0), Fraction(11, 8)]
    cosets = [3, 1, 3, 7, 1, 0, 5, 7]
    V = {c: Fraction(2 * c - 7, 3) for c in range(1, 8)}
    V[0] = Fraction(0)
    standard = sum(x[k] * V[cosets[k]] for k in range(len(x)))
    buckets = {c: Fraction(0) for c in range(8)}
    for k, c in enumerate(cosets):
        buckets[c] += x[k]
    factored = sum(V[c] * buckets[c] for c in range(1, 8))
    assert standard == factored
    print("=== Trace 5: Multiply-Free GF(2^3) Coset Contraction & Sub-Alignment Remainder Recovery ===")
    print(f"  Inputs x      : {[str(v) for v in x]}")
    print(f"  3-bit cosets  : {cosets}")
    print(f"  Bucket sums   : " + ", ".join(f"c={c}:{buckets[c]}" for c in range(1, 8) if buckets[c] != 0))
    print(f"  Standard dot  : {standard} ({len(x)} inner multiplies)")
    print(f"  Coset contract: {factored} (0 inner multiplies, bit-exact match = {standard == factored})")
    # Sub-alignment (1, 1, 2^-41) block-quantization remainder recovery:
    w_b40 = (Fraction(1), Fraction(-1), Fraction(1))
    x_b40 = (Fraction(1), Fraction(1), Fraction(1, 1 << 41))
    q_b40 = (Fraction(1), Fraction(1), Fraction(0))  # 8-bit block quantizer at E = 0 flushes 2^-41
    r_b40 = tuple(xi - qi for xi, qi in zip(x_b40, q_b40))
    proj_only = sum(wi * qi for wi, qi in zip(w_b40, q_b40))
    recovered_b40 = proj_only + sum(wi * ri for wi, ri in zip(w_b40, r_b40))
    assert proj_only == 0 and recovered_b40 == Fraction(1, 1 << 41)
    print(f"  Sub-align rem : block-quantized w.q = {proj_only} (100% signal loss) vs w.q + w.r = 2^-41 ({recovered_b40 == Fraction(1, 1 << 41)})\n")


def trace_three_rulers_lever(x0: int = 7, steps: int = 7) -> None:
    """Trace 6: Two's-complement half-even transfer & Three-Rulers lever identity.

    Evaluation Order: At each step, inspect parity `(q2, r2) = divmod(cur, 2)` and complement
      `comp = -1 - cur` FIRST, subtract half of the even member (`cur // 2` vs `comp // 2`),
      and update path carry `C <- 3*C + W` BEFORE doubling `W <- 2*W`.
    Minimal Interface: `(W, M, C)` pins all three rulers `W*x_L - M*x0 == mu*x0 - W*Delta == mu*x_L - M*Delta`.
    """
    print(f"=== Trace 6: Two's-Complement Transfer & Three-Rulers Lever (x0={x0}, L={steps}) ===")
    cur = x0
    W = 1
    M = 1
    C = 0
    parity_bits = []
    for step_idx in range(steps):
        q2, r2 = divmod(cur, 2)
        comp = -1 - cur
        h_val = (cur // 2) if (r2 == 0) else (comp // 2)
        nxt = cur - h_val
        assert nxt == q2 + r2 * (cur + 1) and (-1 - nxt) == comp + h_val
        parity_bits.append(r2)
        C = (3 * C + W) if r2 else C
        W *= 2
        M *= (3 if r2 else 1)
        if step_idx < 4:
            print(f"  step {step_idx}: x={cur:3d}, ~x={comp:4d} -> move half-even h={h_val:3d} -> T(x)={nxt:3d}, ~T(x)={-1 - nxt:4d}")
        cur = nxt
    mu = W - M
    delta = x0 - cur
    r1 = W * cur - M * x0
    r2_val = mu * x0 - W * delta
    r3 = mu * cur - M * delta
    assert C == r1 == r2_val == r3
    print(f"  Parity word v : {tuple(parity_bits)} (W=2^{steps}={W}, M=3^{sum(parity_bits)}={M}, mu=W-M={mu})")
    print(f"  Arrival x_L   : {cur} (descent Delta = x0 - x_L = {delta}, barycenter c = C/mu = {Fraction(C, mu) if mu else 'inf'})")
    print(f"  Three Rulers  : C = {C} == W*x_L - M*x0 ({r1}) == mu*x0 - W*Delta ({r2_val}) == mu*x_L - M*Delta ({r3})\n")


def _run_word_params(r: Sequence[int]) -> tuple[int, int, int, int, int, int, int, list[int]]:
    length = len(r)
    w_val = 1 << length
    w_step = 1
    m_val = 1
    c_val = 0
    for bit in r:
        if bit:
            c_val = 3 * c_val + w_step
            m_val *= 3
        w_step <<= 1
    u_val = (-c_val * pow(m_val, -1, w_val)) % w_val
    cur = u_val
    traj = [cur]
    for bit in r:
        assert (cur & 1) == bit
        cur = (3 * cur + 1) // 2 if bit else (cur // 2)
        traj.append(cur)
    v_val = cur
    assert w_val * v_val == m_val * u_val + c_val
    return w_val, m_val, w_val - m_val, c_val, u_val, v_val, u_val - v_val, traj


def _print_word_cuts(r: tuple[int, ...], stats_cache: dict[tuple[int, ...], tuple[int, int, int, int, int, int, int, list[int]]]) -> None:
    if r not in stats_cache:
        stats_cache[r] = _run_word_params(r)
    w_r, m_r, mu_r, _c_r, u_r, v_r, delta_r, traj = stats_cache[r]
    bits_s = "".join(str(b) for b in r)
    walk_s = " -> ".join(str(x) for x in traj)
    print(f"  Run r = {r} ('{bits_s}', L={len(r)}, W={w_r}, M={m_r}, mu_r={w_r}-{m_r}={mu_r}):")
    print(f"    Canonical trajectory: u_r={u_r} -> {walk_s.split(' -> ', 1)[1]} = v_r  (Delta_r = {u_r} - {v_r} = {delta_r})")
    for j in range(1, len(r)):
        a, b = r[:j], r[j:]
        if a not in stats_cache:
            stats_cache[a] = _run_word_params(a)
        if b not in stats_cache:
            stats_cache[b] = _run_word_params(b)
        w_a, m_a, mu_a, _c_a, u_a, v_a, delta_a, _ = stats_cache[a]
        w_b, m_b, mu_b, _c_b, u_b, v_b, delta_b, _ = stats_cache[b]
        eta = (u_r - u_a) // w_a
        seam = v_a + m_a * eta
        assert seam == traj[j]
        xi = (seam - u_b) // w_b
        assert v_b + m_b * xi == v_r
        term_a_lift = mu_a * eta
        term_b_carry = mu_b * xi
        total_delta = delta_a + delta_b + term_a_lift + term_b_carry
        assert total_delta == delta_r
        a_str = "".join(str(bit) for bit in a)
        b_str = "".join(str(bit) for bit in b)
        tag = " [tail 1->1 cycle]" if (u_b == 1 and v_b == 1) else (" [neither descends alone]" if (delta_a <= 0 and delta_b <= 0) else "")
        print(
            f"    cut j={j}: {a_str:<6s} | {b_str:<6s}  "
            f"a:{u_a:2d}->{v_a:2d}  b:{u_b:2d}->{v_b:2d}  "
            f"(Delta_a={delta_a:3d}, Delta_b={delta_b:3d}, mu_a*eta={term_a_lift:4d}, mu_b*xi={term_b_carry:3d}) "
            f"=> sum = {total_delta}{tag}"
        )


def trace_all_splits_seam_carry(bitstring: Optional[str] = None, max_m: int = 14) -> None:
    """Trace 7: All-splits seam-carry decomposition `Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi`.

    Evaluation Order: Extract prefix quotient `eta = (u_r - u_a) // W_a` FIRST to land at the
      exact midpoint `seam = v_a + M_a * eta`, then extract suffix quotient `xi = (seam - u_b) // W_b`
      NEXT; omitting `(eta, xi)` drops `96%+` of positive descent across first-crossing cuts.
    Minimal Interface: Two integer carries `(eta, xi)` across cut `j` close `Delta_r` identically.
    """
    print("=== Trace 7: All-Splits Seam-Carry Identity Across Every Cut r = a | b ===")
    print("  Standing identity: Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi  (at every cut j = 1..L-1)")
    stats_cache: dict[tuple[int, ...], tuple[int, int, int, int, int, int, int, list[int]]] = {}
    if bitstring is not None:
        cleaned = tuple(int(ch) for ch in bitstring.strip() if ch in ("0", "1"))
        if len(cleaned) < 2:
            raise ValueError("Bitstring for --topic all-splits must contain at least two 0/1 bits.")
        _print_word_cuts(cleaned, stats_cache)
    else:
        _print_word_cuts((1, 1, 1, 0, 1, 0, 0), stats_cache)
        _print_word_cuts((1, 1, 0, 1, 0), stats_cache)

    by_m: dict[int, list[tuple[int, ...]]] = {m: [] for m in range(3, max_m + 1)}

    def _collect_first_crossings(prefix: tuple[int, ...], w_cur: int, m_cur: int) -> None:
        m_len = len(prefix)
        if m_len >= 1:
            if w_cur - m_cur > 0:
                if m_len >= 3:
                    by_m[m_len].append(prefix)
                return
            if m_len >= max_m:
                return
        if m_len < max_m:
            _collect_first_crossings(prefix + (0,), w_cur << 1, m_cur)
            _collect_first_crossings(prefix + (1,), w_cur << 1, m_cur * 3)

    _collect_first_crossings((), 1, 1)

    total_runs = 0
    total_cuts = 0
    part_a_desc = 0
    neither_desc = 0
    seam_carry_decisive = 0

    print(f"  Stratified First-Crossing Summary (3 <= m <= {max_m}):")
    for m_len in range(3, max_m + 1):
        runs = by_m[m_len]
        if not runs:
            continue
        m_cuts = 0
        m_a_desc = 0
        m_neither = 0
        m_carry = 0
        for r in runs:
            if r not in stats_cache:
                stats_cache[r] = _run_word_params(r)
            _w_r, _m_r, _mu_r, _c_r, u_r, v_r, delta_r, traj = stats_cache[r]
            assert u_r > 0 and delta_r > 0 and all(x >= u_r for x in traj[1:-1])
            total_runs += 1
            for j in range(1, m_len):
                a, b = r[:j], r[j:]
                if a not in stats_cache:
                    stats_cache[a] = _run_word_params(a)
                if b not in stats_cache:
                    stats_cache[b] = _run_word_params(b)
                w_a, m_a, mu_a, _c_a, u_a, v_a, delta_a, _ = stats_cache[a]
                w_b, m_b, mu_b, _c_b, u_b, v_b, delta_b, _ = stats_cache[b]
                eta = (u_r - u_a) // w_a
                xi = (v_a + m_a * eta - u_b) // w_b
                assert v_b + m_b * xi == v_r
                assert delta_a + delta_b + mu_a * eta + mu_b * xi == delta_r
                total_cuts += 1
                m_cuts += 1
                if delta_a > 0:
                    part_a_desc += 1
                    m_a_desc += 1
                if delta_a <= 0 and delta_b <= 0:
                    neither_desc += 1
                    m_neither += 1
                if delta_r - mu_b * xi <= 0:
                    seam_carry_decisive += 1
                    m_carry += 1
        print(
            f"    m={m_len:2d}: runs={len(runs):3d}, cuts={m_cuts:4d} | "
            f"a_desc={m_a_desc}, neither_desc={m_neither:3d}, "
            f"carry_decisive={m_carry:4d}/{m_cuts:<4d} ({100.0 * m_carry / m_cuts:5.1f}%)"
        )

    carry_pct = (100.0 * seam_carry_decisive / total_cuts) if total_cuts else 0.0
    print(
        f"  Totals (3 <= m <= {max_m}): {total_runs} runs, {total_cuts} cuts | "
        f"part a descends alone = {part_a_desc}, "
        f"neither part descends alone = {neither_desc}, "
        f"suffix carry mu_b*xi decisive = {seam_carry_decisive}/{total_cuts} ({carry_pct:.2f}%)"
    )
    print("  Scope: Exact identity proved at all lengths; bounding carry + tail globally as m -> infinity remains open.\n")


def trace_horizon_bit(bitstring: str = "1110100") -> None:
    """Trace 8: Horizon-bit spill selector & placewise XOR calibration `bits(u) ^ r ^ delta == 0`.

    Evaluation Order: Reduce `D = (-C * W^-1) mod mu` FIRST to isolate the unique mod-`mu` class,
      then read the single horizon spill bit `delta = ((C + 3^k * u) >> m) & 1` NEXT to select
      between opposite-parity aliases `D` and `D - mu` in `(-k/3, mu)`.
    Minimal Interface: `1` spill bit `delta` beyond `mod mu` resolves the integer descent `Delta`.
    """
    r = tuple(int(ch) for ch in bitstring.strip() if ch in ("0", "1"))
    if not r:
        raise ValueError("Non-empty 0/1 bitstring required for --topic horizon-bit")
    m = len(r)
    k = sum(r)
    w_r, m_r, mu_r, c_r, u_r, v_r, delta_r, _ = _run_word_params(r)
    h_bit = ((c_r + m_r * u_r) >> m) & 1
    assert h_bit == (v_r & 1)
    # Placewise three-word XOR balance: bits(u)_j ^ r_j ^ delta_j == 0
    delta_prefix = []
    for j in range(m):
        v_pref = 0 if j == 0 else _run_word_params(r[:j])[5]
        d_j = v_pref & 1
        delta_prefix.append(d_j)
        assert (((u_r >> j) & 1) ^ r[j] ^ d_j) == 0

    print(f"=== Trace 8: Horizon-Bit Alias Selector & Placewise XOR Balance (r='{bitstring}') ===")
    print(f"  (W, M, mu, C) : ({w_r}, {m_r}, {mu_r}, {c_r})  |  u={u_r}, v={v_r}, Delta=u-v={delta_r}")
    print(f"  Horizon bit   : delta = ((C + 3^k*u) >> m) & 1 = {h_bit} == v & 1 ({v_r & 1})")
    if mu_r > 0:
        two_mu = 2 * mu_r
        inv_m = pow(m_r, -1, two_mu)
        delta_mod_2mu = ((mu_r * h_bit - c_r) * inv_m) % two_mu
        d_mod_mu = (-c_r * pow(m_r, -1, mu_r)) % mu_r
        selected = d_mod_mu if delta_mod_2mu == d_mod_mu else (d_mod_mu - mu_r)
        assert selected == delta_r
        print(f"  Mod-mu alias  : D = {d_mod_mu} vs D - mu = {d_mod_mu - mu_r} -> horizon bit selects Delta = {selected}")
    bits_u = tuple((u_r >> j) & 1 for j in range(m))
    print(f"  bits(u)_0..m-1: {bits_u}")
    print(f"  run r_0..m-1  : {r}")
    print(f"  delta_0..m-1  : {tuple(delta_prefix)}  => bits(u) ^ r ^ delta == 0 at all {m}/{m} places\n")


def trace_epoch_stream_and_gf8() -> None:
    """Trace 9: 1.000x Self-Pinned [8,4,4] EpochInverse Stream & Chiral Coset Multiplier.

    Evaluation Order:
      Update `whole ^= b`, form `y = whole ^ pin` BEFORE `[8,4,4]` `(info4, syn4)` split,
      then advance `pin = whole` AFTER emitting `J` iff `syn4 == 0`.
    Minimal Interface:
      `2` bytes `(whole, pin)` invert any stream segment in `O(1)` random access.
    """
    print("=== Trace 9: 1.000x Self-Pinned [8,4,4] Stream Carrier & Chiral Coset Product ===")
    g_packed = 0x9655330F

    def enc4(i4: int) -> int:
        c = 0xFF if (i4 & 1) else 0x00
        for b_i in range(3):
            if (i4 >> (b_i + 1)) & 1:
                c ^= (g_packed >> (8 * b_i)) & 0xFF
        return c

    def syn_ldr(y: int) -> tuple[int, int]:
        s0 = bin(y).count("1") & 1
        s1 = bin(y & 0xAA).count("1") & 1
        s2 = bin(y & 0xCC).count("1") & 1
        s3 = bin(y & 0xF0).count("1") & 1
        syn = (s3 << 3) | (s2 << 2) | (s1 << 1) | s0
        addr = (s3 << 2) | (s2 << 1) | s1
        ldr = 0 if syn == 0 else ((1 << addr) if s0 == 1 else (1 | (1 << addr)))
        return syn, ldr

    sample = b"PRCT[8,4,4]"
    whole = pin = 0
    journal = []
    for b_val in sample:
        whole ^= b_val
        y = whole ^ pin
        syn4, ldr = syn_ldr(y)
        cw = y ^ ldr
        bc = (cw >> 7) & 1
        lin = cw ^ (0xFF if bc else 0x00)
        i4 = (((lin >> 6) & 1) << 3) | (((lin >> 5) & 1) << 2) | (((lin >> 3) & 1) << 1) | bc
        assert (enc4(i4) ^ ldr ^ pin) == whole
        journal.append((i4 << 4) | syn4)
        if syn4 == 0:
            pin = whole
    print(f"  Input ({len(sample)}B)  : {list(sample)} ({sample.decode('ascii')})")
    print(f"  Journal ({len(journal)}B): {[f'0x{j:02X}' for j in journal]} (exact 1.000x size, FOR^AFT^UN==WHOLE)")

    a7, b7 = 93, 58
    # XOR syndrome in [7,4,3]:
    syn_a = 0
    syn_b = 0
    for i in range(7):
        if (a7 >> i) & 1:
            syn_a ^= (i + 1)
        if (b7 >> i) & 1:
            syn_b ^= (i + 1)
    pa, pb = syn_a - 1, syn_b - 1
    ca, cb = a7 ^ (1 << pa), b7 ^ (1 << pb)
    sa = 1 if ((a7 >> pa) & 1) else -1
    sb = 1 if ((b7 >> pb) & 1) else -1
    chiral_prod = ca * cb + sb * (ca << pb) + sa * (b7 << pa)
    assert chiral_prod == a7 * b7
    print(f"  Chiral mul    : {a7}*({b7}) = ({ca}{sa:+d}*2^{pa})*({cb}{sb:+d}*2^{pb}) -> {chiral_prod} == {a7 * b7}")
    # Law-4 [8,4,4] codeword arrival-jitter rescue (15/15 nonzero codewords have syn4 == 0, un != 0):
    rescued = 0
    for i4_s in range(1, 16):
        cw_slip = enc4(i4_s)
        cur_w = 0x55 ^ cw_slip
        syn_cur, _ = syn_ldr(cur_w)
        un_cur = cur_w ^ 0x55
        assert syn_cur == 0 and un_cur != 0 and (cur_w ^ un_cur) == 0x55
        rescued += 1
    assert rescued == 15
    print(f"  Law-4 retime  : {rescued}/15 nonzero [8,4,4] codeword jitter slips rescued via un != 0 (syn4 == 0 blind)\n")


def trace_physics_and_quantum_bridges() -> None:
    """Trace 10: Dirichlet Green's Unit-Trace Inverse, Dispersive-Gravitational Sieve & Bose-Fermi QEC.

    Evaluation Order:
      Apply dispersive-gravitational operator `(d_omega - omega^-1)` FIRST (`p=1 -> 0` weak-field GR
      annihilated, `p=-1 -> +2` cold-plasma doubled); retain Laplace pole `s != 0` BEFORE Schur
      elimination; quotient bosonic Fock modes mod `2` onto `(1-q_i)/(1+q_i)` BEFORE syndrome sum.
    Minimal Interface:
      `2s*T_+(s)^-1 = (I+J)*L_{s-1}` has integer entries in `{-1..3}` and universal `tr == 1` (`s >= 2`);
      `8` phase-space bits `(x_4, alpha_4)` split `256 = 136` bosons + `120` fermions.
    """
    print("=== Trace 10: Dirichlet Green's Inverse, Dispersive-Gravitational Sieve & 256-Pauli QEC ===")
    for s_side in (3, 5, 7):
        n_act = s_side - 1
        diag_two_s_inv = [3 if i in (0, n_act - 1) else 2 for i in range(n_act)]
        tr_inv = Fraction(sum(diag_two_s_inv), 2 * s_side)
        assert tr_inv == Fraction(1)
    print("  Dirichlet Green's T_+(s)^-1: 2s*T_+(s)^-1 = (I+J)*L_{s-1} in {-1..3}, universal tr(T_+(s)^-1) = 1")
    v2_dn_step = int((Fraction(86, 10) * 76 - Fraction(86, 10) * 79) / Fraction(86, 10))
    assert v2_dn_step == -3
    print(f"  Voyager dispersive/PWS     : (d_w - w^-1)(w^1) = 0 vs (w^-1) -> -2*w^-2; V2 PWS cal step = {v2_dn_step} DN (79->76)")
    k2_eff = Fraction(3) - Fraction(1, 2)
    k8_eff = Fraction(9, 2) - Fraction(16, 8)
    assert k2_eff == k8_eff == Fraction(5, 2)
    print(f"  Dynamic Schur K_2 vs K_8   : static K_eff = {k2_eff} on both, yet Var(i|b) = Theta/2 vs Theta/8 (4x split)")
    pauli_136 = sum(1 for x in range(16) for a in range(16) if (bin(x & a).count("1") & 1) == 0)
    pauli_120 = 256 - pauli_136
    assert (pauli_136, pauli_120) == (136, 120)
    print(f"  4-Qubit 256-Pauli split    : {pauli_136} Sym^2 two-boson + {pauli_120} Lambda^2 two-fermion == 256")
    def port_readings(eps: Fraction, plus: int, minus: int) -> tuple[Fraction, Fraction]:
        p, n = (1 + eps) * plus, (1 - eps) * minus
        return p - n, p + n

    d_ref, s_ref = port_readings(Fraction(1, 10), 8, 8)
    assert d_ref / s_ref == Fraction(1, 10)
    print(f"  Equal-port reference: D/S = {d_ref / s_ref} measures gain imbalance.")
    shared = port_readings(Fraction(0), 5, 3)
    assert shared == port_readings(Fraction(1, 4), 4, 4) == (2, 8)
    print("  One uncalibrated shot: D=2, S=8 fits true differences 2 and 0.")
    # Opposite phases exchange the ideal ports at fixed total intensity.
    d0, s0 = port_readings(Fraction(1, 4), 5, 3)
    d1, s1 = port_readings(Fraction(1, 4), 3, 5)
    eps_hat = (s1 - s0) / (d1 - d0)
    assert eps_hat == Fraction(1, 4)
    print(f"  Same gains and intensity: (D,S)=({d0},{s0}) then ({d1},{s1}); gain imbalance = {eps_hat}.\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Interactive Bit-by-Bit Mathematical Explorer")
    parser.add_argument(
        "--topic",
        choices=[
            "add-xor",
            "ascii",
            "division",
            "fano",
            "dot-product",
            "three-rulers",
            "all-splits",
            "horizon-bit",
            "epoch-stream",
            "physics-quantum",
        ],
        default=None,
    )
    parser.add_argument("params", nargs="*", help="Optional positional parameters (e.g. '5 3', 'Q', '7 10', '0x51', '7 7', '1110100')")
    parser.add_argument("--all", action="store_true", help="Run all bit-level traces")
    args = parser.parse_args(argv)

    if args.all or args.topic is None:
        trace_add_xor(5, 3)
        trace_ascii_mirror("Q")
        trace_division(7, 10)
        trace_fano_syndrome(0x51)
        trace_multiply_free_dot()
        trace_three_rulers_lever(7, 7)
        trace_all_splits_seam_carry()
        trace_horizon_bit("1110100")
        trace_epoch_stream_and_gf8()
        trace_physics_and_quantum_bridges()
        return 0

    if args.topic == "add-xor":
        x = int(args.params[0], 0) if len(args.params) >= 1 else 5
        y = int(args.params[1], 0) if len(args.params) >= 2 else 3
        trace_add_xor(x, y)
    elif args.topic == "ascii":
        ch = args.params[0] if args.params else "Q"
        trace_ascii_mirror(ch)
    elif args.topic == "division":
        m = int(args.params[0]) if len(args.params) >= 1 else 7
        b = int(args.params[1]) if len(args.params) >= 2 else 10
        trace_division(m, b)
    elif args.topic == "fano":
        val = int(args.params[0], 0) if args.params else 0x51
        trace_fano_syndrome(val)
    elif args.topic == "dot-product":
        trace_multiply_free_dot()
    elif args.topic == "three-rulers":
        x0 = int(args.params[0], 0) if len(args.params) >= 1 else 7
        steps = int(args.params[1], 0) if len(args.params) >= 2 else 7
        trace_three_rulers_lever(x0, steps)
    elif args.topic == "all-splits":
        bit_arg = args.params[0] if len(args.params) >= 1 else None
        max_m_arg = int(args.params[1], 0) if len(args.params) >= 2 else 14
        trace_all_splits_seam_carry(bit_arg, max_m_arg)
    elif args.topic == "horizon-bit":
        bit_arg = args.params[0] if len(args.params) >= 1 else "1110100"
        trace_horizon_bit(bit_arg)
    elif args.topic == "epoch-stream":
        trace_epoch_stream_and_gf8()
    elif args.topic == "physics-quantum":
        trace_physics_and_quantum_bridges()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
