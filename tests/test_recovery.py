"""Check the evidence used by the running demonstration, including its omissions."""
from collections import Counter
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demonstrators"))
import unicode_math_homograph_sanitizer as demo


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


if __name__ == "__main__":
    unittest.main()
