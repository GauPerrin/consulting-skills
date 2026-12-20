"""Zip each plugin into dist/ for upload in Cowork (Customize > Plugins > Add > Upload plugin).

Usage: python tools/build_zips.py
"""
import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for plugin in sorted((ROOT / "plugins").iterdir()):
        target = dist / f"{plugin.name}.zip"
        files = [f for f in sorted(plugin.rglob("*")) if f.is_file() and "__pycache__" not in f.parts]
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for file in files:
                archive.write(file, file.relative_to(plugin).as_posix())
        print(f"{target.relative_to(ROOT)}: {len(files)} files, {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
