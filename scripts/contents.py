from pathlib import Path

root = Path(__file__).resolve().parents[1]
readme = root / "README.md"
text = readme.read_text()
before = text.split("## Contents")[0].split("## The proof collections")[0].rstrip()
after = "## The proof collections" + text.split("## The proof collections",1)[1]
chapters = sorted((root / "book").glob("*.md"))
toc = "\n".join(f"- [{file.read_text().splitlines()[0][2:]}](book/{file.name})" for file in chapters)
readme.write_text(f"{before}\n\n## Contents\n\n{toc}\n\n{after}")
