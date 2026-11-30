# Notebook standard

Every notebook follows the same structure so that the whole path has a uniform scientific level.

| Section | Content |
|---|---|
| Header | title, notebook number, level, tools, dataset |
| Learning objectives | what you can do after the notebook (concrete verbs) |
| Background | the biological or practical problem, formal task |
| Setup and style | backend selected before `import keras`, seeds, a fixed visual style, figures exported to `figures_NN/` |
| Data | source, licence, download, sanity checks (shape, counts, missing values, duplicates), the split **before** exploration |
| Mathematics | derivations in LaTeX; each key formula is **verified numerically** in a code cell (from-scratch NumPy vs Keras, gradient checks, simulations) |
| Experiments | controlled comparisons with several seeds (mean ± SD), declared selection rules, baselines |
| Evaluation | the right metrics, confidence intervals, paired tests, error analysis; the test set is used **once** |
| Interpretation | what the results do and do not support; limitations |
| Saving | model + preprocessing + metadata (versions, seeds, split) |
| Summary | what we learned, key terms |
| Exercises | **A.** mathematics, **B.** programming, **C.** research thinking |
| References | datasets, methods, documentation, suggested reading |
| Next notebook | what comes next and why |

## Conventions

- **No leakage:** every statistic (scaling, feature selection, thresholds, calibration) is fitted on training data only; inner/outer cross-validation where needed.
- **Honest uncertainty:** several seeds, bootstrap and Wilson intervals, paired tests.
- **Declared rules:** model-selection rules are written before the test set is touched.
- **Conditional interpretation:** text that depends on real numbers says "compare with your own results".
- **Light by default:** small datasets, CPU-friendly networks, `QUICK_MODE` for first reads.
- **Reproducibility:** `SEED = 42`, versions saved in metadata, cached data under `data/`.
