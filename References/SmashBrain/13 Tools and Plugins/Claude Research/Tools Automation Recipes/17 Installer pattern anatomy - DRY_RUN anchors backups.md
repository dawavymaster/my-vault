---
title: "Installer pattern anatomy - DRY_RUN anchors backups"
tags: [tools, studio, installer, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Installer pattern anatomy: DRY_RUN, anchors and backups

## Purpose
Record the installer pattern this project already uses for multi-script changes (`install_326s`, `install_327s`, `install_ui327`, `apply_patchset`) as a reusable template, with the reasons behind each part. It is the safest way Claude has to change the live game, because the owner runs it and can read the report first.

## Anatomy (from `Blender/_audit/gameplay/apply_patchset.luau`, read in full)
1. **The header contract.** It is pasted into the Studio command bar in Edit mode. It never saves or publishes. It runs twice: the first time with `DRY_RUN = true`, which only reports, and the second time with `DRY_RUN = false`, which applies.
2. **Switches.**
   - `DRY_RUN`.
   - `REQUIRE_ALL`: one failure blocks the whole set, used when patches depend on each other (the SpiderCombat stamps and KnockdownGuard206 rules).
   - Feature flags that are owner decisions, for example `RELEASE_PUBLIC = false` in 327s, which keeps new skins out of the public shop.
3. **Data in, not code in.** Patches are fetched as JSON (`patchset.json` from the local server on :8194) or embedded in a generated long-string block. Each entry has `script`, `old`, `new`, an expected `count`, and a `note`. Creates have `{path, class, source}`.
4. **Phase 1: verify everything and change nothing.**
   - Resolve every script path.
   - Count each `old` with a plain find, and require it to equal `count`.
   - Apply in memory.
   - `loadstring` the result to prove it compiles.
   - For creates, require a parent, a source that compiles, and no conflicting instance.
5. **The report.** Print PASS or FAIL per script with per-entry lines, plus a CR-line-ending hint when counts fail.
6. **Gate.** In a dry run, stop after the report. When applying, abort if anything failed and `REQUIRE_ALL` is on: "Nothing was changed".
7. **Phase 2: back up once, then write.**
   - Clone each target into `ServerStorage.UltimateBackups/<Name>_preGP`, with a `GPSourcePath` attribute.
   - Disable the clone so it can't run.
   - **Never overwrite an existing backup**, so the very first pre-change state survives repeated runs.
8. **Write and read back.** Assign `Source`, then compare it with the planned text. Print "WRITE DID NOT STICK" if it differs.
9. **Close-out message.** "Not saved: the owner saves (Ctrl+S) and publishes. Test in Play before publishing."
10. **Undo path.** A matching `rollback_*.luau` restores from the backups (see [20](20%20Rollback%20scripts%20and%20backup%20provenance.md)).

## Template skeleton
```lua
-- install_<tag>.luau: paste in the COMMAND BAR, Edit mode. Never saves/publishes.
local DRY_RUN, REQUIRE_ALL = true, true
local TAG = "pre<tag>"
local PATCHES = { -- generated; do not hand-edit
    -- { id = "p1", script = "ServerScriptService.Combat207", old = "...", new = "...", count = 1, note = "..." },
}
-- 1 resolve  2 count+splice in memory  3 loadstring  4 report
-- if DRY_RUN then return end ; if fail and REQUIRE_ALL then warn("ABORTED") return end
-- 5 backup once (attribute = source path, Enabled=false)  6 write  7 read back  8 print owner reminder
```

## Applying it to SMASH
- **Use an installer whenever:**
  - more than one script changes;
  - the owner should review before anything applies;
  - the change must survive a concurrent session (the read-back catches clobbering).
- **Pair it with ChangeHistory** ([05](05%20Undoable%20edits%20with%20ChangeHistoryService%20recordings.md)) so Ctrl+Z also works in the same session.
- **Record the installer's tag** in `99 Vault Administration/History/Timeline.md` and in the hero note, per vault rule.

## Failure checklist
- Hand-editing the generated block. Regenerate it with the Python builder ([18](18%20Generating%20installers%20from%20Python%20build%20scripts.md)).
- Expected counts copied from an old snapshot. Re-export the snapshot before generating.
- Backups overwritten on a second run.
- No compile check.
- Owner decisions buried in code instead of flags at the top.
- Saving or publishing from the script.

## Sources
- Local files read 2026-10-25:
  - `Blender/_audit/gameplay/apply_patchset.luau` (192 lines, read in full);
  - `Blender/Skins327/game/install_327s.luau` (first 120 lines: the header contract, flags, IMAGES, HAIR, FACE, YAW).
- [Backups and naming](../../../14%20Studio%20Production/Workflows/Backups%20and%20naming.md).

## Evidence limits
This pattern is proven in this project's history. The skeleton above is a summary, not a runnable file. Copy the real applier when building a new installer.

## Next exercise
Take the next small multi-script change. Generate the installer from JSON, have the owner run the dry run, and file the report in the receipt before applying.

Related: [Track P index](INDEX.md) · [18 builder](18%20Generating%20installers%20from%20Python%20build%20scripts.md) · [19 anchors](19%20Anchor%20design%20for%20source%20patches.md) · [20 rollback](20%20Rollback%20scripts%20and%20backup%20provenance.md)
