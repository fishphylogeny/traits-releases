# Install Traits for Mac

[Traits README](README.md) · [Getting Started](guide/Traits-Getting-Started.md) · [User Guide](guide/Traits-User-Guide.md) · [Help](guide/Traits-Help.md) · [Version history](VERSIONS.md)

**Traits 2026.1, build 252, is awaiting its first release.** These steps apply once the download is available.

## Check your Mac

Choose **Apple menu → About This Mac**. Traits requires an Apple silicon Mac running macOS 14 Sonoma or later. Intel Macs are unsupported. Large alignments and simultaneous searches can use considerable memory. On a Mac with 8 GB, begin with the example and run one search at a time.

## Install the app

1. Download [Traits-macOS-arm64.zip](https://github.com/fishphylogeny/traits-releases/releases/latest/download/Traits-macOS-arm64.zip) or choose a specific build in [Version history](VERSIONS.md). The automatically generated GitHub source archives contain this documentation.
2. Open the downloaded ZIP in Finder. Move **Traits.app** to **Applications** and open it there.
3. Choose **Traits → About Traits** to confirm the version and build. You can compare the ZIP’s SHA-256 checksum with the one on that build’s release page.

## Try the example

Choose **Help → Open Bundled Sample Project**. The practice copy includes eight taxa, ten characters, two DNA alignments, six images, and a tree. Choose **File → Save** and pick a folder to keep your own copy. Follow [Getting Started](guide/Traits-Getting-Started.md) to score a character or inspect the evidence.

To bring in your own data, choose **Open Tree…** or **Open Matrix…** in Welcome. A regular Save As preserves links to external images. To take those images with you, use **Export Portable Copy…** in Gallery while the originals are available.

## Optional analysis programs

You can edit matrices, open trees, and use built-in parsimony without an external program. If you use IQ-TREE or PAUP\*, install it separately and select the executable under **Traits → Settings… → Analysis**.

For the **bundled example**, use IQ-TREE 3.1.4 for COI. For its small morphological matrix, use IQ-TREE 2.4.0 with **Custom search**, one search, branch support off, and **Split by State Count**. IQ-TREE 3.1.4 can stop on those small partitions. Review the [sampling and model instructions](guide/Traits-User-Guide.md#practice-searches-with-the-bundled-example) before starting.

## Read the guide offline

In the app, choose **Help → Traits User Guide**, **Getting Started**, or **Traits Help**. **Help → Traits on GitHub** opens this repository in your browser.

For a separate copy, check the version and build in **Traits → About Traits**. Find that build in [Version history](https://github.com/fishphylogeny/traits-releases/blob/main/VERSIONS.md) and choose **Offline guide ZIP**. Unzip the documentation, keep the `guide` folder together, and open `guide/index.html` in your browser. The text, screenshots, and local references work offline. Links to external publications and GitHub need an internet connection.

[Report a problem](guide/Traits-Help.md#what-to-include) · [Back to the Traits README](README.md)
