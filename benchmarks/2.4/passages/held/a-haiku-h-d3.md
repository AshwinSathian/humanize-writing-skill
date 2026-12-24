# receiptsort

receiptsort copies scanned receipts into a new folder and renames each copy by its date, shop, and total. The original files are never changed.

For example, a receipt dated 14 March 2026, from Greenleaf Grocers, with a total of 18.40 is named:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

## Requirements

- Python 3.11 or later
- Receipts as PDF or JPEG files. HEIC photos are not supported.

## Install

```
pip install receiptsort
```

## Use

Copy and rename the receipts in `./inbox` into `./sorted`:

```
receiptsort ./inbox --out ./sorted
```

To see the new names without writing any files, add `--dry-run`:

```
receiptsort ./inbox --out ./sorted --dry-run
```

Receipts that receiptsort can't read are copied to a folder called `unsorted` inside the output folder, keeping their original names.

## Licence

MIT
