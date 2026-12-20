"""Source-preserving joint returns and residual-directed finite probe discovery.

Finite tables name source occurrences, not just equal projected values. All
tables are actual supplied maps on the same finite domain. A candidate probe
is a possible acquisition: its value is never silently added to the record.
No undeclared structure, cost, preferred anchor or physical model is introduced.
"""
from itertools import combinations
from fractions import Fraction
if __package__:
    from .completion import integer_target
    from .readers import (geometric_occupation_record, linear_target_return,
                          minimal_reading_covers, rational_carry_refinement)
else:
    from completion import integer_target
    from readers import (geometric_occupation_record, linear_target_return,
                          minimal_reading_covers, rational_carry_refinement)


def _eight_seat_pin(word, seat_labels, puncture):
    labels = tuple(seat_labels)
    if type(word) is not int or not 0 <= word < 256:
        raise ValueError('eight-bit word required')
    if (len(labels) != 8 or any(type(x) is not int for x in labels)
            or set(labels) != set(range(8))):
        raise ValueError('seat labels must permute the declared F2^3 addresses')
    if type(puncture) is not int or not 0 <= puncture < 8:
        raise ValueError('puncture must be a declared address')
    reference = sum(((word >> j) & 1) << x for j, x in enumerate(labels))
    return labels, reference


def pinned_code_description(word, seat_labels, puncture, epoch):
    """L4c.7a: whole word = extended codeword XOR pinned section residual.

    Bit j occurs at canonical address seat_labels[j]. The caller supplies that
    actual transport, puncture and unchanged epoch tag; no physical clock or
    phase action is inferred from the tag. All 256 words are admitted, including
    odd parity and one-hot selectors. The returned compact codeword alone has
    sixteen residual alternatives. The complete return retains both.
    """
    labels, reference = _eight_seat_pin(word, seat_labels, puncture)
    parity = bin(reference).count('1') & 1
    syndrome = 0
    for address in range(1, 8):
        if (reference >> (puncture ^ address)) & 1:
            syndrome ^= address
    # (1+S)e_r + e_(M+(1+S)r), with s=M+Sr, also when s=0.
    residual = ((1 ^ parity) << puncture) ^ (1 << (puncture ^ syndrome))
    code = reference ^ residual
    displayed = lambda w: sum(((w >> x) & 1) << j
                              for j, x in enumerate(labels))
    return dict(word=word, codeword=displayed(code),
                residual=displayed(residual), parity=parity, syndrome=syndrome,
                seat_labels=labels, puncture=puncture, epoch=epoch,
                reference_word=reference)


def pinned_code_inverse(codeword, parity, syndrome, seat_labels, puncture, epoch):
    """Return the full addressed word from its compact code and residual data."""
    labels, code = _eight_seat_pin(codeword, seat_labels, puncture)
    if type(parity) is not int or parity not in (0, 1):
        raise ValueError('binary parity required')
    if type(syndrome) is not int or not 0 <= syndrome < 8:
        raise ValueError('three-bit syndrome required')
    moment = 0
    for x in range(8):
        if (code >> x) & 1:
            moment ^= x
    if (bin(code).count('1') & 1) or moment:
        raise ValueError('compact word is outside the pinned [8,4,4] code')
    residual = ((1 ^ parity) << puncture) ^ (1 << (puncture ^ syndrome))
    reference = code ^ residual
    word = sum(((reference >> x) & 1) << j for j, x in enumerate(labels))
    return pinned_code_description(word, labels, puncture, epoch)


def readdress_pinned_code(record, seat_labels, epoch):
    """Transport the same whole word, code, residual and reader to a new pin."""
    old = pinned_code_inverse(record['codeword'], record['parity'],
                              record['syndrome'], record['seat_labels'],
                              record['puncture'], record['epoch'])
    if old != record:
        raise ValueError('the supplied pinned record does not regenerate')
    labels, _ = _eight_seat_pin(0, seat_labels, record['puncture'])
    word = sum(((old['reference_word'] >> x) & 1) << j
               for j, x in enumerate(labels))
    return pinned_code_description(word, labels, record['puncture'], epoch)


def advance_pinned_code(record, displacement, next_epoch):
    """L4c.7c: apply a supplied whole-word change in the retained seat chart.

    The displacement is supplied by the history, not inferred from matching
    compact values. Return its own complete description, the next complete
    record, and the codeword produced by the nonlinear leader section. A pure
    relabeling uses readdress_pinned_code instead.
    """
    old = readdress_pinned_code(record, record['seat_labels'], record['epoch'])
    change = pinned_code_description(
        displacement, old['seat_labels'], old['puncture'],
        ('displacement', old['epoch'], next_epoch))
    parity = old['parity'] ^ change['parity']
    syndrome = old['syndrome'] ^ change['syndrome']
    section_sum = pinned_code_inverse(
        0, parity, syndrome, old['seat_labels'], old['puncture'], next_epoch)
    correction = old['residual'] ^ change['residual'] ^ section_sum['residual']
    new_code = old['codeword'] ^ change['codeword'] ^ correction
    new = pinned_code_inverse(new_code, parity, syndrome,
                              old['seat_labels'], old['puncture'], next_epoch)
    return dict(previous=old, displacement=change, next=new,
                section_correction=correction)


def _field8_product(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 0b1011
    return out


def _field8_power(x, exponent):
    out = 1
    for _ in range(exponent):
        out = _field8_product(out, x)
    return out


def _field8_trace(x):
    return x ^ _field8_power(x, 2) ^ _field8_power(x, 4)


def contextual_binary_coefficients(word):
    """L4c.2 in its declared GF(8) polynomial chart; retain the seat pin too."""
    _, word = _eight_seat_pin(word, tuple(range(8)), 0)
    parity = bin(word).count('1') & 1
    a, b = 0, 0
    for x in range(1, 8):
        if (word >> x) & 1:
            a ^= _field8_power(x, 6)
            b ^= _field8_power(x, 4)
    return (word & 1) ^ parity, a, b, parity


def contextual_binary_word(c, a, b, parity):
    """L4c.1: regenerate all eight addressed readings, including odd parity."""
    if (any(type(x) is not int for x in (c, a, b, parity))
            or c not in (0, 1) or parity not in (0, 1)
            or not 0 <= a < 8 or not 0 <= b < 8):
        raise ValueError('binary c/parity and GF(8) a/b required')
    return sum((c ^ _field8_trace(_field8_product(a, x)
                                ^ _field8_product(b, _field8_power(x, 3)))
                ^ (parity if x == 0 else 0)) << x for x in range(8))


def contextual_binary_product(left, right):
    """L4c.4a: pointwise AND in the complete returned field coordinates.

    The two inputs describe conditions on the same eight addressed seats.
    Mixed terms enter both the exchanged component and parity. Other binary
    Boolean operations follow by addition and the constant-one condition;
    their operands still retain their actual shared occurrence.
    """
    left, right = tuple(left), tuple(right)
    for record in (left, right):
        if (len(record) != 4 or any(type(x) is not int for x in record)
                or record[0] not in (0, 1) or record[3] not in (0, 1)
                or not 0 <= record[1] < 8 or not 0 <= record[2] < 8):
            raise ValueError('complete binary/GF(8) coordinates required')
    c, a, b, p = left
    d, A, B, t = right
    mul, power = _field8_product, _field8_power
    a2, b2, A2, B2 = (power(x, 2) for x in (a, b, A, B))
    a4, b4, A4, B4 = (power(x, 2) for x in (a2, b2, A2, B2))
    cross = _field8_trace(mul(a, B2) ^ mul(A, b2))
    return (c*d ^ cross,
            c*A ^ d*a ^ mul(a4,A4) ^ mul(b,B4) ^ mul(b4,B)
                ^ mul(a2,B2) ^ mul(A2,b2),
            c*B ^ d*b ^ mul(a,A2) ^ mul(a2,A) ^ mul(b4,B4)
                ^ mul(a4,B2) ^ mul(A4,b2),
            c*t ^ d*p ^ p*t ^ cross)


def quotient_complement_integer_display(modulus, scale, stop):
    """The unbounded complementary quotient readings of L4c.5a.2e--g.

    ``modulus`` and ``scale`` supply ``m`` and ``b`` with ``b>m>=1``.
    The returned records address the integers ``0 <= t < stop``.  ``V`` is
    the attained quotient section and ``H`` is its omitted NOT-space, hence
    ``NOT_H=V`` on the declared carrier.  On ``V``, ``not_count`` is the
    number of H positions strictly below the attained value, so
    ``value = rank + not_count``.  Occurrence ranks are returned rather than
    inferred from a finite mask.
    """
    if (type(modulus) is not int or type(scale) is not int
            or type(stop) is not int or modulus < 1 or scale <= modulus
            or stop < 0):
        raise ValueError('Integers b>m>=1 and stop>=0 are required')
    m, b, r = modulus, scale, scale-modulus

    def ceil_div(numerator, denominator):
        return (numerator+denominator-1)//denominator

    records = []
    for value in range(stop):
        quotient_count = (ceil_div(m*(value+1),b)
                          -ceil_div(m*value,b))
        complement_count = ((r*(value+1))//b-(r*value)//b)
        if quotient_count+complement_count != 1:
            raise AssertionError('Complementary quotient partition failed')
        if quotient_count:
            rank = ceil_div(m*value,b)
            returned = b*rank//m
            side = 'NOT_H'
            section = 'V'
            role = 'ATTAINED'
            signed = -value
            not_count = value-rank
            if not_count != r*rank//m:
                raise AssertionError('NOT-coordinate identity failed')
        else:
            rank = r*(value+1)//b
            returned = ceil_div(b*rank,r)-1
            side = 'H'
            section = 'H'
            role = 'NOT'
            signed = value
            not_count = None
        if returned != value:
            raise AssertionError('Complement rank failed to return its value')
        records.append({
            'modulus':m,
            'scale':b,
            'complement_width':r,
            'value':value,
            'side':side,
            'section':section,
            'role':role,
            'rank':rank,
            'not_count':not_count,
            'signed_integer':signed})
    return tuple(records)


def h_not_h_signed_term(index, modulus, scale):
    """One unbounded signed H/NOT-H term; ``index`` starts at one.

    Positive terms are omitted ``H`` occurrences and negative terms are
    attained ``NOT_H=V`` occurrences.  Zero is intentionally outside this
    scalar stream because a signed zero would hide its ``V`` incidence.
    """
    if type(index) is not int or index < 1:
        raise ValueError('A positive integer index is required')
    return quotient_complement_integer_display(
        modulus,scale,index+1)[index]['signed_integer']


def documented_69_duality_display():
    """The sourced C6/C9 complement, its integer readings, and residual 3.

    The eight positions are the supplied word occurrences, not a general
    dimension choice.  Prefixes retain their order; the full records retain
    both incidence profiles and the two opposed multiplicity comparisons.
    """
    words = ('WHO','WHAT','WHERE','WHEN','WHY','HOW','WHICH','WAY')
    c6 = (1,1,0,0,0,1,1,0)
    c9 = (0,0,1,1,1,0,0,1)
    if any(left+right != 1 for left,right in zip(c6,c9)):
        raise AssertionError('C6 and C9 are not complementary')
    direct = tuple(6*left+9*right for left,right in zip(c6,c9))
    opposed = tuple(9*left+6*right for left,right in zip(c6,c9))

    def prefixes(values):
        total = 0
        answer = []
        for value in values:
            total += value
            answer.append(total)
        return tuple(answer)

    def response(label):
        a,b,c,d = tuple((label >> shift) & 1 for shift in (3,2,1,0))
        bits = (a^d,a^b,c^d)
        return 4*bits[0]+2*bits[1]+bits[2]

    word_once = (1,1,1,1,1,1,1,1)
    h_occurrences = (1,1,1,1,1,1,2,0)
    direct_difference = sum(value*(w-h) for value,w,h in zip(
        direct,word_once,h_occurrences))
    opposed_difference = sum(value*(h-w) for value,w,h in zip(
        opposed,word_once,h_occurrences))
    return {
        'words':words,
        'C6':c6,
        'C9':c9,
        'integer_reading':direct,
        'opposed_integer_reading':opposed,
        'prefix_reading':prefixes(direct),
        'opposed_prefix_reading':prefixes(opposed),
        'response_6':response(6),
        'response_9':response(9),
        'endpoint_difference':9-6,
        'direct_incidence_difference':direct_difference,
        'opposed_incidence_difference':opposed_difference}


def _first_primes(count):
    """Return the first ``count`` primes by exact trial division.

    Prime order is a declared serialization coordinate.  It is not a numeral
    radix, an intrinsic order on the encoded relation, or a claim that prime
    factorization generated that relation.
    """
    if type(count) is not int or count < 0:
        raise ValueError('Prime count must be a nonnegative integer')
    primes = []
    candidate = 2
    while len(primes) < count:
        prime = True
        for p in primes:
            if p*p > candidate:
                break
            if candidate % p == 0:
                prime = False
                break
        if prime:
            primes.append(candidate)
        candidate = 3 if candidate == 2 else candidate+2
    return tuple(primes)


def pack_nonnegative_sequence(values):
    """Pack one finite nonnegative-integer sequence into one positive integer.

    If ``p_j`` is the j-th prime (``p_0=2``), the declared chart is

    ``2^(len(values)+1) * product(p_(j+1)^(values[j]+1))``.

    Unique factorization gives the inverse.  Length and zero entries are
    retained, unlike an unframed product of prime powers.  This is one exact
    non-positional serialization after an order has been supplied; it is not
    a parent relation or a basis-free invariant.
    """
    values = tuple(values)
    if any(type(value) is not int or value < 0 for value in values):
        raise ValueError('Packed values must be nonnegative integers')
    primes = _first_primes(len(values)+1)
    packed = 2**(len(values)+1)
    for prime,value in zip(primes[1:],values):
        packed *= prime**(value+1)
    return packed


def _prime_valuation_quotient(remaining, prime):
    """Return (v_p(remaining), remaining/p**v_p) by exact power chunks.

    The caller supplies positive remaining and an actual prime.  Retain powers
    p**(1,2,4,...) that divide the original remaining; greedily remove them in
    descending order.  The exponent's binary digits are therefore exact.
    """
    powers = []
    power, weight = prime, 1
    while power <= remaining and remaining % power == 0:
        powers.append((power, weight))
        power *= power
        weight *= 2
    exponent = 0
    for power, weight in reversed(powers):
        quotient, residue = divmod(remaining, power)
        if residue == 0:
            remaining = quotient
            exponent += weight
    return exponent, remaining


def unpack_nonnegative_sequence(packed):
    """Inverse of the unchanged framed prime chart, rejecting extra factors."""
    if type(packed) is not int or packed <= 0:
        raise ValueError('Packed record must be a positive integer')
    exponent_two = (packed & -packed).bit_length()-1
    if exponent_two < 1:
        raise ValueError('Packed record lacks its length factor')
    remaining = packed >> exponent_two
    length = exponent_two-1
    values = []
    for prime in _first_primes(length+1)[1:]:
        exponent, remaining = _prime_valuation_quotient(remaining, prime)
        if exponent < 1:
            raise ValueError('Packed record omits a declared coordinate')
        values.append(exponent-1)
    if remaining != 1:
        raise ValueError('Packed record has factors outside its declared length')
    return tuple(values)



def _zigzag(integer):
    if type(integer) is not int:
        raise ValueError('Expected an integer')
    return 2*integer if integer >= 0 else -2*integer-1


def _unzigzag(natural):
    if type(natural) is not int or natural < 0:
        raise ValueError('Expected a nonnegative integer')
    return natural//2 if natural % 2 == 0 else -(natural//2)-1


def _typed_tokens(value):
    """Self-delimiting tokens for exact finite labels used by the router."""
    if value is None:
        return (0,)
    if type(value) is bool:
        return (1,int(value))
    if type(value) is int:
        return (2,_zigzag(value))
    if type(value) is str:
        data = value.encode('utf-8')
        return (3,len(data))+tuple(data)
    if type(value) is tuple:
        return (4,len(value))+sum((_typed_tokens(item) for item in value),())
    if type(value) is list:
        return (5,len(value))+sum((_typed_tokens(item) for item in value),())
    if type(value) is Fraction:
        return (6,_zigzag(value.numerator),value.denominator)
    if type(value) is bytes:
        return (7,len(value))+tuple(value)
    raise ValueError('Router labels must use the declared finite token types')


def _typed_from(tokens, start=0):
    if start >= len(tokens):
        raise ValueError('Truncated typed record')
    tag = tokens[start]
    at = start+1
    if tag == 0:
        return None,at
    if tag == 1:
        if at >= len(tokens) or tokens[at] not in (0,1):
            raise ValueError('Invalid Boolean token')
        return bool(tokens[at]),at+1
    if tag == 2:
        if at >= len(tokens):
            raise ValueError('Truncated integer token')
        return _unzigzag(tokens[at]),at+1
    if tag in (3,7):
        if at >= len(tokens):
            raise ValueError('Truncated byte-string token')
        length = tokens[at]; at += 1
        end = at+length
        if end > len(tokens) or any(value > 255 for value in tokens[at:end]):
            raise ValueError('Invalid byte-string payload')
        data = bytes(tokens[at:end])
        if tag == 7:
            return data,end
        try:
            return data.decode('utf-8'),end
        except UnicodeDecodeError as error:
            raise ValueError('Invalid UTF-8 string payload') from error
    if tag in (4,5):
        if at >= len(tokens):
            raise ValueError('Truncated container token')
        length = tokens[at]; at += 1
        items = []
        for _ in range(length):
            item,at = _typed_from(tokens,at)
            items.append(item)
        return (tuple(items) if tag == 4 else items),at
    if tag == 6:
        if at+1 >= len(tokens) or tokens[at+1] <= 0:
            raise ValueError('Invalid rational token')
        return Fraction(_unzigzag(tokens[at]),tokens[at+1]),at+2
    raise ValueError('Unknown typed-token tag')


def pack_typed_record(value):
    """Return one exact integer chart of a finite typed record."""
    return pack_nonnegative_sequence(_typed_tokens(value))


def unpack_typed_record(packed):
    """Return the exact finite typed record stored by ``pack_typed_record``."""
    tokens = unpack_nonnegative_sequence(packed)
    value,at = _typed_from(tokens)
    if at != len(tokens):
        raise ValueError('Typed record has trailing coordinates')
    return value


def dependent_response_registry(sources, context_outcomes):
    """Return the exact cells ``(source, context, outcome)`` for ``Y_c``.

    ``context_outcomes`` is an ordered iterable of ``(context, outcomes)``.
    The result is the dependent registry

    ``A = {(x,c,y): x in K, c in C, y in Y_c}``.

    It adds no coefficient for an outcome outside a context's codomain.  This
    is the cell set used by L4d.3l; the v1 integer router below is its
    common-outcome specialization.
    """
    sources = _validated_source_identities(sources)
    context_outcomes = tuple((context,tuple(outcomes))
                             for context,outcomes in context_outcomes)
    contexts = tuple(context for context,_ in context_outcomes)
    if len(_typed_unique(contexts)) != len(contexts) or \
       any(len(_typed_unique(outcomes)) != len(outcomes)
           for _,outcomes in context_outcomes):
        raise ValueError('Dependent response registries require distinct labels')
    return tuple((source,context,outcome)
                 for source in sources
                 for context,outcomes in context_outcomes
                 for outcome in outcomes)


def finite_response_router(sources, contexts, outcomes, response_records):
    """Encode a common-outcome finite response relation as one reversible integer.

    A response record is ``(source, context, outcome, multiplicity)``.  The
    three supplied registries retain all zero cells by their absence and every
    positive cell by its multiplicity.  This v1 format uses the same declared
    outcome envelope for every context.  If the actual codomains are ``Y_c``,
    use ``dependent_response_registry`` to retain their exact cell set: a zero
    in this rectangular envelope conflates an unattained outcome in ``Y_c``
    with an outcome outside ``Y_c``.  Undefinedness, probability
    weights or other distinctions must be explicit outcomes/contexts; this
    function does not invent them.  Registry order is situated serialization
    metadata.
    """
    sources = _validated_source_identities(sources)
    contexts,outcomes = map(tuple,(contexts,outcomes))
    if any(len(_typed_unique(items)) != len(items)
           for items in (contexts,outcomes)):
        raise ValueError('Router registries must contain distinct labels')
    source_indices = {
        _typed_hash_key(value):j for j,value in enumerate(sources)}
    context_indices = {
        _typed_hash_key(value):j for j,value in enumerate(contexts)}
    outcome_indices = {
        _typed_hash_key(value):j for j,value in enumerate(outcomes)}
    indexed = []
    seen = set()
    for record in response_records:
        record = tuple(record)
        if len(record) != 4:
            raise ValueError('Expected source, context, outcome and multiplicity')
        source,context,outcome,multiplicity = record
        try:
            source_index = source_indices[_typed_hash_key(source)]
            context_index = context_indices[_typed_hash_key(context)]
            outcome_index = outcome_indices[_typed_hash_key(outcome)]
        except (KeyError,TypeError,ValueError):
            raise ValueError('Response record lies outside a declared registry')
        if type(multiplicity) is not int or multiplicity <= 0:
            raise ValueError('Response multiplicity must be a positive integer')
        cell = (source_index,context_index,outcome_index)
        if cell in seen:
            raise ValueError('Duplicate response cells must be combined explicitly')
        seen.add(cell)
        indexed.append(cell+(multiplicity,))
    indexed.sort()
    payload = ('finite-response-router-v1',sources,contexts,outcomes,tuple(indexed))
    return pack_typed_record(payload)


def decode_finite_response_router(packed):
    """Decode the router integer and derive full profiles, classes and Delta.

    ``profiles`` is the complete ``chi``-style context response for each
    source.  ``distinguishing_contexts`` gives the exact contexts in which two
    attained source occurrences differ.  No semantic/physical intertwiner is
    inferred from the decoded labels.
    """
    payload = unpack_typed_record(packed)
    if type(payload) is not tuple or len(payload) != 5 or \
       payload[0] != 'finite-response-router-v1':
        raise ValueError('Not a finite-response-router-v1 record')
    _,sources,contexts,outcomes,indexed = payload
    try:
        sources = _validated_source_identities(sources)
    except ValueError:
        raise ValueError('Decoded router has invalid registries')
    if (type(contexts) is not tuple or type(outcomes) is not tuple or
            len(_typed_unique(contexts)) != len(contexts) or
            len(_typed_unique(outcomes)) != len(outcomes)):
        raise ValueError('Decoded router has invalid registries')
    tensor = {(i,j,k):0 for i in range(len(sources))
                         for j in range(len(contexts))
                         for k in range(len(outcomes))}
    previous = None
    for record in indexed:
        if type(record) is not tuple or len(record) != 4:
            raise ValueError('Decoded router has an invalid response cell')
        i,j,k,multiplicity = record
        if any(type(value) is not int for value in record) or \
           not (0 <= i < len(sources) and 0 <= j < len(contexts) and
                0 <= k < len(outcomes) and multiplicity > 0) or \
           previous is not None and (i,j,k) <= previous:
            raise ValueError('Decoded router cell is out of range or noncanonical')
        tensor[i,j,k] = multiplicity
        previous = (i,j,k)
    profiles = []
    for i,source in enumerate(sources):
        contexts_for_source = []
        for j,context in enumerate(contexts):
            family = tuple((outcomes[k],tensor[i,j,k])
                           for k in range(len(outcomes)) if tensor[i,j,k])
            contexts_for_source.append((context,family))
        profiles.append((source,tuple(contexts_for_source)))
    profile_map = dict(profiles)
    classes = _classes(sources,profile_map)
    deltas = tuple(
        (sources[left],sources[right],
         tuple(contexts[j] for j in range(len(contexts))
               if not _typed_equal(profiles[left][1][j][1],
                                   profiles[right][1][j][1])))
        for left,right in combinations(range(len(sources)),2))
    records = tuple((sources[i],contexts[j],outcomes[k],multiplicity)
                    for i,j,k,multiplicity in indexed)
    return {'integer':packed,'sources':sources,'contexts':contexts,
            'outcomes':outcomes,'records':records,'profiles':tuple(profiles),
            'classes':classes,'distinguishing_contexts':deltas}


def restrict_finite_response_router(packed, sources=None, contexts=None,
                                    outcomes=None):
    """Restrict a finite response tensor and return its ambient tensor fiber.

    The optional registries are ordered subsets of the decoded registries;
    omitted arguments retain the corresponding whole registry.  The snapshot
    fixes every coefficient in the retained Cartesian block, including zeros.
    In the unrestricted tensor family, coefficients outside that block are
    independently free in ``N_0``. ``free_cells`` describes this rectangular
    ambient fiber; it is the typed L4d.3l fiber only when every retained
    context has this same outcome codomain.  For differing ``Y_c``, use
    ``dependent_response_registry`` to retain the exact admissible cells.
    ``actual_omitted_records`` retains the supplied extension. Existing source
    functions may constrain those cells jointly. For a finite admitted source
    family, use its restricted snapshots as probes in ``joint_return`` to
    return precisely the extensions allowed by that same family (L4d.3l).
    """
    decoded = decode_finite_response_router(packed)

    def ordered_subset(requested, registry, name, source_registry=False):
        if requested is None:
            return registry
        requested = tuple(requested)
        if source_registry:
            _validated_source_identities(requested)
        elif len(_typed_unique(requested)) != len(requested):
            raise ValueError(name+' must be a distinct subset of its registry')
        if any(not _typed_contains(item,registry) for item in requested):
            raise ValueError(name+' must be a distinct subset of its registry')
        return tuple(item for item in registry
                     if _typed_contains(item,requested))

    kept_sources = ordered_subset(
        sources,decoded['sources'],'sources',source_registry=True)
    kept_contexts = ordered_subset(contexts,decoded['contexts'],'contexts')
    kept_outcomes = ordered_subset(outcomes,decoded['outcomes'],'outcomes')
    retained_records = tuple(
        record for record in decoded['records']
        if _typed_contains(record[0],kept_sources) and
           _typed_contains(record[1],kept_contexts) and
           _typed_contains(record[2],kept_outcomes))
    snapshot = finite_response_router(
        kept_sources,kept_contexts,kept_outcomes,retained_records)
    free_cells = tuple(
        (source,context,outcome)
        for source in decoded['sources']
        for context in decoded['contexts']
        for outcome in decoded['outcomes']
        if not (_typed_contains(source,kept_sources) and
                _typed_contains(context,kept_contexts) and
                _typed_contains(outcome,kept_outcomes)))
    omitted_records = tuple(
        record for record in decoded['records']
        if not _typed_contains(record,retained_records))
    return {'snapshot_integer':snapshot,
            'snapshot':decode_finite_response_router(snapshot),
            'ambient_registries':(decoded['sources'],decoded['contexts'],
                                  decoded['outcomes']),
            'free_cells':free_cells,'free_coefficient_domain':'N_0',
            'actual_omitted_records':omitted_records,
            'actual_extension_integer':packed}


def extend_finite_response_router(packed, new_sources=(), new_contexts=(),
                                  new_outcomes=(), response_records=()):
    """Insert attained data on new coordinates without changing the old face.

    New registry labels must be disjoint from the old registries, and every
    inserted positive cell must contain at least one new coordinate.  Hence
    restricting the result to the old three registries returns ``packed``
    exactly.  A correction to an old coefficient is a different operation and
    is deliberately rejected rather than mislabeled as compatible expansion.
    """
    decoded = decode_finite_response_router(packed)
    additions = tuple(map(tuple,(new_sources,new_contexts,new_outcomes)))
    old = (decoded['sources'],decoded['contexts'],decoded['outcomes'])
    _validated_source_identities(additions[0])
    for index,(name,prior,added) in enumerate(
            zip(('sources','contexts','outcomes'),old,additions)):
        if ((index and len(_typed_unique(added)) != len(added)) or
                any(_typed_contains(item,prior) for item in added)):
            raise ValueError('new '+name+' must be distinct from old labels')
    registries = tuple(prior+added for prior,added in zip(old,additions))
    inserted = []
    for record in response_records:
        record = tuple(record)
        if len(record) != 4:
            raise ValueError('Expected source, context, outcome and multiplicity')
        if not (_typed_contains(record[0],additions[0]) or
                _typed_contains(record[1],additions[1]) or
                _typed_contains(record[2],additions[2])):
            raise ValueError('Inserted cells must refine through a new coordinate')
        inserted.append(record)
    return finite_response_router(
        registries[0],registries[1],registries[2],
        decoded['records']+tuple(inserted))


def finite_question_overlay(sources, questions, responses):
    """Encode a complete pointwise question overlay without fixing identities.

    ``responses`` contains ``(source, question, status, value)`` once for every
    source-question pair.  Status is ``attained``, ``open`` or ``unattained``.
    Open records use ``None``; attained and unattained records retain their
    supplied value or reason.  These are typed outcomes of questions, not
    assertions that a question name is a property or coordinate of the source.
    In particular an open question remains as a job/status record in the scene
    registry but selects no total application-reader table, application-specific
    fiber, equivalence relation or Rainbow distinction face. Candidate readers
    may be retained separately before that selection.
    """
    sources = _validated_source_identities(sources)
    questions = tuple(questions)
    if len(_typed_unique(questions)) != len(questions):
        raise ValueError('Question labels must be distinct typed values')
    expected = tuple((source,question)
                     for source in sources for question in questions)
    records = []
    outcomes = []
    seen = []
    for record in responses:
        record = tuple(record)
        if len(record) != 4:
            raise ValueError('Expected source, question, status and value')
        source,question,status,value = record
        if (not _typed_contains((source,question),expected) or
                _typed_contains((source,question),seen)):
            raise ValueError('Question response is duplicated or outside the overlay')
        if status not in ('attained','open','unattained') or \
           status == 'open' and value is not None or \
           status != 'open' and value is None:
            raise ValueError('Question status/value is invalid')
        outcome = (status,) if status == 'open' else (status,value)
        if not _typed_contains(outcome,outcomes):
            outcomes.append(outcome)
        records.append((source,question,outcome,1))
        seen.append((source,question))
    if not _typed_same_family(seen,expected):
        raise ValueError('Every source-question slot must be explicit')
    return finite_response_router(sources,questions,tuple(outcomes),records)


def evidence_polarity_return(sources, claims, claim_status_records,
                             evidence_records):
    """Specialize the existing overlay through supplied evidence occurrences.

    ``claim_status_records`` has the complete ``finite_question_overlay``
    format. Its status says whether this evidence reading is attained, open
    or unattained; it does not assert claim truth or target definedness. The
    supplied value/reason is retained. An attained slot declares its supplied
    evidence fiber complete, so its empty fiber means neither. An open slot
    can retain partial witnesses but receives no completed polarity pair.

    Every evidence record is ``(witness, source, claim, polarity, payload)``;
    polarity is ``support`` or ``refutation``. Witness labels are typed and
    distinct, and payloads retain their attributed warrant/origin. Separate
    labels keep parallel witnesses; they imply no statistical independence.
    Records join only on the same supplied typed source/claim occurrence.

    On attained slots the reader is ``(s,r)`` with s/r indicating nonempty
    support/refutation witness fibers. The four names label that attained
    joint image, not a Cartesian completion. Their inverse fibers retain
    every source and witness. The net s-r is a further contraction whose
    target-return test reuses Relation's Rainbow. The existing integer
    overlay serializes the complete derived status reading reversibly; it
    does not turn its evidence into truth or into information entropy.
    """
    sources = _validated_source_identities(sources)
    claims = tuple(claims)
    status_records = tuple(tuple(record) for record in claim_status_records)
    status_integer = finite_question_overlay(sources,claims,status_records)
    expected = tuple((source,claim) for source in sources for claim in claims)
    records = tuple(tuple(record) for record in evidence_records)
    labels = []
    for record in records:
        if len(record) != 5:
            raise ValueError('Evidence needs witness, source, claim, polarity and payload')
        witness,source,claim,polarity,payload = record
        if _typed_contains(witness,labels):
            raise ValueError('Evidence witness labels must be typed-distinct')
        if not _typed_contains((source,claim),expected):
            raise ValueError('Evidence lies outside its same-source claim slot')
        if type(polarity) is not str or polarity not in ('support','refutation'):
            raise ValueError('Evidence polarity must be support or refutation')
        labels.append(witness)

    states = {(0,0):'neither',(1,0):'support',
              (0,1):'refutation',(1,1):'both'}
    slot_records = []
    derived_responses = []
    attained_slots = []
    slot_pairs = {}
    slot_nets = {}
    slot_addresses = {}
    for index,(source,claim) in enumerate(expected):
        status,value = next((status,value)
                            for old_source,old_claim,status,value in status_records
                            if _typed_equal((old_source,old_claim),(source,claim)))
        fiber = tuple(record for record in records
                      if _typed_equal((record[1],record[2]),(source,claim)))
        if status == 'unattained' and fiber:
            raise ValueError('An unattained evidence reading cannot have active witnesses')
        support = tuple(record for record in fiber if record[3]=='support')
        refutation = tuple(record for record in fiber if record[3]=='refutation')
        pair = (int(bool(support)),int(bool(refutation))) if status=='attained' else None
        state = states[pair] if pair is not None else None
        slot_records.append((source,claim,status,value,support,refutation,pair,state))
        derived_value = (pair,state,value) if status=='attained' else value
        derived_responses.append((source,claim,status,derived_value))
        if pair is not None:
            slot = ('evidence-claim-occurrence',index)
            attained_slots.append(slot)
            slot_pairs[slot] = pair
            slot_nets[slot] = pair[0]-pair[1]
            slot_addresses[slot] = (source,claim)

    profiles = []
    complete_sources = []
    complete_profiles = {}
    for source in sources:
        profile = tuple((claim,status,value,support,refutation,pair,state)
                        for old_source,claim,status,value,support,refutation,pair,state
                        in slot_records if _typed_equal(source,old_source))
        profiles.append((source,profile))
        if all(status=='attained' for _,status,_,_,_,_,_ in profile):
            complete_sources.append(source)
            complete_profiles[source] = tuple((claim,pair)
                                             for claim,_,_,_,_,pair,_ in profile)
    joint_profile_fibers = _classes(tuple(complete_sources),complete_profiles)
    pair_fibers = _classes(tuple(attained_slots),slot_pairs)
    joint_image = tuple(pair for pair,_ in pair_fibers)
    marginal_support = tuple(_typed_unique(pair[0] for pair in joint_image))
    marginal_refutation = tuple(_typed_unique(pair[1] for pair in joint_image))
    marginal_product = tuple((s,r) for s in marginal_support for r in marginal_refutation)
    net_return = relation_rainbow(
        tuple(attained_slots),{'net':slot_nets},
        targets={'polarity-pair':slot_pairs},active_readers=('net',)) \
        if attained_slots else None
    addressed_pair_fibers = tuple(
        (pair,tuple(slot_addresses[slot] for slot in members))
        for pair,members in pair_fibers)
    return {
        'sources':sources,'claims':claims,
        'evidence_status_integer':status_integer,
        'evidence_status_overlay':decode_finite_response_router(status_integer),
        'polarity_overlay_integer':finite_question_overlay(
            sources,claims,derived_responses),
        'evidence_records':records,'slot_records':tuple(slot_records),
        'evidence_record_integer':pack_typed_record(
            ('evidence-polarity-return-v1',sources,claims,status_records,records)),
        'source_profiles':tuple(profiles),
        'source_graph':tuple((source,profile) for source,profile in profiles),
        'attained_slot_addresses':tuple(slot_addresses.items()),
        'polarity_value_fibers':addressed_pair_fibers,
        'polarity_witness_fibers':tuple(
            ((source,claim),support,refutation)
            for source,claim,_,_,support,refutation,_,_ in slot_records),
        'polarity_witness_multiplicities':tuple(
            ((source,claim),len(support),len(refutation))
            for source,claim,_,_,support,refutation,_,_ in slot_records),
        'attained_joint_image':joint_image,
        'attained_joint_image_cardinality':len(joint_image),
        'marginal_image_product':marginal_product,
        'marginal_product_outside_joint_image':tuple(
            pair for pair in marginal_product if not _typed_contains(pair,joint_image)),
        'complete_profile_fibers':joint_profile_fibers,
        'complete_profile_image_cardinality':len(joint_profile_fibers),
        'nominal_four_state_profile_capacity':4**len(claims),
        'net_projection_return':net_return}


def complement_match_evidence_return(sources, truth_readers, prediction_readers,
                                     counterface_pairs):
    """Return attributed match evidence using explicitly supplied counterfaces.

    Reader tables are total on the same source occurrences. Each counterface
    relation is a typed pair registry with exactly the attained truth values
    as its domain. For one claim, s=[prediction=truth] and
    r=[prediction=counterface(truth)]. BOTH is therefore equivalent to
    prediction=truth=counterface(truth); a truth fixed point alone is
    insufficient unless the prediction matches it. These two predicates are
    linked consequences of this producer, not independently warranted
    evidence. Their exact source values and producer origin remain payloads.
    """
    sources,truth = _validated_readers(sources,truth_readers)
    _,predictions = _validated_readers(sources,prediction_readers)
    claims = tuple(truth)
    if tuple(predictions)!=claims or tuple(counterface_pairs)!=claims:
        raise ValueError('Match readers and counterface relations must share claim order')
    counterfaces = {
        claim:_typed_pair_registry(counterface_pairs[claim],
                                   _typed_unique(truth[claim].values()),
                                   'Counterfaces must cover exactly the attained truth image')
        for claim in claims}
    statuses = []
    witnesses = []
    match_records = []
    for source_index,source in enumerate(sources):
        for claim_index,claim in enumerate(claims):
            target = truth[claim][source]
            predicted = predictions[claim][source]
            counter = _typed_pair_lookup(target,counterfaces[claim])
            support = _typed_equal(predicted,target)
            refutation = _typed_equal(predicted,counter)
            origin = ('complement-match',target,predicted,counter)
            statuses.append((source,claim,'attained',origin))
            for polarity,matched in (('support',support),('refutation',refutation)):
                if matched:
                    witnesses.append((('match-witness',source_index,claim_index,polarity),
                                      source,claim,polarity,origin))
            match_records.append((source,claim,target,predicted,counter,
                                  support,refutation,_typed_equal(target,counter)))
    result = evidence_polarity_return(sources,claims,statuses,witnesses)
    result['producer'] = 'supplied complement-match predicates'
    result['match_records'] = tuple(match_records)
    return result


def response_partition_from_router(packed):
    """Return the sparse witness-bearing response partition polynomial.

    If ``m[x,c,y]`` is the decoded response multiplicity, the returned terms
    represent

    ``Z_tilde(U,Z) = sum_x U_x product_(c,y) Z_(c,y)^m[x,c,y]``.

    The coefficient of the addressed variable ``U_x`` returns the complete
    response profile of ``x``.  Setting every ``U_x=1`` combines only equal
    exponent profiles and therefore returns their exact source multiplicity.
    No numeric evaluation, energy, cancellation or probability law is assumed.
    """
    decoded = decode_finite_response_router(packed)
    variables = tuple((context,outcome) for context in decoded['contexts']
                                        for outcome in decoded['outcomes'])
    variable_indices = {
        _typed_hash_key(variable):j for j,variable in enumerate(variables)}
    terms = []
    by_source = {source:[0]*len(variables) for source in decoded['sources']}
    for source,context,outcome,multiplicity in decoded['records']:
        by_source[source][variable_indices[
            _typed_hash_key((context,outcome))]] = multiplicity
    for source in decoded['sources']:
        terms.append((source,tuple(by_source[source])))
    profile_counts = []
    for source,exponents in terms:
        for j,(old,count,witnesses) in enumerate(profile_counts):
            if exponents == old:
                profile_counts[j] = (old,count+1,witnesses+(source,))
                break
        else:
            profile_counts.append((exponents,1,(source,)))
    return {'integer':packed,'variables':variables,'addressed_terms':tuple(terms),
            'unaddressed_profile_counts':tuple(profile_counts),
            'distinguishing_contexts':decoded['distinguishing_contexts']}


def response_thermal_specialization(packed, energies, inverse_temperatures):
    """Specialize the response polynomial only through supplied thermal data.

    ``energies[(context,outcome)]`` and ``inverse_temperatures[context]`` may be
    exact integers or rationals.  The returned action of source ``x`` is

    ``sum_(c,y) m[x,c,y] beta[c] E[c,y]``.

    Substitution ``Z_(c,y)=exp(-beta[c] E[c,y])`` then gives the ordinary
    finite partition sum.  Its grouped levels show exactly which addressed
    profiles that scalar thermal evaluation merges.  Missing assignments are
    rejected: a text relation, for example, does not become thermal merely by
    having an integer serialization. Energies and inverse temperatures accept
    mappings or typed pair registries; the latter preserve distinct keys such
    as ``False`` and ``0`` that a raw Python dictionary would merge.
    """
    polynomial = response_partition_from_router(packed)
    variables = polynomial['variables']
    contexts = _typed_unique(context for context,_ in variables)
    assignment_message = (
        'Thermal specialization must cover every response variable')
    energy_records = tuple(
        (key,Fraction(value)) for key,value in
        (energies.items() if hasattr(energies,'items') else energies))
    inverse_temperature_records = tuple(
        (key,Fraction(value)) for key,value in
        (inverse_temperatures.items()
         if hasattr(inverse_temperatures,'items') else inverse_temperatures))
    energies = _typed_pair_registry(
        energy_records,variables,assignment_message)
    inverse_temperatures = _typed_pair_registry(
        inverse_temperature_records,contexts,assignment_message)
    actions = []
    for source,exponents in polynomial['addressed_terms']:
        action = sum((multiplicity*
                      _typed_pair_lookup(context,inverse_temperatures)*
                      _typed_pair_lookup((context,outcome),energies)
                      for multiplicity,(context,outcome)
                      in zip(exponents,variables)),Fraction(0))
        actions.append((source,action))
    levels = []
    for source,action in actions:
        for j,(old,multiplicity,witnesses) in enumerate(levels):
            if action == old:
                levels[j] = (old,multiplicity+1,witnesses+(source,))
                break
        else:
            levels.append((action,1,(source,)))
    levels.sort(key=lambda item:item[0])
    return {'energy_assignments':energies,
            'inverse_temperature_assignments':inverse_temperatures,
            'actions':tuple(actions),'levels':tuple(levels),
            'formal_sum':tuple((action,multiplicity)
                               for action,multiplicity,_ in levels),
            'polynomial':polynomial}


def thermal_polynomial_from_router(packed, energy_context):
    """Return an exact finite density-of-states polynomial when one is supplied.

    The named context must give every addressed source exactly one integer
    energy outcome with response multiplicity one. Degeneracy is the number of
    distinct addressed sources at an energy level. The result is
    ``(E_min, coefficients)`` for
    ``sum_j coefficients[j] z^j``.  A physical Gibbs evaluation additionally
    supplies its energy scale, temperature and reference measure.  A relation
    without this energy context has no thermal reading merely because it can be
    packed into an integer.
    """
    decoded = decode_finite_response_router(packed)
    if not _typed_contains(energy_context,decoded['contexts']):
        raise ValueError('The decoded relation supplies no such energy context')
    energies = []
    for source,profile in decoded['profiles']:
        family = _typed_pair_lookup(energy_context,profile)
        if (len(family) != 1 or type(family[0][0]) is not int
                or family[0][1] != 1):
            raise ValueError(
                'Each addressed source needs one unit-multiplicity integer energy')
        energy,multiplicity = family[0]
        energies.append((source,energy,multiplicity))
    if not energies:
        return {'minimum':None,'coefficients':(), 'terms':()}
    minimum = min(energy for _,energy,_ in energies)
    degree = max(energy for _,energy,_ in energies)-minimum
    coefficients = [0]*(degree+1)
    for _,energy,multiplicity in energies:
        coefficients[energy-minimum] += multiplicity
    return {'minimum':minimum,'coefficients':tuple(coefficients),
            'terms':tuple(energies)}


def _validated_readers(sources, readers):
    """Return one finite source domain and total readers on exactly that domain."""
    sources = _validated_source_identities(sources)
    reader_names = _validated_source_identities(tuple(readers))
    message = 'Every reader must retain exactly the declared source domain'
    normalized = {}
    for name in reader_names:
        table = readers[name]
        normalized[name] = _validated_source_mapping(
            sources,table,message)
    return sources,normalized


def _require_reflexive_typed_value(value):
    """Reject values that cannot participate in an equality partition."""
    if isinstance(value,(tuple,list)):
        for item in value:
            _require_reflexive_typed_value(item)
        return
    if isinstance(value,dict):
        for key,item in value.items():
            _require_reflexive_typed_value(key)
            _require_reflexive_typed_value(item)
        return
    if isinstance(value,(set,frozenset)):
        for item in value:
            _require_reflexive_typed_value(item)
        return
    reflexive = value==value
    if type(reflexive) is not bool:
        raise ValueError(
            'Attained values need scalar typed equality; canonicalize the reader value')
    if not reflexive:
        raise ValueError(
            'Attained values need reflexive scalar typed equality; canonicalize the reader value')


def _typed_equal(left, right):
    """Equality of attained values with their Python type retained.

    Relation readers may use Boolean, integer, rational, floating, textual or
    composite values.  Python's ordinary equality identifies, for example,
    ``False`` with ``0`` and ``Fraction(1,1)`` with ``1``.  Those are different
    typed reader values here.  Composite records recurse so the distinction is
    retained at every coordinate.  A scalar whose equality does not return one
    Boolean (for example an uncanonicalized vector array), or whose equality
    is non-reflexive (for example floating NaN), must be converted by its
    native reader before entering this finite relation.
    """
    _require_reflexive_typed_value(left)
    _require_reflexive_typed_value(right)

    def equal_validated(a, b):
        if type(a) is not type(b):
            return False
        if isinstance(a,(tuple,list)):
            return len(a)==len(b) and all(
                equal_validated(x,y) for x,y in zip(a,b))
        if isinstance(a,dict):
            if len(a)!=len(b):
                return False
            unmatched = list(b.items())
            for left_key,left_value in a.items():
                for j,(right_key,right_value) in enumerate(unmatched):
                    if (equal_validated(left_key,right_key) and
                            equal_validated(left_value,right_value)):
                        unmatched.pop(j)
                        break
                else:
                    return False
            return True
        if isinstance(a,(set,frozenset)):
            if len(a)!=len(b):
                return False
            unmatched = list(b)
            for left_value in a:
                for j,right_value in enumerate(unmatched):
                    if equal_validated(left_value,right_value):
                        unmatched.pop(j)
                        break
                else:
                    return False
            return True
        answer = a==b
        if type(answer) is not bool:
            raise ValueError(
                'Attained values need scalar typed equality; canonicalize the reader value')
        return answer

    return equal_validated(left,right)


def _typed_contains(value, values):
    """Whether one typed value occurs in a finite iterable."""
    return any(_typed_equal(value,old) for old in values)


def _typed_hash_key(value):
    """Hashable key agreeing with :func:`_typed_equal` when available."""
    if isinstance(value,(tuple,list)):
        return (type(value),tuple(_typed_hash_key(item) for item in value))
    if isinstance(value,dict):
        return (type(value),frozenset(
            (_typed_hash_key(key),_typed_hash_key(item))
            for key,item in value.items()))
    if isinstance(value,(set,frozenset)):
        return (type(value),frozenset(_typed_hash_key(item) for item in value))
    _require_reflexive_typed_value(value)
    hash(value)
    return (type(value),value)


def _typed_unique(values):
    """First-occurrence representatives under :func:`_typed_equal`."""
    answer = []
    keys = set()
    for value in values:
        try:
            key = _typed_hash_key(value)
        except TypeError:
            if not _typed_contains(value,answer):
                answer.append(value)
            continue
        if key not in keys:
            keys.add(key)
            answer.append(value)
    return tuple(answer)


def _typed_same_family(left, right):
    """Equality of two finite duplicate-free typed images, ignoring order."""
    left,right = tuple(left),tuple(right)
    if len(left)!=len(right):
        return False
    try:
        left_keys = tuple(_typed_hash_key(value) for value in left)
        right_keys = tuple(_typed_hash_key(value) for value in right)
    except TypeError:
        return (all(_typed_contains(value,right) for value in left) and
                all(_typed_contains(value,left) for value in right))
    counts = {}
    for key in left_keys:
        counts[key] = counts.get(key,0)+1
    for key in right_keys:
        if key not in counts:
            return False
        counts[key] -= 1
        if not counts[key]:
            del counts[key]
    return not counts


def _typed_pair_lookup(key, pairs):
    """Read one pair registry without Python-key coercion."""
    matches = tuple(value for old,value in pairs if _typed_equal(key,old))
    if len(matches) != 1:
        raise ValueError('Key must occur exactly once in its typed pair registry')
    return matches[0]


def _typed_pair_registry(pairs, expected_keys, message):
    """Return a total typed-key relation without materializing a raw mapping.

    Attained reader values may be typed-distinct while colliding as Python
    mapping keys, as ``False`` and ``0`` do.  Value-indexed actions and
    transports therefore remain ordered pair registries and use
    :func:`_typed_pair_lookup`.  Ordinary mappings remain accepted when their
    keys are already losslessly representable.
    """
    pairs = tuple(pairs.items()) if hasattr(pairs,'items') else tuple(pairs)
    pairs = tuple(tuple(record) for record in pairs)
    if any(len(record) != 2 for record in pairs):
        raise ValueError(message)
    expected_keys = tuple(expected_keys)
    if not _typed_same_family(
            (key for key,_ in pairs),expected_keys):
        raise ValueError(message)
    return pairs


def _validated_source_identities(sources):
    """Return source IDs admitted as lossless Python mapping keys.

    Reader *values* use :func:`_typed_equal`, so ``False`` and ``0`` stay
    distinct there.  Source IDs index Python mappings throughout this module.
    They must therefore be hashable, unique under typed equality, and free of
    Python-key collisions.  In particular a registry containing both
    ``False`` and ``0`` is rejected before either occurrence can be merged.
    """
    sources = tuple(sources)
    try:
        typed_keys = tuple(_typed_hash_key(source) for source in sources)
    except TypeError as error:
        raise ValueError(
            'Source occurrence identities must be hashable Python mapping keys') \
            from error
    except ValueError as error:
        raise ValueError(
            'Source occurrence identities require reflexive scalar typed equality') \
            from error
    if len(set(typed_keys)) != len(sources):
        raise ValueError('Source occurrence identities must be distinct')
    try:
        host_count = len(set(sources))
    except TypeError as error:
        raise ValueError(
            'Source occurrence identities must be hashable Python mapping keys') \
            from error
    if host_count != len(sources):
        raise ValueError(
            'Typed-distinct source identities must not collide as Python mapping keys')
    return sources


def _validated_source_mapping(sources, table, message):
    """Materialize one total source-keyed map only after source-key checks."""
    sources = tuple(sources)
    records = _typed_pair_registry(table,sources,message)
    _validated_source_identities(source for source,_ in records)
    return dict(records)


def _classes(sources, table):
    """Ordered equality fibers without imposing an order on reader values."""
    classes = []
    keyed = {}
    for source in sources:
        value = table[source]
        try:
            key = _typed_hash_key(value)
        except TypeError:
            key = None
        if key is not None and key in keyed:
            classes[keyed[key]][1].append(source)
            continue
        if key is None:
            for old,members in classes:
                if _typed_equal(value,old):
                    members.append(source)
                    break
            else:
                classes.append([value,[source]])
            continue
        keyed[key] = len(classes)
        classes.append([value,[source]])
    return tuple((value,tuple(members)) for value,members in classes)


def finite_interaction_return(sources, readers, target):
    """Discern proper-subfamily additivity on the actual occurrence scene.

    Each row of M indicates a fiber obtained by omitting one reading. All
    sums of proper-subfamily functions are exactly the row space of M.
    A signed occurrence record c with M c = 0 but target*c != 0 certifies
    nonmembership. If there is no such record, the exact dual coefficients
    reconstruct the target as a sum of functions on those fibers.
    Distinguish this from a target that the *whole* reading tuple cannot
    determine; neither implies that any absent joint tuple is attained.
    """
    sources,readers = _validated_readers(sources,readers)
    if not readers:
        raise ValueError('At least one addressed reader is required')
    target = _validated_source_mapping(
        sources,target,'Target must retain the entire source domain')
    if any(type(target[x]) not in (int,Fraction) for x in sources):
        raise ValueError('Require exact rational target values')
    names = tuple(readers)
    def reading_classes(active):
        return _classes(sources,{
            x:tuple(readers[name][x] for name in active) for x in sources})
    joint_conflicts = []
    for _,members in reading_classes(names):
        first = members[0]
        for x in members:
            if target[x] != target[first]:
                joint_conflicts.append((first,x))
                break
    fibers = tuple(
        (omitted,value,members)
        for omitted in names
        for value,members in reading_classes(tuple(name for name in names if name != omitted)))
    member_sets = [set(members) for _,_,members in fibers]
    matrix = [tuple(int(source in members) for source in sources)
              for members in member_sets]
    certificate = linear_target_return(matrix,[0]*len(matrix),
                                       tuple(target[x] for x in sources))
    decomposes = certificate['status'] == 'forced'
    return {
        'sources':sources, 'marginal_fibers':fibers,
        'joint_determines_target':not joint_conflicts,
        'unresolved_joint_witnesses':tuple(joint_conflicts),
        'status':('proper-subfamily-sum' if decomposes else
                  'unresolved-joint-target' if joint_conflicts else
                  'joint-interaction'),
        'contrast_dimension':len(sources)-certificate['rank'],
        'coefficients':tuple(zip(fibers,certificate['dual'])) if decomposes else (),
        'signed_occurrence_witness':(
            () if decomposes else tuple((source,weight) for source,weight in
            zip(sources,certificate['rival']) if weight)),
        'interaction_value':Fraction(0) if decomposes else certificate['target_change']}


def _contracted_witnesses(records, pair_at):
    """Contract displayed pairs while retaining every source record in each fiber."""
    fibers = []
    keyed = {}
    for record in records:
        pair = pair_at(record)
        try:
            key = _typed_hash_key(pair)
        except TypeError:
            key = None
        if key is not None and key in keyed:
            fibers[keyed[key]][1].append(record)
            continue
        if key is None:
            for old,witnesses in fibers:
                if _typed_equal(pair,old):
                    witnesses.append(record)
                    break
            else:
                fibers.append([pair,[record]])
            continue
        keyed[key] = len(fibers)
        fibers.append([pair,[record]])
    return tuple((pair,tuple(witnesses)) for pair,witnesses in fibers)


def description_graph(sources, readers):
    """The witness-bearing graph of all supplied co-readings.

    A row is ``(source occurrence, ((reader, value), ...))``.  Projecting the
    row values can merge occurrences, but ``source_return`` reconstructs the
    declared occurrence domain exactly. Reader order is the supplied mapping
    order. Equal labels or values remain values on their named reader fibers;
    an explicit witness relation supplies every cross-source join.
    """
    sources,readers = _validated_readers(sources,readers)
    names = tuple(readers)
    graph = tuple((source,tuple((name,readers[name][source]) for name in names))
                  for source in sources)
    return {'sources':sources,'reader_names':names,'graph':graph,
            'source_return':tuple(source for source,_ in graph),
            'reader_returns':tuple((name,tuple((source,readers[name][source])
                                                for source in sources))
                                   for name in names)}


def description_closure(sources, readers):
    """Return one source-bearing reading graph and its contractions.

    For the supplied common source carrier ``K`` and co-reader ``O``, the
    description relation is ``Gamma_O={(x,O(x)):x in K}``.  Its section
    ``x -> (x,O(x))`` and source projection ``(x,O(x)) -> x`` are inverse on
    ``K`` and ``Gamma_O``.  Forgetting the source coordinate is a different
    contraction; ``reading_inverse_fibers`` retains every source occurrence
    merged by that contraction.

    This closes the *reading record*, not a scene's joint incidence.  A
    ten-reader graph and a GM balanced-response graph are separate
    source-specific instances.  This function supplies neither typed nulls
    nor an action or a map between their source carriers.
    """
    description = description_graph(sources,readers)
    sources = description['sources']
    rows = description['graph']
    values = {
        source:tuple(value for _,value in row[1])
        for source,row in zip(sources,rows)}
    section = tuple((source,row) for source,row in zip(sources,rows))
    projection = tuple((row,source) for source,row in zip(sources,rows))
    reading_projection = tuple((row,values[source])
                               for source,row in zip(sources,rows))
    return {
        'kind':'description-closure',
        'carrier':sources,
        'reader_names':description['reader_names'],
        'description':description,
        'description_rows':rows,
        'description_section':section,
        'source_projection':projection,
        'source_roundtrip':tuple((source,source) for source in sources),
        'description_roundtrip':tuple((row,row) for row in rows),
        'reading_projection':reading_projection,
        'reading_inverse_fibers':_classes(sources,values)}


def finite_joint_incidence_object(scene, role_specifications,
                                  configuration_occurrences):
    """Materialize a *supplied* finite joint scene before reading or tracing it.

    Each role supplies ``address``, ``carrier``, ``incidences`` of
    ``(source,value)``, and typed ``nulls`` of ``(kind,context)`` with kind
    ``NA``, ``undef`` or ``open``.  Each configuration is an addressed
    ``(occurrence,slots)`` record with one slot per role: either
    ``('attained',source,value)`` or ``('null',kind,context)``.  The supplied
    configurations decide compatibility; no Cartesian product of marginal
    roles is silently admitted.  Distinct occurrence IDs retain multiplicity
    when whole configurations have equal slots.

    The status slots address applicability (NA), law-definedness (undef) and
    evidence extent (open). Incidence determines empty fibers and attained
    zero values; action/transition records determine zero action, nilpotence
    and terminality. This function returns finite role fibers, scoped NOT,
    ordered N'T, admitted alternatives and their extents. Branch and trace
    extents have unsupplied status in this object-only record.
    """
    specifications = tuple(role_specifications)
    addresses = tuple(spec['address'] for spec in specifications)
    if not addresses or len(_typed_unique(addresses)) != len(addresses):
        raise ValueError('Role addresses must be nonempty and distinct')
    roles = []
    for spec in specifications:
        carrier = _validated_source_identities(spec['carrier'])
        incidences = tuple(tuple(pair) for pair in spec['incidences'])
        if (any(len(pair) != 2 or not _typed_contains(pair[0],carrier)
                for pair in incidences) or
                len(_typed_unique(incidences)) != len(incidences)):
            raise ValueError('Role incidences need distinct pairs on their carrier')
        nulls = tuple(tuple(record) for record in spec.get('nulls',()))
        if (any(len(record) != 2 or record[0] not in ('NA','undef','open')
                for record in nulls) or
                len(_typed_unique(nulls)) != len(nulls)):
            raise ValueError('Null records need distinct typed statuses')
        observed = _typed_unique(value for _,value in incidences)
        codomain = tuple(spec.get('codomain',observed))
        if (len(_typed_unique(codomain)) != len(codomain) or
                any(not _typed_contains(value,codomain)
                    for value in observed)):
            raise ValueError('Declared codomain must contain attained values')
        roles.append({'address':spec['address'], 'carrier':carrier,
                      'incidences':incidences, 'nulls':nulls,
                      'codomain':codomain})
    raw_configurations = tuple(configuration_occurrences)
    if any(len(record) != 2 for record in raw_configurations):
        raise ValueError('Configurations need occurrence and role slots')
    supplied = tuple((record[0],tuple(tuple(slot) for slot in record[1]))
                     for record in raw_configurations)
    _validated_source_identities(identity for identity,_ in supplied)
    for identity,slots in supplied:
        if len(slots) != len(roles):
            raise ValueError('Every configuration needs every role slot')
        for role,slot in zip(roles,slots):
            if len(slot) == 3 and slot[0] == 'attained':
                if not _typed_contains((slot[1],slot[2]),role['incidences']):
                    raise ValueError('Attained slot is absent from role incidence')
            elif len(slot) == 3 and slot[0] == 'null':
                if not _typed_contains((slot[1],slot[2]),role['nulls']):
                    raise ValueError('Null slot is absent from typed null structure')
            else:
                raise ValueError('Configuration slot needs attained or typed null')
    role_returns = []
    for index,role in enumerate(roles):
        values = role['codomain']
        value_returns = []
        for value in values:
            fiber = _typed_unique(source for source,shown in role['incidences']
                                  if _typed_equal(shown,value))
            not_fiber = tuple(source for source in role['carrier']
                              if not _typed_contains(source,fiber))
            nt = tuple((left,right) for left in fiber for right in fiber
                       if not _typed_equal(left,right))
            admitted = tuple(identity for identity,slots in supplied
                             if len(slots[index]) == 3
                             and slots[index][0] == 'attained'
                             and _typed_equal(slots[index][2],value))
            value_returns.append({
                'value':value, 'fiber':fiber, 'typed_NOT':not_fiber,
                'N_T_ordered_pairs':nt,
                'admitted_configuration_occurrences':admitted,
                'extent_profile':(
                    ('carrier','finite',len(role['carrier'])),
                    ('fiber','finite',len(fiber)),
                    ('NOT','finite',len(not_fiber)),
                    ('OR','finite',len(admitted)),
                    ('branch','unsupplied'),('trace','unsupplied'))})
        unadmitted = tuple(pair for pair in role['incidences']
                           if not any(len(slots[index]) == 3
                                      and slots[index][0] == 'attained'
                                      and _typed_equal(pair,
                                                       slots[index][1:])
                                      for _,slots in supplied))
        role_returns.append({**role, 'value_returns':tuple(value_returns),
                             'locally_attained_jointly_unadmitted':unadmitted})
    return {
        'kind':'finite-joint-incidence-object', 'scene':scene,
        'role_addresses':addresses,
        'role_returns':tuple(role_returns),
        'configuration_occurrences':supplied,
        'joint_relation':_typed_unique(slots for _,slots in supplied),
        'configuration_multiplicity':tuple(
            (slots,tuple(identity for identity,other in supplied
                         if _typed_equal(other,slots)))
            for slots in _typed_unique(slots for _,slots in supplied))}


def finite_joint_alternatives(obj, conditions):
    """Return complete admitted configurations matching supplied role values."""
    if obj.get('kind') != 'finite-joint-incidence-object':
        raise ValueError('A finite joint-incidence object is required')
    conditions = tuple(tuple(condition) for condition in conditions)
    if any(len(condition) != 2 for condition in conditions):
        raise ValueError('Conditions need role address and attained value')
    indexed = []
    for address,value in conditions:
        matches = tuple(i for i,old in enumerate(obj['role_addresses'])
                        if _typed_equal(old,address))
        if len(matches) != 1:
            raise ValueError('Condition role is outside the declared scene')
        indexed.append((matches[0],value))
    return tuple((identity,slots)
                 for identity,slots in obj['configuration_occurrences']
                 if all(slots[i][0] == 'attained'
                        and _typed_equal(slots[i][2],value)
                        for i,value in indexed))


def finite_joint_transition(source_obj, target_obj, arrow_occurrences,
                            role_transports):
    """Read one supplied finite arrow relation between two joint objects.

    Each arrow is ``(arrow_id,source_configuration_id,target_configuration_id)``.
    Parallel arrow IDs remain distinct.  Each explicit
    ``(source_role,target_role,transport_witness)`` admits one role
    comparison; equal labels alone supply no transport.  Terminality is
    relative to this declared complete arrow carrier.  Per-role Loss/Gain compares *pairs of
    arrow witnesses* that attain that role at both ends; null-bearing arrows
    remain separately addressed.  This does not generate either endpoint
    object, a trace of two or more steps, or a physical decay rate.
    """
    if (source_obj.get('kind') != 'finite-joint-incidence-object' or
            target_obj.get('kind') != 'finite-joint-incidence-object'):
        raise ValueError('Both endpoints need supplied finite joint objects')
    raw = tuple(arrow_occurrences)
    if any(len(record) != 3 for record in raw):
        raise ValueError('Arrows need identity, source and target occurrence')
    _validated_source_identities(record[0] for record in raw)
    source_records = source_obj['configuration_occurrences']
    target_records = target_obj['configuration_occurrences']
    arrows = []
    for identity,source_id,target_id in raw:
        source_slots = _typed_pair_lookup(source_id,source_records)
        target_slots = _typed_pair_lookup(target_id,target_records)
        arrows.append((identity,source_id,target_id,source_slots,target_slots))
    source_branch = tuple(
        (source_id,tuple(identity for identity,old,_,_,_ in arrows
                         if _typed_equal(old,source_id)))
        for source_id,_ in source_records)
    transports = tuple(tuple(record) for record in role_transports)
    if (any(len(record) != 3 or record[2] is None for record in transports)
            or len(_typed_unique(transports)) != len(transports)):
        raise ValueError('Role transports need distinct witnessed triples')
    role_changes = []
    for source_address,target_address,witness in transports:
        source_indices = tuple(
            i for i,address in enumerate(source_obj['role_addresses'])
            if _typed_equal(address,source_address))
        target_indices = tuple(
            i for i,address in enumerate(target_obj['role_addresses'])
            if _typed_equal(address,target_address))
        if len(source_indices) != 1 or len(target_indices) != 1:
            raise ValueError('Transport role must belong to its endpoint scene')
        source_index,target_index = source_indices[0],target_indices[0]
        attained = tuple(record for record in arrows
                         if record[3][source_index][0] == 'attained'
                         and record[4][target_index][0] == 'attained')
        unavailable = tuple(record[0] for record in arrows
                            if not any(_typed_equal(record[0],present[0])
                                       for present in attained))
        losses = []
        gains = []
        for left in attained:
            for right in attained:
                source_equal = _typed_equal(
                    left[3][source_index][2],right[3][source_index][2])
                target_equal = _typed_equal(
                    left[4][target_index][2],right[4][target_index][2])
                if not source_equal and target_equal:
                    losses.append((left[0],right[0]))
                if source_equal and not target_equal:
                    gains.append((left[0],right[0]))
        role_changes.append({
            'source_role_address':source_address,
            'target_role_address':target_address,
            'transport_witness':witness,
            'attained_arrow_occurrences':tuple(record[0] for record in attained),
            'null_or_unavailable_arrows':unavailable,
            'Loss_ordered_arrow_pairs':tuple(losses),
            'Gain_ordered_arrow_pairs':tuple(gains)})
    return {
        'kind':'finite-joint-transition',
        'source_scene':source_obj['scene'],
        'target_scene':target_obj['scene'],
        'arrow_occurrences':tuple(arrows),
        'endpoint_pairs':_typed_unique((source_id,target_id)
                                       for _,source_id,target_id,_,_ in arrows),
        'source_branch_occurrences':source_branch,
        'terminal_source_occurrences':tuple(source_id for source_id,branch
                                            in source_branch if not branch),
        'role_distinction_changes':tuple(role_changes),
        'role_transports':transports,
        'unmatched_source_roles':tuple(
            address for address in source_obj['role_addresses']
            if not any(_typed_equal(address,old)
                       for old,_,_ in transports)),
        'unmatched_target_roles':tuple(
            address for address in target_obj['role_addresses']
            if not any(_typed_equal(address,old)
                       for _,old,_ in transports)),
        'trace_extent':('unsupplied',)}


def structured_compatibility_response(sources, joint_reading, required_reading,
                                      perturbation_occurrences=(),
                                      observation_readers=None):
    """Retain an attained target fiber or its complete supplied response profile.

    ``joint_reading`` is the actual map ``Phi`` on the admitted finite source
    carrier.  Each perturbation occurrence is an addressed
    ``(arrow_id, source, target)`` record on that same carrier.  Every supplied
    observation reader is evaluated at both endpoints of every arrow.  The
    resulting records preserve how each attained ``Phi`` value stands beside
    the required value and how that pairing changes under every admitted
    perturbation and observation.

    No subtraction, distance, nearest point, scalar residual, center, curve,
    direction of motion or time law is introduced.  A later smooth, metric,
    ordered or dynamical reader may derive its own gradient, Hessian, radius,
    ranking or flow from these records and must retain the inverse source and
    arrow fibers of that contraction.
    """
    sources = _validated_source_identities(sources)
    phi = _validated_source_mapping(
        sources,joint_reading,
        'The joint reading must retain exactly the admitted source carrier')
    _require_reflexive_typed_value(required_reading)
    _, readers = _validated_readers(
        sources,{} if observation_readers is None else observation_readers)
    reader_names = tuple(readers)

    raw_arrows = tuple(tuple(record) for record in perturbation_occurrences)
    if any(len(record) != 3 for record in raw_arrows):
        raise ValueError(
            'Perturbations need identity, source and target occurrences')
    _validated_source_identities(identity for identity,_,_ in raw_arrows)
    if any(not _typed_contains(source,sources) or
           not _typed_contains(target,sources)
           for _,source,target in raw_arrows):
        raise ValueError('Perturbation endpoints must belong to the carrier')

    target_fiber = tuple(
        source for source in sources
        if _typed_equal(phi[source],required_reading))
    typed_not = tuple(
        source for source in sources
        if not _typed_contains(source,target_fiber))
    static_records = tuple(
        (source,phi[source],required_reading,
         tuple((name,readers[name][source]) for name in reader_names))
        for source in sources)
    response_records = tuple(
        (identity,source,target,phi[source],phi[target],required_reading,
         tuple((name,readers[name][source],readers[name][target])
               for name in reader_names))
        for identity,source,target in raw_arrows)
    by_source = tuple(
        (source,tuple(record for record in response_records
                      if _typed_equal(record[1],source)))
        for source in sources)
    endpoint_pairs = _typed_unique(
        (source,target) for _,source,target in raw_arrows)
    endpoint_multiplicity = tuple(
        (pair,tuple(identity for identity,source,target in raw_arrows
                    if _typed_equal((source,target),pair)))
        for pair in endpoint_pairs)
    reached_reading_fibers = _classes(
        tuple(identity for identity,_,_ in raw_arrows),
        {identity:phi[target] for identity,_,target in raw_arrows}) \
        if raw_arrows else ()
    return {
        'kind':'structured-compatibility-response',
        'status':'attained' if target_fiber else 'unattained',
        'carrier':sources,
        'joint_reading':tuple((source,phi[source]) for source in sources),
        'required_reading':required_reading,
        'target_fiber':target_fiber,
        'typed_NOT':typed_not,
        'observation_reader_names':reader_names,
        'observation_reader_tables':tuple(
            (name,tuple((source,readers[name][source]) for source in sources))
            for name in reader_names),
        'static_incompatibility_records':static_records,
        'perturbation_occurrences':raw_arrows,
        'response_records':response_records,
        'response_records_by_source':by_source,
        'terminal_source_occurrences':tuple(
            source for source,records in by_source if not records),
        'endpoint_pairs':endpoint_pairs,
        'endpoint_multiplicity':endpoint_multiplicity,
        'reached_reading_inverse_fibers':reached_reading_fibers,
        'derived_geometry':('unsupplied',),
        'derived_dynamics':('unsupplied',)}


def ratio_radix_equipoise(numerator, denominator, radix=10, steps=1):
    """Retain one rational class and one radix reading in one incidence.

    ``(numerator, denominator)`` is the supplied occurrence.  Its Rational
    and Radix projections are read from that occurrence together; neither is
    passed through the other.  The radix record retains the exact remainder,
    so both projections have the same attained source fibers.  Their order in
    ``projection_serializations`` is therefore only a storage order.  The
    order-free ``joint_reading`` is their local common-source incidence.  It
    is one optional subsystem inside a scene's AND incidence; it is not the
    scene's whole AND reading.
    """
    if (type(numerator) is not int or type(denominator) is not int or
            type(radix) is not int or type(steps) is not int or
            denominator < 1 or radix < 2 or steps < 0):
        raise ValueError(
            'Ratio-radix Equipoise requires integers, denominator >= 1, '
            'radix >= 2 and steps >= 0')
    rational_value = Fraction(numerator,denominator)
    carry = rational_carry_refinement(
        rational_value.numerator,rational_value.denominator,radix,steps)
    rational_projection = (
        'rational-class',rational_value.numerator,rational_value.denominator)
    radix_projection = (
        'radix-carry-state',('radix',radix),
        rational_projection,
        ('prefixes',carry['prefixes']),('digits',carry['digits']),
        ('remainder',carry['remainders'][-1]))
    projections = frozenset((
        ('Rational',rational_projection),
        ('Radix',radix_projection)))
    return {
        'kind':'ratio-radix-equipoise',
        'source_occurrence':('ratio-source',numerator,denominator),
        'rational_value':rational_value,
        'rational_projection':rational_projection,
        'radix_projection':radix_projection,
        'joint_reading':('ratio-radix-equipoise',projections),
        'projection_serializations':(
            (('Rational',rational_projection),('Radix',radix_projection)),
            (('Radix',radix_projection),('Rational',rational_projection))),
        'projection_order_is_serialization_only':True,
        'exact_return':(
            rational_value,
            Fraction(carry['prefixes'][-1],radix**steps)+
            Fraction(carry['remainders'][-1],
                     radix**steps*rational_value.denominator)),
        'radix_record':carry}


def marked_occurrence_coordinate_family(word, marker, radix=None,
                                        radix_steps=1):
    """Return the existing coordinate family of one uniquely marked scene.

    The source is the ordered word and its occurrence incidence.  The situated
    eight-mode reading selected here retains support count, one-based place,
    marker name, zero-based place, reduced endpoint position, signed centered
    place and unreduced endpoint position.  A declared ``radix`` adds its
    exact reading of the same endpoint occurrence; without one, Decimal is a
    typed nonapplication and the other readings are unchanged.  No reading
    must be computed in order to supply another.  When present, the Rational
    and radix projections and the order-free local incidence joining them are
    retained in ``ratio_radix_equipoise_records``.  The
    returned comparison families retain the other exact readers available
    from the same support, order and endpoint counts, including an explicitly
    requested radix refinement.  On a
    fixed extent the six positional views are bijective presentations of one
    source refinement. Across varying extents the selected full Ordinal record
    retains extent and position, as does the unreduced Fractional pair. The
    position-only Ordinal core has Natural's fibers; Integral retains a
    different partition; the Rational and Decimal projections and their local
    co-incidence have the same source fibers without identifying their
    codomains or replacing the whole-scene AND incidence.
    Each
    displayed number remains in its typed reader graph with that graph's exact
    source fibers; fiber agreement supplies its attained-image transport.
    """
    word = tuple(word)
    if len(word) < 2:
        raise ValueError('An ordered scene with two or more positions is required')
    support = tuple(
        i for i,value in enumerate(word) if _typed_equal(value,marker))
    if len(support) != 1:
        raise ValueError('Exactly one marked occurrence is required')
    position = support[0]
    length = len(word)
    left_count = position
    right_count = length-position-1
    span = length-1
    incidence = tuple((i,int(_typed_equal(value,marker)))
                      for i,value in enumerate(word))

    natural = (
        ('support-count',1),
        ('zero-based-position',position),
        ('one-based-position',position+1),
        ('contact-count',span),
        ('scene-length',length))
    rational = [
        ('support-share',Fraction(1,length)),
        ('ordinal-share',Fraction(position+1,length)),
        ('endpoint-position',Fraction(position,span)),
        ('centered-share',Fraction(left_count-right_count,span))]
    fractional = [
        ('support-share',(1,length)),
        ('ordinal-share',(position+1,length)),
        ('endpoint-position',(position,span)),
        ('centered-share',(left_count-right_count,span))]
    if right_count:
        rational.append(('left-right-ratio',Fraction(left_count,right_count)))
        fractional.append(('left-right-ratio',(left_count,right_count)))
    integral = (
        ('incidence-sum',1),
        ('zero-based-position',position),
        ('centered-position',2*position-span))
    if radix is not None and (type(radix) is not int or radix < 2):
        raise ValueError('Declared positional radix must be an integer >= 2')
    if type(radix_steps) is not int or radix_steps < 0:
        raise ValueError('Radix steps must be a nonnegative integer')
    ratio_radix_records = (() if radix is None else tuple(
        (rational_name,ratio_radix_equipoise(
            source_pair[0],source_pair[1],radix,radix_steps))
        for (rational_name,_),(fractional_name,source_pair)
        in zip(rational,fractional)
        if rational_name == fractional_name))
    ratio_radix_by_name = dict(ratio_radix_records)
    decimal = (tuple(
        (name,record['radix_projection'])
        for name,record in ratio_radix_records) if radix is not None else
        tuple((name,('not-applicable','radix-not-declared'))
              for name,_ in rational))
    ratio_radix_joint = (() if radix is None else tuple(
        (name,record['joint_reading'])
        for name,record in ratio_radix_records))
    selected_rational = Fraction(left_count,span)
    selected_decimal = (('not-applicable','radix-not-declared')
                        if radix is None else
                        ratio_radix_by_name[
                            'endpoint-position']['radix_projection'])
    situated_mode_readings = (
        ('Cardinal',('support-count',1)),
        ('Ordinal',('one-based-position',position+1,'of',length)),
        ('Nominal',('value-class',marker)),
        ('Natural',('zero-based-position',position)),
        ('Rational',('endpoint-position',selected_rational)),
        ('Integral',('left-minus-right',left_count-right_count)),
        ('Fractional',('endpoint-position',(left_count,span))),
        # ``Decimal`` is the table's alias when radix 10 is declared.  AND is
        # the full scene incidence; the ratio-radix incidence is one optional
        # subsystem of it.
        ('Decimal',('endpoint-position',selected_decimal)))

    return {
        'word':word,
        'marker':marker,
        'incidence':incidence,
        'support':support,
        'left_count':left_count,
        'right_count':right_count,
        'radix_subsystem':(
            ('not-applied','radix-not-declared') if radix is None else
            ('applied',radix,radix_steps)),
        'situated_mode_readings':situated_mode_readings,
        'mode_reader_families':(
            ('Natural',natural),
            ('Rational',tuple(rational)),
            ('Integral',integral),
            ('Fractional',tuple(fractional)),
            ('Decimal',decimal),
            ('Ratio-Radix-equipoise',ratio_radix_joint)),
        'ratio_radix_equipoise_records':ratio_radix_records}


_ACTIVE_RAINBOW_FACE = object()


def relation_rainbow_face(sources, readers, active_readers=(),
                          candidate_readers=None):
    """Factor one exact finite Rainbow face without materializing ``K^2``.

    ``active_readers`` is the retained family ``J``.  If
    ``candidate_readers`` is omitted, every supplied reader outside ``J`` is a
    candidate; an explicitly supplied tuple selects that ordered subset.  The
    return stores only source-aligned class indices and their fibers.  Every
    fiber keeps its exact typed attained reading/profile, source members and
    multiplicity; the integer index is only a local address for that retained
    fiber, never a hash or a replacement for its value.

    For fixed reader families this record has linear storage in ``len(K)``.
    It intentionally contains no reader-incidence scene, query scene or
    materialized pair relation.  Use :func:`iter_relation_rainbow_face_pairs`
    without a candidate to iterate the source-major ordered relation ``E_J``;
    pass a candidate name to iterate
    ``D_J(g)={(x,x'):J(x)=J(x'), g(x)!=g(x')}``.  That iterator takes
    quadratic worst-case time and constant auxiliary storage while preserving
    both orientations and, for ``E_J``, the diagonal.
    """
    sources,readers = _validated_readers(sources,readers)
    names = tuple(readers)
    active = tuple(active_readers)
    if len(set(active)) != len(active) or any(
            name not in readers for name in active):
        raise ValueError(
            'Active readers must be a distinct subset of supplied readers')
    if candidate_readers is None:
        candidates = tuple(name for name in names if name not in active)
    else:
        candidates = tuple(candidate_readers)
        if (len(set(candidates)) != len(candidates) or
                any(name not in readers or name in active
                    for name in candidates)):
            raise ValueError(
                'Candidate readers must be a distinct subset outside active readers')

    def profile(source):
        return tuple((name,readers[name][source]) for name in active)

    def indexed_fibers(fibers):
        source_position = {source:index for index,source in enumerate(sources)}
        indices = [None]*len(sources)
        retained = []
        for class_index,(reading,members) in enumerate(fibers):
            retained.append(
                (class_index,reading,members,len(members)))
            for source in members:
                indices[source_position[source]] = class_index
        return (tuple((source,indices[index])
                      for index,source in enumerate(sources)),
                tuple(retained))

    active_indices,active_class_fibers = indexed_fibers(
        _classes(sources,{source:profile(source) for source in sources}))
    candidate_indices = []
    candidate_class_fibers = []
    for name in candidates:
        indices,class_fibers = indexed_fibers(_classes(sources,readers[name]))
        candidate_indices.append((name,indices))
        candidate_class_fibers.append((name,class_fibers))
    return {
        'sources':sources,
        'active_readers':active,
        'candidate_readers':candidates,
        'active_class_indices':active_indices,
        'active_class_fibers':active_class_fibers,
        'candidate_class_indices':tuple(candidate_indices),
        'candidate_class_fibers':tuple(candidate_class_fibers)}


def iter_relation_rainbow_face_pairs(
        face, candidate_reader=_ACTIVE_RAINBOW_FACE):
    """Iterate ``E_J`` or one ``D_J(g)`` from a compact Rainbow face.

    Omit ``candidate_reader`` to obtain ``E_J`` including its diagonal.  Pass
    one retained candidate name to obtain its ordered distinction relation.
    The returned iterator is lazy: no pair carrier is stored in ``face`` or
    constructed before iteration.
    """
    try:
        sources = tuple(face['sources'])
        active_records = tuple(face['active_class_indices'])
        candidate_names = tuple(face['candidate_readers'])
        candidate_records = tuple(face['candidate_class_indices'])
    except (KeyError,TypeError):
        raise ValueError('A compact Relation Rainbow face is required')

    def aligned_records(records):
        records = tuple(records)
        if (len(records) != len(sources) or
                any(type(record) is not tuple or len(record) != 2
                    for record in records) or
                any(not _typed_equal(source,record[0])
                    for source,record in zip(sources,records)) or
                any(type(record[1]) is not int or record[1] < 0
                    for record in records)):
            raise ValueError('Rainbow face class indices are not source-aligned')
        return records

    active_records = aligned_records(active_records)
    if candidate_reader is _ACTIVE_RAINBOW_FACE:
        selected_candidate_records = None
    else:
        if not _typed_contains(candidate_reader,candidate_names):
            raise ValueError('Candidate reader is not retained in this face')
        selected_candidate_records = aligned_records(
            _typed_pair_lookup(candidate_reader,candidate_records))

    def ordered_pairs():
        for left_index,left in enumerate(sources):
            for right_index,right in enumerate(sources):
                if (active_records[left_index][1] !=
                        active_records[right_index][1]):
                    continue
                if (selected_candidate_records is None or
                        selected_candidate_records[left_index][1] !=
                        selected_candidate_records[right_index][1]):
                    yield left,right

    return ordered_pairs()


def relation_rainbow(sources, readers, targets=None, continuations=None,
                     active_readers=(), interrogative_roles=None):
    """Return one finite reader field and its exact distinction relations.

    An empty source carrier retains the declared reader and query names with
    empty graphs, incidence relations and fibers; it supplies no attained
    source or value. Its compatibility status is empty and its attained
    declared return is false; universal graph factorization predicates remain
    vacuous. ``sources`` are attained occurrence identities.  Every reader, target and
    continuation is a total supplied table on that same domain.  ``active_readers``
    is the currently retained family J.  ``active_equality_relation`` is the
    full ordered relation ``E_J`` in ``K^2``, including its diagonal, and each
    ``candidate_distinction_relations`` entry is the full ordered relation
    ``D_J(g)=E_J \\ E_(J union {g})``.  The older ``active_equal_pairs`` and
    ``candidate_distinctions`` fields retain one source-order representative
    of every symmetric non-diagonal pair for compact serialization.  Their
    exact expansion inserts both orientations; reconstructing ``E_J`` also
    inserts every diagonal pair. This is the finite Relation's Rainbow form of
    adaptive PRCT: a reader's next-read relation is the target-relevant
    distinction it adds. A score or scale, when present, is another supplied
    reader on the carrier.

    The supplied reader catalogue may be empty: then the active equality
    relation is ``K^2`` and catalogue exhaustion is formal, while an actual
    declared return still requires at least one target or continuation and its
    fiber-constancy test. ``interrogative_roles`` maps movable question jobs to one or more supplied
    reader names.  Jobs may overlap and readers may serve several jobs; the map
    never creates a reading.  Target and continuation reports retain the image
    on every fiber, so determination and surviving ambiguity are both explicit.
    ``candidate_reader_incidence`` keeps each candidate's reading-arrow carrier,
    source and attained-value boundaries, value graph, fibers, equality
    pullback, active refinement and ``D_J(g)`` together as returns of the same
    reader on the same scene.  The value graph and labeled fibers retain one
    another.  Equality contracts the value labels through the arrow fiber
    product; active refinement and distinction then partition ``E_J`` by
    whether the two arrow targets agree.  They are therefore projections and
    restrictions of one incidence scene, while remaining differently typed
    carriers with different inverse content. A reading arrow is the graph
    incidence from one source occurrence to one typed value boundary; that
    cross-witness is the relation occurrence itself, so duplicating it as a
    separate component would add no information. A state-transition or
    continuation arrow instead has its own occurrence identity, law and
    history on the explicit source/active-arrow/target activity carrier. Only the value graph and its
    labeled fibers reconstruct one another.  ``Eq(g)`` drops the value labels,
    while the active refinement and ``D_J(g)`` are complementary restrictions
    inside ``E_J``.  For each candidate reader
    and declared query, the corresponding distinction
    reports keep exactly those newly separated source pairs on which that query
    also differs.  The older target/continuation fields use the same compact
    orientation quotient; the fields ending in ``_relations`` return both
    ordered orientations. Per declared target or continuation, the corresponding
    ``_inclusion_orders`` field compares every named candidate pair as equal
    face, strict inclusion, strict reverse inclusion or incomparable. This is a
    prerequisite/refinement order induced by the exact query-relevant relations;
    it supplies no scalar score and no default order of interrogative names.
    Thus an added source distinction and a useful
    declared return remain separate facts. This function reports one finite
    stage on total supplied tables; a later reader or iterated continuation is
    represented by its next supplied carrier and law.

    ``candidate_reader_graph_fibers_by_distinction_face`` performs the inverse
    audit that the face itself cannot perform. It groups the complete typed
    reader graphs whose paired witnesses over the current active alias relation
    give the same ``D_J``. The group keeps every graph, labeled value fiber and
    global equality relation. A face is a relation on paired reader witnesses,
    not an endpoint contraction of one reader occurrence; it is never silently
    promoted to either of the reader graphs that can produce it.
    Each candidate's ``distinction_pair_scene`` retains the two reader-graph
    witness addresses, active source pair and reading, and unequal typed
    endpoints for every ordered pair in its face. Its
    ``distinction_pair_participation_scene`` then joins that occurrence to the
    actual left and right occurrences of ``reader_graph_witness_scene`` under
    separate component tags. The face is the source-pair projection of this
    incidence comparison; identifier equality alone is not used as its
    participation relation. ``candidate_reader_activity`` remains a
    compatibility alias for the incidence record.
    """
    sources,readers = _validated_readers(sources,readers)
    _,targets = _validated_readers(sources,{} if targets is None else targets)
    _,continuations = _validated_readers(
        sources,{} if continuations is None else continuations)
    names = tuple(readers)
    active = tuple(active_readers)
    if len(set(active)) != len(active) or any(name not in readers for name in active):
        raise ValueError('Active readers must be a distinct subset of supplied readers')
    compact_face = relation_rainbow_face(
        sources,readers,active_readers=active)
    candidate_names = compact_face['candidate_readers']
    roles = {} if interrogative_roles is None else {
        role:tuple(role_readers) for role,role_readers in interrogative_roles.items()}
    if any(len(set(role_readers)) != len(role_readers) or
           any(name not in readers for name in role_readers)
           for role_readers in roles.values()):
        raise ValueError('Interrogative jobs may use only supplied reader names')

    def profile(source, selected):
        return tuple((name,readers[name][source]) for name in selected)

    def fibers(selected):
        return _classes(sources,{source:profile(source,selected)
                                 for source in sources})

    def distinct_images(table,members):
        images = []
        for source in members:
            value = table[source]
            if not _typed_contains(value,images):
                images.append(value)
        return tuple(images)

    def query_returns(selected, tables):
        selected_fibers = fibers(selected)
        reports = []
        for query,table in tables.items():
            images = tuple((reading,members,distinct_images(table,members))
                           for reading,members in selected_fibers)
            reports.append((query,images,
                            all(len(values)==1 for _,_,values in images)))
        return tuple(reports)

    # The compact native face owns the class law.  Materialize the legacy
    # quadratic fields only here, from its exact ordered-pair iterator, so the
    # compact and full APIs cannot drift into parallel definitions of D_J(g).
    active_fibers = tuple(
        (reading,members)
        for _,reading,members,_ in compact_face['active_class_fibers'])
    source_position = {source:index for index,source in enumerate(sources)}
    active_equality_relation = tuple(
        iter_relation_rainbow_face_pairs(compact_face))
    active_equal = tuple(
        (left,right) for left,right in active_equality_relation
        if source_position[right] > source_position[left])
    active_equality_keys = set(active_equality_relation)
    candidate_distinction_relations = tuple(
        (name,tuple(iter_relation_rainbow_face_pairs(compact_face,name)))
        for name in candidate_names)
    candidate_distinctions = tuple(
        (name,tuple((left,right) for left,right in ordered
                    if source_position[right] > source_position[left]))
        for name,ordered in candidate_distinction_relations)

    # The graph, equality partition, active refinement and distinction band are
    # returns of one candidate-reader incidence scene.  Each reading arrow has an
    # attained source and a typed attained-value target.  Pulling two arrows
    # back over the same value target gives Eq(g).  Restriction to E_J gives
    # the active refinement; its complement inside E_J is D_J(g).  Keeping
    # these carriers in one record prevents them from being mistaken either
    # for unrelated observations or for identical sets.  In particular
    #
    #   E_(J union {g}) = E_J intersect Eq(g),
    #   E_J = E_(J union {g}) disjoint-union D_J(g).
    #
    # These graph arrows join source occurrences to value occurrences. State
    # movement uses the separately typed continuation-arrow carrier. The
    # legacy fields below remain exact projections or restrictions of this
    # joined incidence record.
    def candidate_incidence(name):
        table = readers[name]
        arrows = tuple(('reader-arrow',name,source) for source in sources)
        arrow_by_source = dict(zip(sources,arrows))
        target_by_source = {
            source:('reader-value',name,table[source]) for source in sources}
        targets = []
        for source in sources:
            target = target_by_source[source]
            if not _typed_contains(target,targets):
                targets.append(target)
        value_occurrences = tuple(
            ('reader-value-occurrence',name,index)
            for index in range(len(targets)))
        value_by_occurrence = {
            occurrence:target[-1]
            for occurrence,target in zip(value_occurrences,targets)}
        value_occurrence_by_source = {
            source:next(
                occurrence for occurrence,target in zip(
                    value_occurrences,targets)
                if _typed_equal(target,target_by_source[source]))
            for source in sources}
        source_role = ('reader-source-boundary',name)
        source_scene = equipoise_scene(
            sources,{'source-boundary-role':{
                source:source_role for source in sources}},
            ((source_role,),))
        value_scene = equipoise_scene(
            value_occurrences,{'typed-value':value_by_occurrence},
            tuple((value_by_occurrence[occurrence],)
                  for occurrence in value_occurrences))
        reader_graph_composite = assemble_composite_equipoise_scene(
            (('source-boundary',source_scene),
             ('value-boundary',value_scene)),
            (('reader-graph',('source-boundary','value-boundary'),
              tuple((arrow_by_source[source],('source',source),
                     ('source',value_occurrence_by_source[source]))
                    for source in sources)),))
        reader_graph_witness_scene = composite_witness_scene(
            reader_graph_composite,'reader-graph',(
                ('typed-value','value-boundary','source','typed-value'),))
        candidate_fibers = tuple(
            (reading,members) for _,reading,members,_ in
            _typed_pair_lookup(
                name,compact_face['candidate_class_fibers']))
        candidate_members = {
            source:members
            for _,members in candidate_fibers for source in members}
        equality_pullback = tuple(
            (arrow_by_source[left],arrow_by_source[right],
             left,right,target_by_source[left])
            for left in sources for right in candidate_members[left])
        active_refinement_pullback = tuple(
            record for record in equality_pullback
            if (record[2],record[3]) in active_equality_keys)
        distinction_witnesses = tuple(
            (arrow_by_source[left],arrow_by_source[right],left,right,
             target_by_source[left],target_by_source[right])
            for left,right in _typed_pair_lookup(
                name,candidate_distinction_relations))
        distinction_pair_occurrences = tuple(
            ('distinction-pair',name,left,right)
            for _,_,left,right,_,_ in distinction_witnesses)
        distinction_pair_readers = {
            'left-reader-witness':{
                occurrence:('reader-graph',left_arrow)
                for occurrence,(left_arrow,_,_,_,_,_) in
                zip(distinction_pair_occurrences,distinction_witnesses)},
            'right-reader-witness':{
                occurrence:('reader-graph',right_arrow)
                for occurrence,(_,right_arrow,_,_,_,_) in
                zip(distinction_pair_occurrences,distinction_witnesses)},
            'active-source-pair':{
                occurrence:(left,right)
                for occurrence,(_,_,left,right,_,_) in
                zip(distinction_pair_occurrences,distinction_witnesses)},
            'active-reading':{
                occurrence:profile(left,active)
                for occurrence,(_,_,left,_,_,_) in
                zip(distinction_pair_occurrences,distinction_witnesses)},
            'left-typed-value':{
                occurrence:left_target
                for occurrence,(_,_,_,_,left_target,_) in
                zip(distinction_pair_occurrences,distinction_witnesses)},
            'right-typed-value':{
                occurrence:right_target
                for occurrence,(_,_,_,_,_,right_target) in
                zip(distinction_pair_occurrences,distinction_witnesses)}}
        distinction_pair_joint = tuple(
            tuple(reader[occurrence]
                  for reader in distinction_pair_readers.values())
            for occurrence in distinction_pair_occurrences)
        distinction_pair_scene = equipoise_scene(
            distinction_pair_occurrences,distinction_pair_readers,
            distinction_pair_joint)
        distinction_pair_participation_relation = tuple(
            (occurrence,('source',occurrence),
             ('source',('reader-graph',left_arrow)),
             ('source',('reader-graph',right_arrow)))
            for occurrence,(left_arrow,right_arrow,_,_,_,_) in
            zip(distinction_pair_occurrences,distinction_witnesses))
        distinction_pair_participation_scene = \
            assemble_composite_equipoise_scene(
                (('distinction-pair',distinction_pair_scene),
                 ('left-reader-graph',reader_graph_witness_scene['scene']),
                 ('right-reader-graph',reader_graph_witness_scene['scene'])),
                (('distinction-reader-participation',
                  ('distinction-pair','left-reader-graph',
                   'right-reader-graph'),
                  distinction_pair_participation_relation),))
        reader_graph_projection = dict(
            reader_graph_composite['cross_witness_projections'])[
                'reader-graph']
        reader_graph_source_occurrence_projection = dict(
            reader_graph_projection)['source-boundary']
        reader_graph_value_occurrence_projection = dict(
            reader_graph_projection)['value-boundary']
        reader_graph_witnesses = tuple(
            reader_graph_witness_scene['scene']['sources'])
        return {
            'reader_graph_witnesses':reader_graph_witnesses,
            'source_boundary_occurrences':sources,
            'typed_value_boundary_labels':tuple(targets),
            'reader_graph_source_occurrence_projection':
                reader_graph_source_occurrence_projection,
            'reader_graph_value_occurrence_projection':
                reader_graph_value_occurrence_projection,
            'reader_graph_typed_value_projection':tuple(
                (('reader-graph',arrow_by_source[source]),
                 target_by_source[source]) for source in sources),
            # Compatibility aliases retain the former raw-arrow/value view.
            'activity_occurrences':arrows,
            'source_boundary':sources,
            'target_boundary':tuple(targets),
            'value_boundary_occurrences':value_occurrences,
            'reader_graph_composite':reader_graph_composite,
            'reader_graph_witness_scene':reader_graph_witness_scene,
            'source_boundary_projection':tuple(
                (arrow_by_source[source],source) for source in sources),
            'target_boundary_projection':tuple(
                (arrow_by_source[source],target_by_source[source])
                for source in sources),
            'reader_graph':tuple((source,table[source]) for source in sources),
            'value_fibers':candidate_fibers,
            'equality_pullback_witnesses':equality_pullback,
            'equality_relation':tuple(
                (record[2],record[3]) for record in equality_pullback),
            'active_pair_carrier':active_equality_relation,
            'active_refinement_pullback_witnesses':
                active_refinement_pullback,
            'active_refinement_relation':tuple(
                (record[2],record[3])
                for record in active_refinement_pullback),
            'distinction_witnesses':distinction_witnesses,
            'distinction_pair_scene':distinction_pair_scene,
            'distinction_pair_participation_scene':
                distinction_pair_participation_scene,
            'distinction_relation':tuple(
                (record[2],record[3]) for record in distinction_witnesses)}

    candidate_reader_incidence = tuple(
        (name,candidate_incidence(name)) for name in candidate_names)

    # Pairing a complete candidate reader graph over E_J and retaining unequal
    # typed endpoints canonically produces its D_J face. The inverse is
    # generally a family: value relabelings and differences outside E_J can
    # have the same active face. Retain that family rather than identifying its
    # members.
    face_fiber_groups = []
    face_group_indices = {}
    for name,activity in candidate_reader_incidence:
        face = activity['distinction_relation']
        face_key = _typed_hash_key(face)
        reader_graph_record = (
            name,activity['reader_graph'],activity['value_fibers'],
            activity['equality_relation'])
        if face_key in face_group_indices:
            face_fiber_groups[face_group_indices[face_key]][1].append(
                reader_graph_record)
        else:
            face_group_indices[face_key] = len(face_fiber_groups)
            face_fiber_groups.append([face,[reader_graph_record]])
    candidate_reader_graph_fibers_by_distinction_face = tuple(
        (face,tuple(graphs)) for face,graphs in face_fiber_groups)

    def relevant_distinctions(separations,tables):
        return tuple(
            (name,tuple(
                (query,tuple(pair for pair in separated
                             if not _typed_equal(table[pair[0]],
                                                 table[pair[1]])))
                for query,table in tables.items()))
            for name,separated in separations)

    def distinction_inclusion_orders(reports,tables):
        """Compare named query-relevant faces without assigning a score."""
        by_candidate = {name:dict(query_reports)
                        for name,query_reports in reports}
        answer = []
        for query in tables:
            comparisons = []
            for left_name in candidate_names:
                left = by_candidate[left_name][query]
                for right_name in candidate_names:
                    right = by_candidate[right_name][query]
                    left_in_right = all(_typed_contains(item,right)
                                        for item in left)
                    right_in_left = all(_typed_contains(item,left)
                                        for item in right)
                    relation = ('equal-face' if left_in_right and right_in_left
                                else 'strict-inclusion' if left_in_right
                                else 'strict-reverse-inclusion' if right_in_left
                                else 'incomparable')
                    comparisons.append((left_name,right_name,relation))
            answer.append((query,tuple(comparisons)))
        return tuple(answer)

    all_reader_fibers = fibers(names)
    active_targets = query_returns(active,targets)
    active_continuations = query_returns(active,continuations)
    all_reader_targets = query_returns(names,targets)
    all_reader_continuations = query_returns(names,continuations)
    target_distinction_relations = relevant_distinctions(
        candidate_distinction_relations,targets)
    continuation_distinction_relations = relevant_distinctions(
        candidate_distinction_relations,continuations)
    active_declared = active_targets+active_continuations
    return {
        'description':description_graph(sources,readers),
        'compatibility_status':'attained' if sources else 'empty',
        'active_readers':active,
        'active_equality_relation':active_equality_relation,
        'active_equal_pairs':active_equal,
        'active_fibers':active_fibers,
        'all_reader_fibers':all_reader_fibers,
        'candidate_distinctions':candidate_distinctions,
        'candidate_distinction_relations':candidate_distinction_relations,
        'candidate_reader_incidence':candidate_reader_incidence,
        # Compatibility alias for pre-incidence-name consumers.
        'candidate_reader_activity':candidate_reader_incidence,
        'candidate_reader_graph_fibers_by_distinction_face':
            candidate_reader_graph_fibers_by_distinction_face,
        'candidate_target_distinctions':relevant_distinctions(
            candidate_distinctions,targets),
        'candidate_target_distinction_relations':target_distinction_relations,
        'candidate_target_distinction_inclusion_orders':
            distinction_inclusion_orders(target_distinction_relations,targets),
        'candidate_continuation_distinctions':relevant_distinctions(
            candidate_distinctions,continuations),
        'candidate_continuation_distinction_relations':
            continuation_distinction_relations,
        'candidate_continuation_distinction_inclusion_orders':
            distinction_inclusion_orders(
                continuation_distinction_relations,continuations),
        'declared_query_distinction_inclusion_orders':(
            ('target',distinction_inclusion_orders(
                target_distinction_relations,targets)),
            ('continuation',distinction_inclusion_orders(
                continuation_distinction_relations,continuations))),
        'interrogative_roles':tuple(roles.items()),
        'active_target_returns':active_targets,
        'active_continuation_returns':active_continuations,
        'all_reader_target_returns':all_reader_targets,
        'all_reader_continuation_returns':all_reader_continuations,
        'active_source_return':all(len(members)==1
                                   for _,members in active_fibers),
        'all_reader_source_return':all(len(members)==1
                                       for _,members in all_reader_fibers),
        'declared_claim_count':len(active_declared),
        'has_declared_claims':bool(active_declared),
        'active_declared_closure':all(
            determined for _,_,determined in active_declared),
        'active_declared_return':bool(sources) and bool(active_declared) and all(
            determined for _,_,determined in active_declared),
        'supplied_reader_catalogue_exhausted':all(
            not separated for _,separated in candidate_distinctions)}


def scene_locus(sources, readers, joint_relation):
    """Return the joint-locus record of one finite situated scene.

    This record retains the sources, typed readers, complete tuples, tuple fibers
    and membership in ``joint_relation``. Reader codomains may be unequal; the
    supplied relation itself is the declared compatibility locus.
    ``inside_locus_sources`` and ``outside_locus_sources`` return evaluated
    membership on the supplied reader tuples. ``equipoise_scene`` is the
    historical API name for the carrier that keeps open
    application statuses and transports beside this locus, and a supplied
    application law adds its total reader on the declared source carrier.
    """
    sources,readers = _validated_readers(sources,readers)
    names = tuple(readers)
    relation = tuple(tuple(values) for values in joint_relation)
    if any(len(values) != len(names) for values in relation):
        raise ValueError('Joint relation arity must equal the number of readers')
    if len(_typed_unique(relation)) != len(relation):
        raise ValueError('Joint relation occurrences must be distinct')
    tuples = {source:tuple(readers[name][source] for name in names)
              for source in sources}
    fibers = _classes(sources,tuples)
    try:
        relation_keys = {_typed_hash_key(allowed) for allowed in relation}
    except TypeError:
        relation_keys = None
    records = tuple(
        (source,tuple((name,readers[name][source]) for name in names),
         (_typed_hash_key(tuples[source]) in relation_keys
          if relation_keys is not None else
          any(_typed_equal(tuples[source],allowed) for allowed in relation)))
        for source in sources)
    inside = tuple(source for source,_,member in records if member)
    outside = tuple(source for source,_,member in records if not member)
    return {'description':description_graph(sources,readers),
            'joint_relation':relation,'records':records,
            'inside_locus_sources':inside,'outside_locus_sources':outside,
            'joint_fibers':fibers}


def description_equipoise(sources, readers, joint_relation):
    """Compatibility name for :func:`scene_locus`.

    The return is the joint-locus component. The historical name does not make
    locus membership the equipoise law. ``equipoise_scene`` retains that
    component together with one atomic boundary's occurrence, status and
    internal-contact carriers. Activities and scene networks are retained by
    ``equipoise_scene_transition`` and the indexed composite-scene return. New
    code can name ``scene_locus`` directly for this component.
    """
    return scene_locus(sources,readers,joint_relation)


def equipoise_scene(sources, readers, joint_relation, overlays=(),
                    internal_contacts=(), internal_activities=()):
    """Return one finite situated scene with its retained status records.

    ``scene_locus`` supplies the joint-locus record.  Each overlay is
    ``(name, questions, responses)`` in the exact format accepted by
    ``finite_question_overlay``.  The returned scene keeps those attained,
    open and unattained jobs beside the same occurrence and typed reader
    tuple. An open job remains its status record until a supplied law provides
    its total reader; joint-locus membership continues to come from the
    declared reader tuple and relation.

    A continuation between two returned scenes is represented by
    ``equipoise_scene_transition``.  Keeping that relation separate from the
    scene record preserves its own occurrence identities and composition.

    A named internal-contact carrier is supplied as
    ``(name, contacts, placement, readers)``.  ``placement`` is a total map
    from its distinct contact occurrences to scene sources, and every contact
    reader is total on that same carrier.  The scene retains these maps, their
    complete common-source description and every placement fiber. Contact
    occurrence and displayed contact value remain separate fields of that
    retained record.

    A named internal-contact activity is supplied as
    ``(name, contact_carrier_name, root_component_name, activity)``.  The
    activity must be an existing composite Equipoise scene whose named root
    component is an atomic scene on exactly the named internal-contact carrier,
    with exactly the same reader tables. Every witness relation in this rooted
    internal activity contains that component, and all of its endpoints are
    component sources; this is the supported contract used by induced scene
    restriction. This retains a derived transition or comparison network
    inside its parent atomic scene without replacing either the parent source
    carrier or the contact carrier by one of the activity's endpoint
    contractions.
    """
    sources,readers = _validated_readers(sources,readers)
    locus_record = scene_locus(sources,readers,joint_relation)
    reader_tables = tuple(
        (name,tuple((source,table[source]) for source in sources))
        for name,table in readers.items())
    overlay_results = []
    overlay_names = []
    for overlay in overlays:
        overlay = tuple(overlay)
        if len(overlay) != 3:
            raise ValueError('Expected overlay name, questions and responses')
        name,questions,responses = overlay
        if name in overlay_names:
            raise ValueError('Overlay names must be distinct')
        packed = finite_question_overlay(sources,questions,responses)
        decoded = decode_finite_response_router(packed)
        overlay_names.append(name)
        overlay_results.append((name,packed,decoded))

    contact_results = []
    contact_names = []
    for contact_specification in internal_contacts:
        contact_specification = tuple(contact_specification)
        if len(contact_specification) != 4:
            raise ValueError(
                'Expected contact name, occurrences, placement and readers')
        name,contacts,placement,contact_readers = contact_specification
        if name in contact_names:
            raise ValueError('Internal-contact names must be distinct')
        contacts,contact_readers = _validated_readers(
            contacts,contact_readers)
        placement = _validated_source_mapping(
            contacts,placement,
            'Contact placement must map every contact to a scene source')
        if any(not _typed_contains(scene_source,sources)
               for scene_source in placement.values()):
            raise ValueError(
                'Contact placement must map every contact to a scene source')
        if 'scene-placement' in contact_readers:
            raise ValueError('scene-placement is reserved for contact placement')
        total_readers = {'scene-placement':placement,**contact_readers}
        contact_names.append(name)
        contact_results.append((name,{
            'contacts':contacts,
            'placement':tuple(placement.items()),
            'reader_tables':tuple(
                (reader_name,tuple((contact,table[contact])
                                   for contact in contacts))
                for reader_name,table in contact_readers.items()),
            'placement_fibers':_classes(contacts,placement),
            'description':description_graph(contacts,total_readers)}))

    activity_results = []
    activity_names = []
    retained_contacts = dict(contact_results)
    for activity_specification in internal_activities:
        activity_specification = tuple(activity_specification)
        if len(activity_specification) != 4:
            raise ValueError(
                'Expected activity name, contact carrier, root component and activity')
        name,contact_carrier_name,root_component_name,activity = \
            activity_specification
        if name in activity_names:
            raise ValueError('Internal-activity names must be distinct')
        if contact_carrier_name not in retained_contacts:
            raise ValueError('Internal activity names an unknown contact carrier')
        if activity.get('kind') != 'composite_equipoise_scene':
            raise ValueError('Internal activity must be a composite Equipoise scene')
        components = dict(activity['components'])
        if root_component_name not in components:
            raise ValueError('Internal activity names an unknown root component')
        root_scene = components[root_component_name]
        contact_record = retained_contacts[contact_carrier_name]
        if not _typed_equal(tuple(root_scene['sources']),
                            tuple(contact_record['contacts'])):
            raise ValueError(
                'Internal-activity root must use the named contact carrier')
        root_readers = tuple(root_scene['reader_tables'])
        contact_readers = tuple(contact_record['reader_tables'])
        if not _typed_equal(root_readers,contact_readers):
            raise ValueError(
                'Internal-activity root must retain the contact reader tables')
        for _,component_names,records in activity[
                'normalized_witness_relations']:
            if root_component_name not in component_names:
                raise ValueError(
                    'Every internal-activity witness relation must contain its root component')
            if any(address[1] != 'source'
                   for record in records for address in record[1:]):
                raise ValueError(
                    'Internal-activity witness relations require source-carrier endpoints')
        activity_names.append(name)
        activity_results.append((name,{
            'contact_carrier_name':contact_carrier_name,
            'root_component_name':root_component_name,
            'root_component_scene':root_scene,
            'activity':activity}))

    locus_membership = {
        source:member for source,_,member in locus_record['records']}
    scene_records = tuple(
        (source,
         tuple((name,readers[name][source]) for name in readers),
         locus_membership[source],
         tuple((name,tuple((question,outcome,multiplicity)
                           for record_source,question,outcome,multiplicity
                           in decoded['records']
                           if _typed_equal(record_source,source)))
               for name,_,decoded in overlay_results))
        for source in sources)
    return {'kind':'equipoise_scene','scene_kind':'atomic_equipoise_scene',
            'sources':sources,
            'reader_tables':reader_tables,'locus_record':locus_record,
            'overlays':tuple((name,decoded)
                             for name,_,decoded in overlay_results),
            'overlay_integers':tuple((name,packed)
                                     for name,packed,_ in overlay_results),
            'internal_contacts':tuple(contact_results),
            'internal_activities':tuple(activity_results),
            'records':scene_records}


def _empty_equipoise_scene_restriction(scene):
    """Return the empty induced atomic scene while preserving named schemas.

    Reader names, overlay contexts, contact-carrier names, internal-activity
    component names and witness-relation names remain present. Every carrier
    and relation is empty. An already empty internal-contact carrier therefore
    retains its original activity object; a nonempty carrier gets the exact
    empty rooted composite obtained by recursively emptying its components.
    """
    if scene.get('kind') != 'equipoise_scene' or \
       scene.get('scene_kind') != 'atomic_equipoise_scene':
        raise ValueError('Expected an equipoise_scene record')
    readers = {name:{} for name,_ in scene['reader_tables']}
    overlays = tuple(
        (name,decoded['contexts'],()) for name,decoded in scene['overlays'])
    internal_contacts = tuple(
        (name,(),{},
         {reader_name:{} for reader_name,_ in record['reader_tables']})
        for name,record in scene['internal_contacts'])
    parent_contacts = dict(scene['internal_contacts'])
    internal_activities = []
    for activity_name,record in scene.get('internal_activities',()):
        contact_carrier_name = record['contact_carrier_name']
        root_component_name = record['root_component_name']
        parent_activity = record['activity']
        if not parent_contacts[contact_carrier_name]['contacts']:
            empty_activity = parent_activity
        else:
            empty_components = tuple(
                (component_name,_empty_equipoise_scene_restriction(
                    component_scene))
                for component_name,component_scene in
                    parent_activity['components'])
            empty_relations = tuple(
                (relation_name,component_names,())
                for relation_name,component_names,_ in
                    parent_activity['normalized_witness_relations'])
            empty_activity = assemble_composite_equipoise_scene(
                empty_components,empty_relations)
        internal_activities.append((
            activity_name,contact_carrier_name,root_component_name,
            empty_activity))
    return equipoise_scene(
        (),readers,(),overlays=overlays,
        internal_contacts=internal_contacts,
        internal_activities=tuple(internal_activities))


def restrict_equipoise_scene(scene, selected_sources):
    """Return the induced witnessed subscene on selected source occurrences.

    This restricts one existing scene through its source occurrences. Reader
    tables, status overlays, internal contacts and supported internal-contact
    activities are restricted through their source occurrence.  An internal
    activity can be partially restricted when every one of its witness
    relations contains the declared root component and all retained endpoints
    lie on component source carriers.  The retained root contacts select the
    witnesses, their endpoints select each component subscene, and the
    composite is rebuilt with the same relation names. Empty component scenes
    retain their reader, overlay, contact, component and relation schemas. A
    full root-carrier restriction retains the original activity object. The
    rooted source-endpoint shape is validated when the parent scene is built,
    so restriction never encounters a later unsupported activity shape. The induced joint relation
    retains exactly the original allowed tuples witnessed by the selected
    sources, in source order.  Empty, repeated or foreign selections are
    rejected so the resulting scene retains an actual source carrier.
    """
    if scene.get('kind') != 'equipoise_scene' or \
       scene.get('scene_kind') != 'atomic_equipoise_scene':
        raise ValueError('Expected an equipoise_scene record')
    original_sources = tuple(scene['sources'])
    selected_sources = _validated_source_identities(selected_sources)
    if (not selected_sources or
            any(not _typed_contains(source,original_sources)
                for source in selected_sources)):
        raise ValueError('Selected scene sources must be a nonempty distinct subset')
    selected_sources = tuple(source for source in original_sources
                             if _typed_contains(source,selected_sources))

    readers = {
        name:{source:value for source,value in records
              if _typed_contains(source,selected_sources)}
        for name,records in scene['reader_tables']}
    locus_records = {
        source:(tuple(value for _,value in readings),member)
        for source,readings,member in scene['locus_record']['records']}
    joint_relation = []
    for source in selected_sources:
        values,member = locus_records[source]
        if member and not _typed_contains(values,joint_relation):
            joint_relation.append(values)

    overlays = []
    for name,decoded in scene['overlays']:
        responses = []
        for source,question,outcome,_ in decoded['records']:
            if not _typed_contains(source,selected_sources):
                continue
            status = outcome[0]
            value = None if status == 'open' else outcome[1]
            responses.append((source,question,status,value))
        overlays.append((name,decoded['contexts'],tuple(responses)))

    internal_contacts = []
    for name,record in scene['internal_contacts']:
        placement = dict(record['placement'])
        contacts = tuple(contact for contact in record['contacts']
                         if _typed_contains(
                             placement[contact],selected_sources))
        contact_readers = {
            reader_name:{contact:value for contact,value in records
                         if _typed_contains(contact,contacts)}
            for reader_name,records in record['reader_tables']}
        internal_contacts.append(
            (name,contacts,{contact:placement[contact] for contact in contacts},
             contact_readers))

    restricted_contact_sources = {
        name:contacts for name,contacts,_,_ in internal_contacts}
    internal_activities = []
    for activity_name,record in scene.get('internal_activities',()):
        contact_carrier_name = record['contact_carrier_name']
        root_component_name = record['root_component_name']
        parent_activity = record['activity']
        retained_contacts = restricted_contact_sources[contact_carrier_name]
        parent_contacts = dict(scene['internal_contacts'])[
            contact_carrier_name]['contacts']
        if _typed_equal(tuple(retained_contacts),tuple(parent_contacts)):
            restricted_activity = parent_activity
        else:
            component_scenes = dict(parent_activity['components'])
            selected_by_component = {
                name:[] for name in component_scenes}
            selected_by_component[root_component_name].extend(
                retained_contacts)
            restricted_relations = []
            for relation_name,component_names,records in parent_activity[
                    'normalized_witness_relations']:
                if root_component_name not in component_names:
                    raise ValueError(
                        'Partial internal-activity restriction requires the root component in every witness relation')
                root_index = component_names.index(root_component_name)
                retained_records = []
                for witness_record in records:
                    root_address = witness_record[1+root_index]
                    if root_address[1] != 'source':
                        raise ValueError(
                            'Partial internal-activity restriction requires source-carrier endpoints')
                    if not _typed_contains(root_address[2],retained_contacts):
                        continue
                    endpoints = []
                    for component_name,address in zip(
                            component_names,witness_record[1:]):
                        if address[1] != 'source':
                            raise ValueError(
                                'Partial internal-activity restriction requires source-carrier endpoints')
                        if not _typed_contains(
                                address[2],selected_by_component[component_name]):
                            selected_by_component[component_name].append(
                                address[2])
                        endpoints.append((address[1],address[2]))
                    retained_records.append(
                        (witness_record[0],*endpoints))
                restricted_relations.append(
                    (relation_name,component_names,tuple(retained_records)))
            restricted_components = []
            for component_name,component_scene in parent_activity['components']:
                selected_component_sources = tuple(
                    source for source in component_scene['sources']
                    if _typed_contains(
                        source,selected_by_component[component_name]))
                restricted_components.append((
                    component_name,
                    (restrict_equipoise_scene(
                        component_scene,selected_component_sources)
                     if selected_component_sources else
                     _empty_equipoise_scene_restriction(component_scene))))
            restricted_activity = assemble_composite_equipoise_scene(
                tuple(restricted_components),tuple(restricted_relations))
        internal_activities.append((
            activity_name,contact_carrier_name,root_component_name,
            restricted_activity))

    restricted = equipoise_scene(
        selected_sources,readers,tuple(joint_relation),
        overlays=tuple(overlays),internal_contacts=tuple(internal_contacts),
        internal_activities=tuple(internal_activities))
    source_inclusion_records = tuple(
        (('restriction-source',source),('source',source),('source',source))
        for source in selected_sources)
    contact_inclusion_relations = []
    for carrier_name,record in restricted['internal_contacts']:
        contact_inclusion_relations.append((
            'restriction-contact:'+carrier_name,
            ('restricted','parent'),
            tuple((('restriction-contact',carrier_name,contact),
                   (('internal-contact',carrier_name),contact),
                   (('internal-contact',carrier_name),contact))
                  for contact in record['contacts'])))
    overlay_inclusion_relations = []
    for overlay_name,decoded in restricted['overlays']:
        overlay_inclusion_relations.append((
            'restriction-overlay:'+overlay_name,
            ('restricted','parent'),
            tuple((('restriction-overlay',overlay_name,index,source,question),
                   (('overlay-job',overlay_name),(source,question)),
                   (('overlay-job',overlay_name),(source,question)))
                  for index,(source,question,_,_) in
                  enumerate(decoded['records']))))
    internal_activity_inclusion_relations = []
    for activity_name,record in restricted['internal_activities']:
        activity = record['activity']
        for carrier_kind,occurrences in (
                ('components',activity['tagged_addressed_carrier']),
                ('witnesses',activity['cross_witness_carrier'])):
            local_carrier = (
                'internal-activity' if carrier_kind == 'components'
                else 'internal-activity-witness',activity_name)
            internal_activity_inclusion_relations.append((
                'restriction-internal-activity:%s:%s' % (
                    activity_name,carrier_kind),
                ('restricted','parent'),
                tuple((('restriction-internal-activity',activity_name,
                        carrier_kind,index,occurrence),
                       (local_carrier,occurrence),
                       (local_carrier,occurrence))
                      for index,occurrence in enumerate(occurrences))))
    restriction_activity = assemble_composite_equipoise_scene(
        (('restricted',restricted),('parent',scene)),
        (('restriction-sources',('restricted','parent'),
          source_inclusion_records),*contact_inclusion_relations,
         *overlay_inclusion_relations,
         *internal_activity_inclusion_relations))
    source_relation = dict(
        restriction_activity['tagged_witness_relations'])[
            'restriction-sources']
    contact_relations = tuple(
        (carrier_name,
         dict(restriction_activity['tagged_witness_relations'])[
             'restriction-contact:'+carrier_name])
        for carrier_name,_ in restricted['internal_contacts'])
    overlay_relations = tuple(
        (overlay_name,
         dict(restriction_activity['tagged_witness_relations'])[
             'restriction-overlay:'+overlay_name])
        for overlay_name,_ in restricted['overlays'])
    internal_activity_relations = tuple(
        (activity_name,tuple(
            (carrier_kind,dict(
                restriction_activity['tagged_witness_relations'])[
                    'restriction-internal-activity:%s:%s' % (
                        activity_name,carrier_kind)])
            for carrier_kind in ('components','witnesses')))
        for activity_name,_ in restricted['internal_activities'])
    parent_readers = {name:dict(records)
                      for name,records in scene['reader_tables']}
    restriction_reader_squares = tuple(
        (source,name,readers[name][source],parent_readers[name][source],
         _typed_equal(readers[name][source],parent_readers[name][source]))
        for source in selected_sources for name in readers)
    parent_contacts = dict(scene['internal_contacts'])
    restriction_contact_reader_squares = []
    for carrier_name,record in restricted['internal_contacts']:
        parent_record = parent_contacts[carrier_name]
        restricted_tables = {
            'scene-placement':dict(record['placement']),
            **{name:dict(records) for name,records in record['reader_tables']}}
        parent_tables = {
            'scene-placement':dict(parent_record['placement']),
            **{name:dict(records)
               for name,records in parent_record['reader_tables']}}
        for contact in record['contacts']:
            for name,table in restricted_tables.items():
                restriction_contact_reader_squares.append(
                    (carrier_name,contact,name,table[contact],
                     parent_tables[name][contact],
                     _typed_equal(table[contact],parent_tables[name][contact])))
    parent_overlays = dict(scene['overlays'])
    restriction_overlay_status_squares = []
    for overlay_name,decoded in restricted['overlays']:
        parent_records = tuple(
            ((source,question),(outcome,multiplicity))
            for source,question,outcome,multiplicity in
            parent_overlays[overlay_name]['records'])
        for source,question,outcome,multiplicity in decoded['records']:
            parent_outcome,parent_multiplicity = _typed_pair_lookup(
                (source,question),parent_records)
            restriction_overlay_status_squares.append(
                (overlay_name,source,question,outcome,parent_outcome,
                 multiplicity,parent_multiplicity,
                 _typed_equal(outcome,parent_outcome) and
                 multiplicity == parent_multiplicity))
    return {**restricted,
            'restriction_parent_scene':scene,
            'restriction_activity':restriction_activity,
            'restriction_inclusion':source_relation,
            'restriction_projection_fibers':dict(
                restriction_activity['cross_witness_projection_fibers'])[
                    'restriction-sources'],
            'restriction_source_component_link_projection':tuple(
                (witness[1],endpoints[0][2],endpoints[1][2])
                for witness,endpoints in source_relation),
            'restriction_internal_contact_inclusions':contact_relations,
            'restriction_overlay_inclusions':overlay_relations,
            'restriction_internal_activity_inclusions':
                internal_activity_relations,
            'restriction_reader_squares':restriction_reader_squares,
            'restriction_contact_reader_squares':tuple(
                restriction_contact_reader_squares),
            'restriction_overlay_status_squares':tuple(
                restriction_overlay_status_squares)}


def _scene_addressed_occurrences(scene, component_name):
    """Return scene occurrences with both component and local carrier address.

    A raw value reused as a source and an internal contact remains two
    occurrences. Contacts with equal raw values in two named carriers likewise
    remain distinct. Overlay jobs are retained as their own addressed status
    occurrences. A named internal activity contributes both its nested tagged
    component occurrences and its separate cross-witness occurrences. The returned addresses are
    ``(component,'source',x)`` and
    ``(component,('internal-contact',carrier_name),kappa)`` or
    ``(component,('overlay-job',overlay_name),(source,question))``,
    ``(component,('internal-activity',activity_name),nested_address)`` or
    ``(component,('internal-activity-witness',activity_name),witness)``.
    """
    return (
        tuple((component_name,'source',source)
              for source in scene['sources'])+
        tuple((component_name,('internal-contact',carrier_name),contact)
              for carrier_name,record in scene['internal_contacts']
              for contact in record['contacts'])+
        tuple((component_name,('overlay-job',overlay_name),(source,question))
              for overlay_name,decoded in scene['overlays']
              for source,question,_,_ in decoded['records'])+
        tuple((component_name,('internal-activity',activity_name),occurrence)
              for activity_name,record in scene.get('internal_activities',())
              for occurrence in record['activity'][
                  'tagged_addressed_carrier'])+
        tuple((component_name,
               ('internal-activity-witness',activity_name),witness)
              for activity_name,record in scene.get('internal_activities',())
              for witness in record['activity']['cross_witness_carrier']))


def finite_witnessed_scene_network(components, witness_relations=(),
                                   admitted_component_addresses=None):
    """Return the simultaneous witnessed natural join of a finite scene field.

    Components and edges use ``assemble_composite_equipoise_scene``'s exact
    schema. A component is ``(name, atomic_scene)``. An edge is
    ``(edge_name, component_names, records)`` and each record is
    ``(witness, (local_role, occurrence), ...)`` in that incidence order.
    One global assignment selects one *addressed occurrence* per component.
    All incidences of that component must equal that address, including its
    role and Python types. Equal values, placement at equal sources, or local
    attainable coordinate projections do not supply such an equality.

    Every combination of actual edge witnesses is considered simultaneously;
    no component or pairwise surrogate is a preferred traversal center.
    Unincident components retain their complete addressed occurrence domains.
    Parallel edge witnesses remain independently selected occurrences, so
    their product multiplicity survives in each endpoint-assignment fiber.
    This is exactly the join of the supplied relations; any further restriction
    between their witnesses must itself be supplied as incident source data.

    Raw domains contain every source/contact/overlay/activity address retained
    by the existing scene API. For a source address, admission always requires
    that actual scene's source-locus membership. Without an explicit admission
    registry, every other role has status ``unsupplied``. It is neither silently
    admitted nor mislabeled as excluded. ``admitted_component_addresses`` is a
    total typed pair registry ``(component_name, selected_full_addresses)``.
    It supplies a further declared selection on sources and a declared
    admission law for non-source addresses; it never overrides source-locus
    exclusion. All raw records, excluded records, and unresolved admission
    records are retained separately.

    The empty field with no edges has one empty assignment/witness tuple.
    An empty component domain or an empty actual edge relation has no raw
    whole assignment. No infinitary, physical, truth, cost or performance
    conclusion follows from this finite construction.
    """
    from itertools import product
    components = tuple(tuple(component) for component in components)
    if any(len(component) != 2 for component in components):
        raise ValueError('Expected component name and atomic scene')
    names = _validated_source_identities(name for name, _ in components)
    if any(scene.get('kind') != 'equipoise_scene' or
           scene.get('scene_kind') != 'atomic_equipoise_scene'
           for _, scene in components):
        raise ValueError('Every network component must be an atomic scene')
    specifications = tuple(tuple(edge) for edge in witness_relations)
    if any(len(edge) != 3 for edge in specifications):
        raise ValueError('Expected edge name, components and witness records')
    specifications = tuple((edge_name, tuple(incident_names),
                            tuple(tuple(record) for record in records))
                           for edge_name, incident_names, records in specifications)
    edge_names = _validated_source_identities(edge[0] for edge in specifications)
    if len(components) < 2 and specifications:
        raise ValueError('An edge requires at least two distinctly named components')
    # The existing constructor validates every incident role/address and keeps
    # the supplied components and edge witness occurrences without contraction.
    composite = (assemble_composite_equipoise_scene(components, specifications)
                 if len(components) >= 2 else None)
    domains = tuple((name, _scene_addressed_occurrences(scene, name))
                    for name, scene in components)
    source_locus_domains = tuple(
        (name, tuple((name, 'source', source)
                     for source in scene['locus_record']['inside_locus_sources']))
        for name, scene in components)
    normalized = (() if composite is None else
                  composite['normalized_witness_relations'])
    edges = tuple((edge_name, incident_names,
                   tuple(((edge_name, record[0]), tuple(record[1:]))
                         for record in records))
                  for edge_name, incident_names, records in normalized)

    explicit = None
    if admitted_component_addresses is not None:
        explicit = _typed_pair_registry(
            admitted_component_addresses, names,
            'Admission registry must name every component exactly once')
        explicit = tuple((name, tuple(selected)) for name, selected in explicit)
        for name, selected in explicit:
            domain = _typed_pair_lookup(name, domains)
            if (len(_typed_unique(selected)) != len(selected) or
                    any(not _typed_contains(address, domain)
                        for address in selected)):
                raise ValueError('Admission selections must be distinct existing addresses')

    admission = []
    for name, domain in domains:
        locus = _typed_pair_lookup(name, source_locus_domains)
        selection = None if explicit is None else _typed_pair_lookup(name, explicit)
        records = []
        for address in domain:
            if _typed_equal(address[1], 'source'):
                if not _typed_contains(address, locus):
                    status, reason = 'excluded', 'outside-source-locus'
                elif selection is not None and not _typed_contains(address, selection):
                    status, reason = 'excluded', 'declared-selection-excludes'
                else:
                    status, reason = 'admitted', 'inside-source-locus'
            elif selection is None:
                status, reason = 'unsupplied', 'non-source-admission-unsupplied'
            elif _typed_contains(address, selection):
                status, reason = 'admitted', 'declared-non-source-admission'
            else:
                status, reason = 'excluded', 'declared-selection-excludes'
            records.append((address, (status, reason)))
        admission.append((name, tuple(records)))
    admission = tuple(admission)

    def classify(addresses):
        retained = tuple((address, *_typed_pair_lookup(
            address, _typed_pair_lookup(address[0], admission)))
                         for address in addresses)
        excluded = tuple(record for record in retained if record[1] == 'excluded')
        unsupplied = tuple(record for record in retained if record[1] == 'unsupplied')
        return retained, excluded, unsupplied

    def join_choice(selected_edges, choice):
        # Gather ALL incidences before testing agreement; edge registry order
        # only serializes the result, and introduces no choice of center.
        incidences = tuple((component_name, witness, address)
                           for (_, incident_names, _), (witness, endpoints)
                           in zip(selected_edges, choice)
                           for component_name, address in zip(incident_names, endpoints))
        incident_components = tuple(name for name in names
                                    if any(_typed_equal(name, row[0])
                                           for row in incidences))
        conflicts = []
        assignment = []
        for name in incident_components:
            rows = tuple(row for row in incidences if _typed_equal(row[0], name))
            addresses = _typed_unique(row[2] for row in rows)
            if len(addresses) != 1:
                conflicts.append((name, rows))
            else:
                assignment.append((name, addresses[0]))
        return tuple(assignment), tuple(conflicts), incidences

    choice_records = []
    raw_records = []
    for choice in product(*(records for _, _, records in edges)):
        assignment, conflicts, incidences = join_choice(edges, choice)
        witnesses = tuple(witness for witness, _ in choice)
        choice_records.append((witnesses, assignment, conflicts, incidences))
        if conflicts:
            continue
        fixed_names = tuple(name for name, _ in assignment)
        free_names = tuple(name for name in names
                           if not _typed_contains(name, fixed_names))
        for free_values in product(*(_typed_pair_lookup(name, domains)
                                     for name in free_names)):
            full = tuple((name, (_typed_pair_lookup(name, assignment)
                                 if _typed_contains(name, fixed_names) else
                                 free_values[free_names.index(name)]))
                         for name in names)
            identity = ('network-witness', full, witnesses)
            raw_records.append((identity, full, witnesses))
    raw_records = tuple(raw_records)
    admitted_records, excluded_records, unresolved_records = [], [], []
    admission_records = []
    for record in raw_records:
        retained, excluded, unsupplied = classify(address for _, address in record[1])
        admission_records.append((record[0], retained))
        if excluded:
            excluded_records.append((record, excluded, unsupplied))
        elif unsupplied:
            unresolved_records.append((record, unsupplied))
        else:
            admitted_records.append(record)
    admitted_records = tuple(admitted_records)

    def projection_returns(records):
        component_projections = tuple(
            (name, tuple((identity, _typed_pair_lookup(name, assignment))
                         for identity, assignment, _ in records))
            for name in names)
        component_fibers = tuple(
            (name, tuple((address, tuple(identity for identity, assignment, _
                                        in records if _typed_equal(
                                            _typed_pair_lookup(name, assignment), address)))
                         for address in domain))
            for name, domain in domains)
        edge_projections = tuple(
            (edge_name, tuple((identity, witnesses[index])
                             for identity, _, witnesses in records))
            for index, edge_name in enumerate(edge_names))
        edge_fibers = tuple(
            (edge_name, tuple((witness, tuple(identity for identity, _, witnesses
                                            in records if _typed_equal(
                                                witnesses[index], witness)))
                              for witness, _ in edge_records))
            for index, (edge_name, _, edge_records) in enumerate(edges))
        return component_projections, component_fibers, edge_projections, edge_fibers

    raw_returns = projection_returns(raw_records)
    admitted_returns = projection_returns(admitted_records)
    local_admission = tuple(
        (edge_name, tuple((witness, *classify(endpoints))
                          for witness, endpoints in records))
        for edge_name, _, records in edges)
    # Retain actual local witness fibers for every coordinate subset, including
    # the empty projection. Counts may be read from these fibers afterward.
    local_projections = []
    for edge_name, incident_names, records in edges:
        projections = []
        for size in range(len(incident_names) + 1):
            for indices in combinations(range(len(incident_names)), size):
                coordinate_names = tuple(incident_names[index] for index in indices)
                fibers = _contracted_witnesses(
                    records, lambda record, indices=indices:
                    tuple(record[1][index] for index in indices))
                projections.append((coordinate_names, tuple(
                    (coordinates, tuple(record[0] for record in fiber))
                    for coordinates, fiber in fibers)))
        local_projections.append((edge_name, tuple(projections)))

    pairwise_joins, pairwise_conflicts, pairwise_extension_fibers = [], [], []
    pairwise_admitted_extension_fibers = []
    for left, right in combinations(range(len(edges)), 2):
        selected_edges = (edges[left], edges[right])
        edge_pair = (edges[left][0], edges[right][0])
        compatible, incompatible, extensions, admitted_extensions = [], [], [], []
        for choice in product(edges[left][2], edges[right][2]):
            assignment, conflicts, incidences = join_choice(selected_edges, choice)
            witnesses = tuple(witness for witness, _ in choice)
            if conflicts:
                incompatible.append((witnesses, conflicts, incidences))
            else:
                compatible.append((witnesses, assignment, incidences))
                extensions.append((witnesses, tuple(
                    identity for identity, _, global_witnesses in raw_records
                    if _typed_equal(global_witnesses[left], witnesses[0]) and
                    _typed_equal(global_witnesses[right], witnesses[1]))))
                admitted_extensions.append((witnesses, tuple(
                    identity for identity, _, global_witnesses in admitted_records
                    if _typed_equal(global_witnesses[left], witnesses[0]) and
                    _typed_equal(global_witnesses[right], witnesses[1]))))
        pairwise_joins.append((edge_pair, tuple(compatible)))
        pairwise_conflicts.append((edge_pair, tuple(incompatible)))
        pairwise_extension_fibers.append((edge_pair, tuple(extensions)))
        pairwise_admitted_extension_fibers.append((edge_pair, tuple(admitted_extensions)))

    raw_assignment_fibers = tuple((assignment, tuple(record[0] for record in fiber))
                                 for assignment, fiber in _contracted_witnesses(
                                     raw_records, lambda record: record[1]))
    admitted_assignment_fibers = tuple(
        (assignment, tuple(record[0] for record in fiber))
        for assignment, fiber in _contracted_witnesses(
            admitted_records, lambda record: record[1]))
    return {
        'kind': 'finite_witnessed_scene_network', 'components': components,
        'composite_scene': composite, 'witness_relations': specifications,
        'normalized_witness_relations': normalized, 'edge_names': edge_names,
        'raw_component_domains': domains, 'source_locus_domains': source_locus_domains,
        'declared_admission_registry': explicit, 'address_admission_status': admission,
        'edge_choice_records': tuple(choice_records),
        'incompatible_edge_choices': tuple(record for record in choice_records if record[2]),
        'raw_global_records': raw_records, 'admitted_global_records': admitted_records,
        'global_admission_records': tuple(admission_records),
        'locus_excluded_global_records': tuple(excluded_records),
        'admission_unresolved_global_records': tuple(unresolved_records),
        'raw_assignment_inverse_fibers': raw_assignment_fibers,
        'admitted_assignment_inverse_fibers': admitted_assignment_fibers,
        'raw_component_projections': raw_returns[0],
        'raw_component_inverse_fibers': raw_returns[1],
        'raw_edge_projections': raw_returns[2], 'raw_edge_inverse_fibers': raw_returns[3],
        'admitted_component_projections': admitted_returns[0],
        'admitted_component_inverse_fibers': admitted_returns[1],
        'admitted_edge_projections': admitted_returns[2],
        'admitted_edge_inverse_fibers': admitted_returns[3],
        'local_edge_admission_records': local_admission,
        'local_coordinate_projection_inverse_fibers': tuple(local_projections),
        'pairwise_edge_join_records': tuple(pairwise_joins),
        'pairwise_incompatible_edge_choices': tuple(pairwise_conflicts),
        'pairwise_raw_global_extension_fibers': tuple(pairwise_extension_fibers),
        'pairwise_admitted_global_extension_fibers': tuple(pairwise_admitted_extension_fibers),
        'raw_globally_unextendable_edge_witnesses': tuple(
            (edge_name, tuple(witness for witness, fiber in fibers if not fiber))
            for edge_name, fibers in raw_returns[3]),
        'admitted_globally_unextendable_edge_witnesses': tuple(
            (edge_name, tuple(witness for witness, fiber in fibers if not fiber))
            for edge_name, fibers in admitted_returns[3]),
        'all_edges_nonempty': all(records for _, _, records in edges),
        'all_pairwise_edge_joins_nonempty': all(records for _, records in pairwise_joins),
        'raw_whole_nonempty': bool(raw_records),
        'admitted_whole_nonempty': bool(admitted_records),
        'counts': {
            'components': len(components), 'edges': len(edges),
            'edge_witness_choices': len(choice_records),
            'incompatible_edge_witness_choices': sum(bool(record[2]) for record in choice_records),
            'raw_global_witnesses': len(raw_records),
            'raw_global_assignments': len(raw_assignment_fibers),
            'admitted_global_witnesses': len(admitted_records),
            'admitted_global_assignments': len(admitted_assignment_fibers),
            'locus_excluded_global_witnesses': len(excluded_records),
            'admission_unresolved_global_witnesses': len(unresolved_records),
        },
    }


def assemble_composite_equipoise_scene(components, witness_relations=()):
    """Assemble tagged atomic scenes and their actual cross-witness relations.

    A component is ``(name, equipoise_scene)``.  Equal raw source values in
    different components remain different occurrences because every inclusion
    is tagged.  An indexed witness relation is
    ``(name,component_names,records)``; each record is
    ``(witness,endpoint_0,...,endpoint_n)`` in that component order. An endpoint
    explicitly names its local carrier as ``('source',x)`` or
    ``(('internal-contact',carrier_name),kappa)`` or
    ``(('overlay-job',overlay_name),(source,question))``.
    Binary relations use the same indexed form with two component names.
    ``tagged_addressed_carrier`` contains every addressed source, internal
    contact and overlay occurrence. ``tagged_component_carrier`` is retained
    as a compatibility alias for that same carrier.
    """
    components = tuple((name,scene) for name,scene in components)
    names = tuple(name for name,_ in components)
    if len(components) < 2 or len(set(names)) != len(names) or \
       any(scene.get('kind') != 'equipoise_scene' or
           scene.get('scene_kind') != 'atomic_equipoise_scene'
           for _,scene in components):
        raise ValueError(
            'Composite requires at least two distinctly named atomic scenes')
    scenes = dict(components)
    domains = {name:tuple(scene['sources']) for name,scene in components}
    addressed = {name:_scene_addressed_occurrences(scene,name)
                 for name,scene in components}
    addressed_keys = {}
    for name in names:
        try:
            addressed_keys[name] = {
                _typed_hash_key(address) for address in addressed[name]}
        except TypeError:
            addressed_keys[name] = None
    tagged_carrier = tuple(
        (name,'source',source) for name in names for source in domains[name])
    tagged_addressed_carrier = tuple(
        occurrence for name in names for occurrence in addressed[name])
    inclusions = tuple(
        (name,tuple((source,(name,'source',source))
                    for source in domains[name]))
        for name in names)
    projections = tuple(
        (name,tuple(((name,'source',source),source)
                    for source in domains[name]))
        for name in names)
    inverse_fibers = tuple(
        (name,tuple((source,((name,'source',source),))
                    for source in domains[name]))
        for name in names)
    addressed_inclusions = tuple(
        (name,tuple(((role,occurrence),address)
                    for address in addressed[name]
                    for _,role,occurrence in (address,)))
        for name in names)
    addressed_projections = tuple(
        (name,tuple((address,(role,occurrence))
                    for address in addressed[name]
                    for _,role,occurrence in (address,)))
        for name in names)
    addressed_projection_fibers = tuple(
        (name,tuple(((role,occurrence),(address,))
                    for address in addressed[name]
                    for _,role,occurrence in (address,)))
        for name in names)

    tagged_relations = []
    contracted_relations = []
    cross_witness_carrier = []
    cross_witness_projections = []
    cross_witness_projection_fibers = []
    normalized_relations = []
    relation_names = []
    for specification in witness_relations:
        specification = tuple(specification)
        if len(specification) != 3:
            raise ValueError(
                'Cross-witness relation needs name, components and records')
        relation_name,component_names,records = specification
        component_names = tuple(component_names)
        if relation_name in relation_names:
            raise ValueError('Cross-witness relation names must be distinct')
        relation_names.append(relation_name)
        if len(component_names) < 2 or \
           len(set(component_names)) != len(component_names) or \
           any(name not in scenes for name in component_names):
            raise ValueError(
                'Cross-witness relation needs distinct known components')
        records = tuple(tuple(record) for record in records)
        if any(len(record) != 1+len(component_names) for record in records):
            raise ValueError(
                'Cross-witness record arity must match its component family')
        _validated_source_identities(record[0] for record in records)
        addressed_records = []
        for record in records:
            endpoints = []
            for component_name,endpoint in zip(component_names,record[1:]):
                if type(endpoint) is not tuple or len(endpoint) != 2:
                    raise ValueError(
                        'Cross-witness endpoint must name its local carrier')
                role,occurrence = endpoint
                address = (component_name,role,occurrence)
                address_key_set = addressed_keys[component_name]
                if ((address_key_set is not None and
                     _typed_hash_key(address) not in address_key_set) or
                    (address_key_set is None and
                     not _typed_contains(address,addressed[component_name]))):
                    raise ValueError(
                        'Cross-witness endpoint lies outside its component carrier')
                endpoints.append(address)
            addressed_records.append((record[0],*endpoints))
        normalized_relations.append(
            (relation_name,component_names,tuple(addressed_records)))

    for relation_name,component_names,records in normalized_relations:
        tagged = tuple(
            ((relation_name,record[0]),
             tuple(record[1:]))
            for record in records)
        witness_occurrences = tuple(
            (relation_name,record[0]) for record in records)
        cross_witness_carrier.extend(witness_occurrences)
        boundary_projections = tuple(
            (component_name,
             tuple(((relation_name,record[0]),
                    record[1+component_index])
                   for record in records))
            for component_index,component_name in enumerate(component_names))
        cross_witness_projections.append(
            (relation_name,boundary_projections))
        component_projection_fibers = []
        for component_index,component_name in enumerate(component_names):
            endpoint_records = _contracted_witnesses(
                records,lambda record,index=component_index:record[1+index])
            try:
                endpoint_index = {
                    _typed_hash_key(endpoint):fiber
                    for endpoint,fiber in endpoint_records}
            except TypeError:
                endpoint_index = None
            def endpoint_witnesses(occurrence):
                if endpoint_index is not None:
                    fiber = endpoint_index.get(_typed_hash_key(occurrence),())
                else:
                    fiber = next((records for endpoint,records in
                                  endpoint_records
                                  if _typed_equal(endpoint,occurrence)),())
                return tuple((relation_name,record[0]) for record in fiber)
            component_projection_fibers.append((
                component_name,
                tuple((occurrence,endpoint_witnesses(occurrence))
                      for occurrence in addressed[component_name])))
        cross_witness_projection_fibers.append((
            relation_name,tuple(component_projection_fibers)))
        tagged_relations.append((relation_name,tagged))
        contracted_relations.append((
            relation_name,
            _contracted_witnesses(
                tagged,lambda record:record[1])))
    return {'kind':'composite_equipoise_scene','components':components,
            'normalized_witness_relations':tuple(normalized_relations),
            'tagged_source_carrier':tagged_carrier,
            'tagged_addressed_carrier':tagged_addressed_carrier,
            'tagged_component_carrier':tagged_addressed_carrier,
            'component_inclusions':inclusions,
            'component_projections':projections,
            'projection_inverse_fibers':inverse_fibers,
            'addressed_component_inclusions':addressed_inclusions,
            'addressed_component_projections':addressed_projections,
            'addressed_projection_inverse_fibers':
                addressed_projection_fibers,
            'cross_witness_carrier':tuple(cross_witness_carrier),
            'cross_witness_projections':tuple(cross_witness_projections),
            'cross_witness_projection_fibers':tuple(
                cross_witness_projection_fibers),
            'tagged_witness_relations':tuple(tagged_relations),
            'contracted_witness_relations':tuple(contracted_relations)}


def composite_witness_natural_join(composite, relation_names=None):
    """Join named witness relations on their shared addressed endpoints.

    The input is the normalized relation family returned by
    :func:`assemble_composite_equipoise_scene`.  One joined occurrence selects
    one indexed witness occurrence from every requested relation.  Whenever
    two selected relations name the same component, their complete addressed
    endpoints must agree under :func:`_typed_equal`; equal raw values in
    different local carriers therefore do not join accidentally.

    Parallel witnesses are not contracted out of ``join_records``.  The
    separate ``contracted_assignment_fibers`` records every joined occurrence
    behind each equal component assignment.  Relation- and component-side
    projection fibers include empty fibers, so an unattained join remains
    distinguishable from an omitted occurrence. This is the raw finite
    incidence join. Use :func:`finite_witnessed_scene_network` when component
    loci, unincident components and separately supplied non-source admission
    laws must participate in the returned whole.
    """
    if composite.get('kind') != 'composite_equipoise_scene':
        raise ValueError('Expected a composite Equipoise scene')
    normalized = tuple(composite['normalized_witness_relations'])
    available_names = tuple(name for name,_,_ in normalized)
    selected_names = (available_names if relation_names is None else
                      tuple(relation_names))
    if not selected_names:
        raise ValueError('Natural join needs at least one witness relation')
    if len(_typed_unique(selected_names)) != len(selected_names):
        raise ValueError('Natural join relation names must be distinct')

    selected_relations = []
    for selected_name in selected_names:
        matches = tuple(record for record in normalized
                        if _typed_equal(record[0],selected_name))
        if len(matches) != 1:
            raise ValueError('Unknown natural-join witness relation')
        selected_relations.append(matches[0])
    selected_relations = tuple(selected_relations)

    component_order = tuple(name for name,_ in composite['components'])
    used_components = tuple(
        name for name in component_order
        if any(name in component_names
               for _,component_names,_ in selected_relations))
    joined = []

    def extend(relation_index,selected_witnesses,assignments):
        if relation_index == len(selected_relations):
            assignment = tuple(
                next(endpoint for old_name,endpoint in assignments
                     if old_name == component_name)
                for component_name in used_components)
            join_occurrence = ('natural-join',tuple(selected_witnesses))
            joined.append((join_occurrence,tuple(selected_witnesses),assignment))
            return
        relation_name,component_names,records = selected_relations[relation_index]
        for record in records:
            candidate_assignments = list(assignments)
            for component_name,endpoint in zip(component_names,record[1:]):
                previous = next((old_endpoint for old_name,old_endpoint in
                                 candidate_assignments
                                 if old_name == component_name),None)
                if previous is not None:
                    if not _typed_equal(previous,endpoint):
                        break
                else:
                    candidate_assignments.append((component_name,endpoint))
            else:
                extend(relation_index+1,
                       selected_witnesses+((relation_name,record[0]),),
                       tuple(candidate_assignments))

    extend(0,(),())
    join_records = tuple(joined)
    join_occurrences = tuple(record[0] for record in join_records)
    selected_witness_occurrences = tuple(
        (record[0],record[1]) for record in join_records)
    component_assignments = tuple(
        (record[0],record[2]) for record in join_records)
    contracted_assignment_fibers = tuple(
        (assignment,tuple(record[0] for record in records))
        for assignment,records in _contracted_witnesses(
            join_records,lambda record:record[2]))

    relation_projection_fibers = []
    for relation_name,_,records in selected_relations:
        fibers = []
        for record in records:
            witness_occurrence = (relation_name,record[0])
            fibers.append((witness_occurrence,tuple(
                join_occurrence for join_occurrence,selection,_ in join_records
                if _typed_contains(witness_occurrence,selection))))
        relation_projection_fibers.append((relation_name,tuple(fibers)))

    addressed_by_component = tuple(
        (component_name,tuple(
            address for address in composite['tagged_addressed_carrier']
            if address[0] == component_name))
        for component_name in used_components)
    component_projection_fibers = []
    for component_index,(component_name,addresses) in enumerate(
            addressed_by_component):
        component_projection_fibers.append((component_name,tuple(
            (address,tuple(
                join_occurrence
                for join_occurrence,_,assignment in join_records
                if _typed_equal(assignment[component_index],address)))
            for address in addresses)))

    return {'kind':'composite_witness_natural_join',
            'composite_scene':composite,
            'selected_relation_names':selected_names,
            'used_components':used_components,
            'status':'attained' if join_records else 'empty',
            'attained':bool(join_records),
            'join_records':join_records,
            'join_occurrences':join_occurrences,
            'selected_witness_occurrences':selected_witness_occurrences,
            'component_assignments':component_assignments,
            'contracted_assignment_fibers':contracted_assignment_fibers,
            'relation_projection_fibers':tuple(relation_projection_fibers),
            'component_projection_fibers':tuple(
                component_projection_fibers)}


def composite_equipoise_projection(composite, component_name):
    """Return one atomic boundary and its exact tagged boundary relations.

    Source and addressed-occurrence inclusions are bijective because the
    component tag is retained.  Cross-witness occurrences remain a separate
    carrier; their possibly empty or multiple boundary-projection fibers are
    returned by the composite record rather than presented as inverses.
    """
    if composite.get('kind') != 'composite_equipoise_scene':
        raise ValueError('Expected a composite Equipoise scene')
    scenes = dict(composite['components'])
    if component_name not in scenes:
        raise ValueError('Unknown composite component')
    return {'scene':scenes[component_name],
            'tagged_inclusion':dict(composite['component_inclusions'])[
                component_name],
            'tagged_projection':dict(composite['component_projections'])[
                component_name],
            'projection_inverse_fibers':dict(
                composite['projection_inverse_fibers'])[component_name],
            'addressed_tagged_inclusion':dict(
                composite['addressed_component_inclusions'])[component_name],
            'addressed_tagged_projection':dict(
                composite['addressed_component_projections'])[component_name],
            'addressed_projection_inverse_fibers':dict(
                composite['addressed_projection_inverse_fibers'])[
                    component_name]}


def composite_witness_scene(composite, relation_name, reader_bindings=(),
                            witness_overlays=(),
                            witness_overlay_addresses=()):
    """Return an atomic scene on one indexed cross-witness carrier.

    A reader binding is ``(output_name,component_name,local_carrier,reader)``.
    ``local_carrier`` is ``'source'``,
    ``('internal-contact',carrier_name)`` or
    ``('overlay-job',overlay_name)``.  Source and contact bindings pull back a
    named reader. Overlay-job bindings may pull back ``scene-source``,
    ``question``, ``status``, ``outcome`` or ``multiplicity`` from the exact
    decoded overlay record addressed by the endpoint. Internal-activity
    endpoints remain available through the automatic boundary-address readers,
    but this helper invents no semantic reader for them.
    Boundary-address readers for every participating component are retained.
    The witness identity stays in the atomic scene source address.  The joint
    reader is formed from the boundary and declared pulled readings, so
    parallel witnesses with the same returned coordinates occupy one
    non-singleton reader fiber.  Their exact identifiers remain in the scene
    source, boundary records and inverse fibers. ``witness_overlays`` uses the
    ordinary complete ``equipoise_scene`` overlay format and therefore
    addresses the relation-tagged witness occurrences themselves.  When an
    overlay context has a source-specific displayed address,
    ``witness_overlay_addresses`` supplies
    ``(overlay_name, ((source, context, displayed_address), ...))``.  It must
    cover exactly that overlay's source-context jobs.  The complete overlay
    remains executable for later overlay-job pulls while the separately typed
    address record preserves the displayed question occurrence.
    """
    if composite.get('kind') != 'composite_equipoise_scene':
        raise ValueError('Expected a composite Equipoise scene')
    relations = dict(composite['tagged_witness_relations'])
    normalized = {
        name:(components,records)
        for name,components,records in composite['normalized_witness_relations']}
    if relation_name not in relations or relation_name not in normalized:
        raise ValueError('Unknown composite witness relation')
    component_names,_ = normalized[relation_name]
    scenes = dict(composite['components'])
    relation = relations[relation_name]
    witnesses = tuple(witness for witness,_ in relation)
    endpoint_tables = {
        component_name:{witness:endpoints[index]
                        for witness,endpoints in relation}
        for index,component_name in enumerate(component_names)}

    bindings = tuple(tuple(binding) for binding in reader_bindings)
    if any(len(binding) != 4 for binding in bindings):
        raise ValueError(
            'Witness reader binding needs output, component, carrier and reader')
    output_names = tuple(binding[0] for binding in bindings)
    reserved = {
        'boundary:'+component_name for component_name in component_names}
    if len(set(output_names)) != len(output_names) or reserved & set(output_names):
        raise ValueError('Witness reader output names must be distinct')

    pulled_readers = {}
    for output_name,component_name,local_carrier,reader_name in bindings:
        if component_name not in component_names:
            raise ValueError('Witness reader component does not participate')
        scene = scenes[component_name]
        table = None
        overlay_value = None
        if local_carrier == 'source':
            tables = {name:dict(records)
                      for name,records in scene['reader_tables']}
        elif (type(local_carrier) is tuple and
              len(local_carrier) == 2 and
              local_carrier[0] == 'internal-contact'):
            carrier_name = local_carrier[1]
            contacts = dict(scene['internal_contacts'])
            if carrier_name not in contacts:
                raise ValueError('Unknown internal-contact carrier')
            record = contacts[carrier_name]
            tables = {name:dict(records)
                      for name,records in record['reader_tables']}
            tables['scene-placement'] = dict(record['placement'])
        elif (type(local_carrier) is tuple and
              len(local_carrier) == 2 and
              local_carrier[0] == 'overlay-job'):
            overlay_name = local_carrier[1]
            overlays = dict(scene['overlays'])
            if overlay_name not in overlays:
                raise ValueError('Unknown overlay-job carrier')
            decoded = overlays[overlay_name]
            overlay_records = tuple(
                ((source,question),(source,question,outcome,multiplicity))
                for source,question,outcome,multiplicity in decoded['records'])
            def overlay_value(occurrence):
                source,question,outcome,multiplicity = _typed_pair_lookup(
                    occurrence,overlay_records)
                values = {
                    'scene-source':source,
                    'question':question,
                    'status':outcome[0],
                    'outcome':outcome,
                    'multiplicity':multiplicity}
                if reader_name not in values:
                    raise ValueError('Unknown reader on the selected overlay-job carrier')
                return values[reader_name]
        else:
            raise ValueError(
                'Witness reader must name source, contact or overlay-job carrier')
        if overlay_value is None:
            if reader_name not in tables:
                raise ValueError('Unknown reader on the selected component carrier')
            table = tables[reader_name]
        values = {}
        for witness,address in endpoint_tables[component_name].items():
            _,role,occurrence = address
            if not _typed_equal(role,local_carrier):
                raise ValueError(
                    'Witness endpoint does not use the selected reader carrier')
            try:
                values[witness] = (overlay_value(occurrence)
                                   if overlay_value is not None else
                                   table[occurrence])
            except (KeyError,ValueError):
                raise ValueError(
                    'Witness endpoint does not use the selected reader carrier')
        pulled_readers[output_name] = values

    witness_readers = {
        **{'boundary:'+component_name:endpoint_tables[component_name]
           for component_name in component_names},
        **pulled_readers}
    witness_joint = tuple(
        tuple(table[witness] for table in witness_readers.values())
        for witness in witnesses)
    scene = equipoise_scene(
        witnesses,witness_readers,_typed_unique(witness_joint),
        overlays=witness_overlays)
    overlay_results = dict(scene['overlays'])
    overlay_address_results = []
    overlay_address_names = []
    for address_specification in witness_overlay_addresses:
        address_specification = tuple(address_specification)
        if len(address_specification) != 2:
            raise ValueError(
                'Expected overlay name and addressed source-context records')
        overlay_name,address_records = address_specification
        if overlay_name in overlay_address_names or \
           overlay_name not in overlay_results:
            raise ValueError('Addressed overlay name is duplicated or unknown')
        address_records = tuple(tuple(record) for record in address_records)
        if any(len(record) != 3 for record in address_records):
            raise ValueError(
                'Expected overlay source, context and displayed address')
        decoded = overlay_results[overlay_name]
        overlay_jobs = tuple(
            (source,context) for source,context,_,_ in decoded['records'])
        addressed_jobs = tuple(
            (source,context) for source,context,_ in address_records)
        if (len(_typed_unique(addressed_jobs)) != len(addressed_jobs) or
                not _typed_same_family(addressed_jobs,overlay_jobs)):
            raise ValueError(
                'Addressed overlay records must cover its exact job carrier')
        overlay_address_names.append(overlay_name)
        overlay_address_results.append((overlay_name,address_records))

    reader_inverse_fibers = tuple(
        (name,_classes(witnesses,table))
        for name,table in witness_readers.items())
    return {
        'kind':'composite_witness_scene','composite_scene':composite,
        'relation_name':relation_name,'scene':scene,
        'reader_bindings':bindings,
        'addressed_witness_overlays':scene['overlays'],
        'addressed_witness_overlay_integers':scene['overlay_integers'],
        'addressed_witness_overlay_addresses':tuple(
            overlay_address_results),
        'boundary_endpoint_records':tuple(
            (witness,tuple(endpoint_tables[name][witness]
                           for name in component_names))
            for witness in witnesses),
        'boundary_projection_fibers':dict(
            composite['cross_witness_projection_fibers'])[relation_name],
        'reader_inverse_fibers':reader_inverse_fibers}


def blank_to_qstar_specialization(blank_scene, qstar_record):
    """Return the witnessed singleton-blank specialization in one Q-star row.

    The blank source supplies its ordered scene word, marked slot and grouped
    eight-coordinate reader.  Those retained values derive the addressed
    Q-star source ``(len(word), slot)``.  The supplied Q-star record contributes
    its complete varying-extent source carrier and addressed reader/value
    occurrences.  One explicit incidence witness relates the two source carriers;
    eight ``cross_source_intertwiner`` records then compare the named
    coordinate bindings without identifying either carrier.
    """
    if (blank_scene.get('kind') != 'equipoise_scene' or
            blank_scene.get('scene_kind') != 'atomic_equipoise_scene'):
        raise ValueError('Blank specialization requires an atomic Equipoise scene')
    if qstar_record.get('kind') != 'marked_position_reversal_cascade':
        raise ValueError('Blank specialization requires a marked-position Q-star record')
    blank_sources = tuple(blank_scene['sources'])
    if len(blank_sources) != 1:
        raise ValueError('Blank specialization requires one source occurrence')
    omega = blank_sources[0]
    blank_tables = {
        name:dict(records) for name,records in blank_scene['reader_tables']}
    required_blank = {
        'scene-word','blank-slot','situated-numerical-family'}
    if not required_blank <= set(blank_tables):
        raise ValueError('Blank scene lacks its word, slot or grouped coordinates')
    word = tuple(blank_tables['scene-word'][omega])
    slot = blank_tables['blank-slot'][omega]
    if type(slot) is not int or not 0 <= slot < len(word):
        raise ValueError('Blank slot must address its retained ordered word')
    q_source = (len(word),slot)
    q_scene = qstar_record['scene']
    q_sources = tuple(q_scene['sources'])
    if not _typed_contains(q_source,q_sources):
        raise ValueError('Derived blank address is absent from the Q-star scene')
    q_tables = {name:dict(records) for name,records in q_scene['reader_tables']}
    bindings = (
        ('Cardinal','Cardinal'),('Ordinal','Ordinal-record'),
        ('Nominal','Nominal'),('Natural','Natural'),
        ('Rational','Rational'),('Integral','Integral'),
        ('Fractional','Fractional'),
        ('Decimal','Decimal'))
    grouped = dict(blank_tables['situated-numerical-family'][omega])
    if set(grouped) != {left for left,_ in bindings} or \
       any(right not in q_tables for _,right in bindings):
        raise ValueError('Blank and Q-star coordinate catalogues do not match')
    incidence_witness = ('blank-to-qstar-witness',omega,q_source)
    witness_relation = ((incidence_witness,omega,q_source),)
    q_value_occurrences = {
        (record[1],record[3]):record[0]
        for record in qstar_record['reader_value_witness_records']}
    q_canonical_links = dict(
        qstar_record.get('reader_value_canonical_links',()))
    if set(q_canonical_links) != {right for _,right in bindings}:
        raise ValueError(
            'Q-star specialization requires every canonical reader-value link')
    coordinate_records = []
    for left_name,right_name in bindings:
        left_table = {omega:grouped[left_name]}
        right_table = q_tables[right_name]
        intertwiner = cross_source_intertwiner(
            blank_sources,q_sources,left_table,right_table,witness_relation)
        left_value = grouped[left_name]
        right_value = right_table[q_source]
        if not _typed_equal(left_value,right_value):
            raise ValueError(
                'Blank and Q-star coordinates disagree at the derived source')
        coordinate_occurrence = q_value_occurrences[(right_name,q_source)]
        canonical_link_matches = tuple(
            record for record in
                q_canonical_links[right_name]['link_records']
            if (_typed_equal(record[1],q_source) and
                _typed_equal(record[3],coordinate_occurrence)))
        if len(canonical_link_matches) != 1:
            raise ValueError(
                'A Q-star coordinate needs one canonical reader-value link')
        canonical_link = canonical_link_matches[0]
        target_fiber = next(
            members for value,members in _classes(q_sources,right_table)
            if _typed_equal(value,right_value))
        coordinate_records.append((
            left_name,right_name,left_value,right_value,
            coordinate_occurrence,target_fiber,intertwiner,
            canonical_link[0],canonical_link[5],canonical_link[6]))
    value_context_record = qstar_record.get('reader_value_context')
    if (not isinstance(value_context_record,dict) or
            value_context_record.get('parent_scene') is not q_scene):
        raise ValueError(
            'Q-star specialization requires its addressed value contexts')
    value_contexts = tuple(value_context_record['context_records'])
    coordinate_value_context_relation = []
    for record in coordinate_records:
        (left_name,right_name,_,right_value,coordinate_occurrence,_,_,
         canonical_link_witness,canonical_graph_witness,
         canonical_value_occurrence) = record
        matching_recoveries = tuple(
            recovery for recovery in q_canonical_links[right_name][
                'context_recovery_records']
            if (_typed_equal(
                    recovery[1],
                    ('canonical-value-boundary','source',
                     canonical_value_occurrence)) and
                _typed_contains(canonical_link_witness,recovery[2])))
        if len(matching_recoveries) != 1:
            raise ValueError(
                'A Q-star coordinate must select one canonically joined value context')
        context = matching_recoveries[0][0]
        if not any(
                _typed_equal(candidate_context,context) and
                _typed_equal(name,right_name) and
                _typed_equal(value,right_value) and
                _typed_contains((q_source,coordinate_occurrence),ordinal_members)
                for candidate_context,name,value,ordinal_members,_,_ in
                value_contexts):
            raise ValueError(
                'Canonical Q-star context disagrees with its secondary context')
        coordinate_value_context_relation.append((
            ('blank-qstar-value-context-witness',incidence_witness,left_name),
            incidence_witness,coordinate_occurrence,context,
            canonical_link_witness,canonical_graph_witness,
            canonical_value_occurrence))
    coordinate_value_context_relation = tuple(
        coordinate_value_context_relation)
    coordinate_value_context_projection_fibers = (
        ('incidence-witness',_contracted_witnesses(
            coordinate_value_context_relation,lambda record:record[1])),
        ('qstar-coordinate-occurrence',_contracted_witnesses(
            coordinate_value_context_relation,lambda record:record[2])),
        ('qstar-value-context',_contracted_witnesses(
            coordinate_value_context_relation,lambda record:record[3])),
        ('canonical-reader-value-link',_contracted_witnesses(
            coordinate_value_context_relation,lambda record:record[4])),
        ('canonical-reader-graph',_contracted_witnesses(
            coordinate_value_context_relation,lambda record:record[5])),
        ('canonical-value-boundary',_contracted_witnesses(
            coordinate_value_context_relation,lambda record:record[6])))
    source_projection_fibers = (
        ('blank-source',_contracted_witnesses(
            witness_relation,lambda record:record[1])),
        ('qstar-source',_contracted_witnesses(
            witness_relation,lambda record:record[2])))
    return {
        'kind':'blank_to_qstar_specialization',
        'blank_scene':blank_scene,'qstar_record':qstar_record,
        'qstar_scene':q_scene,'blank_source':omega,
        'qstar_source':q_source,'coordinate_bindings':bindings,
        'incidence_witness':incidence_witness,
        'witness_relation':witness_relation,
        'source_occurrence_projection':((incidence_witness,(omega,q_source)),),
        'source_projection_fibers':source_projection_fibers,
        'coordinate_records':tuple(coordinate_records),
        'coordinate_value_context_relation':
            coordinate_value_context_relation,
        'coordinate_value_context_projection_fibers':
            coordinate_value_context_projection_fibers}


def assemble_equipoise_packet(table_scene, blank_scene,
                              first_rows, remainder_rows,
                              contact_carrier_name,
                              contact_to_row_relation,
                              continuation_overlay,
                              continuation_question,
                              transfinite_row,
                              witness_application_records=(),
                              blank_qstar_specialization=None):
    """Return one packet assembly around two tagged boundary scenes.

    ``first_rows`` and ``remainder_rows`` must be the ordered 8+3 partition of
    the table-scene occurrences.  ``contact_to_row_relation`` consists of
    ``(witness, contact, row)`` occurrences from the named blank-scene contact
    carrier into the first part.  Its contracted contact-row pairs form a
    bijection; parallel witnesses behind any pair remain parallel and their
    multiplicities are returned explicitly.

    The tagged table and blank carriers remain distinct inside the composite;
    its named boundary projections return the original scene objects exactly.
    The scene arguments are complete outputs of ``equipoise_scene``.  The named
    blank-scene overlay must contain the supplied question as an open job.
    ``witness_application_records`` may contain
    ``(witness, question, status, value)`` records on the contact-to-row
    witness carrier. They become the named ``App_packet`` overlay on the actual
    relation-tagged contact-to-row witness scene rather than a side record on
    raw witness identifiers.  Source-specific displayed questions are factored
    into the complete witness-by-column overlay contexts and a validated
    source-context-to-displayed-question address relation, so every one of the
    24 jobs keeps its full table address without creating a 192-slot Cartesian
    overlay.  When ``blank_qstar_specialization`` is supplied, every attained
    Numerical payload is derived through that exact blank-to-Q-star witness.
    The packet also returns one joined application scene whose occurrences
    retain the incidence witness, both source carriers, blank contact and
    placement, contact-to-row witness, addressed Q-star coordinate occurrence,
    application job and the complete five-cell table row.  Its first-three-row
    restriction retains all three application witnesses on each whole row.
    Neither atomic boundary component is changed.
    ``transfinite_row`` is the remainder occurrence whose ``Vector Address``
    reading is ``++++``; it is retained separately from each
    ``(blank_source, continuation_question)`` job occurrence.
    ``equipoise_packet_projection`` returns either input scene object itself,
    so this assembly neither merges nor replaces either boundary domain.
    """
    if (table_scene.get('kind') != 'equipoise_scene' or
        table_scene.get('scene_kind') != 'atomic_equipoise_scene' or
        blank_scene.get('kind') != 'equipoise_scene' or
        blank_scene.get('scene_kind') != 'atomic_equipoise_scene'):
        raise ValueError('Packet assembly requires two equipoise scenes')
    if table_scene is blank_scene:
        raise ValueError('Table and blank scenes must remain distinct')

    table_sources = tuple(table_scene['sources'])
    blank_sources = tuple(blank_scene['sources'])
    if blank_qstar_specialization is not None:
        if (blank_qstar_specialization.get('kind') !=
                'blank_to_qstar_specialization' or
                blank_qstar_specialization.get('blank_scene') is not
                blank_scene or
                not _typed_contains(
                    blank_qstar_specialization.get('blank_source'),
                    blank_sources)):
            raise ValueError(
                'Packet Q-star specialization must originate at its blank scene')
    first_rows = tuple(first_rows)
    remainder_rows = tuple(remainder_rows)
    if (len(first_rows) != 8 or len(remainder_rows) != 3 or
            not _typed_equal(first_rows+remainder_rows,table_sources)):
        raise ValueError('Expected the exact ordered 8+3 table partition')
    scoped_remainder = not_within(table_sources,first_rows)
    scoped_recomposition = first_rows+scoped_remainder
    if set(first_rows) & set(scoped_remainder) or \
       not _typed_equal(scoped_remainder,remainder_rows) or \
       not _typed_equal(scoped_recomposition,table_sources):
        raise ValueError('Scoped complement and recomposition must return table')
    if not _typed_contains(transfinite_row,remainder_rows):
        raise ValueError('Transfinite row must occur in the table remainder')
    table_reader_tables = {
        name:dict(records) for name,records in table_scene['reader_tables']}
    if 'Vector Address' not in table_reader_tables or \
       table_reader_tables['Vector Address'].get(transfinite_row) != '++++':
        raise ValueError('Transfinite row must have Vector Address ++++')

    contact_carriers = dict(blank_scene['internal_contacts'])
    if contact_carrier_name not in contact_carriers:
        raise ValueError('Unknown blank-scene contact carrier')
    contacts = tuple(contact_carriers[contact_carrier_name]['contacts'])
    relation = tuple(tuple(record) for record in contact_to_row_relation)
    if any(len(record) != 3 for record in relation):
        raise ValueError('Expected witness, contact and table-row occurrences')
    _validated_source_identities(witness for witness,_,_ in relation)
    if (not _typed_same_family(
            _typed_unique(contact for _,contact,_ in relation),contacts) or
       not _typed_same_family(
           _typed_unique(row for _,_,row in relation),first_rows) or
       any(not _typed_contains(contact,contacts) or
           not _typed_contains(row,first_rows)
           for _,contact,row in relation)):
        raise ValueError('Contact-to-row relation must cover the named carrier')

    pair_order = []
    for _,contact,row in relation:
        pair = (contact,row)
        if not _typed_contains(pair,pair_order):
            pair_order.append(pair)
    if len(pair_order) != len(contacts) or \
       len({contact for contact,_ in pair_order}) != len(contacts) or \
       len({row for _,row in pair_order}) != len(first_rows):
        raise ValueError(
            'Contracted contact-to-row relation must be a bijection')
    contracted_witnesses = tuple(
        (pair,tuple(witness for witness,contact,row in relation
                    if _typed_equal((contact,row),pair)))
        for pair in pair_order)
    multiplicities = tuple(
        (pair,len(witnesses)) for pair,witnesses in contracted_witnesses)

    relation_witnesses = tuple(witness for witness,_,_ in relation)
    witness_rows = {witness:row for witness,_,row in relation}
    witness_contacts = {witness:contact for witness,contact,_ in relation}
    contact_placements = dict(
        contact_carriers[contact_carrier_name]['placement'])
    specialization_coordinates = (
        {} if blank_qstar_specialization is None else
        {record[0]:record for record in
         blank_qstar_specialization['coordinate_records']})
    application_columns = {
        'Physical':'Physical Field Node',
        'Numerical':'Numerical State Node',
        'Suffix':'Continuous Wave Suffix'}
    if any(name not in table_reader_tables
           for name in ('Vector Address',*application_columns.values())):
        raise ValueError(
            'Packet application columns must occur in the table scene')
    application_responses = []
    application_pairs = []
    application_contexts = []
    for record in witness_application_records:
        record = tuple(record)
        if len(record) != 4:
            raise ValueError(
                'Expected witness, application question, status and value')
        witness,question,status,value = record
        pair = (witness,question)
        if (not _typed_contains(witness,relation_witnesses) or
                _typed_contains(pair,application_pairs)):
            raise ValueError(
                'Witness application is duplicated or outside the relation')
        if type(question) is not tuple or len(question) != 3:
            raise ValueError(
                'Packet applications require an exact addressed column question')
        address,column,displayed_cell = question
        if column not in application_columns:
            raise ValueError('Packet application names an unknown column')
        row = witness_rows[witness]
        if (not _typed_equal(
                address,table_reader_tables['Vector Address'][row]) or
            not _typed_equal(
                displayed_cell,
                table_reader_tables[application_columns[column]][row])):
            raise ValueError(
                'Packet application question disagrees with its witnessed row')
        if status not in ('attained','open','unattained') or \
           status == 'open' and value is not None:
            raise ValueError('Witness application status/value is invalid')
        if status == 'attained' and column == 'Numerical':
            if blank_qstar_specialization is None:
                raise ValueError(
                    'Attained Numerical applications require the blank Q-star incidence')
            if displayed_cell not in specialization_coordinates:
                raise ValueError(
                    'Numerical application is absent from the Q-star incidence')
            canonical_value = (
                'blank-qstar-application-witness',witness,'Numerical')
            if value is not None and not _typed_equal(value,canonical_value):
                raise ValueError(
                    'Numerical application value disagrees with its Q-star incidence')
            value = canonical_value
        elif status != 'open' and value is None:
            raise ValueError('Witness application status/value is invalid')
        application_responses.append((witness,question,status,value))
        application_pairs.append(pair)
        context = ('packet-application',column)
        if not _typed_contains(context,application_contexts):
            application_contexts.append(context)
    if application_responses:
        if not _typed_same_family(
                _typed_unique(record[0] for record in application_responses),
                relation_witnesses):
            raise ValueError(
                'Witness applications must address every relation witness')
        for witness in relation_witnesses:
            columns = tuple(
                question[1] for old,question,_,_ in application_responses
                if _typed_equal(old,witness))
            if (len(columns) != len(application_columns) or
                    not _typed_same_family(columns,application_columns)):
                raise ValueError(
                    'Every relation witness requires Physical, Numerical and Suffix applications')

    overlays = dict(blank_scene['overlays'])
    if continuation_overlay not in overlays:
        raise ValueError('Unknown blank-scene continuation overlay')
    continuation_records = tuple(
        record for record in overlays[continuation_overlay]['records']
        if _typed_equal(record[1],continuation_question))
    if not continuation_records or \
       any(not _typed_equal(outcome,('open',))
           for _,_,outcome,_ in continuation_records) or \
       not _typed_same_family(
           (source for source,_,_,_ in continuation_records),blank_sources):
        raise ValueError('Blank-scene continuation must be open at every source')
    continuation_jobs = tuple(
        (source,continuation_question)
        for source,_,_,_ in continuation_records)
    if _typed_contains(transfinite_row,continuation_jobs) or \
       _typed_contains(transfinite_row,blank_sources):
        raise ValueError('Transfinite table row and continuation job must differ')

    composite_relation = tuple(
        (witness,(('internal-contact',contact_carrier_name),contact),
         ('source',row))
        for witness,contact,row in relation)
    composite = assemble_composite_equipoise_scene(
        (('table-scene',table_scene),('blank-scene',blank_scene)),
        (('contact-to-row',('blank-scene','table-scene'),
          composite_relation),))
    contact_reader_names = tuple(
        name for name,_ in contact_carriers[contact_carrier_name][
            'reader_tables'])
    table_reader_names = tuple(name for name,_ in table_scene['reader_tables'])
    tagged_application_responses = tuple(
        (('contact-to-row',witness),
         ('packet-application',question[1]),status,value)
        for witness,question,status,value in application_responses)
    tagged_application_addresses = tuple(
        (('contact-to-row',witness),
         ('packet-application',question[1]),question)
        for witness,question,_,_ in application_responses)
    witness_overlays = (() if not tagged_application_responses else (
        ('App_packet',tuple(application_contexts),
         tagged_application_responses),))
    witness_overlay_addresses = (() if not tagged_application_responses else (
        ('App_packet',tagged_application_addresses),))
    contact_to_row_witness_scene = composite_witness_scene(
        composite,'contact-to-row',(
            *tuple(('blank:'+name,'blank-scene',
                    ('internal-contact',contact_carrier_name),name)
                   for name in contact_reader_names),
            *tuple(('table:'+name,'table-scene','source',name)
                   for name in table_reader_names)),
        witness_overlays=witness_overlays,
        witness_overlay_addresses=witness_overlay_addresses)
    application_overlay = (dict(contact_to_row_witness_scene[
        'addressed_witness_overlays']).get('App_packet'))
    application_integer = (dict(contact_to_row_witness_scene[
        'addressed_witness_overlay_integers']).get('App_packet'))
    blank_qstar_application_join_records = ()
    blank_qstar_application_join_scene = None
    blank_qstar_application_projection_fibers = ()
    blank_qstar_first_three_scene = None
    blank_qstar_application_value_context_relation = ()
    blank_qstar_application_value_context_projection_fibers = ()
    blank_qstar_first_three_value_context_relation = ()
    if blank_qstar_specialization is not None and application_responses:
        join_records = []
        for witness,question,status,value in application_responses:
            contact = witness_contacts[witness]
            row = witness_rows[witness]
            numerical_name = table_reader_tables[
                'Numerical State Node'][row]
            if numerical_name not in specialization_coordinates:
                raise ValueError(
                    'Joined table row has no Q-star coordinate occurrence')
            coordinate_record = specialization_coordinates[numerical_name]
            q_coordinate_occurrence = coordinate_record[4]
            join_witness = (
                'blank-qstar-application-witness',witness,question[1])
            join_records.append((
                join_witness,
                blank_qstar_specialization['incidence_witness'],
                blank_qstar_specialization['blank_source'],
                blank_qstar_specialization['qstar_source'],
                contact,contact_placements[contact],witness,
                q_coordinate_occurrence,
                ('App_packet',('contact-to-row',witness),
                 ('packet-application',question[1]),status,value),
                row,
                tuple(table_reader_tables[name][row]
                      for name in table_reader_names),
                question[0],question[1],question[2]))
        blank_qstar_application_join_records = tuple(join_records)
        join_sources = tuple(record[0] for record in join_records)
        join_names = (
            'incidence-witness','blank-source','qstar-source','blank-contact',
            'blank-placement','contact-to-row-witness',
            'qstar-coordinate-occurrence','application-job','table-row',
            'table-row-record','vector-address','application-column',
            'displayed-cell')
        join_readers = {
            name:{record[0]:record[index]
                  for record in blank_qstar_application_join_records}
            for index,name in enumerate(join_names,start=1)}
        join_joint = tuple(
            tuple(table[source] for table in join_readers.values())
            for source in join_sources)
        blank_qstar_application_join_scene = equipoise_scene(
            join_sources,join_readers,join_joint)
        blank_qstar_application_projection_fibers = tuple(
            (name,_classes(join_sources,table))
            for name,table in join_readers.items())
        context_by_coordinate = {
            record[2]:record[3] for record in
            blank_qstar_specialization[
                'coordinate_value_context_relation']}
        if (len(context_by_coordinate) !=
                len(blank_qstar_specialization[
                    'coordinate_value_context_relation'])):
            raise ValueError(
                'Q-star coordinate occurrences must select unique value contexts')
        blank_qstar_application_value_context_relation = tuple(
            (('blank-qstar-application-value-context',record[0]),
             record[0],record[7],context_by_coordinate[record[7]])
            for record in blank_qstar_application_join_records)
        blank_qstar_application_value_context_projection_fibers = (
            ('application-occurrence',_contracted_witnesses(
                blank_qstar_application_value_context_relation,
                lambda record:record[1])),
            ('qstar-coordinate-occurrence',_contracted_witnesses(
                blank_qstar_application_value_context_relation,
                lambda record:record[2])),
            ('qstar-value-context',_contracted_witnesses(
                blank_qstar_application_value_context_relation,
                lambda record:record[3])))
        first_three_sources = tuple(
            record[0] for record in blank_qstar_application_join_records
            if _typed_contains(record[9],first_rows[:3]))
        blank_qstar_first_three_scene = restrict_equipoise_scene(
            blank_qstar_application_join_scene,first_three_sources)
        blank_qstar_first_three_value_context_relation = tuple(
            record for record in
            blank_qstar_application_value_context_relation
            if _typed_contains(record[1],first_three_sources))
    return {
        'kind':'equipoise_packet_assembly',
        'boundary_composite_kind':composite['kind'],
        'composite_scene':composite,
        'scenes':(('table-scene',table_scene),('blank-scene',blank_scene)),
        'scene_domains':(('table-scene',table_sources),
                         ('blank-scene',blank_sources)),
        'table_partition':(('K8',first_rows),
                           ('Kremainder',remainder_rows),
                           ('Ktab',table_sources)),
        # These are operations on the table-occurrence carrier.  They are not
        # the displayed NOT and OR values of rows 8 and 9.
        'scoped_partition_audit':{
            'scope':'table-occurrence-carrier',
            'included':first_rows,
            'typed_not_remainder':scoped_remainder,
            'scoped_union':scoped_recomposition,
            'declared_whole':table_sources},
        'contact_carrier_name':contact_carrier_name,
        'contact_to_row_relation':relation,
        'contracted_contact_to_row_witnesses':contracted_witnesses,
        'contact_to_row_multiplicities':multiplicities,
        'contact_to_row_witness_scene':contact_to_row_witness_scene,
        'blank_to_qstar_specialization':blank_qstar_specialization,
        'blank_qstar_application_join_records':
            blank_qstar_application_join_records,
        'blank_qstar_application_join_scene':
            blank_qstar_application_join_scene,
        'blank_qstar_application_projection_fibers':
            blank_qstar_application_projection_fibers,
        'blank_qstar_application_value_context_relation':
            blank_qstar_application_value_context_relation,
        'blank_qstar_application_value_context_projection_fibers':
            blank_qstar_application_value_context_projection_fibers,
        'blank_qstar_first_three_scene':blank_qstar_first_three_scene,
        'blank_qstar_first_three_value_context_relation':
            blank_qstar_first_three_value_context_relation,
        'witness_application_overlay_name':(
            'App_packet' if application_overlay is not None else None),
        'witness_application_overlay':application_overlay,
        'witness_application_integer':application_integer,
        'witness_application_addressed_questions':(
            dict(contact_to_row_witness_scene[
                'addressed_witness_overlay_addresses']).get('App_packet')),
        'blank_continuation':{
            'overlay':continuation_overlay,
            'question':continuation_question,
            'records':continuation_records,
            'job_occurrences':continuation_jobs,
            'status':'open'},
        'transfinite_table_row':transfinite_row,
        'tagged_distinguished_occurrences':(
            ('table-scene','source',transfinite_row),
            *(('blank-scene',('overlay-job',continuation_overlay),job)
              for job in continuation_jobs))}


def equipoise_packet_projection(packet, scene_name):
    """Return one original named scene from an equipoise packet assembly."""
    if packet.get('kind') != 'equipoise_packet_assembly':
        raise ValueError('Expected an equipoise packet assembly')
    scenes = dict(packet['scenes'])
    if scene_name not in scenes:
        raise ValueError('Unknown packet scene tag')
    return scenes[scene_name]


def ordered_occurrence_embeddings(pattern, occurrence):
    """Return every order-preserving literal embedding with its multiplicity.

    This is only a glyph/term occurrence relation.  It supplies no semantic
    expansion, inserted symbol or equality between the surrounding sources.
    """
    pattern,occurrence = tuple(pattern),tuple(occurrence)
    embeddings = tuple(indices for indices in combinations(range(len(occurrence)),
                                                             len(pattern))
                       if _typed_equal(
                           tuple(occurrence[i] for i in indices),pattern))
    return {'pattern':pattern,'occurrence':occurrence,
            'embeddings':embeddings,'multiplicity':len(embeddings)}


def reader_intertwiner(sources, left_reader, right_reader):
    """Compare two readings only through their complete common-source graph.

    ``contracted_witnesses`` records every occurrence behind each displayed
    pair, so contraction never silently turns repeated occurrences into one.
    The two descent fields state whether one displayed reading is a function
    of the other on this exact source relation.  Both descents existing is a
    bijection of attained reader images, not an identification of the sources.
    """
    sources,readers = _validated_readers(
        sources,{'left':left_reader,'right':right_reader})
    left,right = readers['left'],readers['right']
    graph = tuple((source,left[source],right[source]) for source in sources)
    contraction = _contracted_witnesses(graph,lambda row:(row[1],row[2]))
    left_fibers = _classes(sources,left)
    right_fibers = _classes(sources,right)

    def descend(fibers,table):
        answer = []
        for value,members in fibers:
            images = []
            for source in members:
                image = table[source]
                if not _typed_contains(image,images):
                    images.append(image)
            if len(images) != 1:
                return None
            answer.append((value,images[0]))
        return tuple(answer)

    right_from_left = descend(left_fibers,right)
    left_from_right = descend(right_fibers,left)
    return {'sources':sources,'graph':graph,
            'contracted_pairs':tuple(pair for pair,_ in contraction),
            'contracted_witnesses':contraction,
            'left_fibers':left_fibers,'right_fibers':right_fibers,
            'right_from_left':right_from_left,
            'left_from_right':left_from_right,
            'bijective_on_attained_images':right_from_left is not None and
                                             left_from_right is not None}


def compare_reader_actions(sources, left_reader, right_reader,
                           left_action, right_action):
    """Test operational equivalence across an attained-image intertwiner.

    Equal image cardinalities do not supply a value transport.  This routine
    first requires ``reader_intertwiner`` to return the exact bijection ``b``
    induced by equal common-source fibers.  Both supplied actions must then be
    total endomorphisms of their attained images.  For each left value ``y``
    it compares ``b(A_left(y))`` with ``A_right(b(y))``.

    A failure remains the ordered pair
    ``(transport-after-left-action, right-action-after-transport)``.  The
    order is part of the typed residual.  A codomain subtraction law, when
    supplied, can be applied afterward to this retained pair.
    """
    intertwiner = reader_intertwiner(sources,left_reader,right_reader)
    if not intertwiner['bijective_on_attained_images']:
        raise ValueError('Operational comparison requires an attained-image bijection')
    transport = tuple(intertwiner['right_from_left'])
    left_image = tuple(value for value,_ in transport)
    right_image = tuple(value for _,value in transport)
    action_message = 'Each action must cover its exact attained image'
    left_action = _typed_pair_registry(
        left_action,left_image,action_message)
    right_action = _typed_pair_registry(
        right_action,right_image,action_message)
    if any(not _typed_contains(value,left_image)
           for _,value in left_action) or \
       any(not _typed_contains(value,right_image)
           for _,value in right_action):
        raise ValueError('Each action must remain in its attained image')
    records = []
    ordered_residuals = []
    for value in left_image:
        transported_value = _typed_pair_lookup(value,transport)
        acted_value = _typed_pair_lookup(value,left_action)
        transport_after_action = _typed_pair_lookup(acted_value,transport)
        action_after_transport = _typed_pair_lookup(
            transported_value,right_action)
        matches = _typed_equal(transport_after_action,action_after_transport)
        records.append((value,transported_value,acted_value,
                        transport_after_action,action_after_transport,matches))
        if not matches:
            ordered_residuals.append(
                (value,(transport_after_action,action_after_transport)))
    return {'intertwiner':intertwiner,
            'value_transport':transport,
            'left_action':left_action,
            'right_action':right_action,
            'records':tuple(records),'commutes':not ordered_residuals,
            'ordered_residuals':tuple(ordered_residuals)}


def cross_source_intertwiner(left_sources, right_sources, left_reader,
                             right_reader, witness_relation=None):
    """Compare different source domains through an explicit witnessed relation.

    Each witness is ``(relation occurrence, left source, right source)``.  Equal
    labels or equal displayed values do not fabricate this relation.  Its
    source-pair contraction is the attained endpoint relation ``M``; its fiber
    retains all relation occurrences behind each endpoint pair.  The graph
    additionally carries both typed readings, and its displayed-value
    contraction retains all graph records behind each displayed pair.
    """
    left_sources,left_maps = _validated_readers(left_sources,{'left':left_reader})
    right_sources,right_maps = _validated_readers(right_sources,{'right':right_reader})
    if witness_relation is None:
        raise ValueError('A cross-source comparison requires an explicit witness relation')
    relation = tuple(tuple(record) for record in witness_relation)
    if any(len(record) != 3 for record in relation):
        raise ValueError('Expected relation occurrence, left source and right source')
    _validated_source_identities(record[0] for record in relation)
    if any(not _typed_contains(left,left_sources) or
           not _typed_contains(right,right_sources)
           for _,left,right in relation):
        raise ValueError('Witness relation lies outside a declared source domain')
    left,right = left_maps['left'],right_maps['right']
    source_contraction = _contracted_witnesses(
        relation,lambda row:(row[1],row[2]))
    graph = tuple((identity,l_source,r_source,left[l_source],right[r_source])
                  for identity,l_source,r_source in relation)
    contraction = _contracted_witnesses(graph,lambda row:(row[3],row[4]))
    return {'left_sources':left_sources,'right_sources':right_sources,
            'relation':relation,'graph':graph,
            'source_pair_image':tuple(pair for pair,_ in source_contraction),
            'source_pair_witnesses':source_contraction,
            'contracted_pairs':tuple(pair for pair,_ in contraction),
            'contracted_witnesses':contraction}


def compose_witness_relations(left_relation, right_relation):
    """Compose only records sharing the same attained middle occurrence.

    Both inputs contain ``(relation occurrence, source, target)``.  The result
    retains the two relation occurrences and the common middle witness; merely
    equal projected labels cannot create a path.

    For L4d.3a's declared agreement relation, the middle domain is explicitly
    a reader-value domain: use ``(x, x, p[x])`` on the left and
    ``(x, q[x], x)`` on the right.  This returns both source occurrences and
    their common value.  Choosing p=q forms a self-pullback; choosing output
    and input readers joins transitions.  Their equal value does not identify
    the two source occurrences or assert a physical continuation.
    """
    left = tuple(tuple(record) for record in left_relation)
    right = tuple(tuple(record) for record in right_relation)
    if any(len(record) != 3 for record in left+right):
        raise ValueError('Expected relation occurrence, source and target')
    _validated_source_identities(record[0] for record in left)
    _validated_source_identities(record[0] for record in right)
    witnesses = tuple((left_id,right_id,source,middle,target)
                      for left_id,source,middle in left
                      for right_id,other_middle,target in right
                      if _typed_equal(middle,other_middle))
    contraction = _contracted_witnesses(witnesses,lambda row:(row[2],row[4]))
    return {'witnesses':witnesses,
            'endpoints':tuple(pair for pair,_ in contraction),
            'endpoint_witnesses':contraction}


def transport_description(sources, readers, source_readdress,
                          reader_readdresses):
    """Transport a description through explicit finite coordinate bijections.

    Source addresses and every attained reader value are readdressed together.
    This is a change of finite description, not a claim that arbitrary source
    or reader maps preserve the relation. Reader-value readdressings and their
    returned inverses are pair registries, so typed-distinct attained values
    that collide as Python dictionary keys remain distinct.
    """
    sources,readers = _validated_readers(sources,readers)
    source_message = (
        'Source readdressing must be a bijection on the declared domain')
    source_readdress_records = _typed_pair_registry(
        source_readdress,sources,source_message)
    source_readdress = dict(source_readdress_records)
    moved_sources = _validated_source_identities(
        source_readdress[source] for source in sources)
    reader_readdresses = dict(reader_readdresses)
    if set(reader_readdresses) != set(readers):
        raise ValueError('Every reader requires one explicit value readdressing')
    typed_reader_readdresses = {}
    for name,table in readers.items():
        attained = _typed_unique(table.values())
        transport = _typed_pair_registry(
            reader_readdresses[name],attained,
            'Reader readdressing must be bijective on attained values')
        if len(_typed_unique(value for _,value in transport)) != len(attained):
            raise ValueError('Reader readdressing must be bijective on attained values')
        typed_reader_readdresses[name] = transport
    moved_readers = {
        name:{source_readdress[source]:_typed_pair_lookup(
                  table[source],typed_reader_readdresses[name])
              for source in sources}
        for name,table in readers.items()}
    original = description_graph(sources,readers)
    moved = description_graph(moved_sources,moved_readers)
    source_inverse = {moved:source for source,moved in source_readdress.items()}
    reader_inverses = {
        name:tuple((moved,value) for value,moved in transport)
        for name,transport in typed_reader_readdresses.items()}
    records = tuple((old,new,old_readings,new_readings)
                    for (old,old_readings),(new,new_readings)
                    in zip(original['graph'],moved['graph']))
    return {'original':original,'moved':moved,'transport_records':records,
            'source_inverse':source_inverse,'reader_inverses':reader_inverses}


def compare_description_transport(source_occurrences, target_occurrences,
                                  source_readers, target_readers,
                                  occurrence_transport, reader_transports):
    """Compare both paths of one declared context change as an ordered pair.

    For every source occurrence and reader, retain the original value, the
    transported original value, and the value read after transporting the
    occurrence.  Equality is returned from those values.  A mismatch stays as
    the ordered pair ``(read-after-transport, transport-after-read)``; a
    supplied codomain subtraction law can subsequently evaluate that pair.
    Each value transport is retained as a typed pair registry rather than a
    raw value-keyed dictionary.
    """
    source_occurrences,source_readers = _validated_readers(
        source_occurrences,source_readers)
    target_occurrences,target_readers = _validated_readers(
        target_occurrences,target_readers)
    if tuple(source_readers) != tuple(target_readers):
        raise ValueError('Source and target contexts require the same reader names')
    occurrence_message = (
        'Occurrence transport must map every source into the target domain')
    occurrence_transport_records = _typed_pair_registry(
        occurrence_transport,source_occurrences,occurrence_message)
    occurrence_transport = dict(occurrence_transport_records)
    if any(not _typed_contains(value,target_occurrences)
           for value in occurrence_transport.values()):
        raise ValueError('Occurrence transport must map every source into the target domain')
    reader_transports = dict(reader_transports)
    if tuple(reader_transports) != tuple(source_readers):
        raise ValueError('Every reader requires one declared value transport')
    typed_reader_transports = {}
    for name,table in source_readers.items():
        typed_reader_transports[name] = _typed_pair_registry(
            reader_transports[name],_typed_unique(table.values()),
            'Reader transport must cover every attained source value')
    records = []
    for source in source_occurrences:
        target = occurrence_transport[source]
        comparisons = []
        for name in source_readers:
            old = source_readers[name][source]
            direct = target_readers[name][target]
            mapped = _typed_pair_lookup(old,typed_reader_transports[name])
            comparisons.append((name,old,direct,mapped,
                                _typed_equal(direct,mapped)))
        records.append((source,target,tuple(comparisons)))
    defects = tuple((source,target,name,direct,mapped)
                    for source,target,comparisons in records
                    for name,_,direct,mapped,matches in comparisons
                    if not matches)
    return {'source_description':description_graph(source_occurrences,
                                                    source_readers),
            'target_description':description_graph(target_occurrences,
                                                    target_readers),
            'occurrence_transport':tuple(occurrence_transport.items()),
            'reader_transports':tuple(typed_reader_transports.items()),
            'records':tuple(records),'commutes':not defects,
            'defects':defects}


def equipoise_scene_transition(source_scene, target_scene,
                               transition_occurrences,
                               reader_transports=None,
                               transition_readers=None,
                               active_transition_readers=(),
                               activity_order_relation=None,
                               returned_order_relation=None):
    """Return one situated activity on addressed transition occurrences.

    The public function name is retained for compatibility. A stored scene is a
    finite joint situated relation; this function adds one supplied transition
    activity. Equipoise, when declared, is a typed scene reading and fiber.
    A cocycle on the transition residuals is further structure. This function
    retains the exact arrows, middle occurrences, loci and transports on which
    either law can be evaluated, but invents neither an equipoise value nor a
    residual ``star``.

    Each transition is ``(tau, source, target)`` with its own identity ``tau``.
    Parallel transitions with equal endpoints therefore remain distinct.  The
    active arrows form one atomic scene on ``tau`` with source occurrence,
    target occurrence, closure and supplied transition readers.  The complete
    activity is the indexed composite of source boundary, arrow scene and
    target boundary. Its public typed witness is
    ``(('witness',tau),('source-boundary',source),
        ('active-arrow',tau),('target-boundary',target))``.
    The repeated underlying ``tau`` is therefore read once as witness and
    once as the arrow-component occurrence. A transition is active when its
    source is in the first locus; nonclosure is the complete active transition
    record whose target lies outside the second locus.
    ``active_endpoint_contraction`` contracts all active arrows, whereas
    ``nonclosure_endpoint_contraction`` contracts only that nonclosing
    subrelation.  The return names both carriers explicitly.
    The target image automatically returns its induced target subscene: the
    original scene when the image is whole, an exact witnessed restriction
    when it is proper, and the typed empty restriction when no active arrow
    arrives. Thus every activity carries the container actually attained by
    its target occurrences; a further action still comes from its own supplied
    incidence rather than from an invented default. The returned-container
    inclusion is a witnessed relation from
    ``('returned-target','source',x)`` to
    ``('target-boundary','source',x)``; its two projections and inverse fibers
    remain explicit, as does the parent restriction witness when the image is
    proper.

    ``reader_transports`` optionally compares both paths of named scene
    readers on every active transition.  ``transition_readers`` are total
    supplied tables on the active transition identities themselves.  Their
    Rainbow report treats target-locus membership as the declared closure
    target, so a further reader is relevant only when it separates transitions
    with different closure status. With an empty transition-reader catalogue the
    exact arrow scene and closure return remain complete and the optional
    ``closure_rainbow`` field is ``None``. Open applications remain scene status
    records until their law is supplied. Transition identity, endpoint pair
    and the endpoint contraction's witness fiber are all retained returns of
    the activity.

    Consecutive returned transitions compose by passing their
    ``active_transition_occurrences`` to
    ``compose_witness_relations``.  Its five-coordinate witnesses retain both
    transition identities, the source, the shared middle occurrence and the
    target; its endpoint contraction retains every such witness fiber.
    """
    if (source_scene.get('kind') != 'equipoise_scene' or
        source_scene.get('scene_kind') != 'atomic_equipoise_scene' or
        target_scene.get('kind') != 'equipoise_scene' or
        target_scene.get('scene_kind') != 'atomic_equipoise_scene'):
        raise ValueError('Scene continuation requires two equipoise_scene records')
    activity_order_relation = (
        ('unprovided-activity-order-relation',)
        if activity_order_relation is None else
        tuple(activity_order_relation))
    returned_order_relation = (
        ('unprovided-returned-order-relation',)
        if returned_order_relation is None else
        tuple(returned_order_relation))
    _require_reflexive_typed_value(activity_order_relation)
    _require_reflexive_typed_value(returned_order_relation)

    def scene_tables(scene):
        sources = tuple(scene['sources'])
        tables = {}
        for name,records in scene['reader_tables']:
            if name in tables:
                raise ValueError('Scene reader names must be distinct')
            tables[name] = dict(records)
        return _validated_readers(sources,tables)

    source_sources,source_tables = scene_tables(source_scene)
    target_sources,target_tables = scene_tables(target_scene)
    transitions = tuple(tuple(record) for record in transition_occurrences)
    if any(len(record) != 3 for record in transitions):
        raise ValueError('Expected transition identity, source and target')
    _validated_source_identities(record[0] for record in transitions)
    if any(not _typed_contains(source,source_sources) or
           not _typed_contains(target,target_sources)
           for _,source,target in transitions):
        raise ValueError('Transition occurrence lies outside a scene domain')

    source_locus = set(
        source_scene['locus_record']['inside_locus_sources'])
    target_locus = set(
        target_scene['locus_record']['inside_locus_sources'])
    active = tuple(record for record in transitions if record[1] in source_locus)
    active_ids = tuple(record[0] for record in active)
    nonclosure = tuple(record for record in active if record[2] not in target_locus)
    active_endpoint_contraction = _contracted_witnesses(
        active,lambda record:(record[1],record[2]))
    nonclosure_endpoint_contraction = _contracted_witnesses(
        nonclosure,lambda record:(record[1],record[2]))
    image_witnesses = _contracted_witnesses(
        active,lambda record:record[2])
    target_image = tuple(value for value,_ in image_witnesses)
    if not target_image:
        returned_target_scene = _empty_equipoise_scene_restriction(
            target_scene)
        returned_target_container_status = 'empty-image'
    elif _typed_same_family(target_image,target_sources):
        returned_target_scene = target_scene
        returned_target_container_status = 'whole-target-scene'
    else:
        returned_target_scene = restrict_equipoise_scene(
            target_scene,target_image)
        returned_target_container_status = 'proper-target-image'
    returned_target_inclusion = tuple(
        (('returned-target-inclusion',target),
         ('returned-target','source',target),
         ('target-boundary','source',target))
        for target in target_image)
    returned_target_source_projection = tuple(
        (record[0],record[1]) for record in returned_target_inclusion)
    returned_target_boundary_projection = tuple(
        (record[0],record[2]) for record in returned_target_inclusion)
    returned_target_inclusion_projection_fibers = (
        ('returned-target',_contracted_witnesses(
            returned_target_inclusion,lambda record:record[1])),
        ('target-boundary',_contracted_witnesses(
            returned_target_inclusion,lambda record:record[2])))
    if returned_target_container_status == 'proper-target-image':
        returned_target_parent_restriction_inclusion = \
            returned_target_scene['restriction_inclusion']
        returned_target_parent_restriction_projection_fibers = \
            returned_target_scene['restriction_projection_fibers']
    else:
        returned_target_parent_restriction_inclusion = ()
        returned_target_parent_restriction_projection_fibers = ()
    closure_table = {identity:target in target_locus
                     for identity,_,target in active}

    reader_transports = {} if reader_transports is None else dict(
        reader_transports)
    if any(name not in source_tables or name not in target_tables
           for name in reader_transports):
        raise ValueError('A transported reader must occur in both scenes')
    active_source_values = {
        name:_typed_unique(source_tables[name][source]
                           for _,source,_ in active)
        for name in reader_transports}
    typed_reader_transports = {
        name:_typed_pair_registry(
            reader_transports[name],values,
            'Reader transport must cover its active source image')
        for name,values in active_source_values.items()}
    reader_records = []
    reader_defects = []
    for identity,source,target in active:
        comparisons = []
        for name,transport in typed_reader_transports.items():
            old = source_tables[name][source]
            direct = target_tables[name][target]
            mapped = _typed_pair_lookup(old,transport)
            matches = _typed_equal(direct,mapped)
            comparisons.append((name,old,direct,mapped,matches))
            if not matches:
                reader_defects.append(
                    (identity,source,target,name,direct,mapped))
        reader_records.append((identity,source,target,tuple(comparisons)))

    transition_readers = {} if transition_readers is None else transition_readers
    if active_ids:
        active_ids,transition_readers = _validated_readers(
            active_ids,transition_readers)
        if transition_readers:
            rainbow = relation_rainbow(
                active_ids,transition_readers,
                targets={'closes_in_target_scene':closure_table},
                active_readers=active_transition_readers)
        else:
            if tuple(active_transition_readers):
                raise ValueError(
                    'Active transition readers require a supplied reader table')
            rainbow = None
    else:
        if transition_readers or tuple(active_transition_readers):
            raise ValueError('An empty active transition carrier has no reader table')
        transition_readers = {}
        rainbow = None

    reserved_arrow_readers = {
        'source-boundary-occurrence',
        'target-boundary-occurrence','closure-status'}
    if reserved_arrow_readers & set(transition_readers):
        raise ValueError('Transition reader uses an activity-reserved name')
    active_by_identity = {
        identity:(source,target) for identity,source,target in active}
    arrow_readers = {
        'source-boundary-occurrence':{
            identity:active_by_identity[identity][0] for identity in active_ids},
        'target-boundary-occurrence':{
            identity:active_by_identity[identity][1] for identity in active_ids},
        'closure-status':closure_table,
        **transition_readers}
    arrow_joint = _typed_unique(
        tuple(table[identity] for table in arrow_readers.values())
        for identity in active_ids)
    arrow_scene = equipoise_scene(active_ids,arrow_readers,arrow_joint)
    activity_endpoint_records = tuple(
        (identity,source,identity,target) for identity,source,target in active)
    typed_activity_witness_relation = tuple(
        (('witness',identity),('source-boundary',source),
         ('active-arrow',identity),('target-boundary',target))
        for identity,source,target in active)
    activity_witness_relation = tuple(
        (identity,('source',source),('source',identity),('source',target))
        for identity,source,target in active)
    activity_scene = assemble_composite_equipoise_scene(
        (('source-boundary',source_scene),('active-arrow',arrow_scene),
         ('target-boundary',target_scene)),
        (('activity-incidence',
          ('source-boundary','active-arrow','target-boundary'),
          activity_witness_relation),))

    return {'kind':'equipoise_scene_transition',
            'source_scene':source_scene,'target_scene':target_scene,
            'source_boundary':source_scene,'target_boundary':target_scene,
            'active_arrow_scene':arrow_scene,
            'activity_endpoint_records':activity_endpoint_records,
            'typed_activity_witness_relation':
                typed_activity_witness_relation,
            'activity_witness_relation':activity_witness_relation,
            'activity_scene':activity_scene,
            'transition_occurrences':transitions,
            'source_boundary_projection':tuple(
                (identity,source) for identity,source,_ in transitions),
            'source_boundary_projection_fibers':_contracted_witnesses(
                transitions,lambda record:record[1]),
            'target_boundary_projection':tuple(
                (identity,target) for identity,_,target in transitions),
            'target_boundary_projection_fibers':_contracted_witnesses(
                transitions,lambda record:record[2]),
            'active_transition_occurrences':active,
            'active_transition_ids':active_ids,
            'active_endpoint_contraction':active_endpoint_contraction,
            'nonclosure_endpoint_contraction':
                nonclosure_endpoint_contraction,
            'target_image':target_image,
            'target_image_witnesses':image_witnesses,
            'returned_target_scene':returned_target_scene,
            'returned_target_container_status':
                returned_target_container_status,
            'returned_target_inclusion':returned_target_inclusion,
            'returned_target_source_projection':
                returned_target_source_projection,
            'returned_target_boundary_projection':
                returned_target_boundary_projection,
            'returned_target_inclusion_projection_fibers':
                returned_target_inclusion_projection_fibers,
            'returned_target_parent_restriction_inclusion':
                returned_target_parent_restriction_inclusion,
            'returned_target_parent_restriction_projection_fibers':
                returned_target_parent_restriction_projection_fibers,
            'returned_target_locus_record':
                returned_target_scene['locus_record'],
            'closure_reading':tuple(closure_table.items()),
            'nonclosure_records':nonclosure,'closes':not nonclosure,
            'reader_value_transports':tuple(typed_reader_transports.items()),
            'reader_transport_records':tuple(reader_records),
            'reader_transport_defects':tuple(reader_defects),
            'reader_squares_commute':not reader_defects,
            'activity_order_relation':activity_order_relation,
            'returned_order_relation':returned_order_relation,
            'closure_rainbow':rainbow}


def equipoise_scene_cascade(scenes, transition_specs):
    """Compose existing scene activities while retaining every placed stage.

    ``scenes`` is a supplied ordered scene chain. Each corresponding mapping
    in ``transition_specs`` supplies the remaining arguments of
    ``equipoise_scene_transition``. Thus a boundary scene is retained once
    between its incoming and outgoing activities; equal displayed values in
    differently addressed scene occurrences never manufacture a path.

    Paths are iterated fiber products of actual transition occurrences.
    Each retains its complete arrow sequence and boundary occurrence sequence.
    For a nonzero-stage chain, ``cascade_activity_scene`` places every
    boundary and every supplied arrow carrier in one alternating indexed
    composite.  One stage-incidence carrier retains each supplied arrow while
    its arrow readers state source-locus and target-locus membership.  The
    natural join of those same stage witnesses supplies complete-path
    occurrences; raw and admitted path families are restrictions of that one
    joined carrier rather than duplicate relations.  The
    coarse stage-role prerequisite record is the supplied structural order.
    ``supplied_stage_prerequisite_witness_relation`` gives its actually active
    arrow instances; ``stage_prerequisite_realization`` retains stages with no
    supplied or no active arrow instead of fabricating a witness for them.
    ``stage_activity_witness_inclusions`` is the exact addressed inclusion of
    each stage's local active-activity witness into that canonical stage
    incidence.  Thus the local activity and the whole cascade do not merely
    reuse the same raw arrow label: the returned map carries the witness and
    all three endpoint roles into their placed global addresses.
    The result retains all intermediate scenes, their readers/statuses,
    individual closure tests, value-transport comparisons and stranded
    prefixes. Raw paths retain intermediate failures; admissible paths require
    every boundary to lie in its respective locus. For every raw prefix and
    every admitted prefix, the return includes its complete next-arrow fiber;
    an empty admitted fiber is a stopped prefix. Each failed raw prefix keeps
    its least failure index, and ``first_failure_prefix_records`` returns the
    deduplicated prefix truncated through that first failed boundary. A final
    endpoint test does not certify earlier stage closure. An empty
    final path family is therefore not reported as source attainment.

    ``returned_order_records`` joins each admitted incoming prefix and active
    arrow into one complete returned Order occurrence.  It retains the local
    activity witness, the source scene paired with its separately addressed
    prerequisite carrier, the supplied stage order and its active witness, all
    active-arrow reader values, the arrow's individual target subscene, the
    shared stage target image, the exact returned-target inclusion, a supplied
    ordinary-convention reading or an explicit unprovided-reader record, and
    the complete successor family with its prerequisite witnesses.  Parallel
    incoming paths remain separate records even when those projections agree.
    ``returned_order_scene`` makes the declared coordinates co-readers of that
    one occurrence.  The six source connectives are addressed projections in
    ``returned_order_role_scene``; ``returned_order_out_of_relation`` links the
    whole occurrence to each projection, while the witnessed
    ordering-or-ordinating grouping retains both roles without treating them
    as an exclusive opposition.

    This return uses the supplied incidence order. An expression tree, action
    word or acquired-reader trace can supply that order through its own law;
    the scene names and their cardinalities alone do not generate an order.
    ``supplied_stage_prerequisite_relation`` records that same order as
    ``(stage, source-boundary-role, activity-role, target-boundary-role)``.
    Interrogative acquisition and operator evaluation are specializations only
    when their own supplied law instantiates these roles; this record imports no
    hierarchy between readers.
    A zero-stage chain retains the initial locus as its identity boundary
    paths without inventing an interaction occurrence.
    """
    scenes = tuple(scenes)
    specs = tuple(transition_specs)
    if not scenes or len(specs)!=len(scenes)-1:
        raise ValueError('A cascade needs one more scene than transition specifications')
    if any(scene.get('kind')!='equipoise_scene' or
           scene.get('scene_kind')!='atomic_equipoise_scene' for scene in scenes):
        raise ValueError('Every cascade boundary must be an atomic Equipoise scene')
    allowed = {'transition_occurrences','reader_transports','transition_readers',
               'active_transition_readers','activity_order_relation',
               'returned_order_relation'}
    if any(not isinstance(spec,dict) or set(spec)-allowed or
           'transition_occurrences' not in spec for spec in specs):
        raise ValueError('Each cascade step needs an exact scene-transition specification')
    stages = tuple(equipoise_scene_transition(scenes[index],scenes[index+1],**spec)
                   for index,spec in enumerate(specs))
    cascade_components = []
    cascade_relation_specs = []
    cascade_arrow_scenes = []
    for index,scene in enumerate(scenes):
        cascade_components.append(('boundary-%d' % index,scene))
        if index == len(stages):
            continue
        stage = stages[index]
        supplied = tuple(stage['transition_occurrences'])
        arrow_ids = tuple(identity for identity,_,_ in supplied)
        source_locus = tuple(
            scenes[index]['locus_record']['inside_locus_sources'])
        target_locus = tuple(
            scenes[index+1]['locus_record']['inside_locus_sources'])
        arrow_readers = {
            'source-boundary-occurrence':{
                identity:source for identity,source,_ in supplied},
            'target-boundary-occurrence':{
                identity:target for identity,_,target in supplied},
            'source-locus-membership':{
                identity:_typed_contains(source,source_locus)
                for identity,source,_ in supplied},
            'target-locus-membership':{
                identity:_typed_contains(target,target_locus)
                for identity,_,target in supplied}}
        arrow_joint = _typed_unique(
            tuple(table[identity] for table in arrow_readers.values())
            for identity in arrow_ids)
        arrow_scene = equipoise_scene(arrow_ids,arrow_readers,arrow_joint)
        cascade_arrow_scenes.append(arrow_scene)
        arrow_component = 'arrow-%d' % index
        cascade_components.append((arrow_component,arrow_scene))
        component_names = (
            'boundary-%d' % index,arrow_component,
            'boundary-%d' % (index+1))
        cascade_relation_specs.append((
            'stage-%d-incidence' % index,component_names,
            tuple((identity,('source',source),('source',identity),
                   ('source',target))
                  for identity,source,target in supplied)))
    paths = tuple(((),(source,))
                  for source in scenes[0]['locus_record']['inside_locus_sources'])
    loci = tuple(tuple(scene['locus_record']['inside_locus_sources']) for scene in scenes)
    prefix_families = [paths]
    admissible_prefixes = [paths]
    raw_prefix_extension_fibers = []
    admitted_prefix_extension_fibers = []
    stranded = []
    failure_prefixes = []
    first_failure_prefixes = []
    for index,stage in enumerate(stages):
        for arrows,boundaries in admissible_prefixes[-1]:
            successors = tuple(
                record for record in stage['transition_occurrences']
                if _typed_equal(boundaries[-1],record[1]))
            admitted_prefix_extension_fibers.append(
                (index,arrows,boundaries,successors))
        next_paths = []
        for arrows,boundaries in paths:
            successors = tuple(record for record in stage['transition_occurrences']
                               if _typed_equal(boundaries[-1],record[1]))
            raw_prefix_extension_fibers.append(
                (index,arrows,boundaries,successors))
            if not successors:
                stranded.append((index,arrows,boundaries))
            for identity,source,target in successors:
                next_paths.append((arrows+(identity,),boundaries+(target,)))
        paths = tuple(next_paths)
        prefix_families.append(paths)
        admitted = []
        for arrows,boundaries in paths:
            failed = next((j for j,boundary in enumerate(boundaries)
                           if not _typed_contains(boundary,loci[j])),None)
            if failed is None:
                admitted.append((arrows,boundaries))
            else:
                failure_prefixes.append((failed,arrows,boundaries))
                first_failure = (
                    failed,arrows[:failed],boundaries[:failed+1])
                if not _typed_contains(
                        first_failure,first_failure_prefixes):
                    first_failure_prefixes.append(first_failure)
        admissible_prefixes.append(tuple(admitted))
    def placed_stage_incidence(index,identity,source,target):
        return (
            ('stage-%d-incidence' % index,identity),
            ('boundary-%d' % index,'source',source),
            ('arrow-%d' % index,'source',identity),
            ('boundary-%d' % (index+1),'source',target))

    supplied_stage_prerequisite_relation = tuple(
        (index,('scene-stage',index),('activity-stage',index),
         ('scene-stage',index+1)) for index in range(len(stages)))
    returned_order_records = []
    for index,stage in enumerate(stages):
        active_arrow_tables = {
            name:dict(records) for name,records in
            stage['active_arrow_scene']['reader_tables']}
        for prefix_arrows,prefix_boundaries in admissible_prefixes[index]:
            active_successors = tuple(
                record for record in stage['active_transition_occurrences']
                if _typed_equal(record[1],prefix_boundaries[-1]))
            for identity,source,target in active_successors:
                arrows = prefix_arrows+(identity,)
                boundaries = prefix_boundaries+(target,)
                closes = _typed_contains(target,loci[index+1])
                placed = placed_stage_incidence(
                    index,identity,source,target)
                target_inclusions = tuple(
                    record for record in stage['returned_target_inclusion']
                    if _typed_equal(
                        record[1],('returned-target','source',target)))
                if len(target_inclusions) != 1:
                    raise ValueError(
                        'An admitted prefix must retain one returned-target inclusion')
                returned_inclusion = target_inclusions[0]
                arrow_target_scene = restrict_equipoise_scene(
                    stage['target_scene'],(target,))
                origin_witnesses = tuple(
                    witness for witness in
                    stage['typed_activity_witness_relation']
                    if _typed_equal(witness[0],('witness',identity)))
                if len(origin_witnesses) != 1:
                    raise ValueError(
                        'An active arrow must retain one origination witness')
                origination_witness = origin_witnesses[0]
                successors = (
                    tuple(record for record in
                          stages[index+1]['transition_occurrences']
                          if _typed_equal(record[1],target))
                    if index+1 < len(stages) else ())
                admitted_successors = successors if closes else ()
                key = (
                    'returned-order',index,
                    ('incoming-prefix',prefix_arrows,prefix_boundaries),
                    ('stage-incidence',identity))
                successor_prerequisites = tuple(
                    (('returned-order-prerequisite',key,next_identity),
                     placed[3],
                     ('stage-%d-incidence' % (index+1),next_identity))
                    for next_identity,_,_ in successors)
                admitted_successor_prerequisites = (
                    successor_prerequisites if closes else ())
                arrow_reader_record = tuple(
                    (name,table[identity])
                    for name,table in active_arrow_tables.items())
                ordinary_convention = (
                    ('supplied-transition-reader','ordinary-convention',
                     active_arrow_tables['ordinary-convention'][identity])
                    if 'ordinary-convention' in active_arrow_tables else
                    ('unprovided-transition-reader','ordinary-convention'))
                incoming_stage_order_relation = \
                    supplied_stage_prerequisite_relation[index]
                incoming_stage_order_witness = (index,*placed)
                ordered_source = (
                    ('source-scene','boundary-%d' % index,scenes[index]),
                    ('prerequisite-carrier-address',placed[0]))
                returned_order_tuple = (
                    (prefix_arrows,prefix_boundaries),
                    origination_witness,
                    ordered_source,
                    incoming_stage_order_relation,
                    incoming_stage_order_witness,
                    placed,
                    arrow_reader_record,
                    arrow_target_scene,
                    stage['returned_target_scene'],
                    returned_inclusion,
                    ordinary_convention,
                    successors,
                    successor_prerequisites,
                    stage['activity_order_relation'],
                    stage['returned_order_relation'])
                returned_order_records.append((key,{
                    'stage_index':index,
                    'incoming_prefix':(prefix_arrows,prefix_boundaries),
                    'returned_prefix':(arrows,boundaries),
                    'origination_witness':origination_witness,
                    'source_scene_address':placed[1],
                    'prerequisite_carrier_address':placed[0],
                    'ordered_source':ordered_source,
                    'incoming_stage_order_relation':
                        incoming_stage_order_relation,
                    'incoming_stage_order_witness':
                        incoming_stage_order_witness,
                    'activity_order_relation':
                        stage['activity_order_relation'],
                    'returned_order_relation':
                        stage['returned_order_relation'],
                    'placed_stage_incidence':placed,
                    'placed_arrow_address':placed[2],
                    'active_arrow_scene':stage['active_arrow_scene'],
                    'arrow_reader_record':arrow_reader_record,
                    'ordinary_convention_reading':ordinary_convention,
                    'arrow_target_scene':arrow_target_scene,
                    'stage_returned_target_image_scene':
                        stage['returned_target_scene'],
                    'returned_target_container_status':
                        stage['returned_target_container_status'],
                    'returned_target_inclusion_witness':returned_inclusion,
                    'returned_target_occurrence_address':returned_inclusion[1],
                    'target_boundary_occurrence_address':returned_inclusion[2],
                    'cascade_target_boundary_address':placed[3],
                    'closes_in_target_scene':closes,
                    'prefix_status':('admitted' if closes else 'nonclosing'),
                    'successor_family':successors,
                    'admitted_successor_family':admitted_successors,
                    'successor_prerequisite_relation':
                        successor_prerequisites,
                    'admitted_successor_prerequisite_relation':
                        admitted_successor_prerequisites,
                    'returned_order_tuple':returned_order_tuple}))
    returned_order_records = tuple(returned_order_records)
    returned_order_keys = tuple(key for key,_ in returned_order_records)
    returned_order_by_key = dict(returned_order_records)
    returned_order_successor_relation = []
    for key,record in returned_order_records:
        successor_ids = tuple(
            identity for identity,_,_ in record['successor_family'])
        successor_keys = tuple(
            next_key for next_key,next_record in returned_order_records
            if (next_record['stage_index'] == record['stage_index']+1 and
                _typed_equal(
                    next_record['incoming_prefix'],record['returned_prefix']) and
                _typed_contains(
                    next_record['placed_stage_incidence'][0][1],
                    successor_ids)))
        record['successor_returned_orders'] = successor_keys
        record['returned_order_tuple'] = \
            record['returned_order_tuple']+(successor_keys,)
        returned_order_successor_relation.extend(
            (('returned-order-successor',key,next_key),key,next_key)
            for next_key in successor_keys)
    returned_order_successor_relation = tuple(
        returned_order_successor_relation)
    returned_order_successor_projection_fibers = (
        ('current-returned-order',_contracted_witnesses(
            returned_order_successor_relation,lambda record:record[1])),
        ('next-returned-order',_contracted_witnesses(
            returned_order_successor_relation,lambda record:record[2])))
    returned_order_coordinate_names = (
        'incoming-prefix','origination-witness','ordered-source',
        'incoming-stage-order-relation','incoming-stage-order-witness',
        'placed-stage-incidence','arrow-reader-record','arrow-target-scene',
        'stage-returned-target-image-scene','returned-target-inclusion',
        'ordinary-convention','successor-family',
        'successor-prerequisite-relation','activity-order-relation',
        'returned-order-relation','successor-returned-orders')
    returned_order_coordinate_fields = (
        'incoming_prefix','origination_witness','ordered_source',
        'incoming_stage_order_relation','incoming_stage_order_witness',
        'placed_stage_incidence','arrow_reader_record','arrow_target_scene',
        'stage_returned_target_image_scene',
        'returned_target_inclusion_witness','ordinary_convention_reading',
        'successor_family','successor_prerequisite_relation',
        'activity_order_relation','returned_order_relation',
        'successor_returned_orders')
    returned_order_coordinate_records = tuple(
        (('returned-order-coordinate',key,name),key,name,
         returned_order_by_key[key][field])
        for key in returned_order_keys
        for name,field in zip(
            returned_order_coordinate_names,returned_order_coordinate_fields))
    returned_order_readers = {
        name:{key:returned_order_by_key[key][field]
              for key in returned_order_keys}
        for name,field in zip(
            returned_order_coordinate_names,returned_order_coordinate_fields)}
    # Coordinate payload fibers are the actual Oret projections.  Their
    # independently addressed occurrence readers retain the registry links
    # without making distinct addresses stand in for equal payload values.
    returned_order_readers.update({
        'coordinate-address:%s' % name:{
            key:('returned-order-coordinate',key,name)
            for key in returned_order_keys}
        for name in returned_order_coordinate_names})

    returned_order_role_names = (
        'origination','ordered','order','ordering','ordinating','ordinarily')
    returned_order_role_coordinates = {
        'origination':('origination-witness',),
        'ordered':('ordered-source',),
        'order':('activity-order-relation','returned-order-relation'),
        'ordering':('placed-stage-incidence','arrow-reader-record'),
        'ordinating':('returned-target-inclusion','arrow-target-scene',
                      'stage-returned-target-image-scene'),
        'ordinarily':('ordinary-convention',)}
    returned_order_role_occurrences = tuple(
        ('returned-order-role',key,role)
        for key in returned_order_keys for role in returned_order_role_names)
    returned_order_role_readers = {
        'returned-order-key':{
            occurrence:occurrence[1]
            for occurrence in returned_order_role_occurrences},
        'order-role':{
            occurrence:occurrence[2]
            for occurrence in returned_order_role_occurrences},
        'coordinate-occurrences':{
            occurrence:tuple(
                ('returned-order-coordinate',occurrence[1],coordinate)
                for coordinate in returned_order_role_coordinates[
                    occurrence[2]])
            for occurrence in returned_order_role_occurrences}}
    returned_order_role_joint = tuple(
        tuple(table[occurrence]
              for table in returned_order_role_readers.values())
        for occurrence in returned_order_role_occurrences)
    returned_order_role_scene = equipoise_scene(
        returned_order_role_occurrences,returned_order_role_readers,
        returned_order_role_joint)
    returned_order_out_of_relation = tuple(
        (('returned-order-out-of',key,role),key,
         ('returned-order-role',key,role))
        for key in returned_order_keys for role in returned_order_role_names)
    returned_order_out_of_projection_fibers = (
        ('whole-order',_contracted_witnesses(
            returned_order_out_of_relation,lambda record:record[1])),
        ('role-occurrence',_contracted_witnesses(
            returned_order_out_of_relation,lambda record:record[2])))
    returned_order_or_grouping_relation = tuple(
        (('ordering-or-ordinating',key),key,
         ('returned-order-role',key,'ordering'),
         ('returned-order-role',key,'ordinating'))
        for key in returned_order_keys)
    returned_order_or_grouping_projection_fibers = (
        ('whole-order',_contracted_witnesses(
            returned_order_or_grouping_relation,lambda record:record[1])),
        ('ordering',_contracted_witnesses(
            returned_order_or_grouping_relation,lambda record:record[2])),
        ('ordinating',_contracted_witnesses(
            returned_order_or_grouping_relation,lambda record:record[3])))

    # The six roles and their inclusive ordering/ordinating pair are co-readers
    # of the same returned-order occurrence.  The explicit role scene and raw
    # relations below remain inverse-fiber views of this joined activity.
    returned_order_role_reader_names = tuple(
        'order-role:%s' % role for role in returned_order_role_names)
    returned_order_readers.update({
        reader_name:{
            key:('returned-order-role',key,role)
            for key in returned_order_keys}
        for reader_name,role in zip(
            returned_order_role_reader_names,returned_order_role_names)})
    returned_order_readers['ordering-or-ordinating'] = {
        key:(('returned-order-role',key,'ordering'),
             ('returned-order-role',key,'ordinating'))
        for key in returned_order_keys}
    returned_order_readers['all-order-role-occurrences'] = {
        key:tuple(('returned-order-role',key,role)
                  for role in returned_order_role_names)
        for key in returned_order_keys}
    returned_order_joint = tuple(
        tuple(table[key] for table in returned_order_readers.values())
        for key in returned_order_keys)
    returned_order_scene = equipoise_scene(
        returned_order_keys,returned_order_readers,returned_order_joint)
    returned_order_scene_tables = {
        name:dict(records) for name,records in
        returned_order_scene['reader_tables']}
    regenerated_out_of = tuple(
        (('returned-order-out-of',key,role),key,
         returned_order_scene_tables['order-role:%s' % role][key])
        for key in returned_order_keys for role in returned_order_role_names)
    regenerated_grouping = tuple(
        (('ordering-or-ordinating',key),key,*
         returned_order_scene_tables['ordering-or-ordinating'][key])
        for key in returned_order_keys)
    regenerated_role_occurrences = tuple(
        occurrence for key in returned_order_keys
        for occurrence in
        returned_order_scene_tables['all-order-role-occurrences'][key])
    if (regenerated_out_of != returned_order_out_of_relation or
            regenerated_grouping != returned_order_or_grouping_relation or
            regenerated_role_occurrences != returned_order_role_occurrences):
        raise ValueError(
            'Returned-order co-readers do not regenerate their role relations')
    returned_order_projection_fibers = (
        ('incoming-prefix',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['incoming_prefix'])),
        ('origination-witness',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['origination_witness'])),
        ('ordered-source',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['ordered_source'])),
        ('incoming-stage-order-relation',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['incoming_stage_order_relation'])),
        ('incoming-stage-order-witness',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['incoming_stage_order_witness'])),
        ('placed-stage-incidence',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['placed_stage_incidence'])),
        ('arrow-reader-record',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['arrow_reader_record'])),
        ('arrow-target-scene',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['arrow_target_scene'])),
        ('stage-returned-target-image-scene',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1][
                'stage_returned_target_image_scene'])),
        ('returned-target-inclusion',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['returned_target_inclusion_witness'])),
        ('ordinary-convention',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['ordinary_convention_reading'])),
        ('successor-family',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['successor_family'])),
        ('successor-prerequisite-relation',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1][
                'successor_prerequisite_relation'])),
        ('activity-order-relation',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['activity_order_relation'])),
        ('returned-order-relation',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['returned_order_relation'])),
        ('successor-returned-orders',_contracted_witnesses(
            returned_order_records,
            lambda record:record[1]['successor_returned_orders'])))
    if tuple(name for name,_ in returned_order_projection_fibers) != \
            returned_order_coordinate_names:
        raise ValueError(
            'Returned Order coordinates and inverse fibers disagree')
    returned_order_successor_prerequisite_relation = tuple(
        relation
        for _,record in returned_order_records
        for relation in record['successor_prerequisite_relation'])
    admitted_returned_order_successor_prerequisite_relation = tuple(
        relation
        for _,record in returned_order_records
        for relation in record[
            'admitted_successor_prerequisite_relation'])

    way_prefix_entries = [
        (boundary_index,arrows,boundaries,'admitted')
        for boundary_index,prefixes in enumerate(admissible_prefixes)
        for arrows,boundaries in prefixes]
    for boundary_index,arrows,boundaries in first_failure_prefixes:
        if not any(
                old_index == boundary_index and
                _typed_equal((old_arrows,old_boundaries),(arrows,boundaries))
                for old_index,old_arrows,old_boundaries,_ in
                way_prefix_entries):
            way_prefix_entries.append((
                boundary_index,arrows,boundaries,'first-failure'))

    returned_way_records = []
    for boundary_index,arrows,boundaries,prefix_kind in way_prefix_entries:
        prefix = (arrows,boundaries)
        current_occurrence = boundaries[-1]
        if prefix_kind == 'first-failure':
            next_arrow_fiber = ()
            closing_extension_fiber = ()
            bad_extension_fiber = ()
            first_failure_continuation_records = ()
            next_activity_address = (
                'failed-before-activity-stage',boundary_index)
            next_source_relation_addresses = ()
            actual_activity_order_relation = (
                'first-failure-has-no-active-order',)
            status = 'first-failure-boundary'
        elif boundary_index == len(stages):
            next_arrow_fiber = ()
            closing_extension_fiber = ()
            bad_extension_fiber = ()
            first_failure_continuation_records = ()
            next_activity_address = ('final-boundary',boundary_index)
            next_source_relation_addresses = ()
            actual_activity_order_relation = (
                'final-boundary-has-no-next-activity-order',)
            status = 'final-boundary'
        else:
            next_arrow_fiber = tuple(
                transition for transition in
                stages[boundary_index]['active_transition_occurrences']
                if _typed_equal(transition[1],current_occurrence))
            next_locus = tuple(scenes[boundary_index+1][
                'locus_record']['inside_locus_sources'])
            closing_extension_fiber = tuple(
                transition for transition in next_arrow_fiber
                if _typed_contains(transition[2],next_locus))
            bad_extension_fiber = tuple(
                (identity,target)
                for identity,_,target in next_arrow_fiber
                if not _typed_contains(target,next_locus))
            first_failure_continuation_records = tuple(
                (boundary_index+1,arrows+(identity,),
                 boundaries+(target,))
                for identity,target in bad_extension_fiber)
            next_activity_address = ('activity-stage',boundary_index)
            next_source_relation_addresses = tuple(
                placed_stage_incidence(
                    boundary_index,identity,source,target)
                for identity,source,target in next_arrow_fiber)
            actual_activity_order_relation = \
                stages[boundary_index]['activity_order_relation']
            status = (
                'attained-extension' if next_arrow_fiber else
                'open-supplier-frontier')
        key = ('returned-way',boundary_index,
               ('incoming-prefix',arrows,boundaries))
        returned_way_records.append((key,{
                'boundary_index':boundary_index,
                'prefix':prefix,
                'current_occurrence':current_occurrence,
                'next_arrow_fiber':next_arrow_fiber,
                'closing_extension_fiber':closing_extension_fiber,
                'bad_extension_fiber':bad_extension_fiber,
                'first_failure_continuation_records':
                    first_failure_continuation_records,
                'next_activity_address':next_activity_address,
                'next_source_relation_addresses':
                    next_source_relation_addresses,
                'activity_order_relation':actual_activity_order_relation,
            'status':status}))
    returned_way_records = tuple(returned_way_records)
    returned_way_keys = tuple(key for key,_ in returned_way_records)
    returned_way_tables = {
        'boundary-index':{
            key:record['boundary_index']
            for key,record in returned_way_records},
        'prefix':{
            key:record['prefix'] for key,record in returned_way_records},
        'current-occurrence':{
            key:record['current_occurrence']
            for key,record in returned_way_records},
        'next-arrow-fiber':{
            key:record['next_arrow_fiber']
            for key,record in returned_way_records},
        'closing-extension-fiber':{
            key:record['closing_extension_fiber']
            for key,record in returned_way_records},
        'bad-extension-fiber':{
            key:record['bad_extension_fiber']
            for key,record in returned_way_records},
        'first-failure-continuations':{
            key:record['first_failure_continuation_records']
            for key,record in returned_way_records},
        'next-activity-address':{
            key:record['next_activity_address']
            for key,record in returned_way_records},
        'next-source-relation-addresses':{
            key:record['next_source_relation_addresses']
            for key,record in returned_way_records},
        'activity-order-relation':{
            key:record['activity_order_relation']
            for key,record in returned_way_records},
        'status':{
            key:record['status'] for key,record in returned_way_records}}
    returned_way_joint = tuple(
        tuple(table[key] for table in returned_way_tables.values())
        for key in returned_way_keys)
    returned_way_scene = equipoise_scene(
        returned_way_keys,returned_way_tables,returned_way_joint)
    returned_way_projection_fibers = tuple(
        (name,_contracted_witnesses(
            returned_way_records,
            lambda record,field=field:record[1][field]))
        for name,field in (
            ('boundary-index','boundary_index'),
            ('prefix','prefix'),
            ('current-occurrence','current_occurrence'),
            ('next-arrow-fiber','next_arrow_fiber'),
            ('closing-extension-fiber','closing_extension_fiber'),
            ('bad-extension-fiber','bad_extension_fiber'),
            ('first-failure-continuations',
             'first_failure_continuation_records'),
            ('next-activity-address','next_activity_address'),
            ('next-source-relation-addresses',
             'next_source_relation_addresses'),
            ('activity-order-relation','activity_order_relation'),
            ('status','status')))
    returned_order_way_relation = []
    for order_key,order_record in returned_order_records:
        way_matches = tuple(
            way_key for way_key,way_record in returned_way_records
            if (way_record['boundary_index'] ==
                    order_record['stage_index']+1 and
                _typed_equal(
                    way_record['prefix'],order_record['returned_prefix'])))
        if len(way_matches) != 1:
            raise ValueError(
                'Every returned Order must enter one next-boundary WAY')
        returned_order_way_relation.append((
            ('returned-order-way',order_key,way_matches[0]),
            order_key,way_matches[0]))
    returned_order_way_relation = tuple(returned_order_way_relation)
    returned_order_way_projection_fibers = (
        ('returned-order',_contracted_witnesses(
            returned_order_way_relation,lambda record:record[1])),
        ('returned-way',_contracted_witnesses(
            returned_order_way_relation,lambda record:record[2])))
    raw_endpoint_contraction = _contracted_witnesses(
        paths,lambda path:(path[1][0],path[1][-1]))
    admissible_paths = admissible_prefixes[-1]
    endpoint_contraction = _contracted_witnesses(
        admissible_paths,lambda path:(path[1][0],path[1][-1]))
    target_locus = tuple(scenes[-1]['locus_record']['inside_locus_sources'])
    final_nonclosure = tuple(path for path in paths
                             if not _typed_contains(path[1][-1],target_locus))
    represented_sources = _typed_unique(path[1][0] for path in admissible_paths)
    initial_locus = tuple(scenes[0]['locus_record']['inside_locus_sources'])
    raw_complete_path_witness_relation = ()
    complete_path_witness_relation = ()
    admitted_complete_path_inclusion = ()
    cascade_activity_scene = None
    cascade_activity_network = None
    supplied_stage_prerequisite_witness_relation = tuple(
        (index,*placed_stage_incidence(index,identity,source,target))
        for index,stage in enumerate(stages)
        for identity,source,target in stage['active_transition_occurrences'])
    stage_activity_witness_inclusions = tuple(
        (index,
         local_witness,
         placed_stage_incidence(index,identity,source,target))
        for index,stage in enumerate(stages)
        for local_witness,(identity,source,target) in zip(
            stage['typed_activity_witness_relation'],
            stage['active_transition_occurrences']))
    if stages:
        cascade_activity_network = finite_witnessed_scene_network(
            tuple(cascade_components),tuple(cascade_relation_specs))
        cascade_activity_scene = cascade_activity_network['composite_scene']

        def joined_path(record):
            _,assignment,selection = record
            addressed = dict(assignment)
            arrows = tuple(identity for _,identity in selection)
            boundaries = tuple(
                addressed['boundary-%d' % index][2]
                for index in range(len(stages)+1))
            return arrows,boundaries

        initial_keys = tuple(initial_locus)
        raw_join_records = tuple(
            record for record in cascade_activity_network['raw_global_records']
            if _typed_contains(joined_path(record)[1][0],initial_keys))
        admitted_join_records = tuple(
            record for record in
            cascade_activity_network['admitted_global_records']
            if _typed_contains(joined_path(record)[1][0],initial_keys))
        raw_complete_path_witness_relation = tuple(
            (record[0],*(address for _,address in record[1]))
            for record in raw_join_records)
        complete_path_witness_relation = tuple(
            (record[0],*(address for _,address in record[1]))
            for record in admitted_join_records)
        admitted_complete_path_inclusion = tuple(
            (record[0],record[0]) for record in admitted_join_records)
    return {
        'kind':'equipoise_scene_cascade','scenes':scenes,'stages':stages,
        'cascade_arrow_scenes':tuple(cascade_arrow_scenes),
        'cascade_activity_scene':cascade_activity_scene,
        'cascade_activity_network':cascade_activity_network,
        'cascade_activity_relation_names':tuple(
            specification[0] for specification in cascade_relation_specs),
        'supplied_stage_prerequisite_relation':
            supplied_stage_prerequisite_relation,
        'supplied_stage_prerequisite_witness_relation':
            supplied_stage_prerequisite_witness_relation,
        'stage_activity_witness_inclusions':
            stage_activity_witness_inclusions,
        'returned_order_records':returned_order_records,
        'returned_order_coordinate_records':
            returned_order_coordinate_records,
        'returned_order_scene':returned_order_scene,
        'returned_order_role_scene':returned_order_role_scene,
        'returned_order_out_of_relation':returned_order_out_of_relation,
        'returned_order_out_of_projection_fibers':
            returned_order_out_of_projection_fibers,
        'returned_order_ordering_or_ordinating_relation':
            returned_order_or_grouping_relation,
        'returned_order_ordering_or_ordinating_projection_fibers':
            returned_order_or_grouping_projection_fibers,
        'returned_order_successor_relation':
            returned_order_successor_relation,
        'returned_order_successor_projection_fibers':
            returned_order_successor_projection_fibers,
        'returned_way_records':returned_way_records,
        'returned_way_scene':returned_way_scene,
        'returned_way_projection_fibers':returned_way_projection_fibers,
        'returned_order_way_relation':returned_order_way_relation,
        'returned_order_way_projection_fibers':
            returned_order_way_projection_fibers,
        'returned_order_projection_fibers':
            returned_order_projection_fibers,
        'returned_order_successor_prerequisite_relation':
            returned_order_successor_prerequisite_relation,
        'admitted_returned_order_successor_prerequisite_relation':
            admitted_returned_order_successor_prerequisite_relation,
        'stage_prerequisite_realization':tuple(
            (index,len(stage['transition_occurrences']),
             len(stage['active_transition_occurrences']),
             ('realized' if stage['active_transition_occurrences'] else
              ('no-supplied-arrow' if not stage['transition_occurrences'] else
               'no-active-arrow')))
            for index,stage in enumerate(stages)),
        'stage_closure_records':tuple(
            (index,stage['closes'],stage['nonclosure_records'])
            for index,stage in enumerate(stages)),
        'all_stages_close':all(stage['closes'] for stage in stages),
        'stage_reader_transport_records':tuple(
            (index,stage['reader_transport_records'],stage['reader_transport_defects'])
            for index,stage in enumerate(stages)),
        'raw_prefix_path_families':tuple(prefix_families),
        'prefix_path_families':tuple(admissible_prefixes),
        'raw_prefix_extension_fibers':tuple(
            raw_prefix_extension_fibers),
        'admitted_prefix_extension_fibers':tuple(
            admitted_prefix_extension_fibers),
        'admitted_stopped_prefixes':tuple(
            (stage,arrows,boundaries)
            for stage,arrows,boundaries,successors in
            admitted_prefix_extension_fibers if not successors),
        'failure_prefix_records':tuple(failure_prefixes),
        'first_failure_prefix_records':tuple(first_failure_prefixes),
        'cascade_prefixes_close':not failure_prefixes,
        'noncontinuing_prefixes':tuple(stranded),
        'raw_complete_paths':paths,
        'raw_complete_path_witness_relation':
            raw_complete_path_witness_relation,
        'raw_complete_path_endpoint_contraction':raw_endpoint_contraction,
        'complete_paths':admissible_paths,
        'complete_path_witness_relation':complete_path_witness_relation,
        'admitted_complete_path_inclusion':
            admitted_complete_path_inclusion,
        'complete_path_endpoint_contraction':endpoint_contraction,
        'final_path_nonclosure':final_nonclosure,
        'raw_complete_paths_close_in_final_scene':not final_nonclosure,
        'stage_locus_sources_without_outgoing_arrows':tuple(
            (index,tuple(source for source in loci[index]
                         if not any(_typed_equal(source,record[1])
                                    for record in stage['transition_occurrences'])))
            for index,stage in enumerate(stages)),
        'initial_sources_with_complete_paths':represented_sources,
        'initial_sources_without_complete_paths':tuple(
            source for source in initial_locus
            if not _typed_contains(source,represented_sources)),
        'complete_path_count':len(admissible_paths),
        'raw_complete_path_count':len(paths),
        'boundary_source_counts':tuple(len(scene['sources']) for scene in scenes)}


def expression_equipoise_cascade(leaf_records, operation_records,
                                  operation_laws, target_nodes,
                                  dependency_records=(),
                                  parse_witness=None):
    """Instantiate a finite pure-expression job as an Equipoise cascade.

    The caller supplies the parse; this function does not parse text or infer
    precedence from operator names. ``leaf_records`` contains
    ``(node, value)``. Each operation record is
    ``(operation occurrence, output node, operator, ordered operand nodes)``.
    ``operation_laws`` supplies one finite partial-function graph per attained
    operator as ``(operator, ((ordered operand values, result), ...))``.
    Additional dependency records are
    ``(dependency occurrence, prerequisite operation, dependent operation)``.

    At each partial state, operand availability and the supplied dependency
    relation return the structurally ready operations. A ready operation has
    an evaluation arrow exactly when its attained operand tuple occurs in the
    supplied law. Independent ready operations therefore produce parallel
    paths through the same scene activity; missing law values remain explicit
    undefined-ready records rather than invented outputs. ``not_within`` is
    used only relative to the supplied remaining-operation carrier.

    Boundary scenes retain assignments, completed, remaining, ready,
    evaluable and blocked operation occurrences, evaluation count and target
    status as co-readings of one partial expression state. The returned
    ``equipoise_scene_cascade`` carries all admissible paths. Labeled inverse
    fibers are returned beside count and value contractions, so equal counts
    or equal intermediate values never replace the addressed operation graph.
    ``operation_prerequisites`` returns the operand-derived and additionally
    supplied prerequisites of every operation occurrence.
    ``parse_witness`` is retained verbatim as witness and has no executable
    effect.
    """
    leaves = tuple(tuple(record) for record in leaf_records)
    operations = tuple(tuple(record) for record in operation_records)
    dependencies = tuple(tuple(record) for record in dependency_records)
    if any(len(record)!=2 for record in leaves):
        raise ValueError('Expected leaf node and value')
    if any(len(record)!=4 for record in operations):
        raise ValueError(
            'Expected operation occurrence, output node, operator and operands')
    try:
        operations = tuple(
            (identity,output,operator,tuple(operands))
            for identity,output,operator,operands in operations)
    except TypeError as error:
        raise ValueError('Operation operands must be a finite iterable') from error
    if any(len(record)!=3 for record in dependencies):
        raise ValueError(
            'Expected dependency occurrence, prerequisite and dependent operation')

    leaf_nodes = _validated_source_identities(node for node,_ in leaves)
    operation_ids = _validated_source_identities(record[0] for record in operations)
    output_nodes = _validated_source_identities(record[1] for record in operations)
    all_nodes = _validated_source_identities(leaf_nodes+output_nodes)
    dependency_ids = _validated_source_identities(
        record[0] for record in dependencies)
    operation_id_family = tuple(operation_ids)
    node_family = tuple(all_nodes)
    if any(not _typed_contains(operand,node_family)
           for _,_,_,operands in operations for operand in operands):
        raise ValueError('Every operand must name a supplied leaf or output node')
    if any(not _typed_contains(before,operation_id_family) or
           not _typed_contains(after,operation_id_family)
           for _,before,after in dependencies):
        raise ValueError('Dependencies must name supplied operation occurrences')
    targets = _validated_source_identities(target_nodes)
    if not targets or any(not _typed_contains(node,node_family) for node in targets):
        raise ValueError('Target nodes must be a nonempty subset of expression nodes')

    normalized_operations = operations
    by_operation = {identity:(output,operator,operands)
                    for identity,output,operator,operands
                    in normalized_operations}
    producer = {output:identity for identity,output,_,_
                in normalized_operations}
    operator_names = _typed_unique(
        operator for _,_,operator,_ in normalized_operations)
    law_registries = _typed_pair_registry(
        operation_laws,operator_names,
        'Every attained operator needs one supplied finite law')
    normalized_laws = []
    for operator,law in law_registries:
        records = tuple(tuple(record) for record in law)
        if any(len(record)!=2 for record in records):
            raise ValueError('Operation laws contain operand tuple and result')
        records = tuple((tuple(inputs),result) for inputs,result in records)
        inputs_seen = []
        for inputs,_ in records:
            if _typed_contains(inputs,inputs_seen):
                raise ValueError(
                    'A supplied operation law must be a partial function')
            inputs_seen.append(inputs)
        attained_arities = {
            len(operands) for _,_,name,operands in normalized_operations
            if _typed_equal(name,operator)}
        if any(len(inputs) not in attained_arities for inputs,_ in records):
            raise ValueError(
                'Operation-law input arity must occur on its supplied operator')
        normalized_laws.append((operator,records))
    normalized_laws = tuple(normalized_laws)

    derived_dependencies = []
    prerequisite_lists = {identity:[] for identity in operation_ids}
    for consumer,_,_,operands in normalized_operations:
        for position,node in enumerate(operands):
            if node in producer:
                before = producer[node]
                derived_dependencies.append((
                    ('operand-dependency',consumer,position,before,node),
                    before,consumer,node,position))
                if before not in prerequisite_lists[consumer]:
                    prerequisite_lists[consumer].append(before)
    for _,before,after in dependencies:
        if before not in prerequisite_lists[after]:
            prerequisite_lists[after].append(before)
    prerequisites = tuple(
        (identity,tuple(prerequisite_lists[identity]))
        for identity in operation_ids)
    prerequisite_table = dict(prerequisites)

    def assigned_value(assignments,node):
        matches = tuple(value for old,value in assignments
                        if _typed_equal(old,node))
        if len(matches)!=1:
            raise ValueError('Expression state lacks one required node value')
        return matches[0]

    def law_result(operator,inputs):
        law = _typed_pair_lookup(operator,normalized_laws)
        matches = tuple(result for old,result in law
                        if _typed_equal(old,inputs))
        if len(matches)>1:
            raise ValueError('Operation law ceased to be a partial function')
        return (False,None) if not matches else (True,matches[0])

    def normalized_state(assignments,completed):
        return (
            tuple((node,assigned_value(assignments,node))
                  for node in all_nodes
                  if any(_typed_equal(node,old) for old,_ in assignments)),
            tuple(identity for identity in operation_ids
                  if _typed_contains(identity,completed)))

    def state_activity(state):
        assignments,completed = state
        remaining = not_within(operation_ids,completed)
        ready = []
        evaluable = []
        undefined = []
        evaluation_records = []
        for identity in remaining:
            output,operator,operands = by_operation[identity]
            operands_attained = all(
                any(_typed_equal(node,old) for old,_ in assignments)
                for node in operands)
            dependencies_attained = all(
                _typed_contains(before,completed)
                for before in prerequisite_lists[identity])
            if not (operands_attained and dependencies_attained):
                continue
            ready.append(identity)
            inputs = tuple(assigned_value(assignments,node) for node in operands)
            attained,result = law_result(operator,inputs)
            if attained:
                evaluable.append(identity)
                evaluation_records.append(
                    (identity,output,operator,operands,inputs,result))
            else:
                undefined.append((identity,operator,operands,inputs))
        ready = tuple(ready)
        evaluable = tuple(evaluable)
        return {
            'assignments':assignments,'completed':completed,
            'remaining':remaining,'ready':ready,'evaluable':evaluable,
            'blocked':not_within(remaining,ready),
            'undefined_ready':tuple(undefined),
            'evaluation_records':tuple(evaluation_records),
            'target-reading':tuple(
                (node,('attained',assigned_value(assignments,node)))
                if any(_typed_equal(node,old) for old,_ in assignments)
                else (node,('open',)) for node in targets)}

    initial = normalized_state(tuple(leaves),())
    stage_states = [initial]
    scenes = []
    specifications = []
    stage_records = []
    arrow_records = []
    undefined_records = []
    for stage_index in range(len(operation_ids)+1):
        states = tuple(stage_states)
        source_ids = tuple(
            ('expression-state',stage_index,index)
            for index in range(len(states)))
        activities = tuple(state_activity(state) for state in states)
        readers = {
            'node-assignments':{
                source:activity['assignments']
                for source,activity in zip(source_ids,activities)},
            'completed-operation-occurrences':{
                source:activity['completed']
                for source,activity in zip(source_ids,activities)},
            'remaining-operation-occurrences':{
                source:activity['remaining']
                for source,activity in zip(source_ids,activities)},
            'ready-operation-occurrences':{
                source:activity['ready']
                for source,activity in zip(source_ids,activities)},
            'evaluable-operation-occurrences':{
                source:activity['evaluable']
                for source,activity in zip(source_ids,activities)},
            'blocked-operation-occurrences':{
                source:activity['blocked']
                for source,activity in zip(source_ids,activities)},
            'evaluation-count':{
                source:len(activity['completed'])
                for source,activity in zip(source_ids,activities)},
            'target-reading':{
                source:activity['target-reading']
                for source,activity in zip(source_ids,activities)}}
        joint = _typed_unique(
            tuple(table[source] for table in readers.values())
            for source in source_ids)
        scenes.append(equipoise_scene(source_ids,readers,joint))
        stage_records.append((
            stage_index,tuple(
                (source,activity['assignments'],activity['completed'],
                 activity['remaining'],activity['ready'],activity['evaluable'],
                 activity['blocked'],activity['target-reading'])
                for source,activity in zip(source_ids,activities))))
        undefined_records.extend(
            (stage_index,source,*record)
            for source,activity in zip(source_ids,activities)
            for record in activity['undefined_ready'])
        if stage_index==len(operation_ids):
            break

        next_states = []
        drafts = []
        for source,activity in zip(source_ids,activities):
            for identity,output,operator,operands,inputs,result in \
                    activity['evaluation_records']:
                next_state = normalized_state(
                    activity['assignments']+((output,result),),
                    activity['completed']+(identity,))
                if not _typed_contains(next_state,next_states):
                    next_states.append(next_state)
                drafts.append((source,identity,operator,operands,inputs,
                               result,next_state,activity['ready'],
                               activity['blocked']))
        next_sources = tuple(
            ('expression-state',stage_index+1,index)
            for index in range(len(next_states)))

        def target_source(next_state):
            for index,state in enumerate(next_states):
                if _typed_equal(next_state,state):
                    return next_sources[index]
            raise ValueError('Expression transition target state was not retained')

        stage_arrows = []
        stage_arrow_records = []
        for serial,draft in enumerate(drafts):
            (source,identity,operator,operands,inputs,result,next_state,
             ready,blocked) = draft
            target = target_source(next_state)
            arrow = ('expression-evaluation',stage_index,serial,identity)
            stage_arrows.append((arrow,source,target))
            stage_arrow_records.append(
                (arrow,source,target,identity,operator,operands,inputs,result,
                 ready,blocked))
        transition_readers = {
            'operation-occurrence':{
                record[0]:record[3] for record in stage_arrow_records},
            'operation-prerequisites':{
                record[0]:prerequisite_table[record[3]]
                for record in stage_arrow_records},
            'operator':{record[0]:record[4] for record in stage_arrow_records},
            'ordered-operand-nodes':{
                record[0]:record[5] for record in stage_arrow_records},
            'ordered-operand-values':{
                record[0]:record[6] for record in stage_arrow_records},
            'returned-value':{
                record[0]:record[7] for record in stage_arrow_records},
            'ready-operation-family':{
                record[0]:record[8] for record in stage_arrow_records},
            'blocked-operation-family':{
                record[0]:record[9] for record in stage_arrow_records}}
        specification = {
            'transition_occurrences':tuple(stage_arrows),
            'activity_order_relation':prerequisites,
            'returned_order_relation':prerequisites}
        if stage_arrows:
            specification['transition_readers'] = transition_readers
        specifications.append(specification)
        arrow_records.append((stage_index,tuple(stage_arrow_records)))
        stage_states = next_states

    cascade = equipoise_scene_cascade(tuple(scenes),tuple(specifications))
    undefined_ready_way_relation = []
    for stage_index,source,identity,operator,operands,inputs in \
            undefined_records:
        way_matches = tuple(
            key for key,record in cascade['returned_way_records']
            if (record['boundary_index'] == stage_index and
                _typed_equal(record['current_occurrence'],source)))
        if not way_matches:
            raise ValueError(
                'Undefined ready operation lacks its returned WAY occurrence')
        undefined_occurrence = (
            'undefined-ready-operation',stage_index,source,identity)
        law_address = ('operator-law-address',operator,inputs)
        undefined_ready_way_relation.extend(
            (('undefined-ready-way',undefined_occurrence,way_key),
             undefined_occurrence,way_key,law_address,
             (stage_index,source,identity,operator,operands,inputs))
            for way_key in way_matches)
    undefined_ready_way_relation = tuple(undefined_ready_way_relation)
    undefined_ready_way_projection_fibers = (
        ('undefined-ready-operation',_contracted_witnesses(
            undefined_ready_way_relation,lambda record:record[1])),
        ('returned-way',_contracted_witnesses(
            undefined_ready_way_relation,lambda record:record[2])),
        ('operator-law-address',_contracted_witnesses(
            undefined_ready_way_relation,lambda record:record[3])))
    stage_reader_inverse_fibers = []
    for stage_index,scene in enumerate(scenes):
        sources = tuple(scene['sources'])
        stage_reader_inverse_fibers.append((
            stage_index,tuple(
                (name,_classes(sources,dict(records)))
                for name,records in scene['reader_tables'])))
    stage_arrow_projection_fibers = []
    arrow_metadata = {}
    for stage_index,records in arrow_records:
        for record in records:
            arrow_metadata[record[0]] = record
        stage_arrow_projection_fibers.append((stage_index,(
            ('operation-occurrence',_contracted_witnesses(
                records,lambda record:record[3])),
            ('returned-value',_contracted_witnesses(
                records,lambda record:record[7])),
            ('target-state',_contracted_witnesses(
                records,lambda record:record[2])))))
    final_target_table = dict(
        dict(scenes[-1]['reader_tables'])['target-reading'])
    evaluation_paths = tuple(
        (('expression-path',index),arrows,
         tuple(arrow_metadata[arrow][3] for arrow in arrows),boundaries,
         final_target_table[boundaries[-1]])
        for index,(arrows,boundaries) in enumerate(cascade['complete_paths']))
    return {
        'kind':'expression_equipoise_cascade',
        'parse_witness':parse_witness,
        'leaf_records':leaves,
        'operation_records':normalized_operations,
        'operation_laws':normalized_laws,
        'target_nodes':targets,
        'supplied_dependency_records':dependencies,
        'derived_operand_dependency_records':tuple(derived_dependencies),
        'operation_prerequisites':prerequisites,
        'stage_state_records':tuple(stage_records),
        'stage_reader_inverse_fibers':tuple(stage_reader_inverse_fibers),
        'ready_operation_arrow_carriers':tuple(arrow_records),
        'stage_arrow_projection_inverse_fibers':tuple(
            stage_arrow_projection_fibers),
        'undefined_ready_operation_records':tuple(undefined_records),
        'undefined_ready_way_relation':undefined_ready_way_relation,
        'undefined_ready_way_projection_fibers':
            undefined_ready_way_projection_fibers,
        'scenes':tuple(scenes),
        'transition_specifications':tuple(specifications),
        'cascade':cascade,
        'all_admissible_evaluation_paths':evaluation_paths,
        'evaluation_order_inverse_fibers':_contracted_witnesses(
            evaluation_paths,lambda record:record[2]),
        'target_reading_inverse_fibers':_contracted_witnesses(
            evaluation_paths,lambda record:record[4])}


def reader_value_context_scene(scene, rainbow, reader_names=None):
    """Return addressed value contexts for selected readers of one scene.

    Each reader/source pair has its own value-occurrence witness.  Every
    attained ``(reader, value)`` context is then assigned a serial source ID,
    so typed values need not be hashable.  Its co-readers return the reader
    name, attained value (Nominal), ordered member source/witness sequence
    (Ordinal), fiber size (Cardinal), and ordered complement witness with its
    source and displayed value (relative NOT in that reader's source whole).

    ``rainbow`` is the canonical :func:`relation_rainbow` return on the same
    ordered source carrier and reader tables.  Each secondary per-source
    reader/value witness and value occurrence is joined by an indexed
    four-boundary relation to the canonical Rainbow reader-graph witness and
    attained-value boundary occurrence.  The component tags remain distinct
    even when two raw occurrence labels happen to compare equal.  Pulling the
    join back over its canonical value boundary recovers the value fibers and
    their labeled complements; its self-fiber over that boundary recovers
    ``Eq(g)``, whose restriction and complement inside the retained active
    relation recover situated N'T and ``D_J(g)``.
    """
    if (scene.get('kind') != 'equipoise_scene' or
            scene.get('scene_kind') != 'atomic_equipoise_scene'):
        raise ValueError('Reader-value contexts require an atomic Equipoise scene')
    if not isinstance(rainbow,dict) or \
       'candidate_reader_incidence' not in rainbow:
        raise ValueError(
            'Reader-value contexts require their canonical Rainbow return')
    sources = tuple(scene['sources'])
    all_tables = {name:dict(records) for name,records in scene['reader_tables']}
    names = tuple(all_tables) if reader_names is None else tuple(reader_names)
    all_names = tuple(all_tables)
    if (len(_typed_unique(names)) != len(names) or
            any(not _typed_contains(name,all_names) for name in names)):
        raise ValueError('Reader-value context names must be distinct scene readers')
    tables = {name:all_tables[name] for name in names}
    witness_records = tuple(
        (('reader-value-witness',name,source),name,table[source],source,
         ('reader-value-occurrence',name,source))
        for name,table in tables.items() for source in sources)
    witnesses = tuple(record[0] for record in witness_records)
    witness_readers = {
        'reader-name':{record[0]:record[1] for record in witness_records},
        'attained-value':{record[0]:record[2] for record in witness_records},
        'source-occurrence':{record[0]:record[3] for record in witness_records},
        'value-occurrence':{record[0]:record[4] for record in witness_records}}
    witness_joint = tuple(
        tuple(table[witness] for table in witness_readers.values())
        for witness in witnesses)
    witness_scene = equipoise_scene(
        witnesses,witness_readers,witness_joint)
    secondary_value_occurrences = tuple(record[4] for record in witness_records)
    secondary_value_readers = {
        'reader-name':{record[4]:record[1] for record in witness_records},
        'typed-value':{record[4]:record[2] for record in witness_records},
        'source-occurrence':{record[4]:record[3] for record in witness_records},
        'secondary-witness':{record[4]:record[0] for record in witness_records}}
    secondary_value_joint = tuple(
        tuple(table[occurrence] for table in secondary_value_readers.values())
        for occurrence in secondary_value_occurrences)
    secondary_value_scene = equipoise_scene(
        secondary_value_occurrences,secondary_value_readers,
        secondary_value_joint)
    fiber_records = []
    legacy_records = []
    for name in names:
        name_witnesses = tuple(
            witness for witness in witnesses
            if _typed_equal(witness_readers['reader-name'][witness],name))
        value_records = []
        for value,witness_members in _classes(
                name_witnesses,witness_readers['attained-value']):
            member_sources = tuple(
                witness_readers['source-occurrence'][witness]
                for witness in witness_members)
            member_value_occurrences = tuple(
                witness_readers['value-occurrence'][witness]
                for witness in witness_members)
            complement_witnesses = tuple(
                witness for witness in name_witnesses
                if not _typed_contains(witness,witness_members))
            labeled_complement = tuple(
                (witness_readers['source-occurrence'][witness],
                 witness_readers['attained-value'][witness])
                for witness in complement_witnesses)
            fiber_records.append(
                (name,value,witness_members,member_sources,
                 member_value_occurrences,complement_witnesses,
                 labeled_complement))
            value_records.append((value,member_sources,labeled_complement))
        legacy_records.append((name,tuple(value_records)))
    witness_projection_fibers = (
        ('reader-value',_contracted_witnesses(
            witness_records,lambda record:(record[1],record[2]))),
        ('source-occurrence',_contracted_witnesses(
            witness_records,lambda record:record[3])),
        ('value-occurrence',_contracted_witnesses(
            witness_records,lambda record:record[4])))
    context_records = []
    for serial,record in enumerate(fiber_records):
        (name,value,member_witnesses,member_sources,_,
         complement_witnesses,labeled_complement) = record
        context = ('reader-value-context',serial)
        ordinal_members = tuple(zip(member_sources,member_witnesses))
        relative_not = tuple(
            (source,witness,displayed)
            for witness,(source,displayed) in
                zip(complement_witnesses,labeled_complement))
        context_records.append((
            context,name,value,ordinal_members,len(member_witnesses),
            relative_not))
    context_records = tuple(context_records)
    contexts = tuple(record[0] for record in context_records)
    context_readers = {
        'reader-name':{record[0]:record[1] for record in context_records},
        'Nominal':{record[0]:record[2] for record in context_records},
        'Ordinal':{record[0]:record[3] for record in context_records},
        'Cardinal':{record[0]:record[4] for record in context_records},
        'relative-NOT':{record[0]:record[5] for record in context_records}}
    context_joint = tuple(
        tuple(table[context] for table in context_readers.values())
        for context in contexts)
    context_scene = equipoise_scene(contexts,context_readers,context_joint)

    candidate_records = tuple(rainbow['candidate_reader_incidence'])
    canonical_links = []
    for name in names:
        activity_matches = tuple(
            activity for candidate_name,activity in candidate_records
            if _typed_equal(candidate_name,name))
        if len(activity_matches) != 1:
            raise ValueError(
                'Every selected context reader must be one Rainbow candidate')
        activity = activity_matches[0]
        table = tables[name]
        canonical_sources = tuple(activity.get(
            'source_boundary_occurrences',()))
        canonical_graph = tuple(activity.get('reader_graph',()))
        if (len(canonical_sources) != len(sources) or
                any(not _typed_equal(left,right)
                    for left,right in zip(canonical_sources,sources)) or
                len(canonical_graph) != len(sources) or
                any(not _typed_equal(record,(source,table[source]))
                    for record,source in zip(canonical_graph,sources))):
            raise ValueError(
                'Canonical Rainbow reader graph disagrees with the context scene')

        graph_scene_record = activity.get('reader_graph_witness_scene')
        graph_composite = activity.get('reader_graph_composite')
        if (not isinstance(graph_scene_record,dict) or
                not isinstance(graph_composite,dict) or
                graph_scene_record.get('composite_scene') is not
                    graph_composite):
            raise ValueError(
                'Canonical Rainbow graph witness scene is not retained')
        graph_scene = graph_scene_record.get('scene')
        components = dict(graph_composite.get('components',()))
        if ('value-boundary' not in components or
                not isinstance(graph_scene,dict)):
            raise ValueError(
                'Canonical Rainbow value boundary is not retained')
        canonical_value_scene = components['value-boundary']
        canonical_value_tables = {
            reader_name:dict(records) for reader_name,records in
            canonical_value_scene['reader_tables']}
        if 'typed-value' not in canonical_value_tables:
            raise ValueError(
                'Canonical Rainbow value boundary lacks its typed-value reader')

        source_projections = tuple(activity.get(
            'reader_graph_source_occurrence_projection',()))
        value_projections = tuple(activity.get(
            'reader_graph_value_occurrence_projection',()))
        typed_projections = tuple(activity.get(
            'reader_graph_typed_value_projection',()))
        canonical_records = []
        relation_records = []
        name_secondary_witnesses = tuple(
            record[0] for record in witness_records
            if _typed_equal(record[1],name))
        name_secondary_values = tuple(
            record[4] for record in witness_records
            if _typed_equal(record[1],name))
        secondary_witness_scene = (
            restrict_equipoise_scene(witness_scene,name_secondary_witnesses)
            if sources else witness_scene)
        secondary_value_subscene = (
            restrict_equipoise_scene(secondary_value_scene,name_secondary_values)
            if sources else secondary_value_scene)
        for secondary_witness,reader_name,value,source,secondary_value in (
                record for record in witness_records
                if _typed_equal(record[1],name)):
            source_matches = tuple(
                (canonical_witness,endpoint)
                for canonical_witness,endpoint in source_projections
                if (type(endpoint) is tuple and len(endpoint) == 3 and
                    endpoint[0] == 'source-boundary' and
                    endpoint[1] == 'source' and
                    _typed_equal(endpoint[2],source)))
            if len(source_matches) != 1:
                raise ValueError(
                    'Canonical Rainbow source projection must be one-to-one')
            canonical_witness = source_matches[0][0]
            value_matches = tuple(
                endpoint for witness,endpoint in value_projections
                if _typed_equal(witness,canonical_witness))
            typed_matches = tuple(
                target for witness,target in typed_projections
                if _typed_equal(witness,canonical_witness))
            if len(value_matches) != 1 or len(typed_matches) != 1:
                raise ValueError(
                    'Canonical Rainbow graph witness needs one value return')
            value_endpoint = value_matches[0]
            if (type(value_endpoint) is not tuple or
                    len(value_endpoint) != 3 or
                    value_endpoint[0] != 'value-boundary' or
                    value_endpoint[1] != 'source'):
                raise ValueError(
                    'Canonical Rainbow value projection has the wrong carrier')
            canonical_value = value_endpoint[2]
            expected_typed_value = ('reader-value',reader_name,value)
            if (not _typed_equal(typed_matches[0],expected_typed_value) or
                    canonical_value not in canonical_value_tables['typed-value'] or
                    not _typed_equal(
                        canonical_value_tables['typed-value'][canonical_value],
                        value) or
                    not _typed_contains(
                        canonical_witness,tuple(graph_scene['sources']))):
                raise ValueError(
                    'Canonical Rainbow value witness disagrees with the context')
            link_identity = ('reader-value-canonical-link',name,source)
            relation_records.append((
                link_identity,
                ('source',secondary_witness),
                ('source',secondary_value),
                ('source',canonical_witness),
                ('source',canonical_value)))
            canonical_records.append((
                link_identity,source,value,secondary_witness,secondary_value,
                canonical_witness,canonical_value))

        link_composite = assemble_composite_equipoise_scene(
            (('secondary-reader-value-witness',secondary_witness_scene),
             ('secondary-value-occurrence',secondary_value_subscene),
             ('canonical-reader-graph',graph_scene),
             ('canonical-value-boundary',canonical_value_scene)),
            (('reader-value-canonical-incidence',(
                'secondary-reader-value-witness',
                'secondary-value-occurrence',
                'canonical-reader-graph',
                'canonical-value-boundary'),tuple(relation_records)),))
        link_scene_record = composite_witness_scene(
            link_composite,'reader-value-canonical-incidence',(
                ('secondary-reader-name','secondary-reader-value-witness',
                 'source','reader-name'),
                ('secondary-attained-value','secondary-reader-value-witness',
                 'source','attained-value'),
                ('secondary-source-occurrence','secondary-reader-value-witness',
                 'source','source-occurrence'),
                ('secondary-value-occurrence-address',
                 'secondary-reader-value-witness','source','value-occurrence'),
                ('secondary-value-reader-name','secondary-value-occurrence',
                 'source','reader-name'),
                ('secondary-value-typed-value','secondary-value-occurrence',
                 'source','typed-value'),
                ('secondary-value-source-occurrence',
                 'secondary-value-occurrence','source','source-occurrence'),
                ('secondary-value-witness','secondary-value-occurrence',
                 'source','secondary-witness'),
                ('canonical-source-boundary','canonical-reader-graph',
                 'source','boundary:source-boundary'),
                ('canonical-graph-value-boundary','canonical-reader-graph',
                 'source','boundary:value-boundary'),
                ('canonical-graph-typed-value','canonical-reader-graph',
                 'source','typed-value'),
                ('canonical-boundary-typed-value','canonical-value-boundary',
                 'source','typed-value')))
        link_scene = link_scene_record['scene']
        link_tables = {
            reader_name:dict(records) for reader_name,records in
            link_scene['reader_tables']}
        link_witnesses = tuple(link_scene['sources'])
        enriched_records = tuple(
            (('reader-value-canonical-incidence',record[0]),*record[1:])
            for record in canonical_records)
        if len(enriched_records) != len(link_witnesses) or any(
                not _typed_equal(record[0],witness)
                for record,witness in zip(enriched_records,link_witnesses)):
            raise ValueError(
                'Canonical reader-value link witnesses were not retained')

        equality_from_links = tuple(
            (link_tables['secondary-source-occurrence'][left],
             link_tables['secondary-source-occurrence'][right])
            for left in link_witnesses for right in link_witnesses
            if _typed_equal(
                link_tables['boundary:canonical-value-boundary'][left],
                link_tables['boundary:canonical-value-boundary'][right]))
        active_pair_carrier = tuple(activity['active_pair_carrier'])
        active_refinement_from_links = tuple(
            pair for pair in active_pair_carrier
            if _typed_contains(pair,equality_from_links))
        situated_nt_from_links = tuple(
            pair for pair in active_refinement_from_links
            if not _typed_equal(pair[0],pair[1]))
        distinction_from_links = tuple(
            pair for pair in active_pair_carrier
            if not _typed_contains(pair,active_refinement_from_links))
        if (not _typed_same_family(
                equality_from_links,tuple(activity['equality_relation'])) or
                not _typed_same_family(
                    active_refinement_from_links,
                    tuple(activity['active_refinement_relation'])) or
                not _typed_same_family(
                    distinction_from_links,
                    tuple(activity['distinction_relation']))):
            raise ValueError(
                'Canonical reader-value links do not recover Rainbow relations')

        context_recovery_records = []
        for context,context_name,value,ordinal_members,_,relative_not in (
                record for record in context_records
                if _typed_equal(record[1],name)):
            member_links = tuple(
                witness for witness in link_witnesses
                if _typed_equal(
                    link_tables['secondary-attained-value'][witness],value))
            canonical_boundaries = _typed_unique(
                link_tables['boundary:canonical-value-boundary'][witness]
                for witness in member_links)
            if len(canonical_boundaries) != 1:
                raise ValueError(
                    'One attained value must return one canonical boundary')
            complement_links = tuple(
                witness for witness in link_witnesses
                if not _typed_contains(witness,member_links))
            recovered_ordinal = tuple(
                (link_tables['secondary-source-occurrence'][witness],
                 link_tables['boundary:secondary-reader-value-witness'][
                     witness][2])
                for witness in member_links)
            recovered_relative_not = tuple(
                (link_tables['secondary-source-occurrence'][witness],
                 link_tables['boundary:secondary-reader-value-witness'][
                     witness][2],
                 link_tables['secondary-attained-value'][witness])
                for witness in complement_links)
            if (recovered_ordinal != ordinal_members or
                    recovered_relative_not != relative_not):
                raise ValueError(
                    'Canonical link projections disagree with the value context')
            context_recovery_records.append((
                context,canonical_boundaries[0],member_links,
                complement_links,recovered_ordinal,recovered_relative_not))
        canonical_links.append((name,{
            'candidate_reader_incidence':activity,
            'link_records':enriched_records,
            'link_composite':link_composite,
            'link_witness_scene':link_scene_record,
            'link_projection_fibers':dict(
                link_composite['cross_witness_projection_fibers'])[
                    'reader-value-canonical-incidence'],
            'context_recovery_records':tuple(context_recovery_records),
            'equality_relation_from_links':equality_from_links,
            'active_refinement_relation_from_links':
                active_refinement_from_links,
            'situated_nt_relation_from_links':situated_nt_from_links,
            'distinction_relation_from_links':distinction_from_links}))
    return {
        'kind':'reader_value_context_scene','parent_scene':scene,
        'canonical_rainbow':rainbow,
        'reader_names':names,'reader_value_witness_records':witness_records,
        'reader_value_witness_scene':witness_scene,
        'secondary_value_occurrence_scene':secondary_value_scene,
        'reader_value_projection_fibers':witness_projection_fibers,
        'reader_value_fiber_records':tuple(fiber_records),
        'reader_value_fibers_and_labeled_complements':tuple(legacy_records),
        'context_records':context_records,'context_scene':context_scene,
        'canonical_reader_value_links':tuple(canonical_links),
        'context_projection_fibers':tuple(
            (name,_classes(contexts,table))
            for name,table in context_readers.items())}


def addressed_reader_value_arrow_activity(
        sources, reader, arrow_carrier, reader_value_context=None,
        reader_name='reader', value_order_carrier=()):
    """Return one reader/value activity on an addressed partial arrow carrier.

    ``arrow_carrier`` supplies triples ``(identity, source, target)``.  Arrow
    identities, rather than endpoint pairs, are the activity occurrences, so
    parallel arrows remain distinct.  The source and target must belong to the
    declared carrier ``L`` and ``reader`` is total on ``L``.  Every arrow keeps
    its source/target occurrences, source reader/value witness, attained value
    context and input/output values.

    For each attained input value ``y``, the returned value activity keeps the
    complete source fiber ``F_y``, its participating and nonparticipating
    source members, every addressed outgoing arrow from those members and the
    attained output image.  A function on the participating value domain
    exists exactly when each participating input value has one output value.
    It preserves source availability on all of ``g(L)`` exactly when each full
    input fiber additionally has one participation status.  These are two
    co-readings of the same addressed activity; all projection fibers retain
    the arrows and source/value witnesses that produce them.

    ``value_order_carrier`` optionally supplies addressed triples
    ``(order_identity, left_value, right_value)``.  It is retained exactly as
    supplied: parallel witnesses for one pair remain parallel, omitted pairs
    remain omitted, and no total, transitive or antisymmetric completion is
    inferred.  Every endpoint must occur in the attained reader image.  Each
    order occurrence is joined to the two canonical value contexts and their
    complete value-activity records.
    """
    sources,readers = _validated_readers(sources,{reader_name:reader})
    reader = readers[reader_name]
    message = (
        'Arrow carrier must contain addressed (identity, source, target) triples')
    try:
        arrows = tuple(tuple(record) for record in arrow_carrier)
    except (TypeError,ValueError) as error:
        raise ValueError(message) from error
    if any(len(record) != 3 for record in arrows):
        raise ValueError(message)
    arrow_ids = _validated_source_identities(
        identity for identity,_,_ in arrows)
    if any(not _typed_contains(source,sources) or
           not _typed_contains(target,sources)
           for _,source,target in arrows):
        raise ValueError(
            'Every addressed arrow endpoint must lie in the declared carrier')

    reader_graph = tuple((source,reader[source]) for source in sources)
    reader_fibers = _classes(sources,reader)
    if reader_value_context is None:
        reader_joint_relation = _typed_unique(
            (reader[source],) for source in sources)
        reader_scene = equipoise_scene(
            sources,{reader_name:reader},reader_joint_relation)
        reader_rainbow = relation_rainbow(
            sources,{reader_name:reader})
        value_context = reader_value_context_scene(
            reader_scene,reader_rainbow,(reader_name,))
    else:
        value_context = reader_value_context
        if (value_context.get('kind') != 'reader_value_context_scene' or
                not _typed_equal(
                    tuple(value_context.get('parent_scene',{}).get(
                        'sources',())),sources)):
            raise ValueError(
                'Reused reader-value context must retain the declared sources')
        reader_scene = value_context['parent_scene']
        parent_tables = {
            name:dict(records) for name,records in reader_scene['reader_tables']}
        if (not _typed_contains(reader_name,tuple(parent_tables)) or
                any(not _typed_equal(
                        parent_tables[reader_name][source],reader[source])
                    for source in sources)):
            raise ValueError(
                'Reused reader-value context must retain the selected reader')
        canonical_names = tuple(
            name for name,_ in
            value_context.get('canonical_reader_value_links',()))
        if not _typed_contains(reader_name,canonical_names):
            raise ValueError(
                'Reused reader-value context lacks the canonical selected reader')

    context_records = tuple(
        record for record in value_context['context_records']
        if _typed_equal(record[1],reader_name))
    if sources and not context_records:
        raise ValueError(
            'Reader-value context has no attained context for the selected reader')
    value_witness_by_source = {
        source:witness for witness,name,_,source,_ in
        value_context['reader_value_witness_records']
        if _typed_equal(name,reader_name)}
    context_by_source = {}
    for context,_,_,ordinal_members,_,_ in context_records:
        for source,witness in ordinal_members:
            if (source not in value_witness_by_source or
                    not _typed_equal(value_witness_by_source[source],witness)):
                raise ValueError(
                    'Reader-value context source witness disagrees with its fiber')
            context_by_source[source] = context
    if (len(context_by_source) != len(sources) or
            not _typed_same_family(tuple(context_by_source),sources)):
        raise ValueError(
            'Reader-value contexts must cover every declared source occurrence')

    arrow_readers = {
        'source-occurrence':{
            identity:source for identity,source,_ in arrows},
        'target-occurrence':{
            identity:target for identity,_,target in arrows},
        'reader-value-witness':{
            identity:value_witness_by_source[source]
            for identity,source,_ in arrows},
        'value-context':{
            identity:context_by_source[source]
            for identity,source,_ in arrows},
        'input-value':{
            identity:reader[source] for identity,source,_ in arrows},
        'output-value':{
            identity:reader[target] for identity,_,target in arrows}}
    arrow_joint = _typed_unique(
        tuple(table[identity] for table in arrow_readers.values())
        for identity in arrow_ids)
    arrow_scene = equipoise_scene(arrow_ids,arrow_readers,arrow_joint)
    arrow_activity_record_schema = (
        'arrow-identity','source-occurrence','target-occurrence',
        'reader-value-witness','value-context','input-value','output-value')
    arrow_activity_records = tuple(
        (identity,source,target,value_witness_by_source[source],
         context_by_source[source],reader[source],reader[target])
        for identity,source,target in arrows)
    arrow_activity_field = {
        name:index for index,name in enumerate(arrow_activity_record_schema)}
    arrow_projection_fibers = tuple(
        (name,_contracted_witnesses(
            arrow_activity_records,
            lambda record,index=index:record[index]))
        for index,name in enumerate(arrow_activity_record_schema))

    domain_sources = tuple(
        source for source in sources
        if any(_typed_equal(source,arrow_source)
               for _,arrow_source,_ in arrows))
    outside_domain_sources = tuple(
        source for source in sources
        if not _typed_contains(source,domain_sources))
    value_activity_record_schema = (
        'context','reader-name','Nominal','Ordinal',
        'in-domain-Ordinal','outside-domain-Ordinal',
        'addressed-witnessed-source-action-returns','output-image',
        'availability-saturated','output-constant','descends',
        'descent-status','Cardinal','relative-NOT')
    value_activity_records = []
    for context,name,value,ordinal_members,cardinal,relative_not in \
            context_records:
        available_members = tuple(
            member for member in ordinal_members
            if _typed_contains(member[0],domain_sources))
        unavailable_members = tuple(
            member for member in ordinal_members
            if not _typed_contains(member[0],domain_sources))
        addressed_returns = tuple(
            (identity,source,value_witness_by_source[source],target,
             reader[target])
            for identity,source,target in arrows
            if _typed_equal(reader[source],value))
        output_image = _typed_unique(
            record[4] for record in addressed_returns)
        saturated = not available_members or not unavailable_members
        constant = len(output_image) <= 1
        descends = saturated and constant
        status = (
            'descends' if descends else
            'availability-and-output-failure'
            if not saturated and not constant else
            'availability-failure' if not saturated else
            'output-failure')
        value_activity_records.append((
            context,name,value,ordinal_members,
            available_members,unavailable_members,addressed_returns,
            output_image,saturated,constant,descends,status,
            cardinal,relative_not))
    value_activity_records = tuple(value_activity_records)
    value_activity_field = {
        name:index for index,name in enumerate(value_activity_record_schema)}
    value_activity_projection_fibers = tuple(
        (name,_contracted_witnesses(
            value_activity_records,
            lambda record,index=index:record[index]))
        for index,name in enumerate(value_activity_record_schema))

    projected_value_relation_fibers = _contracted_witnesses(
        arrow_activity_records,
        lambda record:(
            record[arrow_activity_field['input-value']],
            record[arrow_activity_field['output-value']]))
    projected_value_relation = tuple(
        pair for pair,_ in projected_value_relation_fibers)
    projected_value_domain = _typed_unique(
        reader[source] for source in domain_sources)
    availability_failures = tuple(
        record for record in value_activity_records
        if not record[value_activity_field['availability-saturated']])
    output_failures = tuple(
        record for record in value_activity_records
        if not record[value_activity_field['output-constant']])
    availability_saturated = not availability_failures
    output_constant = not output_failures
    descends = availability_saturated and output_constant
    projected_value_function = None
    projected_value_function_domain = None
    if output_constant:
        projected_value_function = tuple(
            (record[value_activity_field['Nominal']],
             record[value_activity_field['output-image']][0])
            for record in value_activity_records
            if record[value_activity_field[
                'addressed-witnessed-source-action-returns']])
        projected_value_function_domain = projected_value_domain
    descended_partial_value_function = None
    descended_value_domain = None
    if descends:
        descended_partial_value_function = projected_value_function
        descended_value_domain = projected_value_domain

    order_message = (
        'Value order carrier must contain addressed (identity, left, right) triples')
    try:
        value_orders = tuple(tuple(record) for record in value_order_carrier)
    except (TypeError,ValueError) as error:
        raise ValueError(order_message) from error
    if any(len(record) != 3 for record in value_orders):
        raise ValueError(order_message)
    value_order_ids = _validated_source_identities(
        identity for identity,_,_ in value_orders)
    attained_values = tuple(value for value,_ in reader_fibers)
    if any(not _typed_contains(left,attained_values) or
           not _typed_contains(right,attained_values)
           for _,left,right in value_orders):
        raise ValueError(
            'Every supplied value-order endpoint must be an attained reader value')

    def value_activity_for(value):
        matches = tuple(
            record for record in value_activity_records
            if _typed_equal(record[value_activity_field['Nominal']],value))
        if len(matches) != 1:
            raise ValueError('Attained value must have one value-activity record')
        return matches[0]

    value_order_activity_record_schema = (
        'value-order-identity','left-value','right-value',
        'left-value-context','right-value-context',
        'left-value-activity','right-value-activity')
    value_order_activity_records = tuple(
        (identity,left,right,
         value_activity_for(left)[value_activity_field['context']],
         value_activity_for(right)[value_activity_field['context']],
         value_activity_for(left),value_activity_for(right))
        for identity,left,right in value_orders)
    value_order_readers = {
        name:{record[0]:record[index]
              for record in value_order_activity_records}
        for index,name in enumerate(
            value_order_activity_record_schema[1:],1)}
    value_order_joint = _typed_unique(
        tuple(table[identity] for table in value_order_readers.values())
        for identity in value_order_ids)
    value_order_scene = equipoise_scene(
        value_order_ids,value_order_readers,value_order_joint)
    value_order_projection_fibers = tuple(
        (name,_contracted_witnesses(
            value_order_activity_records,
            lambda record,index=index:record[index]))
        for index,name in enumerate(value_order_activity_record_schema))
    value_order_pair_fibers = _contracted_witnesses(
        value_order_activity_records,lambda record:(record[1],record[2]))

    source_value_context_relation = tuple(
        (source,value_witness_by_source[source],context_by_source[source],
         reader[source]) for source in sources)
    source_value_context_projection_fibers = tuple(
        (name,_contracted_witnesses(
            source_value_context_relation,
            lambda record,index=index:record[index]))
        for index,name in enumerate((
            'source-occurrence','reader-value-witness','value-context',
            'input-value')))
    return {
        'kind':'addressed_reader_value_arrow_activity',
        'sources':sources,'reader_name':reader_name,
        'reader_graph':reader_graph,'reader_fibers':reader_fibers,
        'reader_scene':reader_scene,'reader_value_context':value_context,
        'reader_value_context_scene':value_context['context_scene'],
        'supplied_arrow_carrier':arrows,'arrow_identities':arrow_ids,
        'arrow_scene':arrow_scene,
        'arrow_activity_record_schema':arrow_activity_record_schema,
        'arrow_activity_records':arrow_activity_records,
        'arrow_projection_fibers':arrow_projection_fibers,
        'source_value_context_relation':source_value_context_relation,
        'source_value_context_projection_fibers':
            source_value_context_projection_fibers,
        'domain_sources':domain_sources,
        'outside_domain_sources':outside_domain_sources,
        'value_activity_record_schema':value_activity_record_schema,
        'value_activity_records':value_activity_records,
        'value_activity_projection_fibers':value_activity_projection_fibers,
        'supplied_value_order_carrier':value_orders,
        'value_order_identities':value_order_ids,
        'value_order_scene':value_order_scene,
        'value_order_activity_record_schema':
            value_order_activity_record_schema,
        'value_order_activity_records':value_order_activity_records,
        'value_order_projection_fibers':value_order_projection_fibers,
        'value_order_pair_fibers':value_order_pair_fibers,
        'availability_saturation_failures':availability_failures,
        'output_constancy_failures':output_failures,
        'projected_value_relation':projected_value_relation,
        'projected_value_relation_fibers':projected_value_relation_fibers,
        'projected_value_domain':projected_value_domain,
        'projected_value_function':projected_value_function,
        'projected_value_function_domain':projected_value_function_domain,
        'availability_saturated':availability_saturated,
        'output_constant_on_available_fibers':output_constant,
        'descends':descends,
        'descended_partial_value_function':
            descended_partial_value_function,
        'descended_value_domain':descended_value_domain,
        'empty_domain':not domain_sources}


def witnessed_clause_activity_order_way_relation(
        clause_source_relation, activity, cascade, witness_records):
    """Join addressed clause/source witnesses to an activity, Order and WAY.

    ``clause_source_relation`` is a registry of explicit
    ``(witness_id, clause_occurrence, source_occurrence)`` triples.  Each
    supplied join record is either

    ``(join_id, clause_source_witness, clause, source,``
    `` reader_value_witness, value_context, arrow_id,``
    `` returned_order, returned_way)``

    or the same record followed by one explicitly supplied
    ``value_order_identity``.  When present, that order occurrence must be the
    supplied input/output value pair of the addressed arrow.  The joined return
    carries both this separate value-order occurrence and the cascade Order's
    own activity-order coordinate; it does not identify or complete them.

    The clause/source pair must occur with that exact witness in the supplied
    source relation.  Every remaining coordinate is checked against the
    addressed activity and the cascade's authoritative
    returned-Order/returned-WAY relation.  No equality of displayed clause,
    source, value or arrow labels is used to infer a missing incidence.
    Parallel arrows therefore produce parallel joined occurrences, and every
    projection returns their exact inverse witness fiber.  The complete
    value-activity record is joined by its unique typed context/reader
    incidence and kept separately from the individual addressed arrow.
    It retains the entire source fiber and all parallel action returns.
    """
    source_message = (
        'Clause/source relation must contain witness, clause and source')
    try:
        clause_sources = tuple(
            tuple(record) for record in clause_source_relation)
    except (TypeError,ValueError) as error:
        raise ValueError(source_message) from error
    if any(len(record) != 3 for record in clause_sources):
        raise ValueError(source_message)
    _validated_source_identities(record[0] for record in clause_sources)
    if (not isinstance(activity,dict) or
            activity.get('kind') != 'addressed_reader_value_arrow_activity'):
        raise ValueError('An addressed reader/value arrow activity is required')
    if (not isinstance(cascade,dict) or
            cascade.get('kind') != 'equipoise_scene_cascade'):
        raise ValueError('An Equipoise scene cascade is required')
    message = (
        'Join witnesses require id, clause/source witness, clause, source, '
        'value witness, context, arrow, returned Order, returned WAY and '
        'optionally one value order')
    try:
        supplied = tuple(tuple(record) for record in witness_records)
    except (TypeError,ValueError) as error:
        raise ValueError(message) from error
    if any(len(record) not in (9,10) for record in supplied):
        raise ValueError(message)
    join_ids = _validated_source_identities(record[0] for record in supplied)
    sources = tuple(activity['sources'])
    arrow_schema = tuple(activity['arrow_activity_record_schema'])
    arrow_field = {name:index for index,name in enumerate(arrow_schema)}
    arrow_records = tuple(activity['arrow_activity_records'])
    value_order_records = tuple(activity['value_order_activity_records'])
    order_records = dict(cascade['returned_order_records'])
    way_records = dict(cascade['returned_way_records'])
    order_way_records = tuple(cascade['returned_order_way_relation'])
    source_context_records = tuple(activity['source_value_context_relation'])
    complete_schema = (
        'context','reader-name','Nominal','Ordinal',
        'in-domain-Ordinal','outside-domain-Ordinal',
        'addressed-witnessed-source-action-returns','output-image',
        'availability-saturated','output-constant','descends',
        'descent-status','Cardinal','relative-NOT')
    complete_message = (
        'Complete value activity requires the declared record schema and arity')
    try:
        complete_supplied_schema = tuple(activity['value_activity_record_schema'])
        complete_records = tuple(
            tuple(record) for record in activity['value_activity_records'])
    except (KeyError,TypeError,ValueError) as error:
        raise ValueError(complete_message) from error
    if (complete_supplied_schema != complete_schema or
            any(len(record) != len(complete_schema)
                for record in complete_records)):
        raise ValueError(complete_message)
    reader_name = activity['reader_name']
    reader_graph = tuple(activity['reader_graph'])
    context_records = tuple(activity['reader_value_context']['context_records'])

    def complete_value_activity(context, source, value_witness, arrow_record):
        matches = tuple(
            record for record in complete_records
            if (_typed_equal(record[0],context) and
                _typed_equal(record[1],reader_name)))
        if len(matches) != 1:
            raise ValueError(
                'Value context and reader lack one complete value activity')
        record = matches[0]
        context_matches = tuple(
            value_record for value_record in context_records
            if (_typed_equal(value_record[0],context) and
                _typed_equal(value_record[1],reader_name)))
        if len(context_matches) != 1:
            raise ValueError(
                'Complete value activity lacks one reader-value context')
        context_record = context_matches[0]
        nominal = context_record[2]
        ordinal = tuple(context_record[3])
        source_context_fiber = tuple(
            (value_record[0],value_record[1])
            for value_record in source_context_records
            if _typed_equal(value_record[2],context))
        graph_sources = tuple(occurrence for occurrence,_ in reader_graph)
        reader_fiber = tuple(
            occurrence for occurrence,value in reader_graph
            if _typed_equal(value,nominal))
        ordinal_sources = tuple(member[0] for member in ordinal)
        selected = (source,value_witness)
        if (len(_typed_unique(graph_sources)) != len(graph_sources) or
                not _typed_same_family(graph_sources,sources) or
                len(_typed_unique(ordinal)) != len(ordinal) or
                not _typed_same_family(ordinal,source_context_fiber) or
                not _typed_same_family(ordinal_sources,reader_fiber) or
                sum(_typed_equal(member,selected) for member in ordinal) != 1 or
                not _typed_equal(
                    nominal,arrow_record[arrow_field['input-value']])):
            raise ValueError(
                'Complete value activity disagrees with its source/reader fiber')
        for occurrence,witness in ordinal:
            value_matches = tuple(
                value for graph_source,value in reader_graph
                if _typed_equal(graph_source,occurrence))
            incidence_matches = tuple(
                value_record for value_record in source_context_records
                if (_typed_equal(value_record[0],occurrence) and
                    _typed_equal(value_record[1],witness) and
                    _typed_equal(value_record[2],context)))
            if (len(value_matches) != 1 or len(incidence_matches) != 1 or
                    not _typed_equal(value_matches[0],nominal) or
                    not _typed_equal(incidence_matches[0][3],nominal)):
                raise ValueError(
                    'Complete value activity member lacks its witnessed reader value')
        outside_members = []
        for occurrence,value in reader_graph:
            if _typed_equal(value,nominal):
                continue
            outside_incidence = tuple(
                value_record for value_record in source_context_records
                if _typed_equal(value_record[0],occurrence))
            if (len(outside_incidence) != 1 or
                    not _typed_equal(outside_incidence[0][3],value)):
                raise ValueError(
                    'Complete value activity complement lacks its reader witness')
            outside_members.append((occurrence,outside_incidence[0][1],value))
        relative_not = tuple(context_record[5])
        if (not _typed_equal(context_record[4],len(ordinal)) or
                len(_typed_unique(relative_not)) != len(relative_not) or
                not _typed_same_family(relative_not,tuple(outside_members))):
            raise ValueError(
                'Complete value activity count or complement disagrees with its reader fiber')
        context_arrows = tuple(
            value_record for value_record in arrow_records
            if _typed_equal(value_record[arrow_field['value-context']],context))
        for value_record in context_arrows:
            arrow_source = value_record[arrow_field['source-occurrence']]
            arrow_target = value_record[arrow_field['target-occurrence']]
            arrow_witness = value_record[arrow_field['reader-value-witness']]
            source_values = tuple(
                value for occurrence,value in reader_graph
                if _typed_equal(occurrence,arrow_source))
            target_values = tuple(
                value for occurrence,value in reader_graph
                if _typed_equal(occurrence,arrow_target))
            if (sum(_typed_equal(member,(arrow_source,arrow_witness))
                    for member in ordinal) != 1 or
                    len(source_values) != 1 or len(target_values) != 1 or
                    not _typed_equal(source_values[0],nominal) or
                    not _typed_equal(
                        value_record[arrow_field['input-value']],nominal) or
                    not _typed_equal(
                        value_record[arrow_field['output-value']],target_values[0])):
                raise ValueError(
                    'Complete value activity arrow lacks its witnessed reader return')
        returns = tuple(
            (value_record[arrow_field['arrow-identity']],
             value_record[arrow_field['source-occurrence']],
             value_record[arrow_field['reader-value-witness']],
             value_record[arrow_field['target-occurrence']],
             value_record[arrow_field['output-value']])
            for value_record in context_arrows)
        available = tuple(
            member for member in ordinal
            if any(_typed_equal(member[0],value_record[1])
                   for value_record in returns))
        unavailable = tuple(
            member for member in ordinal
            if not _typed_contains(member,available))
        image = _typed_unique(value_record[4] for value_record in returns)
        saturated = not available or not unavailable
        constant = len(image) <= 1
        descends = saturated and constant
        status = (
            'descends' if descends else
            'availability-and-output-failure'
            if not saturated and not constant else
            'availability-failure' if not saturated else 'output-failure')
        expected = (
            context,reader_name,nominal,ordinal,available,unavailable,
            returns,image,saturated,constant,descends,status,
            context_record[4],context_record[5])
        if not _typed_equal(record,expected):
            raise ValueError(
                'Complete value activity does not retain its full witnessed return')
        return record

    normalized = []
    for supplied_record in supplied:
        (join_id,clause_source_witness,clause,source,value_witness,context,
         arrow_id,order_key,way_key) = supplied_record[:9]
        value_order_is_supplied = len(supplied_record) == 10
        supplied_value_order = (
            supplied_record[9] if value_order_is_supplied else None)
        clause_source_matches = tuple(
            record for record in clause_sources
            if (_typed_equal(record[0],clause_source_witness) and
                _typed_equal(record[1],clause) and
                _typed_equal(record[2],source)))
        if len(clause_source_matches) != 1:
            raise ValueError(
                'Clause, source and source-reading witness lack one incidence')
        if not _typed_contains(source,sources):
            raise ValueError('Clause witness names an undeclared source occurrence')
        source_matches = tuple(
            record for record in source_context_records
            if (_typed_equal(record[0],source) and
                _typed_equal(record[1],value_witness) and
                _typed_equal(record[2],context)))
        if len(source_matches) != 1:
            raise ValueError(
                'Supplied source, value witness and context do not form one incidence')
        arrow_matches = tuple(
            record for record in arrow_records
            if (_typed_equal(
                    record[arrow_field['arrow-identity']],arrow_id) and
                _typed_equal(
                    record[arrow_field['source-occurrence']],source) and
                _typed_equal(
                    record[arrow_field['reader-value-witness']],
                    value_witness) and
                _typed_equal(
                    record[arrow_field['value-context']],context)))
        if len(arrow_matches) != 1:
            raise ValueError(
                'Supplied arrow lacks the stated source/value incidence')
        arrow_record = arrow_matches[0]
        complete_record = complete_value_activity(
            context,source,value_witness,arrow_record)
        if not value_order_is_supplied:
            value_order_identity = ('unprovided-value-order',)
            value_order_occurrence = ('unprovided-value-order',)
        else:
            value_order_matches = tuple(
                record for record in value_order_records
                if (_typed_equal(record[0],supplied_value_order) and
                    _typed_equal(
                        record[1],
                        arrow_record[arrow_field['input-value']]) and
                    _typed_equal(
                        record[2],
                        arrow_record[arrow_field['output-value']])))
            if len(value_order_matches) != 1:
                raise ValueError(
                    'Supplied value order lacks the arrow input/output pair')
            value_order_identity = ('supplied-value-order',supplied_value_order)
            value_order_occurrence = (
                'supplied-value-order',value_order_matches[0])
        if order_key not in order_records or way_key not in way_records:
            raise ValueError('Supplied Order or WAY is outside the cascade')
        order_record = order_records[order_key]
        placed = order_record['placed_stage_incidence']
        if (not _typed_equal(placed[0][1],arrow_id) or
                not _typed_equal(placed[1][2],source) or
                not _typed_equal(
                    placed[3][2],
                    arrow_record[arrow_field['target-occurrence']])):
            raise ValueError(
                'Supplied returned Order lacks the stated arrow/source/target')
        order_way_matches = tuple(
            record for record in order_way_records
            if (_typed_equal(record[1],order_key) and
                _typed_equal(record[2],way_key)))
        if len(order_way_matches) != 1:
            raise ValueError(
                'Supplied returned Order and WAY lack their witnessed relation')
        normalized.append((
            join_id,clause_source_witness,clause,source,
            value_witness,context,arrow_id,
            arrow_record,value_order_identity,value_order_occurrence,
            order_key,order_record['activity_order_relation'],
            way_key,order_way_matches[0][0],complete_record))
    normalized = tuple(normalized)
    coordinate_names = (
        'join-identity','clause-source-witness','clause-occurrence',
        'source-occurrence',
        'reader-value-witness','value-context','arrow-identity',
        'addressed-arrow-activity-occurrence','value-order-identity',
        'value-order-activity-occurrence','returned-order',
        'cascade-activity-order','returned-way','order-way-witness',
        'complete-value-activity-occurrence')
    readers = {
        name:{record[0]:record[index] for record in normalized}
        for index,name in enumerate(coordinate_names[1:],1)}
    joint = tuple(
        tuple(table[join_id] for table in readers.values())
        for join_id in join_ids)
    scene = equipoise_scene(join_ids,readers,joint)
    projection_fibers = tuple(
        (name,_contracted_witnesses(
            normalized,lambda record,index=index:record[index]))
        for index,name in enumerate(coordinate_names))
    return {
        'kind':'witnessed_clause_activity_order_way_relation',
        'clause_source_relation':clause_sources,
        'activity':activity,'cascade':cascade,
        'record_schema':coordinate_names,'records':normalized,
        'scene':scene,'projection_fibers':projection_fibers}


def partial_reader_action_descent(sources, reader, source_action,
                                  reader_value_context=None,
                                  reader_name='reader'):
    """Return the exact finite descent test for a supplied partial source action.

    ``reader`` is total on the declared source carrier ``L``. ``source_action``
    is a possibly empty typed pair registry for a partial function ``T:D->L``.
    The return keeps the original action graph, the canonical value contexts of
    :func:`reader_value_context_scene`, each availability split
    ``F_y intersect D`` / ``F_y minus D``, and every witnessed projected pair
    ``(g(x),g(T(x)))``.  A partial value function preserving availability on
    ``g(L)`` exists exactly when the domain is saturated on every reader fiber
    and the projected output
    is constant on every available fiber.  This is the availability-preserving
    descent.  The weaker projected function on ``g(D)`` needs output constancy
    alone; its value function and domain are returned separately.  The empty
    domain returns both exact empty partial functions.
    """
    sources,readers = _validated_readers(sources,{reader_name:reader})
    reader = readers[reader_name]
    message = 'Source action must be a typed pair registry for a partial function'
    try:
        supplied_action = tuple(source_action.items()) \
            if hasattr(source_action,'items') else tuple(source_action)
        supplied_action = tuple(tuple(record) for record in supplied_action)
    except (TypeError,ValueError) as error:
        raise ValueError(message) from error
    if any(len(record) != 2 for record in supplied_action):
        raise ValueError(message)
    action_sources = tuple(source for source,_ in supplied_action)
    _validated_source_identities(action_sources)
    if any(not _typed_contains(source,sources) for source in action_sources):
        raise ValueError('Source action domain must lie in the declared carrier')
    if any(not _typed_contains(target,sources)
           for _,target in supplied_action):
        raise ValueError('Source action targets must lie in the declared carrier')
    domain_sources = tuple(
        source for source in sources if _typed_contains(source,action_sources))
    outside_domain_sources = tuple(
        source for source in sources
        if not _typed_contains(source,domain_sources))
    action = _validated_source_mapping(domain_sources,supplied_action,message)
    source_action_graph = tuple(
        (source,action[source]) for source in domain_sources)

    reader_graph = tuple((source,reader[source]) for source in sources)
    reader_fibers = _classes(sources,reader)
    if reader_value_context is None:
        reader_joint_relation = _typed_unique(
            (reader[source],) for source in sources)
        reader_scene = equipoise_scene(
            sources,{reader_name:reader},reader_joint_relation)
        reader_rainbow = relation_rainbow(
            sources,{reader_name:reader})
        value_context = reader_value_context_scene(
            reader_scene,reader_rainbow,(reader_name,))
    else:
        value_context = reader_value_context
        if (value_context.get('kind') != 'reader_value_context_scene' or
                not _typed_equal(
                    tuple(value_context.get('parent_scene',{}).get(
                        'sources',())),sources)):
            raise ValueError(
                'Reused reader-value context must retain the declared sources')
        reader_scene = value_context['parent_scene']
        parent_tables = {
            name:dict(records) for name,records in reader_scene['reader_tables']}
        parent_names = tuple(parent_tables)
        if (not _typed_contains(reader_name,parent_names) or
                any(not _typed_equal(
                        parent_tables[reader_name][source],reader[source])
                    for source in sources)):
            raise ValueError(
                'Reused reader-value context must retain the selected reader')
        canonical_names = tuple(
            name for name,_ in
            value_context.get('canonical_reader_value_links',()))
        if not _typed_contains(reader_name,canonical_names):
            raise ValueError(
                'Reused reader-value context lacks the canonical selected reader')
    context_records = tuple(
        record for record in value_context['context_records']
        if _typed_equal(record[1],reader_name))
    if sources and not context_records:
        raise ValueError(
            'Reader-value context has no attained context for the selected reader')
    value_witness_by_source = {
        source:witness for witness,name,_,source,_ in
        value_context['reader_value_witness_records']
        if _typed_equal(name,reader_name)}
    if tuple(value_witness_by_source) != sources:
        raise ValueError(
            'Reader-value context does not cover the selected reader sources')

    value_context_links = tuple(
        (('partial-reader-action-value-context',context),name,value,context)
        for context,name,value,_,_,_ in context_records)
    value_context_link_projection_fibers = (
        ('reader-value',_contracted_witnesses(
            value_context_links,lambda record:(record[1],record[2]))),
        ('value-context',_contracted_witnesses(
            value_context_links,lambda record:record[3])))

    value_activity_record_schema = (
        'context','reader-name','Nominal','Ordinal',
        'in-domain-Ordinal','outside-domain-Ordinal',
        'witnessed-source-action-returns','output-image',
        'availability-saturated','output-constant','descends',
        'descent-status','Cardinal','relative-NOT')
    activity_field = {
        name:index for index,name in enumerate(value_activity_record_schema)}
    value_activity_records = []
    for context,name,value,ordinal_members,cardinal,relative_not in \
            context_records:
        available_members = tuple(
            member for member in ordinal_members
            if _typed_contains(member[0],domain_sources))
        unavailable_members = tuple(
            member for member in ordinal_members
            if not _typed_contains(member[0],domain_sources))
        saturated = not available_members or not unavailable_members
        witnessed_action_records = tuple(
            (source,witness,action[source],reader[action[source]])
            for source,witness in available_members)
        output_images = _typed_unique(
            output for _,_,_,output in witnessed_action_records)
        constant = len(output_images) <= 1
        local_descends = saturated and constant
        if local_descends:
            descent_status = 'descends'
        elif not saturated and not constant:
            descent_status = 'availability-and-output-failure'
        elif not saturated:
            descent_status = 'availability-failure'
        else:
            descent_status = 'output-failure'
        value_activity_records.append((
            context,name,value,ordinal_members,
            available_members,unavailable_members,
            witnessed_action_records,output_images,
            saturated,constant,local_descends,descent_status,
            cardinal,relative_not))
    value_activity_records = tuple(value_activity_records)

    # These compatibility projections are deliberately derived from the one
    # joined activity record.  Availability and returned outputs are two
    # projections of the same situated source/value/action occurrence, not
    # separately assembled cases.
    availability_records = tuple(
        (record[activity_field['context']],
         record[activity_field['reader-name']],
         record[activity_field['Nominal']],
         record[activity_field['Ordinal']],
         record[activity_field['in-domain-Ordinal']],
         record[activity_field['outside-domain-Ordinal']],
         record[activity_field['availability-saturated']])
        for record in value_activity_records)
    value_action_records = tuple(
        (record[activity_field['context']],
         record[activity_field['reader-name']],
         record[activity_field['Nominal']],
         tuple((source,target,output)
               for source,_,target,output in
               record[activity_field['witnessed-source-action-returns']]),
         record[activity_field['output-image']],
         record[activity_field['output-constant']])
        for record in value_activity_records)
    value_action_witness_records = tuple(
        (record[activity_field['context']],
         record[activity_field['reader-name']],
         record[activity_field['Nominal']],
         record[activity_field['witnessed-source-action-returns']])
        for record in value_activity_records)
    availability_saturation_failures = tuple(
        record for record in availability_records if not record[-1])
    output_constancy_failures = tuple(
        record for record in value_action_records if not record[-1])

    source_action_value_witness_graph = tuple(
        (source,value_witness_by_source[source],reader[source],target,
         reader[target])
        for source,target in source_action_graph)
    projected_value_relation_fibers = _contracted_witnesses(
        source_action_value_witness_graph,lambda record:(record[2],record[4]))
    projected_value_relation = tuple(
        pair for pair,_ in projected_value_relation_fibers)
    projected_value_domain = _typed_unique(
        reader[source] for source in domain_sources)
    availability_saturated = not availability_saturation_failures
    output_constant = not output_constancy_failures
    descends = availability_saturated and output_constant
    projected_value_function = None
    projected_value_function_domain = None
    if output_constant:
        projected_value_function = tuple(
            (value,output_images[0])
            for _,_,value,action_records,output_images,_ in value_action_records
            if action_records)
        projected_value_function_domain = projected_value_domain
    descended_partial_value_function = None
    descended_value_domain = None
    if descends:
        descended_partial_value_function = tuple(
            (value,output_images[0])
            for _,_,value,action_records,output_images,_ in value_action_records
            if action_records)
        descended_value_domain = tuple(
            value for _,_,value,action_records,_,_ in value_action_records
            if action_records)

    addressed_arrow_activity = addressed_reader_value_arrow_activity(
        sources,reader,
        tuple((('partial-reader-action-arrow',index,source),source,target)
              for index,(source,target) in enumerate(source_action_graph)),
        reader_value_context=value_context,reader_name=reader_name)
    addressed_projection = tuple(
        (record[1],record[3],record[5],record[2],record[6])
        for record in addressed_arrow_activity['arrow_activity_records'])
    if (not _typed_equal(
            addressed_projection,source_action_value_witness_graph) or
            not _typed_equal(
                addressed_arrow_activity['projected_value_relation'],
                projected_value_relation) or
            not _typed_equal(
                addressed_arrow_activity['projected_value_function'],
                projected_value_function) or
            addressed_arrow_activity['availability_saturated'] !=
                availability_saturated or
            addressed_arrow_activity['output_constant_on_available_fibers'] !=
                output_constant or
            addressed_arrow_activity['descends'] != descends or
            not _typed_equal(
                addressed_arrow_activity['descended_partial_value_function'],
                descended_partial_value_function)):
        raise ValueError(
            'Partial-function projection disagrees with its addressed arrows')

    return {
        'kind':'partial_reader_action_descent',
        'sources':sources,'reader_name':reader_name,
        'reader_graph':reader_graph,'reader_fibers':reader_fibers,
        'reader_scene':reader_scene,'reader_value_context':value_context,
        'reader_value_context_scene':value_context['context_scene'],
        'addressed_arrow_activity':addressed_arrow_activity,
        'reader_value_context_links':value_context_links,
        'reader_value_context_link_projection_fibers':
            value_context_link_projection_fibers,
        'supplied_source_action_registry':supplied_action,
        'domain_sources':domain_sources,
        'outside_domain_sources':outside_domain_sources,
        'source_action_graph':source_action_graph,
        'source_action_value_witness_graph':
            source_action_value_witness_graph,
        'availability_records':availability_records,
        'value_activity_record_schema':value_activity_record_schema,
        'value_activity_records':value_activity_records,
        'availability_saturation_failures':
            availability_saturation_failures,
        'value_action_records':value_action_records,
        'value_action_witness_records':value_action_witness_records,
        'output_constancy_failures':output_constancy_failures,
        'projected_value_relation':projected_value_relation,
        'projected_value_relation_fibers':projected_value_relation_fibers,
        'projected_value_domain':projected_value_domain,
        'projected_value_function':projected_value_function,
        'projected_value_function_domain':projected_value_function_domain,
        'availability_saturated':availability_saturated,
        'output_constant_on_available_fibers':output_constant,
        'descends':descends,
        'descended_partial_value_function':descended_partial_value_function,
        'descended_value_domain':descended_value_domain,
        'empty_domain':not domain_sources}


def marked_position_scan_carriers(extents, marker='____', radix=None,
                                  radix_steps=1):
    """Return the native marked-position readers and reversal-arrow carrier.

    This is the shared finite source layer used by both the complete reversal
    proof and the dinal polarity scan.  It stops before building the Rainbow,
    descended actions and two-stage cascade, because those are consequences to
    verify in ``marked_position_reversal_cascade`` rather than prerequisites
    for reading the eight native coordinates or the reversal-arrow label.
    """
    extents = tuple(extents)
    if (not extents or len(set(extents)) != len(extents) or
            any(type(length) is not int or length < 2 for length in extents)):
        raise ValueError('Marked-position extents must be distinct integers at least two')
    sources = tuple((length,position) for length in extents
                    for position in range(length))
    marked_records = {}
    for length,position in sources:
        unmarked = tuple(('unmarked-position',length,index)
                         for index in range(length))
        if any(_typed_equal(marker,value) for value in unmarked):
            raise ValueError('Marker must differ from generated unmarked positions')
        word = tuple(marker if index == position else unmarked[index]
                     for index in range(length))
        marked_records[(length,position)] = \
            marked_occurrence_coordinate_family(
                word,marker,radix=radix,radix_steps=radix_steps)

    selected = {
        source:dict(record['situated_mode_readings'])
        for source,record in marked_records.items()}
    reader_names = (
        'Cardinal','Ordinal-record','Nominal','Natural','Rational','Integral',
        'Fractional','Decimal')
    selected_names = {
        'Cardinal':'Cardinal','Ordinal-record':'Ordinal','Nominal':'Nominal',
        'Natural':'Natural','Rational':'Rational','Integral':'Integral',
        'Fractional':'Fractional','Decimal':'Decimal'}
    readers = {
        name:{source:selected[source][selected_names[name]] for source in sources}
        for name in reader_names}
    ratio_radix_equipoise_incidence = (() if radix is None else tuple(
        (source,readers['Rational'][source],readers['Decimal'][source],
         dict(marked_records[source]['ratio_radix_equipoise_records'])[
             'endpoint-position']['joint_reading'])
        for source in sources))
    if any(
            joint != ('ratio-radix-equipoise',frozenset((
                ('Rational',(
                    'rational-class',rational[1].numerator,
                    rational[1].denominator)),
                ('Radix',decimal[1]))))
            for _,rational,decimal,joint in
            ratio_radix_equipoise_incidence):
        raise ValueError(
            'Ratio-radix incidence does not project to its supplied readers')
    reversal = {
        source:(source[0],source[0]-1-source[1]) for source in sources}
    arrow_sources = tuple(
        ('marked-position-reversal',source) for source in sources)
    ordering_operation = {
        identity:('reverse-within-extent',source[0])
        for identity,source in zip(arrow_sources,sources)}
    return {
        'kind':'marked-position-scan-carriers','extents':extents,
        'sources':sources,'marked_records':tuple(marked_records.items()),
        'reader_names':reader_names,
        'readers':tuple((name,tuple(table.items()))
                        for name,table in readers.items()),
        'ratio_radix_equipoise_incidence':
            ratio_radix_equipoise_incidence,
        'ratio_radix_projection_order_is_serialization_only':(
            ('not-applicable','radix-not-declared') if radix is None else
            True),
        'radix_subsystem':(
            ('not-applied','radix-not-declared') if radix is None else
            ('applied',radix,radix_steps)),
        'reversal':tuple(reversal.items()),
        'arrow_sources':arrow_sources,
        'ordering_operation':ordering_operation}


def marked_position_reversal_cascade(extents, marker='____', radix=None,
                                     radix_steps=1):
    """Return the varying-extent Q-star scene and its exact reversal cascade.

    ``extents`` supplies the container order; every ``N`` contributes the
    addressed sources ``(N,s)`` for ``0 <= s < N``. The eight selected
    source-native coordinates are co-readers on one atomic scene.  The eighth
    is the Decimal radix projection.  The Rational and Decimal readings are
    also retained as projections of one order-free local incidence.  This is
    an optional subsystem of the table scene: it does not supply or replace
    the scene's complete AND incidence, and neither projection is a
    prerequisite for the other.
    Cardinal, Ordinal and Nominal are retained as typed coordinates of the same
    source graph in both displayed coordinate orders; neither order is promoted
    to an acquisition cascade.

    The container reversal ``rho(N,s)=(N,N-1-s)`` is one source action. Each
    coordinate's actual partial source/action descent supplies its exact value
    transport when its returned outputs are constant on the reader fibers.
    Natural and the separately derived Ordinal core omit ``N``: on one extent
    they also descend, while distinct multiple extents give their witnessed
    many-valued reversal relations. Those relations and inverse fibers remain
    returned in either case. The one-stage
    transition retains source, arrow and target roles in one activity; the
    two-stage cascade verifies ``rho`` squared on every addressed source while
    retaining the intermediate container. The ``ordinary-convention`` arrow
    reader is exactly the position order of that supplied container; no
    convention beyond it or hierarchy between the co-readers is inferred.
    For every reader and every
    attained value, ``reader_value_fibers_and_labeled_complements`` separately
    returns the source fiber and all other source/value occurrences in the
    supplied finite scene.  This keeps value-relative NOT distinct from rho
    and from native Boolean NOT.  The returned ``source_reversal`` is therefore
    named only for the source action it records.
    """
    scan_carriers = marked_position_scan_carriers(
        extents,marker,radix=radix,radix_steps=radix_steps)
    extents = scan_carriers['extents']
    sources = scan_carriers['sources']
    marked_records = dict(scan_carriers['marked_records'])
    reader_names = scan_carriers['reader_names']
    readers = {name:dict(records)
               for name,records in scan_carriers['readers']}
    reversal = dict(scan_carriers['reversal'])
    joint_relation = _typed_unique(
        tuple(readers[name][source] for name in reader_names)
        for source in sources)
    scene = equipoise_scene(sources,readers,joint_relation)
    rainbow = relation_rainbow(sources,readers)
    reader_value_context = reader_value_context_scene(
        scene,rainbow,reader_names)
    reversed_readers = {
        name:{source:table[reversal[source]] for source in sources}
        for name,table in readers.items()}
    reader_action_descents = {
        name:partial_reader_action_descent(
            sources,readers[name],tuple(reversal.items()),
            reader_value_context=reader_value_context,
            reader_name=name)
        for name in reader_names}
    descended_names = tuple(
        name for name in reader_names
        if reader_action_descents[name]['descends'])
    reader_transports = {
        name:reader_action_descents[name][
            'descended_partial_value_function']
        for name in descended_names}
    natural_descent = reader_action_descents['Natural']
    natural_witnessed_graph = tuple(
        (source,input_value,output)
        for source,_,input_value,_,output in
        natural_descent['source_action_value_witness_graph'])
    if not natural_descent['availability_saturated']:
        raise ValueError(
            'Natural reversal did not retain total source availability')
    natural_reversal_contracted_fibers = _contracted_witnesses(
        natural_witnessed_graph,lambda record:(record[1],record[2]))
    ordinal_core = {
        source:('one-based-position',source[1]+1) for source in sources}
    reversed_ordinal_core = {
        source:ordinal_core[reversal[source]] for source in sources}
    ordinal_core_action_descent = partial_reader_action_descent(
        sources,ordinal_core,tuple(reversal.items()))
    ordinal_core_witnessed_graph = tuple(
        (source,input_value,output)
        for source,_,input_value,_,output in
        ordinal_core_action_descent['source_action_value_witness_graph'])
    if not ordinal_core_action_descent['availability_saturated']:
        raise ValueError(
            'Ordinal-core reversal did not retain total source availability')
    ordinal_core_reversal_contracted_fibers = _contracted_witnesses(
        ordinal_core_witnessed_graph,lambda record:(record[1],record[2]))

    arrows = tuple(
        (('marked-position-reversal',source),source,reversal[source])
        for source in sources)
    arrow_ids = tuple(identity for identity,_,_ in arrows)
    transition_readers = {
        'container-extent':{
            identity:source[0] for identity,source,_ in arrows},
        'ordinary-convention':{
            identity:('supplied-container-position-order',
                      tuple(range(source[0])))
            for identity,source,_ in arrows},
        'ordering-operation':{
            identity:('reverse-within-extent',source[0])
            for identity,source,_ in arrows},
        'source-ordination-address':{
            identity:source[1] for identity,source,_ in arrows},
        'target-ordination-address':{
            identity:target[1] for identity,_,target in arrows}}
    reversal_activity_order_relation = tuple(
        (('reversal-activity-order',source),source,
         ('container-extent',source[0]),
         ('position-in-supplied-order',source[1],tuple(range(source[0]))))
        for source in sources)
    reversal_returned_order_relation = tuple(
        (('reversal-returned-order',source),reversal[source],
         ('container-extent',source[0]),
         ('position-in-supplied-order',reversal[source][1],
          tuple(range(source[0]))))
        for source in sources)
    transition_specification = {
        'transition_occurrences':arrows,
        'reader_transports':reader_transports,
        'transition_readers':transition_readers,
        'activity_order_relation':reversal_activity_order_relation,
        'returned_order_relation':reversal_returned_order_relation}
    transition = equipoise_scene_transition(
        scene,scene,**transition_specification)
    cascade = equipoise_scene_cascade(
        (scene,scene,scene),
        (transition_specification,transition_specification))
    stage_zero_order_by_arrow = {}
    for key,record in cascade['returned_order_records']:
        if record['stage_index'] != 0:
            continue
        arrow = record['placed_stage_incidence'][0][1]
        if arrow in stage_zero_order_by_arrow:
            raise ValueError(
                'A reversal arrow selected more than one stage-zero Order')
        stage_zero_order_by_arrow[arrow] = key
    reader_value_reversal_order_relation = tuple(
        (('reader-value-reversal-order',name,source),
         witness,('marked-position-reversal',source),
         stage_zero_order_by_arrow[('marked-position-reversal',source)])
        for name in reader_names
        for source,witness,_,_,_ in
        reader_action_descents[name]['source_action_value_witness_graph'])
    if len(reader_value_reversal_order_relation) != \
            len(reader_names)*len(sources):
        raise ValueError(
            'Reader values do not cover the reversal-to-Order witness chain')
    reader_value_reversal_order_projection_fibers = (
        ('reader-value-witness',_contracted_witnesses(
            reader_value_reversal_order_relation,lambda record:record[1])),
        ('reversal-arrow',_contracted_witnesses(
            reader_value_reversal_order_relation,lambda record:record[2])),
        ('returned-order',_contracted_witnesses(
            reader_value_reversal_order_relation,lambda record:record[3])))
    cardinal_ordinal_nominal = tuple(
        (source,readers['Cardinal'][source],readers['Ordinal-record'][source],
         readers['Nominal'][source]) for source in sources)
    nominal_ordinal_cardinal = tuple(
        (source,readers['Nominal'][source],readers['Ordinal-record'][source],
         readers['Cardinal'][source]) for source in sources)
    source_reversal = tuple(reversal.items())
    return {
        'kind':'marked_position_reversal_cascade',
        'sources':sources,'supplied_extents':extents,
        'marked_records':tuple(marked_records.items()),
        'ratio_radix_equipoise_incidence':
            scan_carriers['ratio_radix_equipoise_incidence'],
        'ratio_radix_projection_order_is_serialization_only':
            scan_carriers[
                'ratio_radix_projection_order_is_serialization_only'],
        'reader_names':reader_names,'readers':tuple(
            (name,tuple(table.items())) for name,table in readers.items()),
        'scene':scene,'rainbow':rainbow,
        'source_reversal':source_reversal,
        'reader_value_context':reader_value_context,
        'reader_value_context_scene':reader_value_context['context_scene'],
        'reader_value_context_projection_fibers':
            reader_value_context['context_projection_fibers'],
        'reader_value_canonical_links':
            reader_value_context['canonical_reader_value_links'],
        'reader_value_witness_records':
            reader_value_context['reader_value_witness_records'],
        'reader_value_witness_scene':
            reader_value_context['reader_value_witness_scene'],
        'reader_value_projection_fibers':
            reader_value_context['reader_value_projection_fibers'],
        'reader_value_fiber_records':
            reader_value_context['reader_value_fiber_records'],
        'reader_value_fibers_and_labeled_complements':
            reader_value_context[
                'reader_value_fibers_and_labeled_complements'],
        'reversed_readers':tuple(
            (name,tuple(table.items())) for name,table in
            reversed_readers.items()),
        'descended_value_transports':tuple(reader_transports.items()),
        'reader_action_descents':tuple(reader_action_descents.items()),
        'reader_value_reversal_order_relation':
            reader_value_reversal_order_relation,
        'reader_value_reversal_order_projection_fibers':
            reader_value_reversal_order_projection_fibers,
        'reversal_activity_order_relation':
            reversal_activity_order_relation,
        'reversal_returned_order_relation':
            reversal_returned_order_relation,
        'natural_reversal_witness_relation':
            natural_witnessed_graph,
        'natural_reversal_contracted_fibers':
            natural_reversal_contracted_fibers,
        'ordinal_core_reader':tuple(ordinal_core.items()),
        'ordinal_core_reversal_witness_relation':
            ordinal_core_witnessed_graph,
        'ordinal_core_reversal_contracted_fibers':
            ordinal_core_reversal_contracted_fibers,
        'ordinal_core_action_descent':ordinal_core_action_descent,
        'transition_occurrences':arrows,
        'transition_arrow_ids':arrow_ids,
        'transition':transition,'cascade':cascade,
        'cardinal_ordinal_nominal_graph':cardinal_ordinal_nominal,
        'nominal_ordinal_cardinal_graph':nominal_ordinal_cardinal,
        'triad_coordinate_permutation':(2,1,0)}


TEN_VALUE_ROLE_ADDRESSES = (
    ('WHO','Cardinal'),('WHAT','Ordinal'),('WHEN','Nominal'),
    ('WHERE','Natural'),('WHY','Rational'),('HOW','Integral'),
    ('WHICH WAY','Fractional'),('AND','Decimal'),
    ('NOT','Exponenti-al'),('OR','Factori-al'))
TEN_CONTINUATION_ADDRESS = ('++++','Dimension-al')


def ten_role_closure_scene(closure_occurrence, sources, role_specifications,
                           joint_relation, source_locator=None):
    """Return one finite, ten-total-reader graph and its fibers.

    ``role_specifications`` contains exactly one
    ``(role_address, producer_law, reader)`` record for every address in
    :data:`TEN_VALUE_ROLE_ADDRESSES`.  Every reader is total on the same
    supplied source carrier.  The explicit ``joint_relation`` must be exactly
    the attained image of those ten co-readers, so a label, count or detached
    native example cannot manufacture a common-source reading.  This joint
    image does not by itself supply the scene's full incidence object; a map
    from these sources to that object would be an additional witness.

    The return keeps the inverse fiber of the joint reading and, for every
    role at every source, its value fiber, carrier-relative NOT complement and
    off-diagonal equal-reading alternatives.  These are the residuals retained
    by :func:`ten_role_closure_transition`; a later stage may refine them but
    cannot silently discard them.  Inapplicable/open roles, role-specific
    carriers, typed nulls and unbounded extents require a more general
    supplied scene incidence; this finite function does not infer them.
    ``source_locator`` is optional audit
    metadata and has no effect on those fibers.
    """
    sources = _validated_source_identities(sources)
    specifications = tuple(tuple(record) for record in role_specifications)
    if any(len(record) != 3 for record in specifications):
        raise ValueError(
            'Expected role address, native producer law and total reader')
    addresses = tuple(record[0] for record in specifications)
    if addresses != TEN_VALUE_ROLE_ADDRESSES:
        raise ValueError(
            'A complete closure needs the ten canonical role addresses in order')
    if any(record[1] is None for record in specifications):
        raise ValueError('Every ten-role reader needs its native producer law')
    readers = {address:reader for address,_,reader in specifications}
    sources,readers = _validated_readers(sources,readers)
    attained_joint_image = _typed_unique(
        tuple(readers[address][source]
              for address in TEN_VALUE_ROLE_ADDRESSES)
        for source in sources)
    joint_relation = tuple(tuple(record) for record in joint_relation)
    if not _typed_same_family(joint_relation,attained_joint_image):
        raise ValueError(
            'Joint relation must be exactly the attained ten-role image')
    description = description_closure(sources,readers)
    scene = equipoise_scene(sources,readers,joint_relation)
    if not _typed_equal(
            scene['locus_record']['description'],description['description']):
        raise ValueError('Ten-role scene and description closure must agree')
    if not _typed_same_family(
            scene['locus_record']['inside_locus_sources'],sources):
        raise ValueError('Every closure source must attain its joint reading')
    producer_laws = {
        address:law for address,law,_ in specifications}
    polarity = dinal_polarity_scan(tuple({
        'name':address,
        'role_type':'value',
        'carrier':sources,
        'domain':sources,
        'reader':readers[address],
        'carrier_name':closure_occurrence,
        'producer_law':producer_laws[address],
        'vocabulary_binding_status':'supplied-common-source-role',
        'source_locator':source_locator}
        for address in TEN_VALUE_ROLE_ADDRESSES))
    polarity_by_role = {
        record['name']:record for record in polarity['role_scans']}
    joint_fibers = tuple(scene['locus_record']['joint_fibers'])
    occurrence_records = []
    for source in sources:
        role_returns = []
        joint_values = tuple(
            readers[address][source] for address in TEN_VALUE_ROLE_ADDRESSES)
        joint_fiber = _typed_pair_lookup(joint_values,joint_fibers)
        for address in TEN_VALUE_ROLE_ADDRESSES:
            value = readers[address][source]
            role_scan = polarity_by_role[address]
            value_record = next(
                record for record in role_scan['value_fibers']
                if _typed_equal(record['value'],value))
            alternatives = tuple(
                other for other in value_record['fiber']
                if not _typed_equal(other,source))
            role_returns.append({
                'role_address':address,
                'producer_law':producer_laws[address],
                'value':value,
                'inverse_fiber':value_record['fiber'],
                'typed_NOT':value_record['typed_NOT'],
                'N_T_alternatives':alternatives})
        occurrence_records.append({
            'source_occurrence':source,
            'description_row':_typed_pair_lookup(
                source,description['description_section']),
            'joint_values':joint_values,
            'joint_inverse_fiber':joint_fiber,
            'role_returns':tuple(role_returns)})
    return {
        'kind':'ten-role-closure-scene',
        'closure_occurrence':closure_occurrence,
        'source_locator':source_locator,
        'role_addresses':TEN_VALUE_ROLE_ADDRESSES,
        'sources':sources,
        'role_reader_tables':tuple(
            (address,tuple(readers[address].items()))
            for address in TEN_VALUE_ROLE_ADDRESSES),
        'role_producer_laws':tuple(
            (address,producer_laws[address])
            for address in TEN_VALUE_ROLE_ADDRESSES),
        'joint_relation':joint_relation,
        'joint_fibers':joint_fibers,
        'description_closure':description,
        'joint_reader_separates':all(
            len(fiber) == 1 for _,fiber in joint_fibers),
        'role_polarity':polarity,
        'occurrence_records':tuple(occurrence_records),
        'scene':scene}


def ten_role_closure_transition(source_closure, target_closure,
                                transition_occurrences,
                                continuation_law, source_locator=None,
                                reader_transports=None,
                                transition_readers=None):
    """Carry one complete ten-role closure into its witnessed next container.

    The supplied transition occurrences must meet every source occurrence.
    Their actual target image, not the ambient target name, is returned as the
    next container.  The ten target readers are then restricted and evaluated
    natively on that image.  Every continuation record retains the source
    role fibers/NOT/N'T residuals beside the recomputed successor record.

    A proper target image is a valid returned closure.  A self-tessellating
    multi-stage cascade may continue only from that exact returned closure;
    :func:`ten_role_closure_cascade` therefore requires each supplied stage to
    reach the whole next closure.
    """
    if (source_closure.get('kind') != 'ten-role-closure-scene' or
            target_closure.get('kind') != 'ten-role-closure-scene'):
        raise ValueError('Expected two ten-role closure scenes')
    if continuation_law is None:
        raise ValueError('A closure continuation needs its native law')
    transitions = tuple(tuple(record) for record in transition_occurrences)
    transition = equipoise_scene_transition(
        source_closure['scene'],target_closure['scene'],transitions,
        reader_transports=reader_transports,
        transition_readers=transition_readers)
    active = tuple(transition['active_transition_occurrences'])
    reached_sources = _typed_unique(source for _,source,_ in active)
    if not _typed_same_family(reached_sources,source_closure['sources']):
        raise ValueError(
            'A complete closure step needs an active arrow from every source')
    target_image = tuple(transition['target_image'])
    if not target_image:
        raise ValueError(
            'A complete closure step needs a nonempty returned container')
    if _typed_same_family(target_image,target_closure['sources']):
        returned_closure = target_closure
    else:
        target_readers = {
            address:dict(records)
            for address,records in target_closure['role_reader_tables']}
        target_laws = dict(target_closure['role_producer_laws'])
        restricted_specifications = tuple(
            (address,target_laws[address],
             {source:target_readers[address][source]
              for source in target_image})
            for address in TEN_VALUE_ROLE_ADDRESSES)
        restricted_joint_relation = _typed_unique(
            tuple(target_readers[address][source]
                  for address in TEN_VALUE_ROLE_ADDRESSES)
            for source in target_image)
        returned_closure = ten_role_closure_scene(
            ('returned-container',target_closure['closure_occurrence'],
             target_image),target_image,restricted_specifications,
            restricted_joint_relation,
            (source_locator,'target-image-restriction',
             target_closure['source_locator']))
    source_profiles = {
        record['source_occurrence']:record
        for record in source_closure['occurrence_records']}
    target_profiles = {
        record['source_occurrence']:record
        for record in returned_closure['occurrence_records']}
    source_description_rows = dict(
        source_closure['description_closure']['description_section'])
    target_description_rows = dict(
        returned_closure['description_closure']['description_section'])
    continuation_records = tuple({
        'continuation_occurrence':(
            'ten-role-continuation',identity),
        'continuation_address':TEN_CONTINUATION_ADDRESS,
        'continuation_law':continuation_law,
        'source_locator':source_locator,
        'transition_occurrence':identity,
        'source_occurrence':source,
        'source_description_row':source_description_rows[source],
        'source_complete_reading':source_profiles[source],
        'returned_container':returned_closure['closure_occurrence'],
        'target_occurrence':target,
        'target_description_row':target_description_rows[target],
        'successor_native_reading':target_profiles[target]}
        for identity,source,target in active)
    description_transition_relation = tuple(
        (identity,source_description_rows[source],
         target_description_rows[target])
        for identity,source,target in active)
    return {
        'kind':'ten-role-closure-transition',
        'continuation_address':TEN_CONTINUATION_ADDRESS,
        'continuation_law':continuation_law,
        'source_locator':source_locator,
        'source_closure':source_closure,
        'declared_target_closure':target_closure,
        'activity':transition,
        'returned_closure':returned_closure,
        'description_transition_relation':description_transition_relation,
        'description_endpoint_fibers':_contracted_witnesses(
            description_transition_relation,
            lambda record:(record[1],record[2])),
        'continuation_records':continuation_records,
        'source_residuals_retained':all(
            record['source_complete_reading']['role_returns']
            for record in continuation_records),
        'successor_roles_recomputed':all(
            tuple(item['role_address'] for item in
                  record['successor_native_reading']['role_returns']) ==
            TEN_VALUE_ROLE_ADDRESSES
            for record in continuation_records)}


def ten_role_closure_cascade(closures, transition_specifications):
    """Compose whole witnessed ten-role closures without yielding residuals.

    Each transition specification supplies ``transition_occurrences`` and
    ``continuation_law``; an optional ``source_locator`` is audit metadata.
    It may also supply ``reader_transports`` or ``transition_readers``.
    Every stage must attain
    the whole next declared closure.  This makes the returned container of one
    stage exactly the native source container of the next, while all source
    residual records remain available in the stage return.
    """
    closures = tuple(closures)
    specifications = tuple(dict(record) for record in transition_specifications)
    if len(closures) < 2 or len(specifications) != len(closures)-1:
        raise ValueError(
            'A ten-role cascade needs at least two closures and one fewer steps')
    steps = []
    generic_specs = []
    for index,specification in enumerate(specifications):
        required = {'transition_occurrences','continuation_law'}
        if not required <= set(specification):
            raise ValueError('A ten-role cascade step is missing its witness law')
        unknown = set(specification)-required-{
            'source_locator','reader_transports','transition_readers'}
        if unknown:
            raise ValueError('Unknown ten-role cascade step field')
        step = ten_role_closure_transition(
            closures[index],closures[index+1],
            specification['transition_occurrences'],
            specification['continuation_law'],
            specification.get('source_locator'),
            reader_transports=specification.get('reader_transports'),
            transition_readers=specification.get('transition_readers'))
        if not _typed_same_family(
                step['returned_closure']['sources'],
                closures[index+1]['sources']):
            raise ValueError(
                'The returned container must be exactly the next closure')
        steps.append(step)
        generic_specs.append({
            key:specification[key] for key in
            ('transition_occurrences','reader_transports','transition_readers')
            if key in specification})
    cascade = equipoise_scene_cascade(
        tuple(closure['scene'] for closure in closures),generic_specs)
    return {
        'kind':'ten-role-closure-cascade',
        'closures':closures,
        'transition_specifications':specifications,
        'steps':tuple(steps),
        'cascade':cascade,
        'all_residuals_retained':all(
            step['source_residuals_retained'] for step in steps),
        'all_successor_roles_recomputed':all(
            step['successor_roles_recomputed'] for step in steps)}


def ten_role_closure_reconcile(cascade, observations):
    """Reconcile readings at any boundary against one complete path relation.

    An observation is ``(boundary_index, role_address, attained_value)``.
    After each supplied observation, retain precisely the complete paths whose
    co-reading agrees with every observation so far.  Project that *same*
    restricted path family at every boundary, including earlier boundaries,
    and recompute all ten native role fibers on each nonempty projection.
    The original closures and paths remain available in ``cascade``: a
    relative NOT or N'T changes with the current locus rather than erasing an
    ambient alternative.  An impossible observation returns an empty family.

    Replacing or removing an observation means calling this function again on
    the unchanged ambient cascade with the revised observation tuple.  Native
    reader or arrow-law changes instead require rebuilding that ambient
    cascade.  Source locators are retained audit metadata; they do not select
    paths, order observations, or decide compatibility.
    """
    if cascade.get('kind') != 'ten-role-closure-cascade':
        raise ValueError('Expected a ten-role closure cascade')
    closures = cascade['closures']
    observations = tuple(tuple(record) for record in observations)
    if any(len(record) != 3 for record in observations):
        raise ValueError('Expected boundary index, role address and value')
    reader_tables = tuple({address:dict(records)
                           for address,records in closure['role_reader_tables']}
                          for closure in closures)
    for index,address,value in observations:
        if (type(index) is not int or not 0 <= index < len(closures) or
                not _typed_contains(address,TEN_VALUE_ROLE_ADDRESSES)):
            raise ValueError('Observation must address a supplied boundary role')
        _require_reflexive_typed_value(value)

    def boundary_images(paths):
        return tuple(_typed_unique(boundaries[index]
                                   for _,boundaries in paths)
                     for index in range(len(closures)))

    paths = tuple(cascade['cascade']['complete_paths'])
    progression = []
    for index,address,value in observations:
        paths = tuple(
            path for path in paths
            if _typed_equal(reader_tables[index][address][path[1][index]],
                            value))
        progression.append((index,address,value,paths,boundary_images(paths)))
    images = boundary_images(paths)
    conditioned_closures = []
    for index,(closure,image) in enumerate(zip(closures,images)):
        if not image:
            conditioned_closures.append(None)
            continue
        laws = dict(closure['role_producer_laws'])
        specifications = tuple(
            (address,laws[address],
             {source:reader_tables[index][address][source]
              for source in image})
            for address in TEN_VALUE_ROLE_ADDRESSES)
        joint = _typed_unique(
            tuple(reader_tables[index][address][source]
                  for address in TEN_VALUE_ROLE_ADDRESSES)
            for source in image)
        conditioned_closures.append(ten_role_closure_scene(
            ('conditioned',closure['closure_occurrence']),image,
            specifications,joint,closure['source_locator']))

    conditioned_steps = []
    for index,specification in enumerate(
            cascade['transition_specifications']):
        if not paths:
            conditioned_steps.append(None)
            continue
        arrows = _typed_unique(
            (identities[index],boundaries[index],boundaries[index+1])
            for identities,boundaries in paths)
        transition_readers = specification.get('transition_readers')
        if transition_readers is not None:
            arrow_ids = tuple(identity for identity,_,_ in arrows)
            transition_readers = {
                name:{identity:value for identity,value in dict(table).items()
                      if _typed_contains(identity,arrow_ids)}
                for name,table in transition_readers.items()}
        conditioned_steps.append(ten_role_closure_transition(
            conditioned_closures[index],conditioned_closures[index+1],
            arrows,specification['continuation_law'],
            specification.get('source_locator'),
            reader_transports=specification.get('reader_transports'),
            transition_readers=transition_readers))
    return {
        'kind':'ten-role-closure-reconciliation',
        'ambient_cascade':cascade,
        'observations':observations,
        'progression':tuple(progression),
        'compatible_paths':paths,
        'boundary_source_images':images,
        'conditioned_closures':tuple(conditioned_closures),
        'conditioned_steps':tuple(conditioned_steps),
        'first_empty_after':next(
            (index for index,record in enumerate(progression)
             if not record[3]),None)}


def ten_plus_table_scene():
    """Return the literal eleven-row 10++++ inscription as one typed scene.

    Row occurrences are addressed separately from the displayed Vector
    Address values.  The five supplied columns are co-readers on those row
    occurrences, so equal text in another scene cannot create a connection.
    ``normalized_interrogative_roles`` is an explicit convenience projection
    used by the maintained finite application audit; it does not replace the
    exact Interrogative / Logic cell, whose qualifiers remain in the scene.
    Physical or mathematical applications require their own witnessed
    relation to these row occurrences.
    """
    headings = (
        'Vector Address','Interrogative / Logic','Physical Field Node',
        'Numerical State Node','Continuous Wave Suffix')
    displayed_rows = (
        ('00000001','WHO','Thermal','Cardinal','Person-al'),
        ('00000010','WHAT','Radiational','Ordinal','Materi-al'),
        ('00000100','WHEN','Electrical','Nominal','Tempor-al'),
        ('00001000','WHERE','Gravitational','Natural','Spati-al'),
        ('00010000','WHY','Acoustical','Rational','Caus-al'),
        ('00100000','HOW','Torsional','Integral','Methodologic-al'),
        ('01000000','WHICH WAY','Magnesial','Fractional','Direction-al'),
        ('10000000','AND (Parity Base)','Structural','Decimal','Relation-al'),
        ('[142857]','NOT (Cyclic Comma)','Condition-al','Exponenti-al',
         'Permutation-al'),
        ('[999999]','OR (Modular Boundary)','Univers-al','Factori-al',
         'Infinite-sim-al'),
        ('++++','[Transfinite Shift]','Continu-al','Dimension-al','Multi-al'))
    sources = tuple(('10++++-row',index)
                    for index in range(len(displayed_rows)))
    readers = {
        heading:{source:displayed_rows[index][column]
                 for index,source in enumerate(sources)}
        for column,heading in enumerate(headings)}
    scene = equipoise_scene(sources,readers,displayed_rows)
    normalized_roles = (
        'WHO','WHAT','WHEN','WHERE','WHY','HOW','WHICH WAY','AND','NOT','OR',
        'continuation')
    role_types = (
        'value','value','value','value','value','value','value','value','value',
        'value','continuation')
    return {
        'kind':'ten_plus_table_scene','headings':headings,
        'row_occurrences':sources,'displayed_rows':displayed_rows,
        'row_records':tuple((source,*row)
                            for source,row in zip(sources,displayed_rows)),
        'normalized_interrogative_roles':tuple(
            zip(sources,normalized_roles)),
        'normalized_role_types':tuple(zip(sources,role_types)),
        'scene':scene}


def dinal_reader_registry():
    """Return the source-typed ``-dinal`` vocabulary used by the audit.

    The first ten records are the Numerical-State values on the literal
    10++++ table rows.  ``Dimension-al`` is the separately typed continuation
    on the ``++++`` row.  Radial, Functorial, Positional and Relational are
    additional situated readers whose carriers are supplied elsewhere; they
    are not extra table rows and do not change the 11-label recursive
    aperture.  The registry records that distinction before any application
    scan is assembled.
    """
    table = ten_plus_table_scene()
    numerical = dict(dict(table['scene']['reader_tables'])[
        'Numerical State Node'])
    roles = dict(table['normalized_interrogative_roles'])
    types = dict(table['normalized_role_types'])
    literal = tuple({
        'name':numerical[source],
        'registry':'literal-table',
        'role_type':types[source],
        'question_role':roles[source],
        'source_occurrence':source,
        'source_locator':(
            'proposal/the $10++++$ interrogative algebra',
            'The exact table is one witnessed relation')}
        for source in table['row_occurrences'])
    situated = (
        {
            'name':'Radial','registry':'situated-reader',
            'role_type':'reader',
            'required_carrier':('center','metric','addressed occurrences'),
            'source_locator':(
                'proposal/the $10++++$ interrogative algebra',
                'Radial, Functorial, Positional and Relational')},
        {
            'name':'Functorial','registry':'situated-reader',
            'role_type':'reader',
            'required_carrier':(
                'source category','target category','arrow transport'),
            'source_locator':(
                'proposal/the $10++++$ interrogative algebra',
                'Radial, Functorial, Positional and Relational')},
        {
            'name':'Positional','registry':'situated-reader',
            'role_type':'reader',
            'required_carrier':('place or occurrence chart',),
            'source_locator':(
                'proposal/the $10++++$ interrogative algebra',
                'Radial, Functorial, Positional and Relational')},
        {
            'name':'Relational','registry':'situated-reader',
            'role_type':'reader',
            'required_carrier':('typed joint incidence',),
            'source_locator':(
                'proposal/the $10++++$ interrogative algebra',
                'Radial, Functorial, Positional and Relational')})
    return {
        'kind':'dinal-reader-registry',
        'literal_table_records':literal,
        'additional_situated_records':situated,
        'all_records':literal+situated,
        'literal_type_counts':(
            ('value',sum(record['role_type'] == 'value'
                         for record in literal)),
            ('continuation',sum(record['role_type'] == 'continuation'
                                for record in literal)))}


def dinal_polarity_scan(reader_specifications):
    """Return scoped NOT and situated N'T for each supplied typed reader.

    A specification supplies ``name``, ``carrier``, ``domain`` and ``reader``.
    ``open_sources`` and ``unattained_sources`` are optional disjoint subsets
    of the declared carrier.  Remaining non-domain sources are returned as
    ``outside_domain_sources``.  ``codomain`` may include values with empty
    attained fibers.  Repeated open records do not form N'T pairs: N'T is
    calculated only from the actual reader on its attained domain.

    NOT is returned once for every codomain value as the complement of that
    value fiber inside this reader's declared carrier.  It is therefore not
    the displayed NOT table row, a Boolean negation, or a complement copied
    from another carrier.
    """
    specifications = tuple(reader_specifications)
    names = tuple(specification.get('name') for specification in specifications)
    if (any(name is None for name in names) or
            len(_typed_unique(names)) != len(names)):
        raise ValueError('Dinal reader names must be present and distinct')
    scans = []
    for specification in specifications:
        name = specification['name']
        role_type = specification.get('role_type','reader')
        carrier = _validated_source_identities(specification['carrier'])
        domain = _validated_source_identities(specification['domain'])
        if any(not _typed_contains(source,carrier) for source in domain):
            raise ValueError('Reader domain must lie inside its declared carrier')
        reader = _validated_source_mapping(
            domain,specification['reader'],
            'Dinal reader must cover exactly its attained domain')
        open_sources = _validated_source_identities(
            specification.get('open_sources',()))
        unattained_sources = _validated_source_identities(
            specification.get('unattained_sources',()))
        classified = domain+open_sources+unattained_sources
        if (len(_typed_unique(classified)) != len(classified) or
                any(not _typed_contains(source,carrier)
                    for source in classified)):
            raise ValueError(
                'Attained, open and unattained source classes must be disjoint')
        outside_sources = tuple(
            source for source in carrier
            if not _typed_contains(source,classified))
        observed_values = _typed_unique(reader[source] for source in domain)
        codomain = tuple(specification.get('codomain',observed_values))
        if (len(_typed_unique(codomain)) != len(codomain) or
                any(not _typed_contains(value,codomain)
                    for value in observed_values)):
            raise ValueError(
                'Declared codomain must contain every attained reader value')
        fibers = []
        for value in codomain:
            members = tuple(
                source for source in domain
                if _typed_equal(reader[source],value))
            fibers.append({
                'value':value,
                'status':'attained' if members else 'unattained',
                'fiber':members,
                'typed_NOT':not_within(carrier,members),
                'in_domain_other':tuple(
                    source for source in domain
                    if not _typed_contains(source,members)),
                'open_sources':open_sources,
                'unattained_sources':unattained_sources,
                'outside_domain_sources':outside_sources})
        nt = nt_equal_fibers(domain,reader)
        source_statuses = tuple(
            (source,'attained',reader[source]) for source in domain) + tuple(
            (source,'open',None) for source in open_sources) + tuple(
            (source,'unattained',None) for source in unattained_sources) + tuple(
            (source,'outside-domain',None) for source in outside_sources)
        scans.append({
            'name':name,'role_type':role_type,'carrier':carrier,
            'carrier_name':specification.get('carrier_name'),
            'producer_law':specification.get('producer_law'),
            'vocabulary_binding_status':specification.get(
                'vocabulary_binding_status','supplied'),
            'domain':domain,'reader':tuple(reader.items()),
            'codomain':codomain,'source_statuses':source_statuses,
            'value_fibers':tuple(fibers),
            'N_T_classes':nt['classes'],
            'N_T_ordered_off_diagonal_pairs':
                nt['ordered_unresolved_pairs'],
            'separating':nt['separating'],
            'source_locator':specification.get('source_locator')})
    return {'kind':'dinal-polarity-scan','role_scans':tuple(scans)}


def ten_plus_recursive_self_scan(first_responses, second_responses):
    """Apply the literal 10+1 aperture twice to its own row occurrences.

    The literal table contributes eleven addressed source rows and eleven
    addressed jobs: ten coequal value/question roles plus the separately typed
    ``++++`` continuation.  ``first_responses`` gives one explicit
    ``(source, question, status, value)`` record for every 11*11 slot.
    ``second_responses`` gives one explicit
    ``(source, first_question, second_question, status, value)`` record for
    every returned first-level answer or omission.  Thus the second return has
    exactly 11*11*11 addressed records without pretending that every record is
    attained or that the continuation is an eleventh value.

    The function derives per-question scoped NOT and N'T at both levels.
    It does not identify this semantic recursive carrier with the affine
    quotient R-cube ``(d,x,h)``; an intertwiner between them would be another
    supplied relation.
    """
    table = ten_plus_table_scene()
    sources = tuple(table['row_occurrences'])
    questions = sources
    role_names = dict(table['normalized_interrogative_roles'])
    role_types = dict(table['normalized_role_types'])

    def validate(records, expected, level):
        normalized = []
        expected_by_key = {
            _typed_hash_key(address):address for address in expected}
        if len(expected_by_key) != len(expected):
            raise ValueError(level+' aperture contains duplicate typed addresses')
        seen_keys = set()
        for raw in records:
            record = tuple(raw)
            if len(record) != len(expected[0])+2:
                raise ValueError(level+' response has the wrong arity')
            address = record[:-2]
            status,value = record[-2:]
            address_key = _typed_hash_key(address)
            if (address_key not in expected_by_key or
                    address_key in seen_keys):
                raise ValueError(level+' response is duplicated or outside scan')
            if (status not in ('attained','open','unattained') or
                    status == 'open' and value is not None or
                    status != 'open' and value is None):
                raise ValueError(level+' response status/value is invalid')
            seen_keys.add(address_key)
            normalized.append(record)
        if len(seen_keys) != len(expected_by_key):
            raise ValueError(level+' must make every aperture slot explicit')
        return tuple(normalized)

    first_expected = tuple((source,question)
                           for source in sources for question in questions)
    first = validate(first_responses,first_expected,'First-level')
    first_lookup = {record[:2]:record[2:] for record in first}
    first_occurrences = tuple(
        ('ten-plus-first-return',source,question)
        for source,question in first_expected)
    first_occurrence_by_address = dict(zip(first_expected,first_occurrences))
    first_records = tuple(
        (first_occurrence_by_address[(source,question)],source,question,
         role_names[question],role_types[question],
         *first_lookup[(source,question)])
        for source,question in first_expected)

    second_expected = tuple(
        (source,first_question,second_question)
        for source in sources for first_question in questions
        for second_question in questions)
    second = validate(second_responses,second_expected,'Second-level')
    second_lookup = {record[:3]:record[3:] for record in second}
    second_records = tuple(
        (('ten-plus-second-return',source,first_question,second_question),
         first_occurrence_by_address[(source,first_question)],source,
         first_question,second_question,role_names[second_question],
         role_types[second_question],
         *second_lookup[(source,first_question,second_question)])
        for source,first_question,second_question in second_expected)

    def polarity(records,source_index,question_index,status_index,value_index,
                 carrier):
        specifications = []
        for question in questions:
            selected = tuple(record for record in records
                             if _typed_equal(record[question_index],question))
            domain = tuple(record[source_index] for record in selected
                           if record[status_index] == 'attained')
            open_sources = tuple(record[source_index] for record in selected
                                 if record[status_index] == 'open')
            unattained_sources = tuple(
                record[source_index] for record in selected
                if record[status_index] == 'unattained')
            reader = {record[source_index]:record[value_index]
                      for record in selected
                      if record[status_index] == 'attained'}
            specifications.append({
                'name':(role_names[question],question),
                'role_type':role_types[question],
                'carrier':carrier,'domain':domain,'reader':reader,
                'open_sources':open_sources,
                'unattained_sources':unattained_sources,
                'source_locator':(
                    '10++++-recursive-scan',question)})
        return dinal_polarity_scan(specifications)

    first_polarity = polarity(
        first_records,0,2,5,6,first_occurrences)
    # At level two the source for a question is the whole first-return
    # occurrence.  Preserve it rather than contracting back to its row label.
    second_polarity = polarity(
        second_records,1,4,7,8,first_occurrences)
    continuation = sources[-1]
    strata = tuple(
        (count,sum(1 for source,q1,q2 in second_expected
                   if sum(_typed_equal(item,continuation)
                          for item in (source,q1,q2)) == count))
        for count in range(4))
    return {
        'kind':'ten-plus-recursive-self-scan',
        'table_scene':table,
        'aperture':questions,
        'aperture_types':table['normalized_role_types'],
        'first_records':first_records,
        'first_polarity':first_polarity,
        'second_records':second_records,
        'second_polarity':second_polarity,
        'continuation_row':continuation,
        'continuation_coordinate_strata':strata,
        'counts':{
            'source_rows':len(sources),'questions_per_application':len(questions),
            'first_records':len(first_records),
            'second_records':len(second_records)},
        'carrier_tag':('semantic-recursive-10-plus-1',)}


def ten_plus_table_recursive_scan():
    """Run the recursive aperture on the table's own proved descriptions.

    WHO, WHAT, WHEN, WHERE, HOW, WHICH WAY and AND are evaluated from the
    literal row occurrence, its five co-readings and their serialization.
    WHY, the displayed NOT and OR jobs, and ``++++`` remain open because the
    table by itself supplies no causal law, native NOT/OR action or successor
    container for those applications.  The second application reads every
    first answer *and every open omission* as an addressed occurrence.  This
    makes the 1331-record audit complete without manufacturing the missing
    laws.
    """
    table = ten_plus_table_scene()
    sources = tuple(table['row_occurrences'])
    roles = dict(table['normalized_interrogative_roles'])
    rows = dict(zip(sources,table['displayed_rows']))
    headings = table['headings']
    indices = {source:index for index,source in enumerate(sources)}
    open_roles = ('WHY','NOT','OR','continuation')

    def first_value(source,question):
        role = roles[question]
        if role in open_roles:
            return 'open',None
        index = indices[source]
        row = rows[source]
        readings = tuple(zip(headings,row))
        values = {
            'WHO':('row-occurrence',source),
            'WHAT':('displayed-row',row),
            'WHEN':('serialization-index',index),
            'WHERE':('table-cells',tuple(
                ('10++++-cell',source,heading) for heading in headings)),
            'HOW':('co-reader-evaluation',readings),
            'WHICH WAY':('row-address-return',index,source),
            'AND':('joint-row-reading',source,readings)}
        return 'attained',values[role]

    first = tuple(
        (source,question,*first_value(source,question))
        for source in sources for question in sources)
    first_lookup = {record[:2]:record[2:] for record in first}

    def second_value(source,first_question,second_question):
        role = roles[second_question]
        if role in open_roles:
            return 'open',None
        source_index = indices[source]
        question_index = indices[first_question]
        parent_status,parent_value = first_lookup[(source,first_question)]
        parent = ('first-return',source,first_question,
                  parent_status,parent_value)
        values = {
            'WHO':('first-return-occurrence',source,first_question),
            'WHAT':parent,
            'WHEN':('recursive-serialization-index',
                    source_index,question_index),
            'WHERE':('recursive-address',source,first_question),
            'HOW':('first-response-law',roles[first_question],
                   parent_status),
            'WHICH WAY':('recursive-address-return',
                         source_index,question_index,source,first_question),
            'AND':('joint-first-return',parent)}
        return 'attained',values[role]

    second = tuple(
        (source,first_question,second_question,
         *second_value(source,first_question,second_question))
        for source in sources for first_question in sources
        for second_question in sources)
    return ten_plus_recursive_self_scan(first,second)


def occupation_factorial_role_scene(
        occupation_ratios=(Fraction(0),Fraction(2,5)), block_length=6,
        efficiency=Fraction(3,4), moment_order=3):
    """Return the maintained finite Factori-al occupation specialization.

    The shipped specialization is the explicit geometric occupation law
    with independent detection in readers.geometric_occupation_record.
    The former EM14f.1 import is not present in this repository; this model
    does not establish identity with that unavailable implementation.
    Block length and efficiency remain addressed, rather than pretending the
    factorial moment alone supplies the whole occupation or detector law.
    """
    ratios = tuple(occupation_ratios)
    if len(_typed_unique(ratios)) != len(ratios):
        raise ValueError('Occupation ratios must be distinct')
    sources = tuple(
        ('thermal-occupation-law',q,efficiency,block_length,moment_order)
        for q in ratios)
    records = {
        source:geometric_occupation_record(
            source[1],source[3],source[2],source[4])
        for source in sources}
    readers = {
        'block-length':{source:block_length for source in sources},
        'threshold-or':{
            source:(record['no_click_probability'],
                    record['click_probability'])
            for source,record in records.items()},
        'complete-law-support':{
            source:(record['population_law'],record['population_support'],
                    record['normalization'])
            for source,record in records.items()},
        'factorial-moment':{
            source:(moment_order,record['factorial_moment'])
            for source,record in records.items()},
        'complete-tail-support':{
            source:(record['survival_law'],record['population_support'])
            for source,record in records.items()},
        'quotient-remainder-law':{
            source:(record['quotient_q'],record['residue_probabilities'])
            for source,record in records.items()}}
    joint = tuple(tuple(table[source] for table in readers.values())
                  for source in sources)
    return {
        'kind':'occupation-factorial-role-scene',
        'records':tuple(records.items()),
        'scene':equipoise_scene(sources,readers,joint),
        'reader_name':'factorial-moment'}


def blank_opposite_contact_scan_carrier():
    """Return the maintained tagged ``E_opp`` witness carrier.

    This is the exact lightweight source layer of the larger blank-contact
    composite exercised by ``check_interrogative.py``.  It preserves the same
    source contacts, reversal-arrow identities, Rainbow distinction-pair
    occurrences and ordered-pair applications; the dinal scan therefore reads
    the existing relation rather than a same-sized surrogate.
    """
    scene_source = (
        'sources/scene_user_20261008.txt',11,'equipoise-scene','____')
    contacts = tuple((scene_source,'blank-contact',j) for j in range(8))
    slots = (0,1,2,3,5,6,7,8)
    scene_slot = dict(zip(contacts,slots))
    relative = {contact:scene_slot[contact]-4 for contact in contacts}
    absolute = {contact:abs(relative[contact]) for contact in contacts}
    opposite = {
        contact:next(other for other in contacts
                     if relative[other] == -relative[contact])
        for contact in contacts}
    rainbow = relation_rainbow(
        contacts,{'absolute-offset':absolute,'relative-offset':relative},
        active_readers=('absolute-offset',))
    activity = dict(rainbow['candidate_reader_incidence'])['relative-offset']
    pair_scene = activity['distinction_pair_scene']
    pair_readings = dict(dict(pair_scene['reader_tables'])[
        'active-source-pair'])
    occurrence_by_pair = {pair:occurrence
                          for occurrence,pair in pair_readings.items()}
    component_names = (
        'source-contact','reversal-arrow','target-contact',
        'distinction-pair','ordered-pair-application')
    raw_records = tuple(
        (('opposite-contact-witness',contact),
         ('source',contact),
         ('source',('blank-opposite-arrow',contact)),
         ('source',opposite[contact]),
         ('source',occurrence_by_pair[(contact,opposite[contact])]),
         ('source',(contact,opposite[contact])))
        for contact in contacts)
    tagged_records = tuple(
        (('E_opp',record[0]),
         tuple((component_name,endpoint[0],endpoint[1])
               for component_name,endpoint in zip(
                   component_names,record[1:])))
        for record in raw_records)
    return {
        'kind':'blank-opposite-contact-scan-carrier',
        'scene_source':scene_source,'contacts':contacts,
        'scene_slot':scene_slot,'relative_offset':relative,
        'absolute_offset':absolute,'opposite_contact':opposite,
        'component_names':component_names,'raw_E_opp':raw_records,
        'tagged_E_opp':tagged_records,
        'carrier':tuple(witness for witness,_ in tagged_records),
        'reader':dict(tagged_records)}


def native_row8_row10_scan_carriers():
    """Return the exact native carriers needed by the dinal scan.

    The complete native decimal/Boolean/affine bundle proves substantially
    more than the vocabulary audit needs.  Rebuilding that entire bundle for
    every scan obscures the finite audit and repeats its costly composite
    joins.  This return uses the same existing source constructors and laws to
    expose only the two carriers the scan reads:

    * the 256 row-8 multi-action witness occurrences, with their retained
      exponent/seat coordinate; and
    * the 224 affine-extension arrow identities, with their 3-to-4
      Dimension-al shift.

    ``native_decimal_boolean_affine_bundle`` uses these same records below, so
    this is a factored source of existing occurrences rather than a smaller
    replacement model.
    """
    alpha = 0b010
    words = tuple(range(256))
    row8_raw_occurrences = tuple(
        ('row8-multi-action-index',word) for word in words)
    row8_sources = tuple(
        ('row8-multi-action',occurrence)
        for occurrence in row8_raw_occurrences)
    row8_exponent_seat = {
        source:(1,_field8_power(alpha,1)) for source in row8_sources}

    remainders = tuple(range(7))
    affine_words = tuple(
        contextual_binary_word(c,a,0,0)
        for c in (0,1) for a in range(8))
    row10_sources = tuple(
        ('affine-extension',remainder,word,branch)
        for remainder in remainders for word in affine_words
        for branch in (0,1))
    row10_dimension_shift = {source:(3,4) for source in row10_sources}
    return {
        'kind':'native-row8-row10-scan-carriers',
        'row8_raw_occurrences':row8_raw_occurrences,
        'row8_sources':row8_sources,
        'row8_exponent_seat':row8_exponent_seat,
        'remainders':remainders,
        'affine_words':affine_words,
        'row10_sources':row10_sources,
        'row10_dimension_shift':row10_dimension_shift}


def situated_dinal_polarity_scan():
    """Scan all fifteen typed ``-dinal`` vocabulary records on native carriers.

    The ten literal values, the one continuation and the four additional
    situated readers do not share a manufactured domain.  Each specification
    below retains its actual carrier and producer.  Radial, Functorial,
    Positional and Relational have attained example readers, while their
    vocabulary-to-example bindings remain explicitly open until a separate
    source witness selects those examples as the intended applications.
    """
    marked = marked_position_scan_carriers(
        tuple(range(2,10)),radix=10,radix_steps=1)
    marked_tables = {name:dict(records)
                     for name,records in marked['readers']}
    marked_sources = tuple(marked['sources'])
    selected = (
        ('Cardinal','Cardinal'),('Ordinal','Ordinal-record'),
        ('Nominal','Nominal'),('Natural','Natural'),
        ('Rational','Rational'),('Integral','Integral'),
        ('Fractional','Fractional'),
        ('Decimal','Decimal'))
    specifications = [{
        'name':role,'role_type':'value','carrier':marked_sources,
        'domain':marked_sources,'reader':marked_tables[reader_name],
        'carrier_name':'marked-position sources Omega_[2,9]',
        'producer_law':('marked_occurrence_coordinate_family',reader_name),
        'vocabulary_binding_status':'attained-local-specialization',
        'source_locator':(
            'proposal/interrogative_return.py',
            'marked_position_reversal_cascade')}
        for role,reader_name in selected]

    native_scan = native_row8_row10_scan_carriers()
    row8_sources = native_scan['row8_sources']
    specifications.append({
        'name':'Exponenti-al','role_type':'value',
        'carrier':row8_sources,'domain':row8_sources,
        'reader':native_scan['row8_exponent_seat'],
        'carrier_name':'row-8 indexed multi-action witnesses Xi_8',
        'producer_law':'exponent-seat-coordinate (r, alpha^r)',
        'vocabulary_binding_status':'attained-local-specialization',
        'source_locator':(
            'proposal/interrogative_return.py',
            'native_decimal_boolean_affine_bundle row8')})

    factorial = occupation_factorial_role_scene()
    factorial_scene = factorial['scene']
    factorial_tables = {name:dict(records)
                        for name,records in factorial_scene['reader_tables']}
    specifications.append({
        'name':'Factori-al','role_type':'value',
        'carrier':tuple(factorial_scene['sources']),
        'domain':tuple(factorial_scene['sources']),
        'reader':factorial_tables[factorial['reader_name']],
        'carrier_name':'fixed-L occupation-law sources',
        'producer_law':'addressed factorial moment',
        'vocabulary_binding_status':'attained-local-specialization',
        'source_locator':(
            'proposal/interrogative_return.py',
            'occupation_factorial_role_scene')})

    row10_sources = native_scan['row10_sources']
    specifications.append({
        'name':'Dimension-al','role_type':'continuation',
        'carrier':row10_sources,'domain':row10_sources,
        'reader':native_scan['row10_dimension_shift'],
        'carrier_name':'affine-extension arrows',
        'producer_law':'dimension-shift (3,4)',
        'vocabulary_binding_status':'attained-local-specialization',
        'source_locator':(
            'proposal/interrogative_return.py',
            'native_decimal_boolean_affine_bundle row10')})

    # Existing eight-contact blank scene: the declared blank at slot four
    # supplies signed and absolute offsets and its opposite-contact involution.
    scene_source = (
        'sources/scene_user_20261008.txt',11,'equipoise-scene','____')
    contacts = tuple((scene_source,'blank-contact',j) for j in range(8))
    slots = (0,1,2,3,5,6,7,8)
    scene_slot = dict(zip(contacts,slots))
    relative = {contact:scene_slot[contact]-4 for contact in contacts}
    absolute = {contact:abs(relative[contact]) for contact in contacts}
    opposite = {
        contact:next(other for other in contacts
                     if relative[other] == -relative[contact])
        for contact in contacts}
    blank_readers = {
        'scene-slot':scene_slot,'blank-relative-offset':relative,
        'blank-absolute-offset':absolute,
        'blank-opposite-contact':opposite}
    blank_scene = equipoise_scene(
        contacts,blank_readers,
        tuple(tuple(table[source] for table in blank_readers.values())
              for source in contacts))
    specifications.append({
        'name':'Radial','role_type':'situated-reader',
        'carrier':contacts,'domain':contacts,'reader':absolute,
        'carrier_name':'eight addressed blank contacts',
        'producer_law':'absolute offset from declared blank slot four',
        'vocabulary_binding_status':'candidate-reader-attained-binding-open',
        'source_locator':(
            'proposal/check_interrogative.py',
            'blank-absolute-offset')})

    arrow_sources = tuple(marked['arrow_sources'])
    specifications.append({
        'name':'Functorial','role_type':'situated-reader',
        'carrier':arrow_sources,'domain':arrow_sources,
        'reader':marked['ordering_operation'],
        'carrier_name':'marked-position reversal arrows',
        'producer_law':'C2 reversal action with rho squared equal identity',
        'vocabulary_binding_status':'candidate-reader-attained-binding-open',
        'source_locator':(
            'proposal/interrogative_return.py',
            'marked_position_reversal_cascade ordering-operation')})

    specifications.append({
        'name':'Positional','role_type':'situated-reader',
        'carrier':contacts,'domain':contacts,'reader':scene_slot,
        'carrier_name':'eight addressed blank contacts',
        'producer_law':'scene-slot occurrence chart',
        'vocabulary_binding_status':'candidate-reader-attained-binding-open',
        'source_locator':(
            'proposal/check_interrogative.py','scene-slot')})

    relational = blank_opposite_contact_scan_carrier()
    relational_sources = relational['carrier']
    relational_reader = relational['reader']
    specifications.append({
        'name':'Relational','role_type':'situated-reader',
        'carrier':relational_sources,'domain':relational_sources,
        'reader':relational_reader,
        'carrier_name':'E_opp five-boundary witnesses',
        'producer_law':'typed five-boundary joint incidence',
        'vocabulary_binding_status':'candidate-reader-attained-binding-open',
        'source_locator':(
            'proposal/check_interrogative.py','E_opp')})

    polarity = dinal_polarity_scan(specifications)
    table = ten_plus_table_scene()
    table_sources = tuple(table['row_occurrences'])
    table_numerical = dict(dict(table['scene']['reader_tables'])[
        'Numerical State Node'])
    label_polarity = dinal_polarity_scan(({
        'name':'literal-Numerical-label',
        'role_type':'table-label-reader',
        'carrier':table_sources,'domain':table_sources,
        'reader':table_numerical,
        'carrier_name':'literal table-row occurrences',
        'producer_law':'Numerical State Node column',
        'source_locator':(
            'proposal/interrogative_return.py','ten_plus_table_scene')},))
    return {
        'kind':'situated-dinal-polarity-scan',
        'registry':dinal_reader_registry(),
        'polarity':polarity,
        'literal_label_polarity':label_polarity,
        'marked_position_scan_carriers':marked,
        'native_row8_row10_scan_carriers':native_scan,
        'occupation_factorial_return':factorial,
        'blank_contact_scene':blank_scene,
        'blank_opposite_contact_scan_carrier':relational}


def native_decimal_boolean_affine_bundle():
    """Return the native pointed scene and its typed action/continuation bundle.

    The source carrier is ``Z/7Z x B_3``, where ``B_3`` is the complete set of
    Boolean words on the eight declared ``GF(8)`` seats.  A source occurrence
    retains its pointed remainder ``r`` and its whole word ``w``.  Consequently
    the decimal lift, field seat, evaluation, output complement, universal OR
    and complemented extension are co-readings of one occurrence rather than
    values assembled from separate examples.

    Two existing actions expose the same next evaluation through different
    addresses.  ``seat_step`` moves ``r`` to ``3*r`` and holds ``w`` fixed;
    ``word_pullback`` holds ``r`` fixed and replaces ``w`` by
    ``D(w)(x)=w(x^3)``. Their endpoints retain separate occurrences, and
    evaluation agrees on every source. The returned equality locus records
    the few sources on which the endpoints themselves coincide.
    Their simultaneous counter-transport is a third, derived action:
    ``(r,w) -> (3*r,D^(-1)w)``.  It preserves the seat evaluation itself.
    This separates equality of the two opposite-address evaluations from an
    invariant reading under a joined change of both participating coordinates.

    Restricting to the sixteen affine words ``c+Tr(a*x)`` supplies the exact
    ++++ continuation.  Its addressed arrows include a branch bit ``e`` and land
    at ``(w,w)`` for ``e=0`` or ``(w,NOT w)`` for ``e=1``.  Every target in the
    pointed ``A_4`` scene has one arrow witness; the complemented branch is also
    returned as its own induced target and closing continuation. This function
    returns a family consisting of the pointed value scene, the seat, word,
    balanced and output-NOT actions, the row-8 multi-action witness scene, and
    the affine continuation scene.  Each member retains its named atomic or
    composite carrier, and the bundle retains the declared boundary and
    intertwiner records between them.
    Table-row and application
    relations enter through their separately witnessed scenes.
    """
    scan_carriers = native_row8_row10_scan_carriers()
    seam = 10**6-1
    word_unit = seam//7
    alpha = 0b010
    all_one = 0xff

    def field_seat(remainder):
        return _field8_power(alpha,remainder)

    def decimal_lift(remainder):
        return word_unit*remainder % seam

    def evaluation(word,seat):
        return (word >> seat) & 1

    def output_not(word):
        return word ^ all_one

    def word_pullback(word):
        return sum(evaluation(word,_field8_power(x,3)) << x
                   for x in range(8))

    def inverse_word_pullback(word):
        return sum(evaluation(word,_field8_power(x,5)) << x
                   for x in range(8))

    def extension_word(word,branch):
        upper = word if branch == 0 else output_not(word)
        return word | (upper << 8)

    remainders = tuple(range(7))
    words = tuple(range(256))
    source_by_pair = {
        (remainder,word):('native-pointed-word',remainder,word)
        for remainder in remainders for word in words}
    sources = tuple(source_by_pair.values())

    readers = {
        'pointed-remainder':{
            source_by_pair[remainder,word]:remainder
            for remainder in remainders for word in words},
        'field-seat':{
            source_by_pair[remainder,word]:field_seat(remainder)
            for remainder in remainders for word in words},
        'decimal-lift':{
            source_by_pair[remainder,word]:decimal_lift(remainder)
            for remainder in remainders for word in words},
        'word':{
            source_by_pair[remainder,word]:word
            for remainder in remainders for word in words},
        'seat-evaluation':{
            source_by_pair[remainder,word]:evaluation(
                word,field_seat(remainder))
            for remainder in remainders for word in words},
        'output-not':{
            source_by_pair[remainder,word]:output_not(word)
            for remainder in remainders for word in words},
        'universal-or':{
            source_by_pair[remainder,word]:word | output_not(word)
            for remainder in remainders for word in words},
        'decimal-seam':{
            source_by_pair[remainder,word]:seam
            for remainder in remainders for word in words},
        'complemented-extension':{
            source_by_pair[remainder,word]:(word,output_not(word))
            for remainder in remainders for word in words}}
    joint_relation = tuple(
        tuple(table[source] for table in readers.values()) for source in sources)
    scene = equipoise_scene(sources,readers,joint_relation)
    reader_fibers = tuple(
        (name,_classes(sources,table)) for name,table in readers.items())
    selector_word_records = tuple(
        (seat,1 << seat,
         tuple(source_by_pair[remainder,1 << seat]
               for remainder in remainders))
        for seat in range(8))
    selector_sources = tuple(
        source_by_pair[remainder,1 << seat]
        for remainder in remainders for seat in range(8))
    selector_scene = restrict_equipoise_scene(scene,selector_sources)
    selector_evaluation_records = tuple(
        (seat,remainder,source_by_pair[remainder,1 << seat],
         field_seat(remainder),evaluation(1 << seat,field_seat(remainder)))
        for seat in range(8) for remainder in remainders)

    # These are inverses of the stated attained images.  The first four return
    # one coordinate; only the final joined inverse returns the whole source.
    coordinate_inverses = {
        'decimal-lift-to-remainder':tuple(
            (decimal_lift(remainder),remainder) for remainder in remainders),
        'field-seat-to-remainder':tuple(
            (field_seat(remainder),remainder) for remainder in remainders),
        'output-not-to-word':tuple(
            (output_not(word),word) for word in words),
        'complemented-extension-to-word':tuple(
            ((word,output_not(word)),word) for word in words),
        'pointed-word-to-source':tuple(
            ((remainder,word),source_by_pair[remainder,word])
            for remainder in remainders for word in words)}
    decimal_intertwiner_records = tuple(
        (remainder,decimal_lift(remainder),
         decimal_lift((3*remainder)%7),
         10*decimal_lift(remainder) % seam)
        for remainder in remainders)
    field_intertwiner_records = tuple(
        (remainder,field_seat(remainder),
         field_seat((3*remainder)%7),
         _field8_power(field_seat(remainder),3))
        for remainder in remainders)

    seat_arrows = tuple(
        (('seat-step',remainder,word),source_by_pair[remainder,word],
         source_by_pair[(3*remainder)%7,word])
        for remainder in remainders for word in words)
    seat_reader_transports = {
        'pointed-remainder':{
            remainder:(3*remainder)%7 for remainder in remainders},
        'field-seat':{
            field_seat(remainder):field_seat((3*remainder)%7)
            for remainder in remainders},
        'decimal-lift':{
            decimal_lift(remainder):decimal_lift((3*remainder)%7)
            for remainder in remainders},
        'word':{word:word for word in words},
        'output-not':{output_not(word):output_not(word) for word in words},
        'universal-or':{all_one:all_one},
        'decimal-seam':{seam:seam},
        'complemented-extension':{
            (word,output_not(word)):(word,output_not(word)) for word in words}}
    seat_action = equipoise_scene_transition(
        scene,scene,seat_arrows,reader_transports=seat_reader_transports)

    pullback = {word:word_pullback(word) for word in words}
    word_arrows = tuple(
        (('word-pullback',remainder,word),source_by_pair[remainder,word],
         source_by_pair[remainder,pullback[word]])
        for remainder in remainders for word in words)
    word_reader_transports = {
        'pointed-remainder':{remainder:remainder for remainder in remainders},
        'field-seat':{
            field_seat(remainder):field_seat(remainder)
            for remainder in remainders},
        'decimal-lift':{
            decimal_lift(remainder):decimal_lift(remainder)
            for remainder in remainders},
        'word':pullback,
        'output-not':{
            output_not(word):word_pullback(output_not(word)) for word in words},
        'universal-or':{all_one:all_one},
        'decimal-seam':{seam:seam},
        'complemented-extension':{
            (word,output_not(word)):
                (pullback[word],output_not(pullback[word])) for word in words}}
    word_action = equipoise_scene_transition(
        scene,scene,word_arrows,reader_transports=word_reader_transports)

    inverse_pullback = {word:inverse_word_pullback(word) for word in words}
    pullback_inverse_records = tuple(
        (word,pullback[word],inverse_pullback[pullback[word]],
         inverse_pullback[word],pullback[inverse_pullback[word]])
        for word in words)
    balanced_arrows = tuple(
        (('balanced-counter-transport',remainder,word),
         source_by_pair[remainder,word],
         source_by_pair[(3*remainder)%7,inverse_pullback[word]])
        for remainder in remainders for word in words)
    balanced_reader_transports = {
        'pointed-remainder':{
            remainder:(3*remainder)%7 for remainder in remainders},
        'field-seat':{
            field_seat(remainder):field_seat((3*remainder)%7)
            for remainder in remainders},
        'decimal-lift':{
            decimal_lift(remainder):decimal_lift((3*remainder)%7)
            for remainder in remainders},
        'word':inverse_pullback,
        'seat-evaluation':{0:0,1:1},
        'output-not':{
            output_not(word):inverse_word_pullback(output_not(word))
            for word in words},
        'universal-or':{all_one:all_one},
        'decimal-seam':{seam:seam},
        'complemented-extension':{
            (word,output_not(word)):
                (inverse_pullback[word],output_not(inverse_pullback[word]))
            for word in words}}
    balanced_action = equipoise_scene_transition(
        scene,scene,balanced_arrows,
        reader_transports=balanced_reader_transports)
    balanced_evaluation_records = tuple(
        (source,target,readers['seat-evaluation'][source],
         readers['seat-evaluation'][target])
        for _,source,target in balanced_arrows)

    opposite_address_records = tuple(
        (source_by_pair[remainder,word],
         source_by_pair[(3*remainder)%7,word],
         source_by_pair[remainder,pullback[word]],
         evaluation(word,field_seat((3*remainder)%7)),
         evaluation(pullback[word],field_seat(remainder)))
        for remainder in remainders for word in words)
    action_endpoint_equal_sources = tuple(
        source for source,seat_target,word_target,_,_
        in opposite_address_records if seat_target == word_target)
    evaluation_step_pairs = _contracted_witnesses(
        tuple((source,readers['seat-evaluation'][source],next_evaluation)
              for source,_,_,next_evaluation,_ in opposite_address_records),
        lambda record:(record[1],record[2]))

    not_source = {
        source_by_pair[remainder,word]:source_by_pair[remainder,output_not(word)]
        for remainder in remainders for word in words}
    not_arrows = tuple(
        (('output-not',remainder,word),source_by_pair[remainder,word],
         source_by_pair[remainder,output_not(word)])
        for remainder in remainders for word in words)
    not_reader_transports = {
        'pointed-remainder':{remainder:remainder for remainder in remainders},
        'field-seat':{field_seat(remainder):field_seat(remainder)
                      for remainder in remainders},
        'decimal-lift':{decimal_lift(remainder):decimal_lift(remainder)
                        for remainder in remainders},
        'word':{word:output_not(word) for word in words},
        'seat-evaluation':{0:1,1:0},
        'output-not':{output_not(word):word for word in words},
        'universal-or':{all_one:all_one},
        'decimal-seam':{seam:seam},
        'complemented-extension':{
            (word,output_not(word)):(output_not(word),word) for word in words}}
    not_transition_readers = {
        'action-record':{
            identity:(source,target) for identity,source,target in not_arrows}}
    not_action = equipoise_scene_transition(
        scene,scene,not_arrows,reader_transports=not_reader_transports,
        transition_readers=not_transition_readers,
        active_transition_readers=('action-record',))
    complemented_or_records = tuple(
        (source_by_pair[remainder,word],word,output_not(word),all_one)
        for remainder in remainders for word in words)
    not_commutation_records = tuple(
        (source_by_pair[remainder,word],
         source_by_pair[(3*remainder)%7,output_not(word)],
         not_source[source_by_pair[(3*remainder)%7,word]],
         source_by_pair[remainder,word_pullback(output_not(word))],
         not_source[source_by_pair[remainder,pullback[word]]])
        for remainder in remainders for word in words)

    # Table row r_8 has an exact finite native specialization whose sources
    # are rooted at r=1. Each occurrence is an indexed multi-action witness for
    # the seat step, word pullback, source NOT and NOT after the seat step. Its
    # four boundary coordinates retain those arrows, while its five row readers
    # share the same tagged witness source. This is a four-arrow assembly, not a
    # replacement for the complete source/arrow/target activities retained in
    # seat_action, word_action and not_action. The source supplies the decimal
    # address, whole condition and exponent/seat coordinate. The three
    # constituent action laws are invertible because r |-> 3*r, D and output
    # NOT are bijections.
    row8_occurrences = scan_carriers['row8_raw_occurrences']
    row8_sources = {
        occurrence:source_by_pair[1,word]
        for occurrence,word in zip(row8_occurrences,words)}
    row8_seat_targets = {
        occurrence:source_by_pair[3,word]
        for occurrence,word in zip(row8_occurrences,words)}
    row8_word_targets = {
        occurrence:source_by_pair[1,pullback[word]]
        for occurrence,word in zip(row8_occurrences,words)}
    row8_not_targets = {
        occurrence:source_by_pair[1,output_not(word)]
        for occurrence,word in zip(row8_occurrences,words)}
    row8_composite_targets = {
        occurrence:source_by_pair[3,output_not(word)]
        for occurrence,word in zip(row8_occurrences,words)}
    row8_readers = {
        'decimal-address':{
            occurrence:decimal_lift(1) for occurrence in row8_occurrences},
        'not-cyclic-action':{
            occurrence:(row8_sources[occurrence],
                        row8_composite_targets[occurrence])
            for occurrence in row8_occurrences},
        'eight-seat-condition':{
            occurrence:word
            for occurrence,word in zip(row8_occurrences,words)},
        'exponent-seat-coordinate':{
            occurrence:(1,field_seat(1))
            for occurrence in row8_occurrences},
        'permutation-record':{
            occurrence:(row8_sources[occurrence],
                        row8_seat_targets[occurrence],
                        row8_word_targets[occurrence],
                        row8_not_targets[occurrence],
                        row8_composite_targets[occurrence])
            for occurrence in row8_occurrences}}
    row8_cell_reader_binding = (
        ('Vector Address','decimal-address'),
        ('Interrogative / Logic','not-cyclic-action'),
        ('Physical Field Node','eight-seat-condition'),
        ('Numerical State Node','exponent-seat-coordinate'),
        ('Continuous Wave Suffix','permutation-record'))
    row8_parent_action_projection_raw = tuple(
        (occurrence,
         ('seat-step',1,word),
         ('word-pullback',1,word),
         ('output-not',1,word),
         ('output-not',3,word))
        for occurrence,word in zip(row8_occurrences,words))
    row8_parent_relation = tuple(
        (occurrence,('source',seat_id),('source',word_id),
         ('source',not_id),('source',after_seat_not_id))
        for occurrence,seat_id,word_id,not_id,after_seat_not_id in
        row8_parent_action_projection_raw)
    row8_parent_arrow_join = assemble_composite_equipoise_scene(
        (('seat-step-arrow',seat_action['active_arrow_scene']),
         ('word-pullback-arrow',word_action['active_arrow_scene']),
         ('source-NOT-arrow',not_action['active_arrow_scene']),
         ('after-seat-NOT-arrow',not_action['active_arrow_scene'])),
        (('row8-multi-action',
          ('seat-step-arrow','word-pullback-arrow','source-NOT-arrow',
           'after-seat-NOT-arrow'),row8_parent_relation),))
    row8_parent_witness_scene = composite_witness_scene(
        row8_parent_arrow_join,'row8-multi-action')
    row8_witness_projection = tuple(
        (occurrence,('row8-multi-action',occurrence))
        for occurrence in row8_occurrences)
    row8_raw_by_witness = {
        witness:occurrence for occurrence,witness in row8_witness_projection}
    row8_boundary_readers = {
        name:dict(records) for name,records in
        row8_parent_witness_scene['scene']['reader_tables']}
    row8_multi_action_readers = {
        **row8_boundary_readers,
        **{name:{witness:table[row8_raw_by_witness[witness]]
                 for witness in row8_raw_by_witness}
           for name,table in row8_readers.items()}}
    row8_multi_action_sources = tuple(
        witness for _,witness in row8_witness_projection)
    if row8_multi_action_sources != scan_carriers['row8_sources']:
        raise ValueError('Row-8 scan carrier does not match its native join')
    row8_multi_action_joint = _typed_unique(
        tuple(table[witness] for table in row8_multi_action_readers.values())
        for witness in row8_multi_action_sources)
    row8_multi_action_scene = equipoise_scene(
        row8_multi_action_sources,row8_multi_action_readers,
        row8_multi_action_joint)
    row8_parent_action_projection = tuple(
        (dict(row8_witness_projection)[occurrence],seat_id,word_id,
         not_id,after_seat_not_id)
        for occurrence,seat_id,word_id,not_id,after_seat_not_id in
        row8_parent_action_projection_raw)
    row8_inverse_records = tuple(
        (witness,row8_composite_targets[row8_raw_by_witness[witness]],
         ('native-pointed-word',1,
          output_not(row8_composite_targets[
              row8_raw_by_witness[witness]][2])),
         ('row8-multi-action',
          ('row8-multi-action-index',
           output_not(row8_composite_targets[
               row8_raw_by_witness[witness]][2]))))
        for witness in row8_multi_action_sources)

    affine_word_records = tuple(
        (contextual_binary_word(c,a,0,0),c,a)
        for c in (0,1) for a in range(8))
    affine_words = tuple(word for word,_,_ in affine_word_records)
    if affine_words != scan_carriers['affine_words']:
        raise ValueError('Row-10 scan words do not match the affine family')
    affine_word_set = set(affine_words)
    affine_sources = tuple(
        source_by_pair[remainder,word]
        for remainder in remainders for word in affine_words)
    affine_scene = restrict_equipoise_scene(scene,affine_sources)
    affine_source_set = set(affine_sources)
    affine_pullback_records = tuple(
        (source_by_pair[remainder,word],
         source_by_pair[remainder,pullback[word]],
         source_by_pair[remainder,pullback[word]] in affine_source_set)
        for remainder in remainders for word in affine_words)
    affine_or_records = tuple(
        (left,right,left | right,(left | right) in affine_word_set)
        for left in affine_words for right in affine_words)
    affine_or_output_fibers = _contracted_witnesses(
        affine_or_records,lambda record:record[2])

    target_by_triple = {}
    target_data = {}
    for remainder in remainders:
        for word in affine_words:
            for branch in (0,1):
                extended = extension_word(word,branch)
                target = ('native-affine4',remainder,extended)
                target_by_triple[remainder,word,branch] = target
                target_data[target] = (remainder,word,branch,extended)
    targets = tuple(target_data)
    target_readers = {
        'pointed-remainder':{},'field-seat':{},'decimal-lift':{},'word':{},
        'seat-evaluation':{},'output-not':{},'universal-or':{},
        'decimal-seam':{},'complemented-extension':{},
        'extension-word':{},'extension-branch':{},'upper-word':{},
        'upper-seat-evaluation':{}}
    for target,(remainder,word,branch,extended) in target_data.items():
        seat = field_seat(remainder)
        upper = (extended >> 8) & all_one
        values = {
            'pointed-remainder':remainder,'field-seat':seat,
            'decimal-lift':decimal_lift(remainder),'word':word,
            'seat-evaluation':evaluation(word,seat),
            'output-not':output_not(word),
            'universal-or':word | output_not(word),'decimal-seam':seam,
            'complemented-extension':(word,output_not(word)),
            'extension-word':extended,'extension-branch':branch,
            'upper-word':upper,'upper-seat-evaluation':evaluation(upper,seat)}
        for name,value in values.items():
            target_readers[name][target] = value
    target_joint = tuple(
        tuple(table[target] for table in target_readers.values())
        for target in targets)
    target_scene = equipoise_scene(targets,target_readers,target_joint)
    target_reader_fibers = tuple(
        (name,_classes(targets,table))
        for name,table in target_readers.items())

    extension_arrows = tuple(
        (('affine-extension',remainder,word,branch),
         source_by_pair[remainder,word],
         target_by_triple[remainder,word,branch])
        for remainder in remainders for word in affine_words for branch in (0,1))
    extension_ids = tuple(identity for identity,_,_ in extension_arrows)
    if extension_ids != scan_carriers['row10_sources']:
        raise ValueError('Row-10 scan carrier does not match its native arrows')
    extension_transition_readers = {
        'plus-address':{
            identity:('finite-affine-extension',identity)
            for identity in extension_ids},
        'extension-branch':{
            ('affine-extension',remainder,word,branch):branch
            for remainder in remainders for word in affine_words
            for branch in (0,1)},
        'source-word':{
            ('affine-extension',remainder,word,branch):word
            for remainder in remainders for word in affine_words
            for branch in (0,1)},
        'target-word':{
            ('affine-extension',remainder,word,branch):
                extension_word(word,branch)
            for remainder in remainders for word in affine_words
            for branch in (0,1)},
        'dimension-shift':{
            ('affine-extension',remainder,word,branch):(3,4)
            for remainder in remainders for word in affine_words
            for branch in (0,1)},
        'continuation-arrow':{
            identity:(source,target)
            for identity,source,target in extension_arrows},
        'two-block-return':{
            ('affine-extension',remainder,word,branch):
                (word,word if branch == 0 else output_not(word),branch)
            for remainder in remainders for word in affine_words
            for branch in (0,1)}}
    common_reader_transports = {
        name:{value:value for _,value in records}
        for name,records in affine_scene['reader_tables']}
    affine_continuation = equipoise_scene_transition(
        affine_scene,target_scene,extension_arrows,
        reader_transports=common_reader_transports,
        transition_readers=extension_transition_readers,
        active_transition_readers=('extension-branch',))

    complemented_targets = tuple(
        target_by_triple[remainder,word,1]
        for remainder in remainders for word in affine_words)
    complemented_target_scene = restrict_equipoise_scene(
        target_scene,complemented_targets)
    complemented_arrows = tuple(
        arrow for arrow in extension_arrows if arrow[0][-1] == 1)
    complemented_continuation = equipoise_scene_transition(
        affine_scene,complemented_target_scene,complemented_arrows,
        reader_transports=common_reader_transports)

    # The ++++ row likewise has one finite specialization on the complete
    # affine-extension arrow carrier.  Its readers expose the same arrow as a
    # shift, a continuation, a 3-to-4 boundary change and a two-block return.
    # The lower block returns w; comparison with the upper block returns the
    # branch, so the target together with its pointed remainder returns the
    # addressed arrow exactly.
    row10_occurrences = extension_ids
    extension_arrow_by_id = {
        identity:(source,target) for identity,source,target in extension_arrows}
    row10_finite_scene = affine_continuation['active_arrow_scene']
    row10_readers = {
        name:dict(records) for name,records in row10_finite_scene[
            'reader_tables']}
    row10_cell_reader_binding = (
        ('Vector Address','plus-address'),
        ('Interrogative / Logic','extension-branch'),
        ('Physical Field Node','continuation-arrow'),
        ('Numerical State Node','dimension-shift'),
        ('Continuous Wave Suffix','two-block-return'))
    row10_inverse_records = tuple(
        (identity,
         extension_arrow_by_id[identity][1],
         extension_transition_readers['source-word'][identity],
         extension_transition_readers['extension-branch'][identity])
        for identity in row10_occurrences)

    return {
        'kind':'native_decimal_boolean_affine_bundle',
        'seam':seam,'word_unit':word_unit,'source_scene':scene,
        'reader_fibers':reader_fibers,
        'selector_word_scene':selector_scene,
        'selector_word_records':selector_word_records,
        'selector_evaluation_records':selector_evaluation_records,
        'coordinate_inverses':coordinate_inverses,
        'pointed_word_record':(1,decimal_lift(1),seam),
        'decimal_intertwiner_records':decimal_intertwiner_records,
        'field_intertwiner_records':field_intertwiner_records,
        'seat_action':seat_action,'word_action':word_action,
        'balanced_action':balanced_action,
        'balanced_evaluation_records':balanced_evaluation_records,
        'pullback_inverse_records':pullback_inverse_records,
        'opposite_address_records':opposite_address_records,
        'action_endpoint_equal_sources':action_endpoint_equal_sources,
        'evaluation_step_pairs':evaluation_step_pairs,
        'not_action':not_action,
        'not_transition_readers':tuple(
            (name,tuple(table.items()))
            for name,table in not_transition_readers.items()),
        'complemented_or_records':complemented_or_records,
        'not_commutation_records':not_commutation_records,
        'row8_multi_action_scene':row8_multi_action_scene,
        'row8_cell_reader_binding':row8_cell_reader_binding,
        'row8_inverse_records':row8_inverse_records,
        'row8_parent_action_projection':row8_parent_action_projection,
        'row8_parent_arrow_join':row8_parent_arrow_join,
        # Compatibility alias: this four-arrow join is not a complete action.
        'row8_parent_activity':row8_parent_arrow_join,
        'row8_parent_witness_scene':row8_parent_witness_scene,
        'row8_witness_projection':row8_witness_projection,
        'affine_word_records':affine_word_records,
        'affine_source_scene':affine_scene,
        'affine_pullback_records':affine_pullback_records,
        'affine_or_records':affine_or_records,
        'affine_or_output_fibers':affine_or_output_fibers,
        'affine_target_scene':target_scene,
        'affine_target_reader_fibers':target_reader_fibers,
        'affine_extension_arrow_ids':extension_ids,
        'affine_extension_transition_readers':tuple(
            (name,tuple(table.items()))
            for name,table in extension_transition_readers.items()),
        'affine_continuation':affine_continuation,
        'complemented_target_scene':complemented_target_scene,
        'complemented_continuation':complemented_continuation,
        'row10_finite_scene':row10_finite_scene,
        'row10_cell_reader_binding':row10_cell_reader_binding,
        'row10_inverse_records':row10_inverse_records}


def native_decimal_boolean_affine_activity():
    """Compatibility alias for ``native_decimal_boolean_affine_bundle``."""
    return native_decimal_boolean_affine_bundle()


def witnessed_scene_cell_binding(scene, contact_reader_binding, relation=None):
    """Bind displayed cell contacts to named readers on one scene occurrence.

    Every relation record retains five coordinates:
    ``(witness, cell, common occurrence, reader name, typed reader value)``.
    Consequently a five-cell row join is a join on the retained occurrence,
    while the reader name and value prove which coordinate each cell uses.
    Supplying ``relation`` validates an existing record against this complete
    binding; permuting a cell-to-reader assignment or changing a typed value is
    rejected rather than silently preserving only the common occurrence.
    """
    if scene.get('kind') != 'equipoise_scene':
        raise ValueError('Cell binding requires one atomic equipoise_scene')
    sources = tuple(scene['sources'])
    reader_tables = {name:dict(records)
                     for name,records in scene['reader_tables']}
    binding = tuple(tuple(record) for record in contact_reader_binding)
    if any(len(record) != 2 for record in binding):
        raise ValueError('Expected one cell and reader name per binding')
    cells = tuple(cell for cell,_ in binding)
    reader_names = tuple(name for _,name in binding)
    _validated_source_identities(cells)
    if len(set(reader_names)) != len(reader_names) or \
       any(name not in reader_tables for name in reader_names):
        raise ValueError('Cell binding must select distinct attained readers')
    expected = tuple(
        (('scene-cell-reader-witness',j,source),cell,source,name,
         reader_tables[name][source])
        for j,(cell,name) in enumerate(binding) for source in sources)
    if relation is not None:
        relation = tuple(tuple(record) for record in relation)
        if not _typed_equal(relation,expected):
            raise ValueError(
                'Witnessed cell relation does not match its reader binding')
    occurrence_records = tuple(
        (source,tuple((cell,name,reader_tables[name][source])
                      for cell,name in binding))
        for source in sources)
    cell_source_fibers = tuple(
        (cell,sources) for cell,_ in binding)
    return {'kind':'witnessed_scene_cell_binding','scene':scene,
            'binding':binding,'relation':expected,
            'occurrence_records':occurrence_records,
            'cell_source_fibers':cell_source_fibers}


def witnessed_component_cell_relation(component_links, cell_reader_binding,
                                        reader_tables, relation=None):
    """Lift three-coordinate component links to typed scene-link records.

    ``component_links`` retain ``(witness,cell,occurrence)`` for existing
    cross-source intertwiners.  This return adds the selected reader name and
    its typed value without contracting parallel witnesses.  Supplying an
    existing five-coordinate ``relation`` validates both binding and value.
    """
    links = tuple(tuple(record) for record in component_links)
    if any(len(record) != 3 for record in links):
        raise ValueError('Component links need witness,cell,occurrence')
    _validated_source_identities(witness for witness,_,_ in links)
    binding_records = tuple(tuple(record) for record in cell_reader_binding)
    if any(len(record) != 2 for record in binding_records):
        raise ValueError('Expected one cell and reader name per binding')
    _validated_source_identities(cell for cell,_ in binding_records)
    table_records = {
        name:tuple(table.items()) if hasattr(table,'items') else tuple(table)
        for name,table in reader_tables.items()}
    for records in table_records.values():
        _validated_source_identities(record[0] for record in records)
    tables = {name:dict(records) for name,records in table_records.items()}
    selected = tuple(
        (witness,cell,occurrence,
         _typed_pair_lookup(cell,binding_records))
        for witness,cell,occurrence in links)
    if any(reader not in tables or
           not _typed_contains(occurrence,tables[reader])
           for _,_,occurrence,reader in selected):
        raise ValueError('Every component link needs its selected reader value')
    expected = tuple(
        (witness,cell,occurrence,reader,tables[reader][occurrence])
        for witness,cell,occurrence,reader in selected)
    if relation is not None:
        relation = tuple(tuple(record) for record in relation)
        if not _typed_equal(relation,expected):
            raise ValueError(
                'Witnessed component relation does not match reader values')
    contracted = _contracted_witnesses(
        expected,lambda record:(record[1],record[2]))
    contracted_witness_ids = tuple(
        (key,tuple(record[0] for record in records))
        for key,records in contracted)
    return {'kind':'witnessed_component_cell_relation','binding':binding_records,
            'reader_tables':tuple(
                (name,tuple(table.items())) for name,table in tables.items()),
            'component_link_projection':links,'relation':expected,
            'contracted_cell_occurrence_records':contracted,
            'contracted_cell_occurrence_witness_ids':contracted_witness_ids,
            'contracted_cell_occurrence_witnesses':contracted}


def remainder_native_scene_return(remainder_scene, contact_carrier_name,
                                  component_bindings, relation=None):
    """Return a composite Equipoise network from remainder cells to scenes.

    A component binding is ``(name,atomic_scene,cell_bindings)``.  Each cell
    binding is ``(cell,reader,selected_sources)`` and creates one indexed
    witness relation between the addressed remainder contact and the selected
    source occurrences of that atomic component.  The composite therefore
    retains the real atomic boundary carriers and their projection fibers;
    every source and target ID remains an address within its named carrier.

    ``complete_relation`` (the public ``Mtilde_cell^(5)``) derives
    five-coordinate records directly from the
    tagged network:
    ``(witness,remainder-contact,tagged-component-endpoint,reader,typed-value)``.
    ``complete_link_projection`` (the public ``Mtilde_cell^(3)``) is their
    three-coordinate contraction.  Any native-only restriction is selected
    from this complete relation by its named component tags; it is not the
    meaning of ``complete_link_projection``.  ``component_link_restrictions``
    returns the exact three-coordinate slice for every declared component, so
    callers can assemble a named restriction without building that policy into
    this generic helper.
    ``complete_row_source_return`` groups exactly those component endpoints
    whose linked-contact image equals one complete five-contact placement fiber;
    this is the public ``M_rem^src`` return.
    Equal raw sources in different components remain distinct because both
    endpoints keep their component and local-carrier addresses.  Supplying
    ``relation`` validates an existing complete return against the network.
    """
    if remainder_scene.get('kind') != 'equipoise_scene' or \
       remainder_scene.get('scene_kind') != 'atomic_equipoise_scene':
        raise ValueError('Remainder network needs one atomic boundary scene')
    contact_carriers = dict(remainder_scene['internal_contacts'])
    if contact_carrier_name not in contact_carriers:
        raise ValueError('Unknown remainder contact carrier')
    admitted_contacts = tuple(
        contact_carriers[contact_carrier_name]['contacts'])

    component_bindings = tuple(tuple(spec) for spec in component_bindings)
    if any(len(spec) != 3 for spec in component_bindings):
        raise ValueError(
            'Component binding needs name, atomic scene and cell bindings')
    component_names = tuple(name for name,_,_ in component_bindings)
    if ('remainder' in component_names or
            len(set(component_names)) != len(component_names)):
        raise ValueError('Component names must be distinct')
    if any(scene.get('kind') != 'equipoise_scene' or
           scene.get('scene_kind') != 'atomic_equipoise_scene'
           for _,scene,_ in component_bindings):
        raise ValueError('Every component must be an atomic scene')

    composite_components = [('remainder',remainder_scene)]
    relation_specs = []
    binding_metadata = []
    for component_name,scene,bindings in component_bindings:
        composite_components.append((component_name,scene))
        source_carrier = tuple(scene['sources'])
        reader_tables = {
            name:dict(records) for name,records in scene['reader_tables']}
        bindings = tuple(tuple(binding) for binding in bindings)
        if any(len(binding) != 3 for binding in bindings):
            raise ValueError(
                'Cell binding needs cell, reader and selected sources')
        for binding_index,(cell,reader_name,selected_sources) in enumerate(
                bindings):
            if not _typed_contains(cell,admitted_contacts):
                raise ValueError(
                    'Every component relation cell must belong to the remainder carrier')
            if reader_name not in reader_tables:
                raise ValueError('Unknown reader on component')
            selected_sources = _validated_source_identities(selected_sources)
            if any(not _typed_contains(source,source_carrier)
                   for source in selected_sources):
                raise ValueError(
                    'Selected component occurrence lies outside its atomic scene')
            relation_name = 'remainder-cell:%s:%d' % (
                component_name,binding_index)
            records = tuple(
                (('cell-source',binding_index,source),
                 (('internal-contact',contact_carrier_name),cell),
                 ('source',source))
                for source in selected_sources)
            relation_specs.append((
                relation_name,('remainder',component_name),records))
            binding_metadata.append((
                relation_name,component_name,cell,reader_name,
                selected_sources,reader_tables[reader_name]))

    network = assemble_composite_equipoise_scene(
        tuple(composite_components),tuple(relation_specs))
    tagged_relations = dict(network['tagged_witness_relations'])
    complete_relation = []
    witness_scenes = []
    for (relation_name,component_name,cell,reader_name,
         selected_sources,reader_table) in binding_metadata:
        tagged_relation = tagged_relations[relation_name]
        for witness,endpoints in tagged_relation:
            remainder_endpoint,component_endpoint = endpoints
            source = component_endpoint[2]
            complete_relation.append(
                (witness,remainder_endpoint,component_endpoint,
                 reader_name,reader_table[source]))
        witness_scenes.append((
            relation_name,
            composite_witness_scene(
                network,relation_name,
                (('selected-reader',component_name,'source',reader_name),))))
    complete_relation = tuple(complete_relation)
    if relation is not None:
        relation = tuple(tuple(record) for record in relation)
        if not _typed_equal(relation,complete_relation):
            raise ValueError(
                'Complete remainder relation does not match its scene network')
    complete_link_projection = tuple(
        record[:3] for record in complete_relation)
    component_link_restrictions = tuple(
        (component_name,
         tuple(record for record in complete_link_projection
               if _typed_equal(record[2][0],component_name)))
        for component_name in component_names)
    complete_fibers = _contracted_witnesses(
        complete_relation,
        lambda record:(record[1],record[2],record[3],record[4]))
    component_source_link_records = tuple(
        (component_occurrence,
         tuple((remainder_contact,witness,reader,value)
               for witness,remainder_contact,occurrence,reader,value
               in complete_relation
               if _typed_equal(occurrence,component_occurrence)))
        for component_occurrence in _typed_unique(
            record[2] for record in complete_relation))
    placement = dict(contact_carriers[contact_carrier_name]['placement'])
    placement_fibers = contact_carriers[
        contact_carrier_name]['placement_fibers']
    complete_row_source_return = []
    for component_occurrence,records in component_source_link_records:
        linked_contacts = _typed_unique(record[0][2] for record in records)
        if not linked_contacts:
            continue
        row_source = placement[linked_contacts[0]]
        row_fiber = next((fiber for source,fiber in placement_fibers
                          if _typed_equal(source,row_source)),())
        if (len(linked_contacts) == len(row_fiber) == 5 and
            all(_typed_contains(contact,row_fiber)
                for contact in linked_contacts) and
            all(_typed_contains(contact,linked_contacts)
                for contact in row_fiber)):
            complete_row_source_return.append(
                (component_occurrence,records))
    complete_row_source_return = tuple(complete_row_source_return)
    cell_fibers = tuple(
        (cell,tuple(record for record in complete_relation
                    if _typed_equal(record[1][2],cell)))
        for cell in admitted_contacts)
    return {
        'kind':'remainder_native_scene_return',
        'remainder_scene':remainder_scene,
        'contact_carrier_name':contact_carrier_name,
        'admitted_contacts':admitted_contacts,
        'component_bindings':component_bindings,
        'network':network,
        'binding_metadata':tuple(binding_metadata),
        'witness_scenes':tuple(witness_scenes),
        'complete_relation':complete_relation,
        'complete_link_projection':complete_link_projection,
        'component_link_restrictions':component_link_restrictions,
        'component_source_link_fiber_product':component_source_link_records,
        'complete_row_source_return':complete_row_source_return,
        'contracted_typed_cell_occurrence_records':complete_fibers,
        'cell_relation_fibers':cell_fibers}


def finite_situated_displacement(source_contexts, target_contexts,
                                  source_measure, target_measure, context_map,
                                  source_remainder, target_remainder,
                                  displacement):
    """Exact finite rational-scalar instance of the non-based L7.0 response.

    Contexts, their measures and the actual transition are supplied together.
    The target measure must be the pushforward of the source measure.  This is
    a finite rational control for the displayed theorem, not a claim that an
    arbitrary relation has a rational vector displacement or invariant measure.
    """
    source_contexts = _validated_source_identities(source_contexts)
    target_contexts = _validated_source_identities(target_contexts)
    map_message = 'Measures, remainders and transition must cover their declared contexts'
    source_measure = {u:Fraction(v) for u,v in
                      _validated_source_mapping(
                          source_contexts,source_measure,map_message).items()}
    target_measure = {u:Fraction(v) for u,v in
                      _validated_source_mapping(
                          target_contexts,target_measure,map_message).items()}
    context_map = _validated_source_mapping(
        source_contexts,context_map,map_message)
    source_remainder = {u:Fraction(v) for u,v in
                        _validated_source_mapping(
                            source_contexts,source_remainder,map_message).items()}
    target_remainder = {u:Fraction(v) for u,v in
                        _validated_source_mapping(
                            target_contexts,target_remainder,map_message).items()}
    if (any(not _typed_contains(context_map[u],target_contexts)
           for u in source_contexts)):
        raise ValueError('Measures, remainders and transition must cover their declared contexts')
    if any(v < 0 for v in source_measure.values()) or \
       any(v < 0 for v in target_measure.values()) or \
       sum(source_measure.values(),Fraction(0)) != 1 or \
       sum(target_measure.values(),Fraction(0)) != 1:
        raise ValueError('Context measures must be nonnegative probabilities')
    pushed = {v:sum((source_measure[u] for u in source_contexts
                     if _typed_equal(context_map[u],v)),Fraction(0))
              for v in target_contexts}
    if pushed != target_measure:
        raise ValueError('Target measure is not the supplied transition pushforward')
    source_mean = sum((source_measure[u]*source_remainder[u]
                       for u in source_contexts),Fraction(0))
    target_mean = sum((target_measure[v]*target_remainder[v]
                       for v in target_contexts),Fraction(0))
    displacement = Fraction(displacement)
    raw = {u:displacement+source_remainder[u]-target_remainder[context_map[u]]
           for u in source_contexts}
    centered = {u:displacement+(source_remainder[u]-source_mean)-
                               (target_remainder[context_map[u]]-target_mean)
                for u in source_contexts}
    mean_response = sum((source_measure[u]*centered[u]
                         for u in source_contexts),Fraction(0))
    return {'source_contexts':source_contexts,'target_contexts':target_contexts,
            'source_measure':source_measure,'target_measure':target_measure,
            'context_map':context_map,'source_mean':source_mean,
            'target_mean':target_mean,'raw_response':raw,
            'centered_response':centered,'mean_response':mean_response,
            'displacement':displacement}


def integer_section_transition(period, states, transition, section,
                               cocycle, deck_multiplier=1):
    """Return a lift cocycle before interpreting it as carry, cycle or radix.

    ``section`` selects one integer representative of every residue class
    modulo ``period``. Integer ``cocycle[state]`` and ``deck_multiplier``
    specify the lift globally by

    ``section[next]+period*(deck_multiplier*deck+cocycle[state])``.

    This structural input is exact; no finite probe of an arbitrary callable
    is represented as proof of global deck equivariance.  The cocycle is
    section-dependent, so routes retain both section coordinates and actual
    integer lifts. The deck/cocycle values are coordinates in the kernel
    copy of ``Z``; injection into the total carrier multiplies them by
    ``period``.
    """
    if type(period) is not int or period < 1 or type(deck_multiplier) is not int:
        raise ValueError('Require a positive integer period and integer deck transport')
    states = _validated_source_identities(states)
    map_message = (
        'Transition, section and cocycle must cover one declared state relation')
    transition = _validated_source_mapping(states,transition,map_message)
    section = _validated_source_mapping(states,section,map_message)
    cocycle = _validated_source_mapping(states,cocycle,map_message)
    if any(not _typed_contains(transition[x],states) for x in states):
        raise ValueError('Transition, section and cocycle must cover one declared state relation')
    if any(type(section[x]) is not int for x in states):
        raise ValueError('Section representatives must be integers')
    if any(type(cocycle[x]) is not int for x in states):
        raise ValueError('Lift cocycle values must be integers')
    if len(states) != period or {section[x] % period for x in states} != set(range(period)):
        raise ValueError('Section must represent every quotient class exactly once')
    return {'period':period,'states':states,'transition':transition,
            'section':section,'deck_multiplier':deck_multiplier,
            'cocycle':cocycle}


def integer_section_lift(record, integer):
    """Evaluate the globally specified integer lift at one attained integer."""
    if type(integer) is not int:
        raise ValueError('Lift input must be an integer')
    period = record['period']; section = record['section']
    by_residue = {section[state] % period:state for state in record['states']}
    state = by_residue[integer % period]
    deck = (integer-section[state])//period
    target = record['transition'][state]
    target_deck = record['deck_multiplier']*deck+record['cocycle'][state]
    return section[target]+period*target_deck


def resection_integer_transition(record, section_shift):
    """Move a quotient seam and return the exact cocycle coboundary."""
    states = tuple(record['states']); transition = dict(record['transition'])
    shift = _validated_source_mapping(
        states,section_shift,
        'Section shift must give one integer deck shift per state')
    if any(type(shift[x]) is not int for x in states):
        raise ValueError('Section shift must give one integer deck shift per state')
    alpha = record['deck_multiplier']
    cocycle = {x:record['cocycle'][x]+alpha*shift[x]-shift[transition[x]]
               for x in states}
    section = {x:record['section'][x]+record['period']*shift[x] for x in states}
    return {**record,'section':section,'cocycle':cocycle,'section_shift':shift}


def integer_section_route(record, start, steps, start_deck=0):
    """Follow a quotient route while retaining section and actual lift data.

    Under resectioning, use the deck coordinate representing the same actual
    starting integer.  Restarting at deck zero generally selects another lift
    when the closed route has nontrivial deck transport.
    """
    if start not in record['states'] or type(steps) is not int or steps < 0 or \
       type(start_deck) is not int:
        raise ValueError('Route needs an attained start, integer deck and nonnegative length')
    state = start; deck = start_deck; path = [start]; increments = []
    start_lift = record['section'][start]+record['period']*start_deck
    for _ in range(steps):
        inc = record['cocycle'][state]
        deck = record['deck_multiplier']*deck+inc
        increments.append(inc)
        state = record['transition'][state]
        path.append(state)
    end_lift = record['section'][state]+record['period']*deck
    return {'start':start,'end':state,'states':tuple(path),
            'increments':tuple(increments),'start_deck':start_deck,
            'end_deck':deck,'start_lift':start_lift,'end_lift':end_lift,
            'lift_displacement':end_lift-start_lift,
            'closed_in_quotient':state == start}


def _validated(sources, probes, target, readings):
    sources = _validated_source_identities(sources)
    sources,probes = _validated_readers(sources,probes)
    target = _validated_source_mapping(
        sources,target,'All maps must retain exactly the declared source domain')
    readings = tuple(tuple(record) for record in readings)
    probe_names = tuple(probes)
    if any(len(record)!=2 or
           not _typed_contains(record[0],probe_names)
           for record in readings):
        raise ValueError('Each reading must name an available probe and its value')
    for _,value in readings:
        _require_reflexive_typed_value(value)
    return sources, probes, target, readings


def joint_return(sources, probes, target, readings=()):
    """Return the complete finite source fiber before projecting its target.

    Repeated readings remain separate instances; conflicting values are not
    overwritten. Each target value retains every compatible source witness.
    """
    sources,probes,target,readings = _validated(sources,probes,target,readings)
    fiber = tuple(
        x for x in sources
        if all(_typed_equal(probes[name][x],y) for name,y in readings))
    values = []
    for x in fiber:
        if not _typed_contains(target[x],values):
            values.append(target[x])
    return {'status':'inconsistent' if not fiber else ('forced' if len(values)==1 else 'unresolved'),
            'sources':fiber,'source_unique':len(fiber)==1,'target_values':tuple(values),
            'witnesses':tuple(
                (y,tuple(x for x in fiber if _typed_equal(target[x],y)))
                for y in values),
            'reading_instances':readings}


def minimal_suppliers(sources, probes, target, readings=()):
    """All inclusion-minimal actual record subsets preserving the target result.

    For contradiction, returns all minimal inconsistent subsets. Otherwise it
    preserves the complete target image (not necessarily the full source fiber).
    All wanted values survive every subrecord because they occur with the full
    record. For each source whose target is not wanted, at least one selected
    reading must exclude it. Thus the exact suppliers are the minimal covers
    of those exclusion sets, without repeatedly reconstructing every subrecord.
    Indices retain distinct instances even when probe names coincide.
    """
    sources,probes,target,readings = _validated(sources,probes,target,readings)
    full = joint_return(sources,probes,target,readings)
    wanted = full['target_values']
    requirements = []
    for source in sources:
        _require_reflexive_typed_value(target[source])
        if not _typed_contains(target[source],wanted):
            requirements.append(tuple(
                i for i,(name,value) in enumerate(readings)
                if not _typed_equal(probes[name][source],value)))
    return {'record':full,'supplier_sets':minimal_reading_covers(requirements),
            'preserves':'target image, including emptiness'}


def next_probes(sources, probes, target, readings=(), include_branch_reports=True):
    """All target-informative single probes in the supplied finite policy.

    Returns ordered pairs and complete conditional source fibers. Some branches
    can remain ambiguous. Empty output does not assert absence of readers outside
    the supplied catalogue; no candidate value is treated as already measured.
    On the current compatible fiber, each candidate relation is exactly
    ``B_(J,t)(g)=D_J(g) intersect (K^2 minus Eq(t))``. The returned Rainbow
    report compares these relations by equality, strict inclusion or
    incomparability without assigning a scalar rank. For every possible
    attained ``g=y``, ``attained_value_branch_reports`` returns the exact source
    restriction, its restricted atomic scene, and a freshly recomputed Rainbow
    report and next-candidate family. On a returned fiber ``F`` the recomputed
    relation is exactly ``B^F_(J,t)(g)=B_(J,t)(g) intersect F^2``. Therefore
    restriction preserves every inclusion direction: strict inclusion may
    remain strict or collapse to equality, and an empty restricted face may
    remove a candidate from its target-informative family, but restriction
    cannot reverse an inclusion. The ``available`` fields name that policy's
    informative candidates; physical or operational acquisition availability
    requires its separately supplied domain/dependency law. These are possible
    branches, not observed values. The
    restricted scene is admissible as the next carrier; an actual
    continuation arrow can then enter ``equipoise_scene_cascade`` without
    treating the reading incidence itself as a transition.
    Existing operation compositions can supply further contextual readers:
    P6e and continuation.contextual_partition give their finite deterministic
    closure. Catalogue exhaustion here is not exhaustion of those functions.
    ``include_branch_reports=False`` omits the Rainbow/scene material for callers
    exhaustively checking only the older next-probe result.
    """
    sources,probes,target,readings = _validated(sources,probes,target,readings)
    current = joint_return(sources,probes,target,readings)
    fiber = current['sources']

    def fiber_stage(stage_sources):
        stage_sources = tuple(stage_sources)
        if not stage_sources:
            return None
        stage_probes = {
            name:{source:table[source] for source in stage_sources}
            for name,table in probes.items()}
        stage_probe_readers = {
            ('probe',name):table for name,table in stage_probes.items()}
        stage_target = {
            source:target[source] for source in stage_sources}
        rainbow = relation_rainbow(
            stage_sources,stage_probe_readers,
            targets={'target':stage_target})
        target_relations = tuple(
            (reader_name[1],dict(query_relations)['target'])
            for reader_name,query_relations in
            rainbow['candidate_target_distinction_relations'])
        available = tuple(
            name for name,relation in target_relations if relation)
        wrapped_inclusion = dict(
            rainbow['candidate_target_distinction_inclusion_orders'])['target']
        inclusion = tuple(
            (left[1],right[1],relation)
            for left,right,relation in wrapped_inclusion)
        stage_readers = {
            **stage_probe_readers,
            ('target','target'):stage_target}
        joint_relation = _typed_unique(
            tuple(table[source] for table in stage_readers.values())
            for source in stage_sources)
        scene = equipoise_scene(stage_sources,stage_readers,joint_relation)
        return {
            'sources':stage_sources,
            'scene':scene,
            'rainbow':rainbow,
            'candidate_target_distinction_relations':target_relations,
            'candidate_target_distinction_inclusion_order':inclusion,
            'available_probes':available,
            'available_candidate_target_distinction_inclusion_order':tuple(
                record for record in inclusion
                if record[0] in available and record[1] in available)}

    current_stage = fiber_stage(fiber) if include_branch_reports else None
    result = []
    for name,table in probes.items():
        separated = tuple((x,y) for x in fiber for y in fiber
                          if not _typed_equal(target[x],target[y])
                          and not _typed_equal(table[x],table[y]))
        if not separated:
            continue
        values = []
        for x in fiber:
            if not _typed_contains(table[x],values):
                values.append(table[x])
        branches = tuple((y,joint_return(sources,probes,target,readings+((name,y),))) for y in values)
        branch_reports = []
        if include_branch_reports:
            for value,branch in branches:
                stage = fiber_stage(branch['sources'])
                branch_reports.append((value,{
                    'reading':(name,value),
                    'return':branch,
                    'restricted_scene':restrict_equipoise_scene(
                        current_stage['scene'],branch['sources']),
                    'rainbow':stage['rainbow'],
                    'candidate_target_distinction_relations':
                        stage['candidate_target_distinction_relations'],
                    'candidate_target_distinction_inclusion_order':
                        stage['candidate_target_distinction_inclusion_order'],
                    'available_probes':stage['available_probes'],
                    'available_candidate_target_distinction_inclusion_order':
                        stage[
                            'available_candidate_target_distinction_inclusion_order']}))
        result.append({
            'probe':name,
            'query_relevant_distinction_relation':separated,
            'separated_ordered_pairs':separated,
            'possible_acquisitions':branches,
            'attained_value_branch_reports':tuple(branch_reports)})
    return {
        'current':current,
        'current_fiber_scene':(
            None if current_stage is None else current_stage['scene']),
        'current_rainbow':(
            None if current_stage is None else current_stage['rainbow']),
        'candidate_target_distinction_relations':(
            () if current_stage is None else
            current_stage['candidate_target_distinction_relations']),
        'candidate_target_distinction_inclusion_order':(
            () if current_stage is None else
            current_stage['candidate_target_distinction_inclusion_order']),
        'available_candidate_target_distinction_inclusion_order':(
            () if current_stage is None else
            current_stage[
                'available_candidate_target_distinction_inclusion_order']),
        'candidates':tuple(result),
        'catalogue_exhausted_for_target':not result}


def attained_interrogation_cascade(sources, probes, target, answer_records,
                                   initial_readings=()):
    """Install supplied attained answers as one witnessed scene cascade.

    ``answer_records`` is a supplied ordered trace.  Each record is
    ``(answer occurrence, probe, attained value)`` or those three fields plus
    one supplied acquisition-dependency value.  The order is not inferred
    from probe names, displayed values or a separate interrogator object.

    Every boundary retains the original source carrier and all supplied probe
    and target readers.  Its joint locus is the exact fiber of the readings
    attained so far.  For one answer, every occurrence in the inherited locus
    supplies an identity arrow.  Arrows whose observed probe value equals the
    supplied attained value close in the next locus; all other identity arrows
    remain explicit nonclosure records.  ``next_probes`` supplies the exact
    induced restricted scene and recomputed target-distinction order.  Thus
    the ambient inside/outside placement and the induced answer fiber remain
    separately recoverable.

    Target closure means that the target is constant on the current source
    fiber; it does not require a singleton source.  An unresolved trace stops
    separately when the supplied catalogue has no target-informative extension
    or when such extensions exist but no further attained answer occurrence
    was supplied.  Any structurally valid suffix after a stop is retained as
    unconsumed rather than silently evaluated or discarded.
    """
    sources,probes,target,initial_readings = _validated(
        sources,probes,target,initial_readings)
    if not sources:
        raise ValueError(
            'An attained interrogation requires a nonempty source carrier')

    supplied_answers = tuple(tuple(record) for record in answer_records)
    if any(len(record) not in (3,4) for record in supplied_answers):
        raise ValueError(
            'Expected answer occurrence, probe, attained value and optional dependency')
    answer_ids = _validated_source_identities(
        record[0] for record in supplied_answers)
    probe_names = tuple(probes)
    if any(not _typed_contains(record[1],probe_names)
           for record in supplied_answers):
        raise ValueError('Every attained answer must name a supplied probe')
    for record in supplied_answers:
        _require_reflexive_typed_value(record[2])
    normalized_answers = tuple(
        (record[0],record[1],record[2],
         (record[3] if len(record)==4 else
          ('unprovided-acquisition-dependency',record[0])))
        for record in supplied_answers)
    supplied_answer_trace_relation = tuple(
        (('supplied-answer-trace',index,identity),index,identity,
         probe,value,dependency)
        for index,(identity,probe,value,dependency) in
        enumerate(normalized_answers))
    supplied_answer_successor_relation = tuple(
        (('supplied-answer-successor',left[0],right[0]),left[0],right[0])
        for left,right in zip(normalized_answers,normalized_answers[1:]))

    boundary_readers = {
        **{('probe',name):table for name,table in probes.items()},
        ('target','target'):target}

    def ambient_boundary_scene(fiber):
        fiber = tuple(fiber)
        if not fiber:
            raise ValueError(
                'An attained interrogation boundary requires a nonempty fiber')
        joint = _typed_unique(
            tuple(table[source] for table in boundary_readers.values())
            for source in fiber)
        scene = equipoise_scene(sources,boundary_readers,joint)
        if not _typed_equal(
                scene['locus_record']['inside_locus_sources'],fiber):
            raise ValueError(
                'The complete reader tuple did not regenerate its answer fiber')
        return scene

    readings = tuple(initial_readings)
    report = next_probes(sources,probes,target,readings)
    if report['current']['status'] == 'inconsistent':
        raise ValueError(
            'Initial readings do not describe an attained interrogation fiber')
    boundary_scenes = [ambient_boundary_scene(report['current']['sources'])]
    transition_specs = []
    stage_records = []
    consumed_count = 0

    while True:
        current = report['current']
        if current['status'] == 'forced':
            stop_status = 'target-closed'
            break
        if not report['candidates']:
            stop_status = 'unresolved-no-catalogue-extension'
            break
        if consumed_count == len(normalized_answers):
            stop_status = 'unresolved-no-supplied-extension'
            break

        answer_id,probe_name,attained_value,dependency = \
            normalized_answers[consumed_count]
        candidates = tuple(
            candidate for candidate in report['candidates']
            if _typed_equal(candidate['probe'],probe_name))
        if len(candidates) != 1:
            raise ValueError(
                'Supplied answer probe is not a current target-informative candidate')
        candidate = candidates[0]
        branches = tuple(
            branch for value,branch in
            candidate['attained_value_branch_reports']
            if _typed_equal(value,attained_value))
        if len(branches) != 1:
            raise ValueError(
                'Supplied answer value is not attained on the current fiber')
        branch = branches[0]
        post_readings = readings+((probe_name,attained_value),)
        post_report = next_probes(sources,probes,target,post_readings)
        if post_report['current']['status'] == 'inconsistent':
            raise ValueError('An attained answer produced an empty source fiber')
        if (not _typed_equal(
                branch['return']['sources'],
                post_report['current']['sources']) or
                not _typed_equal(
                    branch['candidate_target_distinction_inclusion_order'],
                    post_report[
                        'candidate_target_distinction_inclusion_order']) or
                not _typed_equal(
                    branch[
                        'available_candidate_target_distinction_inclusion_order'],
                    post_report[
                        'available_candidate_target_distinction_inclusion_order'])):
            raise ValueError(
                'Attained branch and recomputed interrogation report disagree')

        current_sources = tuple(current['sources'])
        matching_sources = tuple(branch['return']['sources'])
        nonmatching_sources = tuple(
            source for source in current_sources
            if not _typed_contains(source,matching_sources))
        target_scene = ambient_boundary_scene(matching_sources)
        boundary_scenes.append(target_scene)

        arrows = tuple(
            (('attained-answer-arrow',answer_id,source),source,source)
            for source in current_sources)
        arrow_ids = tuple(identity for identity,_,_ in arrows)
        observed_values = {
            identity:probes[probe_name][source]
            for identity,source,_ in arrows}
        answer_matches = {
            identity:_typed_equal(observed_values[identity],attained_value)
            for identity in arrow_ids}
        matching_arrows = tuple(
            record for record in arrows if answer_matches[record[0]])
        nonmatching_arrows = tuple(
            record for record in arrows if not answer_matches[record[0]])
        if (not _typed_same_family(
                (record[1] for record in matching_arrows),matching_sources) or
                not _typed_same_family(
                    (record[1] for record in nonmatching_arrows),
                    nonmatching_sources)):
            raise ValueError(
                'Answer identity-arrow partition disagrees with its source fiber')

        # The attained answer is also the ordinary descent of the partial
        # identity action on its matching source fiber.  This uses the same
        # current probe and the same source occurrences as the arrow carrier;
        # the direct link below makes the two projections one activity.
        answer_reader_name = ('probe',probe_name)
        current_value_context = reader_value_context_scene(
            report['current_fiber_scene'],report['current_rainbow'],
            (answer_reader_name,))
        answer_value_activity = partial_reader_action_descent(
            current_sources,
            {source:probes[probe_name][source] for source in current_sources},
            tuple((source,source) for source in matching_sources),
            reader_value_context=current_value_context,
            reader_name=answer_reader_name)
        answer_activity_field = {
            field:index for index,field in enumerate(
                answer_value_activity['value_activity_record_schema'])}
        attained_activity_records = tuple(
            record for record in answer_value_activity['value_activity_records']
            if _typed_equal(
                record[answer_activity_field['Nominal']],attained_value))
        if len(attained_activity_records) != 1:
            raise ValueError(
                'The attained answer did not select one value activity')
        attained_activity = attained_activity_records[0]
        expected_value_function = ((attained_value,attained_value),)
        if (not _typed_same_family(
                answer_value_activity['domain_sources'],matching_sources) or
                not answer_value_activity['descends'] or
                not _typed_equal(
                    answer_value_activity['descended_partial_value_function'],
                    expected_value_function)):
            raise ValueError(
                'The answer closure and its partial value descent disagree')
        canonical_link = dict(
            answer_value_activity['reader_value_context'][
                'canonical_reader_value_links'])[answer_reader_name]
        canonical_context_records = tuple(
            record for record in canonical_link['context_recovery_records']
            if _typed_equal(record[0],attained_activity[0]))
        if len(canonical_context_records) != 1:
            raise ValueError(
                'The attained value activity lacks one canonical context')
        canonical_context = canonical_context_records[0]
        if not _typed_equal(
                canonical_context[4],
                attained_activity[answer_activity_field['Ordinal']]):
            raise ValueError(
                'The attained value context and canonical projection disagree')

        activity_witness_by_source = {
            source:witness
            for activity in answer_value_activity['value_activity_records']
            for source,witness in
                activity[answer_activity_field['Ordinal']]}
        activity_context_by_source = {
            source:activity[answer_activity_field['context']]
            for activity in answer_value_activity['value_activity_records']
            for source,_ in activity[answer_activity_field['Ordinal']]}
        arrow_by_source = {
            source:identity for identity,source,_ in arrows}
        answer_value_activity_arrow_links = tuple(
            (('answer-value-activity-arrow',answer_id,source),
             activity_witness_by_source[source],arrow_by_source[source],source,
             ('matching' if _typed_contains(source,matching_sources)
              else 'relative-NOT'),activity_context_by_source[source])
            for source in current_sources)
        if (tuple(record[1] for record in
                  answer_value_activity_arrow_links) !=
                tuple(activity_witness_by_source[source]
                      for source in current_sources) or
                tuple(record[2] for record in
                      answer_value_activity_arrow_links) != arrow_ids):
            raise ValueError(
                'Answer value activity does not cover the identity-arrow carrier')
        selected_answer_context = {
            'context':attained_activity[answer_activity_field['context']],
            'nominal':attained_value,
            'ordinal':tuple(
                (source,identity) for identity,source,_ in matching_arrows),
            'cardinal':len(matching_arrows),
            'relative-NOT':tuple(
                (source,identity,observed_values[identity])
                for identity,source,_ in nonmatching_arrows),
            'canonical-value-boundary':canonical_context[1],
            'canonical-member-links':canonical_context[2],
            'canonical-complement-links':canonical_context[3]}

        pre_order = report[
            'candidate_target_distinction_inclusion_order']
        post_order = post_report[
            'candidate_target_distinction_inclusion_order']
        pre_available_order = report[
            'available_candidate_target_distinction_inclusion_order']
        post_available_order = post_report[
            'available_candidate_target_distinction_inclusion_order']
        transition_readers = {
            'answer-occurrence':{
                identity:answer_id for identity in arrow_ids},
            'probe':{identity:probe_name for identity in arrow_ids},
            'attained-value':{
                identity:attained_value for identity in arrow_ids},
            'observed-value':observed_values,
            'answer-matches':answer_matches,
            'pre-answer-candidate-order':{
                identity:pre_order for identity in arrow_ids},
            'post-answer-candidate-order':{
                identity:post_order for identity in arrow_ids},
            'pre-answer-available-order':{
                identity:pre_available_order for identity in arrow_ids},
            'post-answer-available-order':{
                identity:post_available_order for identity in arrow_ids},
            'supplied-acquisition-dependency':{
                identity:dependency for identity in arrow_ids}}
        reader_transports = {
            name:tuple((value,value) for value in _typed_unique(
                table[source] for source in current_sources))
            for name,table in boundary_readers.items()}
        transition_specs.append({
            'transition_occurrences':arrows,
            'reader_transports':reader_transports,
            'transition_readers':transition_readers,
            'active_transition_readers':('answer-matches',),
            'activity_order_relation':pre_order,
            'returned_order_relation':post_order})

        answer_to_arrow_relation = tuple(
            (('answer-occurrence-arrow',answer_id,source),
             answer_id,identity)
            for identity,source,_ in arrows)
        branch_to_ambient_boundary_inclusion = tuple(
            (('answer-branch-boundary',answer_id,source),
             ('induced-answer-branch','source',source),
             ('ambient-answer-boundary','source',source))
            for source in matching_sources)
        branch_to_ambient_projection_fibers = (
            ('induced-answer-branch',_contracted_witnesses(
                branch_to_ambient_boundary_inclusion,
                lambda record:record[1])),
            ('ambient-answer-boundary',_contracted_witnesses(
                branch_to_ambient_boundary_inclusion,
                lambda record:record[2])))
        stage_records.append({
            'stage_index':consumed_count,
            'answer_record':supplied_answers[consumed_count],
            'normalized_answer_record':normalized_answers[consumed_count],
            'readings_before':readings,
            'readings_after':post_readings,
            'pre_report':report,
            'selected_candidate':candidate,
            'selected_branch_report':branch,
            'post_report':post_report,
            'source_boundary_scene':boundary_scenes[-2],
            'target_boundary_scene':target_scene,
            'branch_restricted_scene':branch['restricted_scene'],
            'branch_restriction_inclusion':
                branch['restricted_scene']['restriction_inclusion'],
            'branch_restriction_projection_fibers':
                branch['restricted_scene']['restriction_projection_fibers'],
            'branch_to_ambient_boundary_inclusion':
                branch_to_ambient_boundary_inclusion,
            'branch_to_ambient_boundary_projection_fibers':
                branch_to_ambient_projection_fibers,
            'current_sources':current_sources,
            'matching_sources':matching_sources,
            'nonmatching_sources':nonmatching_sources,
            'identity_arrows':arrows,
            'matching_identity_arrows':matching_arrows,
            'nonmatching_identity_arrows':nonmatching_arrows,
            'answer_value_activity':answer_value_activity,
            'selected_answer_value_activity_record':attained_activity,
            'answer_value_activity_arrow_links':
                answer_value_activity_arrow_links,
            'selected_answer_context':selected_answer_context,
            'answer_occurrence_to_arrow_relation':
                answer_to_arrow_relation,
            'pre_candidate_order':pre_order,
            'post_candidate_order':post_order,
            'pre_available_candidate_order':pre_available_order,
            'post_available_candidate_order':post_available_order})
        readings = post_readings
        report = post_report
        consumed_count += 1

    cascade = equipoise_scene_cascade(
        tuple(boundary_scenes),tuple(transition_specs))
    final_way_records = tuple(
        record for record in cascade['returned_way_records']
        if (record[1]['boundary_index'] == consumed_count and
            record[1]['status'] == 'final-boundary'))
    final_nonclosing_way_records = tuple(
        record for record in cascade['returned_way_records']
        if (record[1]['boundary_index'] == consumed_count and
            record[1]['status'] == 'first-failure-boundary'))
    final_way_sources = _typed_unique(
        record[1]['current_occurrence'] for record in final_way_records)
    if not _typed_same_family(
            final_way_sources,report['current']['sources']):
        raise ValueError(
            'The interrogation stop does not return its final way fiber')
    stop_return_status = {
        'target-closed':'target-closed-return',
        'unresolved-no-catalogue-extension':'open-catalogue-frontier',
        'unresolved-no-supplied-extension':'open-supplier-frontier'}[stop_status]
    stop_occurrence = (
        'attained-interrogation-stop',consumed_count,stop_status)
    stop_way_relation = tuple(
        (('attained-stop-way',stop_occurrence,key),
         stop_occurrence,key,stop_return_status,report['current'])
        for key,_ in final_way_records)
    returned_order_records = cascade['returned_order_records']
    completed_stage_records = []
    for index,record in enumerate(stage_records):
        answer_value_context_arrow_order_relation = []
        for link in record['answer_value_activity_arrow_links']:
            arrow_id = link[2]
            order_matches = tuple(
                order_key for order_key,order_record in returned_order_records
                if (order_record['stage_index'] == index and
                    _typed_equal(
                        order_record['placed_stage_incidence'][0][1],
                        arrow_id)))
            if len(order_matches) != 1:
                raise ValueError(
                    'Every answer value/context arrow must enter one returned Order')
            order_key = order_matches[0]
            answer_value_context_arrow_order_relation.append((
                ('answer-value-context-arrow-returned-order',link[0],order_key),
                link[0],link[5],link[1],arrow_id,order_key,link[3],link[4]))
        answer_value_context_arrow_order_relation = tuple(
            answer_value_context_arrow_order_relation)
        answer_value_context_arrow_order_projection_fibers = (
            ('answer-value-arrow-link',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[1])),
            ('value-context',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[2])),
            ('value-activity-witness',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[3])),
            ('answer-arrow',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[4])),
            ('returned-order',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[5])),
            ('source',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[6])),
            ('answer-status',_contracted_witnesses(
                answer_value_context_arrow_order_relation,
                lambda relation:relation[7])))
        completed_stage_records.append({
            **record,
            'transition':cascade['stages'][index],
            'answer_value_context_arrow_order_relation':
                answer_value_context_arrow_order_relation,
            'answer_value_context_arrow_order_projection_fibers':
                answer_value_context_arrow_order_projection_fibers})
    completed_stage_records = tuple(completed_stage_records)
    consumed = supplied_answers[:consumed_count]
    unconsumed = supplied_answers[consumed_count:]
    consumed_answer_trace_relation = \
        supplied_answer_trace_relation[:consumed_count]
    final_restricted_scene = (
        completed_stage_records[-1]['branch_restricted_scene']
        if completed_stage_records else report['current_fiber_scene'])
    available_extensions = tuple(
        candidate['probe'] for candidate in report['candidates'])
    answer_occurrence_to_arrow_relation = tuple(
        relation for record in completed_stage_records
        for relation in record['answer_occurrence_to_arrow_relation'])
    matching_identity_arrows = tuple(
        arrow for record in completed_stage_records
        for arrow in record['matching_identity_arrows'])
    nonmatching_identity_arrows = tuple(
        arrow for record in completed_stage_records
        for arrow in record['nonmatching_identity_arrows'])
    branch_to_ambient_boundary_inclusion = tuple(
        relation for record in completed_stage_records
        for relation in record['branch_to_ambient_boundary_inclusion'])
    answer_value_context_arrow_order_relation = tuple(
        relation for record in completed_stage_records
        for relation in record[
            'answer_value_context_arrow_order_relation'])
    return {
        'kind':'attained_interrogation_cascade',
        'sources':sources,'probes':probes,'target':target,
        'initial_readings':initial_readings,
        'supplied_answer_records':supplied_answers,
        'normalized_answer_records':normalized_answers,
        'supplied_answer_trace_relation':
            supplied_answer_trace_relation,
        'supplied_answer_successor_relation':
            supplied_answer_successor_relation,
        'consumed_answer_records':consumed,
        'consumed_answer_trace_relation':consumed_answer_trace_relation,
        'unconsumed_answer_records':unconsumed,
        'consumed_answer_count':consumed_count,
        'answer_trace_relation':consumed_answer_trace_relation,
        'stop_return_occurrence':stop_occurrence,
        'stop_return_status':stop_return_status,
        'stop_way_relation':stop_way_relation,
        'final_way_records':final_way_records,
        'final_nonclosing_way_records':final_nonclosing_way_records,
        'boundary_scenes':tuple(boundary_scenes),
        'transition_specs':tuple(transition_specs),
        'stage_records':completed_stage_records,
        'answer_occurrence_to_arrow_relation':
            answer_occurrence_to_arrow_relation,
        'answer_value_context_arrow_order_relation':
            answer_value_context_arrow_order_relation,
        'matching_identity_arrows':matching_identity_arrows,
        'nonmatching_identity_arrows':nonmatching_identity_arrows,
        'branch_to_ambient_boundary_inclusion':
            branch_to_ambient_boundary_inclusion,
        'cascade':cascade,
        'final_readings':readings,
        'final_return':report['current'],
        'final_next_probe_report':report,
        'final_restricted_scene':final_restricted_scene,
        'final_ambient_boundary_scene':boundary_scenes[-1],
        'stop_status':stop_status,
        'target_closed':stop_status == 'target-closed',
        'unresolved_no_extension':stop_status.startswith(
            'unresolved-no-'),
        'available_unsupplied_extensions':available_extensions}


def situated_readers(contacts, situation):
    """Return reader and outcome fibers at one supplied situation.

    Each contact is (occurrence_identity, situation, reader, outcome).
    Reader and outcome are projections of the same attained contacts. Their
    statuses are independent: several readers can agree on one outcome, and
    one reader can retain several outcomes. Every occurrence remains in its
    reader and outcome fiber. ``status`` retains the reader-status contract.
    """
    contacts = tuple(tuple(contact) for contact in contacts)
    if any(len(contact) != 4 for contact in contacts):
        raise ValueError('Expected occurrence, situation, reader and outcome')
    _validated_source_identities(contact[0] for contact in contacts)
    attained = tuple(
        contact for contact in contacts
        if _typed_equal(contact[1],situation))
    readers = []
    for _,_,reader,_ in attained:
        if not _typed_contains(reader,readers):
            readers.append(reader)
    grouped = tuple((reader,tuple((identity,outcome) for identity,_,r,outcome
                                   in attained if _typed_equal(r,reader)))
                    for reader in readers)
    outcomes = []
    for _,_,_,outcome in attained:
        if not _typed_contains(outcome,outcomes):
            outcomes.append(outcome)
    outcome_fibers = tuple(
        (outcome,tuple(contact for contact in attained
                       if _typed_equal(contact[3],outcome)))
        for outcome in outcomes)
    status = 'unattained' if not attained else ('forced' if len(readers) == 1 else 'ambiguous')
    outcome_status = ('unattained' if not attained else
                      'forced' if len(outcomes) == 1 else 'ambiguous')
    return {'status':status,'situation':situation,'contacts':attained,
            'readers':tuple(readers),'reader_outcomes':grouped,
            'outcomes':tuple(outcomes),'outcome_fibers':outcome_fibers,
            'outcome_status':outcome_status}


def not_within(whole, included):
    """Typed NOT: exclusion only relative to one declared finite whole."""
    whole = _validated_source_identities(whole)
    included = _validated_source_identities(included)
    if any(not _typed_contains(x,whole) for x in included):
        raise ValueError('Included relation is outside the declared whole')
    return tuple(x for x in whole if not _typed_contains(x,included))


def nt_equal_fibers(sources, observation, within=None):
    """Situated N'T: every unresolved distinct pair under an actual reader.

    This is not Boolean complement. Output values are compared for equality;
    their spelling or numerical encoding is irrelevant. `within` can restrict
    the calculation to an already compatible source fiber.
    """
    sources = _validated_source_identities(sources)
    observation = _validated_source_mapping(
        sources,observation,'Observation must cover exactly the source domain')
    active = sources if within is None else _validated_source_identities(within)
    if any(not _typed_contains(x,sources) for x in active):
        raise ValueError('N\'T restriction must be a source subrelation')
    classes = []
    for x in active:
        for value,members in classes:
            if _typed_equal(observation[x],value):
                members.append(x)
                break
        else:
            classes.append([observation[x],[x]])
    classes = tuple((value,tuple(members)) for value,members in classes)
    pairs = tuple((x,y) for _,members in classes for x in members for y in members
                  if not _typed_equal(x,y))
    return {'classes':classes,'ordered_unresolved_pairs':pairs,
            'separating':not pairs,'source_restriction':active}


def joint_integer_target(records, target):
    """Stack labeled integer equations on shared source slots BEFORE projection.

    Each record is (identity, coefficient row, right-hand integer). Source slot
    identity/order must be established by the caller; equal lengths alone do
    not establish shared physical origin. Uses the existing lattice solver.
    """
    records = tuple(tuple(record) for record in records)
    if any(len(record)!=3 for record in records):
        raise ValueError('Expected labeled coefficient rows and right-hand values')
    identities = _validated_source_identities(record[0] for record in records)
    answer = integer_target(tuple(record[1] for record in records),
                            tuple(record[2] for record in records),target)
    return {**answer,'equation_instances':identities}
