# receiptsort

A command-line tool that copies scanned receipts (PDF or JPEG) into a new folder and renames each copy by date, shop and total:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

Your original files are never changed.

## Install

You need Python 3.11 or later.

```sh
pip install receiptsort
```

## Use

Put your scanned receipts in a folder, for example `inbox`. From the folder that contains it, preview the new names without writing any files:

```sh
receiptsort ./inbox --out ./sorted --dry-run
```

Then run it without `--dry-run` to make the renamed copies in `sorted`:

```sh
receiptsort ./inbox --out ./sorted
```

## Files it can't read

Receipts that receiptsort can't read are copied to `sorted/unsorted` (an `unsorted` folder inside your output folder) under their old names, so check there after a run.

HEIC photos are not supported. If your receipts are in HEIC format, convert them to JPEG first.

## Licence

MIT
