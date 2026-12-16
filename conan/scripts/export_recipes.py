#!/usr/bin/env python3
"""Export every recipe of one VFX year into the local Conan cache.

Exports conan/packages/common.yml and the year's cyYYYY.yml. Each recipe is
exported from a conan-center-index repo (CCI_DIR env var) under
@openrv/<channel> so that replace_requires in conan/profiles/common_cyYYYY can
resolve transitive deps locally during the build step. Every dep is exported
from its cci_ref commit, never from the clone's checked-out commit.

Usage:
    python3 conan/scripts/export_recipes.py --vfx-platform CY2026

Environment variables:
    CCI_DIR    - Path to a conan-center-index repo with an "origin" remote (required).
    CONAN_EXEC - Full path to the conan binary (optional; defaults to "conan").
"""

import argparse
import io
import os
import subprocess
import sys
import tarfile
from pathlib import Path

import yaml

from _common import CONAN_USER, conan_exec, load_packages


def patch_conandata(recipe_path: Path, dep: dict) -> None:
    """Inject a missing version entry into the CCI recipe's conandata.yml.

    When conan/packages/ provides source_url/source_sha256 for a version that
    CCI's conandata.yml does not list, this adds the entry so that the
    recipe's source() method can download the tarball.
    """
    source_url = dep.get("source_url")
    source_sha256 = dep.get("source_sha256")
    if not source_url:
        return

    conandata_path = recipe_path / "conandata.yml"
    if not conandata_path.is_file():
        return

    conandata = yaml.safe_load(conandata_path.read_text()) or {}

    version = dep["version"]
    sources = conandata.setdefault("sources", {})
    if version in sources:
        return

    entry = {"url": source_url}
    if source_sha256:
        entry["sha256"] = source_sha256
    sources[version] = entry

    with conandata_path.open("w") as f:
        yaml.dump(conandata, f, default_flow_style=False, sort_keys=False)
    print(f"  Patched conandata.yml: added sources entry for {dep['name']}/{version}")


def fetch_pinned_refs(cci_dir: Path, deps: list[dict]) -> None:
    """Fetch every cci_ref into the shallow CCI clone with one git fetch.

    One fetch per ref can fail with "shallow file has changed since we read
    it" when git's background auto gc from the previous fetch rewrites
    .git/shallow.
    """
    cci_refs = sorted({dep["cci_ref"] for dep in deps})
    subprocess.run(["git", "-C", str(cci_dir), "fetch", "--quiet", "--depth", "1", "origin", *cci_refs], check=True)


def extract_pinned_recipe(cci_dir: Path, dep: dict) -> Path:
    """Extract dep's recipe folder at its cci_ref from the CCI clone.

    Returns the extracted recipe folder, under CCI_DIR/_pinned/<cci_ref>/.
    """
    cci_ref = dep["cci_ref"]
    rel = f"recipes/{dep['name']}/{dep['cci_folder']}"

    archive = subprocess.run(
        ["git", "-C", str(cci_dir), "archive", "--format=tar", cci_ref, rel],
        check=True,
        capture_output=True,
    ).stdout

    dest = cci_dir / "_pinned" / cci_ref
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(dest, filter="data")
    print(f"  Using {rel} from CCI commit {cci_ref}")
    return dest / rel


def main() -> None:
    parser = argparse.ArgumentParser(description="Export every recipe of one VFX year into the local Conan cache.")
    parser.add_argument("--vfx-platform", required=True, help="VFX year, e.g. CY2026")
    args = parser.parse_args()

    cci_dir = os.environ.get("CCI_DIR")
    if not cci_dir:
        print("error: CCI_DIR environment variable is not set.", file=sys.stderr)
        sys.exit(1)

    conan = conan_exec()
    pkgs = load_packages(args.vfx_platform)

    try:
        fetch_pinned_refs(Path(cci_dir), pkgs["deps"])
    except subprocess.CalledProcessError as e:
        print(f"::error::Could not fetch pinned CCI commits: {e}", file=sys.stderr)
        sys.exit(1)

    # Intentionally exports ALL deps, including windows_only entries, on
    # every platform. Exporting is cheap (no compilation) and ensures that
    # replace_requires in profiles/common_cyYYYY can resolve on all platforms.
    # Platform filtering happens at build time in conan_install_target.py.
    failures: list[str] = []
    for dep in pkgs["deps"]:
        name = dep["name"]
        version = dep["version"]
        channel = dep["channel"]
        cci_folder = dep["cci_folder"]
        ref = f"{name}/{version}@{CONAN_USER}/{channel}"

        try:
            recipe_path = extract_pinned_recipe(Path(cci_dir), dep)
        except subprocess.CalledProcessError as e:
            print(f"::error::Could not extract {name}/{cci_folder} at {dep['cci_ref']}: {e}", file=sys.stderr)
            failures.append(f"{name}/{version}")
            continue
        if not recipe_path.is_dir():
            print(f"::error::Recipe folder not found: {recipe_path}", file=sys.stderr)
            failures.append(f"{name}/{version}")
            continue

        patch_conandata(recipe_path, dep)

        cmd = [
            conan,
            "export",
            str(recipe_path),
            "--version",
            version,
            "--user",
            CONAN_USER,
            "--channel",
            channel,
        ]
        print(f"\n>>> {' '.join(cmd)}", flush=True)
        result = subprocess.run(cmd)
        if result.returncode != 0:
            print(f"::error::conan export failed for {ref}", file=sys.stderr)
            failures.append(f"{name}/{version}")

    if failures:
        print(f"\n::error::{len(failures)} export(s) failed: {', '.join(failures)}", file=sys.stderr)
        sys.exit(1)

    print(f"\nAll {len(pkgs['deps'])} recipes exported successfully.")


if __name__ == "__main__":
    main()
