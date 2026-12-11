# CY2026 VFX Reference Platform versions of dependencies see https://vfxplatform.com/

IF(RV_VFX_PLATFORM STREQUAL "CY2026")
  # Year
  SET(RV_VFX_CY_YEAR
      "2026"
  )
  SET(RV_VFX_CY2026
      ON
  )
  ADD_COMPILE_DEFINITIONS(QT65ON)

  # Boost
  SET(RV_DEPS_BOOST_VERSION
      "1.88.0"
  )
  SET(RV_DEPS_BOOST_MAJOR_MINOR_VERSION
      "1_88"
  )
  SET(RV_DEPS_BOOST_DOWNLOAD_HASH
      "6cd58b3cc890e4fbbc036c7629129e18"
  )

  # Cryptography https://cryptography.io/en/latest/changelog/ Newer than the CY2024/CY2025 pin because Python 3.13 needs it: 42.x vendors pyo3-ffi 0.20, whose
  # build aborts with "the configured Python interpreter version (3.13) is newer than PyO3's maximum supported version (3.12)".
  SET(RV_DEPS_CRYPTOGRAPHY_VERSION
      "45.0.7"
  )

  # Cython https://github.com/cython/cython/releases Pinned because numpy 2.3.0 declares an unbounded "Cython>=3.0.6" build requirement, so pip's build
  # isolation would otherwise resolve the newest Cython. Cython 3.3.0 breaks Meson's cython sanity check ("Compiler cython cannot compile programs") when
  # building numpy from source. CY2023-CY2025 do not need this: their numpy versions cap Cython themselves (<3.0 / <3.1).
  SET(RV_DEPS_CYTHON_VERSION
      "3.2.9"
  )

  # Imath Can find the build version in OpenRV/_build/RV_DEPS_IMATH/install/lib/
  SET(RV_DEPS_IMATH_VERSION
      "3.2.2"
  )
  SET(RV_DEPS_IMATH_DOWNLOAD_HASH
      "d9c3aadc25a7d47a893b649787e59a44"
  )
  SET(RV_DEPS_IMATH_LIB_VER
      "30.${RV_DEPS_IMATH_VERSION}"
  )
  SET(RV_DEPS_IMATH_LIB_MAJOR
      "3_2"
  )

  # NumPy https://numpy.org/doc/stable/release.html
  SET(RV_DEPS_NUMPY_VERSION
      "2.3.0"
  )

  # OCIO https://github.com/AcademySoftwareFoundation/OpenColorIO
  SET(RV_DEPS_OCIO_VERSION
      "2.5.0"
  )
  SET(RV_DEPS_OCIO_VERSION_SHORT
      "2_5"
  )
  SET(RV_DEPS_OCIO_DOWNLOAD_HASH
      "fd402ea99fd2c4e5b43ea31b4a3387df"
  )

  # OpenEXR https://github.com/AcademySoftwareFoundation/openexr/releases
  SET(RV_DEPS_OPENEXR_VERSION
      "3.4.3"
  )
  SET(RV_DEPS_OPENEXR_DOWNLOAD_HASH
      "c11676598aa27a01a1cd21ad75b72e44"
  )
  SET(RV_DEPS_OPENEXR_LIBNAME_SUFFIX
      "3_4"
  )
  SET(RV_DEPS_OPENEXR_LIB_VERSION_SUFFIX
      "33.${RV_DEPS_OPENEXR_VERSION}"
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

  # Pydantic https://docs.pydantic.dev/latest/changelog/ Newer than the CY2024/CY2025 pin because Python 3.13 needs it: pydantic 2.7 pulls in pydantic-core
  # 2.18, whose build-time generate_self_schema.py calls ForwardRef._evaluate() with the pre-3.13 signature and fails with "missing 1 required keyword-only
  # argument: 'recursive_guard'".
  SET(RV_DEPS_PYDANTIC_VERSION
      "2.11.10"
  )

  # PySide
  SET(RV_DEPS_PYSIDE_VERSION
      "6.8.3"
  )
  SET(RV_DEPS_PYSIDE_DOWNLOAD_HASH
      "2a81028f5896edeb9c2a80adac3a8e68"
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
      "3.13.18"
  )
  SET(RV_DEPS_PYTHON_DOWNLOAD_HASH
      "11547beb035fc571033540a0da86e208"
  )

  # Qt
  SET(RV_DEPS_QT_VERSION
      "6.8.3"
  )
  SET(RV_DEPS_QT_MAJOR
      "6"
  )
ENDIF()
