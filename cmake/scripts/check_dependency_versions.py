#!/usr/bin/env python3
#
# Copyright Contributors to the OpenRV Project
#
# SPDX-License-Identifier: Apache-2.0
#
"""
List each dependency pinned in cmake/defaults/ next to the newest release tag of its git repository.

Dependencies are found from comments of the form "# <name> <url>" followed by SET(RV_DEPS_<NAME>_VERSION "<version>").
Only git repositories (GitHub, GitLab, ...) can be checked; other URLs are listed as "n/a".

Usage: python3 cmake/scripts/check_dependency_versions.py [--outdated]
"""

import argparse
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULTS_DIR = REPO_ROOT / "cmake" / "defaults"

COMMENT_PATTERN = re.compile(r"^\s*#\s+([A-Za-z0-9_-]+)\s+(https?://\S+)", re.MULTILINE)
UNSTABLE_PATTERN = re.compile(r"(rc|beta|alpha|dev|test|pre)", re.IGNORECASE)
# A tag is a version when, after an optional prefix such as "v", "R_" or "glew-", it is only numbers and separators.
TAG_PATTERN = re.compile(r"^(?P<prefix>[A-Za-z][A-Za-z0-9]*[-_]|[A-Za-z]+_?)?(?P<version>\d+(?:[._-]\d+)*)$")

GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def git_url(url):
    """Return the git URL for a GitHub or GitLab project page, or None for other sites."""
    match = re.match(r"^(https://(?:github\.com|gitlab\.com)/[^/]+/[^/#?]+)", url)
    if not match:
        return None
    return match.group(1).removesuffix(".git") + ".git"


def remote_tags(url):
    try:
        result = subprocess.run(
            ["git", "ls-remote", "--tags", "--refs", url], check=False, capture_output=True, text=True, timeout=30
        )
    except subprocess.TimeoutExpired:
        return None
    if result.returncode != 0:
        return None
    return [line.split("refs/tags/", 1)[1] for line in result.stdout.splitlines() if "refs/tags/" in line]


def version_key(version):
    return [int(part) for part in re.findall(r"\d+", version)]


def parse_tag(tag):
    """Split a tag into (prefix, normalized version), or None when it is not a stable version tag."""
    if UNSTABLE_PATTERN.search(tag):
        return None
    match = TAG_PATTERN.match(tag)
    if not match:
        return None
    return match.group("prefix") or "", re.sub(r"[_-]", ".", match.group("version"))


def latest_version(tags, current_versions):
    """
    Return (tag, normalized version) for the newest version among the tags.

    Repositories often carry tags for other things (e.g. libpng's "png2uri-1.0.5" or OIIO's "spi-..." tags), so when one
    of the current versions is found among the tags, only tags with that same prefix are considered.
    """
    parsed = [(tag, *p) for tag, p in ((t, parse_tag(t)) for t in tags) if p]
    if not parsed:
        return None

    current = {parse_tag(v)[1] if parse_tag(v) else v for v in current_versions}
    prefixes = {prefix for _, prefix, version in parsed if version in current}
    if prefixes:
        parsed = [p for p in parsed if p[1] in prefixes]

    tag, _, version = max(parsed, key=lambda p: version_key(p[2]))
    return tag, version


def find_dependencies():
    """Return {name: {"url": url, "versions": {file label: [versions]}}} from the cmake/defaults files."""
    dependencies = {}
    for path in sorted(DEFAULTS_DIR.glob("CY*.cmake")):
        content = path.read_text()
        label = "common" if path.stem == "CYCOMMON" else path.stem
        for name, url in COMMENT_PATTERN.findall(content):
            var_name = f"RV_DEPS_{name.upper().replace('-', '_')}_VERSION"
            versions = re.findall(rf'SET\(\s*{re.escape(var_name)}\s+"([^"]+)"', content)
            if not versions:
                continue
            entry = dependencies.setdefault(name.lower(), {"name": name, "url": url, "versions": {}})
            entry["versions"].setdefault(label, []).extend(versions)
    return dependencies


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--outdated", action="store_true", help="only list dependencies with a newer tag")
    args = parser.parse_args()

    dependencies = find_dependencies()
    if not dependencies:
        print(f"No dependencies found in {DEFAULTS_DIR}")
        return 1

    urls = {entry["url"]: git_url(entry["url"]) for entry in dependencies.values()}
    print(f"Checking {len(dependencies)} dependencies...", file=sys.stderr)
    with ThreadPoolExecutor(max_workers=8) as pool:
        unique = sorted({u for u in urls.values() if u})
        tags_by_url = dict(zip(unique, pool.map(remote_tags, unique)))

    rows = []
    for entry in sorted(dependencies.values(), key=lambda e: e["name"].lower()):
        all_versions = [v for versions in entry["versions"].values() for v in versions]
        current = ", ".join(
            f"{label}: {', '.join(versions)}" if len(entry["versions"]) > 1 else ", ".join(versions)
            for label, versions in entry["versions"].items()
        )

        repo = urls[entry["url"]]
        if repo is None:
            latest, status = "n/a", None
        elif tags_by_url.get(repo) is None:
            latest, status = "error", None
        else:
            found = latest_version(tags_by_url[repo], all_versions)
            normalized = {parse_tag(v)[1] if parse_tag(v) else v for v in all_versions}
            latest, status = (found[0], found[1] in normalized) if found else ("no version tags", None)

        if args.outdated and status is not False:
            continue
        rows.append((entry["name"], current, latest, status))

    width_name = max([len("Package")] + [len(r[0]) for r in rows])
    width_current = max([len("Current")] + [len(r[1]) for r in rows])
    print(f"{'Package':<{width_name}} | {'Current':<{width_current}} | Latest tag")
    print("-" * (width_name + width_current + 18))
    color = sys.stdout.isatty()
    for name, current, latest, status in rows:
        if color and status is True:
            latest = f"{GREEN}{latest}{RESET}"
        elif color and status is False:
            latest = f"{YELLOW}{latest}{RESET}"
        print(f"{name:<{width_name}} | {current:<{width_current}} | {latest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
