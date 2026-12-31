# What’s new in Traits

[Traits README](README.md) · [Version history](VERSIONS.md) · [All releases](https://github.com/fishphylogeny/traits-releases/releases)

## Traits 2026.2 (build 255) release candidate

**Not yet released.** Build 255 has passed local qualification; distribution signing, notarization, and exact signed-build qualification are pending. The current public download is still 2026.1 (build 252).

- **Resilient compact projects (opt-in).** The separate-copy workflow reduces repeated-save growth while retaining scientific data, evidence, and full project history. Two separately stored, verified sets of native and scientific data support repair into a separate verified copy when one set is damaged. Keep external backups: this is not protection against loss of the entire project or disk.
- **Storage and performance.** The initial resilient copy can be larger than the original because it retains redundant recovery data. Subsequent small edits add much less data, but project size is not capped. Large migrations, saves, and history operations can still take time and substantial memory.
- **Project integrity.** The new project format preserves historical checkpoints and independent NEXUS backups of representable data. Cancellation, crash recovery, and safe refusal of unsupported file formats were tested on disposable projects.

**Project compatibility:** Traits 2026.1 (build 252), earlier Traits betas, and the earlier 2026.2 test builds 253 and 254 cannot open projects created or upgraded to the new resilient compact format (container 2.1.1). Build 255 continues to read and write existing legacy and earlier compact formats. Upgrading is an explicit, separate-copy operation; retain the original or a verified complete backup if you need to return to an older version. Later edits in the upgraded copy are not included in the retained original. The `.sysproject` extension alone does not identify the format, and renaming a file does not convert it.

## Traits 2026.1 (build 252)

**Initial release · 27 December 2026** · [Release notes](https://github.com/fishphylogeny/traits-releases/releases/tag/v2026.1-build252) · [Download this build](https://github.com/fishphylogeny/traits-releases/releases/download/v2026.1-build252/Traits-macOS-arm64.zip)

- **Follow a score back to its evidence.** Keep discrete character definitions, observations, specimens, photographs, and citations together in a Systematics Project.
- **Examine a phylogeny.** Open a tree on its own, browse a collection, or map characters from your matrix onto the tree.
- **Analyze and share.** Work with morphological and molecular data, run built-in parsimony or connect IQ-TREE or PAUP\*, and choose result trees to keep. Export trees, NEXUS matrices, and illustrated figures.
- **Learn with a practice copy.** Follow the in-app illustrated guide using the bundled *Icelinus* project and save your own copy.

[Installation and requirements](INSTALL.md) · [Getting started](INSTALL.md#try-the-example-to-start) · [Back to the Traits README](README.md)
