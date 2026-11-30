#!/usr/bin/env python3
"""Check that the downloaded datasets are the files the notebooks expect (shape, class counts, formats).

Usage:
    python scripts/verify_data.py                   # check everything in ./data
    python scripts/verify_data.py --only yeast wdbc
    python scripts/verify_data.py --data-dir D:/my_data

The expected numbers are the published properties of the datasets (see docs/DATASETS.md).
Exit status: 0 if every checked dataset passes, 1 otherwise.
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

YEAST_CLASSES = {"CYT": 463, "NUC": 429, "MIT": 244, "ME3": 163, "ME2": 51, "ME1": 44, "EXC": 35, "VAC": 30, "POX": 20, "ERL": 5}
ABALONE_SEX = {"M": 1528, "F": 1307, "I": 1342}
SPLICE_CLASSES = {"EI": 767, "IE": 768, "N": 1655}
WDBC_CLASSES = {"M": 212, "B": 357}
TCGA_CLASSES = {"BRCA": 300, "KIRC": 146, "LUAD": 141, "PRAD": 136, "COAD": 78}


def compare_counts(found, expected, what):
    found = {str(k): int(v) for k, v in dict(found).items()}
    if found != expected:
        return [f"{what}: found {found}, expected {expected}"]
    return []


def check_yeast(d):
    import pandas as pd
    path = os.path.join(d, "yeast.data")
    cols = ["name", "mcg", "gvh", "alm", "mit", "erl", "pox", "vac", "nuc", "cls"]
    df = pd.read_csv(path, sep=r"\s+", header=None, names=cols)
    problems = []
    if df.shape != (1484, 10):
        problems.append(f"shape {df.shape}, expected (1484, 10)")
    problems += compare_counts(df["cls"].value_counts(), YEAST_CLASSES, "class counts")
    if df.iloc[:, 1:9].isna().any().any():
        problems.append("missing values in the features")
    return problems


def check_abalone(d):
    import pandas as pd
    cols = ["sex", "length", "diameter", "height", "whole", "shucked", "viscera", "shell", "rings"]
    df = pd.read_csv(os.path.join(d, "abalone.data"), header=None, names=cols)
    problems = []
    if df.shape != (4177, 9):
        problems.append(f"shape {df.shape}, expected (4177, 9)")
    problems += compare_counts(df["sex"].value_counts(), ABALONE_SEX, "sex counts")
    if not (df["rings"].min() == 1 and df["rings"].max() == 29):
        problems.append(f"rings range {df['rings'].min()}-{df['rings'].max()}, expected 1-29")
    return problems


def check_splice(d):
    import pandas as pd
    rows = []
    with open(os.path.join(d, "splice", "splice.data")) as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) >= 3:
                rows.append((parts[0].strip().upper(), "".join(parts[2:]).replace(" ", "").upper()))
    df = pd.DataFrame(rows, columns=["cls", "seq"])
    problems = []
    if len(df) != 3190:
        problems.append(f"{len(df)} sequences, expected 3190")
    problems += compare_counts(df["cls"].value_counts(), SPLICE_CLASSES, "class counts")
    if not (df["seq"].str.len() == 60).all():
        problems.append("not all sequences have 60 characters")
    return problems


def check_wdbc(d):
    import pandas as pd
    df = pd.read_csv(os.path.join(d, "wdbc", "wdbc.data"), header=None)
    problems = []
    if df.shape != (569, 32):
        problems.append(f"shape {df.shape}, expected (569, 32)")
    problems += compare_counts(df[1].value_counts(), WDBC_CLASSES, "diagnosis counts")
    if df.iloc[:, 2:].isna().any().any():
        problems.append("missing values in the features")
    return problems


def check_tcga(d):
    import pandas as pd
    folder = os.path.join(d, "tcga_pancan")
    problems = []
    data_csv, labels_csv = None, None
    for dirpath, _, files in os.walk(folder):
        if "data.csv" in files:
            data_csv = os.path.join(dirpath, "data.csv")
        if "labels.csv" in files:
            labels_csv = os.path.join(dirpath, "labels.csv")
    if not data_csv or not labels_csv:
        return ["data.csv and/or labels.csv not found (extract TCGA-PANCAN-HiSeq-801x20531.tar.gz into data/tcga_pancan/)"]
    X = pd.read_csv(data_csv, index_col=0)
    labels = pd.read_csv(labels_csv, index_col=0)["Class"]
    if X.shape != (801, 20531):
        problems.append(f"data.csv shape {X.shape}, expected (801, 20531)")
    if not (X.index == labels.index).all():
        problems.append("sample ids of data.csv and labels.csv do not match")
    problems += compare_counts(labels.value_counts(), TCGA_CLASSES, "class counts")
    if X.isna().any().any():
        problems.append("missing values in data.csv")
    return problems


def check_flowers(d):
    folder = os.path.join(d, "flowers102")
    problems = []
    try:
        from scipy.io import loadmat
        from PIL import Image
    except ImportError:
        return ["scipy and pillow are needed to verify the flowers dataset (pip install scipy pillow)"]
    labels = loadmat(os.path.join(folder, "imagelabels.mat"), squeeze_me=True)["labels"]
    if len(labels) != 8189:
        problems.append(f"{len(labels)} labels, expected 8189")
    if len(set(labels.tolist())) != 102:
        problems.append(f"{len(set(labels.tolist()))} classes, expected 102")
    jpg = os.path.join(folder, "jpg")
    n_files = len([f for f in os.listdir(jpg) if f.lower().endswith(".jpg")]) if os.path.isdir(jpg) else 0
    if n_files != 8189:
        problems.append(f"{n_files} jpg files in {jpg}, expected 8189")
    for i in (1, 4000, 8189):
        path = os.path.join(jpg, f"image_{i:05d}.jpg")
        try:
            with Image.open(path) as im:
                im.verify()
        except Exception as error:
            problems.append(f"cannot open {os.path.basename(path)}: {error}")
    setid = loadmat(os.path.join(folder, "setid.mat"), squeeze_me=True)
    sizes = [len(setid[k]) for k in ("trnid", "valid", "tstid")]
    if sum(sizes) != 8189:
        problems.append(f"official split sizes {sizes} do not add up to 8189")
    return problems


CHECKS = {
    "yeast": (check_yeast, ["yeast.data"]),
    "abalone": (check_abalone, ["abalone.data"]),
    "tcga": (check_tcga, ["tcga_pancan"]),
    "flowers": (check_flowers, [os.path.join("flowers102", "imagelabels.mat"), os.path.join("flowers102", "setid.mat"), os.path.join("flowers102", "jpg")]),
    "splice": (check_splice, [os.path.join("splice", "splice.data")]),
    "wdbc": (check_wdbc, [os.path.join("wdbc", "wdbc.data")]),
}
NOTEBOOKS = {"yeast": "04, 06", "abalone": "05", "tcga": "06, 07, 11", "flowers": "08, 09", "splice": "10", "wdbc": "12"}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-dir", default=os.path.join(ROOT, "data"))
    parser.add_argument("--only", nargs="+", choices=list(CHECKS), help="check only these datasets")
    args = parser.parse_args()
    names = args.only or list(CHECKS)
    status = {}
    for name in names:
        check, required = CHECKS[name]
        missing = [p for p in required if not os.path.exists(os.path.join(args.data_dir, p))]
        if missing:
            status[name] = "MISSING"
            print(f"[MISSING] {name:8s} (notebooks {NOTEBOOKS[name]}): not found: {missing}  ->  python scripts/download_data.py --dataset {name}")
            continue
        try:
            problems = check(args.data_dir)
        except Exception as error:
            problems = [f"could not be read: {type(error).__name__}: {error}"]
        if problems:
            status[name] = "FAIL"
            print(f"[FAIL]    {name:8s} (notebooks {NOTEBOOKS[name]}):")
            for p in problems:
                print("            -", p)
        else:
            status[name] = "PASS"
            print(f"[PASS]    {name:8s} (notebooks {NOTEBOOKS[name]})")
    print("\nSummary:", status)
    sys.exit(0 if all(v == "PASS" for v in status.values()) else 1)


if __name__ == "__main__":
    main()
