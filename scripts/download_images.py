"""Download the photos of the 8 classes from the public Google Drive folder.

    pip install gdown pillow
    python scripts/download_images.py --out images

gdown may list at most 50 files per Drive folder. The script compares the result
with annotations/manifest.csv and lists any missing photo. If photos are missing,
download the class folders from the Drive web page (Download) or mount Drive in
Google Colab, and place them as images/<class>/<file>.
"""
import argparse, csv, pathlib
import gdown

DRIVE_ROOT = "https://drive.google.com/drive/folders/1KoxTFLQBLIlkoMOnFiZncPg2k_SZ9rxz"
FOLDERS = {  # class -> Drive folder id (sub-folders of the root above)
    "baruasa": "1bCvdo5ocZfRXsmSDm7VlFYv1P77h3Akt",
    "cucur": "16903quEiRDY4lgMzg4M1q7yXzHj8GBb6",
    "kambewe": "1DHfCyqzgzsEg3arkFF639IDfJVgb_Lmz",
    "kambose": "1SwXMAYH4OA-TffUw9v7EymTzLo2jtI7k",
    "ondeonde": "1XWmZuiZbbYLGSz0LxsZ_9COJcHaV-6xf",
    "pisang goreng": "1yF6fHYEcvJqcINBRPv84ndlzkWFgFNe7",
    "sanggara banda": "16tkKuPTUwiDyiBopC3rO1qQcYGcpQMWo",
    "waji": "1AXrZCgVqUaKXqwNLZHWjMqF9nu5YRCO4",
}

ap = argparse.ArgumentParser()
ap.add_argument("--out", default="images")
a = ap.parse_args()
out = pathlib.Path(a.out)
for cls, fid in FOLDERS.items():
    gdown.download_folder(id=fid, output=str(out / cls), quiet=True, remaining_ok=True)

need = [r["image"] for r in csv.DictReader(open("annotations/manifest.csv", encoding="utf-8"))]
missing = [p for p in need if not (out / p).exists()]
print(f"{len(need) - len(missing)}/{len(need)} annotated photos present in {out}/")
if missing:
    print("Missing (download manually from", DRIVE_ROOT + "):")
    for p in missing:
        print("  ", p)
