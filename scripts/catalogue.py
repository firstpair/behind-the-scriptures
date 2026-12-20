"""Which changes stand between two identical Talmud modules in the Bible import graph?"""
from collections import Counter
from functools import lru_cache
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re

CAT = "VerifiedTalmud.Catalog"
EXTRA = CAT + "Additions"
BASE = "448b26fac52a38d5c1605f9d49daa2af772ae5df"
FINAL = "104d875724e467f272a579a858723d1e6e183a18"
BIBLE = "47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5"
JOSHUA = "joshua-b-yehosadaq"
YOKE = "rav-huna-b-nira"


def require(condition, label):
    if not condition:
        raise ValueError(label)


def counts(rows):
    result = {}
    for label in ("people", "direct"):
        forms = Counter(name for r in rows for name in set(r[label]))
        result[label] = dict(entries=len(forms), links=sum(forms.values()))
    for r in rows:
        require(set(r["direct"]) <= set(r["people"]), r["theorem"])
    result["statements"] = len(rows)
    result["associated_only"] = sorted({k for row in rows for k in row["people"]} -
                                        {k for row in rows for k in row["direct"]})
    return result


def index(repo):
    root = Path(repo) / "index"
    names = json.loads((root/"names.json").read_bytes())
    expected = {n["id"]: n for n in names}
    require(len(names) == len(expected), "repeated directory key")
    profile = expected["joshua-the-high-priest"]
    require("Joshua b. Yehosadaq" in profile["aliases"] and len(profile["locations"]) == 4,
            "Joshua alias")
    require(JOSHUA not in expected and YOKE not in expected, "retired keys")
    positions = sum(len(locations) for n in names for locations in n["locations"].values())
    result = dict(entries=len(names), aliases=sum(len(n["aliases"]) for n in names),
                  notes=sum("identityNote" in n for n in names), section_links=positions,
                  no_sections=sum(not n["locations"] for n in names))
    return result, set(expected)


def catalogue(text):
    defs = re.findall(r'^def «([^»]+)» : Person := ⟨"([^"]+)"⟩$', text, re.M)
    keys = {d for d, name in defs if d == name}
    require(len(keys) == len(defs) == len(re.findall("^def ", text, re.M)), "catalogue format")
    return keys


def overlap(earlier, later, graph, targets, same, path):
    @lru_cache(None)
    def closure(m):
        return {m}.union(*(closure(dep) for dep in graph[m]))

    @lru_cache(None)
    def text(root, m):
        return (root/path(m)).read_text(encoding="utf8")

    summary = dict(bible=BIBLE, imported=BASE, current=FINAL)
    allkeys = []
    for mod in (CAT, EXTRA):
        old, new = (catalogue(text(root, mod)) for root in (earlier, later))
        allkeys.append(new)
        retired = sorted(old - new)
        mentions = sorted(m for m in graph if m not in (CAT, EXTRA)
                          and any(k in text(earlier, m) for k in retired))
        summary[mod] = dict(older=len(old), newer=len(new), added=len(new-old),
                            retired=retired, modules_mentioning_retired_key=mentions)
    require(not allkeys[0] & allkeys[1] and set.union(*allkeys) == index(later)[1],
            "agreement of both catalogues and the directory")

    matching = same & targets
    def changed(m):
        return closure(m) - same
    def by_import(m):
        return "extra" if EXTRA in closure(m) else "base" if CAT in closure(m) else "neither"
    def outside(m):
        return sorted(changed(m) - {CAT, EXTRA})

    summary["identical"] = dict(Counter(map(by_import, matching)))
    summary["different"] = dict(Counter(map(by_import, targets - same)))
    summary["unchanged_throughout"] = sorted(m for m in matching if not changed(m))
    summary["only_catalogues_differ"] = sum(bool(changed(m)) and not outside(m) for m in matching)
    summary["other_changes"] = {m: outside(m) for m in matching if outside(m)}
    summary["ignoring_base"] = sum(changed(m) <= {CAT} for m in matching)
    summary["ignoring_both"] = sum(not outside(m) for m in matching)
    return summary


def words(src, name):
    line, = re.findall(r'^def ' + name + r' : List String := (\[.*\])$', src, re.M)
    return json.loads(line)


def passages(repo):
    def module(name):
        return (repo / "VerifiedTalmud" / (name + ".lean")).read_text(encoding="utf8")
    def proof(name):
        return json.loads((repo / "statements" / (name + ".json")).read_bytes())
    a = words(module("CalfGimonAndHedgehogSkin"), "paragraph15")
    require(a[8:11] == ["הונא", "בר", "נירא"], "Shabbat 54b")
    require(words(module("ManyOrsWithoutAPriest"), "words")[2:5] == ["רבה", "בר", "עולא"],
            "Shevuot 34a")
    echo = words(module("LotAndShechemEcho"), "words")
    parallel = words(module("HorayotLotAndShechem"), "words")
    require(len(echo) >= 38 and echo[:38] == parallel[28:66] and echo[5] == "אותה",
            "Nazir and Horayot")
    first = words(module("IssisConcessionAtFridayTwilight"), "paragraph22")
    last = words(module("GreetingTheBrideAtTwilight"), "words")
    require(len(first) == 5 and (first+last)[4:7] == ["חנינא", "בואו", "ונצא"], "turn of the leaf")
    require(last[7:11] == [last[2], "שבת", *last[3:5]], "second greeting")
    require([proof(name)[0]["source"] for name in ("IssisConcessionAtFridayTwilight",
            "GreetingTheBrideAtTwilight")] == ["Bava Kamma 32a:20–22", "Bava Kamma 32b:1"],
            "Bava Kamma references")
    roster = words(module("SevenNamesAndTwoJozabads"), "paragraph3")[30:37]
    require(len(set(roster)) == 6 and roster[1] == roster[4] == "ויוזבד", "Jozabad positions")
    visit = words(module("TheTwoYohanansAtBetSherai"), "words")
    require(len(visit) == 101 and visit[62:66] == visit[73:77] and visit[62:65] == visit[68:71]
            and visit[65] != visit[71], "Terumot names")


def verify(data, repo=None, register=None):
    graph = data["overlap"]
    require([graph[k] for k in ("bible","imported","current")] == [BIBLE, BASE, FINAL], "pins")
    for key, removed in [(CAT, JOSHUA), (EXTRA, YOKE)]:
        r = graph[key]
        require(r["retired"] == [removed] and r["older"] + r["added"] == r["newer"] + 1
                and r["modules_mentioning_retired_key"] == [], key)
    require(graph[CAT]["newer"] + graph[EXTRA]["newer"] == data["directory"]["entries"] == 3300,
            "directory size")
    require(sum(graph["identical"].values()) == 2346 and sum(graph["different"].values()) == 168,
            "module count")
    require(graph["only_catalogues_differ"] == 2343 and graph["ignoring_both"] == 2345
            and graph["other_changes"] == {"VerifiedTalmud.HorayotLotAndShechem":
                                            ["VerifiedTalmud.LotAndShechemEcho"]}, "exception")
    require(data["register"]["direct"]["entries"] + len(data["register"]["associated_only"])
            == data["register"]["people"]["entries"] == 2805, "editorial links")
    if repo:
        require(index(repo)[0] == data["directory"], "name directory")
        passages(repo)
    if register:
        content = register.read_bytes()
        if content[:2] == b"\x1f\x8b":
            content = gzip.decompress(content)
        require(sha256(content).hexdigest() == data["register_sha256"], "1.0 register digest")
        require(counts(json.loads(content)) == data["register"], "register totals")
    print("Checked the Talmud directory figures and the catalogue comparison.")
