# receiptsort

receiptsort is a command-line tool that copies scanned receipts into a new folder and renames each copy by date, shop and total. A renamed receipt looks like this:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

Your original files are never changed.

## Requirements

- Python 3.11 or later
- Receipts as PDF or JPEG files (HEIC photos are not read)

## Install

```
pip install receiptsort
```

## Usage

Point it at the folder of scans and give it a folder to write to:

```
receiptsort ./inbox --out ./sorted
```

The renamed copies go into `./sorted`. Any receipt the tool can't read is copied to `./sorted/unsorted` under its old name.

To see the new names before anything is written, add `--dry-run`:

```
receiptsort ./inbox --out ./sorted --dry-run
```

This prints the new names and writes no files.

## Licence

MIT
