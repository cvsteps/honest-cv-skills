#!/usr/bin/env python3
"""Check that every bullet in a CV carries a source tag that exists in the sources file.

usage: trace_check.py cv.md sources.md
CV bullets look like:   - Ran weekly meetings with 30 families [S3]
Sources look like:      [S3] I ran weekly parent meetings for about 30 families.

Exit code 1 if any bullet has no tag or an unknown tag. Offline, no network.
"""
import re
import sys

TAG = re.compile(r"\[S(\d+)\]")


def main(cv_path, src_path):
    sources = set(TAG.findall(open(src_path, encoding="utf-8").read()))
    bad = 0
    for n, line in enumerate(open(cv_path, encoding="utf-8"), 1):
        if not re.match(r"^\s*[-*•]\s", line):
            continue
        tags = TAG.findall(line)
        if not tags:
            print("line %d: no source tag: %s" % (n, line.strip())); bad += 1
        for t in tags:
            if t not in sources:
                print("line %d: [S%s] not in sources: %s" % (n, t, line.strip())); bad += 1
    print("OK: every bullet traces to a source" if not bad else "%d problem(s)" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
