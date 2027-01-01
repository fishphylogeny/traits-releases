# Traits version history

[Traits README](README.md) · [What’s new](CHANGELOG.md) · [All GitHub releases](https://github.com/fishphylogeny/traits-releases/releases) · [How to cite Traits](README.md#cite-traits)

To reproduce an analysis, use the version and build in **Traits → About Traits**. Choose that build’s release page for the original download, checksum, and release notes. The matching documentation is included in the application. The latest download can change as new versions appear.

## Current release

### Traits 2027.1 (build 264)

| Item | Details |
| --- | --- |
| Release | [Traits 2027.1 (build 264)](https://github.com/fishphylogeny/traits-releases/releases/tag/v2027.1-build264) · [What’s new](CHANGELOG.md#traits-20271-build-264) |
| Release date | 1 January 2027 |
| Documentation | Open **Help → Traits User Guide** in the app. |
| Tag | `v2027.1-build264` |
| Application | [Traits-macOS-arm64.zip](https://github.com/fishphylogeny/traits-releases/releases/download/v2027.1-build264/Traits-macOS-arm64.zip) · 35,261,294 bytes · Signed and notarized |
| Requirements | Apple silicon only, macOS 14 Sonoma or later. Intel Macs are unsupported. |
| Project formats | New projects default to 2.1.1; existing 1.0 or internal preview 2.0 projects retain their format unless explicitly converted. |

**SHA-256 for this ZIP**

`1172051aaf2619d75cbe5a67e595dae174d8fb537f6fc8ef7cc12eb8fa7e51d5`

> Smith, W. L., and M. G. Girard. 2027. *Traits* (version 2027.1, build 264) [software]. Lawrence, Kansas, USA. <https://github.com/fishphylogeny/traits-releases/releases/tag/v2027.1-build264>

**Project compatibility:** Traits 2026.1 (build 252), earlier Traits betas, and internal 2026.2 test builds 253 and 254 cannot open projects in the new resilient compact format (container 2.1.1). Newly created projects in build 264 save in 2.1.1 by default. Existing public legacy 1.0 projects retain their format on ordinary Save and Save As; the earlier compact 2.0 format was an internal preview and also remains supported. For an existing project, use File → Create Resilient Compact Copy (recommended, 2.1.1) and keep a verified complete original or backup. The retained File → Update Project as Copy command creates an older internal-preview 2.0 copy from a saved legacy project; it is not the recommended resilient upgrade. Later edits in the converted copy are not included in the retained original. The `.sysproject` extension alone does not identify the format, and renaming a file does not convert it.

The prior 2026.1 installer and checksum below remain available unchanged.

## Previous release

### Traits 2026.1 (build 252)

| Item | Details |
| --- | --- |
| Release | [Traits 2026.1 (build 252)](https://github.com/fishphylogeny/traits-releases/releases/tag/v2026.1-build252) · [What’s new](CHANGELOG.md#traits-20261-build-252) |
| Release date | 27 December 2026 |
| Requirements | Apple silicon only, macOS 14 Sonoma or later. Intel Macs are unsupported. |
| Documentation | Open **Help → Traits User Guide** in the app. |
| Tag | `v2026.1-build252` |
| Application | [Traits-macOS-arm64.zip](https://github.com/fishphylogeny/traits-releases/releases/download/v2026.1-build252/Traits-macOS-arm64.zip) · 34,610,593 bytes · Signed and notarized |

**SHA-256 for this ZIP**

`6baae5c1156cf0581790191d9b64fc7fb17bc013e280b12e88fc10fd2fc770b3`

> Smith, W. L., and M. G. Girard. 2026. *Traits* (version 2026.1) [software]. Lawrence, Kansas, USA. <https://github.com/fishphylogeny/traits-releases>

## Earlier versions

There are no earlier public versions. As new versions appear, this archive will retain each release alongside its original release notes and checksum.

[Back to the Traits README](README.md)
