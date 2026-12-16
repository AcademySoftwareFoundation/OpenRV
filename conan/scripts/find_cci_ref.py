#!/usr/bin/env python3
"""Print the newest conan-center-index commit whose recipe lists a version.

Use the printed SHA as cci_ref in conan/packages/ when adding or bumping
a dep. For a dep with source_url in conan/packages/, export_recipes.py adds the
version to conandata.yml itself, so the newest commit of the recipe is printed.

Usage:
    python3 conan/scripts/find_cci_ref.py <name> <version> [--cci-folder FOLDER] [--vfx-platform CY2026]

Set GITHUB_TOKEN (for example GITHUB_TOKEN=$(gh auth token)) to avoid the
GitHub API's unauthenticated rate limit.
"""

import argparse
import sys

from _cci import conandata_versions, recipe_commits
from _common import find_dep, load_packages, supported_vfx_platforms


def main() -> None:
    parser = argparse.ArgumentParser(description="Find the CCI commit to use as cci_ref for a dep version.")
    parser.add_argument("name", help="Conan package name, e.g. libdeflate")
    parser.add_argument("version", help="Version to pin, e.g. 1.25")
    parser.add_argument("--cci-folder", help="Recipe subfolder (default: from conan/packages/, else 'all')")
    parser.add_argument("--vfx-platform", help="VFX year to look the dep up in (default: every year, newest first)")
    args = parser.parse_args()

    years = [args.vfx_platform] if args.vfx_platform else reversed(supported_vfx_platforms())
    dep = next(filter(None, (find_dep(load_packages(year), args.name, args.version) for year in years)), {})
    cci_folder = args.cci_folder or dep.get("cci_folder", "all")

    for sha in recipe_commits(args.name, cci_folder):
        versions = conandata_versions(sha, args.name, cci_folder)
        if versions is None:
            continue
        if dep.get("source_url") or args.version in versions:
            print(sha)
            return

    print(f"error: no CCI commit of recipes/{args.name}/{cci_folder} lists {args.version}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
