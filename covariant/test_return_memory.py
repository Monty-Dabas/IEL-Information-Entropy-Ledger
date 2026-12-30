"""Small exact transfer/closure certificates, not a physical experiment."""
import unittest
from fractions import Fraction
from itertools import product
from .exact import eye, mul, rank
from .return_memory import retained_memory, return_defect


class ReturnMemoryTests(unittest.TestCase):
    def test_two_moments(self):
        for a,b,c in product(range(-2,3), repeat=3):
            t = [[a,b],[b,c]]
            l, r = [[1],[0]], [[a]]
            result = return_defect(t,l,r)
            self.assertTrue(result["first_matches"])
            self.assertEqual(result["second_defect"], [[b*b]])
            self.assertEqual(result["second_matches"], b==0)
            self.assertEqual(result["intertwines"], b==0)
        with self.assertRaises(ValueError):
            return_defect([[1,1],[0,1]], [[1],[0]], [[1]])
        with self.assertRaises(ValueError):
            return_defect(eye(2), [[2],[0]], [[1]])

    def test_memory_hull(self):
        a = [[0,1,0],[1,0,0],[0,0,0]]
        b = [[0,0,0],[0,0,1],[0,1,0]]
        self.assertEqual(retained_memory([[1,0,0]],[a,b])["ranks"], [1,2,3])
        self.assertEqual(retained_memory([[1,0,0]],[a])["ranks"], [1,2])
        self.assertEqual(retained_memory([[0,0,0]],[a,b])["ranks"], [0])
        # Matched conventional finite observability: explicit all words <= n.
        for x,y,z in product(range(-1,2),repeat=3):
            seed = [[x,y,z]]
            rows = seed
            for _ in range(3):
                rows = rows + mul(rows,a) + mul(rows,b)
            actual = retained_memory(seed,[a,b])
            self.assertEqual(len(actual["basis"]),rank(rows))
            for op in (a,b):
                u = actual["basis"]
                self.assertEqual(rank(u),rank(u+mul(u,op)) if u else 0)


if __name__ == "__main__":
    unittest.main()
