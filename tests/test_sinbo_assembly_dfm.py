"""Tests for scripts/sinbo_assembly_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_assembly_dfm as sad  # noqa: E402


class TestFastenerWeld(unittest.TestCase):
    def test_fastener_small(self):
        self.assertEqual(sad.fastener(4, 500)["suggested"], "machine screw / small bolt")

    def test_fastener_medium(self):
        self.assertEqual(sad.fastener(6, 2000)["suggested"], "bolt (M6–M8)")

    def test_fastener_high(self):
        self.assertEqual(sad.fastener(10, 10000)["suggested"], "weld nut / high-strength bolt (M10–M12)")

    def test_weld_t(self):
        self.assertIn("T weld", sad.weld("t", 3)["process"])

    def test_weld_butt(self):
        self.assertIn("butt", sad.weld("butt", 5)["process"])

    def test_weld_bad(self):
        with self.assertRaises(SystemExit):
            sad.weld("nonsense", 3)


class TestClearanceTorque(unittest.TestCase):
    def test_clearance_slip(self):
        self.assertEqual(sad.clearance(6, 6.2)["verdict"], "slip / locating")

    def test_clearance_free(self):
        self.assertEqual(sad.clearance(6, 6.6)["verdict"], "free")

    def test_clearance_interference(self):
        self.assertEqual(sad.clearance(6, 5.9)["verdict"], "interference / press")

    def test_torque(self):
        self.assertEqual(sad.torque("M6", "8.8")["torque_N_m"], 26)

    def test_torque_109(self):
        self.assertEqual(sad.torque("M6", "10.9")["torque_N_m"], 35)

    def test_torque_bad_grade(self):
        with self.assertRaises(SystemExit):
            sad.torque("M6", "5.6")


class TestCLI(unittest.TestCase):
    def test_clearance_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sad.main(["clearance", "--dia", "6", "--hole", "6.2", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "slip / locating")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sad.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("AW-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()