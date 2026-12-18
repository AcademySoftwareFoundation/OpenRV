#
# Copyright (C) 2026  Autodesk, Inc. All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0
#

# Qt 6.5.12+ Linux binaries link QtWebEngine against libxslt.so.1. Ship it, built against libxml2.cmake, so it does not need to be installed.

SET(_libxml2_root_dir
    ${RV_DEPS_LIBXML2_ROOT_DIR}
)

RV_CREATE_STANDARD_DEPS_VARIABLES("RV_DEPS_LIBXSLT" "${RV_DEPS_LIBXSLT_VERSION}" "" "" FORCE_LIB)

SET(_download_url
    "https://download.gnome.org/sources/libxslt/${_version_major}.${_version_minor}/libxslt-${_version}.tar.xz"
)
SET(_download_hash
    ${RV_DEPS_LIBXSLT_DOWNLOAD_HASH}
)

SET(_libname
    ${CMAKE_SHARED_LIBRARY_PREFIX}xslt${CMAKE_SHARED_LIBRARY_SUFFIX}.1
)

LIST(APPEND _configure_options "-DCMAKE_INSTALL_LIBDIR=lib")
LIST(APPEND _configure_options "-DCMAKE_PREFIX_PATH=${_libxml2_root_dir}")
LIST(APPEND _configure_options "-DBUILD_SHARED_LIBS=ON")
LIST(APPEND _configure_options "-DLIBXSLT_WITH_PYTHON=OFF")
LIST(APPEND _configure_options "-DLIBXSLT_WITH_PROGRAMS=OFF")
LIST(APPEND _configure_options "-DLIBXSLT_WITH_TESTS=OFF")

EXTERNALPROJECT_ADD(
  ${_target}
  DEPENDS RV_DEPS_LIBXML2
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
