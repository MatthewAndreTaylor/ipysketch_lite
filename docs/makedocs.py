# /// script
# dependencies = [
#   "IPython",
#   "sphinx",
#   "sphinx-book-theme",
#   "pillow",
#   "anywidget==0.9.21",
# ]
# ///

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run_sphinx(repo_root: Path, *args: str) -> None:
    subprocess.run(
        [sys.executable, "-m", "sphinx", *args],
        cwd=repo_root,
        check=True,
    )


def run_apidoc(repo_root: Path, *args: str) -> None:
    subprocess.run(
        [sys.executable, "-m", "sphinx.ext.apidoc", *args],
        cwd=repo_root,
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the Sphinx documentation")
    parser.add_argument("--clean", action="store_true", help="Remove the docs build directory")
    parser.add_argument("--minify", action="store_true", help="Reserved for HTML minification")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    docs_dir = repo_root / "docs"
    build_dir = docs_dir / "build"

    if args.clean:
        print("Cleaning build and html directories...")
        shutil.rmtree(build_dir, ignore_errors=True)

    run_apidoc(repo_root, "--no-toc", "-o", str(docs_dir), "ipysketch_lite")
    run_sphinx(repo_root, "-M", "html", str(docs_dir), str(build_dir), "-W")

    if args.minify:
        print("Minifying HTML...")
        raise NotImplementedError("HTML minification is not implemented yet.")


if __name__ == "__main__":
    main()
