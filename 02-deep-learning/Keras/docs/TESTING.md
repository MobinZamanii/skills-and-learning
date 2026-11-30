# Testing the notebooks

## What was verified by the author of these notebooks, and what was not

| Verified | Not verified |
|---|---|
| all code cells parse; every cell ran end-to-end against a **stand-in for Keras** and synthetic data (control flow, plotting, saving) | real Keras training runs and their numbers |
| the NumPy mathematics (gradient checks, from-scratch convolution/pooling, Eckart–Young, Newton's method, Tweedie's formula, KL/ELBO identities, bootstrap and calibration code) | agreement of our NumPy code with **real** Keras layers (e.g. `Conv2D`, `BatchNormalization`, optimizers) — the comparison cells print the differences |
| the data-format assumptions for the UCI files, from the published dataset descriptions | the direct download URLs (they could not be tested without internet access) |

So the first full run on your machine is part of the quality control. Please run it and keep the first `QUICK_MODE = True` pass.

## 0. Data first

```bash
python scripts/download_data.py --dataset all
python scripts/verify_data.py          # every dataset should print PASS
```

`verify_data.py` compares each file with the published properties of the dataset (shape, class counts, formats). It was tested on synthetic files with exactly those properties (including a deliberately broken file), but not on the real downloads.

## 1. Environment

```bash
python scripts/check_environment.py
```

## 2. Smoke test in quick mode

`scripts/smoke_test.py` executes notebooks in **temporary copies** (the originals are untouched) with `QUICK_MODE = False` replaced by `QUICK_MODE = True`, and prints one line per notebook.

```bash
python scripts/smoke_test.py                 # all notebooks
python scripts/smoke_test.py --notebooks 04 05 12 --timeout 3600
```

Executed copies (with outputs) are written to `smoke_out/` (git-ignored). Make sure the data are available first (`python scripts/download_data.py --dataset all`).

## 3. What to check on the first manual run

| Notebook | Look at |
|---|---|
| 03 | the parameter count of the Sequential model equals the hand computation (assert); the learning curves look sensible |
| 04 | the trainable-parameters assert (986); Keras and manual cross-entropy agree; gradient-check relative errors are tiny |
| 05 | Keras `evaluate()` agrees with the NumPy metrics; the `Dense(1)` model approaches OLS |
| 06 | the Keras-vs-NumPy optimizer differences (about 1e-6); the BatchNorm comparison; run time of the ablations |
| 07 | the leakage experiment: permuted labels give chance accuracy for the correct pipeline and inflated accuracy for the leaky one |
| 08 | the table comparing our convolution with Keras (including `n = 8, k = 3, s = 2, "same"`) |
| 09 | the pretrained-weights download; `Rescaling(1/127.5, offset=-1)` support; the layers of the backbone |
| 10 | the gene-group diagnostics in Section 4.1 (are the instance names informative?) |
| 11 | the linear-autoencoder gap to PCA and the principal angles |
| 12 | the asserts of Section 4 (569 × 32, 212 malignant, 357 benign); the model-saving cell |

## 4. If something fails

Common causes: the backend variable must be set **before** `import keras` (restart the kernel and run the setup cell first); a missing data file (see `data/README.md`); an old Keras/TensorFlow (check `scripts/check_environment.py`); a network error while downloading pretrained weights or data. Copy the full traceback and the cell number when asking for a fix.
