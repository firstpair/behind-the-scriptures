"""First Pair renderer hooks. The public package is built from the manuscript."""
from pathlib import Path
import re
import sys

import build


def render(args):
    if args == ["prepare"]:
        build.combine()
        build.paper_body()
        return
    mode, path, stamp, commit = args
    target = Path(path)
    if not re.fullmatch(r"[a-f0-9]{40}",commit) or commit[:8] not in stamp:
        raise ValueError("Missing or inconsistent First Pair source revision")
    if mode == "paper":
        build.paper(target,stamp,commit)
    elif mode == "browser":
        build.browser(target/(build.stem+".html"),stamp,commit,target/(build.stem+"-chapters"))
    else:
        raise ValueError(mode)


if __name__ == "__main__":
    render(sys.argv[1:])
