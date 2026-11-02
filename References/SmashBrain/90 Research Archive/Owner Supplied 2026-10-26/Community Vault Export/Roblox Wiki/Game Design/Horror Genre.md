> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Horror Genre
Roblox horror games build tension through darkness, sound and a chasing threat, usually played in small groups. Doors-style room runners and chapter-based story horror are the common shapes.

- **What it is:** explore -> find keys/items -> avoid or hide from a monster -> reach the exit. Co-op makes it social and streamable.
- **How to use:** lean on audio and lighting more than gore. Use 3D sounds (Sound inside a Part) so players can locate the monster. Give clear "safe" moments between scares.
- **Gotchas:** check content maturity: intense fear or blood can require a higher maturity label. Pitch-black rooms are unreadable on cheap phones, so keep minimum ambient light. Jump scares lose power if repeated on a timer.
- **Retention:** procedurally shuffled rooms, rare entities, badges for surviving, and revive developer products.

```lua
-- heartbeat volume rises as the monster gets closer
heart.Volume = math.clamp(1 - dist/60, 0, 1)
```

## Links
[[Game Design]] · [[Sound Design for Feedback]] · [[Story Games Genre]] · [[Survival Genre]] · [[Content Maturity Labels]] · [[Lighting Technologies]] · [[Roblox Wiki]]
