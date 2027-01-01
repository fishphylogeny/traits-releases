# Install Traits for Mac

[Traits README](README.md) · [Version history](VERSIONS.md)

**[Traits 2026.1, build 252](https://github.com/fishphylogeny/traits-releases/releases/tag/v2026.1-build252)** requires an Apple silicon Mac running macOS 14 Sonoma or later.

## Install the app

1. Download [Traits-macOS-arm64.zip](https://github.com/fishphylogeny/traits-releases/releases/latest/download/Traits-macOS-arm64.zip) or choose a specific build in [Version history](VERSIONS.md). The automatically generated GitHub source archives do not contain the application.
2. Open the downloaded ZIP in Finder. Move **Traits.app** to **Applications** and open it there.
3. Choose **Traits → About Traits** to confirm the version and build. You can compare the ZIP’s SHA-256 checksum with the one on that build’s release page.

## Project format compatibility

The upcoming Traits 2027.1 (build 263) is not yet available for download; the locally qualified unsigned candidate has further matrix, checkpoint and ordinary-save improvements, with signing, notarization and exact signed-build qualification still pending. **Project compatibility:** Traits 2026.1 (build 252), earlier Traits betas, and internal 2026.2 test builds 253 and 254 cannot open projects in the new resilient compact format (container 2.1.1). Newly created projects in build 263 save in 2.1.1 by default. Existing public legacy 1.0 projects retain their format on ordinary Save and Save As; the earlier compact 2.0 format was an internal preview and also remains supported. To convert an existing project, choose File → Create Resilient Compact Copy and keep a verified complete original or backup. Later edits in the converted copy are not included in the retained original. The `.sysproject` extension alone does not identify the format, and renaming a file does not convert it.

## Try the example to start

Choose **Help → Open Bundled Sample Project**. The practice copy includes eight taxa, ten characters, two DNA alignments, six images, and a tree. Choose **File → Save** and pick a folder to keep your own copy. Choose **Help → Getting Started** to score a character or inspect the evidence.

To bring in your own data, choose **Open Tree…** or **Open Matrix…** in Welcome.

## Read the guide

In the app, choose **Help → Traits User Guide**, **Getting Started**, or **Traits Help**. **Help → Traits on GitHub** opens this repository in your browser.

The complete illustrated documentation ships with each app version and is readable offline. There is no separate manual to download or update.

## If you have problems running the software, make sure your Mac is compatible

Choose **Apple menu → About This Mac**. Traits requires an Apple silicon Mac running macOS 14 Sonoma or later. Intel Macs are unsupported. Large alignments and simultaneous searches can use considerable memory. On a Mac with 8 GB, begin with the example and run one search at a time.

## Report a problem

Check the troubleshooting section in **Help → Traits Help**. If the problem persists, [contact the developers or open a GitHub issue](https://github.com/fishphylogeny/traits-releases/issues). Include your Traits version and build from About, macOS version, Mac model, steps to reproduce the problem, and any relevant error message. Do not attach unpublished research data unless you intend to share it.

[Back to the Traits README](README.md)
