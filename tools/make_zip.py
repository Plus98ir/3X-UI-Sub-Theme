"""Build the site downloads: docs/download/3X-UI-Sub-Theme.zip and docs/download/sub.html.

Run from anywhere:  python tools/make_zip.py
Run it after every change to sub.html (the website's Download buttons point at these files).
The zip is reproducible (fixed timestamps), so it only changes when its contents change.
"""
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs" / "download"
ZIP = OUT_DIR / "3X-UI-Sub-Theme.zip"
FILES = ["sub.html", "README.md", "README.fa.md", "LICENSE"]
STAMP = (2026, 1, 1, 0, 0, 0)


def build_pack(sub_path: Path, zip_path: Path, html_out: Path, folder_name: str) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    html_out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in FILES:
            src = sub_path if name == "sub.html" else (ROOT / name)
            info = zipfile.ZipInfo(f"{folder_name}/{name}", STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, src.read_bytes())
    shutil.copyfile(sub_path, html_out)
    print(f"{zip_path.relative_to(ROOT)}: {zip_path.stat().st_size / 1024:.0f} KB")
    print(f"{html_out.relative_to(ROOT)}: {html_out.stat().st_size / 1024:.0f} KB")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_pack(ROOT / "sub.html", ZIP, OUT_DIR / "sub.html", "3X-UI-Sub-Theme")
    themes_dir = ROOT / "themes"
    if themes_dir.is_dir():
        for sub in sorted(themes_dir.glob("*/sub.html")):
            slug = sub.parent.name
            build_pack(
                sub,
                OUT_DIR / f"3X-UI-Sub-Theme-{slug}.zip",
                OUT_DIR / slug / "sub.html",
                f"3X-UI-Sub-Theme-{slug}",
            )


if __name__ == "__main__":
    main()
