# Traditional Buton Food Instance Segmentation Dataset

Polygon (instance-level) annotations for **eight traditional foods from Buton, Southeast Sulawesi, Indonesia**, a cuisine that is absent from existing food-image datasets.

This repository holds the **photographs, annotations, manifest and scripts**.

## Contents

| Path | Description |
|---|---|
| `images/<class>/<file>` | The 472 photographs (JPEG, 2592×1456 or 2592×1728 px, ~704 MB in total) |
| `annotations/annotations.csv` | One row per instance: `image`, `class`, `all_points_x`, `all_points_y` (polygon vertices in pixels, original image orientation) |
| `annotations/manifest.csv` | One row per image: `image`, `class`, `n_regions` |
| `annotations/stats.json` | Counts per class |
| `scripts/download_images.py` | Optional: downloads the same photos from the Google Drive mirror and checks them against the manifest |
| `scripts/to_coco.py` | Converts the CSV to COCO instance-segmentation JSON (reads image sizes from the photos) |

## Classes and counts

472 images, 1,219 annotated instances. Each image shows a single food class.

| Class | Images | Instances |
|---|---:|---:|
| baruasa | 71 | 196 |
| cucur | 17 | 17 |
| kambewe | 58 | 219 |
| kambose | 44 | 44 |
| ondeonde | 107 | 459 |
| pisang goreng | 43 | 88 |
| sanggara banda | 55 | 55 |
| waji | 77 | 141 |

The classes are imbalanced: cucur, kambose and sanggara banda have few instances. Report per-class results with confidence intervals.

## Getting the photos

The photos are in `images/`, so cloning the repository is enough (about 700 MB):

```bash
git clone https://github.com/randoago/buton-food-dataset.git
cd buton-food-dataset
pip install pillow
python scripts/to_coco.py --images images --out annotations_coco.json
```

A mirror of the original files is kept in a public Google Drive folder: <https://drive.google.com/drive/folders/1KoxTFLQBLIlkoMOnFiZncPg2k_SZ9rxz>. `scripts/download_images.py` fetches from it, but `gdown` may list at most 50 files per folder, so the repository copy is the recommended source.

## Recommended evaluation practice

Several photos of the same plate were taken in a row, so near-duplicate images exist. A random image-level split leaks near-duplicates between training and test sets and inflates the scores. Group near-duplicates before splitting, for example by perceptual-hash clusters or by capture session or time block, and use grouped k-fold cross-validation.

## Notes and known issues

- **Annotation snapshot.** This release is built from the annotation export `annotations_single_from_drive.csv`, which contains 519 images and 1,266 instances across 10 classes. This repository keeps the 8 classes used in the accompanying paper. *kasuami* (34 instances) and *tuli-tuli* (13 instances) are excluded because they have too few samples.
- **Paper counts.** The conference paper reports 510 images and 1,294 instances, which come from an earlier annotation state. Use the counts in this repository when you cite the release.
- **Label fix.** In the source export, one instance (`kambewe/IMG_2351.JPG`) had the misspelled folder and label `kambwew`. It is mapped to `kambewe` here.
- **Metadata removed.** The photos in `images/` had their EXIF/XMP metadata (camera serial number, GPS block, thumbnails) removed. The compressed image data is byte-for-byte unchanged from the originals.
- **Orientation.** Polygons are in the pixel coordinates of the stored files. Because the EXIF orientation tag was removed, every viewer shows the photos in their stored orientation, which matches the annotations. One photo (`waji/IMG_2070.JPG`) originally carried a rotate-90° tag. It now displays in its stored landscape orientation.
- **People in photos.** The photos show food. A thumbnail review of all 472 photos found no people. If you find an identifiable person, open an issue and the photo will be removed from the release.

## Copyright registration

The dataset is registered with the Directorate General of Intellectual Property, Ministry of Law of the Republic of Indonesia (*Surat Pencatatan Ciptaan*, Law No. 28 of 2014 on Copyright):

| | |
|---|---|
| Registration number | 001224028 |
| Application | EC002026060846, 7 May 2026 |
| Registered title | *Dataset Citra Makanan Khas Buton* |
| Type of work | Database (*Basis Data*) |
| Copyright holder | LPPM Universitas Muhammadiyah Buton |
| First published | 10 April 2026, Baubau |
| Protection | 50 years from first publication |

The certificate itself is not included in this repository.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): free for non-commercial use with attribution. See `LICENSE`.

## Citation

If you use this dataset, please cite:

> Rando, Slamet, A., & Asruddin, M. A. R. (2026). *Traditional Buton Food Instance Segmentation Dataset* [Data set]. GitHub. https://github.com/randoago/buton-food-dataset

The accompanying paper, *Rethinking Food Image Recognition for Underrepresented Cuisines: The Case of Traditional Buton Foods*, is not yet published. Its citation details will be added here once it is.

## Authors

Rando, Agus Slamet and Muhammad Abdur Rasyid Asruddin, Muhammadiyah Buton University, Baubau, Indonesia.
