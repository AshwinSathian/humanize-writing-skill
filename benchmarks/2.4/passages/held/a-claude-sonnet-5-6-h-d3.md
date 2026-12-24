# receiptsort

A command-line tool that copies your scanned receipts into a new folder and renames each copy by date, shop and total:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

Your original files are never changed.

## Install

receiptsort needs Python 3.11 or later.

```sh
pip install receiptsort
```

## Usage

Put your scanned receipts in a folder, for example `inbox`, and run:

```sh
receiptsort ./inbox --out ./sorted
```

The renamed copies appear in `./sorted`.

To see the new names first without writing any files, add `--dry-run`:

```sh
receiptsort ./inbox --out ./sorted --dry-run
```

## Supported files

receiptsort reads PDF and JPEG files. It does not read HEIC photos.

## Unreadable receipts

If receiptsort can't read a receipt, it copies it to `unsorted` inside the output folder (here, `./sorted/unsorted`) and keeps its old name.

## Licence

MIT
