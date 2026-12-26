# Raw NEXUS recovery and interoperability 1.0.0

[Traits README](../../README.md) · [User Guide](../Traits-User-Guide.md) · [Getting Started](../Traits-Getting-Started.md) · [Help](../Traits-Help.md)

**Traits 2026.1 · Build 252** · **Raw NEXUS** · [Project format](Systematics-Project-1.0.md) · [Format history](Version-History.md) · [Traits on GitHub](https://github.com/fishphylogeny/traits-releases)

**On this page** · [Reading the inventory](#reading-the-inventory) · [What the files recover](#what-the-files-recover) · [Cross-platform example](#cross-platform-example)

---

Open a copy of the project as a directory. On macOS use **Show Package Contents**. The exact case-sensitive relative path is **`raw NEXUS/inventory.json`**. There is one ASCII space between `raw` and `NEXUS`. No installation of Traits, IQ-TREE, or PAUP* is required. If the folder is absent, the project may predate this extension. If the primary manifest is unreadable, start with this inventory. If the inventory itself is damaged, individual `.nex` files and their neighboring `.json` companions can still be opened by hand.

The field-level contract is available as [JSON Schema](inventory-1.0.schema.json).

## Reading the inventory

1. Decode the inventory as UTF-8 JSON. Require `format = org.fishphylogeny.raw-nexus` and a supported `version`. The example supports exactly 1.0.0. An unfamiliar version warrants a compatible reader.
2. Read `omissions` for datasets or features the writer could not project. For each `entries` member, keep `kind`, `id`, original `name`, canonical `source`, and `notes`. When an identical tree is mirrored by both applications, `alsoRepresentedIn` can list the other source. Divergent representations retain separate paths even when an ID matches.
3. Resolve `path` and `metadataPath` relative to the inventory directory. Reject absolute, traversing, or symlinked children. Verify their bytes against `sha256` and `metadataSHA256` respectively. Hashes are lowercase hexadecimal SHA-256 of the file exactly as stored.
4. Pass the NEXUS bytes to a data parser. Names may contain Unicode, spaces, and escaped apostrophes. The first line is `#NEXUS`. Files use UTF-8 without a BOM and LF line endings. The writer emits DATA, SETS, ASSUMPTIONS, and TREES blocks as appropriate. Companion JSON supplies meanings and identifiers outside these blocks.

The root also includes `projectID`, a map of canonical package-relative `sourceSHA256` values, and the module version map. A standalone reader needs only the inventory and listed files. Hashes detect changes to bytes. They do not authenticate authorship. An older application can preserve this directory while updating a different canonical revision. If freshness matters and canonical data is available, compare its hashes.

Each basename is a lowercase UUID. The collection directory identifies Traits alignments, morphology, and trees. Entries are sorted by relative path. Titles and labels do not serve as filenames. Ordinary duplicate titles are safe. Case-insensitive colliding terminal labels receive distinct deterministic aliases, with the exact original spelling in the companion. Treat the source collection and ID together as a key.

## What the files recover

**Molecular matrices.** One file per represented DNA or RNA alignment, with the persisted row order, ambiguity symbols, gaps, and missing data. A row of N remains a present row. The writer keeps an alignment whole when the application has no explicit locus map. It recovers simple numerical CHARSET declarations in supported original NEXUS SETS blocks when the archived input digest matches. Coordinates are one-based and local to that alignment. More complex source expressions remain in the archived original. Character sets and codon positions do not establish separate genes.

**Morphology.** A DATA block carries discrete states, character and state labels. Parentheses denote polymorphism, braces uncertainty, `?` missing, and `-` inapplicable. Supported ordering, weights, and exclusion sets appear in ASSUMPTIONS. Named sets and partitions use stable IDs with names in the sidecar. Custom state order and step-matrix text require the sidecar when plain NEXUS assumptions cannot express the stored semantics faithfully. The Traits matrix preserves document row order. Unsupported cell encodings produce an omission.

**Trees.** A TREES block describes each stored canonical topology with quoted labels and unambiguous native branch lengths. A rooted or unrooted marker is emitted when supported by scientific provenance. Tree sidecars carry stable node and edge IDs, imported labels, typed numeric values with their original targets, scientific rootedness, and available tree-linked time layouts, units, and display-root information. Read the sidecar for support definitions or multiple numeric values. A consensus frequency and a bootstrap percentage can have different meanings even if both read 75. Underlying trees in archived engine files, pending imports, and individual resampling replicates are not library trees until stored as such.

**Preserved elsewhere.** Original imports and analysis reports remain canonical archives. Generated NEXUS is an interoperable scientific projection. Raw images, external location bookmarks, attachments, workspace layout, editing history, full evidentiary records, and arbitrary third-party schemas are outside the projection. An incomplete entry is reported through notes or an omission. Consult the canonical project or exact source when these details matter. Recovery by third-party software is a read-only contract. A writer that edits these backups cannot update the authoritative project.

## Cross-platform example

Download [read_raw_nexus.py](read_raw_nexus.py). From a terminal run:

```sh
python3 read_raw_nexus.py "Museum study.sysproject"
```

On Windows, `py -3` may be used in place of `python3`. The script prints one JSON line per verified entry and reports omissions on standard error. In Python, iterate over `entries(Path("Museum study.sysproject"))` to obtain each descriptor and local NEXUS path, then hand that path to a scientific parser. The reader never opens the canonical manifest or writes to the project.

The public NEXUS syntax is described by Maddison, Swofford, and Maddison (1997). [Original specification](https://doi.org/10.1093/sysbio/46.4.590)

---

[Traits README](../../README.md) · [User Guide](../Traits-User-Guide.md) · [Getting Started](../Traits-Getting-Started.md) · [Help](../Traits-Help.md) · [Back to top](#raw-nexus-recovery-and-interoperability-100)
