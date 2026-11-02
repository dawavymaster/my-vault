> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Jump

> [!warning] Checked 2026-10-22
> [Humanoid.UseJumpPower](https://create.roblox.com/docs/reference/engine/classes/Humanoid#UseJumpPower), [Humanoid.JumpPower](https://create.roblox.com/docs/reference/engine/classes/Humanoid#JumpPower), and [Humanoid.JumpHeight](https://create.roblox.com/docs/reference/engine/classes/Humanoid#JumpHeight). The `Jump` property describes both values as an upward force. `UseJumpPower` says `JumpHeight` is a height.

`UseJumpPower` chooses which value a jump uses. When the character spawns, this property is set from `StarterPlayer`. See StarterPlayer. The class page does not publish a separate default on the humanoid.

- **True:** `JumpPower` applies an upward force. The page does not name the unit. It says jumps are also influenced by `Workspace.Gravity`. See [[Workspace Gravity]].
- **False:** `JumpHeight` is the height the humanoid jumps, in studs.

The starting value of each number also comes from StarterPlayer. The class page does not state a range for `JumpPower` or `JumpHeight`.

Setting either number to 0 stops the jump. The page says to disable the `Jumping` state with `SetStateEnabled` instead. See [[Humanoid State Enable]].

`JumpHeight` appears in the Properties window only while `UseJumpPower` is false. `JumpPower` appears only while it is true. The page calls the hidden property not relevant.

All three properties are `ReadWrite`. Read and write security are `None`. They load and save.

The `Jump` property says a true value jumps with an upward force equal to `JumpPower`, or equal to the height of `JumpHeight`, depending on `UseJumpPower`. The `UseJumpPower` text says a false value uses `JumpHeight` so the humanoid reaches that height. Both stay.

## Links
[[Humanoid Basics]] · StarterPlayer · [[Humanoid State Enable]] · [[Workspace Gravity]] · [[Building and Physics]]
