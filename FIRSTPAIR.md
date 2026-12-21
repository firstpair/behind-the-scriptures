# Formalising the Bible and the Talmud on First Pair

slug: behind-the-scriptures
shelf: history, theology, programming, literature
default_edition: full

## Ownership

This repository owns the manuscript, cover, banner, evidence, experiments and the readers. First Pair owns the catalogue, public reader routes and upload records. The release is one English volume. The three accounts are parts of the same book.

## Build

Use the First Pair toolchain and the checks in [BUILD.md](BUILD.md). Publish from a clean source commit already present on the public remote. The First Pair builder calls [the book’s renderers](scripts/press.py) for the paper design and the interactive single-file and chapter readers. Its EPUB imprint and version marker use the same source commit.

```sh
../firstpair/publishing/scripts/build-library-book.sh --repo-root "$PWD"
../firstpair/publishing/scripts/verify-library-book.sh "$PWD/dist"
python3 scripts/check-editions.py dist
epubcheck dist/behind-the-scriptures.epub
node scripts/check-reflow.cjs dist
node scripts/check-hosted.cjs
```

The offline script is identical in the long reader and every chapter. First Pair’s `api/reader.mjs` names its reviewed digest under this slug. If the executable code changes, review it and compare the value printed by `check-editions.py` with the reader policy. The local hosted test serves the book through the First Pair handler with a temporary library entry. Run `node scripts/check-hosted.cjs --live` after deployment.

## Publish

Follow [First Pair’s manual](https://github.com/firstpair/firstpair/blob/main/MANUAL.md). Confirm the full release with the author before uploading. From this source root, review the dry run and publish the same package.

```sh
repo=$PWD
cd ../firstpair
npm run library:publish -- "$repo" --full --lang en --accent "#103e42" --kicker "Finished book" --tags "Lean,AnTT,Bible,Talmud,Formal verification,Concordances" --no-deploy --dry-run
npm run library:publish -- "$repo" --full --lang en --accent "#103e42" --kicker "Finished book" --tags "Lean,AnTT,Bible,Talmud,Formal verification,Concordances" --no-deploy
npm run check:catalog
```

Review and commit the generated First Pair manifests, maps and catalogue changes. Push them and verify the live shelf, both reading routes, the cover and the downloads. Compare the versioned files under `~/icloud/books` with the originals. Copy the verified PDF, EPUB and single-file HTML into `editions/` for the GitHub downloads in a separate distribution commit. The revision printed inside each book remains the source commit.
