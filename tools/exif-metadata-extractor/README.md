# exif-metadata-extractor

Two related tools for inspecting image files: a basic image-file lister and an
EXIF/GPS metadata extractor.

## What it does

### `image_search.py`

Walks a directory and lists every image file it can open with PIL, showing
file path, file size, extension, image format, width, height, and color type.
Results are printed as a PrettyTable sorted by file size (largest first).

### `exif_gps_mapper.py`

Walks a directory of JPEG files and, for each one, extracts:

- EXIF timestamp (`DateTimeOriginal`), camera make, and camera model
- GPS coordinates (if present), converted from the EXIF degrees/minutes/seconds
  format to decimal lat/lon

Results are printed as a PrettyTable and also exported to a CSV file with the
columns `File,Lat,Lon,TimeStamp,Make,Model` — one row per processed file. Rows
for images with no GPS EXIF data (or that aren't valid image files) still get
a row, with empty lat/lon.

## How to run

```bash
python image_search.py
```

When prompted, enter a directory to scan, e.g.:

```
Enter a directory: sample_images
```

```bash
python exif_gps_mapper.py
```

When prompted, enter a directory to scan, e.g.:

```
Please enter a firectory path: sample_images
```

Then, when prompted for a CSV output path, either enter a path or press enter
to accept the default (`exif_results.csv`), e.g.:

```
Enter a path for the CSV output (default: exif_results.csv): exif_results.csv
```

The CSV output path can also be passed as the second command-line argument to
skip the prompt:

```bash
python exif_gps_mapper.py sample_images exif_results.csv
```

(Note: the first CLI arg is not consumed by the script — the directory is
always read from the interactive prompt — so a directory argument, if passed,
is ignored; only `sys.argv[2]` is used, for the CSV path.)

## Dependencies

- `Pillow` (`PIL`)
- `prettytable`

Install with:

```bash
pip install Pillow prettytable
```

## Sample data

`sample_images/` contains five test images (`Turtle.jpg`, `barn.jpg`,
`kinderscout.jpg`, `png.png`, `zzz.jpg`) carried over from the original
coursework. Some have GPS EXIF data, some don't, and `png.png` is not a JPEG —
useful for exercising both the happy path and the "no GPS data" / "not a
valid file" branches of `exif_gps_mapper.py`.
