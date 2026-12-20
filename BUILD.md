# Making an edition

The manuscript is in `book/` in reading order. Edit the Markdown there. The [editorial notes](EDITORIAL.md) explain how the Bible chapters fit into the conversion account and where to add the Talmud authors’ contribution.

## Build

The working edition used Python 3.15, Pandoc 3.12.1 and Typst 0.15.1. The scripts use Python’s standard library. The print design uses Baskerville, Avenir Next, STIX Two Text, STIX Two Math, Menlo and Arial Hebrew. Install the fonts or set alternatives with the same writing systems in the two Typst files. Check the page breaks again after changing the type.

From the repository root run

```sh
python3 scripts/audit.py
python3 scripts/build.py
```

The second command draws the jacket, updates the contents in the README and typesets [the three editions](editions/). Temporary files go under `build/`. The cover and title page use fixed type settings. If a title, subtitle, byline or edition date changes, check `metadata.yaml`, `README.md`, `style/cover.typ`, `style/layout.typ` and `scripts/build.py` together.

## Checks

The [evidence guide](evidence/README.md) describes the optional comparison with the two Lean collections. For the reading copies, run

```sh
python3 scripts/check-editions.py
epubcheck editions/behind-the-scriptures.epub
node scripts/check-reader.cjs
```

The first check uses Python and Poppler’s `pdfinfo` and `pdftotext`. The second uses EPUBCheck. The optional browser test needs the Playwright package and Chromium. Set the `CHROME` environment variable to the executable if using an installed browser. The test checks local navigation, absence of external downloads, text size, all eight frog settings, the six Esther experiments and the midnight exercise at three screen widths. It also opens every result in both water searches at each width and compares the text and proof links against the embedded evidence. It leaves screenshots in `build/`.

Open the print proof too. Look at the Hebrew and the proof symbols, each chapter ending and the longest tables. The browser edition carries its jacket, styles and script in one file. Following links to outside sources needs a network connection.
