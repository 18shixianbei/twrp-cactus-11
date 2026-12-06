#!/usr/bin/env python3
"""Patch remove-minimal.xml so twrp-extras.xml can override its own paths.

remove-minimal.xml is written for a plain AOSP checkout. twrp-extras.xml then
redefines several paths from TeamWin's forks, and repo refuses to have the
same path twice: whichever project appears first wins and the second is an
error ("duplicate path ..."). Each such AOSP entry therefore has to be
removed before the fork can take its place.

The two lists below are mirrored from the manifest itself:
  OVERRIDDEN - paths in twrp-extras.xml that also exist in AOSP's default.xml
  KEEP       - projects remove-minimal drops that twrp-extras adds back
"""

import sys

# Paths twrp-extras.xml redefines, mirrored from <project path=...>.
OVERRIDDEN = [
    "bootable/recovery",
    "build/make",
    "build/soong",
    "external/bouncycastle",
    "system/core",
    "system/libhidl",
    "system/update_engine",
]

# remove-minimal removes these and twrp-extras adds them back; keep them.
KEEP = [
    "platform/system/sepolicy",
    "platform/hardware/interfaces",
]


def main(path):
    text = open(path).read()

    for keep in KEEP:
        lines = [l for l in text.splitlines(keepends=True) if keep not in l]
        text = "".join(lines)

    added = []
    for p in OVERRIDDEN:
        entry = f'    <remove-project name="platform/{p}"/>\n'
        if entry not in text:
            text = text.replace("</manifest>", entry + "</manifest>")
            added.append(p)

    open(path, "w").write(text)
    print(f"added {len(added)} removals: {added}")
    print(f"kept back {len(KEEP)} projects")
    print(f"total removals now: {text.count('remove-project')}")


if __name__ == "__main__":
    main(sys.argv[1])
