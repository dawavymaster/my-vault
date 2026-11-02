> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Simulation Attributes

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

Attributes are how custom data participates in [[Server Authority Model]] rollback. On a predicted instance, an attribute mismatch between server and client triggers a full resimulation.

- Store simulation state here: health, ammo, a custom rule flag. Not huge inventories.
- Write them only from inside [[BindToSimulation]]. Writes elsewhere are not tracked for resimulation.
- An attribute replicates in this system only if all of these hold:
  - it is among the first 64 attributes on that instance
  - the name is at most 50 characters
  - a string value is at most 50 characters
- Those limits are tighter than ordinary [[Instance Attributes]]. Do not point a predicted instance at a long JSON blob.
- Ordinary attributes outside this mode are unchanged. See [[Instance Attributes]].

## Links
[[Server Authority Model]] · [[BindToSimulation]] · [[Instance Attributes]] · [[Current Engine]]
