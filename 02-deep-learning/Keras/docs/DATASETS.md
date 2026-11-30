# Datasets

All UCI datasets below are distributed under **CC BY 4.0** (verified on the UCI pages when the notebooks were written). Cite the original authors and the UCI repository. Direct file URLs follow the long-standing UCI `machine-learning-databases` layout; if one fails, use the dataset page.

| Dataset | Notebooks | Size | Local path | Dataset page |
|---|---|---|---|---|
| **Yeast** | 04, 06 | 1,484 proteins, 8 features, 10 classes | `data/yeast.data` | https://archive.ics.uci.edu/dataset/110/yeast |
| **Abalone** | 05 | 4,177 animals, 8 features, target = rings | `data/abalone.data` | https://archive.ics.uci.edu/dataset/1/abalone |
| **Gene expression cancer RNA-Seq (TCGA PANCAN subset)** | 06, 07, 11 | 801 tumours × 20,531 genes, 5 cancer types (about 70 MB archive) | `data/tcga_pancan/{data.csv,labels.csv}` | https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq |
| **Oxford 102 Flowers** | 08, 09 | 8,189 images, 102 classes (about 330 MB archive) | `data/flowers102/` | https://www.robots.ox.ac.uk/~vgg/data/flowers/102/ |
| **Molecular Biology (Splice-junction Gene Sequences)** | 10 | 3,190 windows of 60 nucleotides, 3 classes | `data/splice/splice.data` | https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences |
| **Breast Cancer Wisconsin (Diagnostic)** | 12 | 569 samples, 30 features, 2 classes | `data/wdbc/wdbc.data` | https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic |

## Direct download links

```
https://archive.ics.uci.edu/ml/machine-learning-databases/yeast/yeast.data
https://archive.ics.uci.edu/ml/machine-learning-databases/abalone/abalone.data
https://archive.ics.uci.edu/ml/machine-learning-databases/00401/TCGA-PANCAN-HiSeq-801x20531.tar.gz
https://archive.ics.uci.edu/ml/machine-learning-databases/molecular-biology/splice-junction-gene-sequences/splice.data
https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data
https://www.robots.ox.ac.uk/~vgg/data/flowers/102/102flowers.tgz
https://www.robots.ox.ac.uk/~vgg/data/flowers/102/imagelabels.mat
https://www.robots.ox.ac.uk/~vgg/data/flowers/102/setid.mat
```

(The URLs could not be tested from the authoring environment; if a link fails, open the dataset page. Alternatively, `pip install ucimlrepo` and use `fetch_ucirepo(id=...)` with the ids 110, 1, 401, 69, 17.)

Checksums of the Flowers files (MD5): `102flowers.tgz` = `52808999861908f626f3c1f4e79d11fa`, `imagelabels.mat` = `e0620be6f572b9609742df49c70aed4d`, `setid.mat` = `a5357ecc9cb78c4bef273ce3793fc85c`.

## Download robustness

`scripts/download_data.py` tries, for every UCI dataset, (1) the classic file URL, then (2) the zip archive of the new UCI site (`https://archive.ics.uci.edu/static/public/<id>/<name>.zip`), and rejects HTML error pages. The notebooks' own loaders also reject HTML pages and then print manual instructions. None of these links could be tested from the authoring environment. After any download, run `python scripts/verify_data.py`.

## Formats and cautions

- **Yeast** — whitespace-separated, no header: sequence name, 8 scores (`mcg gvh alm mit erl pox vac nuc`), localization class. Smallest class has 5 proteins; rare-class metrics are noisy.
- **Abalone** — comma-separated, no header: sex (M/F/I), 7 continuous measurements (scaled by 1/200 by the curators), rings. Rows with height 0 are measurement errors (removed in notebook 05).
- **TCGA subset** — `data.csv` (801 × 20,531, first column = sample id) and `labels.csv` (cancer type: BRCA, KIRC, LUAD, PRAD, COAD). Gene names are anonymized (`gene_0` …).
- **Flowers** — the notebooks resize the images and cache them as `.npz`. The class names are not part of these files. Check the terms of use before redistributing images.
- **Splice** — three comma-separated fields: class (`EI`, `IE`, `N`), instance name (for example `ATRINS-DONOR-521`), 60-nucleotide sequence; a few positions contain ambiguity codes `D`, `N`, `S`, `R`. Instance names are used by notebook 10 to group windows by gene — check the printout in that notebook.
- **WDBC** — comma-separated, no header: id, diagnosis (`M`/`B`), then 30 features (10 measurements × mean, standard error, worst).

## Citations

- Nakai, K. (1991). *Yeast* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5KG68
- Nash, W., Sellers, T., Talbot, S., Cawthorn, A., and Ford, W. (1994). *Abalone* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55C7W
- Fiorini, S. (2016). *Gene expression cancer RNA-Seq* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5R88H — derived from Weinstein, J. N. *et al.* (2013). The Cancer Genome Atlas Pan-Cancer analysis project. *Nature Genetics*, 45(10), 1113–1120.
- Nilsback, M.-E. and Zisserman, A. (2008). Automated flower classification over a large number of classes. *Indian Conference on Computer Vision, Graphics and Image Processing*.
- *Molecular Biology (Splice-junction Gene Sequences)* [Dataset] (1991). UCI Machine Learning Repository. https://doi.org/10.24432/C5M888 (donors: G. Towell, M. Noordewier, J. Shavlik).
- Wolberg, W., Mangasarian, O., Street, N., and Street, W. (1995). *Breast Cancer Wisconsin (Diagnostic)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B
