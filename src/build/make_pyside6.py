#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# *****************************************************************************
# Copyright 2024 Autodesk, Inc. All rights reserved.
#
# SPDX-License-Identifier: Apache-2.0
#
# *****************************************************************************

import argparse
import glob
import os
import re
import pathlib
import shutil
import subprocess
import platform
import tempfile
import uuid

from utils import (
    download_file,
    extract_7z_archive,
    verify_7z_archive,
    update_env_path,
)
from make_python import get_python_interpreter_args

SOURCE_DIR = ""
OUTPUT_DIR = ""
TEMP_DIR = ""
VARIANT = ""

QT_OUTPUT_DIR = ""
PYTHON_OUTPUT_DIR = ""
OPENSSL_OUTPUT_DIR = ""

LIBCLANG_URL_BASES = [
    "https://mirrors.ocf.berkeley.edu/qt/development_releases/prebuilt/libclang/libclang-release_",
    "https://download.qt.io/development_releases/prebuilt/libclang/libclang-release_",
]


def download_libclang(filename_suffix: str, file_path: str) -> bool:
    """
    Try downloading a libclang archive from each mirror in LIBCLANG_URL_BASES in turn.

    Returns True as soon as one mirror succeeds, False if all of them fail.
    """
    for url_base in LIBCLANG_URL_BASES:
        download_url = url_base + filename_suffix
        if download_file(download_url, file_path):
            return True
        print(f"WARNING: Could not download {download_url}")
    return False


def test_python_distribution(python_home: str) -> None:
    """
    Test the Python distribution.

    :param python_home: Package root of an Python package
    """
    tmp_dir = os.path.join(tempfile.gettempdir(), str(uuid.uuid4()))
    os.makedirs(tmp_dir)

    tmp_python_home = os.path.join(tmp_dir, os.path.basename(python_home))
    try:
        print(f"Moving {python_home} to {tmp_python_home}")
        shutil.move(python_home, tmp_python_home)

        python_validation_args = get_python_interpreter_args(tmp_python_home, VARIANT) + [
            "-c",
            "\n".join(
                [
                    "from PySide6 import *",
                    "from PySide6 import QtWebEngineCore",
                ]
            ),
        ]
        print(f"Validating the PySide package with {python_validation_args}")
        subprocess.run(python_validation_args).check_returncode()
    finally:
        print(f"Moving {tmp_python_home} to {python_home}")
        shutil.move(tmp_python_home, python_home)


def prepare() -> None:
    """
    Run the clean step of the build. Removes everything.
    """
    if os.path.exists(TEMP_DIR) is False:
        os.makedirs(TEMP_DIR)

    # PySide6 requires Clang 13+.
    print("Setting up Clang...")
    clang_filename_suffix = ""
    fallback_clang_filename_suffix = None

    system = platform.system()
    if system == "Darwin":

        def get_clang_version():
            version_output = os.popen("clang --version").read()
            version_search = re.search(r"version (\d+)\.(\d+)\.(\d+)", version_output)
            if version_search:
                return version_search.groups()
            print("ERROR: Could not extract clang --version")
            return None

        def get_clang_filename_suffix(version):
            version_str = ".".join(version)
            return f"{version_str}-based-macos-universal.7z"

        def get_fallback_clang_filename_suffix(version):
            major_minor_version_str = ".".join(version[:2])
            if major_minor_version_str == "14.0":
                return "14.0.3-based-macos-universal.7z"
            elif major_minor_version_str == "15.0":
                return "15.0.0-based-macos-universal.7z"
            elif major_minor_version_str == "17.0":
                return "17.0.1-based-macos-universal.7z"
            elif major_minor_version_str == "18.0":
                return "18.1.7-based-macos-universal.7z"
            elif major_minor_version_str == "19.0":
                return "19.1.6-based-macos-universal.7z"
            elif major_minor_version_str == "20.0":
                return "20.1.3-based-macos-universal.7z"
            elif major_minor_version_str == "21.0":
                return "21.1.2-based-macos-universal.7z"
            elif major_minor_version_str == "22.0":
                return "22.1.2-based-macos-universal.7z"
            return None

        clang_version = get_clang_version()
        if clang_version:
            clang_filename_suffix = get_clang_filename_suffix(clang_version)
            fallback_clang_filename_suffix = get_fallback_clang_filename_suffix(clang_version)

    elif system == "Linux":
        clang_filename_suffix = "19.1.0-based-linux-Rhel8.8-gcc10.3-x86_64.7z"
    elif system == "Windows":
        clang_filename_suffix = "19.1.0-based-windows-vs2019_64.7z"

    libclang_zip = os.path.join(TEMP_DIR, "libclang.7z")

    # if we have a failed download, clean it up and redownload.
    # checking for False since it can return None when archive doesn't have a CRC
    if os.path.exists(libclang_zip) and verify_7z_archive(libclang_zip) is False:
        os.remove(libclang_zip)

    # download it if necessary
    if os.path.exists(libclang_zip) is False:
        download_ok = download_libclang(clang_filename_suffix, libclang_zip)
        if not download_ok and fallback_clang_filename_suffix:
            print(f"WARNING: Could not download or version does not exist: {clang_filename_suffix}")
            print(f"WARNING: Attempting to fallback on known version: {fallback_clang_filename_suffix}...")
            download_ok = download_libclang(fallback_clang_filename_suffix, libclang_zip)
        if not download_ok:
            print(f"ERROR: Could not download or version does not exist: {clang_filename_suffix}")

    # clean up previous failed extraction
    libclang_tmp = os.path.join(TEMP_DIR, "libclang-tmp")
    if os.path.exists(libclang_tmp) is True:
        shutil.rmtree(libclang_tmp)

    # extract to a temp location and only move if successful
    libclang_extracted = os.path.join(TEMP_DIR, "libclang")
    if os.path.exists(libclang_extracted) is False:
        extract_7z_archive(libclang_zip, libclang_tmp)
        shutil.move(libclang_tmp, libclang_extracted)

    libclang_install_dir = os.path.join(libclang_extracted, "libclang")
    if OPENSSL_OUTPUT_DIR:
        os.environ["PATH"] = os.path.pathsep.join(
            [
                os.path.join(OPENSSL_OUTPUT_DIR, "bin"),
                os.environ.get("PATH", ""),
            ]
        )

    print(f"PATH={os.environ['PATH']}")

    os.environ["LLVM_INSTALL_DIR"] = libclang_install_dir
    os.environ["CLANG_INSTALL_DIR"] = libclang_install_dir

    # Note: numpy is now installed via requirements.txt in python3.cmake before PySide6 builds.

    cmakelist_path = os.path.join(SOURCE_DIR, "sources", "shiboken6", "ApiExtractor", "CMakeLists.txt")
    old_cmakelist_path = os.path.join(SOURCE_DIR, "sources", "shiboken6", "ApiExtractor", "CMakeLists.txt.old")
    if os.path.exists(old_cmakelist_path):
        os.remove(old_cmakelist_path)

    os.rename(cmakelist_path, old_cmakelist_path)
    with open(old_cmakelist_path) as old_cmakelist:
        with open(cmakelist_path, "w") as cmakelist:
            for line in old_cmakelist:
                new_line = line.replace(
                    " set(HAS_LIBXSLT 1)",
                    " #set(HAS_LIBXSLT 1)",
                )

                cmakelist.write(new_line)

    patch_shiboken_deprecated_enum_switch()
    patch_webengine_fullscreen_request()

    # PySide6/shiboken6's generated bindings trigger thousands of
    # -Wcast-function-type-mismatch warnings from the intentional PyMethodDef
    # function-pointer cast pattern used throughout CPython's C API. This warning
    # is Clang-specific (GCC doesn't recognize the flag and fails with an
    # unrecognized command-line option error), so only silence it when building
    # with Clang, mirroring upstream's existing GNU-only -Wno-cast-function-type.
    shiboken_helpers_path = os.path.join(SOURCE_DIR, "sources", "shiboken6", "cmake", "ShibokenHelpers.cmake")
    old_shiboken_helpers_path = os.path.join(SOURCE_DIR, "sources", "shiboken6", "cmake", "ShibokenHelpers.cmake.old")

    with open(shiboken_helpers_path) as shiboken_helpers:
        old_content = shiboken_helpers.read()

    # The source tree can already be patched, e.g. when CI restores _build/_deps
    # from its dependency cache.
    if "-Wno-cast-function-type-mismatch" in old_content:
        print(f"{shiboken_helpers_path} is already patched; skipping.")
        return

    new_content = old_content.replace(
        'if ("${CMAKE_CXX_COMPILER_ID}" STREQUAL  "GNU")\n'
        '        set (gcc_warnings_options "${gcc_warnings_options} -Wno-cast-function-type")\n'
        "    endif()",
        'if ("${CMAKE_CXX_COMPILER_ID}" STREQUAL  "GNU")\n'
        '        set (gcc_warnings_options "${gcc_warnings_options} -Wno-cast-function-type")\n'
        '    elseif ("${CMAKE_CXX_COMPILER_ID}" MATCHES "Clang")\n'
        '        set (gcc_warnings_options "${gcc_warnings_options} '
        '-Wno-cast-function-type-mismatch")\n'
        "    endif()",
    )

    if new_content == old_content:
        raise RuntimeError(
            f"Failed to patch {shiboken_helpers_path}: the expected compiler-id block was not found. "
            "Upstream ShibokenHelpers.cmake likely changed; update the search string."
        )

    if os.path.exists(old_shiboken_helpers_path):
        os.remove(old_shiboken_helpers_path)
    os.rename(shiboken_helpers_path, old_shiboken_helpers_path)

    with open(shiboken_helpers_path, "w") as shiboken_helpers:
        shiboken_helpers.write(new_content)


def _find_qt_header(module: str, header: str) -> str | None:
    """
    Return the path of a Qt module header, or None if the module is not installed.
    """
    candidates = [
        os.path.join(QT_OUTPUT_DIR, "lib", f"{module}.framework", "Headers", header),
        os.path.join(QT_OUTPUT_DIR, "include", module, header),
    ]
    return next((path for path in candidates if os.path.exists(path)), None)


def _replace_in_source_file(path: str, old: str, new: str) -> None:
    """
    Replace exactly one occurrence of old with new, keeping the file's line endings.
    """
    with open(path, newline="") as f:
        content = f.read()

    if "\r\n" in content:
        old = old.replace("\n", "\r\n")
        new = new.replace("\n", "\r\n")

    if new in content:
        print(f"{path} is already patched; skipping.")
        return

    if content.count(old) != 1:
        raise RuntimeError(f"Failed to patch {path}: the expected text was not found. Upstream likely changed.")

    with open(path, "w", newline="") as f:
        f.write(content.replace(old, new))


def patch_shiboken_deprecated_enum_switch() -> None:
    """
    Close the deprecated enum value switch even when every value is deprecated.

    Shiboken 6.5.3 only writes the closing brace together with the default case,
    which produces uncompilable code for enums like QWebEnginePage::PermissionPolicy
    in Qt 6.5.4+. Newer shiboken releases always close the switch.
    """
    _replace_in_source_file(
        os.path.join(SOURCE_DIR, "sources", "shiboken6", "generator", "shiboken", "cppgenerator.cpp"),
        '        c << "default:\\n" << indent << "break;\\n" << outdent << "}\\n";\n',
        '        c << "default:\\n" << indent << "break;\\n" << outdent;\n    c << "}\\n";\n',
    )


def patch_webengine_fullscreen_request() -> None:
    """
    Fix the QWebEngineFullScreenRequest bindings for Qt 6.5.4+.

    Those Qt versions add an inline default constructor that delegates with a lambda.
    Shiboken 6.5.3 misreads the lambda's parameter as a QWebEngineFullScreenRequest(bool)
    constructor, so remove it and use the real default constructor instead.
    Qt 6.5.3 does not have that constructor and is left untouched.
    """
    header = _find_qt_header("QtWebEngineCore", "qwebenginefullscreenrequest.h")
    if header is None:
        return

    with open(header) as f:
        if "QWebEngineFullScreenRequest() :" not in f.read():
            return

    _replace_in_source_file(
        os.path.join(SOURCE_DIR, "sources", "pyside6", "PySide6", "QtWebEngineCore", "typesystem_webenginecore.xml"),
        '  <value-type name="QWebEngineFullScreenRequest"/>\n',
        '  <value-type name="QWebEngineFullScreenRequest" default-constructor="QWebEngineFullScreenRequest()">\n'
        '      <modify-function signature="QWebEngineFullScreenRequest(bool)" remove="all"/>\n'
        "  </value-type>\n",
    )


def remove_broken_shortcuts(python_home: str) -> None:
    """
    Remove broken Python shortcuts that depend on the absolute
    location of the Python executable.

    Note that this method will also remove scripts like
    pip, easy_install and wheel that were left around by
    previous steps of the build pipeline.

    :param str python_home: Path to the Python folder.
    :param int version: Version of the python executable.
    """
    if platform.system() == "Windows":
        # All executables inside Scripts have a hardcoded
        # absolute path to the python, which can't be relied
        # upon, so remove all scripts.
        shutil.rmtree(os.path.join(python_home, "Scripts"))
    else:
        # Aside from the python executables, every other file
        # in the build is a script that does not support
        bin_dir = os.path.join(python_home, "bin")
        for filename in os.listdir(bin_dir):
            filepath = os.path.join(bin_dir, filename)
            if filename not in [
                "python",
                "python3",
                f"python{PYTHON_VERSION}",
            ]:
                print(f"Removing {filepath}...")
                os.remove(filepath)
            else:
                print(f"Keeping {filepath}...")


def build() -> None:
    """
    Run the build step of the build. It compile every target of the project.
    """
    python_home = PYTHON_OUTPUT_DIR
    python_interpreter_args = get_python_interpreter_args(python_home, VARIANT)

    pyside_build_args = python_interpreter_args + [
        os.path.join(SOURCE_DIR, "setup.py"),
        "install",
        f"--qtpaths={os.path.join(QT_OUTPUT_DIR, 'bin', 'qtpaths' + ('.exe' if platform.system() == 'Windows' else ''))}",
        "--ignore-git",
        "--standalone",
        "--verbose",
        "--verbose-build",
        "--log-level=verbose",
        f"--parallel={os.cpu_count() or 1}",
    ]

    if OPENSSL_OUTPUT_DIR:
        pyside_build_args.append(f"--openssl={os.path.join(OPENSSL_OUTPUT_DIR, 'bin')}")

    if platform.system() == "Windows":
        # Add Qt jom to the path to build in parallel
        jom_path = os.path.abspath(os.path.join(QT_OUTPUT_DIR, "..", "..", "Tools", "QtCreator", "bin", "jom"))
        if os.path.exists(os.path.join(jom_path, "jom.exe")):
            print(f"jom.exe was successfully located at: {jom_path}")
            update_env_path([jom_path])
        elif shutil.which("jom"):
            print("jom.exe found on PATH via shutil.which")
        else:
            print(f"Could not find jom.exe at the expected location: {jom_path}")
            print("Build performance might be impacted")

        # Add the debug switch to match build type but only on Windows
        # (on other platforms, PySide6 is built in release)
        if VARIANT == "Debug":
            pyside_build_args.append("--debug")

    print(f"Executing {pyside_build_args}")
    subprocess.run(pyside_build_args).check_returncode()

    generator_cleanup_args = python_interpreter_args + [
        "-m",
        "pip",
        "uninstall",
        "-y",
        "shiboken6_generator",
    ]

    print(f"Executing {generator_cleanup_args}")
    subprocess.run(generator_cleanup_args).check_returncode()

    # Even if we remove shiboken6_generator from pip, the files stays... for some reasons
    generator_cleanup_args = python_interpreter_args + [
        "-c",
        "\n".join(
            [
                "import os, shutil",
                "try:",
                "  import shiboken6_generator",
                "except:",
                "  exit(0)",
                "shutil.rmtree(os.path.dirname(shiboken6_generator.__file__))",
            ]
        ),
    ]

    print(f"Executing {generator_cleanup_args}")
    subprocess.run(generator_cleanup_args).check_returncode()

    if OPENSSL_OUTPUT_DIR and platform.system() == "Windows":
        pyside_folder = glob.glob(os.path.join(python_home, "**", "site-packages", "PySide6"), recursive=True)[0]
        openssl_libs = glob.glob(os.path.join(OPENSSL_OUTPUT_DIR, "bin", "lib*"))

        for lib in openssl_libs:
            print(f"Copying {lib} into {pyside_folder}")
            shutil.copy(lib, pyside_folder)

    remove_broken_shortcuts(python_home)
    test_python_distribution(python_home)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--prepare", dest="prepare", action="store_true")
    parser.add_argument("--build", dest="build", action="store_true")

    parser.add_argument("--source-dir", dest="source", type=pathlib.Path, required=True)
    parser.add_argument("--python-dir", dest="python", type=pathlib.Path, required=True)
    parser.add_argument("--qt-dir", dest="qt", type=pathlib.Path, required=True)
    parser.add_argument("--openssl-dir", dest="openssl", type=pathlib.Path, required=False)
    parser.add_argument("--temp-dir", dest="temp", type=pathlib.Path, required=True)
    parser.add_argument("--output-dir", dest="output", type=pathlib.Path, required=True)

    parser.add_argument("--variant", dest="variant", type=str, required=True)

    # Major and minor version with dots.
    parser.add_argument("--python-version", dest="python_version", type=str, required=True, default="")

    parser.set_defaults(prepare=False, build=False)

    args = parser.parse_args()

    SOURCE_DIR = args.source
    OUTPUT_DIR = args.output
    TEMP_DIR = args.temp
    OPENSSL_OUTPUT_DIR = args.openssl
    PYTHON_OUTPUT_DIR = args.python
    QT_OUTPUT_DIR = args.qt
    VARIANT = args.variant
    PYTHON_VERSION = args.python_version
    print(args)

    if args.prepare:
        prepare()

    if args.build:
        build()
