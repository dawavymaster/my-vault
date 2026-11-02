> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid DisplayName

> [!warning] Checked 2026-10-22
> [Humanoid.DisplayName](https://create.roblox.com/docs/reference/engine/classes/Humanoid#DisplayName) and [Player.DisplayName](https://create.roblox.com/docs/reference/engine/classes/Player#DisplayName). Neither page publishes a character limit.

The name tag reads `Humanoid.DisplayName`. A new humanoid starts as an empty string, and that property saves. An empty string does not draw a blank tag. The tag then uses the parent instance's `Name`.

A player character is different. When the engine creates the character, including through `LoadCharacterAsync`, it copies `Player.DisplayName` onto that humanoid. `Player.DisplayName` is the authenticated user's display name. It is not unique, it can contain Unicode, and it does not save. Two players in one server can share it. Use `UserId` when the name has to identify one account. The Player page does not publish a default for this property.

A `StarterHumanoid` under `StarterPlayer`, or a humanoid inside a `StarterCharacter` model, keeps the display name you set. The Humanoid page says the engine replaces that humanoid's `DisplayName` with the player's only when `StarterHumanoid.DisplayName` is an empty string.

> [!warning] The pages do not agree
> The Player page says every engine character, including one from `LoadCharacterAsync`, assigns `Humanoid.DisplayName` from `Player.DisplayName`. It does not mention `StarterHumanoid`. The Humanoid page adds the empty-string exception, and that exception names `StarterHumanoid` only. The same paragraph says a humanoid inside `StarterCharacter` is respected, and it does not repeat the empty-string test for that humanoid.

Distance, occlusion, and whose distances count stay on [[Humanoid Name Display]].

## Links
[[Humanoid Name Display]] · [[Humanoid Basics]] · StarterPlayer · [[Players Service]] · [[Building and Physics]]
