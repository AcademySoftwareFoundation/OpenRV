#
# Copyright (C) 2022  Autodesk, Inc. All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0
#
# Build GLEW from source via ExternalProject_Add using the official release archive (which ships pre-generated src/glew.c and headers). Included by
# cmake/dependencies/glew.cmake when no installed package is found.
#
# Expects these variables from the caller (set by RV_CREATE_STANDARD_DEPS_VARIABLES): _target, _version, _install_dir, _source_dir, _build_dir, _lib_dir,
# _include_dir, _make_command, _cmake_install_command, _cpu_count. And these dep-specific variables from the caller: _glew_lib, _glew_lib_name.

SET(_download_url
    "https://github.com/nigels-com/glew/releases/download/glew-${_version}/glew-${_version}.tgz"
)

SET(_download_hash
    ${RV_DEPS_GLEW_DOWNLOAD_HASH}
)

IF(RV_TARGET_WINDOWS)
  # Match -DGLEW_STATIC in cxx_msvc_defaults.cmake by building only the static glew_s target (libglew32[d].lib) via GLEW's CMake build.
  SET(_glew_configure_options
      "-DCMAKE_INSTALL_PREFIX=${_install_dir}"
      "-DCMAKE_BUILD_TYPE=${CMAKE_BUILD_TYPE}"
      "-DCMAKE_INSTALL_LIBDIR=lib"
      "-DBUILD_SHARED_LIBS=OFF"
      "-DBUILD_UTILS=OFF"
      "-S"
      "${_source_dir}/build/cmake"
      "-B"
      "${_build_dir}"
  )

  EXTERNALPROJECT_ADD(
    ${_target}
    SOURCE_DIR ${_source_dir}
    BINARY_DIR ${_build_dir}
    INSTALL_DIR ${_install_dir}
    URL ${_download_url}
    URL_MD5 ${_download_hash}
    DOWNLOAD_NAME glew-${_version}.tgz
    DOWNLOAD_DIR ${RV_DEPS_DOWNLOAD_DIR}
    DOWNLOAD_EXTRACT_TIMESTAMP TRUE
    CONFIGURE_COMMAND ${CMAKE_COMMAND} ${_glew_configure_options}
    BUILD_COMMAND ${CMAKE_COMMAND} --build ${_build_dir} --config ${CMAKE_BUILD_TYPE} --target glew_s -j${_cpu_count}
    # Install only the Development component (libglew32[d].lib + GL/*.h + cmake/pkg-config); GLEW's Runtime component unconditionally installs
    # $<TARGET_PDB_FILE:glew> for the unbuilt shared target in Debug builds.
    INSTALL_COMMAND ${CMAKE_COMMAND} --install ${_build_dir} --prefix ${_install_dir} --config ${CMAKE_BUILD_TYPE} --component Development
    BUILD_IN_SOURCE FALSE
    BUILD_ALWAYS FALSE
    BUILD_BYPRODUCTS ${_glew_lib}
    USES_TERMINAL_BUILD TRUE
  )

  RV_ADD_IMPORTED_LIBRARY(
    NAME
    GLEW::GLEW
    TYPE
    STATIC
    LOCATION
    ${_glew_lib}
    INCLUDE_DIRS
    ${_include_dir}
    DEPENDS
    ${_target}
    ADD_TO_DEPS_LIST
  )
  TARGET_LINK_LIBRARIES(
    GLEW::GLEW
    INTERFACE opengl32
  )
ELSE()
  EXTERNALPROJECT_ADD(
    ${_target}
    SOURCE_DIR ${_source_dir}
    INSTALL_DIR ${_install_dir}
    URL ${_download_url}
    URL_MD5 ${_download_hash}
    DOWNLOAD_NAME glew-${_version}.tgz
    DOWNLOAD_DIR ${RV_DEPS_DOWNLOAD_DIR}
    DOWNLOAD_EXTRACT_TIMESTAMP TRUE
    CONFIGURE_COMMAND ""
    BUILD_COMMAND ${_make_command} -j${_cpu_count} GLEW_DEST=${_install_dir}
    INSTALL_COMMAND ${_make_command} install LIBDIR=${_lib_dir} GLEW_DEST=${_install_dir}
    BUILD_IN_SOURCE TRUE
    BUILD_ALWAYS FALSE
    BUILD_BYPRODUCTS ${_glew_lib}
    USES_TERMINAL_BUILD TRUE
  )

  RV_ADD_IMPORTED_LIBRARY(
    NAME
    GLEW::GLEW
    TYPE
    SHARED
    LOCATION
    ${_glew_lib}
    INCLUDE_DIRS
    ${_include_dir}
    DEPENDS
    ${_target}
    ADD_TO_DEPS_LIST
  )
ENDIF()
