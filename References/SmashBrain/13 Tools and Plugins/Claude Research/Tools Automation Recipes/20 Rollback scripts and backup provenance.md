---
title: "Rollback scripts and backup provenance"
tags: [tools, studio, installer, rollback, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Rollback scripts and backup provenance

## Purpose
Every installer needs an undo the owner can run without Claude: one paste into the command bar that restores the exact pre-change scripts and removes what the install created, in a safe order. This note records how `rollback_327s.luau` does it and turns that into rules.

## Mechanism (from `Blender/Skins327/game/rollback_327s.luau`, first 50 lines read)
- **Provenance attributes, not names alone.**
  - Each backup in `ServerStorage.UltimateBackups` carries `S327SourcePath`, the dot path of the script it came from.
  - Each created instance carries `S327Created`.
  - The rollback restores a backup only when the attribute exists **and** the name ends in the install's suffix (`_pre327s`) **and** it is a LuaSourceContainer.
- **Restore before delete.** Scripts are restored first, so nothing is left requiring a module that is about to be destroyed.
- **Missing targets are warned about, never invented.** If the original path no longer resolves, the backup stays in place and a warning prints.
- **Backups are kept after rollback**, so running it again does nothing harmful.
- **Cross-install order is written into the header.** If 326s ran after 327s, roll back 326s first, because restoring the pre-327s script would drop the later 326s lines.
- **Player data effects are stated.** Saved profiles that equipped a removed skin fall back to Default on their next load, while owned ids are kept.
- **It never saves or publishes.**

## Rules for new rollbacks
1. One rollback per installer, sharing the same tag and attribute names.
2. Use path attributes for provenance. Names can collide, because two installers can back up the same script.
3. Restore, then delete, then report counts: restored, missing, removed.
4. State the ordering relative to other installers that touch the same scripts.
5. State the player-data consequences (DataStore schema, equipped items, currencies). If a rollback would lose player data, it needs an owner decision. Don't hide it.
6. Make it repeatable.
7. Test it in the same session as the install: install in a test copy, roll back, then diff the scripts against the snapshot (they should match byte for byte).

## Skeleton
```lua
-- rollback_<tag>.luau: COMMAND BAR, Edit mode. Restores <Name>_pre<tag> backups, deletes <TAG>Created items.
local SS = game:GetService("ServerStorage")
local SUFFIX, PATH_ATTR, CREATED_ATTR = "_pre<tag>", "<TAG>SourcePath", "<TAG>Created"
-- resolve(path) as in the installer
-- 1 restore: for each backup with PATH_ATTR and SUFFIX -> target.Source = backup.Source (warn if target missing)
-- 2 delete: for services that installs touch, destroy children with CREATED_ATTR
-- 3 print counts and the owner reminder (Ctrl+S / Publish not done)
```

## Applying it to SMASH
- The installers already in the vault (`install_326s`, `install_327s`, `install_ui327`, `apply_patchset`) each have their own suffix. Keep that convention: it is what lets several rollbacks coexist.
- The `apply_patchset` backups use `GPSourcePath` and `_preGP`. Any new gameplay patch set must pick a new tag, not reuse GP.
- **Note in `99 Vault Administration/History/Open issues.md`** which installers are applied and in what order, so a future rollback can follow the order rule.

## Failure checklist
- A rollback that matches backups by name only and restores the wrong script.
- Deleting created modules before restoring the scripts that require them.
- Running rollbacks in the wrong order across installers.
- Assuming undo history will do. It doesn't survive closing Studio.
- Not mentioning player-data consequences.

## Sources
- Local file: `Blender/Skins327/game/rollback_327s.luau` (first 50 lines, read 2026-10-25).
- `apply_patchset.luau`: backup attributes and never overwriting a backup.

## Evidence limits
The rest of the rollback (the delete loop and the final report) was only partly read. The rules come from the read portion and the installer.

## Next exercise
For the next installer, write the rollback first. Then run install, rollback and a snapshot diff in a test copy, and record "byte-identical: yes/no".

Related: [Track P index](INDEX.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) · [05 ChangeHistory](05%20Undoable%20edits%20with%20ChangeHistoryService%20recordings.md) · [Backups and naming](../../../14%20Studio%20Production/Workflows/Backups%20and%20naming.md)
