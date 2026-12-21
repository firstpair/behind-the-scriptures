# Making an edition

Edit the Markdown in [book](book/). The [editorial notes](EDITORIAL.md) describe the three accounts. For the versioned First Pair package use the [publication instructions](FIRSTPAIR.md). The commands below make local reading proofs. Running them replaces the copies in `editions/` with unstamped proofs.

## Build

The design was tested with Python 3.15, Pandoc 3.12.1 and Typst 0.15.1. The scripts use Python’s standard library. The print design uses Baskerville, Avenir Next, STIX Two Text, STIX Two Math, Menlo and Arial Hebrew. Check the page breaks and the Hebrew again if you change fonts.

From the repository root run

```sh
python3 scripts/audit.py
python3 scripts/build.py
```

The second command draws the jacket and banner, updates the contents of the README and typesets the three editions. Temporary files go under `build/`. Changes to the title, subtitle, byline or edition date require a check of `metadata.yaml`, `README.md`, `book.build.json`, the three Typst designs under `style/` and `scripts/build.py`.

## Checks

The [evidence guide](evidence/README.md) describes how to repeat the comparison with both Lean collections. For local reading proofs run

```sh
python3 scripts/check-editions.py
epubcheck editions/behind-the-scriptures.epub
node scripts/check-reflow.cjs
node scripts/check-reader.cjs
node scripts/check-attribution.cjs
node scripts/check-attribution.cjs --book
```

Use Poppler’s `pdfinfo` and `pdftotext`, `unzip`, EPUBCheck, and Node with Playwright and Chromium. The browser tests accept a path to an installed Chrome executable in `CHROME`. If using First Pair’s Node installation, set `NODE_PATH` to its `node_modules` directory.

The reflow test opens every document in the EPUB offline in Chromium. It checks for text or tables spilling outside the screen at seven combinations of width and font size, including double-size type at 320 pixels. It also checks for black body text on white in every chapter. An e-reader may apply its own settings.

The offline tests cover navigation, text size, eight settings for the frogs, twelve attributions in Shevuot, six trials of Esther’s prayer and the midnight exercise. They open all 215 entries across the two water searches at three widths and check the text and links against the evidence. Screenshots go to `build/`. The reader carries its jacket, font settings, scripts and recorded trials in one file. Following outside references needs a connection.

Open the print proof too. Inspect the title page, the two pages of contents, the Hebrew and proof symbols, chapter endings and the longest tables. Recheck the page immediately after the cover in each release format.

For a First Pair build, `python3 scripts/check-editions.py dist` also verifies the reading order, the publication information, the executable script in all 32 files of the chapter reader, and the internal and external references in every format. The [publication instructions](FIRSTPAIR.md) cover the tests with the library’s HTML handler.
