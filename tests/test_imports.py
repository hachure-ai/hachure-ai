import unittest

import hachure_ai
import lattice
import lattice_mt


class EstimatorTests(unittest.TestCase):
    def test_single_target(self):
        self.assertIs(hachure_ai.LatticeClassifier, lattice.LatticeClassifier)
        self.assertIs(hachure_ai.LatticeRegressor, lattice.LatticeRegressor)

    def test_multi_target(self):
        self.assertIs(hachure_ai.LatticeMT, lattice_mt.LatticeMT)

    def test_public_api(self):
        self.assertEqual(set(hachure_ai.__all__), {"LatticeClassifier", "LatticeRegressor", "LatticeMT"})
