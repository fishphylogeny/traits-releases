# Maintaining the Traits release archive

[Traits README](README.md) · [Version history](VERSIONS.md) · [What’s new](CHANGELOG.md)

Keep one entry per published build. Replace the pending status only after verifying the actual download.

1. **Match the documentation to the app.** Check the version and build in About. Compare every page, image, and reference in the offline reader with the bundled Help. Check the GitHub guide’s instructions, captions, links, and headings.
2. **Write the highlights once.** Add a new section at the top of [CHANGELOG.md](CHANGELOG.md) with the version, build, release date, and changes that matter to users. For the first release, complete the existing pending section. Copy that section to the GitHub release notes, using permanent links for that build. Leave previous sections in place.
3. **Give the build a permanent address.** Use a unique tag such as `v2026.1-build252` for the commit with the matching guide. Keep the exact verified, notarized ZIP as `Traits-macOS-arm64.zip` on that release. Record the byte count, SHA-256, system requirements, release date, and citation. Never move a published tag or replace a published asset. A corrected binary gets a new build and tag.
4. **Update [version history](VERSIONS.md).** Keep the newest build first. Pair `releases/tag/<tag>` with `releases/download/<tag>/Traits-macOS-arm64.zip`, `blob/<tag>/guide/Traits-User-Guide.md`, and the corresponding notes. Link the citation for that version and include its permanent release URL for reproducibility. Link **Offline guide ZIP** to `archive/<full documentation commit ID>.zip` for that build. Check that `guide/index.html` opens from the extracted copy. Retain earlier entries and check their links.
5. **Check the landing page.** Update the version, requirements, guide, citation, and “What’s new” link. Use [GitHub’s latest-release link](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases) with the same asset name for every stable release. Confirm it delivers the expected ZIP and checksum. Remove the pending notices on the README and installation page only when the first download works.

[Back to the Traits README](README.md)
