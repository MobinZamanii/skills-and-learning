# Publishing the repository on GitHub

## 1. Before the first commit

1. Run the notebooks on your machine (first `python scripts/smoke_test.py`, then the notebooks themselves with `Restart & Run All`).
2. Fix anything that fails and re-run. Notebooks 03–12 were never run with real Keras by their author.
3. Decide what the notebooks should contain on GitHub:
   - **With outputs** (figures and tables are visible in the browser; files become larger), or
   - **Without outputs** (small files): `jupyter nbconvert --clear-output --inplace *.ipynb`.
4. Add a `LICENSE` file of your choice (the dataset licences are separate; see `docs/DATASETS.md`).
5. Check that no data or models are staged: `.gitignore` excludes `data/*`, `artifacts_*/`, `*.keras`, `*.h5`, `*.npz`. The `figures_NN/` folders may be committed.

## 2. Commands

```bash
cd Deep-Learning-Keras
git init
git add .
git status                        # review: no data files, no models
git commit -m "Add Deep Learning with Keras: 12 notebooks"
git branch -M main
git remote add origin https://github.com/<your-user>/<your-repo>.git
git push -u origin main
```

If the folder is part of a larger repository (for example `Deep Learning/Keras/`), copy it there and commit from the root of that repository instead.

## 3. After publishing

- Open a few notebooks on GitHub and check that the LaTeX renders.
- Put the figures you like in the README (for example `figures_07/...png`).
- Keep `docs/TESTING.md` honest: update the testing-status paragraph in the README once you have run everything.
