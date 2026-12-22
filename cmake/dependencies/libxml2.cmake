#
# Copyright (C) 2026  Autodesk, Inc. All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0
#

# Qt 6.5.12+ Linux binaries link QtWebEngine against libxml2.so.2. Ship it so it does not need to be installed.

RV_CREATE_STANDARD_DEPS_VARIABLES("RV_DEPS_LIBXML2" "${RV_DEPS_LIBXML2_VERSION}" "" "" FORCE_LIB)

SET(_download_url
    "https://download.gnome.org/sources/libxml2/${_version_major}.${_version_minor}/libxml2-${_version}.tar.xz"
)
SET(_download_hash
    ${RV_DEPS_LIBXML2_DOWNLOAD_HASH}
)

SET(_libname
    ${CMAKE_SHARED_LIBRARY_PREFIX}xml2${CMAKE_SHARED_LIBRARY_SUFFIX}.2
)

LIST(APPEND _configure_options "-DCMAKE_INSTALL_LIBDIR=lib")
LIST(APPEND _configure_options "-DBUILD_SHARED_LIBS=ON")
LIST(APPEND _configure_options "-DLIBXML2_WITH_PYTHON=OFF")
LIST(APPEND _configure_options "-DLIBXML2_WITH_PROGRAMS=OFF")
LIST(APPEND _configure_options "-DLIBXML2_WITH_TESTS=OFF")

EXTERNALPROJECT_ADD(
  ${_target}
  URL ${_download_url}
  URL_MD5 ${_download_hash}
  DOWNLOAD_NAME ${_target}_${_version}.tar.xz
  DOWNLOAD_DIR ${RV_DEPS_DOWNLOAD_DIR}
  DOWNLOAD_EXTRACT_TIMESTAMP TRUE
  SOURCE_DIR ${_source_dir}
  BINARY_DIR ${_build_dir}
  INSTALL_DIR ${_install_dir}
  CONFIGURE_COMMAND ${CMAKE_COMMAND} ${_configure_options}
  BUILD_COMMAND ${_cmake_build_command}
  INSTALL_COMMAND ${_cmake_install_command}
  BUILD_ALWAYS FALSE
  BUILD_BYPRODUCTS ${_lib_dir}/${_libname}
  USES_TERMINAL_BUILD TRUE
)

RV_STAGE_DEPENDENCY_LIBS(TARGET ${_target} OUTPUTS ${RV_STAGE_LIB_DIR}/${_libname})
