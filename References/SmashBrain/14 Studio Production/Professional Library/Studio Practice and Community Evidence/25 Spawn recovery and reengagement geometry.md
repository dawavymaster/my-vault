---
title: Spawn recovery and reengagement geometry
date: 2026-10-24
tags: [smash, professional-library, maps, player-experience, fairness]
type: applied-study
implementation: false
---

# Spawn recovery and reengagement geometry

Evidence context: [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Returning to play after a defeat is a spatial problem as well as a timing problem. A spawn can be technically safe at the instant of appearance yet expose the player before they understand the scene. Conversely, excessive isolation can make reengagement tedious. Design the route from return to meaningful choice, using current game rules rather than inventing new protection or matchmaking systems.

Map the first decisions after spawning: orient, identify nearby threats, choose a route, and enter or avoid an encounter. Record what is visible from the starting camera and what requires movement. A player should not need prior map knowledge to understand every immediate danger. The environment can provide landmarks, sightlines, and route contrast without overwhelming the screen with instructional UI.

For a hypothetical arena with a central fight, compare a spawn facing directly into the conflict with one offering a protected orientation area and two exits. The latter is not automatically better; it may permit abuse or create a long travel delay. Test the actual tradeoff. Ask whether opponents can predict and control every exit, whether newly returned players can make a meaningful choice, and whether the route preserves ordinary encounter pacing.

Consider different mobility capabilities explicitly. A route that works for a flier may trap a grounded hero or make one exit irrelevant. Preserve approved locomotion and unchanged fliers while testing access. Do not quietly solve a map problem by granting every character new movement. If a spawn rule depends on current threat locations, identify what information the implementation would need and what remains unverified.

Use repeated scenarios rather than only empty-map walkthroughs. Test an occupied central area, an opponent near an exit, a crowded return moment, and a player unfamiliar with the map. Record orientation errors and route choices without assuming every hesitation is bad. A short pause may indicate useful assessment, while a long confused turn may indicate missing landmarks. Interpretation needs context and, where possible, participant explanation.

Pass when the return path supports orientation and meaningful reengagement without creating a dominant exploit. Fail when all exits feed the same unavoidable threat, when decorative cover appears protective but is not, or when the spawn camera faces an uninformative wall. The result should name the intended experience and the remaining risks rather than claim universal fairness from one successful escape.

**Prompt:** Trace the player's first decisions after return. Compare visibility, exits, threat access, and travel cost under occupied scenarios. Preserve current movement rules. Separate observed confusion from interpretation and identify one minimal geometry change worth testing.

Related:
- [[23 Arena routes as contests for useful positions]]
- [[26 Destructibility and surface promises]]
- [[32 Recruitment blind spots in player research]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
