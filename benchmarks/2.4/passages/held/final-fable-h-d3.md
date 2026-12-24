# receiptsort

receiptsort is a command-line tool that copies scanned receipts into a new folder and renames each copy by date, shop and total. A renamed receipt looks like this:

```
2026-03-14_greenleaf-grocers_18.40.pdf
```

It reads PDF and JPEG files. It does not read HEIC photos.

## Install

receiptsort needs Python 3.11 or later.

```
pip install receiptsort
```

## Use

```
receiptsort ./inbox --out ./sorted
```

This reads the receipts in `./inbox` and puts the renamed copies in `./sorted`. The original files are never changed.

A receipt that receiptsort can't read is copied to `./sorted/unsorted` under its old name.

To see the new names before anything is written, add `--dry-run`. It prints the names and writes no files.

```
receiptsort ./inbox --out ./sorted --dry-run
```

## Licence

MIT
