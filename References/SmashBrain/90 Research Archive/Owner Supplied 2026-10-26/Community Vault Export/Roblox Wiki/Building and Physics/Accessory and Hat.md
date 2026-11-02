> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Accessory and Hat

> [!success] Checked 2026-10-22
> [Accessory](https://create.roblox.com/docs/reference/engine/classes/Accessory) and [Hat](https://create.roblox.com/docs/reference/engine/classes/Hat).

`Accessory` is the successor to `Hat`. It works on R6 and R15. A matching attachment name on the handle and a limb connects them and ignores the old Accoutrement offsets. That weld is a child of the handle. A hat's weld was a child of the head.

With no matching attachment, an accessory behaves like a hat. `AccessoryType` stays `Unknown` unless the accessory is equipped by spawning or by `ApplyDescriptionAsync`.

`Hat` is deprecated. It has no members of its own. The page says attachment positioning works on any limb, not only the head. Use `Accessory` for new work.

## Links
[[HumanoidDescription]] · [[Apply Humanoid Description]] · [[R6 and R15 Rigs]] · [[WrapLayer]] · [[Building and Physics]]
