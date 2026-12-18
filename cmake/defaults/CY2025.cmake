# CY2025 VFX Reference Platform versions of dependencies see https://vfxplatform.com/

IF(RV_VFX_PLATFORM STREQUAL "CY2025")
  # Year
  SET(RV_VFX_CY_YEAR
      "2025"
  )
  SET(RV_VFX_CY2025
      ON
  )
  ADD_COMPILE_DEFINITIONS(QT65ON)

  # Boost
  SET(RV_DEPS_BOOST_VERSION
      "1.85.0"
  )
  SET(RV_DEPS_BOOST_MAJOR_MINOR_VERSION
      "1_85"
  )
  SET(RV_DEPS_BOOST_DOWNLOAD_HASH
      "53aeccc3167909ee770e34469f8dd592"
  )

  # Cryptography https://cryptography.io/en/latest/changelog/
  SET(RV_DEPS_CRYPTOGRAPHY_VERSION
      "42.0.5"
  )

  # Imath Can find the build version in OpenRV/_build/RV_DEPS_IMATH/install/lib/
  SET(RV_DEPS_IMATH_VERSION
      "3.1.12"
  )
  SET(RV_DEPS_IMATH_DOWNLOAD_HASH
      "d4059140972da68a2b5a1287ebe5a653"
  )
  SET(RV_DEPS_IMATH_LIB_VER
      "29.11.0"
  )
  SET(RV_DEPS_IMATH_LIB_MAJOR
      "3_1"
  )

  # NumPy https://numpy.org/doc/stable/release.html
  SET(RV_DEPS_NUMPY_VERSION
      "1.26.4"
  )

  # OCIO https://github.com/AcademySoftwareFoundation/OpenColorIO
  SET(RV_DEPS_OCIO_VERSION
      "2.4.2"
  )
  SET(RV_DEPS_OCIO_VERSION_SHORT
      "2_4"
  )
  SET(RV_DEPS_OCIO_DOWNLOAD_HASH
      "1bc8f31a1479ce6518644cdd7df26631"
  )

  # OpenEXR https://github.com/AcademySoftwareFoundation/openexr/releases
  SET(RV_DEPS_OPENEXR_VERSION
      "3.3.6"
  )
  SET(RV_DEPS_OPENEXR_DOWNLOAD_HASH
      "a91a522132384ace0d8ffeb6e60a0732"
  )
  SET(RV_DEPS_OPENEXR_LIBNAME_SUFFIX
      "3_3"
  )
  SET(RV_DEPS_OPENEXR_LIB_VERSION_SUFFIX
      "32.${RV_DEPS_OPENEXR_VERSION}"
  )
  SET(RV_DEPS_OPENEXR_PATCH_NAME
      "openexr_${RV_DEPS_OPENEXR_VERSION}_invalid_to_black"
  )

  # OpenSSL https://github.com/openssl/openssl
  SET(RV_DEPS_OPENSSL_VERSION
      "3.5.10"
  )
  SET(RV_DEPS_OPENSSL_HASH
      "ebbfe2ff0ac92e8e87f6f493009c1e95"
  )
  SET(RV_DEPS_OPENSSL_VERSION_DOT
      ".3"
  )
  SET(RV_DEPS_OPENSSL_VERSION_UNDERSCORE
      "3"
  )

  # Pydantic https://docs.pydantic.dev/latest/changelog/
  SET(RV_DEPS_PYDANTIC_VERSION
      "2.7.1"
  )

  # PySide
  SET(RV_DEPS_PYSIDE_VERSION
      "6.5.3"
  )
  SET(RV_DEPS_PYSIDE_DOWNLOAD_HASH
      "515d3249c6e743219ff0d7dd25b8c8d8"
  )
  SET(RV_DEPS_PYSIDE_TARGET
      "RV_DEPS_PYSIDE6"
  )
  SET(RV_DEPS_PYSIDE_ARCHIVE_URL
      "https://mirrors.ocf.berkeley.edu/qt/official_releases/QtForPython/pyside6/PySide6-${RV_DEPS_PYSIDE_VERSION}-src/pyside-setup-everywhere-src-${RV_DEPS_PYSIDE_VERSION}.zip"
      "https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-${RV_DEPS_PYSIDE_VERSION}-src/pyside-setup-everywhere-src-${RV_DEPS_PYSIDE_VERSION}.zip"
  )

  # Python https://www.python.org/downloads/source/
  SET(RV_DEPS_PYTHON_VERSION
      "3.11.18"
  )
  SET(RV_DEPS_PYTHON_DOWNLOAD_HASH
      "c307c28e687bb1d4824dd8caa5a789c9"
  )

  # Qt
  SET(RV_DEPS_QT_VERSION
      "6.5.3"
  )
  SET(RV_DEPS_QT_MAJOR
      "6"
  )

  # Built and shipped on Linux with the Qt versions that link against them, see cmake/dependencies/CMakeLists.txt.

  # libxml2 https://gitlab.gnome.org/GNOME/libxml2/-/releases (2.13 is the last series with the libxml2.so.2 soname that Qt links against)
  SET(RV_DEPS_LIBXML2_VERSION
      "2.13.9"
  )
  SET(RV_DEPS_LIBXML2_DOWNLOAD_HASH
      "ad95ba044a372e2f4c886cbac679e798"
  )

  # libxslt https://gitlab.gnome.org/GNOME/libxslt/-/releases (1.1.43 is the last release that builds with libxml2 2.13)
  SET(RV_DEPS_LIBXSLT_VERSION
      "1.1.43"
  )
  SET(RV_DEPS_LIBXSLT_DOWNLOAD_HASH
      "5dc0179c81be7a3082b43030ecfdebd4"
  )

  # zstd https://github.com/facebook/zstd/releases
  SET(RV_DEPS_ZSTD_VERSION
      "1.5.7"
  )
  SET(RV_DEPS_ZSTD_DOWNLOAD_HASH
      "780fc1896922b1bc52a4e90980cdda48"
  )
ENDIF()
