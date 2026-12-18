#!/usr/bin/env python3
"""Change the site's address in one go.

    python3 tools/set_domain.py https://example.com

Rewrites the base address everywhere it is written out in full: canonical,
og:url, og:image and hreflang links of every English page, sitemap.xml,
robots.txt and the SITE setting in tools/build_fr.py. Then it writes CNAME and
rebuilds the French pages with tools/build_fr.py.

The current address is read from SITE in tools/build_fr.py, so running the
script twice with the same address changes nothing the second time.

CNAME is only for a custom domain. For a *.github.io address the script
removes CNAME instead, because GitHub Pages serves those without one.
"""
import pathlib
import re
import subprocess
import sys
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD_FR = ROOT / "tools" / "build_fr.py"

# Files that hold the full address. fr/ is not listed: build_fr.py rebuilds it.
FILES = [
    "index.html",
    "resume.html",
    "work/imi-lead-generation.html",
    "work/mass-analytics-paid-media.html",
    "work/henkel-persil-brand-activation.html",
    "star-catcher/index.html",
    "sitemap.xml",
    "robots.txt",
    "tools/build_fr.py",
]


def current_site():
    m = re.search(r'^SITE = "([^"]+)"$', BUILD_FR.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit("Could not find SITE = \"...\" in tools/build_fr.py")
    return m.group(1)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    new = sys.argv[1].strip().rstrip("/")
    parts = urlsplit(new)
    if parts.scheme not in ("http", "https") or not parts.netloc or parts.query or parts.fragment:
        sys.exit(f"Not a site address: {sys.argv[1]!r} (expected something like https://example.com)")
    host = parts.netloc.lower()

    old = current_site()
    changed = []
    for name in FILES:
        path = ROOT / name
        if not path.exists():
            print(f"skip {name} (not found)")
            continue
        text = path.read_text(encoding="utf-8")
        updated = text.replace(old, new)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            changed.append(name)

    cname = ROOT / "CNAME"
    if host.endswith(".github.io"):
        if cname.exists():
            cname.unlink()
            print("removed CNAME (not needed for a github.io address)")
    else:
        if parts.path not in ("", "/"):
            print(f"note: {new} has a path; a custom domain is normally served from its root")
        if not cname.exists() or cname.read_text(encoding="utf-8").strip() != host:
            cname.write_text(host + "\n", encoding="utf-8")
            print(f"wrote CNAME: {host}")

    if old == new:
        print(f"address already {new}; no file needed changing")
    else:
        print(f"{old} -> {new}")
        for name in changed:
            print(f"  updated {name}")

    result = subprocess.run([sys.executable, str(BUILD_FR)], cwd=ROOT)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
