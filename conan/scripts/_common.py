"""Shared helpers for conan/scripts/*.

Centralizes the few values that the conan/scripts/* tools all need:
the repo root, the package files, the conan user namespace, and the
windows_only filter rule. Keeping these in one place prevents the kind
of silent drift that previously had two scripts each spelling out the
same filter against different env signals.
"""

import os
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("error: pyyaml is required. Install with: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

REPO_ROOT = Path(__file__).resolve().parents[2]
PACKAGES_DIR = REPO_ROOT / "conan" / "packages"
COMMON_PACKAGES = PACKAGES_DIR / "common.yml"
PROFILES_DIR = REPO_ROOT / "conan" / "profiles"

CONAN_USER = "openrv"
COMMON_CHANNEL = "common"


def conan_exec() -> str:
    """Return the conan binary path (CONAN_EXEC env var, defaulting to "conan")."""
    return os.environ.get("CONAN_EXEC", "conan")


def supported_vfx_platforms() -> list[str]:
    """Return the VFX years that have a conan/packages/cyYYYY.yml file, e.g. ["CY2025", "CY2026"]."""
    return sorted(path.stem.upper() for path in PACKAGES_DIR.glob("cy*.yml") if re.fullmatch(r"cy\d{4}", path.stem))


def year_packages_path(vfx_platform: str) -> Path:
    """Return conan/packages/cyYYYY.yml for a VFX year like "CY2026"."""
    return PACKAGES_DIR / f"{vfx_platform.lower()}.yml"


def year_channel(vfx_platform: str) -> str:
    """Return the Conan channel for a VFX year: "CY2026" -> "vfx2026"."""
    return "vfx" + vfx_platform[2:]


def read_package_file(path: Path):
    """Return the parsed YAML document of a package file, unvalidated."""
    return yaml.safe_load(path.read_text())


def load_packages(vfx_platform: str) -> dict:
    """Return {"deps": [...]} for a VFX year: common.yml deps, then the year's deps.

    Each dep gets a "channel" key derived from the file it came from.
    """
    year_path = year_packages_path(vfx_platform)
    if not year_path.is_file():
        print(
            f"error: no {year_path.relative_to(REPO_ROOT)} for {vfx_platform}; "
            f"supported: {', '.join(supported_vfx_platforms())}",
            file=sys.stderr,
        )
        sys.exit(1)

    deps = []
    for path, channel in ((COMMON_PACKAGES, COMMON_CHANNEL), (year_path, year_channel(vfx_platform))):
        doc = read_package_file(path)
        if not isinstance(doc, dict) or not isinstance(doc.get("deps"), list):
            print(f"error: {path.relative_to(REPO_ROOT)} has no 'deps' list", file=sys.stderr)
            sys.exit(1)
        deps.extend({**dep, "channel": channel} for dep in doc["deps"])
    return {"deps": deps}


def find_dep(pkgs: dict, name: str, version: str) -> dict | None:
    """Find the dep entry matching the given name and version."""
    for dep in pkgs["deps"]:
        if dep["name"] == name and dep["version"] == version:
            return dep
    return None


def is_active_dep(dep: dict, *, is_windows: bool) -> bool:
    """Return True if `dep` should participate in the build on this platform.

    A dep flagged windows_only is only active on Windows; everything else
    is active everywhere. This is the single source of truth for the
    filter. openrvcore-conanfile.py mirrors the same key check at recipe
    parse time (it cannot import this module due to Conan's recipe
    sandboxing), so any rule change here must be reflected there.
    """
    if dep.get("windows_only") and not is_windows:
        return False
    return True
