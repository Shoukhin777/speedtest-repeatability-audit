# Created and owned by Shoukhin.
import unittest
from tool import audit
def r(n,d=1):return {"numerator":n,"denominator":d}
def run(values,minimum=1,limit=500):return audit({"samples_bps":values,"minimum_samples":minimum,"max_mad_basis_points":limit})
class Tests(unittest.TestCase):
    def test_repeatable(self):
        x=run([98,99,100,101,102],5,100)
        self.assertEqual(x["median_bps"],r(100))
        self.assertEqual(x["mad_bps"],r(1))
        self.assertEqual(x["relative_mad_basis_points"],r(100))
        self.assertTrue(x["passed"])
    def test_failure(self):
        self.assertFalse(run([90,100,110],3,999)["passed"])
    def test_even_exact(self):
        x=run([1,2],2,3334)
        self.assertEqual(x["median_bps"],r(3,2))
        self.assertEqual(x["mad_bps"],r(1,2))
        self.assertEqual(x["relative_mad_basis_points"],r(10000,3))
        self.assertTrue(x["passed"])
    def test_insufficient(self):
        self.assertFalse(run([100,100],3)["passed"])
    def test_zero(self):
        x=run([0,0,1]);self.assertTrue(x["zero_median"])
        self.assertIsNone(x["relative_mad_basis_points"]);self.assertFalse(x["passed"])
    def test_empty(self):
        x=run([]);self.assertIsNone(x["median_bps"]);self.assertFalse(x["passed"])
    def test_order(self):
        self.assertEqual(run([1,3,2]),run([3,2,1]))
    def test_outlier_limitation(self):
        x=run([100,100,100,1000000,0],5,0)
        self.assertTrue(x["passed"]);self.assertEqual(x["maximum_bps"],1000000)
    def test_invalid(self):
        for values in ([True],[-1],[10**18+1],[1.5],None):
            with self.assertRaises(ValueError):run(values)
        with self.assertRaises(ValueError):run([1],0)
        with self.assertRaises(ValueError):run([1],1,-1)
