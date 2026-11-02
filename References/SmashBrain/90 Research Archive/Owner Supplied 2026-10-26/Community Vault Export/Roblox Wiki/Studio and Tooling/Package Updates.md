> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Package Updates

> [!success] Checked 2026-10-22
> [Packages](https://create.roblox.com/docs/projects/assets/packages).

`PackageLink.AutoUpdate` defaults to false. Turn it on in the Properties window. A script cannot create a PackageLink, and the property is not a normal script write. The link is always the first child. Deleting or moving it turns that copy back into an ordinary object.

Auto-update runs when the place is opened, and Studio keeps checking while the place stays open. It only follows the outermost package. A nested package does not auto-update on its own.

A copy you have edited does not auto-update. The page says `AutoUpdate` becomes disabled and is ignored. Publish that copy, or discard the edit, before you expect it to track the source again.

Update All writes the new version into the places you pick and saves them. It does not publish them. It skips modified copies and tells you how many it skipped. Close other Studio windows on those places first, or an unsaved window can save over the update.

Ownership of a package cannot be transferred later. Create it under the group if the group should own it. Put a single object in a Model before you convert it, so you can still add children later.

[[Studio Script Sync]] does not write the PackageLink to disk.

## Links
[[Packages and PackageLink]] · [[Studio Script Sync]] · [[Places vs Experiences (Universes)]] · [[Asset Manager]] · [[Studio and Tooling]]
