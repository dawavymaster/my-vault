> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Packages and PackageLink

Packages are reusable models published as assets; every copy stays linked to the source, so one edit can update every place and copy that uses it.

- **Create**: right-click a Model/Folder > Convert to Package. A `PackageLink` child is added; it shows the package ID and version.
- **Edit**: change any copy, then right-click > Publish Changes to Package. Other copies show "update available".
- **AutoUpdate** is off by default and is turned on in the Properties window, not from a script. A modified copy stops auto-updating. Mass Update All saves the places and does not publish them. See [[Package Updates]].
- **Gotchas**:
  - Do not delete or move the `PackageLink`. That copy stops being a package.
  - Ownership cannot be moved later. Create group packages under the group.
  - Packages do not update running servers. Publish the place after the package update.
  - For code, [[Rojo]] and [[Wally Package Manager]] are easier to review. Script Sync does not write the PackageLink. See [[Studio Script Sync]].

## Links
[[Studio and Tooling]] | [[Package Updates]] | [[Roblox Wiki]] | [[Asset Manager]] | [[Places vs Experiences (Universes)]] | [[Version History]] | [[Wally Package Manager]] | [[ModuleScripts]]
