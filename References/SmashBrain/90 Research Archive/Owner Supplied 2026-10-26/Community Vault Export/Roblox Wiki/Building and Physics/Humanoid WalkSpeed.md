> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid WalkSpeed

> [!success] Checked 2026-10-22
> [Humanoid.WalkSpeed](https://create.roblox.com/docs/reference/engine/classes/Humanoid#WalkSpeed).

`WalkSpeed` is how quickly the humanoid can walk, in studs per second. The class page says it defaults to `StarterPlayer.CharacterWalkSpeed`, and it writes that value as `16`. See StarterPlayer.

The page publishes no maximum and no clamp. Setting it to `0` stops movement through the default controls. That is not a security check. The page calls the property client-replicated, so a local change can alter it.

On a mobile device or a gamepad, a partial thumbstick walks slower than `WalkSpeed`. The default animation script scales movement animations against 16 studs per second. The current walking speed comes from the `Running` event.

The same class page says climbing is 70% of `WalkSpeed`, and swimming is 87.5%. Jump power and jump height stay on [[Humanoid Jump]].

The property is `ReadWrite`. Read and write security are both `None`. It loads and it saves.

No two sentences on this property disagree.

## Links
[[Humanoid Basics]] · [[Humanoid Jump]] · StarterPlayer · [[Building and Physics]]
