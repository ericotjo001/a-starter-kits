#!/usr/bin/env python3
"""Build dist/<NAME>-<VERSION>.zip (extracts to a <NAME>-<VERSION>/ folder) from
this main folder: everything except dev files (CLAUDE.md, START_HERE.md, tools/,
.git*, dist/), runtime files (states/*, pyembx/* and pythonemb/* except their README.txt),
launchers made by setup and __pycache__. Unix exec bits are kept.

    python tools/make_release.py
"""
import os
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from appinfo import NAME, VERSION  # noqa: E402

SKIP_TOP = {".git", ".gitignore", "CLAUDE.md", "START_HERE.md", "tools", "dist"}
LAUNCHER_EXT = (".app", ".desktop", ".sh", ".bat", ".pyw", ".lnk")


def wanted(rel):
    parts = rel.parts
    top = parts[0]
    if top in SKIP_TOP or "__pycache__" in parts or rel.suffix == ".pyc":
        return False
    if len(parts) == 1 and top.startswith(NAME + "-") and top.endswith(LAUNCHER_EXT):
        return False
    if top.startswith(NAME + "-") and top.endswith(".app"):
        return False
    if top in ("states", "pyembx", "pythonemb") and parts[1:] != ("README.txt",):
        return len(parts) == 1   # keep the (empty) folder itself
    return True


def main():
    base = "%s-%s" % (NAME, VERSION)
    out = ROOT / "dist" / (base + ".zip")
    out.parent.mkdir(exist_ok=True)
    n = 0
    with zipfile.ZipFile(str(out), "w", zipfile.ZIP_DEFLATED) as z:
        for dirpath, dirnames, filenames in os.walk(str(ROOT)):
            dirnames.sort()
            for f in sorted(filenames):
                p = Path(dirpath) / f
                rel = p.relative_to(ROOT)
                if not wanted(rel):
                    continue
                info = zipfile.ZipInfo((Path(base) / rel).as_posix())
                info.date_time = (2020, 1, 1, 0, 0, 0)
                info.external_attr = (p.stat().st_mode & 0xFFFF) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes())
                n += 1
    print("%s (%d files)" % (out, n))


if __name__ == "__main__":
    main()
