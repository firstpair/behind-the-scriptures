#!/usr/bin/env python3
"""Typeset the Markdown text for paper, e-readers and browsers."""
from base64 import b64encode
import datetime
from html import escape
import json
from pathlib import Path
import os
import re
import subprocess as sp
import sys

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
BUILD = Path("build")
ED = Path("editions")
for directory in BUILD, ED:
    directory.mkdir(exist_ok=True)
chapters = sorted(Path("book").glob("*.md"))
meta = {key:value for key,value in re.findall(r"^([\w_]+): (.+)$",Path("metadata.yaml").read_text(),re.M)}
title = meta["title"]
stem = meta["title_stem"]
base = ED / stem
repo = "https://github.com/firstpair/behind-the-scriptures"
date = datetime.datetime.fromisoformat(meta["date"]).replace(tzinfo=datetime.timezone.utc)
os.environ.setdefault("SOURCE_DATE_EPOCH", str(int(date.timestamp())))
def run(*cmd):
    sp.run(cmd,check=True)

def combine():
    refs=re.compile(r"\]\(([\w\-]+\.md)#([\w\-]+)\)")
    def resolve(m):
        file=Path("book")/m[1]
        assert file in chapters, file
        keys=[re.sub(r"[^\w -]","",s.lower()).replace(" ","-")
              for s in re.findall(r"^#+ (.*)$",file.read_text(),re.M)]
        assert m[2] in keys,(file,m[2])
        return "](#"+m[2]+")"
    body="\n\n".join(refs.sub(resolve,p.read_text()) for p in chapters)
    assert not re.search(r"\]\([^)]*\.md#", re.sub(r"\]\(https://[^)]+\)", "", body))
    Path("build/complete.md").write_text(body)

def pandoc(target,*args):
    run("pandoc","--from=markdown+smart","--to="+target,"--syntax-highlighting=none",
        "--wrap=none",*args,"build/complete.md")

def jacket():
    run(sys.executable,"scripts/engraving.py")
    run("typst","compile","--root",".","--format","png","--ppi","240",
        "style/cover.typ","cover/cover.png")

def pdf():
    pandoc("typst","-o","build/body.typ")
    text=Path("build/body.typ")
    doc=text.read_text().replace("#link(<","#pagelink(<")
    doc=doc.replace("<sources-and-acknowledgements>\n", "<sources-and-acknowledgements>\n#set text(size:11pt)\n")
    doc=doc.replace("<passage-index>\n", "<passage-index>\n#set text(size:11.5pt)\n#set table(inset:(x:5.5pt,y:3.2pt))\n#show figure.where(kind: table): set block(breakable:true)\n")
    # Keep the short Shema itinerary and its explanation together.
    doc=re.sub(r"^== Follow the ticket$.*?(?=^= )",lambda m:"#block(breakable:false)[\n"+m[0]+"]\n\n",doc,flags=re.M|re.S)
    text.write_text('#import "../style/pages.typ": pagelink\n'+doc)
    run("typst","compile","--root",".","style/layout.typ",base.with_suffix(".pdf"))

def epub():
    pandoc("epub3","--metadata-file=metadata.yaml","--toc","--toc-depth=1",
        "--split-level=1","--epub-cover-image=cover/cover.png","--css=style/epub.css",
        "--metadata","identifier="+repo,"-o",base.with_suffix(".epub"))

def browser():
    pandoc("html5","--section-divs","-o","build/chapters.html")
    content=Path("build/chapters.html").read_text()
    entries=list(re.finditer(r'<section id="([^"]+)" class="level1">\s*<h1>(.+?)</h1>',content))
    assert len(entries)==len(chapters)
    blocks=[]
    nav=[]
    for i,m in enumerate(entries):
        slug, name=m.groups()
        label=f"{i:02d}"
        role="Chapter "+label
        if i==0:
            label,role="✦","Prologue"
        elif name=="The last word":
            label,role="✦","Epilogue"
        elif name=="Sources and acknowledgements":
            label,role="✦","Back matter"
        elif name=="Passage index":
            label,role="✦","Reference"
        nav.append(f'<a href="#{slug}"><span aria-hidden="true">{label}</span>{name}</a>')
        if i+1<len(entries):
            dest,txt=entries[i+1].groups()
            end=entries[i+1].start()
        else:
            dest,txt,end="front","Back to the cover",len(content)
        block=content[m.start():end].strip()
        assert block.endswith("</section>")
        block=block.replace("<h1>",f'<div class="overline">{role}</div>\n<h1>',1)
        # Pandoc can put a width on tables with a long header.
        block=re.sub(r"<table\b", '<div class="tablebox"><table', block).replace("</table>","</table></div>")
        block=re.sub(r'<p>([\u0590-\u05ff "״׳]+)</p>',r'<p lang="he" dir="rtl">\1</p>',block)
        blocks.append(block[:-10]+f'<div class="next"><a href="#{dest}">{txt} →</a></div>\n</section>')
    cover=b64encode(Path("cover/cover.png").read_bytes()).decode("ascii")
    css=Path("style/reader.css").read_text()
    # Carry the recorded results in the offline edition. The browser does no proving.
    experiments=json.loads(Path("evidence/esther.json").read_text())
    results=json.dumps(experiments,separators=(",",":")).replace("<",r"\u003c")
    crossings=json.loads(Path("evidence/crossings.json").read_text())
    pairs=json.dumps(crossings,ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
    js=("const estherTrials="+results+";\n"+Path("style/crossings.js").read_text()
        +"\n"+Path("style/reader.js").read_text())
    document=f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="author" content="Claude, Codex and Alexy Khrabrov">
<meta name="description" content="{escape(meta["description"])}">
<title>{escape(title)} · First Pair</title>
<style>{css}</style>
<noscript><style>#rail{{visibility:visible;position:static;width:100%;max-height:none}}main{{margin:0}}.tools,.exercise{{display:none}}</style></noscript>
</head>
<body>
<a class="skip" href="#front">Skip to book</a>
<aside id="rail">
<a class="wordmark" href="#front">First Pair</a>
<a class="title" href="#front">{escape(title)}</a>
<nav aria-label="Contents">{''.join(nav)}</nav>
<footer><a href="{repo}">Source</a><a href="{repo}/tree/main/evidence">Evidence</a><a href="{repo}/tree/main/editions">Editions</a></footer>
</aside>
<div id="backdrop"></div>
<main>
<div class="tools">
<button id="toggle" aria-expanded="false" aria-controls="rail">Contents</button>
<span id="current">{escape(title)}</span>
<button id="smaller" aria-label="Reduce text size">A−</button>
<button id="larger" aria-label="Increase text size">A+</button>
<div id="progress"></div>
</div>
<header id="front">
<img alt="An open book under five arcs, the sun and a star" width="1520" height="2280" src="data:image/png;base64,{cover}">
<div><div class="edition">Working edition · {date:%B %Y}</div>
<h1>{escape(title)}</h1>
<p class="subtitle">{escape(meta["subtitle"])}</p>
<p class="authors">Claude, Codex and Alexy Khrabrov<br><a href="{meta["author_url"]}">chiefscientist.org</a></p>
<a class="begin" href="#{entries[0][1]}">Begin the prologue →</a>
</div></header>
{''.join(blocks)}
</main>
<script type="application/json" id="crossing-data">{pairs}</script>
<script>{js}</script>
</body>
</html>"""
    base.with_suffix(".html").write_text(document,encoding="utf-8")

if __name__=="__main__":
    run(sys.executable,"scripts/contents.py")
    jacket()
    combine()
    pdf()
    epub()
    browser()
    print("Built", len(chapters), "sections in",ED)
