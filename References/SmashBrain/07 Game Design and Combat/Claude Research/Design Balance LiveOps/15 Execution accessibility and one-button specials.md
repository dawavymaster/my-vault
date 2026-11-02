---
title: "Execution accessibility and one-button specials"
tags: [research, design, accessibility, onboarding, controls]
date: 2026-10-25
status: research-complete-implementation-false
---
# Execution accessibility and one-button specials

**Purpose.** Decide where SMASH's difficulty should live (decisions and timing, not finger gymnastics) and how to keep simple inputs from being either useless or overpowered.

## Mechanism
Street Fighter 6's **Modern** control type lets players fire special moves with one button plus a direction and auto-combos with an assist button. As reported:
- director Takayuki Nakayama framed Modern as another way to play, not an easy mode, with competitive balance as a requirement;
- specials done with the shortcut deal about 20% less damage, while the same move done with the classic motion in Modern keeps full damage;
- Modern loses access to some moves.
The design idea: remove the *execution* barrier while keeping a price on the convenience, so experts are not forced into it and beginners are not shut out.

Roblox's own design guide adds that most players are on mobile, so controls must work with touch first.

## Application to Smash Universe
SMASH is already "Modern-like": X/C/V/G are single keys, M1 is a click, Q is a dash. So the questions are different:
- **Aim assist**: grapple zips only when the aim circle is white (owner). Ranged abilities on mobile need similar assistance, or mobile players lose every ranged trade. Assistance should help *finding* the target, not guarantee hits.
- **Timing skill** is where depth lives: parry timing, block timing, ability spacing, reading the 2 s Q cooldown. Teach those ([31](31%20Contextual%20and%20timed%20hints%20for%20combat%20skills.md)).
- **Optional advanced inputs**: if any are added later (cancels, directional variants), they should give *options*, not raw damage, so mobile and new players are not simply weaker.
- Never add an "easy mode" for paying players.
- Ability cards keep their original text size by owner rule; touch buttons must stay big enough to press.

## Failure checklist
- [ ] Mobile players' ranged hit rate is far below PC players' (measure by platform).
- [ ] A hidden input trick gives more damage than the normal key.
- [ ] Aim assist locks on through walls or across the map.
- [ ] Touch buttons overlap or cover the action.
- [ ] Parry window tuned on PC is unreachable with mobile latency.

## Sources
- esports.gg, "Do Modern controls do less damage in SF6": https://esports.gg/news/street-fighter-6/do-modern-controls-do-less-damage-in-sf6/ (news explainer; lead).
- EventHubs on Modern controls and the director's comments: https://eventhubs.com/news/2023/may/05/sf6-real-disadvantages-modern-controls and https://www.eventhubs.com/news/2023/jul/27/sf6-director-game-classic-controls (news; leads).
- Roblox, Design for Roblox (mobile-first UI and UX): https://create.roblox.com/docs/production/game-design/design-for-roblox. Read in full.
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md).

## Evidence limits
SF6 numbers come from secondary news coverage from 2023 and may have changed in later patches. No SMASH per-platform data exists.

## Next exercise
Add "platform" (from AnalyticsService player context or a custom field) to the hero telemetry plan and compare hit rate on ranged abilities by device once data exists.

Related: [Track L index](INDEX.md) · [30 First five minutes](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md) · [Preserve command intent when adapting controls](../../Studio%20Mastery/Player%20Experience%20and%20Production/67%20Preserve%20command%20intent%20when%20adapting%20complex%20controls%20to%20a%20controller.md) · [Review input burden](../../Studio%20Mastery/Player%20Experience%20and%20Production/27%20Review%20input%20burden%20across%20a%20complete%20play%20sequence.md)
