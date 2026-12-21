#!/usr/bin/env python3
"""Check the five chapters on writing Verified Talmud. This audit never runs Lean."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
from subprocess import check_output
import unicodedata

import attribution
import attribution_reader
import catalogue
import crossings
from catalogue import require
import excerpts
import folios
import jochebed
import talmud_history

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"


def read(file):
    return json.loads(file.read_bytes())


def git(folder, *args):
    return check_output(["git", "-C", str(folder), *args])


def revision(repo, wanted):
    require(git(repo, "rev-parse", "HEAD").decode().strip() == wanted, wanted)


def digest(file):
    return sha256(file.read_bytes()).hexdigest()


def trace(bible, talmud, imported):
    """Recreate the comparison in Two Talmuds on the same desk from the three source trees."""
    revision(imported, catalogue.BASE)
    require(catalogue.BIBLE == crossings.BIBLE, "Bible edition")
    crossings.check_edition(bible)

    def imports(path):
        return set(re.findall(r"^import\s+(VerifiedTalmud\.[\w.]+)", path.read_text(), re.M))

    def path(module):
        return Path(*module.split(".")).with_suffix(".lean")

    pending, graph = set(), {}
    paths = git(bible, "ls-files", "-z", "--", "*.lean").decode().split("\0")
    for file in paths:
        if file:
            pending.update(imports(bible / file))
    while pending:
        name = pending.pop()
        graph[name] = imports(imported / path(name))
        pending.update(graph[name].difference(graph))
    register = read(talmud / "AnTT/theorems.json")
    modules = {key.removeprefix("sources/src/").removesuffix(".antt").replace("/", ".")
               for _, key, _, _ in register.values()}
    targets = graph.keys() & modules
    same = {k for k in graph if digest(imported / path(k)) == digest(talmud / path(k))}
    require((len(graph), len(targets), len(same)) == (2517, 2514, 2347), "import graph")
    return catalogue.overlap(imported, talmud, graph, targets, same, path)


def names(text):
    """Recount the upper bounds on the same rows, by choosing each key’s most common answer."""
    pattern = r'⟨"([^"]+)", (\d+), (\[[\d, ]+\]), "([^"]+)", "([^"]+)", "([^"]+)"⟩'
    rows = re.findall(pattern, text)
    require(len(rows) == 18 and len({r[0] for r in rows}) == 15, "name sample")

    def normal(s):
        return "".join(c for c in unicodedata.normalize("NFD", s) if c.isalpha())

    def best(key):
        groups = defaultdict(Counter)
        for row in rows:
            groups[key(row)][normal(row[3])] += 1
        return sum(max(c.values()) for c in groups.values())

    require([best(key) for key in (lambda r: (r[0], normal(r[5])), lambda r: (r[0], r[5]),
                                    lambda r: (r[0], r[1]))] == [15, 16, 18], "sharp bounds")
    require([json.loads(r[2]) for r in rows[:2]] == [[70, 71, 109], [82, 83, 125]], "Ketubot")
    require([r[5] for r in rows[9:11]] == ["Joḥanan", "Joḥanan,"], "comma")
    require([(r[0], r[1]) for r in rows if normal(r[3]) != normal(r[4])]
            == [("Jerusalem Talmud Maaser Sheni 1:1:19", "1")], "Venice")
    translation = {"Y": "Jonathan", "H": "Joḥanan"}
    observed = Counter((normal(r[3]), normal(r[5])) for r in rows)
    require(observed == {("יונתן", normal(translation["H"])): 14,
                         ("יוחנן", normal(translation["H"])): 3,
                         ("יוחנן", normal(translation["Y"])): 1}, "witness comparison")


def colons(data, talmud):
    require(data["ref"] == catalogue.FINAL and data["source"] == digest(EVIDENCE/"TwoColons.lean"),
            "new Lean source")
    require(data["build"] == data["replay"] == 0 and "version 4.35.0," in data["lean"], "new replay")
    expected = {"twoUnavoidable": "[propext, Quot.sound]", "threeUnavoidable": "[propext, Quot.sound]",
                "attained": "does not depend on any axioms",
                "allEighteen": "[propext, Classical.choice, Quot.sound]"}
    require(len(data["axioms"]) == 4, "axiom reports")
    for (name, ending), line in zip(expected.items(), data["axioms"]):
        require(line.startswith("'Workshop.TwoColons."+name+"' ") and line.endswith(ending)
                and "sorryAx" not in line, "axioms")
    if talmud:
        require(set(data["imports"]) == {f"VerifiedTalmud/{n}.lean" for n in
                ("Person", "Catalog", "NameWitnesses", "OccurrenceLookup")}, "import inventory")
        for name, sha in data["imports"].items():
            require(digest(talmud/name) == sha, name)
        names((talmud/"VerifiedTalmud/NameWitnesses.lean").read_text())
    print("Checked the four new proof records for the eighteen names.")


def prose(talmud):
    files = sorted((ROOT / "book").glob("09?-*.md"))
    require(len(files) == 5, "five chapters")
    chapters = "\n".join(p.read_text(encoding="utf8") for p in files)
    for link in re.findall(r"\]\((https://[^)]+)\)", chapters):
        suffix = link.removeprefix("https://github.com/firstpair/behind-the-scriptures/blob/main/")
        if suffix != link:
            require((ROOT/suffix).is_file(), link)
        if not talmud:
            continue
        address = re.fullmatch(r"https://github.com/firstpair/verifiedtalmud/(?:commit|tree|blob)/"
                               r"([a-f0-9]{40})(?:/([^#]+))?(?:#L(\d+)(?:-L(\d+))?)?", link)
        if not address:
            continue
        rev, path, a, b = address.groups()
        if path:
            body = git(talmud, "show", rev + ":" + path).decode()
            if a:
                require(1 <= int(a) <= int(b or a) <= len(body.splitlines()), link)
        else:
            git(talmud, "cat-file", "-e", rev + "^{commit}")
    if talmud:
        early = "bcda5fcc6095703d2eab724efe2fcaa9a46087f1"
        def labels(stem):
            raw = git(talmud, "show", early + ":statements/" + stem + ".json")
            return [r["theorem"] for r in json.loads(raw)]
        target = "Talmud.Shema.onTime_mono"
        require(len(labels("Shema")) == 5 and target not in labels("Shema")
                and target in labels("Remaining"), "early Shema")
        quoted = [r for r in read(talmud/"index/quotations.json")
                  if r[1:4] == ["Jerusalem Talmud Yevamot", "10:7", 8]]
        require(quoted == [["Talmud.AhazHaranCaleb." + part, "Jerusalem Talmud Yevamot", "10:7", 8, a, b]
                           for part, a, b in (("frame",0,16), ("words",16,36))], "Caleb")
    require(attribution_reader.render().encode() == attribution_reader.DEST.read_bytes(), "HTML exercise")


def main():
    parser = ArgumentParser(description=__doc__)
    for opt in ("talmud","bible","imported","register","sources","aceituno"):
        parser.add_argument("--"+opt, type=Path)
    args = parser.parse_args()
    if bool(args.bible) != bool(args.imported):
        parser.error("supply --bible and --imported together")
    if (args.aceituno or args.bible or args.sources) and not args.talmud:
        parser.error("these comparisons need --talmud")
    if args.sources and not args.register:
        parser.error("--sources needs --register")
    if args.talmud:
        revision(args.talmud, catalogue.FINAL)
    prose(args.talmud)
    history = read(EVIDENCE/"talmud-history.json")
    story = (ROOT/"book/09e-the-turn.md").read_text(encoding="utf8")
    require(len(history["stages"]) == 10 and history["last_round"] == {
        "new_modules":1521, "new_paragraphs":4479,
        "exclusively_old_addresses":79, "results_on_those_addresses":170}, "last round")
    for i in (0,1,2,3,5,7,8,9):
        row = history["stages"][i]
        require("| {:,} | {:,} | {:,} |".format(row["results"], row["cited"],
                                                row["people_in_notes"]) in story, "chronology")
    if args.talmud:
        require(talmud_history.measure(args.talmud) == history, "historical register")
        print("Recomputed ten registers and the change from Shemaiah to Shemaya.")

    attribution.check(read(EVIDENCE/"attribution.json"), args.talmud)
    jochebed.check(read(EVIDENCE/"jochebed.json"), args.talmud)
    colons(read(EVIDENCE/"two-colons.json"), args.talmud)
    inventory = read(EVIDENCE/"catalogue.json")
    catalogue.verify(inventory, args.talmud, args.register)
    if args.bible:
        require(trace(args.bible, args.talmud, args.imported) == inventory["overlap"], "dependency counts")
        print("Recomputed the comparison of 2,514 modules and the exception in Horayot.")
    folios.check(read(EVIDENCE/"folios.json"), args.talmud, args.aceituno)
    excerpts.check(read(EVIDENCE/"excerpts.json"), args.talmud, args.register, args.sources)


if __name__ == "__main__":
    main()
