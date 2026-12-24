# receiptsort

receiptsort is a command-line tool that copies scanned receipts into a new folder and renames each copy by date, shop and total. A scan called something like `scan_0042.pdf` comes out as:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

Your original files are never changed.

## Install

You need Python 3.11 or later.

```
pip install receiptsort
```

## Use

Give it the folder that holds your receipts and the folder where the renamed copies should go:

```
receiptsort ./inbox --out ./sorted
```

To see the new names before anything is copied, add `--dry-run`. It prints the names and writes no files:

```
receiptsort ./inbox --out ./sorted --dry-run
```

## What it reads

receiptsort reads PDF and JPEG files. It does not read HEIC photos.

A receipt it can't read is copied to a folder called `unsorted` inside the output folder, with its old name.

## Licence

MIT
