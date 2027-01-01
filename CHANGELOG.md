# What’s new in Traits

[Traits README](README.md) · [Version history](VERSIONS.md) · [All releases](https://github.com/fishphylogeny/traits-releases/releases)

## Traits 2027.1 (build 262) release candidate

**Not yet released.** The 2026.2 development candidates were not publicly released. The next release is 2027.1. Build 262 follows locally qualified build 261 and adds independently reviewed speed improvements. Local unsigned regression, exact data validation, large-project cancellation and retry, earlier-compatible-reader restoration, and cross-app qualification passed. Project format and scientific behavior are unchanged. Distribution signing, notarization, clean-account portability and qualification of the exact signed build are still pending. The current public download is still 2026.1 (build 252).

- **Resilient compact projects.** New projects use the resilient format by default. Existing projects convert only by an explicit separate-copy operation; the workflow reduces repeated-save growth while retaining scientific data, evidence, and full project history. Two separately stored, verified sets of native and scientific data support repair into a separate verified copy when one set is damaged. Keep external backups: this is not protection against loss of the entire project or disk.
- **Storage and performance.** The initial resilient copy can be larger than the original because it retains redundant recovery data. Subsequent small edits add much less data, but project size is not capped. Large migrations, saves, and history operations can still take time and substantial memory. Bounded grouped durable writes and reuse of limited, validated unchanged matrix information reduce conversion and ordinary save delays without changing the format, scientific validation, full history, or independently stored recovery copies. Performance varies by project and hardware.
- **Further performance improvement.** A further bounded parallel matrix and checkpoint optimization improved ordinary save and reopen times without changing the format or weakening independent recovery. In matched local unsigned trials on a 372 MB project, ordinary saves of one score fell from 62.46/55.84 to 52.83/45.08 seconds, while reopening fell from 21.32 to 17.95 seconds. Small projects changed little; the first open after conversion was unchanged. Peak save memory was about 7.5 GB; 8 GB Macs and the exact signed app are not yet qualified. These are local test results, not performance guarantees.
- **Extensibility.** Optional manifest and module-record extensions and separate opaque files survive compatible saves. Unsupported mandatory module requirements are rejected before editing; arbitrary unknown nested data in an owned typed module is not guaranteed to round-trip.
- **Recovery and portability.** Refined damaged-project refusal and explicit verified repair into a separate copy, including narrowly validated macOS metadata-only companions on exFAT. Ordinary open remains strict; the original source is preserved.
- **Build maintenance.** Updated task-local authorization and file-manager usage for current Swift concurrency diagnostics without a project-format change.
- **Project integrity.** The new project format preserves historical checkpoints and independent NEXUS backups of representable data. Cancellation, crash recovery, and safe refusal of unsupported file formats were tested on disposable projects.

**Project compatibility:** Traits 2026.1 (build 252), earlier Traits betas, and internal 2026.2 test builds 253 and 254 cannot open projects in the new resilient compact format (container 2.1.1). Newly created projects in build 262 save in 2.1.1 by default. Existing public legacy 1.0 projects retain their format on ordinary Save and Save As; the earlier compact 2.0 format was an internal preview and also remains supported. To convert an existing project, choose File → Create Resilient Compact Copy and keep a verified complete original or backup. Later edits in the converted copy are not included in the retained original. The `.sysproject` extension alone does not identify the format, and renaming a file does not convert it.

## Traits 2026.1 (build 252)

**Initial release · 27 December 2026** · [Release notes](https://github.com/fishphylogeny/traits-releases/releases/tag/v2026.1-build252) · [Download this build](https://github.com/fishphylogeny/traits-releases/releases/download/v2026.1-build252/Traits-macOS-arm64.zip)

- **Follow a score back to its evidence.** Keep discrete character definitions, observations, specimens, photographs, and citations together in a Systematics Project.
- **Examine a phylogeny.** Open a tree on its own, browse a collection, or map characters from your matrix onto the tree.
- **Analyze and share.** Work with morphological and molecular data, run built-in parsimony or connect IQ-TREE or PAUP\*, and choose result trees to keep. Export trees, NEXUS matrices, and illustrated figures.
- **Learn with a practice copy.** Follow the in-app illustrated guide using the bundled *Icelinus* project and save your own copy.

[Installation and requirements](INSTALL.md) · [Getting started](INSTALL.md#try-the-example-to-start) · [Back to the Traits README](README.md)
