# receiptsort

receiptsort copies scanned receipts into a new folder and renames each copy by its date, shop, and total. For example, `2026-03-14_greenleaf-grocers_18.40.pdf`.

Your original files are never changed.

## Requirements

- Python 3.11 or later
- Receipts as PDF or JPEG files. HEIC photos are not supported.

## Install

```
pip install receiptsort
```

## Usage

Sort every receipt in `./inbox` into `./sorted`:

```
receiptsort ./inbox --out ./sorted
```

Receipts that receiptsort can't read are copied to an `unsorted` folder inside the output folder, keeping their original names.

To see the new names without writing any files, add `--dry-run`:

```
receiptsort ./inbox --out ./sorted --dry-run
```

## Licence

MIT
