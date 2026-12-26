# Systematics Project package format 1.0.0

[Traits README](../../README.md) · [User Guide](../Traits-User-Guide.md) · [Getting Started](../Traits-Getting-Started.md) · [Help](../Traits-Help.md)

**Traits 2026.1 · Build 251** · [Raw NEXUS](Raw-NEXUS-1.0.md) · **Project format** · [Format history](Version-History.md) · [Traits on GitHub](https://github.com/fishphylogeny/traits-releases)

**On this page** · [Directory layout](#directory-layout) · [Canonical manifest](#canonical-manifest) · [Scientific records and version changes](#scientific-records-and-version-changes) · [Save transactions and limits](#save-transactions-and-limits) · [Comparing changes](#comparing-changes)

---

**Development reference, November 2026.** This edition describes the Traits development writer with raw NEXUS 1.0.0. Published releases that predate the extension can create valid 1.0.0 containers without it. Discover features from the package contents.

A `.sysproject` is a directory. On macOS its document type is `com.fishphylogeny.systematics-project`. Finder can display the directory as one document. On any filesystem a reader can open the children directly. Work with a closed, consistent copy. The public read-only interface for scientific data is [Raw NEXUS 1.0.0](Raw-NEXUS-1.0.md).

## Directory layout

| Relative path | Role |
| --- | --- |
| `manifest.json` | Canonical routing, identity, and save revision |
| `shared/{taxa,taxonomy,references,attachments,provenance}/index.json` | Independently versioned shared registries |
| `shared/matrix-history/index.json` | Matrix history when present |
| `modules/<identifier>/module.json` | Module descriptor matching its manifest entry |
| `modules/com.fishphylogeny.traits/matrix.json` | MatrixProject, including matrix core, molecular alignments, tree workspace when present, and Traits-owned project state |
| `modules/com.fishphylogeny.traits/molecular-sources/<lowercase-uuid>.original` | Byte-exact archived alignment input when present. Its digest is recorded on the associated matrix |
| `raw NEXUS/inventory.json`, `raw NEXUS/v1/…` | Optional public, generated scientific interchange. Inventory version selects the reader |

The package can include further indexes, sources, run archives, sketches, media, and application-owned files. Treat unknown children as opaque. File extensions alone do not establish their scientific meaning. External media and externally stored analysis results may reside outside the package. A portable archive of an entire project requires those dependencies as well. The recovery directory contains no copies of images.

## Canonical manifest

The normative field types for this container are in [the JSON schema](manifest-1.0.schema.json). UTF-8 JSON object keys are case-sensitive. UUIDs identify projects, revisions, and scientific records. Compare UUID values independently of letter case. Relative paths use slash separators. Absolute paths, empty components, reverse slashes, dot traversal, and package symlinks are unsafe.

The required root members are `containerFormatVersion`, `projectID`, `revisionID`, `displayName`, `createdAt`, `lastSavedAt`, `lastSavedBy`, `sharedSchemaVersions`, and `modules`. The writer emits ISO 8601 timestamp strings. The writer object identifies the application and its version. Each entry in the shared schema map is a string. Each module descriptor has an identifier, independent schema version, and path equal to `modules/<identifier>/`. The descriptor may also include capabilities, minimum reader version, creating application and version, and compatibility metadata. Identifiers must be unique within the module list. Readers preserve unknown object members. An optional predecessor revision UUID links a save to its predecessor. An absent predecessor or the historical explicit JSON null denotes no predecessor.

## Scientific records and version changes

The format has separate container, module, matrix serialization, and public inventory versions. A revision UUID identifies one saved project state. Application build numbers, export versions, and Git commits have different meanings. The compatible development Traits module is 1.7.0 and current MatrixProject version is 23. See [version history](Version-History.md).

In Traits, the matrix core lists taxa and characters in document order. IDs link cells to taxa and characters. A non-string-key Swift dictionary may encode as alternating key/value array elements. Cell kinds distinguish single, uncertain, polymorphic, inapplicable, and missing states. Each molecular matrix stores an independent ordered list of aligned sequence records, stable IDs, alphabet, and source linkage. Library trees can embed a base64-encoded versioned JSON tree record. Root orientation and scientific rootedness are separate. Support values have typed meanings, targets, and provenance. The public guide explains the stable projection for consumers that do not implement these application models.

Only read or update a module with a supported schema. Current package writers reject unsupported container versions. Traits checks the owned module's version, opens compatible older data, and updates on an authorized save. Preserve other applications’ modules, unknown data, and exact original bytes. No format reader should change source files simply by opening them. A later format edition must document incompatible assumptions and migrations before distribution.

### Optional built-in parsimony run records

The Traits development writer can add `shared/analysis-runs/<lowercase-run-uuid>/builtin-parsimony.json` with integer `schemaVersion` 1. Its paired `settings.json` records the starting configuration. A finished engine invocation can add `result.json` with the frozen scoring matrix, resolved settings, progress, lengths, and indexed Newick trees. When at least one tree was retained, `retained.nex` contains the translated tree set. The summary identifies status, dates, input dimensions, best length when available, retained count, and linked project tree roles. Consensus summaries are derived from the retained set. Readers can preserve an unfamiliar run directory opaquely. An incomplete receipt can be the last saved state of an interrupted search.

## Save transactions and limits

The writer starts from the opened inventory, applies owned or explicitly authorized updates, regenerates recovery files from the assembled snapshot, stages a complete package on the destination volume, validates it, and performs the coordinated replacement. A failed resource check or staged validation leaves the destination intact. The initial project fingerprint protects the normal in-place save against external revisions. The recovery folder and canonical records therefore describe the same write by a participating writer. An older writer can copy an existing extension without refreshing it. Readers with access to canonical files can verify the source digests in the inventory.

Default safety ceilings are 16 MiB for the manifest, 512 MiB per package child, 100,000 children, and 2 GiB total child-file bytes. These limits govern admission to the current writers. Generated recovery data counts toward them. External dependencies are outside this byte total.

## Comparing changes

Close the project or take a consistent snapshot before comparing directories. Compare `raw NEXUS/v1` and its inventory for scientific changes. Check the canonical indexes for metadata outside the projection. A changed revision UUID or save time by itself has no biological meaning. Stable UUID-based filenames make renames and duplicate titles reviewable. A Git diff of two text snapshots can be useful. Saving a project does not initialize Git, make a commit, or publish data.

---

[Traits README](../../README.md) · [User Guide](../Traits-User-Guide.md) · [Getting Started](../Traits-Getting-Started.md) · [Help](../Traits-Help.md) · [Back to top](#systematics-project-package-format-100)
