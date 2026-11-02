> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Juice and Game Feel
Juice is the layer of feedback that makes actions feel good: popups, squash, shake, sparkles, sounds. The same mechanic feels twice as rewarding with good juice.

- **Toolbox:** number popups that float and fade, UI buttons that scale on press, coins that fly to the counter, small camera shake on big hits, particle bursts on rare drops, hit-stop (a tiny pause) on impacts.
- **How to use:** use TweenService with Back or Elastic easing for pops. Scale juice to importance: tiny for clicks, huge for legendary hatches. Do client-side visuals only; the server sends the event.
- **Gotchas:** too much shake causes motion sickness; add a setting to reduce effects. Creating and destroying many parts per click leaks performance; pool them. Keep flashes away from accessibility issues (avoid rapid strobing).

```lua
TweenService:Create(btn, TweenInfo.new(0.12, Enum.EasingStyle.Back),
  {Size = UDim2.fromScale(1.1, 1.1)}):Play()
```

## Links
[[Game Design]] · [[Sound Design for Feedback]] · [[First 60 Seconds Onboarding]] · [[Rarity Tiers Design]] · [[Boss Fight Design]] · TweenService · Juice · [[Roblox Wiki]]
