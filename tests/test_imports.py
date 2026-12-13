import unittest

import hachure_ai
import lattice


class EstimatorTests(unittest.TestCase):
    def test_single_target(self):
        self.assertIs(hachure_ai.LatticeClassifier, lattice.LatticeClassifier)
        self.assertIs(hachure_ai.LatticeRegressor, lattice.LatticeRegressor)
