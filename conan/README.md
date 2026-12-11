# Conan Integration for OpenRV

This directory contains Conan 2.x profiles for building OpenRV with pre-built dependencies instead of building everything from source.

## Overview

OpenRV's find-first dependency system (`RV_DEPS_PREFER_INSTALLED=ON`) uses `find_package()` to locate pre-installed libraries before falling back to building from source. Conan provides these libraries via its `CMakeDeps` generator, which creates CMake config files that `find_package()` discovers automatically through the Conan toolchain.

Dependencies **not** managed by Conan (built from source or found from the system):

- Python, PySide6, FFmpeg, OCIO, OIIO: built from source via ExternalProject
- libtiff: force-built from source (OpenRV uses private headers)
- GLEW: found from system/Homebrew, or built from source (not available on Conan Center at required version 2.3.1)
- LibRaw: managed by Conan with `with_jpeg=libjpeg-turbo` and `with_jasper=False`

## Directory Structure

```
conan/
├── packages/
│   ├── common.yml                # Deps that do not change with the VFX year (@openrv/common)
│   ├── cy2025.yml                # CY2025 deps (@openrv/vfx2025)
│   └── cy2026.yml                # CY2026 deps (@openrv/vfx2026)
├── profiles/
│   ├── common_cy2025             # Generated: [replace_requires] + vfx_platform for CY2025
│   ├── common_cy2026             # Generated: [replace_requires] + vfx_platform for CY2026
│   ├── arm64_apple_{release,debug}_cy2025    # macOS ARM64
│   ├── arm64_apple_{release,debug}_cy2026
│   ├── x86_64_rocky8_cy2025[_debug]          # Linux Rocky 8, GCC 11 (gcc-toolset-11)
│   ├── x86_64_rocky8_cy2026[_debug]          # Linux Rocky 8, GCC 14 (gcc-toolset-14)
│   ├── x86_64_rocky9_cy2025[_debug]          # Linux Rocky 9, GCC 11 (system)
│   ├── x86_64_rocky9_cy2026[_debug]          # Linux Rocky 9, GCC 14 (gcc-toolset-14)
│   ├── x86_64_windows_cy2025[_debug]         # Windows x64
│   └── x86_64_windows_cy2026[_debug]
├── scripts/                      # Generators, validators and CI helpers
└── README.md
```

## VFX Reference Platform years

`main` supports the current and the previous VFX year, CY2026 and CY2025 today.
Every platform profile ends in the year it builds and includes that year's
generated `common_cyYYYY` profile. That profile:

- redirects every Conan-managed dep to `<name>/<version>@openrv/common` or
  `@openrv/vfxYYYY` with `[replace_requires]`, and
- sets `openrv/*:vfx_platform=CYYYYY`, which makes `openrvcore-conanfile.py`
  read `conan/packages/common.yml` plus `conan/packages/cyYYYY.yml`.

Picking the profile picks the year. Do not pass a `-o vfx_platform=` that
differs from the profile's year: the conanfile would pin one year's versions
while `[replace_requires]` redirects to the other's.

### Adding or retiring a year

1. Add `conan/packages/cyYYYY.yml` with that year's deps from
   `cmake/defaults/CYYYYY.cmake`, each pinned with
   `conan/scripts/find_cci_ref.py <name> <version>`.
2. Copy each `*_cy<previous>` platform profile to `*_cyYYYY`, set its
   compiler versions, and point its include at `common_cyYYYY`.
3. Run `python3 conan/scripts/gen_profile_common.py`.
4. Add the year to the `vfx_platform` option in `conanfile.py`, the
   gcc-toolset mapping in `.github/workflows/conan-upload-deps.yml`, and the
   matrix in `.github/workflows/conan.yml`.
5. To retire the oldest year, delete its `cyYYYY.yml`, its profiles and its
   `common_cyYYYY`, and remove it from the same three places.

## Quick Start

### Prerequisites

- Conan 2.x (`pip install conan>=2.0`)
- CMake 3.24+
- Qt for the year you build: 6.8.3 for CY2026, 6.5.3 for CY2025 (set the `QT_HOME` environment variable)
- **Windows only:** Python 3.x on the system PATH, or set `WIN_PYTHON_DIR` to its MSYS2-style path (default: `/c/Python313` for CY2026, `/c/Python311` for CY2025)

### Build

```bash
# 1. Export the openrvcore python-requires base class
conan export openrvcore-conanfile.py

# 2. Install dependencies (downloads/builds missing packages)
conan install conanfile.py --build=missing -pr:a conan/profiles/<your-profile> -of build/Release

# 3. Build OpenRV
conan build conanfile.py -of build/Release -pr:a conan/profiles/<your-profile>
```

### Platform Examples

#### macOS (Apple Silicon, Debug, CY2026)

```bash
conan export openrvcore-conanfile.py
conan install conanfile.py --build=missing -pr:a conan/profiles/arm64_apple_debug_cy2026 -of build/Release
conan build conanfile.py -of build/Release -pr:a conan/profiles/arm64_apple_debug_cy2026
```

#### Linux (Rocky 8, CY2026)

Enable gcc-toolset-14 first (`source /opt/rh/gcc-toolset-14/enable`).

```bash
conan export openrvcore-conanfile.py
conan install conanfile.py --build=missing -pr:a conan/profiles/x86_64_rocky8_cy2026 -of build/Release
conan build conanfile.py -of build/Release -pr:a conan/profiles/x86_64_rocky8_cy2026
```

#### Windows (CY2026)

```bash
# If Python is not at C:\Python313, set WIN_PYTHON_DIR (MSYS2-style path):
export WIN_PYTHON_DIR="/c/Python313"

conan export openrvcore-conanfile.py
conan install conanfile.py --build=missing -pr:a conan/profiles/x86_64_windows_cy2026 -of build/Release
conan build conanfile.py -of build/Release -pr:a conan/profiles/x86_64_windows_cy2026
```

### Traditional Build (Without Conan)

The traditional build-from-source mode remains the default and is unaffected:

```bash
cmake -B _build_debug -G Ninja -DCMAKE_BUILD_TYPE=Debug -DRV_DEPS_QT_LOCATION=$QT_HOME -DRV_VFX_PLATFORM=CY2026
cmake --build _build_debug --target main_executable
```

## Conan-Managed Dependencies

The versions, options and CCI recipe pins live in `conan/packages/`. After
editing those files, run `python3 conan/scripts/gen_profile_common.py`; the
pre-commit hooks and the upload workflow fail when the generated profiles are
out of date. `.github/workflows/conan-upload-deps.yml` builds every dep for
every year and uploads it to the ASWF Conan remote.

All profiles set `compiler.cppstd=17` and `compiler.libcxx=libc++` (macOS) or equivalent.

## Key Files

| File | Description |
| ---- | ----------- |
| `conanfile.py` | Consuming recipe that inherits from openrvcore, declares the VFX platform option and package options |
| `openrvcore-conanfile.py` | Python-requires base class: dependency declarations, CMake toolchain generation |
| `conan/packages/*.yml` | Conan-managed deps: `common.yml` plus one `cyYYYY.yml` per VFX year |
| `conan/profiles/common_cyYYYY` | Generated per-year `replace_requires` and `vfx_platform` |
| `cmake/macros/rv_find_dependency.cmake` | Find-first dispatcher that handles Conan INTERFACE targets generically |
| `cmake/macros/rv_create_std_deps_vars.cmake` | Target resolution helpers (`RV_EXTRACT_LINK_TARGETS`, `RV_RESOLVE_IMPORTED_LOCATION`) |

## Troubleshooting

### Package not found

Ensure you've exported the python-requires and run `conan install` before building:

```bash
conan export openrvcore-conanfile.py
conan install conanfile.py --build=missing -pr:a conan/profiles/<profile> -of build/Release
```

### Stale CMake cache

If switching between Conan and traditional builds, delete the build directory to avoid cached `*_DIR` variables pointing to the wrong location:

```bash
rm -rf build/Release
```

### OIIO/OCIO sub-build finds wrong Boost

When Conan provides Boost, the OIIO ExternalProject sub-build may pick up Homebrew's Boost headers via transitive includes. This is handled automatically via `CMAKE_IGNORE_PREFIX_PATH` when `RV_CONAN_CMAKE_PREFIX_PATH` is set (macOS only).

### libjpeg vs libjpeg-turbo conflict

The `common_cyYYYY` profiles use `replace_requires` to substitute `libjpeg` with `libjpeg-turbo` globally. If you see a "Provide Conflict" error, ensure you're using a profile that includes one of them.
