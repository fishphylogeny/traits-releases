# Maintaining the Traits release archive

[Traits README](README.md) · [Version history](VERSIONS.md) · [What’s new](CHANGELOG.md)

Keep one entry per published build. The in-app Help is the authoritative documentation; do not duplicate the manuals in this repository.

1. **Verify the build.** Check the version and build in About, confirm the bundled Help matches, and test the exact notarized ZIP.
2. **Write the highlights once.** Add a new section at the top of [CHANGELOG.md](CHANGELOG.md) with the version, build, date, and user-facing changes. Copy it into the GitHub release notes. Keep previous sections.
3. **Give each build a permanent address.** Use a unique tag such as `v2026.1-build252`. Keep the exact verified, notarized ZIP as `Traits-macOS-arm64.zip` on that release. Record its byte count, SHA-256, requirements, release date, and citation. Do not move a published tag or replace a published asset; a corrected binary gets a new build and tag.
4. **Update [version history](VERSIONS.md).** Keep the newest build first, with its permanent release URL, download, checksum, version, and notes. Retain earlier versions.
5. **Check the landing page.** Update the version, requirements, citation, and “What’s new” link. Use the same asset filename for every stable release so the permanent latest-download link works. Refresh the promotional screenshots only when they no longer represent the app. Remove the pending notices only when the first download works.

[Back to the Traits README](README.md)
