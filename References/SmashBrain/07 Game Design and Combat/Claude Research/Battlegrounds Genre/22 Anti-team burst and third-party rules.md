---
title: "Anti-team burst and third-party rules"
tags: [research, battlegrounds, genre, teaming, burst, ffa, fairness, deep-dive]
date: 2026-10-25
---
# Anti-team burst and third-party rules

**Purpose.** Describe the genre's answer to its most common complaint (being ganged up on in open servers) and turn it into a SMASH proposal. Read this before any FFA balance pass.

## The problem
Open-server brawlers let anyone join any fight. "Teaming" (two or more players attacking one) and third parties stealing kills are the complaint that shows up across sources: a June 2026 DevForum reply says teaming is what makes them want to quit battlegrounds games; Sportskeeda's TSB guide says toxic players "join fights they aren't supposed to" and target newcomers; HBG's Playstyles page describes "climax jumping" players who join fights and chain combos, and suggests forcing a one-on-one.

## JJS's mechanism, in my words
- **Trigger:** being attacked by at least 2 enemies within a 1.75 s window. A white outline and a torso orb appear on you.
- **Use:** side dash to burst: heal 10 HP, fully refill your evasive bar, and get more bursts if hit again within 1.75 s.
- **Third-party version:** if someone interrupts your action (you were fighting player A, player B hits you), you get a weaker one-time burst that only heals.
- **Interaction:** after bursting, multi-hit grabs lose their stun on you, so you can block or counter during them.

It rewards the victim, punishes ganging up without banning it, and is visible to everyone.

## Application to Smash Universe
SMASH is FFA-only for the public, with up to six bots plus humans. Arena bots already score "anti-dogpile" when choosing targets, but humans don't.
**Proposal (high value, owner approval needed):**
- Trigger: hit by 2+ different attackers within 1.75 s.
- Tell: a white rim light on the victim (non-mesh: a Highlight or outline, plus a small particle orb).
- Use: the next Q press becomes a burst: a short radial push (no knockdown, small impulse) plus 10 % HP, then the normal Q cooldown.
- No control denial for anyone, so it fits the G-only rule.
- Also consider: **kill credit and Credits go to the player who did the most damage**, not the last hit (JJS awards cash only to the top damage dealer). That removes the reward for third-party stealing.

## Failure checklist
- [ ] The burst triggers in normal 1v1 play.
- [ ] The burst push knocks down or launches far.
- [ ] Bots trigger it on each other and spam it.
- [ ] Kill rewards still go to the last hitter, so stealing pays.
- [ ] The tell is invisible on dark maps (Gotham).

## Sources
- JJS Mechanics tab, Anti-Team: https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Tips & Techs, Burst tab: https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- JJS Shop (cash goes to the highest damage dealer): https://jujutsu-shenanigans.fandom.com/wiki/Shop
- DevForum lead (teaming makes players quit): https://devforum.roblox.com/t/4672287
- Sportskeeda (toxic players join fights, target newcomers): https://www.sportskeeda.com/roblox-news/5-things-know-playing-roblox-the-strongest-battlegrounds
- HBG Playstyles: https://heroes-battlegrounds.fandom.com/wiki/Playstyles
- SMASH: [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Match flow](../../SMASH%20Systems/Match%20flow.md) (KO rewards)

## Evidence limits
The complaint evidence is a DevForum post, a press guide and a wiki page, not a survey. Reddit could not be reached.

## Next exercise
Check SMASH's KO reward code (read-only): does the 25-Credit knockout go to the last hitter or the top damage dealer? Record it in [Match flow](../../SMASH%20Systems/Match%20flow.md).

Related: [Track G index](INDEX.md) · [07 Escape matrix](07%20Matrix%20-%20escape%20mechanics.md) · [54 Complaints](54%20What%20players%20complain%20about.md) · [61 Adopt](61%20What%20Smash%20Universe%20should%20adopt.md)
