#
# Copyright (C) 2026  Autodesk, Inc. All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0
#

# Qt 6.5.4+ Linux binaries link QtCore against libzstd.so.1. Ship a recent build so the system one (1.4.4 on Rocky 8) is not loaded, since Python zstd packages
# reject it as too old. Always built from source: finding the system zstd would defeat the purpose.

RV_CREATE_STANDARD_DEPS_VARIABLES("RV_DEPS_ZSTD" "${RV_DEPS_ZSTD_VERSION}" "" "" FORCE_LIB)

SET(_download_url
    "https://github.com/facebook/zstd/releases/download/v${_version}/zstd-${_version}.tar.gz"
)
SET(_download_hash
    ${RV_DEPS_ZSTD_DOWNLOAD_HASH}
)

SET(_libname
    ${CMAKE_SHARED_LIBRARY_PREFIX}zstd${CMAKE_SHARED_LIBRARY_SUFFIX}.${_version_major}
)

# zstd's CMake project lives in build/cmake.
LIST(REMOVE_ITEM _configure_options "-S ${_source_dir}")
LIST(APPEND _configure_options "-S ${_source_dir}/build/cmake")
LIST(APPEND _configure_options "-DCMAKE_INSTALL_LIBDIR=lib")
LIST(APPEND _configure_options "-DZSTD_BUILD_SHARED=ON")
LIST(APPEND _configure_options "-DZSTD_BUILD_STATIC=OFF")
LIST(APPEND _configure_options "-DZSTD_BUILD_PROGRAMS=OFF")
LIST(APPEND _configure_options "-DZSTD_BUILD_TESTS=OFF")

EXTERNALPROJECT_ADD(
  ${_target}
  URL ${_download_url}
  URL_MD5 ${_download_hash}
  DOWNLOAD_NAME ${_target}_${_version}.tar.gz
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
