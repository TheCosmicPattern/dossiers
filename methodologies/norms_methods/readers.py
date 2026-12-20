#!/usr/bin/env python3
"""Exact optional readers of the indexed translation carries; standard library only.

Evaluation Order (Antipodal Walsh & Linear Fiber Precedence):
  - In `antipodal_return(symmetric, antisymmetric)`, verify exact dyadic Walsh divisibility
    (`hu[k] % m == 0` and `hv[k] % m == 0`) FIRST, then verify opposed-channel parity agreement
    (`(sums[k] - differences[k]) % 2 == 0`) BEFORE halving `(sums +- differences) // 2`; integer
    division before parity verification silently truncates odd-sum mismatches.

Minimal Interface (Opposed Dyadic Channels):
  - Splitting a width-`2m` vector into `m` symmetric sums `x[a] + x[a + m]` and `m` antisymmetric
    differences `x[a] - x[a + m]` retains all `2m` degrees of freedom (`0` discarded DC or sum
    channels) and reconstructs `x` bijectively over `Z`.
"""
from fractions import Fraction
from itertools import count, islice, combinations
from math import ceil, isqrt, gcd, factorial


def minimal_reading_covers(requirements):
    """Return all inclusion-minimal sets of reading indices meeting every requirement.

    A requirement lists the readings that exclude an unwanted occurrence (or
    distinguish an unresolved target conflict). Start with the empty family.
    For each requirement, a current cover either already meets it or must gain
    one of its indices. Removing containing covers at every stage is exact:
    any later extension of a containing cover also extends its contained cover.
    No requirements therefore give ((),); an empty requirement gives ().
    Distinct reading indices stay distinct even when their effects coincide.
    """
    frontier = (frozenset(),)
    irredundant = []
    for required in sorted(set(map(frozenset, requirements)),
                           key=lambda x: (len(x), tuple(sorted(x)))):
        if not required:
            return ()
        if any(old <= required for old in irredundant):
            continue
        irredundant.append(required)
        extended = {cover for cover in frontier if cover & required}
        extended.update(
            cover | {index} for cover in frontier if not cover & required
            for index in required)
        # Visit smaller sets first; retain every incomparable explanation.
        frontier = []
        for cover in sorted(extended, key=lambda x: (len(x), tuple(sorted(x)))):
            if not any(old <= cover for old in frontier):
                frontier.append(cover)
    return tuple(tuple(sorted(cover)) for cover in frontier)


def geometric_occupation_record(ratio, block_length, efficiency, moment_order):
    """Exact geometric occupation and conditionally independent detection.

    For P(N=n)=(1-q)q**n, n>=0, a block of L occupations gives
    P(Q=a,R=b)=(1-q**L)(q**L)**a * (1-q)*q**b/(1-q**L).
    The quotient and residue therefore have independent complete laws.
    If each of N occupants is detected independently with probability eta,
    P(no click)=E[(1-eta)**N] and the detected falling-factorial moment
    is eta**k times the occupation moment k!*(q/(1-q))**k.
    This specifies a mathematical model, not an inferred detector law.
    """
    if any(type(x) not in (int,Fraction) for x in (ratio,efficiency)):
        raise ValueError('Use exact rational occupation ratio and efficiency')
    q,eta = Fraction(ratio),Fraction(efficiency)
    if (not 0 <= q < 1 or not 0 <= eta <= 1 or
            type(block_length) is not int or block_length < 1 or
            type(moment_order) is not int or moment_order < 0):
        raise ValueError('Require 0<=q<1, 0<=eta<=1, positive block and nonnegative order')
    q_block = q**block_length
    no_click = (1-q)/(1-q*(1-eta))
    moment = factorial(moment_order)*(q/(1-q))**moment_order
    return {
        'model':'geometric-occupation-with-independent-detection',
        'population_law':('geometric-mass',1-q,q),
        'population_support':(0,) if q == 0 else ('integers-at-least',0),
        'normalization':Fraction(1),
        'survival_law':('power-tail',q),
        'quotient_q':q_block,
        'residue_probabilities':tuple(
            (1-q)*q**b/(1-q_block) for b in range(block_length)),
        'no_click_probability':no_click,
        'click_probability':1-no_click,
        'factorial_moment':moment,
        'detected_factorial_moment':eta**moment_order*moment}


def _popcount(value):
    return bin(value).count('1')


def _dyadic_integers(values, minimum=2):
    values = tuple(values)
    n = len(values)
    if n < minimum or n & (n-1) or any(type(x) is not int for x in values):
        raise ValueError('require a power-of-two number of exact integer values')
    return values


def _walsh(values):
    n = len(values)
    return tuple(sum((-1)**(_popcount(a&t)%2)*values[t] for t in range(n))
                 for a in range(n))


def dyadic_channel_spectra(width):
    """Exact response of EVERY coordinate, without inventing a color value.

    Coefficients evaluate at the appropriate root of unity to give full complex
    amplitude and phase. This retains more than a chosen hue or scalar rank.
    """
    if type(width) is not int or width < 2 or width & (width-1):
        raise ValueError('require a power-of-two channel width >=2')
    return tuple({'channel':a+1,
                  'response_polynomial':tuple((-1)**(_popcount(a&t)%2) for t in range(width)),
                  'symmetric_order':1 if a==0 else 1<<a.bit_length(),
                  'antisymmetric_order':2*width}
                 for a in range(width))


def antipodal_channels(values):
    """L5f: both integer channels; the sum channel is not discarded."""
    x = _dyadic_integers(values, 4)
    m = len(x)//2
    sums = tuple(x[a]+x[a+m] for a in range(m))
    differences = tuple(x[a]-x[a+m] for a in range(m))
    return _walsh(sums), _walsh(differences)


def antipodal_return(symmetric, antisymmetric):
    """Exact integer image check and inverse of the two Walsh channels."""
    u, v = _dyadic_integers(symmetric), _dyadic_integers(antisymmetric)
    if len(u) != len(v):
        raise ValueError('channel lengths differ')
    m = len(u)
    hu, hv = _walsh(u), _walsh(v)
    if any(x % m for x in hu+hv):
        raise ValueError('Walsh inverse is outside the integer image')
    sums, differences = tuple(x//m for x in hu), tuple(x//m for x in hv)
    if any((x-y) % 2 for x,y in zip(sums,differences)):
        raise ValueError('opposed channels have incompatible parity')
    result = tuple((x+y)//2 for x,y in zip(sums,differences)) + tuple((x-y)//2 for x,y in zip(sums,differences))
    if antipodal_channels(result) != (u,v):
        raise ArithmeticError('channel regeneration failed')
    return result


def dyadic_orbit_readings(values):
    """L5g: acquired cyclic-reader model, total plus N-1 scalar samples.

    This forward constructor receives the source; it does not infer unmeasured
    orbit readings from an initial sample. A step rotates source coefficients
    forward. Symmetric and antisymmetric channels consequently have different
    (ordinary and negative-wrap) continuation laws.
    """
    x = _dyadic_integers(values, 4)
    m = len(x)//2
    states = []
    moved = x
    for _ in range(m):
        states.append(antipodal_channels(moved))
        moved = moved[-1:]+moved[:-1]
    return {'size':len(x), 'total':sum(x),
            'antisymmetric':tuple(states[t][1][m-1] for t in range(m)),
            'symmetric':tuple(tuple(states[t][0][(1<<k)-1] for t in range(1<<(k-1)))
                              for k in range(1,m.bit_length()))}


def _dyadic_record_values(record):
    if not isinstance(record, dict) or set(record) != {'size','total','antisymmetric','symmetric'}:
        raise ValueError('require the complete dyadic reading record')
    n = record['size']
    if type(n) is not int or n < 4 or n & (n-1):
        raise ValueError('invalid dyadic source size')
    m = n//2
    anti = tuple(record['antisymmetric'])
    sym = tuple(tuple(row) for row in record['symmetric'])
    if len(anti) != m or tuple(map(len,sym)) != tuple(1<<(k-1) for k in range(1,m.bit_length())):
        raise ValueError('missing or surplus acquired readings')
    readings = (record['total'],)+anti+tuple(x for row in sym for x in row)
    if any(type(x) is not int for x in readings):
        raise ValueError('require exact integer readings')
    return readings


def dyadic_orbit_return(record):
    """Recover the whole integer source, checking image and every reading."""
    rhs = _dyadic_record_values(record)
    n = record['size']
    columns = [_dyadic_record_values(dyadic_orbit_readings(tuple(int(i==j) for i in range(n))))
               for j in range(n)]
    matrix = tuple(zip(*columns))
    fiber = linear_fiber_return(matrix,rhs,n)
    if fiber['status'] != 'unique':
        raise ValueError('readings do not have a unique rational return')
    if any(x.denominator != 1 for x in fiber['source']):
        raise ValueError('readings are outside the integer source image')
    source = tuple(int(x) for x in fiber['source'])
    if _dyadic_record_values(dyadic_orbit_readings(source)) != rhs:
        raise ArithmeticError('acquired readings failed regeneration')
    return source


def cyclic_filter(coefficients, source):
    """Polynomial in the forward cyclic shift, on exact rational/integer data."""
    c, x = tuple(coefficients), tuple(source)
    if not x or any(type(v) not in (int, Fraction) for v in c+x):
        raise ValueError('require nonempty source and exact rational coefficients')
    return tuple(sum(a*x[(j+k) % len(x)] for k, a in enumerate(c))
                 for j in range(len(x)))


def adjacent_return(two, three):
    """Joint inverse of two- and three-place sums, with attained-image checks."""
    y, z = tuple(two), tuple(three)
    if not y or len(y) != len(z) or any(type(v) not in (int, Fraction) for v in y+z):
        raise ValueError('require equal nonzero lengths and exact rational readings')
    x = tuple(z[j]-y[(j+1) % len(y)] for j in range(len(y)))
    if cyclic_filter((1,1), x) != y or cyclic_filter((1,1,1), x) != z:
        raise ValueError('readings have no common source')
    return x


def circulation(mask, weights):
    """All labeled cyclic source shifts, including shift zero."""
    if len(mask) != len(weights) or not mask:
        raise ValueError('require equal nonzero lengths')
    if any(type(v) not in (int, Fraction) for v in tuple(mask)+tuple(weights)):
        raise ValueError('require exact integer or Fraction inputs')
    n = len(mask)
    return tuple(sum(weights[x]*mask[(x+t) % n] for x in range(n))
                 for t in range(n))


def circulation_inverse(mask, readings, *, integer=False):
    """Exact rational inverse; reject singular readers and unattained integer data."""
    n = len(mask)
    if not n or len(readings) != n:
        raise ValueError('require equal nonzero lengths')
    if any(type(v) not in (int, Fraction) for v in tuple(mask)+tuple(readings)):
        raise ValueError('require exact integer or Fraction inputs')
    rows = tuple(tuple(mask[(x+t)%n] for x in range(n)) for t in range(n))
    fiber = linear_fiber_return(rows,readings,n)
    if fiber['status']!='unique':
        raise ValueError('circulation is singular or its readings are inconsistent')
    result = fiber['source']
    if integer and any(v.denominator != 1 for v in result):
        raise ValueError('readings are outside the integer image')
    if circulation(mask, result) != tuple(map(Fraction, readings)):
        raise ArithmeticError('inverse failed regeneration')
    return tuple(int(v) for v in result) if integer else result


def directional_mask(m, b):
    """Outward endpoint mask for an exact nonzero rational multiplier."""
    if type(m) is not int or m < 2 or type(b) not in (int, Fraction) or not b:
        raise ValueError('require integer width >=2 and nonzero exact rational b')
    b = Fraction(b)
    sign = 1 if b > 0 else -1
    return tuple(sign*ceil(abs(b)*x/m) for x in range(m))


def interactions(function, point, baseline):
    """All anchored subset interactions; function accepts one ordered tuple."""
    if len(point) != len(baseline):
        raise ValueError('point and baseline lengths differ')
    n = len(point)
    result = [function(tuple(point[j] if mask >> j & 1 else baseline[j]
                             for j in range(n))) for mask in range(1 << n)]
    # Boolean-lattice Mobius inversion, retaining every interaction order.
    for j in range(n):
        for mask in range(1 << n):
            if mask >> j & 1:
                result[mask] -= result[mask ^ (1 << j)]
    return tuple(result)


def cyclic_record(coefficients, b):
    """Return canonical cyclic digits and the full, uniquely determined carry vector."""
    u = tuple(coefficients)
    if type(b) is not int or b < 2 or not u or any(type(v) is not int for v in u):
        raise ValueError('require base >=2 and a nonempty integer coefficient tuple')
    L = len(u)
    Q = b**L-1
    word = sum(v*b**(L-1-j) for j, v in enumerate(u))
    residue = word % Q
    digits = [0]*L
    value = residue
    for j in range(L-1, -1, -1):
        value, digits[j] = divmod(value, b)
    c = [(word-residue)//Q]
    for j in range(L):
        c.append(b*c[-1]-(u[j]-digits[j]))
    if c[-1] != c[0]:
        raise ArithmeticError('cyclic carry failed to close')
    return tuple(digits), tuple(c[:-1])


def odd_primes():
    known = []
    for p in count(3, 2):
        if all(p % q for q in known if q <= isqrt(p)):
            known.append(p)
            yield p


def root_residues(p):
    """Primitive residues of a supplied odd prime; used by odd_primes()."""
    n = p-1
    factors = []
    q = 2
    while q*q <= n:
        if n % q == 0:
            factors.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        factors.append(n)
    return tuple(r for r in range(1, p)
                 if all(pow(r, (p-1)//q, p) != 1 for q in factors))


def selected_blocks():
    """Independent streams of the odd-prime least-base family, with a CRT witness bound."""
    previous = []
    H = 1
    for p in odd_primes():
        roots = root_residues(p)
        # A multiple H*t with a primitive residue at p avoids every smaller prime.
        # H is coprime to p; 1<=t<p. The witness is in [2,H*p).
        witness = H*min((r*pow(H, -1, p)) % p for r in roots)
        b = next(b for b in range(2, witness+1)
                 if b % p in roots and all(b % q not in rs for q, rs in previous))
        block = tuple((b*x+h)//p for x in range(p) for h in range(p))
        previous.append((p, set(roots)))
        H *= p
        yield p, b, block


def selected_terms(limit):
    if type(limit) is not int or limit < 0:
        raise ValueError('limit must be a nonnegative integer')
    return tuple(islice((v for _, _, block in selected_blocks() for v in block), limit))


def data_lines(values, accession='SEQ_ID'):
    """Distribute every supplied integer term across up to three comma-delimited record lines."""
    values = tuple(values)
    if any(type(v) is not int for v in values):
        raise ValueError('data terms must be integers')
    n = len(values)
    if not n:
        return ()
    size = (n+2)//3
    chunks = [values[i:i+size] for i in range(0, n, size)]
    return tuple(prefix+' '+accession+' '+','.join(map(str, chunk))+
                 (',' if j < len(chunks)-1 else '')
                 for j, (prefix, chunk) in enumerate(zip(('%S', '%T', '%U'), chunks)))


def profile_split(row):
    """Return the total and the entire zero-sum departure; no compatibility assumed."""
    y = tuple(row)
    if not y or any(type(v) is not int for v in y):
        raise ValueError('require a nonempty integer row')
    u, m = sum(y), len(y)
    return u, tuple(y[h]-(u+h)//m for h in range(m))


def profile_total(row):
    """Recognize a canonical profile by order and unit span; return its total."""
    y = tuple(row)
    if not y or any(type(v) is not int for v in y):
        raise ValueError('require a nonempty integer row')
    if any(a > b for a, b in zip(y, y[1:])) or y[-1] > y[0]+1:
        raise ValueError('row violates ordered unit winding')
    return sum(y)


def carry_reading_return(readings):
    """Complete integer displacement fiber from finite labeled (m,h,q) readings.

    Every constraint is floor((u+h)/m)=q, m>=1 and 0<=h<m. Returned indices
    identify at most two actual input records attaining the extreme bounds.
    The empty record leaves all integers; no bounded source scan is performed.
    """
    lower = upper = low_at = high_at = None
    count = 0
    for j, item in enumerate(readings):
        item = tuple(item)
        if len(item)!=3 or any(type(v) is not int for v in item):
            raise ValueError('require exact integer (width, phase, reading) records')
        m,h,q = item
        if m<1 or not 0<=h<m:
            raise ValueError('require width>=1 and 0<=phase<width')
        lo,hi = m*q-h, m*(q+1)-h-1
        if lower is None or lo>lower:lower,low_at = lo,j
        if upper is None or hi<upper:upper,high_at = hi,j
        count += 1
    certificate = tuple(dict.fromkeys(j for j in (low_at,high_at) if j is not None))
    if not count:
        return {'status':'family','interval':(None,None),'count':None,'certificate':()}
    size = max(0,upper-lower+1)
    return {'status':'inconsistent' if not size else ('unique' if size==1 else 'family'),
            'interval':(lower,upper),'count':size,'certificate':certificate}


def _linear_reduction(matrix, readings, width):
    """One exact elimination shared by full-fiber and target-specific returns."""
    rows = [list(row) for row in matrix]
    y = tuple(readings)
    n, k = width, len(rows)
    if len(y) != k or any(len(row) != n for row in rows):
        raise ValueError('incompatible constraint and reading dimensions')
    if any(type(v) not in (int, Fraction) for row in rows for v in row) or any(
            type(v) not in (int, Fraction) for v in y):
        raise ValueError('require exact integer or Fraction inputs')
    rows = [list(map(Fraction, row)) for row in rows]
    W = [[Fraction(i == j) for j in range(k)] for i in range(k)]
    pivots = []
    for col in range(n):
        at = len(pivots)
        pivot = next((j for j in range(at, k) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[at], rows[pivot] = rows[pivot], rows[at]
        W[at], W[pivot] = W[pivot], W[at]
        scale = rows[at][col]
        rows[at] = [v/scale for v in rows[at]]
        W[at] = [v/scale for v in W[at]]
        for j in range(k):
            if j != at:
                scale = rows[j][col]
                rows[j] = [a-scale*b for a,b in zip(rows[j],rows[at])]
                W[j] = [a-scale*b for a,b in zip(W[j],W[at])]
        pivots.append(col)
    rhs = [sum(a*b for a,b in zip(row,y)) for row in W]
    return rows, W, tuple(pivots), rhs


def linear_fiber_return(matrix, readings, width):
    """Every rational solution, or an exact inconsistency certificate.

    A nonempty return is source + sum(c[j]*basis[j]), c[j] arbitrary rational.
    This does not silently replace integer feasibility with rational feasibility.
    """
    if type(width) is not int or width < 0:
        raise ValueError('require a nonnegative source dimension')
    rows, W, pivots, rhs = _linear_reduction(matrix, readings, width)
    for j in range(len(pivots), len(rows)):
        if rhs[j]:
            return {'status':'inconsistent', 'certificate':tuple(W[j]), 'rhs':rhs[j]}
    source = [Fraction(0)]*width
    for j,col in enumerate(pivots):
        source[col] = rhs[j]
    basis = []
    for free in range(width):
        if free in pivots:
            continue
        vector = [Fraction(int(j == free)) for j in range(width)]
        for j,col in enumerate(pivots):
            vector[col] = -rows[j][free]
        basis.append(tuple(vector))
    return {'status':'unique' if not basis else 'family', 'source':tuple(source),
            'basis':tuple(basis), 'rank':len(pivots)}


def linear_target_return(matrix, readings, target):
    """Exact rational existence/target certificate, or a separating direction.

    When unforced, rival is a kernel displacement: source+rival is a second
    compatible source. Integer or nonnegative feasibility is not inferred.
    """
    t = tuple(target)
    if any(type(v) not in (int, Fraction) for v in t):
        raise ValueError('require an exact rational target')
    rows, W, pivots, rhs = _linear_reduction(matrix, readings, len(t))
    for j in range(len(pivots), len(rows)):
        if rhs[j]:
            return {'status':'inconsistent', 'certificate':tuple(W[j]), 'rhs':rhs[j]}
    source = [Fraction(0)]*len(t)
    for j,col in enumerate(pivots):
        source[col] = rhs[j]
    rest, dual = list(map(Fraction,t)), [Fraction(0)]*len(rows)
    for j,col in enumerate(pivots):
        scale = rest[col]
        dual = [a+scale*b for a,b in zip(dual,W[j])]
        rest = [a-scale*b for a,b in zip(rest,rows[j])]
    if not any(rest):
        return {'status':'forced', 'value':sum(t[j]*source[j] for j in range(len(t))),
                'dual':tuple(dual), 'source':tuple(source), 'rank':len(pivots)}
    free = next(j for j,v in enumerate(rest) if v)
    rival = [Fraction(int(j == free)) for j in range(len(t))]
    for j,col in enumerate(pivots):
        rival[col] = -rows[j][free]
    return {'status':'unforced', 'source':tuple(source), 'rival':tuple(rival),
            'target_change':sum(a*b for a,b in zip(t,rival)), 'rank':len(pivots)}


def _incidence(roles, arrows):
    roles, arrows = tuple(roles), tuple(tuple(e) for e in arrows)
    if len(set(roles)) != len(roles) or any(len(e)!=3 for e in arrows):
        raise ValueError('distinct roles and (identity, source, target) arrows required')
    if len({e[0] for e in arrows}) != len(arrows):
        raise ValueError('arrow identities must be distinct; parallel instances remain separate')
    admitted = set(roles)
    if any(u not in admitted or v not in admitted for _,u,v in arrows):
        raise ValueError('arrow endpoint has no supplied role')
    return roles, arrows


def continuation_neighborhoods(roles, arrows):
    """Least continuation-open sets from actual directed paths, including identity."""
    roles, arrows = _incidence(roles, arrows)
    neighbors = {v:[] for v in roles}
    for _,u,v in arrows:
        neighbors[u].append(v)
    result = {}
    for start in roles:
        reached, pending = {start}, [start]
        for u in pending:
            for v in neighbors[u]:
                if v not in reached:
                    reached.add(v)
                    pending.append(v)
        result[start] = frozenset(reached)
    return {'roles':roles, 'arrows':arrows, 'neighborhoods':result}


def comparison_return(roles, arrows, differences, observations=(), readings=()):
    """Exact difference potentials with all remaining jointly constrained levels.

    Reversing an equality in the calculation does not add a directed operation.
    A temporary root supplies no measurement. Returned basis spans every rational
    compatible source departure; all parallel witnesses are retained in arrows.
    """
    roles, arrows = _incidence(roles, arrows)
    if set(differences) != {e[0] for e in arrows}:
        raise ValueError('complete labeled difference record required')
    if any(type(v) not in (int,Fraction) for v in differences.values()):
        raise ValueError('exact rational differences required')
    adj = {v:[] for v in roles}
    for key,u,v in arrows:
        delta = Fraction(differences[key])
        adj[u].append((v,delta)); adj[v].append((u,-delta))
    heights, components = {}, []
    for start in roles:
        if start in heights:
            continue
        heights[start] = Fraction(0)
        pending = [start]
        for u in pending:
            for v,delta in adj[u]:
                expected = heights[u]+delta
                if v in heights and heights[v] != expected:
                    raise ValueError('incompatible loop or parallel comparison')
                if v not in heights:
                    heights[v] = expected; pending.append(v)
        components.append(frozenset(pending))
    rows, y = tuple(tuple(row) for row in observations), tuple(readings)
    if len(rows)!=len(y) or any(len(row)!=len(roles) for row in rows):
        raise ValueError('incompatible common-level observations')
    if any(type(v) not in (int,Fraction) for row in rows for v in row) or any(
            type(v) not in (int,Fraction) for v in y):
        raise ValueError('exact rational common-level observations required')
    reduced = tuple(tuple(sum(row[i] for i,v in enumerate(roles) if v in C)
                          for C in components) for row in rows)
    rhs = tuple(value-sum(row[i]*heights[v] for i,v in enumerate(roles))
                for row,value in zip(rows,y))
    fiber = linear_fiber_return(reduced,rhs,len(components))
    if fiber['status']=='inconsistent':
        raise ValueError('incompatible joint common-level readings')
    where = {v:j for j,C in enumerate(components) for v in C}
    source = tuple(heights[v]+fiber['source'][where[v]] for v in roles)
    basis = tuple(tuple(w[where[v]] for v in roles) for w in fiber['basis'])
    return {'status':fiber['status'],'source':source,'basis':basis,
            'roles':roles,'arrows':arrows,'components':tuple(components)}


def transport_family(roles, arrows, multipliers, offsets, observations=(), readings=()):
    """Full rational compatible family x[target]=a[e]*x[source]+d[e].

    Zero/noninvertible maps remain equations; no fabricated reverse map is used.
    Extra observation rows constrain the same tuple, not individual edges alone.
    """
    roles, arrows = _incidence(roles, arrows)
    keys = {e[0] for e in arrows}
    if set(multipliers)!=keys or set(offsets)!=keys:
        raise ValueError('every arrow needs its exact multiplier and offset')
    if any(type(v) not in (int,Fraction) for data in (multipliers,offsets) for v in data.values()):
        raise ValueError('exact rational transport data required')
    index = {v:i for i,v in enumerate(roles)}
    rows, values = [], []
    for key,u,v in arrows:
        row = [0]*len(roles)
        row[index[v]] += 1; row[index[u]] -= multipliers[key]
        rows.append(tuple(row)); values.append(offsets[key])
    extra, y = tuple(tuple(row) for row in observations), tuple(readings)
    if len(extra)!=len(y):
        raise ValueError('incompatible additional observations')
    fiber = linear_fiber_return(tuple(rows)+extra,tuple(values)+y,len(roles))
    return dict(fiber,roles=roles,arrows=arrows)


def joint_compatibility(background, conditions, required=None):
    """Actual common witnesses, and all minimal nonadmitted subsets when requested.

    required supplies a single finite question without constructing its power set.
    With required=None all condition subsets are returned; that output can be
    exponential. Occurrences retain identity through the supplied source labels.
    """
    occurrences = tuple(background)
    source = frozenset(occurrences)
    if not source or len(source)!=len(occurrences):
        raise ValueError('background must have distinct attained occurrence identities')
    cs = {key:frozenset(values) for key,values in conditions.items()}
    if any(not values <= source for values in cs.values()):
        raise ValueError('condition has witnesses outside the supplied source')
    if required is not None:
        query = frozenset(required)
        if not query <= set(cs):
            raise ValueError('unknown condition')
        witnesses = source
        for key in query:
            witnesses = witnesses & cs[key]
        return {'conditions':query,'witnesses':witnesses,'attained':bool(witnesses)}
    faces = {frozenset():source}
    nonfaces = set()
    keys = tuple(cs)
    for size in range(1,len(keys)+1):
        for part in combinations(keys,size):
            S = frozenset(part)
            if any(T <= S for T in nonfaces):
                continue
            witnesses = source
            for key in S:
                witnesses = witnesses & cs[key]
            if witnesses:
                faces[S] = witnesses
            else:
                nonfaces.add(S)
    return {'faces':faces,'minimal_nonfaces':frozenset(nonfaces),
            'background':source,'conditions':cs}


def cyclic_route_components(width, shifts):
    """Components reached by the supplied directed translations of a finite cycle.

    This computes actual reachability. It imposes no higher-arity compatibility
    relation on those vertices. In this cyclic case each reachable class is
    strongly connected because each translation has finite order.
    """
    if type(width) is not int or width<1:
        raise ValueError('require a positive integer width')
    shifts = tuple(shifts)
    if any(type(j) is not int for j in shifts):
        raise ValueError('require integer shift labels')
    unseen = set(range(width))
    components = []
    while unseen:
        start = min(unseen)
        reached, pending = {start}, [start]
        for x in pending:
            for j in shifts:
                y = (x+j)%width
                if y not in reached:
                    reached.add(y)
                    pending.append(y)
        unseen.difference_update(reached)
        components.append(tuple(sorted(reached)))
    return tuple(components)


def monotone_circulation_rank(profiles):
    """Joint rank from actual route components and the observed total, P6c."""
    profiles = tuple(tuple(v) for v in profiles)
    if not profiles or not profiles[0] or any(len(v)!=len(profiles[0]) for v in profiles):
        raise ValueError('require a nonempty family with a common positive width')
    if any(type(x) not in (int, Fraction) for v in profiles for x in v):
        raise ValueError('require exact rational profiles')
    m, divisor = len(profiles[0]), len(profiles[0])
    supports = []
    for v in profiles:
        if any(a>b for a,b in zip(v,v[1:])):
            raise ValueError('profiles must be nondecreasing; normalize their signs first')
        support = tuple(j for j in range(1,m) if v[j]>v[j-1])
        supports.append(support)
        for j in support:
            divisor = gcd(divisor,j)
    dc = any(sum(v) for v in profiles)
    components = cyclic_route_components(m,(j for support in supports for j in support))
    if len(components)!=divisor:
        raise ArithmeticError('cyclic coordinate count disagrees with directed reachability')
    return {'rank':m-len(components)+int(dc), 'width':m, 'gcd':divisor,
            'route_components':components,
            'constant_mode':bool(dc), 'rise_positions':tuple(supports)}


def crossing_family_return(width, readings):
    """Joint return from circulated entry profiles Phi_m(m-j), keyed by j.

    Each row may be singular. Its differences supply graph edges f[x+j]-f[x].
    Connectedness and the rows' own total return the full rational source.
    Integral attainment and complete regeneration are required here.
    """
    m = width
    if type(m) is not int or m < 2 or not readings:
        raise ValueError('require width >=2 and at least one crossing row')
    Y = {j:tuple(row) for j,row in readings.items()}
    if any(type(j) is not int or not 1<=j<m or len(row)!=m or
           any(type(v) is not int for v in row) for j,row in Y.items()):
        raise ValueError('require integer readings for crossing positions 1..m-1')
    if len(cyclic_route_components(m,Y)) != 1:
        raise ValueError('crossing graph is disconnected; full source is not determined')
    arrows = tuple(((j,x),x,(x+j)%m) for j in Y for x in range(m))
    differences = {(j,x):Y[j][(-x)%m]-Y[j][(-1-x)%m] for j,x in (e[0] for e in arrows)}
    masses = tuple(Fraction(sum(row),m-j) for j,row in Y.items())
    result = comparison_return(tuple(range(m)),arrows,differences,
                               ((1,)*m,)*len(masses),masses)
    if result['status']!='unique':
        raise ValueError('crossing observations do not determine the source')
    if any(value.denominator!=1 for value in result['source']):
        raise ValueError('readings have no integer source')
    source = tuple(map(int,result['source']))
    if any(circulation(tuple(int(x>=j) for x in range(m)),source)!=row for j,row in Y.items()):
        raise ValueError('readings do not regenerate from a common source')
    return source


def balance_interval(m, b, q, r, lower, upper):
    """All integer sources x in [lower,upper] with bx+h=mq+r, 0<=h<m.

    Return inclusive endpoints or None. Each x returns h=mq+r-bx;
    the function never enumerates the interval.
    """
    if any(type(v) is not int for v in (m,b,q,r,lower,upper)) or m<1 or not 0<=r<m:
        raise ValueError('require integer data, positive width and canonical remainder')
    z = m*q+r
    if b>0:
        lo,hi = -(-(z-m+1)//b), z//b
    elif b<0:
        c = -b
        lo,hi = -(-(-z)//c), (m-1-z)//c
    elif 0<=z<m:
        lo,hi = lower,upper
    else:
        return None
    lo,hi = max(lower,lo), min(upper,hi)
    return None if lo>hi else (lo,hi)


def carry_increment_census(m, b):
    """Counts of actual carry differences in x-major, h-fast order; any signed b.

    Counts come from the residue image and seams, without constructing m*m cells.
    An optional affine encoding stride shifts these increments but is not needed.
    """
    if type(m) is not int or m<1 or type(b) is not int:
        raise ValueError('require positive integer width and integer slope')
    a,c = divmod(b,m)
    d = gcd(b,m)
    within = {0:m*(m-1)-(m-d), 1:m-d}
    seam = {a:m-1} if c==0 else {a:c+d-1, a-1:m-c-d}
    within = {k:v for k,v in within.items() if v}
    seam = {k:v for k,v in seam.items() if v}
    total = dict(within)
    for k,v in seam.items():
        total[k] = total.get(k,0)+v
    return {'within':within,'seam':seam,'all':total,
            'net_change':((b+1)*(m-1))//m}


def phase_coordinates(m, b):
    """Exact one-slot observation, moment, extraction and integer-section matrices.

    Phase indices include m. Coordinate order is residue fibers then the single
    global quotient moment when gcd(b,m)>1. For b=0 the sole coordinate is mass.
    """
    if type(m) is not int or m < 1 or type(b) is not int:
        raise ValueError('require positive integer width and integer multiplier')
    C = tuple(tuple((b*x+h)//m for x in range(m)) for h in range(m+1))
    if b == 0:
        return {'observation': C, 'moments': ((1,)*m,),
                'extract': ((0,)*m+(1,),),
                'regenerate': tuple((h//m,) for h in range(m+1)),
                'section': tuple((int(x == 0),) for x in range(m)),
                'rank': 1, 'labels': ('mass',)}
    d, ell = gcd(b,m), m//gcd(b,m)
    c = b//d
    representatives = tuple(next(x for x in range(ell) if b*x % m == d*j)
                            for j in range(ell))
    gamma = tuple(b*x//m for x in representatives)
    H = [tuple(int(b*x % m == d*j) for x in range(m)) for j in range(ell)]
    E = [tuple(int(h == m-d*j)-int(h == m-1-d*j) for h in range(m+1))
         for j in range(ell)]
    if d > 1:
        H.append(tuple(x//ell for x in range(m)))
        E.append(tuple(Fraction(int(h == 0)-sum(gamma[j]*E[j][h] for j in range(ell)),c)
                       for h in range(m+1)))
    rank = len(H)
    A = tuple(tuple(gamma[j]+int(d*j+h >= m) for j in range(ell))+
              ((c,) if d > 1 else ()) for h in range(m+1))
    S = [[int(x == representatives[j]) for j in range(ell)]+([0] if d > 1 else [])
         for x in range(m)]
    if d > 1:
        S[representatives[0]+ell][-1] = 1
        S[representatives[0]][-1] = -1
    return {'observation': C, 'moments': tuple(H), 'extract': tuple(E),
            'regenerate': A, 'section': tuple(map(tuple,S)), 'rank': rank,
            'labels': tuple(('fiber',j) for j in range(ell))+ (('global_moment',) if d>1 else ())}


def tensor_apply(matrix, values, arity):
    """Apply the same exact matrix in each ordered slot, last slot varying fastest."""
    A, v = tuple(map(tuple,matrix)), tuple(values)
    if type(arity) is not int or arity < 1 or not A or not A[0]:
        raise ValueError('require positive arity and a nonempty matrix')
    n, r = len(A[0]), len(A)
    if any(len(row) != n for row in A) or len(v) != n**arity:
        raise ValueError('matrix or tensor shape mismatch')
    if any(type(x) not in (int,Fraction) for x in v+sum(A,())):
        raise ValueError('require exact integer or rational coordinates')
    shape = [n]*arity
    for axis in range(arity):
        before = 1
        after = 1
        for size in shape[:axis]: before *= size
        for size in shape[axis+1:]: after *= size
        v = tuple(sum(A[j][i]*v[(prefix*n+i)*after+suffix] for i in range(n))
                  for prefix in range(before) for j in range(r) for suffix in range(after))
        shape[axis] = r
    return v


def phase_return(m, b, readings, arity=1):
    """Return attained integer moments and one representative, NOT the unique source.

    The full source family is representative + kernel(H tensor ... tensor H).
    Integral moments and regeneration certify attainment, including negative b.
    """
    data = phase_coordinates(m,b)
    y = tuple(readings)
    if any(type(v) is not int for v in y):
        raise ValueError('require integer phase readings')
    mu = tensor_apply(data['extract'],y,arity)
    if any(Fraction(v).denominator != 1 for v in mu):
        raise ValueError('phase readings fail integer moment divisibility')
    mu = tuple(map(int,mu))
    if tensor_apply(data['regenerate'],mu,arity) != y:
        raise ValueError('phase readings fail full regeneration')
    return mu, tensor_apply(data['section'],mu,arity)


def phase_record(m, b, source, arity=1):
    """Forward lossless record of a supplied source, including its actual residual.

    Unlike phase_return, this constructor receives the source. The residual
    cannot in general be recovered from its phase readings alone.
    """
    source = tuple(source)
    if any(type(v) is not int for v in source):
        raise ValueError('require integer source coefficients')
    data = phase_coordinates(m,b)
    y = tensor_apply(data['observation'],source,arity)
    mu, representative = phase_return(m,b,y,arity)
    residual = tuple(x-s for x,s in zip(source,representative))
    return {'readings':y, 'moments':mu, 'representative':representative,
            'residual':residual, 'image_rank':data['rank']**arity,
            'kernel_rank':m**arity-data['rank']**arity}


def phase_completion_chart(m, b):
    """Unimodular source chart: returned phase moments followed by kernel coordinates.

    Extra coordinates are actual source observations, not inferred from phases.
    The inverse keeps the same coordinate order. Tensor powers complete any arity.
    """
    data = phase_coordinates(m,b)
    r = data['rank']
    if b == 0:
        free = tuple(range(1,m))
        kernel = [tuple(int(x==j)-int(x==0) for x in range(m)) for j in free]
    else:
        d, ell = gcd(b,m), m//gcd(b,m)
        free = tuple(x for x in range(ell,m) if x != ell)
        # d=1 has no free positions; otherwise ell is the section's moment pivot.
        kernel = [tuple(int(x==j)-int(x==j % ell)
                        -(j//ell)*(int(x==ell)-int(x==0)) for x in range(m))
                  for j in free]
    forward = data['moments']+tuple(tuple(int(x==j) for x in range(m)) for j in free)
    inverse = tuple(data['section'][x]+tuple(k[x] for k in kernel) for x in range(m))
    if len(forward) != m or len(inverse[0]) != m:
        raise ArithmeticError('incomplete source chart')
    return {'forward':forward, 'inverse':inverse, 'moment_rank':r,
            'additional_source_positions':free}


def pair_triple_return(pair_values, triple, size, modulus=None):
    """Return integer or modular sources from all pair sums plus x0+x1+x2.

    The one additional triple removes the common two-torsion ambiguity.
    Every supplied pair and the triple are regenerated; no division is used.
    """
    if type(size) is not int or size < 3 or type(triple) is not int:
        raise ValueError('require >=3 sources and integer readings')
    if modulus is not None and (type(modulus) is not int or modulus < 1):
        raise ValueError('modulus must be a positive integer')
    edges = {(i,j) for i in range(size) for j in range(i+1,size)}
    if set(pair_values) != edges or any(type(v) is not int for v in pair_values.values()):
        raise ValueError('require every labeled pair exactly once')
    norm = (lambda x:x) if modulus is None else (lambda x:x % modulus)
    x0 = norm(triple-pair_values[1,2])
    x = (x0,)+tuple(norm(pair_values[0,j]-x0) for j in range(1,size))
    if any(norm(x[i]+x[j]) != norm(y) for (i,j),y in pair_values.items()) or norm(sum(x[:3])) != norm(triple):
        raise ValueError('pair/triple readings have no common source')
    return x


def defect_return(n, at_zero, at_one, defect):
    """Return F(n) from F(0), F(1), and Xi(j,0,1); valid at signed integer n."""
    if type(n) is not int:
        raise ValueError('integer address required')
    step = at_one-at_zero
    value = at_zero
    if n >= 0:
        for j in range(n): value += step-defect(j,0,1)
    else:
        for j in range(-1,n-1,-1): value += defect(j,0,1)-step
    return value


def nonnegative_phase_sources(m, b, readings, arity=1):
    """Enumerate the entire nonnegative integer fiber, with no fitted cutoff.

    Total mass comes from the returned all-fiber moments. The finite search
    can be expensive; this is an exact completion procedure, not a fast solver.
    Unattained integer phase data raises ValueError; an empty feasible fiber
    yields nothing. Each returned source regenerates the same moments.
    """
    from itertools import product
    mu, _ = phase_return(m,b,readings,arity)
    data = phase_coordinates(m,b)
    r = data['rank']
    fibers = 1 if b == 0 else m//gcd(b,m)
    mass = sum(value for value,idx in zip(mu,product(range(r),repeat=arity))
               if all(i<fibers for i in idx))
    if mass < 0:
        return
    size=m**arity
    # Iterative weak-composition traversal avoids a source-dimension recursion limit.
    stack=[((),mass)]
    while stack:
        prefix,left=stack.pop()
        if len(prefix)==size-1:
            source=prefix+(left,)
            if tensor_apply(data['moments'],source,arity)==mu:
                yield source
        else:
            for value in range(left,-1,-1):
                stack.append((prefix+(value,),left-value))


def pair_total_return(pair_values, total, size, modulus=None):
    """Odd-arity return using the aggregate total and existing pair readings.

    Pair the other size-1 slots; subtract their readings from the total.
    This is a byproduct of the existing aggregation, not a fitted triple input.
    """
    if type(size) is not int or size<3 or size%2==0 or type(total) is not int:
        raise ValueError('require odd arity >=3 and integer aggregate')
    if modulus is not None and (type(modulus) is not int or modulus<1):
        raise ValueError('require a positive integer modulus')
    edges={(i,j) for i in range(size) for j in range(i+1,size)}
    if set(pair_values)!=edges or any(type(v) is not int for v in pair_values.values()):
        raise ValueError('require all labeled integer pair readings')
    norm=(lambda x:x) if modulus is None else (lambda x:x%modulus)
    x0=norm(total-sum(pair_values[j,j+1] for j in range(1,size,2)))
    x=(x0,)+tuple(norm(pair_values[0,j]-x0) for j in range(1,size))
    if norm(sum(x))!=norm(total) or any(norm(x[i]+x[j])!=norm(y) for (i,j),y in pair_values.items()):
        raise ValueError('pair readings and aggregate have no common source')
    return x


def quotient_defect_return(n, m, defect):
    """Return a quotient from its complete one-period defect slice.

    Unit winding and ordered crossings force the phase. Validate every supplied
    period value and the requested n slice. Other, unqueried callback values
    are not thereby certified as a complete ternary defect field.
    """
    if type(m) is not int or m<1 or type(n) is not int:
        raise ValueError('require integer address and positive integer width')
    values=tuple(defect(j,0,1) for j in range(m))
    if any(type(v) is not int for v in values) or values[0]!=0:
        raise ValueError('invalid canonical defect slice')
    numerator=1+sum(values[1:])
    if numerator%m:
        raise ValueError('defects violate the integer period-winding condition')
    first=numerator//m
    steps=tuple(first-v for v in values)
    if any(v not in (0,1) for v in steps) or sum(steps)!=1:
        raise ValueError('defects violate monotone unit winding')
    h=m-1-steps.index(1)
    F=lambda x:(x+h)//m
    observed=defect(n,0,1)
    if type(observed) is not int or observed!=F(n)+F(1)-F(n+1):
        raise ValueError('requested defect disagrees with the returned phase')
    return F(n)


def phase_circulation_return(m,b,phase_readings,circulation_readings,arity=1,*,nonnegative=False):
    """Return a common source from phase and its existing endpoint-column circulation.

    Subtract the moment representative's circulation and invert just that
    residual. All joint phase and circulation readings must regenerate.
    The full endpoint circulation is already injective on this domain; the
    phase record supplies decomposition and a common-source compatibility check.
    """
    if type(m) is not int or m<2 or type(b) is not int or not b:
        raise ValueError('require width >=2 and nonzero integer multiplier')
    phase_readings=tuple(phase_readings)
    mu,section=phase_return(m,b,phase_readings,arity)
    values=tuple(circulation_readings)
    if any(type(v) is not int for v in values) or len(values)!=m**arity:
        raise ValueError('require the complete integer circulation tensor')
    mask=directional_mask(m,b)
    K=tuple(tuple(mask[(x+t)%m] for x in range(m)) for t in range(m))
    # Construct the exact inverse from its action on coordinate readings.
    columns=[circulation_inverse(mask,tuple(int(t==j) for t in range(m))) for j in range(m)]
    inverse=tuple(tuple(columns[j][i] for j in range(m)) for i in range(m))
    section_read=tensor_apply(K,section,arity)
    residual=tensor_apply(inverse,tuple(y-s for y,s in zip(values,section_read)),arity)
    source=tuple(s+e for s,e in zip(section,residual))
    if any(Fraction(v).denominator!=1 for v in source):
        raise ValueError('joint readings have no integer source')
    source=tuple(map(int,source))
    data=phase_coordinates(m,b)
    if tensor_apply(data['observation'],source,arity)!=tuple(phase_readings) or tensor_apply(K,source,arity)!=values:
        raise ValueError('phase and circulation readings have no common source')
    if nonnegative and any(v<0 for v in source):
        raise ValueError('unique common source is not nonnegative')
    return {'source':source,'moments':mu,'residual':tuple(x-s for x,s in zip(source,section))}


def rational_carry_refinement(numerator,denominator,radix,steps):
    """Serialize one retained rational in a selected positional radix.

    This is the geometric scale chain s_j=radix**j, not the base-free parent
    of quotient/section transport.  Signed rational input.
    A_{j+1}=radix*A_j+digit_j; each digit is the existing carry
    floor(radix*remainder/denominator). No float approximation. The final
    prefix specifies [lower,upper), including the lower endpoint only. The
    retained remainder also gives the exact original fraction at every step.
    """
    if any(type(x) is not int for x in (numerator,denominator,radix,steps)) or denominator<1 or radix<2 or steps<0:
        raise ValueError('require integer rational data, radix>=2 and steps>=0')
    q,r=divmod(numerator,denominator)
    prefixes=[q];remainders=[r];digits=[]
    for _ in range(steps):
        digit,r=divmod(radix*r,denominator)
        q=radix*q+digit
        prefixes.append(q);remainders.append(r);digits.append(digit)
    return {'prefixes':tuple(prefixes),'remainders':tuple(remainders),'digits':tuple(digits),
            'interval':(Fraction(q,radix**steps),Fraction(q+1,radix**steps)),
            'interval_closed':(True,False)}


def offset_table_return(table):
    """Recover the coprime gap/digit family from its labeled distinct-pair table.

    Rows are x=0..m-1 and columns d=1..m-1. Base is returned from the
    table, not supplied. Every cell is regenerated before dependent outputs.
    This certifies the coprime family, not the least-base selection rule.
    """
    O=tuple(map(tuple,table));m=len(O)
    if m<3 or any(len(row)!=m-1 for row in O) or any(type(v) is not int for row in O for v in row):
        raise ValueError('require an integer m by m-1 labeled table, m>=3')
    total=sum(map(sum,O))
    if total%(m-1)**2 or total%(2*(m-1)):
        raise ValueError('table margins violate base/genus divisibility')
    b=1+total//(m-1)**2;G=total//(2*(m-1))
    if b<2 or gcd(b,m)!=1:
        raise ValueError('table does not supply a coprime base >=2')
    numerators=tuple(sum(row)-G for row in O)
    if any(v%(m-2) for v in numerators):
        raise ValueError('table margins violate quotient divisibility')
    g=tuple(v//(m-2) for v in numerators)
    if g!=tuple(b*x//m for x in range(m)) or O!=tuple(tuple(g[x]+g[(x+d)%m] for d in range(1,m)) for x in range(m)):
        raise ValueError('table fails full gap-family regeneration')
    remainder=tuple(b*x-m*g[x] for x in range(m))
    orbit=[];r=1
    for _ in range(m):
        orbit.append(r);r=remainder[r]
        if r==1:break
    else:raise ArithmeticError('unit residue orbit failed finite closure')
    L=len(orbit);W=(b**L-1)//m
    prime=all(m%q for q in range(2,isqrt(m)+1))
    lift=({'omega':W%m,'order_ratio':m//gcd(W,m)} if prime and L==m-1 else None)
    return {'width':m,'base':b,'gap_profile':g,'remainder':remainder,
            'displacement':tuple(x-remainder[x] for x in range(m)),
            'genus':G,'frobenius':m*b-m-b,'orbit':tuple(orbit),
            'digits':tuple(g[x] for x in orbit),'period':L,'word':W,'prime_primitive_lift':lift}


def contact_record(field):
    """Boundary and every closed-flow coordinate from a full ordered contact field."""
    F=tuple(map(tuple,field));m=len(F)
    if m<1 or any(len(row)!=m for row in F) or any(type(v) is not int for row in F for v in row):
        raise ValueError('require a nonempty square integer contact field')
    boundary=tuple(sum(F[x][t] for x in range(m))-sum(F[t]) for t in range(m))
    coordinates=tuple(F[x][y] for x in range(m) for y in range(m) if x!=0 or y==0)
    return boundary,coordinates


def contact_return(boundary, cycle_coordinates):
    """Invert the boundary/cycle record; zero boundary does not zero the cycles."""
    d=tuple(boundary);c=tuple(cycle_coordinates);m=len(d)
    if m<1 or len(c)!=m*m-m+1 or any(type(v) is not int for v in d+c) or sum(d):
        raise ValueError('invalid integer boundary/cycle record')
    F=[[0]*m for _ in range(m)];values=iter(c)
    for x in range(m):
        for y in range(m):
            if x!=0 or y==0:F[x][y]=next(values)
    for t in range(1,m):
        F[0][t]=d[t]-sum(F[x][t] for x in range(1,m))+sum(F[t])
    result=tuple(map(tuple,F))
    if contact_record(result)!=(d,c):raise ArithmeticError('contact return failed regeneration')
    return result


def power_bit_carry_record(value, bit):
    """Explain additive 2**bit displacement and its XOR reading by the same carry run."""
    if type(value) is not int or value<0 or type(bit) is not int or bit<0:
        raise ValueError('require nonnegative integer word and bit position')
    q=value>>bit;length=0
    while q&1:
        length+=1;q>>=1
    moved=value+(1<<bit)
    return {'value':moved,'carry_run':length,'xor_displacement':value^moved,
            'toggle_block':((1<<(length+1))-1)<<bit}
