---
title: Backups and naming
tags: [workflow, backups]
date: 2026-10-10
---
# Backups and naming

- Before editing any script or replacing any model, clone it into `ServerStorage.UltimateBackups` as `<Name>_preNNN`, where NNN is the current [version number](Version%20numbering.md). Examples: `Cues135J_pre182`, `ProjectileProps166_pre167`, `CrossroadsCity_pre186`.
- A reviewed final state may be kept as `<Name>_postNNN` (e.g. `Cues135X_post167`).
- To revert: delete or disable the live copy and put the `_pre` copy back with its original name.
- Never save or publish for the owner. Remind him: Ctrl+S, then File > Publish to Roblox.
- Keep `UltimateBackups` and `UniverseMaps`. Old scattered backup folders were moved to `ServerStorage.ZZ_OldBackups_DeleteMe` (104 folders) for the owner to delete; that dropped Studio from ~20 GB to ~5 GB.
- Script limits: at most 200 locals per function, about 195k characters per script (large data goes in child `Part1..PartN` modules).

Related: [Version numbering](Version%20numbering.md), [Rules for Claude](../../99%20Vault%20Administration/Rules/INDEX.md), [Workflows](INDEX.md)
