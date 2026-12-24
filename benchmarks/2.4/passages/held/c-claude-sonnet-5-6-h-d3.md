# receiptsort

receiptsort is a command-line tool that copies your scanned receipts into a new folder and renames each copy by date, shop and total:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

Your original files are never changed.

## Requirements

- Python 3.11 or later
- Receipts as PDF or JPEG files (HEIC photos are not supported)

## Install

```sh
pip install receiptsort
```

## Usage

Put your scans in a folder, for example `inbox`, and run:

```sh
receiptsort ./inbox --out ./sorted
```

The renamed copies appear in `sorted`. Any receipt that receiptsort can't read is copied to `sorted/unsorted` under its old name.

To see the new names without writing any files, add `--dry-run`:

```sh
receiptsort ./inbox --out ./sorted --dry-run
```

## Licence

MIT
