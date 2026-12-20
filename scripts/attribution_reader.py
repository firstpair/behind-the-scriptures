#!/usr/bin/env python3
"""Prepare the self-contained exercise for The objection with two owners."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "evidence/attribution.html"


def render():
    rows = json.loads((ROOT/"evidence/attribution.json").read_bytes())["trials"]
    reports = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    code = (ROOT/"style/attribution.js").read_text(encoding="utf-8")
    css = (ROOT/"style/attribution.css").read_text(encoding="utf-8")
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The objection with two owners · Shevuot 34a</title>
<style>
body{{margin:0;background:#fcf8ef;color:#102e33;font:1.13rem/1.55 Charter,Georgia,serif}}
main{{margin:0 auto;max-width:42rem;padding:clamp(.7em,4vw,2em)}}
header{{border-bottom:1px solid #bc9563}}
header p{{font:600 .78rem/1.4 "Avenir Next",system-ui,sans-serif;text-transform:uppercase;letter-spacing:.1em;color:#8b4021}}
h1{{font-size:clamp(1.85rem,6vw,2.4rem);line-height:1.11;margin:.35em 0 .5em}}
footer{{font-size:1rem}}
a{{color:#135658;text-underline-offset:.16em}}
a:focus-visible{{outline:3px solid #ac541b;outline-offset:3px}}
{css}</style>
</head>
<body><main>
<header><p>Behind the Scriptures · Shevuot 34a:4</p>
<h1>The objection with two owners</h1></header>
<p id="place">Twelve files, one catalogue. Which changes can a proof detect?
These are recorded decisions from Lean 4.35.0. You can explore them offline.</p>
<noscript>Enable JavaScript to use the controls. Four files compiled. In those files
the two copies agreed and the keys matched. Just one kept both the words and
the attribution of the revised edition.</noscript>
<footer>Compare the
<a href="https://www.sefaria.org/Shevuot.34a.4?lang=bi">passage</a>
with the
<a href="https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/ManyOrsWithoutAPriest.lean">Lean file</a>.
These links open external sources.</footer>
</main>
<script id="trials" type="application/json">{reports}</script>
<script>{code}
mountAttribution(document.getElementById("place"),
  JSON.parse(document.getElementById("trials").textContent))
</script></body></html>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        if render().encode() != DEST.read_bytes():
            raise SystemExit("The attribution exercise is out of date.")
    else:
        DEST.write_bytes(render().encode())
