# What’s new in Traits

[Traits README](README.md) · [Version history](VERSIONS.md) · [All releases](https://github.com/fishphylogeny/traits-releases/releases)

## Traits 2026.2 (build 253) release candidate

**Not yet released.** The current public download is still 2026.1 (build 252).

- **Compact projects.** An explicit update-as-copy workflow introduces a more compact on-disk project container while retaining scientific data, evidence, and project history. The original project and a verified complete legacy backup provide a way back to an older version.
- **Project integrity.** The new project format preserves historical checkpoints and independent NEXUS backups of representable data. Cancellation, crash recovery, and safe refusal of unsupported file formats were tested on disposable projects.

**Project compatibility:** Traits 2026.1 (build 252) and earlier Traits betas do not open projects converted to the new compact project format (container version 2). Traits 2026.2 can still open existing legacy-format projects. Use **File → Update Project as Copy** to convert a project without overwriting its original; keep the complete legacy-format original or verified backup if you need to return to an older version. Edits made later to the compact copy are not included in that retained legacy backup. The `.sysproject` extension alone does not identify the format, and changing a filename does not convert it.

## Traits 2026.1 (build 252)

**Initial release · 27 December 2026** · [Release notes](https://github.com/fishphylogeny/traits-releases/releases/tag/v2026.1-build252) · [Download this build](https://github.com/fishphylogeny/traits-releases/releases/download/v2026.1-build252/Traits-macOS-arm64.zip)

- **Follow a score back to its evidence.** Keep discrete character definitions, observations, specimens, photographs, and citations together in a Systematics Project.
- **Examine a phylogeny.** Open a tree on its own, browse a collection, or map characters from your matrix onto the tree.
- **Analyze and share.** Work with morphological and molecular data, run built-in parsimony or connect IQ-TREE or PAUP\*, and choose result trees to keep. Export trees, NEXUS matrices, and illustrated figures.
- **Learn with a practice copy.** Follow the in-app illustrated guide using the bundled *Icelinus* project and save your own copy.

[Installation and requirements](INSTALL.md) · [Getting started](INSTALL.md#try-the-example-to-start) · [Back to the Traits README](README.md)
