# receiptsort

receiptsort is a command-line tool that copies scanned receipts into a new folder and renames each copy by date, shop and total. A renamed receipt looks like this:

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

Put your scanned receipts in a folder, such as `inbox`, and preview the new names first:

```
receiptsort ./inbox --out ./sorted --dry-run
```

This prints the new names and writes no files. To make the renamed copies in `./sorted`, run the same command without `--dry-run`:

```
receiptsort ./inbox --out ./sorted
```

## Supported files

receiptsort reads PDF and JPEG files. It does not read HEIC, the default photo format on many iPhones, so convert those photos to JPEG first.

## Receipts it can't read

If receiptsort can't read a receipt, it copies the file under its old name to a folder called `unsorted` inside the output folder. With the command above, that is `./sorted/unsorted`.

## Licence

MIT
