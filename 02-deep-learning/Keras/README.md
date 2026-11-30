# Deep Learning with Keras — from neurons to a complete bioinformatics project

A 12-notebook, self-contained learning path (Keras 3, TensorFlow backend) for people who want to **understand** deep learning, not only call an API.
Every notebook is a short textbook chapter: biological motivation, **mathematical derivations**, from-scratch NumPy implementations that are **checked numerically against Keras**, controlled experiments on **real biological data**, honest evaluation, and exercises.

> Level: beginner → advanced. All experiments are designed for an ordinary laptop **CPU** (no GPU needed).

## What you will learn

| Part | Notebooks | Focus |
|---|---|---|
| **I. Foundations** | 01–03 | neurons and layers, the mathematics of learning, the Keras workflow |
| **II. Models on biological tabular data** | 04–07 | classification, regression, optimization and regularization, evaluation and generalization |
| **III. Architectures** | 08–10 | CNNs, transfer learning and augmentation, 1D CNNs for DNA sequences |
| **IV. Representation learning and the capstone** | 11–12 | autoencoders, a complete end-to-end project |

## The notebooks

| # | Notebook | Core ideas and mathematics | Data | Rough CPU time* |
|---|---|---|---|---|
| 01 | [Introduction to Deep Learning and Keras](01_Introduction_to_Deep_Learning_and_Keras.ipynb) | AI / ML / DL, artificial neuron, layers, shallow vs deep, Keras 3 and backends, a first model | small synthetic examples | < 5 min |
| 02 | [Mathematical Foundations of Neural Networks](02_Mathematical_Foundations_of_Neural_Networks.ipynb) | vectors, matrices, tensors, linear maps, activations, losses, derivatives, chain rule, gradient descent, backpropagation | synthetic | < 5 min |
| 03 | [Keras Fundamentals and Model Building](03_Keras_Fundamentals_and_Model_Building.ipynb) | tensors and `keras.ops`, layers, Sequential / Functional / custom layers, compile-fit-evaluate-predict, optimizers, callbacks, leakage-free preprocessing | synthetic gene-expression-style data | 3–8 min |
| 04 | [Neural Network Classification with Biological Data](04_Neural_Network_Classification_Biological_Data.ipynb) | softmax, cross-entropy as maximum likelihood, gradient $p-y$ with gradient check, one-hot, class imbalance, macro-F1, MCC, bootstrap intervals | **Yeast** (protein localization) | 3–8 min |
| 05 | [Neural Network Regression with Biological Data](05_Neural_Network_Regression_Biological_Data.ipynb) | conditional mean vs median, MSE / MAE / Huber, normal equation, conditioning and feature scaling, bias–variance, residual diagnostics, conformal intervals | **Abalone** (age from measurements) | 8–15 min |
| 06 | [Optimization and Regularization](06_Optimization_and_Regularization.ipynb) | mini-batch noise, learning rate and schedules, SGD / momentum / RMSprop / Adam (from scratch), L1 / L2, Dropout, BatchNorm, early stopping, $p \gg n$ | **Yeast** and **gene expression (TCGA)** | 15–35 min |
| 07 | [Model Evaluation and Generalization](07_Model_Evaluation_and_Generalization.ipynb) | confidence intervals, stratification, leakage, ROC / AUC / PR, calibration, cost-based thresholds, cross-validation, nested CV, winner's curse, McNemar, permutation tests | **gene expression (TCGA)** | 5–15 min |
| 08 | [CNNs for Biological Image Classification](08_CNNs_for_Biological_Image_Classification.ipynb) | convolution (size, parameters, MACs), pooling, equivariance, backprop through a convolution, receptive field, filters, feature maps, occlusion maps | **Oxford 102 Flowers** | 10–30 min |
| 09 | [Transfer Learning and Data Augmentation](09_Transfer_Learning_and_Data_Augmentation.ipynb) | interpolation and aliasing, vicinal risk, affine maps, noise = L2, MobileNetV2 features, linear probes, fine-tuning, test-time augmentation | **Oxford 102 Flowers** | 25–60 min |
| 10 | [Deep Learning for DNA Sequence Classification](10_Deep_Learning_for_DNA_Sequence_Classification.ipynb) | one-hot DNA, PWM = naive Bayes, PWM scan = 1D convolution, global max pooling vs Flatten, grouped splits, in-silico mutagenesis | **Splice-junction sequences** | 3–10 min |
| 11 | [Autoencoders for Biological Data](11_Autoencoders_for_Biological_Data.ipynb) | Eckart–Young, linear autoencoder = PCA, denoising and Tweedie's formula, ELBO, latent-space evaluation, novelty detection | **gene expression (TCGA)** | 10–25 min |
| 12 | [End-to-End Deep Learning Project in Bioinformatics](12_End_to_End_Deep_Learning_Project_Bioinformatics.ipynb) | question and cost-based decision rule, logistic regression by Newton's method, proper scoring rules, calibration, random search, repeated CV, ensembles, decision curves, uncertainty, importance, model card | **Breast Cancer Wisconsin (Diagnostic)** | 12–25 min |

\* Rough, **estimated** times on a typical laptop CPU (not measured on your machine). Notebooks 06–12 have a `QUICK_MODE = True` switch near the top that reduces seeds, epochs, and search sizes for a first read.

## Repository structure

```
Deep-Learning-Keras/
├── README.md
├── requirements.txt
├── .gitignore
├── 01_Introduction_to_Deep_Learning_and_Keras.ipynb
├── ...
├── 12_End_to_End_Deep_Learning_Project_Bioinformatics.ipynb
├── data/                  # datasets (git-ignored); see data/README.md
├── docs/
│   ├── ROADMAP.md         # detailed contents of every notebook
│   ├── NOTEBOOK_STANDARD.md
│   ├── DATASETS.md        # sources, licences, expected paths, download links
│   ├── REFERENCES.md
│   ├── TESTING.md         # how to smoke-test the notebooks, what is verified and what is not
│   └── PUBLISHING.md      # putting the repository on GitHub
└── scripts/
    ├── check_environment.py   # versions, backend, GPU/CPU, which datasets are present
    ├── download_data.py       # downloads the public datasets into ./data (several sources, rejects HTML error pages)
    ├── verify_data.py         # checks that every dataset has the published shape and class counts
    └── smoke_test.py          # runs notebooks in quick mode in temporary copies
```

Every notebook writes its own outputs to `figures_NN/` (PNG figures) and `artifacts_NN/` (saved models and metadata) next to the notebook. `artifacts_*` is git-ignored; the figures can be committed.

If you place this folder inside a larger repository, a natural location is `Deep Learning/Keras/`.

## Getting started

1. **Python 3.10–3.12** (recent TensorFlow releases no longer support old Python versions; check the TensorFlow installation page for your platform).
2. Create an environment and install the requirements:

   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate      macOS / Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Check the installation:

   ```bash
   python scripts/check_environment.py
   ```
4. Get and verify the data (the notebooks also try to download missing files themselves):

   ```bash
   python scripts/download_data.py --dataset all     # or: yeast abalone tcga splice wdbc flowers
   python scripts/verify_data.py                     # PASS / FAIL / MISSING for every dataset
   ```
5. Start JupyterLab from the repository root and open a notebook:

   ```bash
   jupyter lab
   ```

**Windows note.** TensorFlow runs natively on Windows on the **CPU**, which is all these notebooks need. Native-Windows GPU support ended after TensorFlow 2.10; for a GPU on Windows use WSL2.

## Data

The notebooks use small, public datasets. Files live in `data/` (not committed). Each notebook looks for its files there first, then tries to download them, and explains how to download them manually if that fails (`data/README.md` and `docs/DATASETS.md` list every source, licence, and expected path).

| Dataset | Used in | Local path |
|---|---|---|
| UCI Yeast | 04, 06 | `data/yeast.data` |
| UCI Abalone | 05 | `data/abalone.data` |
| UCI Gene expression cancer RNA-Seq (TCGA) | 06, 07, 11 | `data/tcga_pancan/` |
| Oxford 102 Flowers | 08, 09 | `data/flowers102/` |
| UCI Splice-junction Gene Sequences | 10 | `data/splice/splice.data` |
| UCI Breast Cancer Wisconsin (Diagnostic) | 12 | `data/wdbc/wdbc.data` |

The UCI datasets are distributed under **CC BY 4.0**; cite them as listed in `docs/DATASETS.md`. For the Oxford Flowers images, check the terms of use on the Oxford VGG page before redistributing any image.

## Reproducibility

- Every notebook fixes `SEED = 42`, uses stratified splits fixed by the seed, and writes the package versions into its saved metadata.
- Neural-network results still vary slightly between machines and TensorFlow versions; the notebooks therefore use **several seeds** and report mean ± SD wherever a conclusion depends on it.
- All preprocessing is fitted on training data only; selection rules are declared before the test set is used.

## Testing status — please read

Notebooks 03–12 were written and checked **without running the Keras training cells in the authoring environment** (no TensorFlow/Keras was installed there). What was verified:

- all code cells are syntactically valid;
- the **NumPy mathematics** (gradient checks, from-scratch convolutions, PCA / Eckart–Young, Newton's method, calibration, bootstrap, ...) was executed, and the numerical identities hold;
- every cell was executed end-to-end against a **stand-in for Keras** and synthetic data, which tests the control flow and the plotting code, but not the real Keras behaviour.

What is **not** verified: the actual Keras training runs, the numbers they produce, and the comparisons with real Keras layers. Run the notebooks (first with `QUICK_MODE = True`), and use `scripts/smoke_test.py` and `docs/TESTING.md`. Interpretation paragraphs are written conditionally ("compare with your numbers") for this reason. Notebooks 01 and 02 are the original sample notebooks of this project and were not modified.

## How to use this path for teaching

- **Core track (≈ 6 sessions):** 01 → 02 → 03 → 04 → 05 → 07.
- **Full track:** all twelve in order; 06 and 07 are the conceptual heart of the course (optimization, generalization, honest evaluation).
- Each notebook ends with exercises in three groups: **mathematics**, **programming**, and **research thinking**.

## Notebook standard

See `docs/NOTEBOOK_STANDARD.md`: introduction and objectives → theory and mathematics → verification of the mathematics against code → data checks → experiments with several seeds → evaluation with uncertainty → interpretation and limitations → key takeaways, exercises, references.

## License

Add a `LICENSE` file of your choice for the notebooks and code. Dataset licences are separate (see `docs/DATASETS.md`).
