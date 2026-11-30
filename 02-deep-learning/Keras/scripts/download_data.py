#!/usr/bin/env python3
"""Download the public datasets used by the notebooks into ./data (next to the notebooks).

Usage:
    python scripts/download_data.py --dataset all
    python scripts/download_data.py --dataset yeast abalone splice wdbc
    python scripts/download_data.py --dataset tcga flowers --force

For every UCI dataset the script tries, in this order:
    1. the classic file URL (archive.ics.uci.edu/ml/machine-learning-databases/...),
    2. the zip archive of the new UCI site (archive.ics.uci.edu/static/public/<id>/<name>.zip),
and rejects HTML error pages. If both fail, download the file manually from the dataset page
(see docs/DATASETS.md) and put it where data/README.md says. Afterwards run:

    python scripts/verify_data.py
"""
import argparse
import hashlib
import os
import shutil
import sys
import tarfile
import tempfile
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
UCI = "https://archive.ics.uci.edu/ml/machine-learning-databases"
UCI_ZIP = "https://archive.ics.uci.edu/static/public"
VGG = "https://www.robots.ox.ac.uk/~vgg/data/flowers/102"

# UCI single-file datasets: name -> (target path relative to data/, classic URL, zip URL, file name inside the zip)
UCI_FILES = {
    "yeast": ("yeast.data", f"{UCI}/yeast/yeast.data", f"{UCI_ZIP}/110/yeast.zip", "yeast.data"),
    "abalone": ("abalone.data", f"{UCI}/abalone/abalone.data", f"{UCI_ZIP}/1/abalone.zip", "abalone.data"),
    "splice": (os.path.join("splice", "splice.data"), f"{UCI}/molecular-biology/splice-junction-gene-sequences/splice.data",
               f"{UCI_ZIP}/69/molecular+biology+splice+junction+gene+sequences.zip", "splice.data"),
    "wdbc": (os.path.join("wdbc", "wdbc.data"), f"{UCI}/breast-cancer-wisconsin/wdbc.data",
             f"{UCI_ZIP}/17/breast+cancer+wisconsin+diagnostic.zip", "wdbc.data"),
}
TCGA_URL = f"{UCI}/00401/TCGA-PANCAN-HiSeq-801x20531.tar.gz"
TCGA_ZIP = f"{UCI_ZIP}/401/gene+expression+cancer+rna+seq.zip"
FLOWERS = [(f"{VGG}/102flowers.tgz", "102flowers.tgz", "52808999861908f626f3c1f4e79d11fa"),
           (f"{VGG}/imagelabels.mat", "imagelabels.mat", "e0620be6f572b9609742df49c70aed4d"),
           (f"{VGG}/setid.mat", "setid.mat", "a5357ecc9cb78c4bef273ce3793fc85c")]

NAMES = list(UCI_FILES) + ["tcga", "flowers"]


def md5_of(path):
    digest = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def looks_like_html(path):
    with open(path, "rb") as f:
        head = f.read(512).lstrip().lower()
    return head.startswith((b"<!doctype html", b"<html"))


def download(url, target):
    """Download url to target; raise if the result is missing, tiny, or an HTML page."""
    os.makedirs(os.path.dirname(target), exist_ok=True)
    urllib.request.urlretrieve(url, target)
    if os.path.getsize(target) < 200 or looks_like_html(target):
        os.remove(target)
        raise RuntimeError("the server returned a web page or an empty file")


def safe_extract_tar(archive, destination):
    root = os.path.realpath(destination)
    with tarfile.open(archive) as tar:
        for member in tar.getmembers():
            if not os.path.realpath(os.path.join(destination, member.name)).startswith(root):
                raise RuntimeError(f"Unsafe path in archive: {member.name}")
        tar.extractall(destination)


def extract_member_from_zip(zip_path, wanted_name, target):
    with zipfile.ZipFile(zip_path) as z:
        matches = [n for n in z.namelist() if os.path.basename(n) == wanted_name]
        if not matches:
            raise RuntimeError(f"'{wanted_name}' not found in the zip archive")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with z.open(matches[0]) as src, open(target, "wb") as dst:
            shutil.copyfileobj(src, dst)


def fetch_uci_file(name, force):
    rel, url, zip_url, inner = UCI_FILES[name]
    target = os.path.join(DATA, rel)
    if os.path.exists(target) and not force:
        print(f"[skip] {name}: already present")
        return True
    errors = []
    try:
        print(f"[get]  {url}")
        download(url, target)
        print(f"[ok]   {name}")
        return True
    except Exception as error:
        errors.append(f"classic URL: {error}")
    try:
        print(f"[get]  {zip_url}")
        with tempfile.TemporaryDirectory() as tmp:
            zpath = os.path.join(tmp, "data.zip")
            download(zip_url, zpath)
            extract_member_from_zip(zpath, inner, target)
        print(f"[ok]   {name} (from the zip archive)")
        return True
    except Exception as error:
        errors.append(f"zip archive: {error}")
    print(f"[FAIL] {name}: " + " | ".join(errors) + f"\n       Download '{inner}' manually (docs/DATASETS.md) and save it as {target}")
    return False


def fetch_tcga(force):
    folder = os.path.join(DATA, "tcga_pancan")
    if os.path.exists(os.path.join(folder, "data.csv")) and os.path.exists(os.path.join(folder, "labels.csv")) and not force:
        print("[skip] tcga: already present")
        return True
    os.makedirs(folder, exist_ok=True)
    archive = os.path.join(folder, "TCGA-PANCAN-HiSeq-801x20531.tar.gz")
    errors = []
    try:
        print(f"[get]  {TCGA_URL}  (about 70 MB)")
        download(TCGA_URL, archive)
        safe_extract_tar(archive, folder)
        print("[ok]   tcga")
        return True
    except Exception as error:
        errors.append(f"classic URL: {error}")
    try:
        print(f"[get]  {TCGA_ZIP}")
        with tempfile.TemporaryDirectory() as tmp:
            zpath = os.path.join(tmp, "data.zip")
            download(TCGA_ZIP, zpath)
            with zipfile.ZipFile(zpath) as z:
                z.extractall(tmp)
            for dirpath, _, files in os.walk(tmp):
                for fn in files:
                    full = os.path.join(dirpath, fn)
                    if fn.endswith((".tar.gz", ".tgz")):
                        safe_extract_tar(full, folder)
                    elif fn in ("data.csv", "labels.csv"):
                        shutil.copy(full, os.path.join(folder, fn))
        print("[ok]   tcga (from the zip archive)")
        return True
    except Exception as error:
        errors.append(f"zip archive: {error}")
    print("[FAIL] tcga: " + " | ".join(errors) + f"\n       Download the archive manually (docs/DATASETS.md) and put it (or data.csv and labels.csv) into {folder}")
    return False


def fetch_flowers(force):
    folder = os.path.join(DATA, "flowers102")
    if all(os.path.exists(os.path.join(folder, p)) for p in ("imagelabels.mat", "setid.mat", "jpg")) and not force:
        print("[skip] flowers: already present")
        return True
    for url, name, md5 in FLOWERS:
        target = os.path.join(folder, name)
        if force or not os.path.exists(target):
            try:
                print(f"[get]  {url}")
                download(url, target)
            except Exception as error:
                print(f"[FAIL] flowers: {error}\n       Download the three files manually from https://www.robots.ox.ac.uk/~vgg/data/flowers/102/ into {folder}")
                return False
        if md5_of(target) != md5:
            print(f"[WARN] flowers: checksum of {name} differs from the expected value (the file may have changed or be corrupted)")
    try:
        safe_extract_tar(os.path.join(folder, "102flowers.tgz"), folder)
    except Exception as error:
        print(f"[FAIL] flowers: could not extract 102flowers.tgz ({error})")
        return False
    print("[ok]   flowers")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dataset", nargs="+", default=["all"], help="all, or any of: " + ", ".join(NAMES))
    parser.add_argument("--force", action="store_true", help="download again even if the files exist")
    args = parser.parse_args()
    names = NAMES if "all" in args.dataset else args.dataset
    unknown = [n for n in names if n not in NAMES]
    if unknown:
        parser.error(f"unknown dataset(s): {unknown}")
    results = {}
    for n in names:
        results[n] = fetch_tcga(args.force) if n == "tcga" else fetch_flowers(args.force) if n == "flowers" else fetch_uci_file(n, args.force)
    print("\nSummary:", {n: ("ok" if ok else "FAILED") for n, ok in results.items()})
    print("Next: python scripts/verify_data.py")
    sys.exit(0 if all(results.values()) else 1)


if __name__ == "__main__":
    main()
