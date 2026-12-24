# receiptsort

receiptsort is a command-line tool that copies scanned receipts into a new folder and renames each copy by date, shop and total. A scan called `scan0042.pdf` becomes:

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

Put your scanned receipts in a folder, for example `inbox`. To see the new names first without writing any files, run:

```
receiptsort ./inbox --out ./sorted --dry-run
```

Then run it without `--dry-run` to make the renamed copies in `sorted`:

```
receiptsort ./inbox --out ./sorted
```

## Supported files

receiptsort reads PDF and JPEG files. It does not read HEIC, the default photo format on many iPhones, so convert those photos to JPEG first.

## Receipts it can't read

If receiptsort can't read a receipt, it copies the file, with its old name, to a folder called `unsorted` inside the output folder. In the example above, that is `./sorted/unsorted`. Check there after each run for anything you need to rename by hand.

## Licence

MIT
