> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StarterPlayer

StarterPlayer sets the defaults copied onto each Player, and it holds the character and camera templates.

> [!success] Checked 2026-10-22
> [StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer).

- StarterPlayerScripts are copied into `PlayerScripts` once, when that player joins. The server cannot access `PlayerScripts`.
- StarterCharacterScripts are parented to the character on each spawn and do not persist across a respawn.
- A Model named `StarterCharacter` replaces the avatar. Appearance-loaded accessories are not inserted for that model. See [[Character Spawn Order]]. A Humanoid named `StarterHumanoid` is the default humanoid.
- `CharacterWalkSpeed` defaults to 16. `CharacterJumpPower` defaults to 50, clamped 0 to 1000. `CharacterJumpHeight` defaults to 7.2 studs. `CharacterUseJumpPower` defaults to true, which is the property Studio shows. See [[Humanoid Jump]]. `CharacterMaxSlopeAngle` defaults to 89 degrees.
- These values apply to characters spawned later. Change the live `Humanoid` for players already in the server.
- `LoadCharacterAppearance` false spawns the player with no clothes, body colors, or packages. `UserEmotesEnabled` false skips loading that user's emotes. The emote UI can still run if you play emotes yourself.

```lua
-- StarterPlayerScripts/ClientMain.client.lua
local player = game:GetService("Players").LocalPlayer
```

## Links
[[Engine Services]] - [[Character Spawn Order]] - [[Humanoid Jump]] - [[StarterGui and StarterPack]] - [[Players Service]] - ServerScriptService - [[User Input Service]] - [[Client-Server Model]] - [[Roblox Wiki]]
