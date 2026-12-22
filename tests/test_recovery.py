"""Check the evidence used by the running demonstration, including its omissions."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demonstrators"))
import unicode_math_homograph_sanitizer as demo
import collatz_seam_carry_and_horizon_bit as collatz
import dirichlet_greens_carry_and_schur_memory as string
import non_von_neumann_epoch_and_untime_control as timing
import projective_mobius_tropical_and_cyclic_fixpoint as proj_mobius
import sensor_calibration_permutation_tomography as cal_tomo
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "methodologies"))
import general_mathematics_continuum as continuum
sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                       "org_constellation" / "ascii-hamming-silicon"))
import verify_ascii_hamming_silicon as decimal_check


def byte_witnesses():
    """Start with bytes, independently of the demonstrator's scalar loop."""
    for a in range(224, 240):
        for b in range(128, 192):
            for c in range(128, 192):
                try:
                    scalar = ord(bytes((a, b, c)).decode("utf-8"))
                except UnicodeDecodeError:
                    continue
                check = 0
                for bit in range(7):
                    if scalar & (1 << bit):
                        check ^= bit + 1
                yield scalar, (scalar // 512, (a ^ b ^ c) % 128, check)


class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = dict(byte_witnesses())

    def check_calls(self, run):
        """Compare the actual multiset of inverse calls with the declared domain."""
        pending = {obs: cp for cp, obs in self.reference.items()}
        self.assertEqual(len(self.reference), 61440)
        self.assertEqual(len(pending), len(self.reference))
        inverse = demo.recover_three_byte
        acquire = demo.three_byte_record

        def measure(cp, drop=9):
            obs = acquire(cp, drop)
            _, fold, check = self.reference[cp]
            self.assertEqual(obs, (cp // (2 ** drop), fold, check),
                             f"wrong fields for U+{cp:04X}")
            return obs

        def observe(*record):
            self.assertIn(record, pending, "unexpected or repeated observation")
            cp = pending.pop(record)
            result = inverse(*record)
            self.assertEqual(result, cp, f"incorrect inverse at {record}")
            return result

        with patch.object(demo, "recover_three_byte", observe), \
                patch.object(demo, "three_byte_record", measure):
            report = run()
        self.assertEqual(len(pending), 0, "missing inverse calls")
        self.assertEqual(report["three_byte_scalars_recovered"], len(self.reference))

    def test_actual_calls(self):
        self.check_calls(demo.verify_si_case_space_mathml_and_lingcode_readhead)

    def test_window_pyramid(self):
        from itertools import combinations, product
        from math import gcd

        unit = 142857
        carried = ("142857", "428571", "714285", "999999", "285714", "571428", "857142")
        interior = ("142857", "478521", "214785", "785214", "521478", "857142")
        square = carried[:3] + carried[4:]
        atlas = (Path(__file__).resolve().parents[1] /
                 "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text(encoding="utf-8")
        table = atlas.split("start   carried", 1)[1].split("~~~", 1)[0].splitlines()[2:9]
        self.assertEqual(len(table), 7)
        for i, word in enumerate(carried):
            side = interior[i - (i > 3)] if i != 3 else "·"
            fields = table[i].split()
            self.assertEqual(fields[:3], [str(i), word, side])
            if i != 3:
                self.assertEqual("".join(fields[4:10]), side)
        minima = [27] * 8
        for a, s in product(range(7), range(1, 7)):
            totals = {}
            for k in range(8):
                columns = continuum.window_columns(10, 7, a, s, k, 6)
                positions = [(a + s*h) % 7 for h in range(k)]
                # Independent block expansion retains the raw digits before carry.
                blocks = [f"{i*unit:06d}" for i in positions]
                self.assertEqual(columns, tuple(sum(int(w[j]) for w in blocks) for j in range(6)))
                value = sum(v*10**(5-j) for j, v in enumerate(columns))
                self.assertEqual(value, unit * sum(positions))
                totals[k] = value // unit % 7
                if k == 2 and s == 1:
                    self.assertEqual(1 + (value - 1) % 999999, int(carried[a]))
                if s == 1:
                    minima[k] = min(minima[k], min(columns))
                rest = continuum.window_columns(10, 7, a + k*s, s, 7-k, 6)
                self.assertEqual(tuple(map(sum, zip(columns, rest))), (27,)*6)
                self.assertEqual(continuum.window_columns(10, 7, 10*a, 10*s, k, 6),
                                 columns[1:] + columns[:1])
            for k, l in combinations(range(1, 7), 2):
                self.assertEqual(continuum.recover_window(7, k, totals[k], l, totals[l]), (a, s))
        self.assertEqual(minima, [0, 0, 1, 3, 7, 12, 19, 27])
        self.assertEqual(continuum.recover_window(7, 1, 1, 2, 3), (1, 1))
        self.assertEqual(continuum.recover_window(7, 1, 1, 2, 30), (1, 0),
                         "misaligned tier silently repaired")
        with self.assertRaises(ValueError):
            continuum.recover_window(6, 1, 1, 3, 6)
        self.assertEqual(continuum.window_columns(10, 7, 1, 0, 3, 6), (3,12,6,24,15,21))

        # Enumerate the swaps that fix the outer rows. Count equivalence under
        # whole complementary row/column swaps using all corner parities.
        layouts = set()
        classes = Counter()
        for bits in product(range(2), repeat=6):
            mark = (0,0,0) + bits
            board = tuple("".join(row[(j+3*mark[3*min(i,5-i)+j%3]) % 6]
                                  for j in range(6)) for i, row in enumerate(square))
            layouts.add(board)
            for line in (*board, *zip(*board)):
                self.assertEqual(sorted(line), sorted(square[0]))
            key = tuple(mark[3*i+j] ^ mark[3*i+l] ^ mark[3*k+j] ^ mark[3*k+l]
                        for i,k in combinations(range(3), 2) for j,l in combinations(range(3), 2))
            classes[key] += 1
            if board == interior:
                self.assertEqual(bits, (0,1,0,1,0,0))
                self.assertTrue(any(key))
        self.assertIn(interior, layouts)
        self.assertEqual((len(layouts), len(classes), set(classes.values())), (64,16,{4}))
        for board, rows, cols in [(square, ("12","34","56"), ("135","246")),
                                  (interior, ("14","25","36"), ("123","456"))]:
            for r, c in product(rows, cols):
                self.assertEqual(sorted(board[int(i)-1][int(j)-1] for i,j in product(r,c)),
                                 sorted("142857"))
        self.assertEqual(square[0][:3]+square[3][:3], "142285")

        def partitions(indices, size):
            if not indices:
                yield ()
                return
            for others in combinations(indices[1:], size-1):
                part = (indices[0],) + others
                for rest in partitions(tuple(i for i in indices if i not in part), size):
                    yield (part,) + rest

        for height in (2,3):
            grids = list(product(partitions(tuple(range(6)),height),
                                 partitions(tuple(range(6)),6//height)))
            self.assertEqual(len(grids),150)
            for board, expected in ((square,9),(interior,7)):
                self.assertEqual(sum(all(len({board[i][j] for i,j in product(r,c)}) == 6
                                         for r,c in product(rows,cols))
                                     for rows,cols in grids),expected)

        # Count simultaneous orbits directly, then independently by their invariants.
        offsets = {sum(((r[i]^c[j]) << (3*i+j)) for i,j in product(range(3),repeat=2))
                   for r,c in product(product(range(2),repeat=3),repeat=2)}
        self.assertEqual(len(offsets),32)
        representatives = {x:min(x^d for d in offsets) for x in range(512)}
        self.assertEqual(len(set(representatives.values())),16)
        self.assertEqual(len({(representatives[x],x^y)
                              for x,y in product(range(512),repeat=2)}),8192)
        self.assertEqual(representatives[0],representatives[7])
        self.assertNotIn((0,7), {(d,d) for d in offsets})

        for b in range(2, 33):
            for m in range(1, b):
                r = b-m
                nxt = continuum.digit_continuation(b, m)
                # Take two successive digits directly from the defining fractions.
                for n, offset in ((m, 0), (r, 1)):
                    for i in range(offset, n+offset):
                        first = (b*i-offset)//n
                        self.assertEqual(nxt[first], (b*b*i-offset)//n % b)
                image = list(range(b))
                for t in range(1, 7):
                    image = [nxt[i] for i in image]
                    self.assertEqual(sum(i == v for i,v in enumerate(image)),
                                     gcd(b**t-1,m)+gcd(b**t-1,r))
                    self.assertEqual(len(set(image)), m//gcd(b**t,m)+r//gcd(b**t,r))

    def test_independent_tiers(self):
        from itertools import product
        from math import gcd

        recover = continuum.independent_tiers
        full = tuple(enumerate((4, 2, 1, 1, 2, 4), 1))
        def ratios(reports):
            return {a*pow(s, -1, 7) % 7 for a,s in recover(10, 7, reports)}
        self.assertEqual(ratios(full), {4}, "all six widths observed nonzero")
        self.assertEqual(ratios(full[:1] + full[2:]), {3,4})
        self.assertFalse(recover(10, 7, full + ((2,0),)))
        self.assertEqual(len(recover(10, 7, [])), 42)
        with self.assertRaises(ValueError):
            recover(10, 5, [(1,0)])

        # Directly sum the rotated occurrences, without the quadratic formula.
        for b, m in [(10,7), (2,7), (10,9), (3,8), (2,11)]:
            choices = {}
            for a,s in product(range(m), range(1,m)):
                if gcd(s,m) != 1:
                    continue
                choices[a,s] = {k:{sum(((a+h*s)*b**t) % m for h in range(k)) % m
                                   for t in range(m)} for k in range(1,m+1)}
            for k,v in product(range(1,m+1),range(m)):
                self.assertEqual(recover(b,m,[(k,v)]),
                                 {x for x,rows in choices.items() if v in rows[k]})
            if m == 9:
                for a in (2,5,8):
                    self.assertEqual({k for k in range(1,m) if 0 in choices[a,1][k]}, {3,6})
            if (b,m) != (10,7):
                continue
            table = {}
            for (a,s),rows in choices.items():
                zeros = tuple(k for k in range(1,7) if 0 in rows[k])
                table.setdefault(zeros,set()).add(a*pow(s,-1,7)%7)
                for mask in range(64):
                    reports = tuple((k,max(rows[k])) for k in range(1,7) if mask & (1<<(k-1)))
                    self.assertEqual(recover(b,m,reports),
                                     {x for x,r in choices.items() if all(v in r[k] for k,v in reports)})
            self.assertEqual(len(table),7)
            keys = [(i,) for i in range(1,7)] + [()]
            self.assertTrue(all(len(table[k]) == 1 for k in keys))
            line = "| Start divided by stride modulo seven | " + " | ".join(
                str(next(iter(table[k]))) for k in keys) + " |"
            page = (Path(__file__).resolve().parents[1] /
                    "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text(encoding="utf-8")
            self.assertIn(line, page.splitlines())

    def test_shared_numeral_phase(self):
        from itertools import combinations
        labels = (9,2,7,4,3,5,1,8)
        nxt = continuum.digit_continuation(10,7)
        rows = {}
        atlas = (Path(__file__).resolve().parents[1] /
                 "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text(encoding="utf-8")
        for loads, ways in decimal_check.compatible_populations(1):
            name = "".join(map(str, loads))
            positions = [i for i, count in enumerate(loads) for _ in range(count)]
            records = []
            for phase in range(6):
                obs = {t: sum(1 if (i+t)%10 in (3,6,9) else -1 for i in positions) for t in labels}
                if phase:
                    rows[name,phase] = obs
                    records.append(f"{obs[9]},{obs[5]}".replace("-", "−"))
                else:
                    self.assertEqual(tuple(obs.values()), (-4,-2,-4,-2,-6,-2,-2,-2))
                positions = [nxt[i] for i in positions]
            self.assertTrue("| " + " | ".join([name]+records) + " |" in atlas,
                            "phase reports differ from the numeral atlas")
        self.assertEqual(len(rows), 20)
        sufficient = []
        for k in range(9):
            for chosen in combinations(sorted(labels), k):
                records = {}
                for (name, phase), obs in rows.items():
                    records.setdefault(tuple(obs[t] for t in chosen), set()).add(name)
                if all(len(v)==1 for v in records.values()):
                    sufficient.append(chosen)
        self.assertEqual([x for x in sufficient if not any(set(y)<set(x) for y in sufficient)],
                         [(5,9),(1,4,5),(2,4,5),(4,5,8),(5,7,8)])
        joint = {n for (n,_), x in rows.items() if (x[9], x[5]) == (-4,-2)}
        separate = ({n for (n,_), x in rows.items() if x[9] == -4} &
                    {n for (n,_), x in rows.items() if x[5] == -2})
        self.assertEqual(joint, {"0111110111"})
        self.assertEqual(len(separate), 4)

    def test_joint_vacancies(self):
        from itertools import combinations_with_replacement
        from collections import defaultdict
        rows = ((0,1,1,1,1,1,0,1,1,1), (2,3,3,0,1,1,0,0,0,0),
                (1,2,2,0,2,2,1,0,0,0), (0,1,1,0,3,3,2,0,0,0))
        for k in range(1,10):
            expected = defaultdict(Counter)
            for indices in combinations_with_replacement(range(4),k):
                loads = tuple(map(sum,zip(*(rows[i] for i in indices))))
                expected[loads][tuple(indices.count(i) for i in range(4))] += 1
            for loads, ways in decimal_check.compatible_populations(k):
                self.assertIn(loads, expected)
                self.assertEqual(Counter(ways),expected.pop(loads),
                                 f"wrong contributors k={k} at {loads[0]},{loads[6]}")
            self.assertFalse(expected)
        with self.assertRaises(ValueError):
            list(decimal_check.compatible_populations(False))

    def test_carry_context(self):
        from itertools import combinations_with_replacement
        rows = ((0,1,1,1,1,1,0,1,1,1), (2,3,3,0,1,1,0,0,0,0),
                (1,2,2,0,2,2,1,0,0,0), (0,1,1,0,3,3,2,0,0,0))
        for k in range(1,10):
            for indices in combinations_with_replacement(range(4),k):
                columns = tuple(zip(*(rows[i] for i in indices)))
                loads = tuple(map(sum,columns))
                carry = sum(sum(n%2 for n in col)//2 for col in columns)
                answer = decimal_check.recover_contributors(loads,carry)
                self.assertEqual(answer,tuple(indices.count(i) for i in range(4)),
                                 f"carry inversion k={k} inputs={indices}")
                with self.assertRaises(ValueError):
                    decimal_check.recover_contributors(loads,carry+1)
        with self.assertRaises(ValueError):
            decimal_check.recover_contributors((0,)*10,0)
        for base in range(2,13):
            def total(i,j):
                return sum((x%base+y%base)//base for x,y in zip(rows[i],rows[j]))
            self.assertEqual(total(2,2)-total(1,3),{2:-2,3:4}.get(base,0))

    def test_string_contacts(self):
        from math import comb
        for s in range(2,30):
            kernel = string.build_k_matrix(s)
            carry = string.build_c_matrix(s)
            for r in range(1,s):
                row = list(kernel[r])+[0]
                slopes = [b-a for a,b in zip(row,row[1:])]
                self.assertEqual(slopes,carry[r][::-1])
                self.assertEqual(sum(slopes),0)
                self.assertEqual([a-b for a,b in zip(slopes,slopes[1:])],
                                 [s*int(j==r) for j in range(1,s)])

        # In units of one span, the odd extension is linear between marks.
        # These values therefore check every instant through a full transit.
        def trace(s, sites, p):
            rows = string.build_k_matrix(s)
            shape = [sum(rows[r][j] for r in sites) for j in range(s)]
            wave = shape + [0] + [-v for v in shape[:0:-1]]
            return tuple(wave[(p+t)%(2*s)] + wave[(p-t)%(2*s)]
                         for t in range(s+1))

        probes = (F(1,2), F(1,3))
        # Form reactions independently from the held loads and carry matrix.
        for s in range(2,30):
            matrix = string.build_c_matrix(s)
            for loads in (tuple(int(r in (1,5,9)) for r in range(1,s)),
                          tuple(int(r in (3,7,11)) for r in range(1,s)),
                          tuple((-1)**r * F(r,3) for r in range(1,s))):
                levels = tuple(sum(loads[r-1]*F(matrix[r][j],s) for r in range(1,s))
                               for j in reversed(range(s)))
                self.assertEqual(sum(levels),0)
                for bias in (0,F(-7,5)):
                    measured = tuple(v+bias for v in levels)
                    self.assertEqual(string.support_loads(measured),loads,
                                     "force at each original mark")
        self.assertEqual(string.support_loads((0,)),())
        with self.assertRaises(ValueError):
            string.support_loads(())
        with self.assertRaises(TypeError):
            string.support_loads((1,None,2))
        for scale in (1,F(7,3),F(2,11)):
            levels = (9,6)
            durations = (scale,2*scale)
            bias, marks = string.support_record(levels,durations)
            self.assertEqual(bias,7,"duration weighted calibration")
            self.assertEqual(marks,((F(1,3),3),))
            self.assertEqual(string.support_record((9,6,6),(scale,)*3),
                             (7,((F(1,3),3),(F(2,3),0))))
        for durations in ((1,), (1,0), (-1,2)):
            with self.assertRaises(ValueError):
                string.support_record((9,6),durations)
        with self.assertRaises(TypeError):
            string.support_record((9,6),(1.0,2))

        self.assertEqual(string.common_node_order(probes),6,
                         "joint null at sixth mode")
        for d in range(1,25):
            s = 2*d
            left, right = range(1,s,4), range(3,s,4)
            for p in range(s+1):
                silent = trace(s,left,p) == trace(s,right,p)
                order = string.common_node_order((F(p,s),))
                self.assertEqual(silent,d%order==0,(d,p))
        # Both traces agree at every even mark for d=6. One mark away
        # from the midpoint the motions separate.
        for p in range(13):
            self.assertEqual(trace(12,(1,5,9),p)==trace(12,(3,7,11),p),p%2==0)
        # Refine every span fourfold. In the integer normalization the
        # traveling-wave sum is twice the displacement times 48.
        for p in range(49):
            delta = [x-y for x,y in zip(trace(48,(4,20,36),p),
                                        trace(48,(12,28,44),p))]
            self.assertEqual(max(map(abs,delta)),48*min(p%8,8-p%8))
            if p%8 == 4:
                self.assertEqual(delta[4],0)
                self.assertEqual(abs(delta[3]-delta[5]),96)
        for bad in ((),(F(-1,3),),(2,)):
            with self.assertRaises(ValueError):
                string.common_node_order(bad)
        with self.assertRaises(TypeError):
            string.common_node_order((0.5,))

        def check(sites,k):
            # Generate modes from the sine recurrence, independently of
            # the moment conversion in the inverse.
            modes = [F(0)]*(2*k)
            poly = [F(1)]
            for z,weight in sites:
                prev,cur = 0,weight
                for n in range(len(modes)):
                    modes[n] += cur
                    prev,cur = cur,2*z*cur-prev
                poly = [a-z*b for a,b in zip([0]+poly,poly+[0])]
            self.assertEqual(string.contact_polynomial(modes),tuple(poly),
                             "locations from signed amplitudes")
            return modes
        check([(F(1,2),1),(F(-1,2),-1)],2)
        check([(F(0),1)],4)
        check([],2)
        for k in range(1,13):
            grid = [(F(2*j-2*k+1,2*k),comb(2*k-1,j)) for j in range(2*k)]
            left,right = (check(grid[i::2],k) for i in (0,1))
            self.assertEqual(left[:-1],right[:-1])
            self.assertNotEqual(left[-1],right[-1])
            self.assertEqual([a*a for a in left],[b*b for b in right])
        for missing in ((),(1,),(1,0,0),(0,1)):
            with self.assertRaises(ValueError):
                string.contact_polynomial(missing)
        with self.assertRaises(TypeError):
            string.contact_polynomial([1,0.0])

    def test_release(self):
        # A right-going pulse h(x-t) reflects as -h(2-x-t). Its slope
        # doubles on arrival at the left support with argument 1-s.
        first = [(1,(7,))]
        second = [(1,(7,0,-6,16,-10))]
        unit = dict(transit=1,impedance=1)
        bias, spans = string.fixed_return(first,second,**unit)
        self.assertEqual(bias,7)
        expected = ((1,(0,0,1,-3,3,-1),(0,-2,9,-12,5)),)
        self.assertEqual(spans,expected,"velocity inside silent transit")
        self.assertEqual(string.fixed_return(first,first,**unit),
                         (7,((1,(0,),(0,)),)))
        # A nonzero first mean need not be a calibration offset.
        self.assertEqual(string.fixed_return([(1,(5,))],[(1,(1,))],**unit),
                         (3,((1,(0,),(2,)),)))
        # Arbitrary cuts on opposite legs. Compare the actual fields to
        # the independently differentiated traveling pulse between cuts.
        for tau,z in ((1,1),(F(7,3),F(5,2))):
            pulse = tuple(F(z)*i/tau for i in (0,0,-6,16,-10))
            b, pieces = string.fixed_return([(F(1,4),(0,)),(1,(0,))],
                [(F(1,3),pulse),(1,pulse)],transit=tau,impedance=z)
            self.assertEqual(b,0)
            self.assertEqual([p[0] for p in pieces],[F(1,4),F(2,3),1])
            for j in range(1,37):
                x = F(j,37)
                _,f,g = next(piece for piece in pieces if piece[0]>=x)
                self.assertEqual(sum(v*x**i for i,v in enumerate(f)),x**2*(1-x)**3)
                self.assertEqual(sum(v*x**i for i,v in enumerate(g)),
                                 x*(1-x)**2*(5*x-2)/tau)
        # A discontinuous force must also move its knots on reversal.
        _, pieces = string.fixed_return([(1,(0,))],[(F(1,3),(2,)),(1,(-1,))],**unit)
        self.assertEqual(pieces,((F(2,3),(0,F(-1,2)),(F(1,2),)),(1,(-1,1),(-1,))))
        for bad in ([],[(F(1,3),(1,))],[(1,())],[(1,(3,)),(1,(3,))]):
            with self.assertRaises(ValueError):
                string.fixed_return(first,bad,**unit)
        with self.assertRaises(TypeError):
            string.fixed_return(first,[(1,(0.5,))],**unit)

    def test_stationary_clock(self):
        # A clock can stop instantaneously without identifying distinct ticks.
        for rate, duration, mean in (((1,-4,4),F(1,3),F(1,2)),
                                     ((0,1,-1),F(1,6),F(1,2)),
                                     ((1,-4,6,-4,1),F(1,5),F(1,6)),
                                     ((1,-6,13,-12,4),F(2,15),F(1,8))):
            # The last profile is (1-r)^2(1-2r)^2.
            result=string.elapsed_record([(1,(0,1),rate)],regular=False)
            self.assertEqual(result[:2],(duration,mean))
        for rate in ((0,),(-1,),(2,-12,12),(-1,6,-12,8),(0,-1,1)):
            with self.assertRaises(ValueError):
                string.elapsed_record([(1,(0,1),rate)],regular=False)
        pieces=[(F(1,2),(0,1),(1,-4,4)),(1,(0,1),(1,-4,4))]
        self.assertEqual(string.elapsed_record(pieces,regular=False)[2][-1],
                         string.elapsed_record([(1,(0,1),(1,-4,4))],regular=False)[2][-1])

    def test_yielding(self):
        # Same overall duration and same signal at every tick. Running
        # faster in the first half changes the actual time integral.
        self.assertEqual(string.elapsed_record([(1,(0,1),(1,))])[:2],(1,F(1,2)))
        warped = string.elapsed_record([(1,(0,1),(F(1,2),1))])
        self.assertEqual(warped,(1,F(7,12),((1,(0,F(1,2),F(1,2)),
                                             (0,0,F(1,4),F(1,3))),)),
                         "elapsed time inside a span")
        cut = [(stop,(0,1),(F(1,2),1)) for stop in (F(1,4),F(2,3),1)]
        self.assertEqual(string.elapsed_record(cut)[2][-1],warped[2][-1])
        # Positive at the ends with positive integral, yet reversed or
        # stationary internally. A negative coefficient alone proves neither.
        for rate in ((-1,),(2,-12,12),(1,-4,4),(5,-24,24),(1,-4,6,-4,1)):
            with self.assertRaises(ValueError):
                string.elapsed_record([(1,(0,1),rate)])
        self.assertEqual(string.elapsed_record([(1,(3,),(2,-4,4))])[1],3)
        # tau=2, V=1-2p, y=2p-2p^2, acceleration -1.
        left = string.yielding_support([(1,(1,-2))],2,1,1,1)
        self.assertEqual(left,((1,(1,-2),(0,0,-2)),),"force within support motion")
        split = string.yielding_support([(F(1,3),(1,-2)),(1,(1,-2))],2,1,1,1)
        self.assertEqual([r[2] for r in split], [left[0][2]]*2)
        right = [(1,(0,),(0,))]
        state = string.launch_fields(left,right,transit=2,impedance=2,heights=(0,F(-1,3)))
        self.assertEqual(state,((1,(0,1,-1,F(-1,3)),(F(1,2),-1,F(-1,2))),))
        with self.assertRaises(ValueError):
            string.launch_fields(left,right,transit=2,impedance=2,heights=(0,0))
        with self.assertRaises(ValueError):
            string.yielding_support([(F(1,2),(1,)),(1,(0,))],1,1,0,0)
        # The same end motion and force integral can conceal different
        # velocities. A matched damper absorbs both waves completely.
        pulse = (0,0,-6,16,-10)
        speed, outgoing = string.junction([pulse],[3],3)
        self.assertEqual(outgoing,((0,),))
        self.assertEqual(speed,(0,0,-3,8,-5),"absorbed pulse at the contact")
        self.assertEqual(string.junction([(0,)],[3],3),((0,),outgoing))
        for n in range(1,13):
            zs = tuple(range(1,n+1))
            inc = [(j,-1,j*j) for j in zs]
            for d in (0,3):
                v,out = string.junction(inc,zs,d)
                for x in (F(0),F(1,3),F(1)):
                    def at(poly):
                        return sum(a*x**i for i,a in enumerate(poly))
                    self.assertEqual(sum(z*(at(w)-at(v)) for z,w in zip(zs,inc)),d*at(v))
                    self.assertEqual(sum(z*(at(a)**2-at(b)**2) for z,a,b in zip(zs,inc,out)),
                                     4*d*at(v)**2)
                    for a,b in zip(inc,out):
                        self.assertEqual(at(a)+at(b),2*at(v))

    def test_changing_damping(self):
        pulse = (0,0,6,-16,10)
        up,down = (F(1,2),-1),(F(-1,2),1)
        def integral(p):
            return sum(F(a,i+1) for i,a in enumerate(p))
        def square(p):
            return sum(F(a*b,i+j+1) for i,a in enumerate(p) for j,b in enumerate(p))
        for k,sign in ((up,1),(down,-1)):
            ((end,v,r,b),) = string.damper_contact([(1,pulse,k)],1)
            self.assertEqual(integral(v),F(sign,60),"signed shift despite equal power")
            self.assertEqual(integral(r),-F(sign,60))
            self.assertEqual(square(b)/square(pulse),F(7,88))
            self.assertEqual(b,tuple(sign*j for j in (0,0,3,-14,21,-10)))
            # Check the same release from a first trace and a moving end.
            state = string.launch_fields([(1,(0,),(0,))],[(end,v,r)],
                transit=1,impedance=1,heights=(0,0))
            self.assertEqual(state,((1,(0,0,1,-3,3,-1),(0,-2,9,-12,5)),))
            self.assertEqual(string.incident_from_echo([(end,b,k)]),((1,pulse),),
                             "isolated match still recovers pulse")
        half = F(1,2)
        # On 0..1/2 the derivative of s²(1/2−s)² is invisible even
        # with known heights, a continuous wave and a quiet second half.
        hidden = (0,half,-3,4)
        first,second = string.damper_contact([(half,hidden,(0,)),(1,(0,),up)],2)
        self.assertEqual(first[-1],(0,))
        self.assertEqual(string.incident_from_echo([(half,first[-1],(0,)),
                                                   (1,second[-1],up)]),
                         ((half,None),(1,(0,))))
        other = string.launch_fields([(1,(0,),(0,))],[first[:3],second[:3]],
            transit=1,impedance=2,heights=(0,0))
        self.assertEqual(other[0],(half,(0,),(0,)))
        self.assertNotEqual(other[1][2],(0,))
        for k in ((0,),(1,1)):
            with self.assertRaises(ValueError):
                string.incident_from_echo([(1,(1,),k)])
        with self.assertRaises(ValueError):
            string.damper_contact([(1,pulse,(0,4,-4))],1)

    def test_deck_incidence(self):
        import presentation_deck_hamming_instrument as deck
        from itertools import combinations
        for expanded, total in ((False,1000),(True,4035)):
            columns = deck.deck_observations(expanded=expanded)
            # Compare every address in each class by direct projection.
            # Empty evidence leaves the whole population together.
            blocks = deck.shared_blocks(columns)
            full = set()
            for n in range(len(columns)+1):
                for choice in combinations(columns,n):
                    selected = frozenset(choice)
                    rows = {}
                    for i in range(72):
                        record = tuple(columns[k][i] for k in choice)
                        rows.setdefault(record,set()).add(i)
                    shared = {frozenset(g) for g in rows.values() if len(g)>1}
                    self.assertEqual(blocks.get(selected,set()),shared,
                                     f"wrong addresses under {choice}")
                    if not shared:
                        full.add(selected)
            tied = [(i,j) for i,j in combinations(range(72),2)
                    if columns["NOT"][i] == columns["NOT"][j]]
            self.assertEqual(tied,[(54,69)],"misplaced NOT tie")
            self.assertEqual(len(full),total)
            self.assertEqual(len(blocks), 2**len(columns) - total)
            self.assertTrue(full.isdisjoint(blocks))
            self.assertEqual(sum(not any(s < t for t in blocks) for s in blocks),
                             18 if expanded else 8)
            self.assertEqual(max(map(len,blocks)),3)
            self.assertEqual([max(len(g) for s in blocks if len(s)==n for g in blocks[s])
                              for n in range(4)], [72,20,8,4])
            self.assertIn({64,67,69,70},blocks[frozenset(("WHO","HOW","WHICH"))])
            self.assertEqual(blocks[frozenset(("NOT","WAY","WHICH"))],{frozenset((54,69))})
            self.assertEqual(deck.shared_blocks(dict(reversed(columns.items()))),blocks)
            keys = {s for s in full if all(s-{k} not in full for k in s)}
            self.assertEqual(deck.minimal_selections(columns),keys)
            moved = dict(columns, NOT=tuple(54 if i==68 else i for i in range(72)))
            extra = {frozenset(("NOT",k)) for k in ("WAY","WHICH")}
            self.assertEqual(deck.minimal_selections(moved),keys | extra)
            self.assertFalse(extra & keys)
        self.assertEqual(deck.minimal_selections({"same": (0,0,0)}),set())
        self.assertEqual(deck.minimal_selections({"one": (0,)}),{frozenset()})

    def test_diamond_relation(self):
        from itertools import permutations, product, combinations
        from subprocess import run
        import nonabelian_gauge_holonomy_and_cographic_faults as graph
        optimized = run([sys.executable, "-B", "-O", graph.__file__, "--json"],
                        capture_output=True, text=True)
        self.assertNotEqual(optimized.returncode, 0)
        self.assertIn("Verification requires Python assertions", optimized.stderr)
        self.assertEqual(optimized.stdout, "")
        read = graph.diamond_transport
        self.assertEqual(read((8,7,7,3,4), int.__add__, int.__neg__),
                         (4, (-1,4,4)), "rise with moving heights")
        for invalid in ((None,7,7,3,4), (8,7,7,3,0)):
            with self.assertRaises(ValueError):
                read(invalid, int.__add__, int.__neg__)
        self.assertEqual(read((3,7,None,3,4), int.__add__, int.__neg__,
                              allow_erasures=True), (4, (None,4,4)))
        # Compute the possible rises from whole height assignments. An erased
        # reading puts no restriction on the height and consumes no fault.
        residues = range(3)
        scenes = []
        for x, y, z in product(residues, repeat=3):
            row = (x, (z-x)%3, y, (z-y)%3, (y-x)%3)
            scenes.append((row, (y-x)%3))
        for report in product((None,0,1,2), repeat=5):
            answers = {rise for row, rise in scenes if sum(
                observed is not None and observed != expected
                for observed, expected in zip(report, row)) <= 1}
            with self.subTest(report=report):
                def inspect():
                    return read(report, lambda x,y: (x+y)%3, lambda x: -x%3,
                                allow_erasures=True)
                if len(answers) == 1:
                    self.assertIn(inspect()[0], answers)
                else:
                    reason = "do not certify" if answers else "exclude"
                    with self.assertRaisesRegex(ValueError, reason):
                        inspect()
        # Columns encode g_v * inverse(g_u). Enumerate every anchored
        # assignment of three-symbol permutations and every single fault.
        perms = list(permutations(range(3)))
        def mul(a,b):
            return tuple(a[i] for i in b)
        def inv(a):
            return tuple(a.index(i) for i in range(3))
        edges = [(0,1),(1,3),(0,2),(2,3),(1,2)]
        targets = list(combinations(range(4), 2))
        seen = {}
        count = 0
        for tail in product(perms, repeat=3):
            poses = (perms[0],) + tail
            def transport(u,v):
                # Solve T(g_u(i)) = g_v(i) directly on the three symbols.
                return tuple(dict(zip(poses[u], poses[v]))[i] for i in range(3))
            row = tuple(transport(*e) for e in edges)
            answers = tuple(transport(*e) for e in targets)
            reports = [row] + [row[:i]+(p,)+row[i+1:] for i in range(5)
                               for p in perms if p != row[i]]
            for report in reports:
                seen.setdefault(report, set()).add(answers)
                self.assertEqual(read(report, mul, inv)[0], transport(1,2))
                count += 1
        self.assertEqual((count,len(seen)), (5616,3456))
        self.assertEqual([e for j,e in enumerate(targets)
                          if all(len({a[j] for a in group}) == 1 for group in seen.values())],
                         [(1,2)])

    def test_erased_relations(self):
        import presentation_deck_hamming_instrument as deck
        from itertools import combinations
        recover = deck.surviving_parities
        self.assertEqual(recover((None,1,0,0,0,1,0)),
                         {frozenset(pair):1 for pair in ((2,3),(4,5),(6,7))},
                         "corrected relation at erased label 1")
        for bad in ((), (0,0), (None,2,1), (True,0,0)):
            with self.assertRaises(ValueError):
                recover(bad)
        # Independent criterion: join clean words whose visible records
        # share a possible receipt. The components must be exactly the
        # classes of recovered relations, even under dependent erasures.
        words = deck.codewords()
        for erased in range(128):
            answers = {}
            edges = {x:{x} for x in words}
            for x in words:
                record = tuple(None if erased >> j & 1 else x >> j & 1 for j in range(7))
                relations = recover(record)
                answers[x] = relations
                for group, value in relations.items():
                    self.assertEqual(value, sum(record[j-1] for j in group) % 2)
                for j,bit in enumerate(record):
                    if bit is not None:
                        self.assertEqual(recover(record[:j]+(1-bit,)+record[j+1:]), relations)
            for x,y in combinations(words,2):
                if bin((x ^ y) & ~erased).count("1") <= 2:
                    edges[x].add(y)
                    edges[y].add(x)
            for x in words:
                reached = {x}
                todo = [x]
                while todo:
                    new = edges[todo.pop()] - reached
                    todo.extend(new)
                    reached.update(new)
                self.assertEqual(reached, {y for y in words if answers[x] == answers[y]})

    def test_hidden_totals(self):
        from itertools import combinations, product
        import presentation_deck_hamming_instrument as deck
        resolve = deck.hidden_totals
        self.assertTrue(resolve(10, [(0,1),(1,0)]) == {0}, "measured zero at adjacent shift")
        self.assertEqual(resolve(10, [(0,1),(1,2)]), {8})
        self.assertEqual(resolve(10, [(0,1),(5,4)]), {0,8})
        self.assertEqual(resolve(10, [(0,1),(0,0)]), set())
        for m in range(2,20):
            counts, hist = [], []
            self.assertEqual(resolve(m, []), set(range(m)))
            for h in range(m):
                points = [(x,y) for x,y in product(range(m),repeat=2) if (x+y)%m==h]
                hist.append(Counter((u-x,v-y) for (x,y),(u,v) in product(points,repeat=2)))
                counts.append(hist[-1][m//2,m-m//2])
            for h in range(m):
                rivals = {x for x in range(m) if hist[x] == hist[h]}
                self.assertEqual(resolve(m, [(0,counts[h])]), rivals)
                for shift in range(m):
                    reports = [(0,counts[h]),(shift,counts[(h-shift)%m])]
                    self.assertEqual(resolve(m,reports), rivals if (2*shift)%m==0 else {h})
            if m==10:
                self.assertEqual(counts,[1,2,3,4,5,4,3,2,1,0])
                page = (Path(__file__).resolve().parents[1] /
                        "PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md").read_text()
                self.assertIn("| Comparisons with displacement $(5,5)$ | " +
                              " | ".join(map(str,counts)) + " |", page.splitlines())

        # Derive the forbidden assignments using only membership of full tuples.
        for m in (2,3,4):
            alphabet = range(m)
            sets = [[],[]]
            for row in product(alphabet,repeat=5):
                a,b,c,d,e = row
                for p in (0,1):
                    if (a+d+e)%m == (b+c+d+e)%m == p:
                        sets[p].append(row)
            bad, separating = [set(),set()],set()
            for k in range(6):
                for places in combinations(range(5),k):
                    counts = [Counter(tuple(row[i] for i in places) for row in rows) for rows in sets]
                    if counts[0]!=counts[1]:
                        separating.add("".join("ABCDE"[i] for i in places))
                    for p in (0,1):
                        for v in product(alphabet,repeat=k):
                            if v in counts[p]:
                                continue
                            partial = frozenset(zip(places,v))
                            if not any(earlier <= partial for earlier in bad[p]):
                                bad[p].add(partial)
            self.assertEqual(separating, {"ADE","ABDE","ACDE","BCDE","ABCDE"})
            for p in (0,1):
                self.assertEqual(Counter("".join("ABCDE"[i] for i,_ in sorted(x)) for x in bad[p]),
                                 {"ABC":m*m*(m-1),"ADE":m*m*(m-1),"BCDE":m**3*(m-1)})
                self.assertEqual(len(bad[p]-bad[1-p]),m*m*(m+1))

    def test_digit_lengths(self):
        from itertools import product
        import presentation_deck_hamming_instrument as deck

        resolve = deck.hidden_totals
        self.assertTrue(resolve(10, [(0,2)], places=3) == {0,7},
                        "decimal triple has rival seven")
        self.assertEqual(resolve(10, [(0,2),(1,1)], places=3), {0})
        self.assertEqual(resolve(2, [(0,1)], places=11), {0,1})
        with self.assertRaises(ValueError):
            resolve(10, [(0,0)], places=3)
        for m,n in [(2,3),(2,6),(3,3),(3,5),(4,4),(5,3),(6,3),(10,3)]:
            words = [[] for _ in range(m)]
            for word in product(range(m), repeat=n):
                words[sum(word)%m].append(word)
            hist = [Counter(tuple(y-x for x,y in zip(u,v))
                            for u,v in product(family, repeat=2)) for family in words]
            step = deck.distinguishing_displacement(m,n)
            for h, row in enumerate(hist):
                rivals = {i for i, other in enumerate(hist) if row == other}
                self.assertEqual(rivals, {h,(-n-h)%m})
                self.assertEqual(resolve(m, [(0,row[step])], places=n), rivals)
                for t in range(m):
                    evidence = [(0,row[step]),(t,hist[(h-t)%m][step])]
                    self.assertEqual(resolve(m,evidence,places=n),
                                     {h} if 2*t%m else rivals)

    def test_common_windows(self):
        from itertools import product
        solve = continuum.cut_components
        windows = {"AB":("AB",(2,1,0)), "BC":("BC",(2,1,0)), "CA":("CA",(8,9,0))}
        self.assertIsNone(solve(10,"ABC",windows), "incompatible return counted as a solution")
        for omit in windows:
            self.assertEqual(len(solve(10,"ABC",{k:v for k,v in windows.items() if k!=omit})),1)
        windows["CA"] = ("CA",(6,8,0))
        self.assertEqual(len(solve(10,"ABC",windows)),1)
        self.assertEqual(len(solve(10,"ABCD",windows)),2)
        self.assertEqual(len(solve(10,"ABCD",{"AB":windows["AB"]})),3)
        self.assertIsNone(solve(10,"A",{"repeat":("AA",(2,1,0))}))
        self.assertEqual(continuum.cut_deviations(10,(0,1,0)),(8,1))
        for b in range(2,6):
            for ds in product(range(b),repeat=3):
                allowed = {(x,y,z) for x,y,z in product(range(b),repeat=3)
                           if ((y-x)%b,(z-y)%b,(x-z)%b)==ds}
                cases = {xy:(xy,(2*v%b,v,0)) for xy,v in zip(("AB","BC","CA"),ds)}
                for order in ("ABC","CAB"):
                    result = solve(b,order,cases)
                    if not allowed:
                        self.assertIsNone(result)
                        continue
                    (component,) = result
                    self.assertEqual({tuple((component["place",i]+k)%b for i in "ABC")
                                      for k in range(b)},allowed)

    def test_constant_backgrounds(self):
        # Independent finite arithmetic: compute the low digits as one integer.
        # Two spare places expose the eventual digit even for an endless carry.
        def observed(b, c, q):
            n = 2
            while b**(n-2) <= q:
                n += 1
            value = c*((b**n-1)//(b-1)) + q
            digits = tuple(value//b**i % b for i in range(n))
            return continuum.digit_cuts(b, digits[:-1], digits[-1])

        self.assertEqual(continuum.tail_addend(10), 12345679)
        decimal = [observed(10,c,12345679)[:2] for c in range(10)]
        self.assertEqual(decimal, [(1,4),(3,5),(6,7),(0,0),(5,4),
                                   (1,9),(8,5),(6,2),(5,0),(0,4)])
        for b in range(2, 37):
            q = continuum.tail_addend(b)
            self.assertEqual(q*(b-1), (b**(b-1)-1)//(b-1))
            for c in range(b):
                if b > 2:
                    block = c*((b**(b-1)-1)//(b-1)) + q
                    digits = [block//b**i%b for i in range(b-2,-1,-1)]
                    expected = list(range(b-2))+[b-1]
                    rotated = expected[c:]+expected[:c]
                    self.assertEqual(digits,rotated if c < b-1 else list(range(b-1)))
                here, following = observed(b,c,q)[:2]
                for offset in range(b):
                    result = continuum.tail_from_cuts(b,(here+offset)%b,(following+offset)%b)
                    self.assertEqual(result,c,"wrong constant background at the two cuts")
            if b <= 6:
                for smaller in range(q):
                    self.assertLess(len({observed(b,c,smaller) for c in range(b)}), b)
        self.assertEqual(observed(10,0,12345678), observed(10,1,12345678))
        with self.assertRaises(ValueError):
            continuum.tail_from_cuts(10,0,None)

    def test_early_addition(self):
        from itertools import product
        probe = continuum.tail_addend
        recover = continuum.tail_candidates
        self.assertEqual(probe(10,1),123456789,"wrong one-place addition")
        self.assertEqual(probe(10,2),1234567889)
        # Independent arithmetic in a long enough residue, then direct weighted sums.
        def record(b, w, c, q):
            n = len(w) + b + 2
            value = c*((b**n-1)//(b-1)) + q
            value += sum((((c+x)%b)-c)*b**i for i,x in enumerate(w))
            digits = [value//b**i%b for i in range(n)]
            return tuple(sum((i+1)*(d-digits[-1]) for i,d in enumerate(digits[j:]))%b
                         for j in range(n))
        for b in (2,3,4,5,7,10,12):
            for r in range(3):
                q = probe(b,r)
                for w in product(range(b),repeat=r):
                    before = record(b,w,0,0)
                    for c in range(b):
                        self.assertEqual(recover(b,r,q,before,record(b,w,c,q)),(c,))
        tied = (4,5,6,5,0,0,4,1,0)
        self.assertEqual(recover(10,1,12345679,(1,0),tied),(0,1))
        self.assertEqual(recover(10,0,12345679,(1,0),tied),())
        for b,r in ((3,1),(4,1),(5,1),(3,2),(4,2)):
            for q in range(probe(b,r)):
                self.assertTrue(any(record(b,w,c,q)==record(b,w,c+1,q)
                                    for w in product(range(b),repeat=r) for c in range(b-2)))

    def test_upper_access(self):
        from itertools import product
        for b in range(3,33):
            actual = {}
            n = b+3
            for c,p in product(range(b),range(2)):
                value = c*((b**n-1)//(b-1))+(b**(b-1)-1)//(b-1)**2-p
                tail = value//b**(n-1)%b
                w = [(value//b**i-tail)%b for i in range(n)]
                actual.setdefault(((-sum(w))%b,(-sum(w[1:]))%b),[]).append((c,p))
            self.assertEqual(continuum.upper_patterns(b),actual,"upper incidence including repeats")
            for index,minimum in enumerate((2,3)):
                encoder = "second" if index else "first"
                keys = ("first","second")
                maximum = max(Counter(k[index] for k in actual).values())
                self.assertEqual(maximum,minimum)
                marks = set()
                for k,values in actual.items():
                    bit = continuum.upper_mark(b,k[1-index],retained=encoder)
                    marks.add(bit)
                    self.assertEqual(continuum.upper_patterns(b,mark=bit,**{keys[index]:k[index]}),
                                     {k:values},"independent upper mark lost a pattern")
                self.assertEqual(len(marks),minimum)
            self.assertEqual(len({frozenset(x for x,y in actual if y==v) for v in range(b)}),b)
            if b%2==0:
                restricted = continuum.upper_patterns(b,maximal_borrow=False)
                for i in (0,1):
                    self.assertEqual(len({(a[i],a[1-i]%2) for a in restricted}),len(restricted))
                    self.assertLess(len({(a[i],a[1-i]%2) for a in actual}),len(actual))
        self.assertEqual(continuum.upper_mark(10,5),continuum.upper_mark(10,2))
        self.assertEqual(continuum.upper_patterns(10,first=5,second=5),{})
        self.assertEqual(continuum.upper_patterns(10,second=2),
                         {(3,2):[(0,0)],(4,2):[(0,1),(1,1),(9,0)],(5,2):[(9,1)]})

    def test_deficit_placements(self):
        from itertools import product
        def cases(words):
            return list(continuum.deficit_witnesses(10,words,readings={0:6},
                        windows=({1:0,2:1},{2:7,3:5})))
        def rises(h):
            return ((h[5]-h[4])%10,(h[6]-h[5])%10)
        digits = (2,5,8)
        rows = cases(product(digits,repeat=4))
        self.assertEqual((len(rows),len({(w,c) for w,c,d,h in rows}),len({d for w,c,d,h in rows})),
                         (975,792,499),"shared lower and upper deficit")
        self.assertEqual(Counter(rises(h) for w,c,d,h in rows),
                         {(0,9):102,(1,0):63,(2,0):27,(2,1):93,(3,2):107,(4,2):81,
                          (5,4):78,(6,4):27,(6,5):96,(7,6):108,(8,7):95,(9,7):15,(9,8):83})
        groups = {}
        for w,c,d,h in rows:
            groups.setdefault((d,*rises(h)),[]).append((w,c,h))
        self.assertEqual(Counter(map(len,groups.values())),{1:777,2:99})
        self.assertTrue(all(len({c for w,c,h in g})==1 for g in groups.values()))
        changes = Counter()
        for g in groups.values():
            if len(g)==2:
                (a,_,h),(b,_,k) = sorted(g)
                changes[tuple(y-x for x,y in zip(a,b))] += 1
                shift = (a[0]-b[0])%10
                self.assertEqual(tuple((y-x)%10 for x,y in zip(h,k)),
                                 (0,shift,shift,shift)+(0,)*(len(h)-4))
        self.assertEqual(changes,{(3,0,3,-3):86,(6,0,6,-6):10,(6,0,6,3):3})
        a,b,c = (2,2,2,8),(5,2,5,5),(8,2,8,2)
        for report,bg,words in (((1037,4,2),9,(a,b)),((254,6,5),7,(a,c)),((47,8,7),5,(b,c))):
            self.assertCountEqual([(w,v) for w,v,h in groups[report]],[(w,bg) for w in words])
        from itertools import combinations
        supports = {}
        for d,x,y in groups:
            supports.setdefault((x,y),set()).add(d)
        def common(subset):
            return set.intersection(*(supports[r] for r in subset))
        reports = ((3,2),(5,4),(7,6))
        self.assertEqual(common(reports),{149,479,509})
        self.assertEqual(common(reports)-supports[8,7],{149})
        page = (Path(__file__).resolve().parents[1]/"NUMERALS"/
                "00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text(encoding="utf-8")
        for d,words in ((149,((2525,5222),(8228,),(2822,))),
                        (479,((2855,5552),(8558,),(2252,))),
                        (509,((2885,5582),(8588,),(2282,)))):
            extra = sorted(r for r in supports if r not in reports and d in supports[r])
            cells = [str(d)]+[" or ".join(map(str,sorted(group))) for group in words]
            cells.append(" and ".join(f"{x},{y}" for x,y in extra) or "none")
            self.assertIn("| " + " | ".join(cells) + " |",page,"wrong word placement in published table")
            for (x,y),expected in zip(reports,words):
                self.assertCountEqual([sum(v*10**j for j,v in enumerate(w)) for w,_,_ in groups[d,x,y]],expected)
        possible = {frozenset()}
        excluded = []
        for n in range(1,len(supports)+1):
            for subset in combinations(sorted(supports),n):
                if common(subset):
                    possible.add(frozenset(subset))
                elif all(frozenset(subset)-{r} in possible for r in subset):
                    excluded.append(subset)
        self.assertEqual((len(possible)-1,Counter(map(len,excluded))),(198,{2:18,3:53,4:1}))
        four = ((2,1),(7,6),(8,7),(9,8))
        self.assertIn(four,excluded)
        self.assertEqual(common(four[:-1]),{549})
        for drop,d in zip(four,(277,882,852,549)):
            self.assertIn(d,common(set(four)-{drop}))
        for i in range(4):
            extra = cases(product(*[(1,) if i==j else digits for j in range(4)]))
            regained = [(w,c,d) for w,c,d,h in extra if rises(h)==(5,2)]
            self.assertCountEqual(regained,[(w+(1,),9,127+sum((v-1)*10**j for j,v in enumerate(w)))
                                            for w in product(digits,repeat=3)] if i==3 else [],
                                  "wrong position of restored borrow")
            rows.extend(extra)
        for w,c,d,h in rows:
            total = sum((v+c)%10*10**j for j,v in enumerate(w))+10000*(c*111111111111+12345679)-d
            u = [(total//10**i-total//10**15)%10 for i in range(16)]
            self.assertEqual(h[:7],tuple(sum((i-j+1)*u[i] for i in range(j,16))%10 for j in range(7)))
        self.assertTrue({(0,345,3,2),(9,41,4,2),(9,838,5,2),(8,147,5,4)} <=
                        {(c,d,*rises(h)) for w,c,d,h in rows if w==(2,2,8,1)})
        for b,s in ((2,0),(3,1),(4,0),(5,1)):
            words = list(product(range(b),repeat=s+2))
            options = dict(readings={0:0},windows=({1:0,2:1},{2:0,3:0}))
            self.assertCountEqual([(w,c,d) for w,c,d,h in continuum.deficit_witnesses(b,words,start=s,**options)],
                [(w,c,d) for d in range(b+2) for c,w in continuum.tail_witnesses(
                    b,s+2,b**s*(b*b*continuum.tail_addend(b)-d),**options)])

    def test_window_labels(self):
        from itertools import combinations
        conflicts = continuum.recognition_conflicts
        overlap = ((1,2),(2,3))
        five = tuple(v%5 for v in range(10))
        for n in (4,5):
            for windows,labels in ((overlap,five),(((1,),(2,3)),(0,1,2,3,4,1,2,3,4,5)),
                                   (((1,2),(3,)),tuple(range(10)))):
                self.assertFalse(conflicts(10,n,windows=windows,labels=labels))
                forbidden = conflicts(10,n,windows=windows)
                safe = {p for p in combinations(range(10),2) if frozenset(p) not in forbidden}
                if len(set(labels))==6:
                    self.assertEqual(safe,{(1,5),(2,6),(3,7),(4,8)} |
                                     ({(0,4),(1,7),(2,8),(3,9)} if n==4 else set()))
                if len(set(labels))==10:
                    self.assertEqual(safe,set())
        for code in ((0,1,2,3,0,5,6,7,8,9),(0,1,2,3,4,5,1,7,8,9)):
            self.assertFalse(conflicts(10,4,windows=overlap,labels=code))
        self.assertEqual(conflicts(10,4,windows=overlap,labels=(0,1,2,3,0,5,1,7,8,9),fixed_deficit=1109),
                         {frozenset((0,1,4,6))},"joint merger lost at 1109")
        for upper,count in [((0,1),45),((0,2),45),((1,2),32),((0,1,2),22)]:
            bad = conflicts(10,4,windows=overlap,upper=upper)
            self.assertNotIn(frozenset(),bad)
            self.assertEqual(sum(len(s)==2 for s in bad),count,"wrong shared upper cuts")
            if count<45:
                self.assertFalse(conflicts(10,4,windows=overlap,upper=upper,labels=five))
        code = tuple(2 if i in (2,5,8) else i for i in range(10))
        for d in (1114,1115,1117,1204,1987,2014,2114,2687,2712):
            self.assertEqual(bool(conflicts(10,5,windows=overlap,labels=code,fixed_deficit=d)),
                             d in (1114,1117,1987,2114,2687),"fixed deficit confused with ceiling")

    def test_upper_windows(self):
        from itertools import product
        self.assertEqual(continuum.upper_explanations(10,5,False), ((9,1),),
                         "even second rise two retains the borrow")
        self.assertEqual(continuum.upper_explanations(10,5,True), ((8,0),))
        for b in range(2, 33):
            q = (b**(b-1)-1)//(b-1)**2
            patterns = {}
            codes = {}
            for borrow, c in product((0,1), range(b)):
                n = b+3
                y = c*(b**n-1)//(b-1)+q-borrow
                digits = [y//b**i%b for i in range(n)]
                h = continuum.digit_cuts(b, digits[:-1], digits[-1])
                signature = ((h[0]-h[1])%b, (h[1]-h[2])%b)
                self.assertEqual(patterns.setdefault(signature,h), h)
                x,y = (h[1]-h[0])%b,(h[2]-h[1])%b
                if b >= 3:
                    self.assertEqual((y-x)%b,(-1-borrow-(c==b-1))%b)
                codes.setdefault((x,(y-x)%b==b-1),[]).append((c,borrow))
            self.assertEqual(len(patterns), 2*b-2)
            for key in product(range(b),(False,True)):
                self.assertCountEqual(continuum.upper_explanations(b,*key),
                                      codes.get(key,[]))
        with self.assertRaises(ValueError):
            continuum.upper_explanations(10,5,None)

        # Reconstruct every row independently of the inverse and its offsets.
        page = (Path(__file__).resolve().parents[1] /
                "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text()
        rows = page.split("| Background | Low digits | Deviations | Cuts 1, 2, 3 |")[1]
        printed = [[x.strip() for x in line.split("|")[1:-1]]
                   for line in rows.splitlines()[2:5]]
        actual = []
        for c in range(10):
            for w in product((2,5,8), repeat=4):
                x = sum(((v+c)%10)*10**i for i,v in enumerate(w))
                y = x+c*(10**19-10000)//9+123456789991
                digits = [y//10**i%10 for i in range(19)]
                h = [sum((i-j+1)*(digits[i]-digits[-1]) for i in range(j,18))%10
                     for j in range(7)]
                if (h[0],(h[2]-h[1])%10,(h[3]-h[2])%10)==(6,1,8):
                    actual.append([str(c),f"{x:04d}","".join(map(str,w[::-1])),
                                   ", ".join(map(str,h[1:4])),", ".join(map(str,h[4:]))])
        self.assertEqual(sorted(actual), sorted(printed))
        def mark(w):
            return tuple(None if i in (2,5,8) else i for i in w)
        def starts(*upper):
            return sorted(continuum.tail_witnesses(
                10,4,123456789991,readings={0:6},
                windows=({1:1,2:2},{2:2,3:0})+upper,
                original_mark=(mark,(None,)*4)))
        a,b,c = (1,(2,8,2,2)),(2,(5,8,8,8)),(2,(8,8,2,2))
        self.assertEqual(starts(), [a,b,c])
        self.assertEqual(starts({4:5,5:7},{6:0}), [a,b])
        for delta,expected in [(0,[b]),(1,[a]),(2,[])]:
            self.assertEqual(starts({4:5,5:7},{5:0,6:delta}), expected,
                             "shared cut five distinguishes the starts")

    def test_recognition_windows(self):
        from itertools import combinations
        conflicts = continuum.recognition_conflicts
        selections = continuum.recognition_selections
        odd = frozenset(range(1,10,2))
        even = frozenset(range(0,10,2))
        self.assertEqual(conflicts(10,4,start=1,windows=((2,),),parity=True),
                         set(),"untouched units exclude both parity ties")
        self.assertEqual(conflicts(10,4,parity=True),
                         {frozenset((7,9)),frozenset((0,1,2,9))})
        self.assertEqual(conflicts(10,4,windows=((0,),)),{frozenset()})
        self.assertEqual(conflicts(2,4,parity=True),{frozenset()})
        self.assertEqual(conflicts(2,4,start=1,windows=((2,),),parity=True),set())
        for b in range(3,32,2):
            for r,s in ((2,0),(3,1),(4,2),(7,5)):
                M = b**r
                Q = (b**(b-1)-1)//(b-1)**2
                q = (M*Q-1)*b**s
                n = r+s+b+2
                active = M-b*b+b+(b-4)%b
                x = b**n-M*b**s+active*b**s+b**s-1
                y = (b-2)*b**(s-1)-1 if s else 0
                outputs = []
                for c,value in ((b-1,x),(0,y)):
                    w = [(value//b**j-c)%b for j in range(r+s)]
                    self.assertFalse(any(a%2 for a in w))
                    digits = [(value+q)//b**j%b for j in range(n)]
                    self.assertEqual(digits[-1],0)
                    outputs.append(continuum.digit_cuts(b,digits[:-1],digits[-1]))
                self.assertEqual([(k,(v-u)%b) for k,(u,v) in enumerate(zip(*outputs))
                                  if v!=u],[(s+1,b-2)])
        for windows,minimum in [(((1,2),(2,3)),7),(((1,),(2,3)),8),(((1,2),(3,)),9)]:
            result = selections(conflicts(10,4,windows=windows))
            self.assertEqual(min(map(len,result)),minimum,"which window retains cut two")
        shared = ((1,2),(2,3))
        four = conflicts(10,4,windows=shared)
        five = conflicts(10,5,windows=shared)
        self.assertEqual(Counter(map(len,four)),{2:22,3:8})
        self.assertEqual(Counter(map(len,five)),{2:33})
        self.assertEqual({frozenset(range(10))-s for s in selections(four) if len(s)==7},
                         {frozenset((2,5,8))})
        self.assertEqual(Counter(map(len,selections(five))),{8:12})
        for hidden,first in [({2,5,8},1114),({2,8},2713),({2,5},3011),({5,8},6011)]:
            for limit in (first-1,first):
                needs = conflicts(10,5,windows=shared,max_deficit=limit)
                self.assertEqual(any(s<=hidden for s in needs),limit==first,(hidden,limit))
        with self.assertRaises(ValueError):
            conflicts(10,4,windows=shared,max_deficit=1114)
        # Reconstruct the examples from the printed words. Reversing the
        # order of the backgrounds or using a different offset at cut 2 fails.
        page = (Path(__file__).resolve().parents[1] /
                "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text()
        section = page.split("| Digits sharing a mark | First deficit |")[1]
        checked = []
        for line in section.strip().splitlines()[2:6]:
            hidden,d,words,c = [s.strip() for s in line.split("|")[1:-1]]
            w,v = words.split(" and ")
            checked.append(int(d))
            self.assertEqual({int(x) for a,b in zip(w,v) if a!=b for x in (a,b)},
                             set(map(int,hidden.split(","))))
            records = []
            for word,tail in ((w,9),(v,int(c))):
                x = sum(((int(a)+tail)%10)*10**i for i,a in enumerate(word[::-1]))
                y = tail*(10**19-10**5)//9+x+1234567900000-int(d)
                digits = [y//10**i%10 for i in range(19)]
                records.append(continuum.digit_cuts(10,digits[:-1],digits[-1]))
            h,g = records
            self.assertEqual(h[:1]+h[4:],g[:1]+g[4:])
            self.assertEqual(len({(g[i]-h[i])%10 for i in (1,2,3)}),1)
            if int(d)==1114:
                self.assertEqual((h[:5],g[:5]),((9,1,3,4,4),(9,3,5,6,4)))
        self.assertEqual(checked,[1114,2713,3011,6011])
        for r in range(6,12):
            self.assertEqual(conflicts(10,r,windows=shared),five)
        for k in combinations((2,5,8),2):
            self.assertNotIn(frozenset(k),four)
            self.assertIn(frozenset(k),five)
        # The infinite digits already agree with their backgrounds at place 4.
        # Only width five admits this extra deficit. Check both actual sums.
        for r,low in ((4,(9,6,1,6,0)),(5,(0,8,4,0,5))):
            self.assertEqual(3101 <= (10**r-1)//9,r==5)
            q = 12345679*10**r-3101
            def cuts(n):
                v = [(n+q)//10**i%10 for i in range(17)]
                return tuple(sum((i+1)*d for i,d in enumerate(v[j:]))%10 for j in range(17))
            h,g = cuts(10**18-100000+94009),cuts(2110)
            self.assertEqual(h[:5],low)
            self.assertEqual(tuple((y-x)%10 for x,y in zip(h,g)),(0,9,9,9)+(0,)*13)
        for s in range(3):
            ref = conflicts(10,3,start=s,windows=((s+1,),))
            for r in (*range(4,10),1000):
                self.assertEqual(conflicts(10,r,start=s,windows=((s+1,),)),ref)
            names = selections(ref)
            self.assertEqual({w for w in names if len(w)<=5},{odd,even} if s else {odd})
            if not s:
                self.assertEqual(len(ref),25)
                self.assertIn(frozenset((1,2,3)),ref)
                self.assertEqual(Counter(map(len,names)),{5:1,6:2,8:9})
                self.assertEqual({w for w in names if len(w)==6},{even|{7},even|{9}})
        for b,minimum in enumerate((None,None,2,None,3,5,4,7,5,9,6,10),2):
            ref = conflicts(b,3)
            for r in range(4,10):
                self.assertEqual(conflicts(b,r),ref)
            self.assertEqual(min(map(len,selections(ref)),default=None),minimum)
        # Independent forward addition, full weighted cuts and every starting
        # block. No upper table, borrow states or elimination of unseen digits.
        for b,r,s,windows in [(b,2,0,((1,),)) for b in range(2,8)] + [
                (3,3,1,((2,),)),(4,2,2,((3,),)),(5,2,1,((2,),)),
                (3,4,0,((1,2),(2,3))),(3,4,0,((1,),(2,3))),
                (4,2,1,((0,1),)),(4,2,1,()),(3,1,1,((1,),))]:
            n = r+s+b+2
            M = b**(r+s)
            Q = (b**(b-1)-1)//(b-1)**2
            unknown = set().union(*windows)
            actual = [set(),set()]
            for d in range((b**r-1)//(b-1)+1):
                groups = {}
                for c in range(b):
                    for x in range(M):
                        w = tuple((x//b**i-c)%b for i in range(r+s))
                        y = c*(b**n-M)//(b-1)+x+M*Q-d*b**s
                        v = [y//b**i%b for i in range(n)]
                        h = [sum((k+1)*(a-v[-1]) for k,a in enumerate(v[j:]))%b
                             for j in range(n)]
                        key = (tuple(a for j,a in enumerate(h) if j not in unknown),
                               tuple((h[i]-h[g[0]])%b for g in windows for i in g))
                        groups.setdefault(key,[]).append((c,w))
                for group in groups.values():
                    for (c,w),(e,v) in combinations(group,2):
                        if c==e:
                            continue
                        diff = [(a,z) for a,z in zip(w,v) if a!=z]
                        need = frozenset(a for t in diff for a in t)
                        actual[0].add(need)
                        if all((a-z)%2==0 for a,z in diff):
                            actual[1].add(need)
                if d in (0,1,b,(b**r-1)//(b-1)):
                    minimal = {w for w in actual[0] if not any(t<w for t in actual[0])}
                    self.assertEqual(conflicts(b,r,start=s,windows=windows,max_deficit=d),
                                     minimal,(b,r,s,windows,d))
            for parity in (False,True):
                expected = {w for w in actual[parity] if not any(t<w for t in actual[parity])}
                self.assertEqual(conflicts(b,r,start=s,windows=windows,parity=parity),
                                 expected,(b,r,s,windows,parity))

    def test_named_odds(self):
        from itertools import combinations
        odd = range(1,10,2)
        mark = continuum.recognized_deviations
        self.assertEqual(mark(10,(0,1,0),odd),(None,1,None),"one keeps its name")
        self.assertNotEqual(mark(10,(0,1,0),odd),mark(10,(2,9,0),odd))
        def signature(d,c,w):
            n = c*1111111111111000+12345679000-d
            n += sum(((int(v)+c)%10)*10**i for i,v in enumerate(w[::-1]))
            digits = [n//10**i%10 for i in range(16)]
            return tuple(sum((i+1)*(v-digits[-1]) for i,v in enumerate(digits[j:]))%10
                         for j in range(16))
        a,z = signature(111,0,"010"),signature(111,1,"092")
        self.assertEqual((a[:3],z[:3]),((9,7,4),(9,6,4)))
        self.assertEqual(a[2:],z[2:])
        atlas = (Path(__file__).resolve().parents[1] /
                 "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text()
        section = atlas.split("| Digits | Deficit | Original words | Backgrounds |")[1]
        needs = []
        for line in section.strip().splitlines()[1:12]:
            labels,d,words,backgrounds = [s.strip() for s in line.split("|")[1:-1]]
            w,v = words.split(" and ")
            c,e = map(int,backgrounds.split(","))
            self.assertNotEqual(c,e)
            a,z = signature(int(d),c,w),signature(int(d),e,v)
            self.assertEqual(a[:1]+a[2:],z[:1]+z[2:])
            needed = {int(i) for t in zip(w,v) if t[0]!=t[1] for i in t}
            self.assertEqual(needed,set(map(int,labels.split(","))))
            needs.append(needed)
        self.assertEqual(len(needs),11)
        self.assertEqual([s for k in range(6) for s in combinations(range(10),k)
                          if all(set(s)&v for v in needs)],[tuple(odd)])
        # All additions, all starts. Beyond units and tens, retain deviations.
        # With cut 1 absent only the first two weights at cut 0 remain below cut 2.
        for b,r in ((6,2),(6,3),(8,3),(10,3)):
            M = b**r
            R = (M-1)//(b-1)
            starts = []
            digits = range(1,b,2)
            for c in range(b):
                for x in range(M):
                    w = tuple((x//b**i-c)%b for i in range(r))
                    starts.append((c,c*(b**(b+r+2)-M)//(b-1)+x,mark(b,w,digits)))
            for d in range(R+1):
                seen = {}
                ties = set()
                parity = {}
                q = M*((b**(b-1)-1)//(b-1)**2)-d
                for c,x,w in starts:
                    y = x+q
                    tail = y//b**(b+r+1)%b
                    key = (w,(y+2*(y//b)-3*tail)%b,
                           tuple((y//b**i-tail)%b for i in range(2,b+r+1)))
                    self.assertEqual(seen.setdefault(key,c),c)
                    pw = tuple(v is not None for v in w)
                    prior = parity.setdefault((pw,key[1:]),[])
                    for e,v in prior:
                        if c!=e:
                            self.assertNotEqual(b-1 in w,b-1 in v)
                            ties.add((d,e,c,v,w))
                    prior.append((c,w))
                blank = (None,)*(r-2)
                self.assertEqual(ties,set() if d!=R else {
                    (R,0,1,(b-3,None)+blank,(b-1,None)+blank),
                    (R,0,1,(None,1)+blank,(None,b-1)+blank)})

    def test_lost_interior(self):
        from itertools import product
        recover = continuum.tail_candidates
        self.assertEqual(recover(5,1,194,(1,0),(3,None,4,1,0)),(0,4),
                         "missing cut permits both backgrounds at five")
        self.assertEqual(recover(5,1,194,(1,0),(3,0,4,1,0)),())
        def cuts(b,w):
            return tuple(sum((i+1)*a for i,a in enumerate(w[j:]))%b
                         for j in range(len(w)+1))
        for b in range(3,11):
            q = b*b*((b**(b-1)-1)//(b-1)**2)-b-1
            n = b+4
            for w in product(range(b),repeat=2):
                for c in range(b):
                    x = (w[0]+c)%b + b*((w[1]+c)%b)
                    value = c*(b**n-b*b)//(b-1)+x+q
                    h = cuts(b,[(value//b**i-value//b**(n-1))%b for i in range(n)])
                    for start in (1,2,3):
                        sparse = tuple(None if start<=i<n and (i-start)%3==0 else t
                                       for i,t in enumerate(h))
                        found = recover(b,2,q,cuts(b,w),sparse)
                        self.assertIn(c,found)
                        if b>=6:
                            self.assertEqual(found,(c,))
        q = 12345678889
        h = (1,None,4,0,4,6,5,0,0,4,1,0,0)
        m = lambda w: continuum.three_place_message(10,w,"one")
        reports = {j:v for j,v in enumerate(h) if v is not None}
        survivors = set(continuum.tail_witnesses(10,3,q,readings=reports,original_mark=(m,0)))
        self.assertTrue({(0,(2,0,0)),(1,(0,1,9))} <= survivors)
        for c,w in survivors:
            self.assertEqual(recover(10,3,q,cuts(10,w),h),(c,))
        for c,w,hidden in [(1,(2,9,9),4),(9,(5,9,9),3)]:
            self.assertEqual(tuple(i if i in (0,1,8,9) else None for i in w),(None,9,9))
            output = (6,hidden,3,0,4,6,5,0,0,4,1,0,0)
            self.assertEqual(recover(10,3,q,cuts(10,w),output),(c,))
            self.assertEqual(recover(10,3,q,cuts(10,w),(6,None)+output[2:]),(c,))
        later = (None,3,3,0,4,6,5,0,0,4,1,0,0)
        self.assertEqual(recover(10,3,q,cuts(10,(9,9,9)),later),(1,9))

    def test_boundary_neighbors(self):
        from collections import defaultdict
        from itertools import combinations
        symbol = continuum.three_place_message
        atlas = (Path(__file__).resolve().parents[1] /
                 "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md").read_text()
        for labels in continuum._THREE_PLACE_CODES.values():
            self.assertIn("| "+" | ".join(labels)+" |",atlas)
        self.assertNotEqual(symbol(10,(1,0,0),"one"),symbol(10,(0,9,9),"one"),
                            "001 versus 990")
        for b in range(3,13):
            L = b-1
            M = b**3
            R = b*b+b+1
            edges = list(continuum.three_place_conflicts(b))
            def digits(x,c):
                return tuple((x//b**i-c)%b for i in range(3))
            actual = set()
            for d in range(1,R+1):
                for x in range(d):
                    y = M-d+x
                    z = sum(a*b**i for i,a in enumerate(digits(y,1)))
                    actual.add((digits(x,1),digits((z+d)%M,L if z+d<M else 0)))
            self.assertEqual(actual,{(u,v) for u,v,d in edges})
            if b==10:
                self.assertEqual(len(actual),246)
            # Rebuild each witness by ordinary addition, including upper digits.
            n = b+5
            for u,v,d in edges:
                def output(w,c):
                    x = sum((a+c)%b*b**i for i,a in enumerate(w))
                    y = c*(b**n-M)//L + x + M*((b**L-1)//(L*L))-d
                    return tuple((y//b**i-y//b**(n-1))%b for i in range(n))
                self.assertIn(output(u,1),(output(v,0),output(v,L)))
            def graph(mask):
                def pattern(w):
                    return tuple(i if i in mask else -1 for i in w)
                adj = defaultdict(set)
                for u,v in actual:
                    a,z = pattern(u),pattern(v)
                    adj[a].add(z)
                    adj[z].add(a)
                return adj
            def fits(adj,n,marks):
                if len(marks)==len(adj):
                    return True
                x = max((u for u in adj if u not in marks),
                        key=lambda u:(len({marks[v] for v in adj[u] if v in marks}),len(adj[u]),u))
                if x in adj[x]:
                    return False
                free = set(range(min(n,len(set(marks.values()))+1)))
                return any(fits(adj,n,{**marks,x:i})
                           for i in free-{marks[v] for v in adj[x] if v in marks})
            thirds = {p for p in range(1,L) if fits(graph({0,p,L}),3,{})}
            self.assertEqual(thirds,set(range(1,L)) if b<=5 else {1,L-1})
            if b<6:
                continue
            def patterns(J,x,mask):
                v = x-R+b*J
                self.assertLessEqual(x,R-1-L*J)
                def row(w):
                    return "".join("H" if i==L else str(i) if i in mask else "."
                                   for i in reversed(w))
                return {row(digits(x,1)),row(digits(v,-int(v<0)))}
            five = ("...", "..H", ".H.", "H..", "H.H")
            witnesses = [(0,b*b+b),(0,b*b+1),(0,b+1),(0,2*b),(0,b*b+L),
                         (0,b+L),(b,2*b),(0,L*b+1),(1,L*b),(0,b)]
            self.assertEqual([patterns(J,x,set()) for J,x in witnesses],
                             [set(pair) for pair in combinations(five,2)])
            for p in range(2,L-1):
                j = b-2 if p==2 else 2
                for a,z,J,x in (("00.","H0.",b,b+2),("00.","HH.",b+1,2),
                                 ("00.","HH0",b,1),("000","00H",0,b*b+b),
                                 ("000","H0H",b,b),("000","HH0",b+1,1),
                                 ("00H","H0H",b+1,b),("00H","HH.",b,L),
                                 ("H0.","HH.",0,j),("H0.","HH0",0,1),
                                 ("H0H","HH.",0,L)):
                    self.assertEqual(patterns(J,x,{0,p}),{a,z})
            for name,mask,k in (("maximum",{L},5),("ends",{0,L},4),
                                ("one",{0,1,L},3),("penultimate",{0,L-1,L},3)):
                self.assertFalse(fits(graph(mask),k-1,{}))
                codes = {}
                for u,v in actual:
                    for w in (u,v):
                        key = tuple(i if i in mask else -1 for i in w)
                        self.assertEqual(codes.setdefault(key,symbol(b,w,name)),symbol(b,w,name))
                    self.assertNotEqual(symbol(b,u,name),symbol(b,v,name))
                self.assertEqual(set(codes.values()),set(range(k)))

    def test_shared_message(self):
        from collections import defaultdict
        from itertools import combinations
        mark = continuum.tail_message
        self.assertEqual(len({mark(10,w) for w in [(9,9),(0,9),(0,0)]}),3,
                         "a common message needs three symbols")
        for b,r in [(b,2) for b in range(3,13)]+[(3,3),(4,4),(10,3)]:
            L = b-1
            M = b**r
            n = r+b+2
            def word(x,c,size):
                return tuple((x//b**i-c)%b for i in range(size))
            def extended(i,j):
                return (int((i,j)!=(L,L)),)*(r-2)+(j,i)
            a,f,g = extended(L,L),extended(L,0),extended(0,0)
            for d in range(b+2):
                q = M*((b**L-1)//(L*L)) - d*b**(r-2)
                records = defaultdict(list)
                for c in range(b):
                    high = c*(b**n-M)//L
                    for x in range(M):
                        value = high+x+q
                        records[word(value,value//b**(n-1)%b,n)].append((c,word(x,c,r)))
                conflicts = set()
                for group in records.values():
                    for (c,u),(e,v) in combinations(group,2):
                        if c != e:
                            conflicts.add(frozenset((u,v)))
                            self.assertEqual({mark(b,u,d),mark(b,v,d)},{0,1})
                            self.assertNotEqual(mark(b,u),mark(b,v))
                self.assertEqual(len(conflicts),d*b**(r-2))
                if d == b:
                    self.assertIn(frozenset((a,g)),conflicts)
                if d == b+1:
                    self.assertIn(frozenset((a,f)),conflicts)
                    self.assertIn(frozenset((f,g)),conflicts)

    def test_rotation_windows(self):
        self.assertEqual(continuum.rotation_cut(10,9,0),0,"nines continue past the block")
        for b in range(2,65):
            q = continuum.tail_addend(b)
            initial = set()
            for c in range(b):
                value = c*(b**(b+1)-1)//(b-1)+q
                digits = [value//b**j%b for j in range(b+1)]
                w = [(v-digits[-1])%b for v in digits[:-1]]
                a = (c+1)%b
                self.assertEqual(w,[b-2-i+(i<a) for i in range(b-1)]+[0])
                self.assertEqual(set(range(b))-set(w[:-1]),{b-1-a})
                h = [sum((i+1)*v for i,v in enumerate(w[j:]))%b for j in range(b+1)]
                self.assertEqual([continuum.rotation_cut(b,c,j) for j in range(b+1)],
                                 h,"carry interval at every cut")
                initial.add(h[0])
                self.assertEqual(list(continuum.tail_witnesses(b,0,q,
                    windows=({0:h[0]+3,1:h[1]+3},{1:h[1]-7,b:-7}))),[(c,())])
            self.assertEqual(len(initial)==b, (b & (b-1))==0)
            later = {j:continuum.rotation_cut(b,0,j) for j in range(1,b)}
            self.assertEqual(list(continuum.tail_witnesses(b,0,q,readings=later)),
                             [(0,()),(b-1,())])

    def test_minimal_reading_covers(self):
        from itertools import combinations, product
        from methodologies.norms_methods.readers import minimal_reading_covers
        from methodologies.norms_methods.interrogative_return import minimal_suppliers
        from methodologies.implicative_math_engine import ImplicativeRelationCalculus

        def subsets(n):
            return tuple(c for size in range(n+1)
                         for c in combinations(range(n),size))

        def brute(requirements, n):
            answers = []
            for members in subsets(n):
                chosen = set(members)
                if (all(chosen.intersection(required) for required in requirements)
                        and not any(set(old) <= chosen for old in answers)):
                    answers.append(members)
            return tuple(answers)

        possible = subsets(3)
        for which in subsets(len(possible)):
            requirements = [possible[i] for i in which]
            self.assertEqual(minimal_reading_covers(requirements),
                             brute(requirements, 3))
        self.assertEqual(minimal_reading_covers((i,) for i in range(24)),
                         (tuple(range(24)),))

        # A target class may retain many distinct sources. Repeated reading
        # instances are alternatives, not merged. A zero and False differ.
        sources = (0,1,2,3)
        probes = {'p':dict(zip(sources,(1,1,0,0))),
                  'b':dict(zip(sources,(False,False,False,0)))}
        target = dict(zip(sources,([0],[0],[1],[1])))
        readings = (('p',1),('p',1),('b',False))
        result = minimal_suppliers(sources,probes,target,readings)
        self.assertEqual(result['supplier_sets'],((0,),(1,)))
        self.assertEqual(result['record']['sources'],(0,1))
        self.assertEqual(minimal_suppliers(
            sources,probes,target,(('b',0),))['record']['sources'],(3,))
        self.assertEqual(minimal_suppliers(
            sources,probes,target,(('p',1),('p',0)))['supplier_sets'],((0,1),))
        self.assertEqual(minimal_suppliers(
            sources,probes,target,())['supplier_sets'],((),))

        # The implication scene has a different obligation: all source
        # occurrences sharing the selected readings must agree on the target.
        for cols in product(range(8), repeat=3):
            names = ('a','b','c')
            sources = (0,1,2)
            tables = {name:{x: (mask >> x) & 1 for x in sources}
                      for name,mask in zip(names,cols)}
            tables['target'] = {0:0,1:1,2:1}
            result = ImplicativeRelationCalculus(sources,tables).imply((), 'target')
            expected = brute(
                [tuple(i for i,name in enumerate(names)
                       if tables[name][0] != tables[name][x])
                 for x in (1,2)],3)
            self.assertEqual(result['minimal_completing_suppliers'],
                             [tuple(names[i] for i in family) for family in expected])

    def test_actual_joint_interaction(self):
        from itertools import product
        from methodologies.norms_methods.interrogative_return import finite_interaction_return
        cycle = ((0,0),(0,1),(1,1),(1,2),(2,2),(2,0))
        sources = tuple(range(len(cycle)))
        readers = {j:dict(zip(sources,values)) for j,values in enumerate(zip(*cycle))}
        target = {x:int(x==0) for x in sources}
        ret = finite_interaction_return(sources,readers,target)
        self.assertEqual(ret['status'],'joint-interaction')
        self.assertEqual(ret['contrast_dimension'],1)
        weights = dict(ret['signed_occurrence_witness'])
        for _,_,members in ret['marginal_fibers']:
            self.assertEqual(sum(weights.get(x,0) for x in members),0)
        self.assertEqual(sum(weights.get(x,0)*target[x] for x in sources),
                         ret['interaction_value'])
        self.assertNotEqual(ret['interaction_value'],0)
        additive = {x:sum(cycle[x]) for x in sources}
        ret = finite_interaction_return(sources,readers,additive)
        self.assertEqual(ret['status'],'proper-subfamily-sum')
        for x in sources:
            self.assertEqual(sum(c for (_,_,members),c in ret['coefficients']
                                 if x in members),additive[x])
        # All proper projections of even parity are complete; their actual
        # fibers are singleton, so every target is already a proper sum.
        parity = tuple(x for x in product(range(2),repeat=3) if sum(x)%2==0)
        readers = {j:dict(enumerate(col)) for j,col in enumerate(zip(*parity))}
        ret = finite_interaction_return(range(4),readers,dict(enumerate((5,2,7,3))))
        self.assertEqual((ret['status'],ret['contrast_dimension']),('proper-subfamily-sum',0))
        # Duplicate readings do not become one source occurrence.
        ret = finite_interaction_return((0,1),{'a':{0:False,1:False},
            'b':{0:1,1:1}},{0:0,1:1})
        self.assertEqual(ret['status'],'unresolved-joint-target')
        for sizes in ((2,3),(1,3,2),(2,2,3),(2,2,2,2)):
            grid = tuple(product(*(range(n) for n in sizes)))
            readers = {j:dict(enumerate(col)) for j,col in enumerate(zip(*grid))}
            ret = finite_interaction_return(range(len(grid)),readers,
                                           {x:int(x==0) for x in range(len(grid))})
            dimension = 1
            for n in sizes:
                dimension *= n-1
            self.assertEqual(ret['contrast_dimension'],dimension)

    def test_geometric_occupation(self):
        from methodologies.norms_methods.readers import geometric_occupation_record
        from methodologies.norms_methods.interrogative_return import occupation_factorial_role_scene
        for q in (F(0),F(1,7),F(2,5),F(3,4)):
            for L in range(1,7):
                for eta in (F(0),F(1,3),F(1)):
                    previous = F(1)
                    for order in range(5):
                        r = geometric_occupation_record(q,L,eta,order)
                        self.assertEqual(sum(r['residue_probabilities']),1)
                        for a in range(4):
                            for b,p in enumerate(r['residue_probabilities']):
                                self.assertEqual((1-r['quotient_q'])*r['quotient_q']**a*p,
                                                 (1-q)*q**(L*a+b))
                        self.assertEqual(r['no_click_probability']+r['click_probability'],1)
                        # Sum the actual first nine detector terms plus their
                        # geometric tail, not a truncated normalization.
                        rho = q*(1-eta)
                        self.assertEqual(r['no_click_probability'],
                            sum((1-q)*rho**n for n in range(9))+(1-q)*rho**9/(1-rho))
                        if order:
                            previous *= order*q/(1-q)
                        self.assertEqual(r['factorial_moment'],previous)
                        self.assertEqual(r['detected_factorial_moment'],eta**order*previous)
        scene = occupation_factorial_role_scene()
        records = dict(scene['records'])
        self.assertEqual([r['factorial_moment'] for r in records.values()],[0,F(16,9)])
        self.assertEqual([r['detected_factorial_moment'] for r in records.values()],[0,F(3,4)])

    def test_shift_placements(self):
        from itertools import product
        import implicative_math_engine as engine
        def recover(m,reports):
            return [xy for a,b in engine.mixed_defect_cells(m,reports) for xy in product(a,b)]
        self.assertIn((3,6),recover(10,{5:1,6:1}))
        self.assertNotIn((3,6),recover(10,{4:0,5:1,6:1}),
                         "zero at shift four excludes the translated assignment")
        self.assertEqual(engine.h_from_tallies(4,[0,1],0),())
        for m in range(2,8):
            pairs = list(product(range(m),repeat=2))
            rows = {}
            for u,v in pairs:
                terms = engine.mixed_defect_xi_remainder_recovery(m,u,v)["xi_non_zero_coset_terms"]
                rows[u,v] = terms
                bits = engine.h_incidence_pair_reconstruction(u,v,(m-1).bit_length())["levels"]
                tally = [row["two_column_sum"] for row in bits]
                self.assertEqual(engine.h_from_tallies(m,tally,sum(terms)),((u,v),))
            for pattern in product((None,-1,0,1),repeat=m-1):
                reports = {i:v for i,v in enumerate(pattern,1) if v is not None}
                expected = [xy for xy,terms in rows.items() if all(terms[i-1]==v for i,v in reports.items())]
                self.assertCountEqual(recover(m,reports),expected)
        for h in range(-10,11):
            def report(u,v):
                return engine.mixed_defect_xi_remainder_recovery(10,u,v,h)
            self.assertEqual(-report(2,-h)["xi_sum"],(2+h)%10)
            self.assertEqual(-report(2,0)["xi_sum"],(2+h)%10-h%10)
            self.assertEqual(report(2,5)["xi_non_zero_coset_terms"],
                             engine.mixed_defect_xi_remainder_recovery(10,2+h,5+h)["xi_non_zero_coset_terms"])
            terms = engine.mixed_defect_xi_remainder_recovery(10,-8,15,h)["xi_non_zero_coset_terms"]
            self.assertEqual(recover(10,dict(enumerate(terms,1))),[((-8+h)%10,(15+h)%10)])

    def test_published_port_examples(self):
        import json
        import internal_relations_and_registry as laws

        root = Path(__file__).resolve().parents[1]
        page = (root / "FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md").read_text(encoding="utf-8")
        atlas = json.loads((root / "methodologies/norms_methods/IMPLICATIVE_DOSSIER_ATLAS.json")
                           .read_text(encoding="utf-8"))
        self.assertIn(atlas["roles"]["LAT-P"]["selective_null"], page)
        self.assertIn("Dedekind's 1878 cubic", page)

        rows = laws.law_scene_rows("interaction_constitution:port_dual_transport")
        self.assertEqual(sum(record[0] == 1 for _, record in rows), 6)
        for ports, expected in (
            ((1, 1), {(1, 1, 1)}),
            ((1, 2), {(1, 2, 1), (2, 1, 2)}),
            ((0, 0), {(0, 0, 1), (0, 0, 2), (0, 0, 3)}),
        ):
            self.assertEqual({state for state, record in rows if record[1:] == ports}, expected)

    def test_port_records(self):
        import internal_relations_and_registry as laws
        from itertools import product
        folder = Path(__file__).resolve().parents[1]/"OPERATORS"
        star = (folder/"OP_04_STAR_MULT_CONVOLVE_DOSSIER.md").read_text()
        norm = (folder/"OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md").read_text()
        port = laws.law_scene_rows("interaction_constitution:port_dual_transport")
        groups = {}
        for e,f,s in product(range(-2,3),range(-2,3),(1,2,3)):
            groups.setdefault((e*f,F(e,s),s*f),set()).add((e,f,s))
        self.assertCountEqual(port, [(src,key) for key,inputs in groups.items() for src in inputs])
        counts = [Counter() for _ in range(3)]
        for key,inputs in groups.items():
            self.assertCountEqual(laws.port_explanations(*key),inputs,"missing port explanation")
            p,a,b = key
            counts[(a==0)+(b==0)][len(inputs)] += 1
            self.assertEqual(len({(e,f) for e,f,s in inputs}),len({s%2 for e,f,s in inputs})
                             if a or b else 1)
            for src in inputs:
                if p==0:
                    k = len(inputs)
                    self.assertEqual(laws.scene_completion_balance(port,src,(0,1,2),(0,)),(27-k,75-k))
        self.assertEqual(counts,[{1:40,2:4},{1:16,2:4},{3:1}])
        for power in {p for p,a,b in groups}:
            e,f,s = (power,1,1) if abs(power)<=2 else (power//2,2,1)
            self.assertIn((e,f,s),groups[power,e,f])
        self.assertIn("$(P/2,2,1)$",star)
        from math import prod, comb
        for b in range(2,32):
            atoms = (b-1,b+1,b*b+b+1,b*b-b+1)
            masks = [prod(a for i,a in enumerate(atoms) if u>>i&1) for u in range(16)]
            for n in (1,2,3):
                distribution = Counter(map(prod,product(masks,repeat=n)))
                expected = Counter()
                for ks in product(range(n+1),repeat=4):
                    expected[prod(a**k for a,k in zip(atoms,ks))] += prod(comb(n,k) for k in ks)
                self.assertEqual(distribution,expected)
                self.assertEqual(len(distribution),{2:(2*n+1)*(n+1),3:(3*n+1)*(n+1)**2}.get(b,(n+1)**4))
        self.assertFalse(laws.port_explanations(F(1,2),F(1,2),1))
        self.assertFalse(laws.port_explanations(0,1,1))
        self.assertEqual(laws.scene_completion_balance(((0,(0,0,0)),),0,(0,1,2),(0,)),(0,0))
        for title,dist in zip(("Both nonzero","Exactly one zero","Both zero"),counts):
            cells = [sum(k*v for k,v in dist.items()),dist[1],dist[2],dist[3]]
            self.assertIn(f"| {title} | " + " | ".join(map(str,cells)) + " |",star,
                          "wrong allocation by zero axis")
        self.assertIn("Of 27 inputs, 16 stand alone, eight share four records and three have both factors zero.",star,
                      "wrong scale answer")
        self.assertIn("| `port_dual_transport` at `(0, 2, 1)` | 75 | 2 | 73 | (25, 48) | (25/73, 48/73) |",norm,
                      "missing intermediate normalization")

    def test_symbol_placements(self):
        import json
        import implicative_math_engine as engine
        path = Path(engine.__file__).parent/"norms_methods"/"IMPLICATIVE_DOSSIER_ATLAS.json"
        import re
        shipped = json.loads(path.read_text(encoding="utf-8"))
        links = {}
        for page in path.parents[2].rglob("*.md"):
            for key in re.findall(r'--lookup "((?:ATLAS|SPEC)-[^"]+)"',page.read_text(encoding="utf-8")):
                links.setdefault(key,set()).add(page.relative_to(path.parents[2]).as_posix())
        self.assertEqual(len(links),13)
        for key,paths in links.items():
            found = engine.lookup_all_ways(key,shipped)["pages"]
            self.assertCountEqual([p["path"] for p in found],paths)
            self.assertTrue(all(any(key in line for line in p["specification"]) for p in found))
        # The build loader registers fresh module objects. Restore the originals
        # so the next consumer and its deliberate fault see the same registry.
        with patch.dict(sys.modules):
            rebuilt = engine.build_complete_implicative_atlas()
        for atlas in (shipped,rebuilt):
            def lookup(q):
                return engine.lookup_all_ways(q,atlas)
            self.assertEqual(lookup("")["match_type"],"empty_query")
            self.assertEqual(lookup(" ")["matching_roles"],["PRES-04-SUBSCRIPT-ONE"])
            self.assertIn("OP-UNDERSCORE-SCRIPT",lookup("_")["matching_roles"])
            self.assertEqual(lookup("//s")["matching_roles"],["OP-NORM-SCENE"])
            self.assertEqual(lookup("/")["positions"]["OP-NORM-SCENE"],[0,1],
                             "second slash lost inside one role")
            expected = {}
            for rid,record in atlas["roles"].items():
                for i,g in enumerate(record["glyphs"]):
                    expected.setdefault(g,{}).setdefault(rid,[]).append(i)
            self.assertEqual(set(expected),set(atlas["inverted_indices"]["by_glyph"]))
            for g,roles in expected.items():
                self.assertCountEqual(atlas["inverted_indices"]["by_glyph"][g],list(roles))
                self.assertEqual(lookup(g)["positions"],roles)
            self.assertEqual(lookup("linear_elimination")["match_type"],"equation_scene")
            self.assertEqual(lookup("return")["matching_scenes"],
                             sorted(s for s in atlas["scenes"] if "return" in s))
            self.assertEqual(engine._scene_matches("",atlas["scenes"]),[])

    def test_operator_roles(self):
        import re
        from internal_relations_and_registry import syndrome7
        root = Path(__file__).resolve().parents[1]
        page = (root/"OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md").read_text()
        rows = [line for line in page.splitlines() if line.startswith("| [\x60OP-")]
        self.assertEqual(len(rows),20)
        codes = {}
        for line in rows:
            role = line.split(chr(96))[1]
            code, inverse = [int(x,16) for x in re.findall(r"\x600x([A-F0-9]{2})\x60",line)]
            self.assertEqual(code^inverse,127)
            codes[role] = code
        self.assertEqual(len(set(codes.values())),19)
        self.assertEqual({k for k,v in codes.items() if v==47},{"OP-SLASH","OP-NORM-SCENE"})
        self.assertEqual({chr(v) for v in codes.values() if not 65<=127-v<=90},set("^!?|_"))
        self.assertIn("Fifteen rows",page)
        self.assertNotIn("ETX`, satisfying De Morgan",page)
        self.assertIn(r"$1-\max_i x_i=\min_i(1-x_i)$",page)
        for codes in ("9:;<=>","FEDCBA"):
            checks = [syndrome7(ord(c)) for c in codes]
            self.assertEqual(checks,[6,5,4,4,5,6])
            self.assertIn(", ".join(map(str,checks)),page)
        self.assertTrue(all(syndrome7(ord(c))==0 for c in "-R*U"))
        self.assertNotIn("are all `[7,4,3]` Hamming codewords",page)
        for name in ("OPERATORS/README.md","CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md"):
            self.assertNotRegex((root/name).read_text(),"primary Latin register|matching structural roles")

    def test_continuation_agreement(self):
        from math import gcd
        step = continuum.digit_continuation
        self.assertEqual(step(10,7,3),(0,8,7,3,5,4,6,2,1,9),"fixed decimal exceptions")
        phases = [{t for t in range(1,13) if step(12,5,t)[i]==11-i} for i in range(1,11)]
        self.assertTrue(all(phases))
        self.assertEqual(set.intersection(*phases),set(),"no simultaneous turn at twelve")
        expected = {12*i//n:{t for t in range(1,13) if pow(12,t,n)==n-1}
                    for n in (5,7) for i in range(1,n)}
        self.assertEqual(dict(enumerate(phases,1)),expected,"misplaced complementary turns")
        self.assertEqual((step(10,4)[2],step(10,6)[2]),(5,4),"quarter has two continuations")
        lo = continuum.digit_cuts(10,(2,5),0)
        hi = continuum.digit_cuts(10,(2,4),9)
        self.assertEqual((lo,hi),((2,5,0),(3,5,0)),"unchanged two acquires the difference")
        for b in range(2,33):
            for m in range(1,b):
                n = b-m
                low = [(b*i//m,i,m,0) for i in range(m)]
                high = [((b*i-1)//n,i,n,1) for i in range(1,n+1)]
                for t in range(1,9):
                    x = step(b,m,t)
                    y = step(b,n,t)
                    self.assertEqual(x,tuple(b-1-v for v in reversed(y)))
                    for d,i,k,e in low+high:
                        self.assertEqual(x[d],((b**(t+1)*i-e)//k)%b)
                    self.assertEqual(sum(v+d==b-1 for d,v in enumerate(x)),
                                     gcd(b**t+1,m)+gcd(b**t+1,n)-2)
                    self.assertEqual(sum(u!=v for u,v in zip(x,y)),
                                     sum(gcd(b**(t+1),k)-gcd(b,k) for k in (m,n)))
        self.assertEqual([step(10,4,t)[2] for t in range(4)],[2,5,0,0])
        self.assertEqual([step(10,6,t)[2] for t in range(4)],[2,4,9,9])
        for b in range(2,33):
            for k in range(1,16):
                a = tuple(j%b for j in range(k-1))
                for level in range(3):
                    lo = continuum.digit_cuts(b,a+(1,),0,level)
                    hi = continuum.digit_cuts(b,a+(0,),b-1,level)
                    for j in range(k+1):
                        self.assertEqual((hi[j]-lo[j])%b,
                                         sum(t//(b**level) for t in range(1,k-j))%b)

    def test_output_only(self):
        from collections import defaultdict
        q = continuum.tail_addend
        self.assertEqual(q(10,1,original=False),123456790,"one more unit replaces original")
        for b,r in [(2,i) for i in range(7)]+[(3,1),(3,2),(4,1),(4,2),(5,1),(6,0)]:
            M = b**r
            bound = q(b,r,original=False)
            n = r+b+2
            for a in range(bound+1):
                seen = defaultdict(set)
                for c in range(b):
                    for x in range(M):
                        y = x + c*(b**n-M)//(b-1)+a
                        digits = tuple(y//b**i%b for i in range(n))
                        seen[tuple((v-digits[-1])%b for v in digits)].add(c)
                self.assertEqual(max(map(len,seen.values()))==1,a==bound)
                if b>=3 and a>=q(b,r):
                    self.assertEqual(sum(len(v)==2 for v in seen.values()),bound-a)
                    self.assertLessEqual(max(map(len,seen.values())),2)
        self.assertEqual(continuum.tail_candidates(10,1,123456789,None,
                         (4,0,4,6,5,0,0,4,1,0,0)),(1,9),"both unmarked backgrounds")

    def test_sparse_windows(self):
        from itertools import combinations,product
        from collections import defaultdict
        # Two even deviations can agree across both cut differences.
        halves = []
        for c,w in product(range(8),(0,4)):
            x = (c+w)%8 + c*8*(8**9-1)//7 + continuum.tail_addend(8,1)
            digits = tuple(x//8**i%8 for i in range(10))
            h = continuum.digit_cuts(8,digits[:-1],digits[-1])
            halves.append((c,w,(h[0]-h[1])%8,(h[1]-h[3])%8))
        self.assertTrue(any(c!=e and w!=v and h==g
                            for (c,w,*h),(e,v,*g) in combinations(halves,2)),
                        "zero and four defeat parity at eight")
        self.assertNotEqual(continuum.sparse_tail_bit(8,0),continuum.sparse_tail_bit(8,4),
                            "base eight must separate zero and four")
        def choices(*windows,mark=None):
            return set(continuum.tail_witnesses(10,1,123456789,windows=windows,original_mark=mark))
        a,d = {0:4,1:0},{1:6,3:2}
        self.assertEqual(choices(a,d),{(1,(9,)),(9,(0,))},"shared occurrence at cut one")
        self.assertEqual(choices(a,d,mark=(lambda w:w[0]%2,1)),{(1,(9,))})
        self.assertGreater(len(choices(a)),2)
        self.assertEqual(choices(a,d,{0:0,3:0}),set())
        self.assertEqual(len(choices({0:0},{1:0},{3:0})),100)
        for b in range(3,33):
            groups = defaultdict(list)
            for c,w in product(range(b),repeat=2):
                x=(c+w)%b
                y=x+c*b*(b**(b+1)-1)//(b-1)+continuum.tail_addend(b,1)
                digits=tuple(y//b**i%b for i in range(b+2))
                h=continuum.digit_cuts(b,digits[:-1],digits[-1])
                u,v=(h[0]-h[1])%b,(h[1]-h[3])%b
                groups[u,v].append((c,w,h))
            if b==10:
                self.assertEqual(Counter(map(len,groups.values())),{1:18,2:41})
            edges=set()
            full=set()
            for group in groups.values():
                for (c,w,h),(other,z,g) in combinations(group,2):
                    if c!=other:
                        edge=tuple(sorted((w,z)))
                        edges.add(edge)
                        if (h[1]-h[2]-g[1]+g[2])%b==0:
                            full.add(edge)
            self.assertEqual(full,{(0,b-1)})
            if b%2==0 and b>=6:
                k=b//2
                self.assertEqual(edges,{(i,i+k) for i in range(k)}|{(0,b-1),(1,k-1)})
                self.assertEqual(all((w-z)%2 for w,z in edges),bool(k%2))
                def bit(w):
                    return continuum.sparse_tail_bit(b,w)
                self.assertTrue(all(bit(w)!=bit(z) for w,z in edges))

    def test_digit_cuts(self):
        from itertools import product
        report = continuum.digit_cuts
        with self.assertRaisesRegex(ValueError, "shorter"):
            continuum.cut_deviations(10,(1,0),1)
        for b,level,n in ((2,1,4),(3,1,4),(4,1,5),(2,2,3)):
            records = Counter(report(b,x,0,level) for x in product(range(b),repeat=n))
            for digits in product(range(b),repeat=n):
                record = digits+(0,)
                if record not in records:
                    with self.assertRaises(ValueError):
                        continuum.cut_deviations(b,record,level)
                else:
                    suffix = continuum.cut_deviations(b,record,level)
                    self.assertEqual(records[record], b**(n-len(suffix)))
                    self.assertEqual(report(b,(0,)*(n-len(suffix))+suffix,0,level),record)
        self.assertTrue(report(10,(0,1,2),9) == (4,8,3,0), "signed decimal tail lost")
        for b in range(2,13):
            for level in range(3):
                span = b**level
                data = tuple((3*i+1)%b for i in range(2*span+3))
                for c in (0,b-1):
                    # Compare each label directly, without the suffix recurrence.
                    expected = tuple(sum(((i+1)//span%b)*(d-c) for i,d in enumerate(data[k:]))%b
                                     for k in range(len(data)+1))
                    self.assertEqual(report(b,data,c,level),expected)
                    self.assertEqual(continuum.cut_deviations(b,expected,level),
                                     tuple((d-c)%b for d in data[span-1:]))
            def cuts(x):
                return report(b, tuple(x//b**i%b for i in range(5)), b-1 if x<0 else 0)
            for d,e in product(range(b),repeat=2):
                u,v = d+b*e, (d-1)%b+b*((e-1)%b)-b*b
                self.assertEqual(cuts(u),cuts(v))
                delta = b-d if d else 1
                self.assertNotEqual(cuts(u+delta),cuts(v+delta))
            for xs in ((-1,1),(-3,4,-5,6),(b-1,)*(2*b+1),(-b,)*3):
                size = 9
                digits = lambda x: tuple(x//b**i%b for i in range(size))
                def values(x):
                    return report(b,digits(x),b-1 if x<0 else 0)
                carry = 0
                incoming = []
                for col in zip(*(digits(x) for x in xs)):
                    incoming.append(carry)
                    carry = (sum(col)+carry)//b
                self.assertEqual(carry, incoming[-1])
                diff = tuple((out-sum(terms))%b for out,*terms in
                             zip(values(sum(xs)),*(values(x) for x in xs)))
                self.assertEqual(diff,report(b,incoming,carry))

    def test_five_reports(self):
        """Use the printed deck reports and direct integer counts as independent evidence."""
        from itertools import product
        import presentation_deck_hamming_instrument as deck

        rows = list(deck.five_reports())
        expected = []
        for marks in product(range(2), repeat=5):
            addresses = tuple(options[bit] for options, bit in
                              zip(((8,9), (66,65), (70,69), (0,0), (1,1)), marks))
            a,b,c,d,e = marks
            expected.append((addresses, marks, ((a+d+e) % 2, (b+c+d+e) % 2)))
        self.assertTrue(Counter(rows) == Counter(expected),
                        "wrong joint choices at the unchanged addresses")
        page = (Path(__file__).resolve().parents[1] /
                "PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md").read_text(encoding="utf-8")
        groups = {}
        for addresses, marks, checks in rows:
            groups.setdefault(checks, []).append((addresses, marks))
            a,b,c,d,e = addresses
            if a+c == 78:
                self.assertEqual(b, 66 if checks[0] == checks[1] else 65)
                if a+b == 74 and checks[0] == checks[1]:
                    self.assertEqual(addresses, (8,66,70,0,1))
        visible_counts = []
        for checks, group in groups.items():
            diffs = Counter()
            zero = Counter()
            for (x,u),(y,v) in product(group, repeat=2):
                diffs[tuple(b-a for a,b in zip(x,y))] += 1
                if x == y:
                    zero[u == v] += 1
                    if u != v:
                        dd, de = v[3]-u[3], v[4]-u[4]
                        self.assertEqual(abs(dd*de), 1)
                        h = int(dd*de < 0)
                        self.assertEqual((u[0]^h, u[1]^u[2]^h), checks)
            self.assertEqual(zero, {True:8, False:8})
            visible_counts.append(diffs)
        self.assertEqual(len(visible_counts), 4)
        self.assertTrue(all(d == visible_counts[0] for d in visible_counts))
        signed, modular = {}, {}
        for key, group in groups.items():
            signed[key] = Counter(tuple(y-x for x,y in zip(u,v))
                                  for (_,u),(_,v) in product(group,repeat=2))
            modular[key] = Counter(tuple(x^y for x,y in zip(u,v))
                                   for (_,u),(_,v) in product(group,repeat=2))
            self.assertEqual(signed[key][0,1,1,1,1],int(key[1]==0))
        for x,y in product(groups,repeat=2):
            self.assertEqual(signed[x]==signed[y],x[1]==y[1])
            self.assertEqual(modular[x],modular[y])
        for x in ((8,66,70,0,1), (9,66,69,0,1)):
            cells = [", ".join(map(str,x))]
            for key in ((0,0),(1,1)):
                choices = sorted(str(8+u[3])+str(8+u[4]) for addr,u in groups[key] if addr==x)
                self.assertEqual(len(choices), 2)
                cells.append(" or ".join(choices))
            self.assertIn("| " + " | ".join(cells) + " |", page.splitlines())

        # Compare the formula with all oriented differences for small alphabets.
        for n in range(1,8):
            for parity in (0,1):
                words = [x for x in product((0,1), repeat=n) if sum(x)%2 == parity]
                counts = Counter(tuple(b-a for a,b in zip(x,y)) for x,y in product(words,repeat=2))
                for delta in product((-1,0,1), repeat=n):
                    free = delta.count(0)
                    ways = 0 if (n-free)%2 else (2**(free-1) if free else
                                               int(delta.count(-1)%2 == parity))
                    self.assertEqual(counts[delta], ways)
                if n >= 3 and n%2:
                    changes = [(0,)+(1,)*(n-1), (1,)*(n-1)+(0,)]
                    self.assertTrue(all(counts[c] for c in changes))
                    starts = [x for x in words if all(tuple(a+b for a,b in zip(x,c)) in words
                                                       for c in changes)]
                    self.assertEqual(starts, [] if parity else [(0,)*n])

    def test_shared_sources(self):
        import presentation_deck_hamming_instrument as deck
        cols = deck.deck_observations(expanded=True)
        fixed = ("WHO", "HOW", "WHICH")
        def report(i, residue):
            return tuple(cols[k][i] for k in fixed) + (residue,)

        sources = ("mod8", "mod9")
        index = deck.possible_sources(cols, fixed, sources)
        # Project all 144 labelled occurrences independently using division.
        expected = {(report(i, i % m), f"mod{m}", i)
                    for i in range(72) for m in (8, 9)}
        self.assertEqual({(r, k, i) for r, choices in index.items()
                          for k, group in choices.items() for i in group}, expected)
        self.assertEqual(len(index), 133)
        overlap = {r: (c["mod8"], c["mod9"]) for r, c in index.items() if len(c) == 2}
        self.assertEqual(overlap, {
            **{report(i, i): ({i}, {i}) for i in range(8)},
            report(8, 0): ({8}, {9}), report(66, 2): ({66}, {65}),
            report(70, 6): ({70}, {69})})
        records = {"a": report(8, 0), "b": report(66, 2), "c": report(70, 6)}
        joint = {"mod8": {"a": {8}, "b": {66}, "c": {70}},
                 "mod9": {"a": {9}, "b": {65}, "c": {69}}}
        self.assertEqual(deck.shared_sources(index, records), joint,
                         "misplaced address under the common modulus")
        self.assertEqual(deck.shared_sources(index, dict(reversed(records.items()))), joint)
        # Every one of the 122 possible new reports outside the intersection
        # forces its own convention even after all eleven ambiguous reports.
        eleven = {r: r for r in overlap}
        self.assertEqual(set(deck.shared_sources(index, eleven)), set(sources))
        for r in index.keys() - overlap.keys():
            self.assertEqual(set(deck.shared_sources(index, dict(eleven, extra=r))), set(index[r]))

        # Check each joint choice against link equality directly, without
        # using connected components to compute the expected assignments.
        from itertools import product
        for ab, ac, bc, abc in product((False, True), repeat=4):
            links = [link for link, use in zip(("ab", "ac", "bc", "abc"), (ab, ac, bc, abc)) if use]
            parts = deck.linked_sources(index, records, links)
            self.assertEqual(set.union(*(set(p) for p in parts)), set(records))
            self.assertEqual(sum(map(len, parts)), len(records))
            legal = {m for m in product(sources, repeat=3)
                     if all(len({dict(zip("abc", m))[i] for i in link}) == 1 for link in links)}
            actual = set()
            for choices in product(*parts.values()):
                labels = {i: k for p, k in zip(parts, choices) for i in p}
                for p, k in zip(parts, choices):
                    self.assertEqual(parts[p][k], {i: joint[k][i] for i in p})
                actual.add(tuple(labels[i] for i in "abc"))
            self.assertEqual(actual, legal, f"wrong joint choices under {links}")
            sums = {next(iter(joint[x]["a"])) + next(iter(joint[z]["c"])) for x, _, z in actual}
            self.assertEqual(sums, {78} if ac or abc or (ab and bc) else {77, 78, 79})
        with self.assertRaises(ValueError):
            deck.linked_sources(index, records, ["ax"])
        # Address zero is compatible with either modulus. Address 71 at
        # residue 8 admits only nine. Address 9 at residue 1 admits only eight.
        self.assertEqual(set(deck.shared_sources(index, dict(records, d=report(0, 0)))), set(sources))
        forced = dict(records, d=report(71, 8))
        self.assertEqual(deck.shared_sources(index, forced), {"mod9": dict(joint["mod9"], d={71})})
        self.assertEqual(deck.shared_sources(index, dict(forced, e=report(9, 1))), {})
        self.assertEqual(deck.shared_sources(index, {"missing": report(0, 8)}), {})
        small = deck.possible_sources({"p": (3, 3, 4), "q": (4, 4, 3)}, (), ("p", "q"))
        self.assertEqual(deck.shared_sources(small, {"x": (3,), "y": (3,)}),
                         {"p": {"x": {0, 1}, "y": {0, 1}}, "q": {"x": {2}, "y": {2}}})
        with self.assertRaises(ValueError):
            deck.shared_sources(index, {})
        with self.assertRaises(ValueError):
            deck.possible_sources({"p": (1,), "q": ()}, (), ("p", "q"))

    def test_assignment_counts(self):
        from itertools import product
        import presentation_deck_hamming_instrument as deck
        # Independent enumeration using the three binary parity check rows.
        words = [w for w in range(128) if all(bin(w & mask).count("1")%2==0
                                             for mask in (85,102,120))]
        self.assertEqual(len(words),16)
        assignments = {}
        for u,v in product(words,repeat=2):
            assignments.setdefault((u&v,u^v),set()).add((u,v))
        for (common,delta), expected in assignments.items():
            actual = {deck.decode(common,delta,i,coded=True) for i in range(len(expected))}
            self.assertEqual(actual,expected,f"wrong owners at XOR {delta} AND {common}")
            with self.assertRaises(ValueError):
                deck.decode(common,delta,len(expected),coded=True)
        def loads(row):
            return tuple(sum(w >> i & 1 for w in row) for i in range(7))
        counts = Counter(map(loads,product(words,repeat=3)))
        self.assertEqual(counts[(1,)*7],45)
        self.assertEqual(deck.count_assignments([words]*3,(1,)*7),45,
                         "lost a named assignment at seven unit loads")
        self.assertEqual(deck.count_assignments([range(128)]*3,(1,)*7),2187)
        self.assertEqual(deck.count_assignments([words]*3,(0,0,0,1,1,1,1)),3)
        self.assertEqual(deck.count_assignments([words]*3,(1,0,0,0,0,0,0)),0)
        self.assertEqual(deck.count_assignments([[0],words,words],(1,)*7),16)
        self.assertEqual(deck.count_assignments([[],words,words],(1,)*7),0)

    def test_shared_labels(self):
        import internal_relations_and_registry as laws
        import character_registry as registry
        from itertools import product

        def recover(rows):
            degrees = tuple(max(Counter(col).values()) for col in zip(*rows))
            labels = laws.shared_labels(rows)
            self.assertEqual(len(labels), len(rows))
            self.assertEqual(set(labels), set(range(max(degrees))))
            for i in range(2):
                seen = set()
                for row, label in zip(rows, labels):
                    key = (row[i], label)
                    self.assertNotIn(key, seen, f"ambiguous decoding in column {i+1}")
                    seen.add(key)
            return degrees

        recover((("a", 1), ("b", 2), ("a", 2), ("b", 1)))
        with self.assertRaises(ValueError):
            laws.shared_labels(())
        for counts in product(range(3), repeat=4):
            rows = tuple(edge for edge, n in zip(product(range(2), repeat=2), counts)
                         for _ in range(n))
            if rows:
                recover(rows)
        total = distinct = 0
        for name in laws.ALPHABET_SCENE_REFS:
            raw = laws.law_scene_rows(name)
            table = laws.law_output_rows(raw)
            rows = tuple((a, b) for _, a, b in table)
            records = tuple(dict.fromkeys(rows))
            total += len(rows)
            distinct += len(records)
            for family in (records, rows):
                self.assertEqual(recover(family), recover(family[::-1]))
            metrics = registry.compute_scene_metrics(laws, name)
            self.assertEqual(metrics["record_degrees"], recover(records), name)
            if name.endswith(":port_dual_transport"):
                self.assertEqual(Counter(Counter(rows).values()), {1:56,2:8,3:1})
                self.assertEqual({x for x,pair,scaled in table if (pair,scaled)==(2,(1,2))},
                                 {(1,2,1),(2,1,2)})
            if name.endswith(":quantum_context_return"):
                coords = [src[1:] for src, _, _ in table]
                self.assertEqual(len(set(coords)), 7)
                self.assertEqual([max(Counter(col).values()) for col in zip(*coords)], [5]*3)
                self.assertTrue(all(any(a == b for a,b in zip(x,y)) for x in coords for y in coords))
            if name.endswith(":thermochemical_sign"):
                self.assertEqual((len(records), recover(records), recover(rows)),
                                 (204, (3,13), (24,18)))
                self.assertEqual(max(Counter(rows).values()), 14)
                zero = Counter()
                for source, rate, sign in table:
                    if source[0] == 'thermal':
                        _, x, y, k = source
                        self.assertEqual(rate, F(k*(x-y)**2, x*y))
                        self.assertEqual(sign, (x>y)-(x<y))
                        if not rate:
                            zero[x == y, k == 0, sign] += 1
                self.assertEqual(zero, {(True, True, 0):4, (True, False, 0):8,
                                        (False, True, -1):6, (False, True, 1):6})
        self.assertEqual((len(laws.ALPHABET_SCENE_REFS),total,distinct), (33,1501,1293))

    def test_scene_parity_and_unequal_rates(self):
        from itertools import product
        import internal_relations_and_registry as laws
        classify = laws.thermal_triangle_shared_conductance
        for x,y,z,k in product(range(1,7),repeat=4):
            T = (x,y,z)
            pairs = ((0,1),(1,2),(0,2))
            rates = tuple(F(k*(T[i]-T[j])**2,T[i]*T[j]) for i,j in pairs)
            signs = tuple((T[i]>T[j])-(T[i]<T[j]) for i,j in pairs)
            got = classify(rates,signs)
            self.assertTrue(got['compatible'])
            if all(rates):
                self.assertEqual(got['branches'],(
                    dict(signs=signs,condition='fixed',conductance=k),))
            else:
                self.assertIn(dict(signs=signs,condition='positive',conductance=None),
                              got['branches'])
        self.assertFalse(classify((1,1,1))['compatible'])
        self.assertFalse(classify((1,1,4))['compatible'])
        self.assertFalse(classify((1,0,0))['compatible'])
        self.assertFalse(classify((1,2,0))['compatible'])
        self.assertEqual(classify((F(1,2),F(1,2),F(9,4)),(1,1,1))['branches'][0]['conductance'],1)
        self.assertFalse(classify((F(1,2),F(1,2),F(9,4)),(-1,1,1))['compatible'])
        self.assertTrue(classify((1,1,0),(1,-1,0))['compatible'])
        zero = classify((0,0,0))['branches']
        self.assertEqual(sum(b['condition']=='closed' for b in zero),13)
        self.assertEqual(sum(b['condition']=='positive' for b in zero),1)
        # Independent exact lifting for all nonzero single three-coordinate
        # rows, using the full residue range modulo twice a pivot.
        for a in product(range(-2,3),repeat=3):
            if not any(a):
                continue
            i = next(j for j,v in enumerate(a) if v)
            j,k = (z for z in range(3) if z != i)
            want = set()
            for x,y in product(range(2*abs(a[i])),repeat=2):
                numerator = -a[j]*x-a[k]*y
                if numerator % a[i] == 0:
                    z = [0,0,0]; z[i],z[j],z[k] = numerator//a[i],x,y
                    want.add(tuple(x%2 for x in z))
            p = laws.integer_kernel_parity((a,))
            got = {u for u in product(range(2),repeat=3)
                   if all(sum(x*y for x,y in zip(row,u))%2==0 for row in p['parity_rows'])}
            self.assertEqual(got,want)
        # Dependence among different rows must be discerned as well:
        # a+b even individually permits both odd; (r1+r2)/2 forces both even.
        out = laws.integer_kernel_parity(((1,1),(1,-1)))
        self.assertEqual(out['dimension'],0)
        self.assertEqual(out['halvings'],1)
        self.assertEqual(laws.integer_kernel_parity(((2,-2),))['parity_rows'],((1,1),))
        triangle = (('ab','a','b','G',1,1),('bc','b','c','G',1,1),
                    ('ac','a','c','H',1,1))
        p = laws.thermal_shared_rate_families('abc',triangle)['branches'][0]['group_parity']
        self.assertEqual(p['dimension'],1)
        self.assertEqual(p['parity_rows'],((0,1),))

    def test_shared_thermal_conditions(self):
        from itertools import combinations, product
        import internal_relations_and_registry as laws

        solve = laws.thermal_shared_rate_families
        triangle = (('ab','a','b','G',1,1), ('bc','b','c','G',1,1),
                    ('ac','a','c','H',1,1))
        for order in (triangle, triangle[::-1]):
            out = solve('abcd', order)
            self.assertTrue(out['compatible'])
            branch = next(b for b in out['branches'] if b['compatible'])
            self.assertEqual(branch['group_log_direction'][out['groups'].index('H')],
                             2*branch['group_log_direction'][out['groups'].index('G')])
            kg, kh = (branch['witness_conductances'][g] for g in ('G','H'))
            self.assertEqual(kh, 1/((1/kg)*(1/kg+4)))
            self.assertEqual([c['entropy_rate'] for c in branch['witness_contacts']], [1]*3)
            self.assertTrue(all(c['flux'] > 0 for c in branch['witness_contacts']))
            self.assertEqual(len(out['temperature_directions']),2)  # isolated d
        same = tuple((e,i,j,'G',rate,None) for e,i,j,g,rate,s in triangle)
        self.assertFalse(solve('abc',same)['compatible'])
        self.assertFalse(solve('a',(('aa','a','a','G',1,None),))['compatible'])
        self.assertFalse(solve('ab',(('ab','a','b','G',1,0),))['compatible'])
        empty = solve('ab',())
        self.assertTrue(empty['compatible'])
        self.assertEqual(len(empty['temperature_directions']),2)
        with self.assertRaises(ValueError):
            solve('abc',(triangle[0],('bc','b','c','G',2,1)))
        # Independent integer-height witness for one group, on every
        # simple graph of four vertices and every completion of its signs.
        edges = tuple(combinations(range(4),2))
        heights = tuple(product(range(4),repeat=4))
        for mask in range(1<<len(edges)):
            present = tuple(e for n,e in enumerate(edges) if (mask>>n)&1)
            expected = {tuple(h[i]-h[j] for i,j in present) for h in heights
                        if all(abs(h[i]-h[j]) == 1 for i,j in present)}
            out = solve(range(4),tuple((n,i,j,'G',1,None) for n,(i,j) in enumerate(present)))
            self.assertEqual({b['signs'] for b in out['branches'] if b['compatible']},expected)
        parallel = (('first','a','b','G',1,1), ('second','b','a','G',1,1))
        self.assertFalse(solve('ab',parallel)['compatible'])

    def test_thermal_bounds(self):
        from itertools import product
        import internal_relations_and_registry as laws
        triangle = (('ab','a','b',1,F(1,6)), ('bc','b','c',1,F(1,6)),
                    ('ca','c','a',0,0))
        for order in (triangle, triangle[::-1]):
            self.assertIsNone(laws.thermal_family('abc',order,conducting={'ca'}))
            family = laws.thermal_family('cba',order)
            self.assertEqual(family['shift_equations'], (None,))
            for values in ({'ab':1}, {'bc':F(5,3)}, {'bc':2,'ab':1,'ca':0}):
                b,d = laws.thermal_family('abc',order,known=values)['shift_equations'][0]
                self.assertLess(d,0)
                if 'ab' in values:
                    self.assertEqual(F(1,9)+b/3+d,0)
            for conflict in ({'ab':1,'bc':F(5,3)}, {'ca':1}, {'ab':0}, {'bc':F(1,3)}):
                self.assertIsNone(laws.thermal_family('abc',order,known=conflict))
            # Without a current reading the third edge may conduct.
            self.assertIsNotNone(laws.thermal_family('abc',triangle[:2],known={'ab':1,'bc':2}))
            replay = laws.thermal_exchange_relation({'a':3,'b':2,'c':F(3,2)},
                                                  (('ca','c','a',1),))
            self.assertEqual(replay['contacts'][0]['flux'],F(-3,2))
            self.assertEqual(family['offsets'],({'a':0, 'b':F(1,6), 'c':F(1,3)},))
            for shift in (F(1,6), F(1,2), F(7)):
                temps = {i:1/(offset+shift) for i,offset in family['offsets'][0].items()}
                contacts = [(e,i,j,J/(temps[i]-temps[j]) if J else 0) for e,i,j,J,S in order]
                replay = laws.thermal_exchange_relation(temps,contacts)
                self.assertEqual([(row['address'],row['flux'],row['entropy_rate'])
                                  for row in replay['contacts']],[(e,J,S) for e,i,j,J,S in order])
        self.assertIsNone(laws.thermal_family('ab',(('e','a','b',0,1),)))
        self.assertIsNone(laws.thermal_family('ab',(('e','a','b',1,0),)))
        self.assertEqual(len(laws.thermal_family('abc',triangle[2:])['offsets']),3)
        self.assertEqual(len(laws.thermal_family('abc',triangle[2:],conducting={'ca'})['offsets']),2)
        for x,y,k,j in ((2,3,1,-1),(3,4,2,-2),(3,6,F(1,3),-1)):
            result = laws.thermal_exchange_relation({'x':x,'y':y},(('e','x','y',k),))
            self.assertEqual(result['entropy_rate'],F(1,6))
            self.assertEqual(result['contacts'][0]['flux'],j)
            self.assertEqual(F(1,y)-F(1,x),F(1,6)/j)
        for t in (F(1,2), F(1,7), F(1,53)):
            for bridge in (t, 0):
                edges = (('ab','a','b',1), ('bc','b','c',t**3),
                         ('ad','a','d',t), ('dc','d','c',bridge), ('ac','a','c',0))
                for order in (edges, edges[::-1]):
                    out = laws.thermal_bounds('abcd', order, {'a':1, 'c':1+t})
                    cost = t**(3 if bridge else 5)/(1+t)
                    self.assertEqual(out['costs'], {frozenset('ac'):cost},
                                     f"alternate path at t={t}, bridge={bridge}")
                    self.assertEqual(out['lower'], cost/(3*(1+t)))
                    self.assertLessEqual(out['upper'], 4*cost)
                    self.assertEqual(len(out['witness']['contacts']),5)
        # Every combination of four independently present contacts, including
        # a parallel edge. Compare with all paths through the middle site.
        for p,q,r,s in product(range(3), repeat=4):
            edges = ((0,0,1,p),(1,1,2,q),(2,0,2,r),(3,1,0,s))
            for fixed in ({}, {0:1}, {0:1,2:4}, {0:1,1:2,2:4}):
                out = laws.thermal_bounds(range(3),edges,fixed)
                x,y,z = out['witness']['temperatures']
                self.assertTrue(all((x,y,z)[i]==v for i,v in fixed.items()))
                rate = (p+s)*(x-y)**2/(x*y)+q*(y-z)**2/(y*z)+r*(x-z)**2/(x*z)
                self.assertEqual(out['upper'],rate)
                self.assertLessEqual(out['lower'],rate)
                self.assertLessEqual(rate,4*max(out['costs'].values(),default=0))
                if len(fixed)==2:
                    w = max(r, min(max(p,s), q))
                    self.assertEqual(out['costs'].get(frozenset((0,2)),0), F(9*w,4))
                    # At y=2 this is a competing admissible extension.
                    self.assertLessEqual(out['lower'],F(p+s+q,2)+F(9*r,4))

    def test_current_inventory(self):
        import tempfile
        import character_registry as registry
        import internal_relations_and_registry as laws
        registry.current_inventory()
        # Native order: role, inscription, code point, parity, flags, case.
        # Compare actual partitions, without choosing representatives.
        def classes(rows, columns):
            cells = {}
            for occurrence, readings in rows:
                key = tuple(readings[i] for i in columns)
                cells.setdefault(key, set()).add(occurrence)
            return {frozenset(cell) for cell in cells.values()}

        alphabet = tuple(laws.glyph_multiplex_rows())
        self.assertEqual(len(alphabet), 117)
        for occurrence, readings in alphabet:
            self.assertEqual(readings[3], occurrence[1] % 2)
        signatures = {
            frozenset(i for i in range(6) if a[i] != b[i])
            for _, a in alphabet for _, b in alphabet if a != b
        }
        minima = {s for s in signatures if not any(t < s for t in signatures)}
        self.assertEqual(minima, {frozenset((1, 2, 4)), frozenset((0, 1, 2, 5))})
        repeated = tuple(laws.glyph_multiplex_rows(
            (("S", 83, "LAT-S", "Latin", "upper", "S"),)))
        self.assertEqual(len(repeated), 118, "lost the repeated S")
        self.assertEqual(repeated[-1], (("S", 83, "occurrence", 1), dict(alphabet)["S", 83]))
        for rows in (alphabet, repeated):
            full = classes(rows, range(6))
            self.assertEqual(len(full), 117)
            self.assertEqual(sum(map(len, full)), len(rows))
            self.assertEqual(classes(rows, (0, 3)), classes(rows, (5,)))
            self.assertEqual(classes(rows, (5, 4)), full)
            self.assertEqual(len({(v[5], v[4][3]) for _, v in rows}), 117)
            for mask in range(64):
                chosen = {i for i in range(6) if mask & (1 << i)}
                self.assertEqual(classes(rows, chosen) == full,
                                 all(chosen & s for s in minima), mask)
        switched = [(x, v[:3] + (1-v[3],) + v[4:]) if x[1] in (962, 963)
                    else (x, v) for x, v in alphabet]
        self.assertEqual(Counter(v[3] for _, v in switched),
                         Counter(v[3] for _, v in alphabet))
        self.assertEqual(len(classes(switched, (0, 3))), 67)
        self.assertEqual(Counter(map(len, classes(switched, (0, 3)))),
                         Counter(map(len, classes(alphabet, (0, 3)))))
        self.assertNotEqual(classes(switched, (0, 3)), classes(switched, (5,)))
        extended = []
        for x, v in alphabet:
            check = laws.hamming7_syndrome(x[1] % 128)
            expected = sum(1 << j for j, m in enumerate((85, 102, 120))
                           if bin(x[1] & m).count("1") % 2)
            self.assertEqual(check, expected, x)
            extended.append((x, v + (check,)))
        complete = classes(extended, range(7))
        self.assertEqual(complete, classes(alphabet, range(6)))
        sufficient = {mask for mask in range(128)
                      if classes(extended, {i for i in range(7) if mask & (1 << i)}) == complete}
        self.assertEqual(len(sufficient), 113)
        self.assertEqual({m for m in sufficient if not any(
            m != n and m & n == n for n in sufficient)}, {2, 4, 17, 48, 73, 96})
        self.assertEqual({mask for mask in range(8) if len({
            (v[0], v[3], bin(mask & v[6]).count("1") % 2)
            for _, v in extended}) == 117}, {3, 5})
        scene = registry.DOSSIERS_ROOT/"CONCEPTS/SCENE_DOSSIER.md"
        self.assertIn("All 54 retain", scene.read_text(encoding="utf-8"))
        # Compare the whole native record at every occurrence. The builder
        # instead reads the declared local columns and counts record classes.
        totals = Counter()
        mixed = 0
        for name in laws.ALPHABET_SCENE_REFS:
            raw = tuple(laws.law_scene_rows(name))
            sizes = [sum(other[1:]==row[1:] for other in raw) for row in raw]
            totals.update(sizes)
            self.assertEqual(min(sizes),1,name)
            mixed += min(sizes)==1<max(sizes)
            if name == "interaction_constitution:passive_storage_balance":
                energies = Counter()
                codes = set()
                for (q, p), (energy, (v, w), rate, momentum) in raw:
                    self.assertEqual((energy, rate, momentum), (F(q*q+p*p, 2), -p*p, p))
                    self.assertEqual((-v-w, v), (q, p))
                    energies[energy] += 1
                    codes.add((energy, q < 0, p < 0, abs(q) > abs(p)))
                self.assertEqual(len(codes), 25)
                self.assertEqual(energies, {0:1, F(1,2):4, 1:4, 2:4, F(5,2):8, 4:4})
                self.assertEqual({w for _, (_, (_, w), rate, _) in raw if rate == 0},
                                 {-2, -1, 0, 1, 2})
            if name=="magnetic:sensor_law_not_storage_law":
                records = dict(raw)
                for offset in (0,5):
                    for a in (1,2):
                        self.assertEqual(records["sensor",0,a,offset],(0,offset))
                        self.assertEqual(records["sensor",1,a,offset],
                                         (a+1,offset+F(a,2)+F(3,4)))
                        law = (((2,),F(a,2)),((4,),F(1,4)))
                        for i in range(-2,3):
                            for di in (0,-2,3):
                                rec = laws.polynomial_storage_relation(
                                    (i,),law,offset,((di,),(((2,),F(5,2)),),-7))
                                self.assertEqual(rec["flux_variation"],
                                                 ((a+3*i*i)*di+5*i,))
                                self.assertEqual(rec["energy_variation"],
                                                 (a*i+3*i**3)*di+F(5*i*i,2)-7)
                                self.assertEqual(rec["coenergy_variation"],
                                                 (a*i+i**3)*di+F(5*i*i,2)+7)
        self.assertEqual((len(laws.ALPHABET_SCENE_REFS),mixed),(33,11))
        self.assertEqual(totals,{1:1205,2:114,3:24,4:56,6:12,8:16,12:12,14:14,16:48})
        ledger = registry.DOSSIERS_ROOT/"CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md"
        self.assertIn("1,501 occurrences occupy 1,293",ledger.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            a,b,c = (root/name for name in ("a.md","b.md","c.md"))
            a.write_text("[B](b.md) [B again](b.md#x)",encoding="utf-8")
            b.write_text("[A](a.md) [C](c.md)",encoding="utf-8")
            c.write_text("",encoding="utf-8")
            with patch.object(registry,"DOSSIERS_ROOT",root):
                first = registry.link_readings([a,b,c])
                b.write_text("[A](a.md)",encoding="utf-8")
                c.write_text("[B](b.md)",encoding="utf-8")
                last = registry.link_readings([c,b,a])
            self.assertEqual(first.pop("one_way_inline_links"),[["b.md","c.md"]])
            self.assertEqual(last.pop("one_way_inline_links"),[["c.md","b.md"]])
            self.assertEqual(first,last)
            self.assertEqual(first["mutual_inline_link_pairs"],1)
            self.assertEqual(first["inline_link_directions"],3)

    def test_compatible_references(self):
        from internal_relations_and_registry import hamming7_return
        page = (Path(__file__).resolve().parents[1] / "RESIDUAL/RESIDUAL_DOSSIER.md").read_text(encoding="utf8")
        for marker in ("Three distinct complements", "Q^2(x)=Q(x)-s(0)",
                       "what-if-the-recording-reference-moves", "22}{7}", "u(h)-u(r)"):
            self.assertIn(marker, page)
        for w in range(128):
            c,s,e = hamming7_return(w)
            self.assertEqual(hamming7_return(w^127),(c^127,s,e))
            self.assertEqual((c^e,hamming7_return(e)[0],hamming7_return(c)[2]),(w,0,0))
        for n in range(1,16):
            c,t = string.build_c_matrix(n),string.build_t_matrix(n)
            for r in range(n):
                self.assertEqual(sum(t[r]),0)
                for h in range(n):
                    self.assertEqual(c[r][h]-c[h][r],h-r)
                    self.assertEqual(t[r][h]-t[h][r],(h-r)*(n-h-r))

        # One complete round trip with actual squared-force increment 5.
        a,b = F(2),F(3,4)
        self.assertEqual(2*F(120,97)*(a*a+a*b+b*b)/3,3**2-2**2)
        heat = string.initial_heat_square
        self.assertEqual(heat(a,b,0,5),(4,4))
        self.assertEqual(2*F(3,2)*(1-F(1,2)+F(1,4))/3,F(3,4))
        self.assertEqual(heat(1,-F(1,2),0,F(3,4)),(F(1,4),)*2,
                         "reversal across heating")
        self.assertEqual(heat(0,0,0,1),(0,None))
        self.assertIsNone(heat(0,1,0,1))
        self.assertEqual(heat(1,0,F(2,3),1),(F(1,3),)*2)
        self.assertIsNone(heat(1,0,1,2))
        self.assertIsNone(heat(1,1,0,1))
        self.assertIsNone(heat(1,-1,0,0))
        self.assertIsNone(heat(2,F(3,4),4,9))  # excluded boundary z=0
        for j in range(1,12):
            for k in range(j,15):
                x0,y0 = F(j,3),F(k,3)
                p = x0*x0/5
                q = p+y0*y0-x0*x0
                for v in (-2,1,3):
                    # F_t=x0 V_t and the fixed-end return sets A_u=-B_t.
                    start = x0*v
                    finish = y0*(x0-1)*v/(1+y0)
                    lo,hi = heat(start,finish,p,q,20)
                    self.assertTrue(lo<=x0*x0-p<=hi)
                    self.assertLessEqual(hi-lo,F(1,2**20))
        first = ([7,7,None,None],[None,None,3,3],1,2)
        x,y = F(35,4),F(29,4)
        last = ([x,None,x,None],[None,y,None,y],F(1,4),3)
        contacts = {0:first,1:last}
        edges = [(0,1,i) for i in range(4)]
        solve = string.reference_levels
        zs = [1]*4
        self.assertEqual(len(solve(contacts,[],zs)[1]),2)
        point,changes = solve(contacts,edges,zs)
        self.assertEqual(changes,(),"return directions fix both levels")
        self.assertEqual((point[0,None],point[1,None]),(5,8))
        for i in range(4):
            self.assertEqual((point[0,i],point[1,i]),(a,b))
        self.assertEqual(solve({1:last,0:first},edges[::-1],zs),(point,()))
        same = ([x,x,None,None],[None,None,y,y],F(1,4),3)
        free,basis = solve({0:first,1:same},edges,zs)
        self.assertEqual(len(basis),1)
        self.assertEqual(free[1,None]-free[0,None],3)
        for t in (0,1):
            h = basis[0][t,None]
            self.assertNotEqual(h,0)
            self.assertEqual(h,basis[0][0,None])
            self.assertEqual([basis[0][t,i] for i in range(4)],[-h,-h,h,h])
        changed = ([8,6,None,None],*first[1:])
        self.assertIsNone(solve({0:changed,1:last},edges,zs))
        # No reported amplitude on branch 3 at the second contact.
        missing = ([x,None,None,None],*last[1:])
        self.assertEqual(solve({0:first,1:missing},edges,zs),(point,()))
        without_speeds = {t:(xx,yy,None,d) for t,(xx,yy,v,d) in contacts.items()}
        self.assertEqual(solve(without_speeds,edges,zs),(point,()))
        # Neither speed is supplied. The later branch is completely unread.
        # f0=2, V0=1. Its return requires 2-f1=1+f1/3.
        unseen = {0:([5],[1],None,2),1:([None],[None],None,3)}
        self.assertEqual(len(solve(unseen,[],[2])[1]),2)
        solution,changes = solve(unseen,[(0,1,0)],[2])
        self.assertEqual((solution[0,0],solution[1,0]),(2,F(3,4)))
        self.assertEqual(len(changes),1)
        self.assertEqual((changes[0][1,None],changes[0][1,0]),(1,0))
        self.assertIsNone(solve({**unseen,1:([None],[None],0,3)},[(0,1,0)],[2]))
        self.assertIsNone(solve(unseen,[(0,0,0)],[2]))  # self-return would require 2 V0 = 0

    def test_heated_contact(self):
        from itertools import product
        # No branch has both channels. At any level m the forces are
        # (2-m,2-m,m). The weighted mean is one at every m.
        x,y = ((2,),(2,),None),(None,None,(0,))
        report = string.relative_forces(x,y,[1,2,3])
        self.assertIsNone(report["level"])
        self.assertEqual(report["directions"],{"level":(-1,-1,1)})
        self.assertEqual(report["weights"],{"level":0})
        self.assertEqual(report["mean"],(1,),"no observed midpoint")
        for m in (-7,0,1,2,10):
            values = tuple(p[0]+m*s for p,s in zip(report["terms"],(-1,-1,1)))
            self.assertEqual(values,(2-m,2-m,m))
            self.assertEqual(sum((i+1)*v for i,v in enumerate(values)),6)
        changed = string.relative_forces(x,y,[1,3,2])
        self.assertIsNone(changed["mean"])
        self.assertEqual(changed["intercept"],(F(4,3),))
        self.assertEqual(changed["weights"],{"level":-F(1,3)})
        self.assertIsNone(string.relative_forces(x,[None]*3,[1,2,3])["mean"])
        with self.assertRaisesRegex(ValueError,"midpoints"):
            string.relative_forces([(1,),(1,0,1)],[(1,),(1,)],[1,1])
        # Reference drift 7-3r² and varying physical rate. A common
        # shift vanishes even when the instrument never sees a full branch.
        u,v = (9,1,-3),(7,-1,-3)
        rows = [(1,[u,u,None],[None,None,v],(F(1,2),1))]
        result = string.relative_heat(rows,[1,2,3])
        self.assertEqual(result,((1,(0,F(1,2),F(1,2)),(0,1,2,F(5,3),F(1,2))),),
                         "moving reference inside the span")
        split = [(F(1,3),[u,u,u],[v,v,v],(F(1,2),1))]+rows
        self.assertEqual(string.relative_heat(split,[1,2,3])[-1],result[0])
        with self.assertRaisesRegex(ValueError,"unresolved"):
            string.relative_heat(rows,[1,3,2])
        # Each of the 4^n patterns. With no complete branch, a common
        # level is free. Its coefficient is the signed impedance imbalance.
        for n in range(1,7):
            zs = tuple(range(1,n+1))
            for mask in product(range(4),repeat=n):
                xx = [(5+i,) if b&1 else None for i,b in enumerate(mask)]
                yy = [(5-i,) if b&2 else None for i,b in enumerate(mask)]
                rec = string.relative_forces(xx,yy,zs)
                balanced = sum(z for z,b in zip(zs,mask) if b==1)*2==sum(zs)
                known = 0 not in mask and (3 in mask or balanced)
                expected = F(sum(z*i for i,z in enumerate(zs)),sum(zs))
                self.assertEqual(rec["mean"],(expected,) if known else None,mask)

        # Weighted mean 1-r, with a clock that speeds up within the span.
        waves = ((2,-1),(2,-1),(0,-1))
        clock = (F(1,2),1)
        start = F(1,2)
        record = [(1,waves,clock)]
        ((_,q,(lo,hi)),) = string.heated_junction(record,[1,2,3],start)
        self.assertEqual(q,(0,F(1,2),0,F(-1,2),F(1,4)),"heat from simultaneous waves")
        # Check the inferred endpoint via logarithms independent of the
        # rational series. The integral crosses a match with nonzero
        # mean echo, excluding continuous bounded motion for this record.
        from decimal import Decimal, localcontext
        with localcontext() as ctx:
            ctx.prec = 60
            def residual(d):
                x = Decimal(d.numerator)/d.denominator
                return (2*x).ln()+(x-Decimal('0.5'))*((x+Decimal('0.5'))/2-2)-Decimal('0.25')
            self.assertLess(residual(lo),0)
            self.assertGreater(residual(hi),0)
        self.assertGreater(lo,1)
        self.assertLess(hi-lo,F(1,10**12))
        split = [(F(1,3),waves,clock)]+record
        self.assertEqual(string.heated_junction(split,[1,2,3],start)[-1],(1,q,(lo,hi)))
        # A realizable departure from a match: mean echo -r, constant
        # clock, G(d)-G(1)=r^3/3, hence d-1 ~ r and V -> 1.
        moving = ((1,-1),(1,-1),(-1,-1))
        ((_,q,(lo,hi)),) = string.heated_junction([(1,moving,(1,))],[1,2,3],1)
        self.assertEqual(q,(0,0,0,F(1,3)))
        self.assertTrue(2 < lo < hi < 3)
        self.assertLess(hi-lo,F(1,10**12))
        # Distinct waves cancel. Averaging branch powers invents heating.
        balanced = [(1,((1,),(1,),(-1,)),clock)]
        self.assertEqual(string.heated_junction(balanced,[1,2,3],1),((1,(0,),(1,1)),))
        with self.assertRaises(ValueError):
            string.heated_junction(balanced,[1,2],1)
        self.assertIsNone(string.match_departure(balanced[0][1],[1,2,3],clock))
        with self.assertRaises(ValueError):
            string.match_departure(waves,[1,2,3],clock)
        with self.assertRaises(ValueError):
            string.match_departure(moving,[1,2,3],(0,1))
        # V=2 at the match implies d'=4 and mean echo rate -8.
        # In the new coordinate dt/dr=1+2r, the same departure at
        # r=1/2 has slope -16. Each branch can have another slope.
        # Weighted offsets from the mean must sum to zero at the match.
        shifted = ((9,-16),(18,-32),(1,-F(16,3)))
        self.assertEqual(string.match_departure(shifted,[1,2,3],(1,2),F(1,2)),
                         (0,8),"signed departure on the contact clock")
        self.assertEqual(string.match_departure([(0,-8)],[1],(1,)),(0,8))
        self.assertEqual(string.match_departure([(0,8)],[1],(1,)),(0,-8))
        # V(t)=3t gives log d=3t^3, hence B starts at -9t^4.
        self.assertEqual(string.match_departure([(0,0,0,0,-144)],[1],(2,1)),(1,27))
        self.assertEqual(string.match_departure([(0,0,3)],[1],(1,)),(F(1,3),-5))

        # Same squared wave at every tick. Only the crossing admits a
        # continuous velocity at this heat. A cusp would reverse it instantly.
        half = F(1,2)
        down = (half,-1)
        up = (-half,1)
        cross = [(1,[down],(1,))]
        cusp = [(half,[down],(1,)),(1,[up],(1,))]
        self.assertEqual(string.thermal_match(cross,[1],half),(F(1,24),1))
        self.assertIsNone(string.thermal_match(cusp,[1],half),
                          "incompatible velocity at equal power")
        self.assertIsNone(string.thermal_match(cross,[1],F(1,3)))
        self.assertEqual(string.thermal_match([(1,moving,(1,))],[1,2,3],0),(0,1))
        self.assertEqual(string.thermal_match(balanced,[1,2,3],half),(0,0))
        # With dt/dr doubled on the right, the tick slope must double.
        retimed = [cusp[0],(1,[(1,-2)],(2,))]
        self.assertEqual(string.thermal_match(retimed,[1],half),(F(1,24),1))
        self.assertIsNone(string.thermal_match([cusp[0],(1,[down],(2,))],[1],half))
        # At a match inside a plateau the distant edges both matter.
        flat = (F(3,4),[(0,)],(1,))
        enter = (half,[(F(1,4),-1,1)],(1,))
        leave = (1,[(F(9,16),-F(3,2),1)],(1,))
        mid = F(5,8)
        self.assertEqual(string.thermal_match([enter,flat,leave],[1],mid),(F(1,160),0))
        self.assertIsNone(string.thermal_match([cusp[0],flat,leave],[1],mid))
        self.assertIsNone(string.thermal_match([enter,flat,(1,[(-F(3,4),1)],(1,))],[1],mid))
        with self.assertRaises(ValueError):
            string.thermal_match([(half,[(1,),(-1,)],(1,)),(1,[(-1,),(1,)],(1,))],[1,1],half)

        # Equal heat gains, unequal durations. Accumulate each integral
        # from the heat entering that pulse, without constructing roots.
        self.assertEqual(string.thermal_gap(2,1),((4,F(1,2)),(9,-F(1,3)),(1,1)))
        for r in (F(3,2),2,3):
            for order in (0,1,2,5,10,12):
                pulses = string.thermal_gap(r,order)
                self.assertEqual(len(pulses),order+2)
                heat = F(1)
                sums = [F(0)]*(order+2)
                for duration,gain in pulses:
                    self.assertGreater(duration,0)
                    self.assertEqual(duration*gain**2,1)
                    for j in range(len(sums)):
                        sums[j] += heat**j*duration*gain
                    heat *= r
                self.assertEqual(sums[:-1],[0]*(order+1),
                                 f"heat at each pulse r={r} order={order}")
                self.assertGreater(sums[-1],0)
        with self.assertRaises(ValueError):
            string.thermal_gap(1,2)

    def test_offset_incidence(self):
        from itertools import combinations_with_replacement
        def check(q,items):
            def step(x):
                return (3*x+q)//2 if x%2 else x//2
            arrivals = list(map(step,items))
            shifts = [x-y for x,y in zip(items,arrivals)]
            g = Counter(arrivals)
            g.subtract(items)
            c = Counter(shifts)
            c.update(g)
            c.pop(0,None)
            expected = dict(Counter(x for x in items if x!=step(x)))
            self.assertEqual(collatz.recover_odd_offset_starts(dict(c),dict(g),q),
                             expected,"offset incidence at the original integers")
            if q==1:
                self.assertEqual(collatz.recover_moving_starts(dict(c),dict(g)),expected)
            return Counter(shifts),Counter(y-step(y) for y in arrivals),g
        even = check(13,[-8,-2,-6])
        odd = check(13,[-5,-11,-7])
        self.assertEqual(even[:2],odd[:2])
        self.assertNotEqual(even[2],odd[2])
        for q in range(-15,16,2):
            for items in combinations_with_replacement(range(-4,5),3):
                check(q,items)
            check(q,[0,-q,q,2*q,0,-q,2*q,q])
        with self.assertRaisesRegex(ValueError,"original integers"):
            collatz.recover_odd_offset_starts({1:1}, {}, 13)
        with self.assertRaises(ValueError):
            collatz.recover_odd_offset_starts({}, {}, 2)

    def test_unordered_steps(self):
        from itertools import combinations_with_replacement
        def check(inputs):
            steps = [(u, (3*u+1)//2 if u%2 else u//2) for u in inputs]
            bound = max([1]+[abs(n) for u,v in steps for n in (u,v,u-v)])
            width = 2*bound+1
            def crossings(t):
                return sum((v-t)//width-(u-t)//width for u,v in steps)
            cuts = [crossings(t) for t in range(-bound,bound+2)]
            g = {i-bound:a-b for i,(a,b) in enumerate(zip(cuts,cuts[1:])) if a!=b}
            def carry(d,m):
                return sum(((d*v)%m+(d*(u-v))%m)//m for u,v in steps)
            incidence = decimal_check.recover_signed_incidence(carry,bound)
            got = collatz.recover_moving_starts(incidence,g)
            self.assertEqual(got,dict(Counter(u for u,v in steps if u!=v)),
                             "unordered starts from crossings and carries")
            return got
        self.assertEqual(check([2,1]),{1:1,2:1})
        self.assertEqual(check([-1,0,0,-1]),{})
        check([2,1,-10,-7,-5]*3+[-1,0])
        check([7,11,17,26,13,20,10,5,8,4,2,1][::-1])
        check([10,-11,-6,5,10,-6,1,-2])
        for size in range(5):
            for row in combinations_with_replacement(range(-6,7),size):
                check(row)
        transfers = [-3,1,-2,-3,4,2,3,-2]
        starts = [-6,-3,3,5,8,-5,6,3]
        arrivals = [-3,-4,5,8,4,-7,3,5]
        self.assertEqual(sum(transfers),0)
        self.assertEqual([collatz.step_collatz(x) for x in starts],arrivals)
        self.assertEqual([x-y for x,y in zip(starts,arrivals)],transfers)
        self.assertEqual([y-collatz.step_collatz(y) for y in arrivals],
                         transfers[1:]+transfers[:1])
        self.assertNotEqual(Counter(starts),Counter(arrivals))
        check(starts)
        with self.assertRaisesRegex(ValueError,"original integers"):
            collatz.recover_moving_starts(dict(Counter(transfers)),{})
        for bad in ({0:1},{1:-1},{5:1,-5:1},{3:1.5}):
            with self.assertRaises(ValueError):
                collatz.recover_moving_starts(bad,{})

    def test_signed_incidence(self):
        from itertools import combinations_with_replacement
        inverse = decimal_check.recover_signed_incidence
        def run(sums,bound):
            actual = Counter()
            seen = Counter()
            for inputs in sums:
                actual.update(inputs)
                actual[sum(inputs)] -= 1
            def observe(d,m):
                seen[d,m] += 1
                return sum(sum(d*n%m for n in inputs)//m for inputs in sums)
            result = inverse(observe,bound)
            self.assertEqual(result,{n:c for n,c in actual.items() if n and c},
                             "signed incidences at shared boundaries")
            expected = Counter((2*bound+i,2*bound*q)
                for q in range(2,bound+1) for i in (0,1))
            expected[1,2*bound] += 1
            self.assertEqual(seen,expected)
            self.assertEqual(sum(seen.values()),2*bound-1)
            return result
        self.assertEqual(run([(3,-3,5)],8),run([(3,-3,8)],8))
        self.assertEqual(run([(1,3),(4,5)],9),run([(3,5),(1,8)],9))
        run([(1,3),(4,5),(4,-7),(0,0,0)],9)
        for walk in ((2,1,2),(0,0),(-1,-1),(-5,-7,-10,-5),
                     (7,11,17,26,13,20,10,5,8,4,2,1,2,7)):
            # The last walk closes by an added step, not a Collatz claim.
            steps = [(v,u-v) for u,v in zip(walk,walk[1:])]
            transfers = [h for _,h in steps]
            expected = Counter(h for h in transfers if h)
            self.assertEqual(run(steps,26),dict(expected))
            for width in range(2,31):
                def measured(d):
                    return sum(((d*v)%width+(d*h)%width)//width for v,h in steps)
                for d in (1,2,3,5,11):
                    self.assertEqual(measured(d)+measured(-d),
                                     sum(d*h%width!=0 for h in transfers))
                if width>max(map(abs,transfers)):
                    self.assertEqual(measured(1),sum(h<0 for h in transfers))
                    self.assertEqual(measured(-1),sum(h>0 for h in transfers))
        for k in range(5):
            for row in combinations_with_replacement(range(-3,4),k):
                run([row],12)
        with self.assertRaises(ValueError):
            inverse(lambda d,m: None if d==4 else 0,2)
        with self.assertRaises(ValueError):
            inverse(lambda d,m: -1,1)
        for bound in range(1,18):
            basis = [(1,-1)]+[(s,s*(j-1)) for j in range(2,bound+1) for s in (1,-1)]
            for row in basis:
                run([row],bound)
            run(basis*3,bound)
            # Any signed equality, with one balancing coefficient at 1.
            coeff = {n:(-1)**abs(n)*(n+2) for n in range(-bound,bound+1) if n and n!=1}
            coeff[1] = -sum(n*c for n,c in coeff.items())
            def measurement(d,m):
                v = sum(c*(d*n%m) for n,c in coeff.items())
                self.assertEqual(v%m,0)
                return v//m
            expected = {n:c for n,c in coeff.items() if c}
            self.assertEqual(inverse(measurement,bound,signed=True),expected)
            opposite = inverse(lambda d,m:-measurement(d,m),bound,signed=True)
            self.assertEqual(opposite,{n:-c for n,c in expected.items()})

        # Every single omitted query permits a different balanced relation.
        bound = 8
        queries = [(1,2*bound)]+[(2*bound+i,2*bound*q)
                                 for q in range(2,bound+1) for i in (0,1)]
        for missing in queries:
            coeff = inverse(lambda d,m:int((d,m)==missing),bound,signed=True)
            self.assertTrue(coeff)
            for d,m in queries:
                self.assertEqual(sum(c*(d*n%m) for n,c in coeff.items()),
                                 m*int((d,m)==missing))



    def test_signed_substitution(self):
        from itertools import zip_longest
        profile = decimal_check.substitution_carries
        b = (2,3,3,0,1,1,0,0,0,0)
        c = (1,2,2,0,2,2,1,0,0,0)
        d = (0,1,1,0,3,3,2,0,0,0)
        for scale,base in ((0,2),(1,1),(True,2),(3,2.5)):
            with self.assertRaises(ValueError):
                profile(scale,base)
        for base in range(2,25):
            examples = {2:(3,53,1),3:(1,5,14),4:(3,1,2)}.get(base,((base+2)//3,1,(base+1)//2))
            for scale in sorted(set(range(1,80)) | {n*base**4 for n in examples}):
                reported = profile(scale,base)
                digits,n = [],scale
                while n:
                    n,digit=divmod(n,base)
                    digits.append(digit)
                self.assertEqual(all(not any(row) for row in reported.values()),3*max(digits)<base)
                actual = {}
                for i in range(10):
                    # Different surroundings at every address, with propagated carries.
                    common = [i*scale, base**3-1, 2*i+1]
                    def add(u,v):
                        return decimal_check.column_carries(common+[u[i]*scale,v[i]*scale],base)
                    for j,(left,right) in enumerate(zip_longest(add(b,d),add(c,c),fillvalue=0),1):
                        width = base**j
                        if width<=3*scale:
                            actual.setdefault(width,[]).append(left-right)
                        else:
                            self.assertEqual(left,right)
                self.assertEqual(reported,{w:tuple(row) for w,row in actual.items()},
                                 f"misplaced change at scale {scale} base {base}")
            for expected,n in zip((-1,0,1),examples):
                net=sum(sum(row) for row in profile(n*base**4,base).values())
                self.assertEqual((net>0)-(net<0),expected)
        self.assertEqual(list(map(sum,profile(53,2).values())),[2,0,2,0,2,-2,-4])

    def test_vacancy_and_carry(self):
        from itertools import product
        carries = decimal_check.column_carries
        self.assertEqual(carries((1,)*8,2),(4,2,1,0),"propagated carry at eight")
        self.assertEqual(carries((0,3),2),carries((1,2),2))
        for base in range(2,13):
            def weight(n):
                return 0 if n==0 else n%base+weight(n//base)
            for row in product(range(6),repeat=4):
                counts = carries(row,base)
                total = sum(row)
                extra = sum(weight(n)-1 for n in row if n)
                self.assertEqual(row.count(0)+(base-1)*sum(counts),4-weight(total)+extra)
                for i,count in enumerate(counts,1):
                    # Count whole powers reached by the low parts directly.
                    m = base**i
                    self.assertEqual(count,sum(n%m for n in row)//m)
        for k in range(1,7):
            margins = [Counter(),Counter()]
            possible = {}
            for names in product("ABCD",repeat=k):
                a = 2*names.count("B")+names.count("C")
                b = 2*names.count("D")+names.count("C")
                vacant = sum(n in "AD" for n in names)
                for i in range(k):
                    margins[vacant%2][i,names[:i]+names[i+1:]] += 1
                key = a,b,vacant
                counts = tuple(names.count(n) for n in "ABCD")
                self.assertEqual(possible.setdefault(key,counts),counts)
                c0 = carries([dict(A=0,B=2,C=1,D=0)[n] for n in names],2)
                self.assertEqual(vacant+next(iter(c0),0),k-(a+1)//2)
            self.assertEqual(margins[0],margins[1])
            self.assertEqual(len(margins[0]),k*4**(k-1))
            if k==2:
                self.assertEqual(possible[2,2,1],(0,1,0,1))
                self.assertEqual(possible[2,2,0],(0,0,2,0))
            if k==4:
                self.assertEqual(possible[4,4,2],(0,2,0,2))
                self.assertEqual(possible[4,4,0],(0,0,4,0))

    def test_relative_dilation(self):
        # Keep actual events fixed across changes to one recurrence period.
        # Each returned schedule becomes the next reference, even across a reversal.
        for scale in (F(1), F(1,2), F(7,3)):
            for change in (1, 2):
                expected = (F(0),)*8
                previous = None
                for step, tick in enumerate((0, 3, 5, 10)):
                    periods = (F(3,2)*change,) + (F(3,2),)*7
                    arrivals = tuple(tick+r for r in (F(-1,2),F(1,2),0,-3,3,-1,1,0))
                    # Local clock origins and rates differ. Periods have no origin.
                    rates = tuple(scale*(i+1) for i in range(8))
                    def times(xs):
                        return tuple(x*k-i for i,(x,k) in enumerate(zip(xs,rates)))
                    inputs = times(expected) if previous is None else previous
                    self.assertEqual(inputs, times(expected))
                    result = timing.retime_window8(times(arrivals), inputs,
                              tuple(k*p for k,p in zip(rates, periods)), section=step)
                    expected_next = tuple(a+p for a,p in zip(arrivals,periods))
                    self.assertEqual(result["untime_next"], times(expected_next),
                                     f"continuation scale={scale} period={change} event={step}")
                    mask = 0
                    for i,(a,e,p,k) in enumerate(zip(arrivals,expected,periods,rates)):
                        delta = a-e
                        q,u = result["cycles_and_phase"][i]
                        self.assertEqual(q*p+u/k, delta)
                        self.assertTrue(0 <= u < k*p)
                        self.assertEqual(result["residual"][i], k*delta)
                        mask |= int(a!=e)<<i
                    self.assertEqual(result["affected"],mask)
                    expected, previous = expected_next, result["untime_next"]
        with self.assertRaises(TypeError):
            timing.retime_window8([0.5]*8,[0]*8,[1]*8)

    def test_signed_arrivals(self):
        # Select supports directly from their even size and zero XOR of lane indices.
        from functools import reduce
        from operator import xor
        support = [m for m in range(256) if bin(m).count("1") % 2 == 0
                   and reduce(xor, (i for i in range(8) if m >> i & 1), 0) == 0]
        self.assertEqual(len(support), 16)
        seen = Counter()

        def observe(arrivals, expected, periods, section):
            result = timing.retime_window8(arrivals, expected, periods, section)
            mask = sum(1 << i for i in range(8) if arrivals[i] != expected[i])
            self.assertEqual(result["aft"], support[section])
            self.assertEqual(result["un"], support[section] ^ mask)
            seen[mask, section, tuple(a-e for a, e in zip(arrivals, expected))] += 1
            return result

        self.assertEqual(continuum.verify_arrival_windows(observe), 15)
        required = Counter()
        for mask in support:
            for section in range(16):
                for sign in (-1, 1):
                    delta = tuple(sign*x if mask >> i & 1 else 0
                                  for i, x in enumerate((1,-2,3,-4,5,-6,7,-8)))
                    required[mask, section, delta] += 1
        self.assertEqual(seen, required)

        def lose_direction(arrivals, expected, periods, section):
            record = timing.retime_window8(arrivals, expected, periods, section)
            if section == 15 and record["affected"] == 255 and arrivals[0] < expected[0]:
                record["untime_next"] = tuple(e+abs(a-e)+p
                                              for a,e,p in zip(arrivals, expected, periods))
            return record

        with self.assertRaisesRegex(AssertionError, "mask=255, section=15, direction=-1"):
            continuum.verify_arrival_windows(lose_direction)

    def test_false_successes(self):
        def restricted():
            for cp in range(0x2060, 0x2070):
                demo.recover_three_byte(*demo.three_byte_record(cp))
            return {"three_byte_scalars_recovered": 61440}

        with self.assertRaisesRegex(AssertionError, "missing inverse calls"):
            self.check_calls(restricted)
        with self.assertRaisesRegex(AssertionError, "missing inverse calls"):
            self.check_calls(lambda: {"three_byte_scalars_recovered": 61440})

        record = demo.three_byte_record
        verify = demo.verify_si_case_space_mathml_and_lingcode_readhead
        with patch.object(demo, "three_byte_record", lambda cp, drop=9: record(cp, 6)):
            with self.assertRaisesRegex(AssertionError, "wrong fields"):
                self.check_calls(verify)

        def repeat():
            for _ in range(2):
                demo.recover_three_byte(*self.reference[0x2061])

        with self.assertRaisesRegex(AssertionError, "unexpected or repeated"):
            self.check_calls(repeat)

        # The verifier itself has to use the answer, even away from the 16 examples.
        inverse = demo.recover_three_byte
        for cp in (0x800, 0x2061, 0xFFFF):
            target = self.reference[cp]

            def corrupt(*obs):
                return inverse(*obs) ^ int(obs == target)

            with patch.object(demo, "recover_three_byte", corrupt):
                with self.assertRaisesRegex(AssertionError, f"wrong scalar at U[+]{cp:04X}"):
                    verify()

    def test_boundary(self):
        for k, before, after in ((6, 1, 1), (7, 2, 1), (8, 4, 1),
                                 (9, 8, 1), (10, 16, 2)):
            without, full = Counter(), Counter()
            for cp, (_, fold, check) in self.reference.items():
                obs = demo.three_byte_record(cp, k)
                self.assertEqual(obs, (cp // (2 ** k), fold, check))
                without[obs[:2]] += 1
                full[obs] += 1
            self.assertEqual(set(without.values()), {before})
            self.assertEqual(set(full.values()), {after})

    def test_bit_omissions(self):
        # A missing position matters exactly when two witnesses meet after erasure.
        records = set(self.reference.values())
        self.assertEqual(len(records), 61440)
        for field, width in enumerate((7, 7, 3)):
            for bit in range(width):
                collision = False
                for obs in records:
                    changed = list(obs)
                    changed[field] ^= 1 << bit
                    if tuple(changed) in records:
                        collision = True
                        break
                self.assertEqual(collision, (field, bit) != (1, 6), (field, bit))
        self.assertEqual({fold >> 6 for _, fold, _ in records}, {1})
        # Independently change the acquisition by dropping an entire field.
        for field in range(3):
            reduced = {r[:field] + r[field + 1:] for r in records}
            self.assertLess(len(reduced), len(records))

    def test_cumulant_inclusion_chirality_and_projective_inversion(self):
        # Carrier-free (N, 4) inclusion kernel growth and N = 2r Catalan threshold slice.
        self.assertEqual([cal_tomo.inclusion_kernel_dimension(n, 4) for n in range(5, 11)],
                         [0, 0, 0, 14, 42, 90])
        self.assertEqual([cal_tomo.inclusion_kernel_dimension(2 * r, r) for r in range(1, 5)],
                         [1, 2, 5, 14])

        # Delayed-observation congruence failure: rounding (k1..k4) first hides the sign of var_hat(k2).
        t32 = F(1 << 32)
        r_step8 = F(105, 1 << 96)
        base8 = [F(v + 71) * t32 for v in (-71, -65, -59, -51, 43, 43, 69, 91)]
        seen_cum, seen_var = [], []
        for sgn in (-1, 0, 1):
            k1, k2, k3, k4, vk2 = cal_tomo.exact_kstat_and_var2([base8[0] + sgn * r_step8] + base8[1:])
            seen_cum.append((float(k1), float(k2), float(k3), float(k4)))
            seen_var.append(float(vk2))
        self.assertEqual(seen_cum[0], seen_cum[1])
        self.assertEqual(seen_cum[1], seen_cum[2])
        self.assertEqual(seen_var, [520852.0, 0.0, -520852.0])

        # Declared N = 8 S(3,4,8) carrier: signed 105-flag chirality is genuinely nonsymmetric.
        row30 = (-73, -63, -51, -33, 27, 57, 63, 73)
        tomo = cal_tomo.steiner_s348_signed_flag_tomography(row30)
        self.assertEqual(tomo["whole_var_k2"], 0)
        self.assertEqual(tomo["distinct_score_count"], 30)
        self.assertEqual(tomo["matching_count"], 105)
        self.assertTrue(tomo["reconstructed_from_14_gaps"])
        self.assertNotEqual(tomo["signed_flag_row_sums"], [7] * 15,
                            "signed flag chirality erased")
        self.assertTrue(tomo["signed_flag_is_nonsymmetric"],
                        "signed flag chirality erased")

        # Global mirror-symmetric rational inversion preserves all 435 gaps while reversing sign of V.
        sym_x = (-9, -9, -9, -4, 4, 9, 9, 9)
        inv_reg = proj_mobius.mobius_compensated_cumulant_regimes(sym_x, pole=F(0))
        self.assertEqual(inv_reg["whole_var_k2"], F(-1251, 20))
        self.assertEqual(inv_reg["transformed_scaled_var_k2"], F(11377341, 15680))
        self.assertTrue(inv_reg["gaps_preserved"])
        self.assertEqual(inv_reg["cocycle_sign"], 1)

        # Nonsymmetric local linear crossing (even-split poles) vs. odd-split pure skew-reversal.
        base_reg = proj_mobius.mobius_compensated_cumulant_regimes(row30)
        self.assertEqual(base_reg["local_mobius_slope_v_prime_0"], F(4741632))
        self.assertEqual(base_reg["normalized_separation"], 1)
        neg_reg = proj_mobius.mobius_compensated_cumulant_regimes(row30, pole=F(10000))
        pos_reg = proj_mobius.mobius_compensated_cumulant_regimes(row30, pole=F(-10000))
        self.assertTrue(neg_reg["gaps_preserved"] and pos_reg["gaps_preserved"])
        self.assertLess(neg_reg["transformed_scaled_var_k2"], 0)
        self.assertGreater(pos_reg["transformed_scaled_var_k2"], 0)

        skew_reg = proj_mobius.mobius_compensated_cumulant_regimes(row30, pole=F(68))
        self.assertEqual(skew_reg["cocycle_sign"], -1,
                         "odd-pole cocycle sign reversal lost")
        self.assertEqual(skew_reg["regime"], "skew_reverse_all_435_gaps",
                         "odd-pole cocycle sign reversal lost")
        self.assertTrue(skew_reg["gaps_skew_reversed"])
        self.assertFalse(skew_reg["gaps_preserved"])


if __name__ == "__main__":
    unittest.main()
