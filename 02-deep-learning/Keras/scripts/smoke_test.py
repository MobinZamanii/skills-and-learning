#!/usr/bin/env python3
"""Execute the notebooks in QUICK mode, in temporary copies (the originals are not modified).

Usage:
    python scripts/smoke_test.py                       # all notebooks 01-12
    python scripts/smoke_test.py --notebooks 04 05 12  # selected notebooks
    python scripts/smoke_test.py --timeout 7200

Requires: pip install nbformat nbclient ipykernel   (see requirements.txt)
Executed copies are written to ./smoke_out/ (git-ignored). Data must be available in ./data
(python scripts/download_data.py --dataset all).
"""
import argparse
import glob
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    try:
        import nbformat
        from nbclient import NotebookClient
    except ImportError:
        sys.exit("Please install the testing tools first:  pip install nbformat nbclient ipykernel")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--notebooks", nargs="*", help="notebook numbers, e.g. 04 05 12 (default: all)")
    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell (default 3600)")
    parser.add_argument("--out", default=os.path.join(ROOT, "smoke_out"), help="folder for the executed copies")
    args = parser.parse_args()

    paths = sorted(glob.glob(os.path.join(ROOT, "[0-9][0-9]_*.ipynb")))
    if args.notebooks:
        wanted = {n.zfill(2) for n in args.notebooks}
        paths = [p for p in paths if os.path.basename(p)[:2] in wanted]
    os.makedirs(args.out, exist_ok=True)

    report = []
    for path in paths:
        name = os.path.basename(path)
        nb = nbformat.read(path, as_version=4)
        for cell in nb.cells:
            if cell.cell_type == "code" and "QUICK_MODE = False" in cell.source:
                cell.source = cell.source.replace("QUICK_MODE = False", "QUICK_MODE = True")
        start = time.time()
        try:
            NotebookClient(nb, timeout=args.timeout, kernel_name="python3", resources={"metadata": {"path": ROOT}}).execute()
            status = "OK"
        except Exception as error:
            first_line = str(error).splitlines()[0] if str(error) else ""
            status = f"FAILED: {type(error).__name__}: {first_line}"
        nbformat.write(nb, os.path.join(args.out, name))
        report.append((name, status, time.time() - start))
        print(f"{status[:90]:92s} {name} ({report[-1][2]:.0f} s)", flush=True)

    failed = [r for r in report if not r[1].startswith("OK")]
    print(f"\n{len(report) - len(failed)} of {len(report)} notebooks executed without error. Executed copies: {args.out}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
