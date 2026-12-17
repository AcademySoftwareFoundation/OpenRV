#
# Copyright (C) 2022  Autodesk, Inc. All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0
#

# Only the shared library is used. zlib builds the static library and its tests by default.
LIST(APPEND _configure_options "-DZLIB_BUILD_STATIC=OFF")
LIST(APPEND _configure_options "-DZLIB_BUILD_TESTING=OFF")
# zlib uses GNUInstallDirs, which picks lib64 on RHEL. zlib.cmake expects lib (FORCE_LIB).
LIST(APPEND _configure_options "-DCMAKE_INSTALL_LIBDIR=lib")

EXTERNALPROJECT_ADD(
  ${_target}
  URL ${_download_url}
  URL_MD5 ${_download_hash}
  DOWNLOAD_NAME ${_target}_${_version}.zip
  DOWNLOAD_DIR ${RV_DEPS_DOWNLOAD_DIR}
  DOWNLOAD_EXTRACT_TIMESTAMP TRUE
  SOURCE_DIR ${RV_DEPS_BASE_DIR}/${_target}/src
  INSTALL_DIR ${_install_dir}
  CONFIGURE_COMMAND ${CMAKE_COMMAND} ${_configure_options}
  BUILD_COMMAND ${_cmake_build_command}
  INSTALL_COMMAND ${_cmake_install_command}
  BUILD_IN_SOURCE TRUE
  BUILD_ALWAYS FALSE
  BUILD_BYPRODUCTS ${_zlib_byproducts}
  USES_TERMINAL_BUILD TRUE
)

IF(RV_TARGET_WINDOWS)
  # zlib names its import lib libz.lib (libzd.lib in Debug). FFmpeg links "zlib.lib", and CMake's FindZLIB (used with ZLIB_ROOT) doesn't search for "libz", so
  # copy it as zlib.lib.
  ADD_CUSTOM_COMMAND(
    TARGET ${_target}
    POST_BUILD
    COMMENT "Copying the ZLIB import lib to the name FFmpeg is expecting"
    COMMAND ${CMAKE_COMMAND} -E copy ${_implibpath} ${_lib_dir}/zlib.lib
  )
ENDIF()

RV_ADD_IMPORTED_LIBRARY(
  NAME
  ZLIB::ZLIB
  TYPE
  SHARED
  LOCATION
  ${_libpath}
  SONAME
  ${_libname}
  IMPLIB
  ${_implibpath}
  INCLUDE_DIRS
  ${_include_dir}
  DEPENDS
  ${_target}
  ADD_TO_DEPS_LIST
)
