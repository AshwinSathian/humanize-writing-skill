# receiptsort

receiptsort is a command-line tool that tidies a folder of scanned receipts. It copies each receipt into a new folder and names the copy after its date, shop and total, for example:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

Your original files are never changed.

## Requirements

- Python 3.11 or later

## Install

```
pip install receiptsort
```

## Usage

Point receiptsort at the folder holding your scans and tell it where to put the renamed copies:

```
receiptsort ./inbox --out ./sorted
```

Here `./inbox` is the folder of scanned receipts and `./sorted` is where the copies go.

To see the new names without writing any files, add `--dry-run`:

```
receiptsort ./inbox --out ./sorted --dry-run
```

## Supported files

receiptsort reads PDF and JPEG files. It does not read HEIC photos, so convert those to JPEG first.

## Receipts it can't read

If receiptsort can't read a receipt, it copies the file into a folder called `unsorted` inside the output folder (`./sorted/unsorted` in the example above) and keeps its original name. You can then rename those by hand.

## Licence

MIT
