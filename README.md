# Hachure AI

Install [Lattice](https://github.com/hachure-ai/Lattice) for tabular classification
and regression with Python 3.11 or later.

```sh
pip install hachure-ai
```

## Quick start

```python
from hachure_ai import LatticeClassifier, LatticeRegressor

classifier = LatticeClassifier()
regressor = LatticeRegressor()
```

Call `fit(X_train, y_train)` and then `predict(X_test)` on either estimator.
Weights download from Hugging Face on first use.

The original `from lattice import LatticeClassifier, LatticeRegressor` import
continues to work. See the [Lattice documentation](https://hachure-lattice.readthedocs.io/)
for examples and hardware requirements.
