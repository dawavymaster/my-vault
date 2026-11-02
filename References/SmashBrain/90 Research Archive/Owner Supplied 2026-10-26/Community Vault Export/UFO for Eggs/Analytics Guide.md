> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Guide (2026-10-22)
Where: Creator Hub > Creations > UFO for Eggs > Analytics (left menu). Data shows ~1 day after real players join (Studio logs nothing).
1. **Retention**: D1 and D7. Watch these first. Goal: D1 up after each update; if D1 doesn't move, drop the change.
2. **Engagement**: average session time + sessions per user. The "Session" funnel (Joined, Min2 ... Min60) shows when people leave.
3. **Funnels > Onboarding**: Joined > ... > FirstHatch > TutorialDone > FirstPenExpand > FirstRebirth. Fix the step with the biggest drop.
4. **Funnels** (others): Run (Board > Hatched), Zones, Runs, Shop, Rewards, Upgrade, Rebirth, Wheel. A big drop at one step = a bug or a wall.
5. **Economy**: Cash ("Coins") sources (Income, rewards, IAP) vs sinks (Upgrade, Rebirth). Sinks far below sources = prices too low.
6. **Progression** (path "Zones"): per zone Start (launch), Complete (egg home), Fail (caught). A zone with high Fail = too hard.
7. **Monetization**: Robux per paying user, product sales. Cash bought with Robux also shows in Economy as transaction "IAP".
8. **Custom events**: our 80 names (Launch, Hatch, Caught, WelcomeBack, LimitedClaim ...). Use the field breakdown (zone, rarity).
9. Code: UfoServer.luau analytics section (F.custom, F.econ, F.funnel, F.onb, F.progress). Names list: Analytics Plan.md.
10. **New players' first session (2026-10-24)**: Funnels > Session, filter field 1 = `New`. The step with the biggest drop (Joined > Min1 > Min2.5 > Min5 > Min10) is when new kids leave. Then Explore > custom event `FirstSession`, break down by field 1 (FirstLaunch / FirstEgg / FirstHatch / FirstSpeedBuy) and field 2 (time band): count per milestone / NewPlayer count = how many reach it; the band = how fast. A milestone most kids never reach, or reach only after the drop minute, is the wall. Wait a week of live data before changing anything.
