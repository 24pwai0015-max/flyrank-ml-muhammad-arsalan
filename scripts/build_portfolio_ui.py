"""Publish the canonical FlyRank homepage into the Netlify directory."""
from pathlib import Path
from shutil import copyfile

def main():
    root = Path(__file__).resolve().parents[1]
    copyfile(root / "portfolio/index.html", root / "docs/index.html")

if __name__ == "__main__":
    main()
