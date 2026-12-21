from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
readme = root / "README.md"
text = readme.read_text()
before = text.split("## Contents")[0].split("## The proof collections")[0].rstrip()
after = "## The proof collections" + text.split("## The proof collections",1)[1]
chapters = sorted((root / "book").glob("*.md"))
parts = json.loads((root/"style/parts.json").read_text())
groups = {p["start"]:f'{p["number"]} · {p["title"]}' for p in parts}
groups[len(chapters)-3] = "Epilogue and reference"
listing = []
for i,file in enumerate(chapters):
    if i in groups:
        listing.append(f'\n### {groups[i]}\n')
    prefix = f"{i}. " if 0 < i < len(chapters)-3 else "- "
    listing.append(f"{prefix}[{file.read_text().splitlines()[0][2:]}](book/{file.name})")
toc = "\n".join(listing)
readme.write_text(f"{before}\n\n## Contents\n\n{toc}\n\n{after}")
