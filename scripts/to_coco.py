"""Convert annotations/annotations.csv to COCO instance-segmentation JSON.

Image width/height are read from the downloaded photos, so run this after
scripts/download_images.py (or after downloading the Drive folder manually).

    python scripts/to_coco.py --images images --out annotations_coco.json
"""
import argparse, csv, json, pathlib
from PIL import Image, ImageOps

CLASSES = ["baruasa", "cucur", "kambewe", "kambose", "ondeonde",
           "pisang goreng", "sanggara banda", "waji"]

ap = argparse.ArgumentParser()
ap.add_argument("--csv", default="annotations/annotations.csv")
ap.add_argument("--images", required=True, help="folder holding <class>/<file> photos")
ap.add_argument("--out", default="annotations_coco.json")
ap.add_argument("--exif-transpose", action="store_true",
                help="report size after EXIF rotation (only if your loader also applies it)")
a = ap.parse_args()

cats = [{"id": i + 1, "name": c} for i, c in enumerate(CLASSES)]
cid = {c["name"]: c["id"] for c in cats}
images, anns, img_id, missing = [], [], {}, []
for r in csv.DictReader(open(a.csv, newline="", encoding="utf-8")):
    p = r["image"]
    if p not in img_id:
        f = pathlib.Path(a.images) / p
        if not f.exists():
            missing.append(p); img_id[p] = None; continue
        im = Image.open(f)
        if a.exif_transpose:
            im = ImageOps.exif_transpose(im)
        img_id[p] = len(images) + 1
        images.append({"id": img_id[p], "file_name": p, "width": im.width, "height": im.height})
    if img_id[p] is None:
        continue
    xs, ys = json.loads(r["all_points_x"]), json.loads(r["all_points_y"])
    seg = [float(v) for xy in zip(xs, ys) for v in xy]
    area = 0.5 * abs(sum(xs[i] * ys[i - 1] - xs[i - 1] * ys[i] for i in range(len(xs))))
    x0, y0 = min(xs), min(ys)
    anns.append({"id": len(anns) + 1, "image_id": img_id[p], "category_id": cid[r["class"]],
                 "segmentation": [seg], "area": area,
                 "bbox": [x0, y0, max(xs) - x0, max(ys) - y0], "iscrowd": 0})
json.dump({"images": images, "annotations": anns, "categories": cats}, open(a.out, "w"))
print(f"{len(images)} images, {len(anns)} instances -> {a.out}")
if missing:
    print(f"WARNING: {len(missing)} images not found, e.g. {missing[:3]}")
