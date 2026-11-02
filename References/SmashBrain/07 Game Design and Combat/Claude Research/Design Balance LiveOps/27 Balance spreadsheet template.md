---
title: "Balance spreadsheet template"
tags: [research, design, balance, template, spreadsheet]
date: 2026-10-25
status: template-implementation-false
---
# Balance spreadsheet template

**Purpose.** One workbook the owner or Claude can fill to review SMASH hero balance with numbers, intent and decisions side by side. Paste the header rows into Google Sheets or Excel; formulas use standard functions that work in both.

## How the workbook is organised
Five tabs, each a flat table (one row per thing, no merged cells):
1. **Heroes**: identity and ownership.
2. **Moves**: the frame and risk ledger per move.
3. **Results**: per hero, per skill band, per data window.
4. **Flags**: computed warnings.
5. **Decisions**: every change with its evidence.

## Tab 1: Heroes
Header row (CSV):
```
HeroId,DisplayName,Family,Rarity,Released,FreeCommon,MovementTier,WeightClass,Flier,ColourMix,Notes
```
- Family: one of Brawler, Blaster, Grappler, Speedster, Flier, Summoner, Charger ([08](08%20Character%20archetypes%20for%20a%2060-hero%20roster.md)).
- ColourMix: count of blue/red/green cards, e.g. `B2 R1 G1`.

## Tab 2: Moves (frame and risk ledger)
```
HeroId,Slot,Type,StartupS,ActiveS,RecoveryS,Cooldown,Damage,StunS,Knockback,OnHitAdvS,OnBlockAdvS,WhiffRecoveryS,Range,LocksUserS,ThirdPartyExposure,Tell,Counter1,CounterToCounter,IntentSentence
```
- Slot: M1a, M1b, M1c, M1d, X, C, V, Q, G.
- Type: blue / red / green / dash / ult.
- OnHitAdvS and OnBlockAdvS: seconds of advantage, positive = attacker acts first ([02](02%20Frame%20advantage%20as%20a%20design%20lever.md)).
- Counter1 / CounterToCounter: the Yomi layers ([04](04%20Yomi%20layers%20and%20counters%20for%20every%20threat.md)).
- IntentSentence: when this is the right move ([01](01%20Balance%20means%20viable%20options%20and%20fair%20starting%20picks.md)). Blank = defect.

Checks as formulas (row 2 example, adapt columns):
- Damage per second of commitment: `=H2/(D2+E2+F2)`.
- Owner caps: `=IF(AND(I2>0.35, A2<>"SpiderMan_X"), "OVER CAP", "")` for grab/pull rows; G is the only slot allowed knockdown.
- Safe-on-block flag: `=IF(L2>=0, "plus/safe", IF(L2>-0.15, "slightly minus", "punishable"))` (0.15 s stands in for a fast M1 startup; replace with the real value).

## Tab 3: Results
One row per hero x band x window.
```
WindowStart,WindowEnd,PatchVersion,HeroId,Band,HumanRounds,UniquePlayers,MaxShareOnePlayer,Wins,AvgPlacement,KOs,AllKOsInRounds,Deaths,MinutesPlayed,Parries,UnfairVotes,OwnersOfHero,PicksByOwners,BotRoundShare
```
Derived columns:
- WinRate: `=Wins/HumanRounds`
- Expected win rate for the average lobby size: `=1/AvgLobbySize` (≈ 0.167 for six).
- 95% half-width: `=2*SQRT(WinRate*(1-WinRate)/HumanRounds)`
- KOShare: `=KOs/AllKOsInRounds`
- DeathsPerMin: `=Deaths/MinutesPlayed`
- OwnerPickRate: `=PicksByOwners/OwnersOfHero`
- UnfairPer100Rounds: `=100*UnfairVotes/HumanRounds`

## Tab 4: Flags
For each Results row:
- `LOW DATA` if half-width > 0.04 or HumanRounds < 300.
- `ONE PLAYER` if MaxShareOnePlayer > 0.20 ([21](21%20Correlation%20traps%20in%20hero%20statistics.md)).
- `STRONG` if WinRate > 1.3 x expected and AvgPlacement < 3.0 in any band.
- `WEAK` if WinRate < 0.75 x expected and AvgPlacement > 4.0 in every band.
- `FRUSTRATING` if UnfairPer100Rounds is in the top 10% while WinRate is normal: fix readability, not numbers ([10](10%20Perceived%20power%20versus%20measured%20power.md)).
- `RARITY SKEW`: average WinRate by Rarity; if Mythical > Common by more than the half-widths allow, investigate ([29](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md)).
Thresholds are proposals; adjust after the first real month.

## Tab 5: Decisions
```
Date,HeroId,Change,Before,After,Reason,EvidenceRows,TierPollResult,ExpectedEffect,ReviewDate,Outcome,TimelineLineAdded
```
Rule: no change without EvidenceRows or a written design reason, and every row needs a ReviewDate two weeks later.

## Worked example rows (illustrative, not real data)
| HeroId | Band | HumanRounds | Wins | WinRate | Half-width | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| Doomsday | 0-1 days | 820 | 205 | 0.25 | 0.030 | STRONG (new players only) |
| Doomsday | 31+ days | 410 | 66 | 0.16 | 0.036 | none |
| GreenArrow | all | 1,900 | 228 | 0.12 | 0.015 | WEAK? check bands |
Reading: Doomsday stomps new players but is fine for veterans; fix readability or low-skill payoff ([19](19%20Skill%20bands%20before%20win%20rates.md)) rather than a flat nerf.

## Failure checklist
- [ ] Moves tab filled from memory instead of the scripts.
- [ ] Results include bots or staff.
- [ ] Decisions made on LOW DATA rows.
- [ ] Decisions tab not updated, so the history is lost.
- [ ] Thresholds changed after seeing results to justify a decision.

## Sources
- Formulas and method combine: Sirlin Part 3 tier method https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness; Riot frameworks https://wildrift.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/; Schreiber Level 8 https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/.
- Roblox season pass doc mentions an official tier-balance spreadsheet asset (not downloaded): https://create.roblox.com/docs/production/game-design/season-pass-design.
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
The template has not been filled with real SMASH data. Example rows are invented to show reading, and flag thresholds are untested.

## Next exercise
Create the workbook, fill Heroes for the 60 released heroes and Moves for the three free Commons, and review blank IntentSentence cells with the owner.

Related: [Track L index](INDEX.md) · [18 FFA metrics](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md) · [22 Telemetry](22%20Balance%20telemetry%20with%20AnalyticsService.md) · [71 Prompt pack](71%20Claude%20prompt%20pack%20for%20design%20and%20live-ops%20decisions.md)
