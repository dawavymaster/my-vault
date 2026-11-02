> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# First 60 Seconds Onboarding
The first minute decides whether a new player stays. Roblox players leave fast, so the game must show its fantasy and give a reward within seconds, with almost no reading.

- **0 to 10 s:** spawn facing the main action; one glowing arrow or path to the first interaction.
- **10 to 30 s:** first action gives an instant, juicy reward (number popup, sound, coins).
- **30 to 60 s:** first purchase or upgrade, and a visible bigger goal (egg, next zone, boss).
- **How to use:** use a Beam or arrow pointing at the next target; disappear once done. Skip menus, codes and settings popups for first-timers.
- **Gotchas:** long loading screens and walls of text kill retention. Do not open the shop on join for new players. Measure with funnel events (spawned, first click, first buy).

```lua
AnalyticsService:LogOnboardingFunnelStepEvent(plr, 2, "FirstClick")
```

## Links
[[Game Design]] · [[FTUE Checklist]] · [[Juice and Game Feel]] · [[Map Design and Spawn Placement]] · [[Kid-Friendly Design and Reading Level]] · [[Analytics Funnels]] · First Minute · [[Roblox Wiki]]
