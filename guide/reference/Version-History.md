# Project format history

[Traits README](../../README.md) · [User Guide](../Traits-User-Guide.md) · [Getting Started](../Traits-Getting-Started.md) · [Help](../Traits-Help.md)

**Traits 2026.1 · Build 252** · [Raw NEXUS](Raw-NEXUS-1.0.md) · [Project format](Systematics-Project-1.0.md) · **Format history** · [Traits on GitHub](https://github.com/fishphylogeny/traits-releases)

**On this page** · [Qualification of the 1.0.0 development projection](#qualification-of-the-100-development-projection)

---

| Edition | Compatibility and scope |
| --- | --- |
| Container 1.0.0, before raw NEXUS | Directory package with a routing manifest, shared registries, independent application modules, and preserved original archives. The optional recovery directory can be absent. |
| Raw NEXUS 1.0.0, November 2026 development candidate | Adds a versioned, independently readable scientific projection, companion metadata, SHA-256 inventory, and standard-library reader. Container 1.0.0 stays compatible. A participating writer creates the folder on the next successful save. |
| Optional run receipt, Traits 2026.1 | A built-in parsimony run can carry a version 1 summary, exact analysis settings, and retained trees. The container and recovery inventory keep their existing editions. |

Project revisions, application release notes, and format editions have independent histories. Keep published edition documents accessible. For a new edition, document field and path changes, migration behavior, compatible readers, known omissions, and the first qualified build. Include the public container spec and recovery guide with each guide, help, or reference refresh. Verify the edition against a package emitted by that build, then run the bundled reader on an isolated copy missing its primary metadata. Record the revision and results before packaging or publication.

## Qualification of the 1.0.0 development projection

The Traits package-writer suite passed 66 tests. With only the recovery directory present, the independent reader verified 64 entries including 61 library trees. Tree clades and branch lengths matched the corresponding node and edge records. A second fixture preserved three alignments, source row order, gaps, all-N observations, and three local codon-position sets. PAUP* 4.0a168 parsed generated morphology, DNA, and tree examples.

This GitHub documentation branch describes the tested local development implementation. It does not announce an application release. Existing packages advertise the public interface by including its versioned inventory.

---

[Traits README](../../README.md) · [User Guide](../Traits-User-Guide.md) · [Getting Started](../Traits-Getting-Started.md) · [Help](../Traits-Help.md) · [Back to top](#project-format-history)
