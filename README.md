<img align="right" src="screenshots/traits-icon.png" width="66" alt="Traits app icon">

# Traits for Mac

Score a morphological matrix, follow a character across a phylogeny, and see the specimen or publication behind a score. Traits keeps those connections in one local project.

**2026.1 · Build 252** &nbsp; · &nbsp; **Apple silicon only** &nbsp; · &nbsp; **macOS 14 Sonoma or later**

Intel Macs are unsupported.

**[Download the latest Traits for Mac](https://github.com/fishphylogeny/traits-releases/releases/latest/download/Traits-macOS-arm64.zip)** · [Installation](INSTALL.md) · [All releases](https://github.com/fishphylogeny/traits-releases/releases)

> Download only **Traits-macOS-arm64.zip** to install Traits. GitHub labels its automatic ZIP and tar.gz archives “Source code.” They contain only release documentation, screenshots, and the app icon. The Traits application source code is private and is not distributed.

[Released 27 December 2026](https://github.com/fishphylogeny/traits-releases/releases/tag/v2026.1-build252) · Signed and notarized · 34.6 MB · [Verify the download](VERSIONS.md#traits-20261-build-252)

[Getting started](INSTALL.md#try-the-example-to-start) · [What’s new](CHANGELOG.md#traits-20261-build-252) · [Version history](VERSIONS.md) · [Cite Traits](#cite-traits)

> **Upcoming: Traits 2027.1 · Build 264 (unreleased candidate; signing and notarized qualification pending).** Traits 2026.1 (build 252), earlier Traits betas, and internal 2026.2 test builds 253 and 254 cannot open projects in the new resilient compact format (container 2.1.1). Newly created projects in build 264 save in 2.1.1 by default. Existing public legacy 1.0 projects retain their format on ordinary Save and Save As; the earlier compact 2.0 format was an internal preview and also remains supported. For an existing project, use File → Create Resilient Compact Copy (recommended, 2.1.1) and keep a verified complete original or backup. The retained File → Update Project as Copy command creates an older internal-preview 2.0 copy from a saved legacy project; it is not the recommended resilient upgrade. Later edits in the converted copy are not included in the retained original. The `.sysproject` extension alone does not identify the format, and renaming a file does not convert it. See [the 2027.1 release-candidate notes](CHANGELOG.md#traits-20271-build-264-release-candidate). The download above remains the released 2026.1 build until 2027.1 is published.

## Why did we create Traits?

Morphological data collection is increasingly important in a phylogenomic world, but the software to facilitate and store this information has lagged behind. We designed Traits to close the gap between sophisticated software for molecular data and software that accommodates both morphological and molecular analyses. Traits is opinionated software focused on coding, storing, and analyzing morphological and other categorical features alone or in concert with DNA sequence data. The program allows researchers to define characters and character states, score and image features, document who made each observation and its source (e.g., a specimen catalog number or previously published observation), conduct phylogenetic analyses, and reconstruct and interpret character evolution. Traits is designed for systematists, comparative anatomists, paleontologists, and evolutionary biologists.

## Inside the practice project

Select any screenshot for the full-size view.

<table>
  <tr>
    <td width="50%" align="center" valign="top"><strong>Matrix</strong><br>Read the selected score and state definition</td>
    <td width="50%" align="center" valign="top"><strong>Coding</strong><br>Score characters from a known specimen and compare taxa</td>
  </tr>
  <tr>
    <td width="50%" align="center"><a href="screenshots/matrix-score.png"><img src="screenshots/matrix-score.png" width="340" height="211" alt="Matrix with the basihyal score selected for Icelinus quadriseriatus"></a></td>
    <td width="50%" align="center"><a href="screenshots/coding.png"><img src="screenshots/coding.png" width="340" height="211" alt="Coding with Icelinus quadriseriatus, specimen SIO 63-731 assigned, and Leptocottus armatus as the comparison taxon"></a></td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top"><strong>Evidence</strong><br>Inspect the specimen record and image</td>
    <td width="50%" align="center" valign="top"><strong>Gallery</strong><br>Organize and document specimen photographs</td>
  </tr>
  <tr>
    <td width="50%" align="center"><a href="screenshots/evidence.png"><img src="screenshots/evidence.png" width="340" height="211" alt="Evidence for the same cell, including a photograph of the gill arches"></a></td>
    <td width="50%" align="center"><a href="screenshots/gallery.png"><img src="screenshots/gallery.png" width="340" height="211" alt="Gallery displaying a cleared-and-stained Icelinus specimen alongside its assignment and image metadata"></a></td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top"><strong>DNA</strong><br>Inspect aligned sequences alongside morphological data</td>
    <td width="50%" align="center" valign="top"><strong>Tree</strong><br>See where characters change</td>
  </tr>
  <tr>
    <td width="50%" align="center"><a href="screenshots/dna-coi.png"><img src="screenshots/dna-coi.png" width="340" height="211" alt="DNA workspace displaying the Icelinus demonstration COI alignment"></a></td>
    <td width="50%" align="center"><a href="screenshots/tree-optimization.png"><img src="screenshots/tree-optimization.png" width="340" height="211" alt="Cladogram with character changes numbered along its branches"></a></td>
  </tr>
</table>

## Cite Traits

If you find Traits useful in your research, please cite the version you used.

> Smith, W. L., and M. G. Girard. 2026. *Traits* (version 2026.1) [software]. Lawrence, Kansas, USA. <https://github.com/fishphylogeny/traits-releases>

See [Version history](VERSIONS.md) for archived builds.

## People and support

Directed by [W. Leo Smith](https://www.fishphylogeny.com) and [Matthew G. Girard](https://www.mgirard.fish/), with development assistance from OpenAI Codex and Anthropic Claude.

[Report a problem](INSTALL.md#report-a-problem) · [Installation and requirements](INSTALL.md)
