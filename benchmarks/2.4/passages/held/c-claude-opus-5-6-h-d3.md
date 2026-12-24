# receiptsort

receiptsort is a command-line tool that copies scanned receipts into a new folder and renames each copy by date, shop and total. A copied receipt ends up with a name like this:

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

Put your scanned receipts in a folder, such as `inbox`. To see the new names before any files are written, run:

```
receiptsort ./inbox --out ./sorted --dry-run
```

To make the renamed copies in `sorted`, run the same command without `--dry-run`:

```
receiptsort ./inbox --out ./sorted
```

Receipts that the tool can't read are copied to `sorted/unsorted` with their old names, so check that folder after a run.

## Supported files

receiptsort reads PDF and JPEG files. It does not read HEIC, the default photo format on many iPhones, so convert those photos to JPEG first.

## Licence

MIT
