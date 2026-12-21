## [Unreleased]

### Features

- SG-44470: Add Custom brushes to OTIO Live Review ([#1574](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1574)) ([d96c62c](https://github.com/AcademySoftwareFoundation/OpenRV/commit/d96c62cb40517e0e4a41151db478a9f288652690))
- SG-47301: Add dodge and burn to stamp strokes ([#1553](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1553)) ([dbc274d](https://github.com/AcademySoftwareFoundation/OpenRV/commit/dbc274d1bac7ba25d0682490b932978d6863271d))
- SG-48023: Output HD formats on AJA SDI Out 3 with the 12G data formats ([#1537](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1537)) ([a3d792c](https://github.com/AcademySoftwareFoundation/OpenRV/commit/a3d792ce1bf18f0daa79dc1b0614e0a0aec34af0))
- SG-45884: Make CY2026 the default VFX platform ([#1464](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1464)) ([e3dda36](https://github.com/AcademySoftwareFoundation/OpenRV/commit/e3dda36b0f283e37a21484c63e1130484dd652bc))
- SG-47302: Add Eraser blend mode to stamp renderer ([#1529](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1529)) ([f9a8f34](https://github.com/AcademySoftwareFoundation/OpenRV/commit/f9a8f34c0cab1b930f41ff0702c332125f423948))
- SG-45414: Add rich text editing to Annotate Beta text boxes ([#1552](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1552)) ([8eb497d](https://github.com/AcademySoftwareFoundation/OpenRV/commit/8eb497d89d6d4272b175efdea76ad11244a4ce00))
- SG-46541: Connect custom brushes UI ([#1512](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1512)) ([a5070d3](https://github.com/AcademySoftwareFoundation/OpenRV/commit/a5070d3e1c40dfdf1946c969d1de19e30b0873a4))
- SG-45414: Limit the Annotate Beta text size to 8 to 72 ([#1524](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1524)) ([5ea0861](https://github.com/AcademySoftwareFoundation/OpenRV/commit/5ea08616a04dd51c9dee38fa2a63d94cc404f1eb))

### Bug Fixes

- SG-47017: Fix annotation opacity ([#1535](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1535)) ([99e5dec](https://github.com/AcademySoftwareFoundation/OpenRV/commit/99e5dec8d397676eab01df1c56aed68e3cd57862))
- SG-44907: Keep the Metal view clipped after moving RV to another screen ([#1514](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1514)) ([9c7a09d](https://github.com/AcademySoftwareFoundation/OpenRV/commit/9c7a09dad5e49405f42fc03b24b6660e2c056786))
- SG-45433: Require py7zr 1.1.3 or later (CVE-2026-23879) ([#1575](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1575)) ([f0a8abd](https://github.com/AcademySoftwareFoundation/OpenRV/commit/f0a8abdcfc80185fccfd917ff03c86023763e409))
- SG-47783: Strictly validate -eval/-pyeval expressions in rvlink URLs ([#1539](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1539)) ([38ecc6c](https://github.com/AcademySoftwareFoundation/OpenRV/commit/38ecc6c31e65eb72efacbdad425569e8824dc636))
- SG-44907: Keep Windows Qt release files whose names end with a d ([#1511](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1511)) ([b62f64c](https://github.com/AcademySoftwareFoundation/OpenRV/commit/b62f64ced299b819243f296fbea61cc26dcdcb2f))
- SG-45171: Fix viewport flicker with 8-bit output on depth-30 Linux screens ([#1532](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1532)) ([f826f26](https://github.com/AcademySoftwareFoundation/OpenRV/commit/f826f26374bf59862fed4c07ecc246f6f52962c0))
- SG-45854: Include ghost state in PaintIPNode command hashes ([#1531](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1531)) ([498741a](https://github.com/AcademySoftwareFoundation/OpenRV/commit/498741aad5ae70fd59c79029ebb4c742b1023b72))
- Redirect cout/cerr to the console window in all builds ([#1548](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1548)) ([8999bb7](https://github.com/AcademySoftwareFoundation/OpenRV/commit/8999bb79bf888a68ae7fb880b42e3ee8b210850e))
- SG-45909: Fix AJA Kona 5 12G single-link RGB output ([#1481](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1481)) ([de3d00b](https://github.com/AcademySoftwareFoundation/OpenRV/commit/de3d00be9ac4b85eb63e5832945891475bb433ad))
- SG-45325: Follow-up fixes for the IOoiio writeImage fix ([#1544](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1544)) ([a88af58](https://github.com/AcademySoftwareFoundation/OpenRV/commit/a88af58205f7be2e71733460de3ca22ebcda8ee7))
- SG-45325: IOoiio writeImage fix ([#1420](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1420)) ([2cfa6ef](https://github.com/AcademySoftwareFoundation/OpenRV/commit/2cfa6efcd4e9d5b56b164769231428d3cb6593a5))
- SG-45325: Follow-up fixes for the IOoiio writeImage fix ([#1534](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1534)) ([e168a91](https://github.com/AcademySoftwareFoundation/OpenRV/commit/e168a91383e4fa845e39e76ee504f574117447c2))
- SG-47684: Keep drag zoom centred on the cursor on high DPI displays ([#1519](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1519)) ([0045719](https://github.com/AcademySoftwareFoundation/OpenRV/commit/0045719618c270c700646a39def9898014725c2c))
- SG-47686: layer select offset on high DPI displays ([#1495](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1495)) ([65bfcba](https://github.com/AcademySoftwareFoundation/OpenRV/commit/65bfcbaedb87860d7f52a9c9a574614fa08c3cc3))
- SG-44617: Build imgui with custom RV_DEPS_BASE_DIR ([#1367](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1367)) ([4146702](https://github.com/AcademySoftwareFoundation/OpenRV/commit/4146702dd84dbb56a294d92a09693e6c238f689e))
- SG-46258: Keep the annotation color picker above the floating toolbar on Linux ([#1530](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1530)) ([f12b27f](https://github.com/AcademySoftwareFoundation/OpenRV/commit/f12b27fa06c440b66f75e3df49f381bc2261dcbc))
- Make resample method names const pointers to fix the macOS x86_64 link ([#1527](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1527)) ([ee30dcf](https://github.com/AcademySoftwareFoundation/OpenRV/commit/ee30dcfb886353fc50604ecb6f1c9b60c74ca5a9))
- Increase Crashpad signal stack size on Linux ([#1526](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1526)) ([69deb5d](https://github.com/AcademySoftwareFoundation/OpenRV/commit/69deb5dac586569df88e36ea24a0fed109b95089))
- SG-45213: Fix playback stutter and skipped frames with cached media ([#1477](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1477)) ([99eaeeb](https://github.com/AcademySoftwareFoundation/OpenRV/commit/99eaeeb36544143ae4495b0818e3087bcfeca70d))

### Build System

- SG-48022: Support flex 2.7 in the bundled FlexLexer.h headers ([#1557](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1557)) ([3ecbed5](https://github.com/AcademySoftwareFoundation/OpenRV/commit/3ecbed584fefdf49a92b425597d5c9083b6a25d1))
- SG-48124: Use OpenSSL 3.5.10 LTS for CY2025, CY2026 and Conan ([#1551](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1551)) ([7c6ea35](https://github.com/AcademySoftwareFoundation/OpenRV/commit/7c6ea35775013718f6d0c627b7c01fc6bc3998f2))
- SG-47668: Build minizip from zlib's contrib sources ([#1506](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1506)) ([9bef6fa](https://github.com/AcademySoftwareFoundation/OpenRV/commit/9bef6faf0a36c2026ae0578ed4b1e878027f1d31))
- Prefer the Apple flex on macOS ([#1536](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1536)) ([c0e57b7](https://github.com/AcademySoftwareFoundation/OpenRV/commit/c0e57b7eb91f8fe8090f9be238d62e6c6979a8c3))
- Update the version to 5.0.0 ([#1518](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1518)) ([ecf8bc1](https://github.com/AcademySoftwareFoundation/OpenRV/commit/ecf8bc15701bc163d23aa6744166fccefbdc3020))

### GitHub Actions

- Build Conan deps for CY2026 from per-year package files ([#1564](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1564)) ([fae7542](https://github.com/AcademySoftwareFoundation/OpenRV/commit/fae754291af4148177c3c3eae90becf87c956c6e))
- Fetch all pinned CCI commits in one git fetch (conan) ([#1562](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1562)) ([a2bacde](https://github.com/AcademySoftwareFoundation/OpenRV/commit/a2bacdeaac4b5cd3d154383b94c3a011479ba206))
- Remove macOS Intel builds ([#1561](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1561)) ([fa20607](https://github.com/AcademySoftwareFoundation/OpenRV/commit/fa206078f8436e0c8c5bb5d5fbca4940d3033d8d))
- Pin every Conan recipe to a CCI commit and validate pins ([#1559](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1559)) ([e63a9ec](https://github.com/AcademySoftwareFoundation/OpenRV/commit/e63a9eca2b37630903ad56fc2405d4743c871a2d))
- Pin Conan recipes that CCI dropped to their last CCI commit ([#1555](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1555)) ([69a2a38](https://github.com/AcademySoftwareFoundation/OpenRV/commit/69a2a38fa8055c8cab690ffb511265b4029917b6))
- Stop installing mingw-w64-x86_64-cmake-cmcldeps on Windows ([#1556](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1556)) ([84a5f1b](https://github.com/AcademySoftwareFoundation/OpenRV/commit/84a5f1b94ee00bc5f2580bca767d6682f52356f9))
- SG-45022: Build CY2026 with GCC 14 on Rocky Linux ([#1500](https://github.com/AcademySoftwareFoundation/OpenRV/pull/1500)) ([e1dfdd0](https://github.com/AcademySoftwareFoundation/OpenRV/commit/e1dfdd0d7d846c2252b74d8286c9d088246a4c59))

