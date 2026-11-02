> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Toolbox and Creator Store

The Toolbox is the in-Studio browser for the Creator Store, Roblox's marketplace of free (and some paid) models, meshes, images, audio, fonts, videos and plugins.

- **Open**: View tab > Toolbox. Tabs: Creator Store, Inventory (your own assets), Recent, and Creations.
- **Insert**: click or drag an item into the viewport; it lands in Workspace.
- **Paid assets**: the Creator Store supports selling models and plugins for USD (sellers need ID verification). Plugins $4.99-$249.99, models $2.99-$49.99. Seller keeps 100% of net proceeds (minus tax and payment fees). Seller must be 18+ (or 13-17 with a parent), have 2-Step Verification and Stripe. 30-day escrow, paid on the 1st. (checked 2026-10, source: https://create.roblox.com/docs/production/sell-on-creator-store)
- **Endorsed / verified creators**: filters help find safer assets.
- **Gotchas (important)**:
  - Free models can hide backdoor scripts that `require()` a remote module and give exploiters admin. Search inserted models for Scripts before keeping them.
  - Check for `require(` with a number, `getfenv`, `loadstring`, and obfuscated strings.
  - Audio privacy: many audio assets only play in experiences with permission.
- **Good practice**: insert into an empty test place first, inspect, then copy what you need. Prefer meshes and images over scripted kits.
- **Your own uploads** show up under Inventory and in the [[Asset Manager]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Asset Manager]] | [[Studio Plugins]] | [[Plugin Security and Permissions]] | [[Packages and PackageLink]] | [[Exploits and Cheaters]]
