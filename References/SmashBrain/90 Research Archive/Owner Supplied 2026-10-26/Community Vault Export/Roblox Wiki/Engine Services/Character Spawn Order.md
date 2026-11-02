> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Character Spawn Order

> [!success] Checked 2026-10-22
> [Player](https://create.roblox.com/docs/reference/engine/classes/Player).

`CharacterAdded` fires when the character spawns or respawns. It fires soon after `Character` becomes non-nil, or after `LoadCharacterAsync()`, and that is before the character is parented to `Workspace`.

On the server, the `Humanoid` and the default body parts already exist when it fires. Hats, shirts, and pants can arrive a few seconds later. The parts also take time to replicate to clients. Connect `ChildAdded` on that character, or wait for `CharacterAppearanceLoaded`, before you treat the avatar as fully dressed.

`CharacterAppearanceLoaded` fires when those appearance objects have been inserted. It fires only on the server. A custom model named `StarterCharacter` inside `StarterPlayer` does not use that event for its accessories. Handle those on `CharacterAdded`. See [[R6 and R15 Rigs]].

`CharacterRemoving` fires right before the character is removed, usually after death. Spawn and removal can both happen many times in one session.

## Links
[[Players Service]] · StarterPlayer · [[R6 and R15 Rigs]] · [[Classic Clothing]] · [[Accessory and Hat]] · [[Engine Services]]
