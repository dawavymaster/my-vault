> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Design for Feedback
Sound tells players something happened before they read anything. Short, distinct sounds for clicks, purchases, level-ups and rare drops make actions feel real.

- **What it is:** UI clicks, coin pickups (often pitched up in combos), purchase "cha-ching", error buzz, rare-drop fanfare, ambient music per zone.
- **How to use:** route sounds through SoundGroups (Music, SFX, UI) so players can adjust volumes. Play UI sounds on the client with `SoundService:PlayLocalSound`. Randomize pitch slightly (0.95 to 1.05) so repeated sounds do not grate.
- **Gotchas:** use audio you own or from the Creator Store with proper permissions; since 2022 privacy changes, many old audio ids no longer play. Loud repeated sounds make players mute the game. Rare sounds must be rarer than common ones.

```lua
local s = coinSound:Clone(); s.PlaybackSpeed = 1 + combo*0.05
s.Parent = SoundService; s:Play(); Debris:AddItem(s, 2)
```

## Links
[[Game Design]] · [[Juice and Game Feel]] · [[Horror Genre]] · [[Rarity Tiers Design]] · [[First 60 Seconds Onboarding]] · [[Shooter Genre]] · [[Roblox Wiki]]
