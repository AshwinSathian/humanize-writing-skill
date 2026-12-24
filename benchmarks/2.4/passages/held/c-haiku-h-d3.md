# receiptsort

receiptsort copies scanned receipts into a new folder and renames each copy by its date, shop, and total. Your originals are never changed.

For example, a receipt from Greenleaf Grocers dated 14 March 2026 for 18.40 becomes:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

## Requirements

- Python 3.11 or later

## Install

```
pip install receiptsort
```

## Usage

Point it at a folder of receipts and choose where the sorted copies should go:

```
receiptsort ./inbox --out ./sorted
```

To see the new names without writing any files, add `--dry-run`:

```
receiptsort ./inbox --out ./sorted --dry-run
```

## Supported files

- PDF and JPEG files are read.
- HEIC photos are not read. Convert them to JPEG first.

Receipts that receiptsort can't read are copied to an `unsorted` folder inside the output folder, keeping their original names.

## Licence

MIT
