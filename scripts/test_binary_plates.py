#!/usr/bin/env python3
"""Analytic identities and admission rules behind the binary plates."""

from __future__ import annotations

import csv
import io
import math
import unittest

from scripts.binary_plates import expected, read_values, require


def _csv(values):
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(["quantity", "value"])
    for name, value in values.items():
        writer.writerow([name, repr(value)])
    return stream.getvalue()


class AnalyticIdentityTests(unittest.TestCase):
    def test_free_energy_is_minimised_at_the_posterior_mode(self):
        values = expected()
        self.assertAlmostEqual(values["F_150"], math.log(2), places=15)
        self.assertAlmostEqual(min(values[f"F_{k}"] for k in range(201)), values["F_150"], places=15)
        self.assertGreater(values["F_149"], values["F_150"])
        self.assertGreater(values["F_151"], values["F_150"])

    def test_every_free_energy_covers_the_evidence_cost(self):
        values = expected()
        for k in range(201):
            with self.subTest(k=k):
                self.assertGreaterEqual(values[f"F_{k}"], math.log(2) - 1e-12)

    def test_supported_and_unsupported_evidence_are_distinguished(self):
        values = expected()
        self.assertAlmostEqual(values["supported"], math.log(4), places=15)
        self.assertTrue(math.isinf(values["unsupported"]))
        self.assertGreater(values["unsupported"], 0)

    def test_risk_ambiguity_and_state_divergence_sum_to_the_total(self):
        values = expected()
        for name in ("sense", "blind", "candidate"):
            with self.subTest(name=name):
                total = values[name + "_risk"] + values[name + "_ambiguity"] + values[name + "_state_kl"]
                self.assertAlmostEqual(values[name + "_total"], total, places=15)

    def test_blind_prediction_carries_no_information(self):
        values = expected()
        self.assertEqual(values["blind_risk"], 0.0)
        self.assertAlmostEqual(values["blind_total"], math.log(2), places=15)


class ValueAdmissionTests(unittest.TestCase):
    def test_a_complete_table_is_admitted_regardless_of_row_order(self):
        values = expected()
        text = _csv(values)
        self.assertEqual(read_values(text), values)
        rows = list(csv.reader(io.StringIO(text)))
        stream = io.StringIO()
        csv.writer(stream).writerows([rows[0], *reversed(rows[1:])])
        self.assertEqual(read_values(stream.getvalue()), values)

    def test_a_single_altered_value_is_refused(self):
        values = expected()
        values["F_100"] += 1e-6
        with self.assertRaisesRegex(ValueError, "disagree"):
            read_values(_csv(values))

    def test_missing_or_repeated_quantities_are_refused(self):
        rows = list(csv.reader(io.StringIO(_csv(expected()))))
        for damaged in (rows[:-1], [*rows, rows[1]]):
            with self.subTest(rows=len(damaged)):
                stream = io.StringIO()
                csv.writer(stream).writerows(damaged)
                with self.assertRaisesRegex(ValueError, "Unexpected, repeated or missing"):
                    read_values(stream.getvalue())

    def test_require_raises_on_a_failed_identity(self):
        self.assertIsNone(require(True, "boom"))
        with self.assertRaisesRegex(ValueError, "boom"):
            require(False, "boom")


if __name__ == "__main__":
    unittest.main()
