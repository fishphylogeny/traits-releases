<img align="right" src="guide/assets/traits-icon.png" width="66" alt="Traits app icon">

# Traits for Mac

Score a morphological matrix, follow a character across a phylogeny, and see the specimen or publication behind a score. Traits keeps those connections in one local project.

**2026.1 · Build 251** &nbsp; · &nbsp; **Apple silicon only** &nbsp; · &nbsp; **macOS 14 Sonoma or later**

Intel Macs are unsupported.

**[Download the latest Traits for Mac](https://github.com/fishphylogeny/traits-releases/releases/latest/download/Traits-macOS-arm64.zip)** · [Installation](INSTALL.md) · [All releases](https://github.com/fishphylogeny/traits-releases/releases)

> **First release pending.** The download link will work once the first verified ZIP is published.

[Getting Started](guide/Traits-Getting-Started.md) · [User Guide](guide/Traits-User-Guide.md) · [Help](guide/Traits-Help.md) · [What’s new](CHANGELOG.md#traits-20261-build-251) · [Version history](VERSIONS.md) · [Cite Traits](#cite-traits)

## Why did we create Traits?

Morphological data collection is increasingly important in a phylogenomic world, but the software to facilitate and store this information has lagged behind. We designed Traits to close the gap between sophisticated software for molecular data and software that accommodates both morphological and molecular analyses. Traits is opinionated software focused on coding, storing, and analyzing morphological and other categorical features alone or in concert with DNA sequence data. The program allows researchers to define characters and character states, score and image features, document who made each observation and its source (e.g., a specimen catalog number or previously published observation), conduct phylogenetic analyses, and reconstruct and interpret character evolution. Traits is designed for systematists, comparative anatomists, paleontologists, and evolutionary biologists.

## Inside the practice project

In the sample, a score of **0** for the basihyal of *Icelinus quadriseriatus* means **absent**. Follow that cell to the photograph of the cleared and stained specimen. Select any screenshot for the full-size view.

| **Matrix** · Read the selected score and state definition | **Evidence** · Inspect the specimen record and image |
| --- | --- |
| [![Matrix with the basihyal score selected for Icelinus quadriseriatus](guide/images/matrix-score.png)](guide/images/matrix-score.png) | [![Evidence for the same cell, including a photograph of the gill arches](guide/images/evidence.png)](guide/images/evidence.png) |
| **Tree** · See where characters change | **Atlas** · Arrange specimen images into a figure |
| [![Cladogram with character changes numbered along its branches](guide/images/tree-optimization.png)](guide/images/tree-optimization.png) | [![Atlas showing four labeled anatomical panels and figure settings](guide/images/atlas.png)](guide/images/atlas.png) |

## What you can do

- **Score discrete characters.** Define states, pick a state or type its number, and distinguish polymorphism, uncertainty, missing data, and inapplicability.
- **Document observations.** Connect a score to a specimen, preparation, reference, photograph, or note. Check where evidence is still missing.
- **Explore trees.** Open Newick or NEXUS directly, reroot a tree, map characters, and export the selected tree.
- **Work with DNA.** Import alignments, check taxon matches, and review partitions for analyses that combine DNA and morphology.
- **Run searches.** Use built-in parsimony or a separate installation of IQ-TREE or PAUP\*. Review the run and choose which trees to add.
- **Share your work.** Assemble figures in Atlas, export a matrix as NEXUS, or make a portable project with embedded images.

## Cite Traits

If you find Traits useful in your research, please cite the version you used.

> Smith, W. L., and M. G. Girard. 2026. *Traits* (version 2026.1) [software]. Lawrence, Kansas, USA. <https://github.com/fishphylogeny/traits-releases>

Give the exact build and the versions of any external programs in your methods. For built-in parsimony, cite the [methods you used](guide/Traits-User-Guide.md#citing-built-in-parsimony). [Version history](VERSIONS.md) pairs each release with its guide.

## People and support

Directed by [W. Leo Smith](https://www.fishphylogeny.com/lab) and [Matthew G. Girard](https://www.mgirard.fish/), with development assistance from OpenAI Codex and Anthropic Claude.

[Report a problem](guide/Traits-Help.md#what-to-include) · [Read the guide offline](INSTALL.md#read-the-guide-offline) · [Project format](guide/reference/Systematics-Project-1.0.md) · [Raw NEXUS](guide/reference/Raw-NEXUS-1.0.md)
