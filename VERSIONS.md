# Traits version history

[Traits README](README.md) · [What’s new](CHANGELOG.md) · [All GitHub releases](https://github.com/fishphylogeny/traits-releases/releases) · [How to cite Traits](README.md#cite-traits)

To reproduce an analysis, use the version and build in **Traits → About Traits**. Choose that build’s release page for the original download, checksum, and release notes. The matching documentation is included in the application. The latest download can change as new versions appear.

## Upcoming release candidate

### Traits 2026.2 (build 255)

| Item | Details |
| --- | --- |
| Status | Local qualification complete; distribution signing, notarization, and exact signed-build qualification pending; not available to download. |
| Notes | [Release-candidate notes](CHANGELOG.md#traits-20262-build-255-release-candidate) |
| Requirements | Apple silicon only, macOS 14 Sonoma or later. Intel Macs are unsupported. |
| Project formats | Read/write existing legacy and compact projects; opt-in separate copy to resilient container 2.1.1. |

**Project compatibility:** Traits 2026.1 (build 252), earlier Traits betas, and the earlier 2026.2 test builds 253 and 254 cannot open projects created or upgraded to the new resilient compact format (container 2.1.1). Build 255 continues to read and write existing legacy and earlier compact formats. Upgrading is an explicit, separate-copy operation; retain the original or a verified complete backup if you need to return to an older version. Later edits in the upgraded copy are not included in the retained original. The `.sysproject` extension alone does not identify the format, and renaming a file does not convert it.

The released 2026.1 installer and checksum below remain unchanged until a new signed and notarized build is published.

## First release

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
