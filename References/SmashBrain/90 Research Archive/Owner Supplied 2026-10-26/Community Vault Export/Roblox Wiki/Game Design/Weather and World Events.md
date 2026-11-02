> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Weather and World Events
Weather and world events are timed, server-wide happenings (rain, blood moon, meteor shower, admin abuse hours) that change rules or boost rewards for a short window. They create "you had to be there" moments.

- **What it is:** a scheduler that starts an event every N minutes or at fixed UTC times; the event changes lighting, spawns effects and applies a modifier (e.g. rain gives Wet mutation chance).
- **How to use:** run the schedule on the server and replicate the current event with an attribute (`workspace:SetAttribute("Weather","Rain")`). Clients read it for visuals. For cross-server synced events, derive the event from `os.time()` so every server agrees without messaging.
- **Gotchas:** announce events a minute ahead so players gather. Rare events should still happen often enough that regular players see them. Heavy particles lag phones.

```lua
local slot = math.floor(os.time() / 900) -- 15 min slots
local event = Events[(slot % #Events) + 1]
```

## Links
[[Game Design]] · [[Mutations and Modifiers]] · [[Gardening and Farming Genre]] · [[Live-Ops Content Cadence]] · [[Boss Fight Design]] · [[Live Events and Updates]] · MessagingService · [[Roblox Wiki]]
