# Hachure AI

<a href="https://colab.research.google.com/github/hachure-ai/hachure-ai/blob/main/examples/quickstart.ipynb"><img src="https://img.shields.io/badge/Try_in_Colab-374151?logo=googlecolab&amp;logoColor=F9AB00" alt="Try in Colab"></a>

Install [Lattice](https://github.com/hachure-ai/Lattice) and
[Lattice-MT](https://github.com/hachure-ai/Lattice-MT) together.
Use Python 3.11 or later with PyTorch 2.9 or later.

```sh
pip install hachure-ai
```

## Quick start

Try the [interactive notebook](examples/quickstart.ipynb) to compare separate and joint
predictions on handwritten digits with four hidden pixels.

```python
from hachure_ai import LatticeClassifier, LatticeRegressor, LatticeMT

classifier = LatticeClassifier()
regressor = LatticeRegressor()
multi = LatticeMT(target_types=["classification", "regression"], group_size=2)
```

For a single target, call `fit(X_train, y_train)` followed by `predict(X_test)`
on the classifier or regressor. For two targets, pass a two-column target
matrix to `multi.fit(X_train, Y_train)` in the order given by `target_types`,
then call `multi.predict_multi_target(X_test)`.

## Individual packages

| Task | Installation | Import |
| --- | --- | --- |
| Single target | `pip install hachure-lattice` | `from lattice import LatticeClassifier, LatticeRegressor` |
| Multiple targets | `pip install hachure-lattice-mt` | `from lattice_mt import LatticeMT` |

These imports work with the combined installation as well. If you previously
installed `lattice-mt` from source, uninstall that distribution before installing
`hachure-lattice-mt` or `hachure-ai`. They would otherwise share the same
`lattice_mt` module files.

See the [Lattice documentation](https://hachure-lattice.readthedocs.io/) and
[Lattice-MT examples](https://github.com/hachure-ai/Lattice-MT#examples).

## Checkpoints

The first `fit` downloads weights from Hugging Face by default. To use
[ModelScope](https://modelscope.cn/models/hachure-ai/Lattice), download the file for your task and
pass its local path as `model_path` when creating the estimator.

| Model | Hugging Face | ModelScope | Files |
| --- | --- | --- | --- |
| Lattice | [Lattice](https://huggingface.co/hachure-ai/Lattice) | [v1-small](https://modelscope.cn/models/hachure-ai/Lattice/tree/master/v1-small) | `cls.ckpt` for classification, `reg.ckpt` for regression |
| Lattice-tiny | [Lattice-tiny](https://huggingface.co/hachure-ai/Lattice-tiny) | [v1-tiny](https://modelscope.cn/models/hachure-ai/Lattice/tree/master/v1-tiny) | `cls.ckpt` for classification, `reg.ckpt` for regression |
| Lattice-MT | [Lattice-MT](https://huggingface.co/hachure-ai/Lattice-MT) | [v1-mt](https://modelscope.cn/models/hachure-ai/Lattice/tree/master/v1-mt) | `lattice-mt.pt` for joint prediction |

All five checkpoints are licensed for noncommercial use under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
