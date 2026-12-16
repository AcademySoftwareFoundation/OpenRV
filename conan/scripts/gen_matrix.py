#!/usr/bin/env python3
"""Emit the GitHub Actions build matrices for conan-upload-deps.yml.

Reads conan/packages/ and prints, in `key=value` form suitable for
appending to ``$GITHUB_OUTPUT``:

    matrix_linux    - JSON array of dep rows for the Linux job.
    matrix_macos    - JSON array of dep rows for the macOS job.
    matrix_windows  - JSON array of dep rows for the Windows job.
    count_linux, count_macos, count_windows - Length of each array.

Each row is one dep for one VFX year. Linux gets the common deps once per
year because its compiler differs per year. macOS and Windows use the same
toolchain for every year, so they get the common deps once, under the
newest selected year.

Human-readable rows are written to stderr so the action log still shows
what's about to run.

Usage:
    python3 conan/scripts/gen_matrix.py [--vfx-platforms CY2025,CY2026] [--only NAME] >> "$GITHUB_OUTPUT"
"""

import argparse
import json
import sys

from _common import COMMON_CHANNEL, CONAN_USER, is_active_dep, load_packages, supported_vfx_platforms, year_channel


def build_rows(vfx_platforms: list[str], *, is_windows: bool, common_per_year: bool, only: str) -> list[dict]:
    rows = []
    newest = vfx_platforms[-1]
    for vfx_platform in vfx_platforms:
        for dep in load_packages(vfx_platform)["deps"]:
            if not is_active_dep(dep, is_windows=is_windows):
                continue
            if only and dep["name"] != only:
                continue
            if dep["channel"] == COMMON_CHANNEL and not common_per_year and vfx_platform != newest:
                continue
            rows.append(
                {
                    "vfx_platform": vfx_platform,
                    # Profile and package file suffix, and the channel to upload besides "common".
                    "vfx_suffix": vfx_platform.lower(),
                    "year_channel": year_channel(vfx_platform),
                    "name": dep["name"],
                    "version": dep["version"],
                    "channel": dep["channel"],
                    "cci_folder": dep["cci_folder"],
                }
            )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--vfx-platforms",
        default="",
        help="Comma-separated VFX years to build, e.g. CY2025,CY2026 (default: every year in conan/packages/).",
    )
    parser.add_argument("--only", default="", help="Restrict matrices to a single dep name.")
    args = parser.parse_args()

    supported = supported_vfx_platforms()
    requested = [year.strip().upper() for year in args.vfx_platforms.split(",") if year.strip()]
    unknown = sorted(set(requested) - set(supported))
    if unknown:
        print(
            f"::error::unsupported VFX year(s) {', '.join(unknown)}; supported: {', '.join(supported)}", file=sys.stderr
        )
        sys.exit(1)
    vfx_platforms = sorted(set(requested)) or supported

    matrices = {
        "linux": build_rows(vfx_platforms, is_windows=False, common_per_year=True, only=args.only),
        "macos": build_rows(vfx_platforms, is_windows=False, common_per_year=False, only=args.only),
        "windows": build_rows(vfx_platforms, is_windows=True, common_per_year=False, only=args.only),
    }

    if args.only and not any(matrices.values()):
        print(f"::error::--only={args.only} matched no entry in conan/packages/", file=sys.stderr)
        sys.exit(1)

    for platform, rows in matrices.items():
        print(f"matrix_{platform} rows ({len(rows)}):", file=sys.stderr)
        for r in rows:
            print(
                f"  {r['vfx_platform']}: {r['name']}/{r['version']}@{CONAN_USER}/{r['channel']} ({r['cci_folder']})",
                file=sys.stderr,
            )

    for platform, rows in matrices.items():
        sys.stdout.write(f"matrix_{platform}={json.dumps(rows)}\n")
    for platform, rows in matrices.items():
        sys.stdout.write(f"count_{platform}={len(rows)}\n")


if __name__ == "__main__":
    main()
