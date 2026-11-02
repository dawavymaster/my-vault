> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Story Games Genre
Story games are short, scripted adventures (often 15 to 30 minutes) where a group of players moves through scenes with dialogue, choices and an ending, frequently with a "bad" and "good" ending.

- **What it is:** linear chapters, NPC dialogue, simple puzzles, chase scenes, and a final boss or escape. Popular with younger players in groups.
- **How to use:** run the story from one server script as a state machine (Intro -> Chapter1 -> ...). Teleport everyone to each scene together. Use subtitles for all voice and big readable dialogue boxes.
- **Gotchas:** replay value is low, so add multiple endings, badges, secret items and harder modes. Keep reading short; many players skip text. Use reserved/private servers via TeleportService for party play.
- **Monetization fit:** revives, cosmetic roles, extra endings or chapters.

```lua
local states = {"Intro","Forest","Chase","Boss","Ending"}
```

## Links
[[Game Design]] · [[Horror Genre]] · [[Boss Fight Design]] · [[Kid-Friendly Design and Reading Level]] · [[Party and Minigame Genre]] · [[First 60 Seconds Onboarding]] · [[Roblox Wiki]]
