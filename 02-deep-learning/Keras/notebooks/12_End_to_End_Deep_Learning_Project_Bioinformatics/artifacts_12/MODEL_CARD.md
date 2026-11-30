# Model card: breast-mass FNA classifier (teaching project)

**Intended use.** Educational demonstration of an end-to-end deep-learning project. NOT for clinical use.

**Data.** UCI Breast Cancer Wisconsin (Diagnostic), 569 samples, 30 nuclear features computed from digitized FNA images (212 malignant, 357 benign). Licence CC BY 4.0.

**Model.** Ensemble of 10 MLPs (config {'hidden': [16, 8], 'dropout': 0.1, 'l2': 0.01, 'learning_rate': 0.003, 'batch_norm': False}), inputs preprocessed with log1p=False and standardization; probabilities calibrated by Platt scaling.

**Decision rule.** Malignant if calibrated p >= 0.167 (cost of a false negative = 5 x cost of a false positive; an assumption).

**Test performance (n = 113, 42 malignant).** AUC 0.996 (95% CI 0.987-1.000); sensitivity 0.976, specificity 0.944 at the threshold; FN = 1, FP = 4.

**Limitations.** Single-source, 1990s data; no external validation; no patient-level or demographic information; wide intervals on a small test set; the neural network is not shown to be better than logistic regression; feature importance is not causal.
