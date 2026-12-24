# receiptsort

Copies scanned receipts into a new folder and renames each copy by date, shop and total.

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

## Requirements

- Python 3.11 or later

## Install

```sh
pip install receiptsort
```

## Usage

```sh
receiptsort ./inbox --out ./sorted
```

This reads the receipts in `./inbox` and writes renamed copies to `./sorted`.

To see the new names without writing any files:

```sh
receiptsort ./inbox --out ./sorted --dry-run
```

## What it reads

- PDF and JPEG files. HEIC photos are not supported; convert them to JPEG first.

## Unreadable receipts

If receiptsort can't read a receipt, it copies the file into a folder called `unsorted` inside the output folder, keeping the original name.

## Your files

Original files are never changed. receiptsort only writes copies to the output folder.

## Licence

MIT
