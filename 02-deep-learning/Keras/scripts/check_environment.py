#!/usr/bin/env python3
"""Check the Python environment and the presence of the datasets used by the notebooks."""
import importlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

PACKAGES = ["numpy", "pandas", "matplotlib", "scipy", "PIL", "keras", "tensorflow", "ucimlrepo", "nbformat", "nbclient"]
OPTIONAL = {"ucimlrepo", "nbformat", "nbclient"}

DATASETS = {
    "yeast (notebooks 04, 06)": ["yeast.data"],
    "abalone (05)": ["abalone.data"],
    "tcga_pancan (06, 07, 11)": [os.path.join("tcga_pancan", "data.csv"), os.path.join("tcga_pancan", "labels.csv")],
    "flowers102 (08, 09)": [os.path.join("flowers102", "imagelabels.mat"), os.path.join("flowers102", "setid.mat"), os.path.join("flowers102", "jpg")],
    "splice (10)": [os.path.join("splice", "splice.data")],
    "wdbc (12)": [os.path.join("wdbc", "wdbc.data")],
}


def main():
    print(f"Python {sys.version.split()[0]} ({sys.executable})")
    if sys.version_info < (3, 10):
        print("  WARNING: Python 3.10 or newer is recommended.")
    print("KERAS_BACKEND =", os.environ.get("KERAS_BACKEND", "(not set; the notebooks set it to 'tensorflow')"))
    print()
    for name in PACKAGES:
        try:
            module = importlib.import_module(name)
            print(f"  [ok]       {name:12s} {getattr(module, '__version__', '')}")
        except Exception as error:
            tag = "optional" if name in OPTIONAL else "MISSING "
            print(f"  [{tag}] {name:12s} {type(error).__name__}: {error}")
    try:
        os.environ.setdefault("KERAS_BACKEND", "tensorflow")
        import tensorflow as tf
        devices = tf.config.list_physical_devices()
        print("\nTensorFlow devices:", [d.name for d in devices] or "none")
        print("GPU available:", bool(tf.config.list_physical_devices("GPU")), "(not needed for these notebooks)")
    except Exception as error:
        print("\nTensorFlow could not be imported:", error)
    print("\nDatasets in", DATA)
    for label, files in DATASETS.items():
        present = all(os.path.exists(os.path.join(DATA, f)) for f in files)
        print(f"  [{'ok' if present else '--'}] {label}")
    print("\nMissing datasets can be fetched with:  python scripts/download_data.py --dataset all")


if __name__ == "__main__":
    main()
