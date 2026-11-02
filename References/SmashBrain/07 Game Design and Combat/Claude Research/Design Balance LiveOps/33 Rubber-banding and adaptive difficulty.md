---
title: "Rubber-banding and adaptive difficulty"
tags: [research, design, ai, difficulty, comeback]
date: 2026-10-25
status: research-complete-implementation-false
---
# Rubber-banding and adaptive difficulty

**Purpose.** Decide whether and how SMASH bots should quietly adapt to the player's performance, and where that crosses into feeling cheated.

## Mechanism
Nic Melder (Game AI Pro, ch. 42) describes racing rubber-banding: AI cars far ahead slow down and cars behind speed up, with a dead zone around the player where nothing changes, linear (or sigmoid) effects outside it, and caps at the extremes. Two levers: change the AI's **skill** (brake earlier, corner worse) or its **power** (engine output). Skill changes are preferred because the AI is still "in the same car" and nothing is visibly cheating; power is a last resort when skill is already at its limit. Done poorly, players notice the AI clearly having extra speed and feel cheated. He also lists moments to switch it off (race start, among others).

Sakurai's Kid Icarus Uprising, as reported, lowers difficulty a notch automatically after losses rather than asking the player to choose easy mode, which spares pride.

## Application to Smash Universe
Map the two levers to bots:
- **Skill lever (preferred)**: reaction delay, aim error, parry probability, combo completion rate, target choice, hit-token delay ([32](32%20Bot%20difficulty%20through%20tokens%20and%20accuracy.md)). Players read these as "this bot is less sharp".
- **Power lever (avoid)**: damage, health, cooldowns. Visible on screen, so players feel cheated, and it breaks the principle that bots play the same kits as humans.

Proposed adaptive rules:
- Dead zone: no adaptation while the human is within the normal placement range.
- If a new-band human has died three times without a KO, lower nearby bots' skill one step for the rest of the round (Kid Icarus style, silent).
- If a human is dominating bot lobbies (several rounds in a row first), raise bot skill a step, never power.
- Never adapt in rounds with several humans; adapt per bot-human relationship, not globally.
- Never adapt during the opening 20 s of a round (Melder's "start" exception).

## Failure checklist
- [ ] Bots hit harder when the player is winning (visible power cheat).
- [ ] Adaptation is so strong that losing on purpose makes rounds easier.
- [ ] Adaptation applied in lobbies with other humans, distorting fairness for them.
- [ ] Players can see a sudden personality change mid-fight.
- [ ] Bot difficulty secretly differs for paying players (never do this).

## Sources
- Nic Melder, "A Rubber-Banding System for Gameplay and Race Management", Game AI Pro, ch. 42: http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter42_A_Rubber-Banding_System_for_Gameplay_and_Race_Management.pdf. Sections 42.1-42.5 read.
- Nintendo Wire on Sakurai and the Kid Icarus Uprising cauldron (automatic difficulty easing after losses): https://nintendowire.com/news/2022/11/23/sakurai-discusses-kid-icarus-uprising-difficulty-slider-idly-wonders-if-game-will-get-console-port/ (secondary).
- Local: [Arena AI](../../SMASH%20Systems/Arena%20AI.md).

## Evidence limits
Racing rubber-banding is a different genre; the SMASH rules are original proposals, untested.

## Next exercise
Pick the three bot skill parameters that exist today ([Arena AI](../../SMASH%20Systems/Arena%20AI.md): reaction delay, aim error, aggression) and define two adaptive steps for each.

Related: [Track L index](INDEX.md) · [13 Comeback mechanics](13%20Comeback%20mechanics%20without%20resentment.md) · [34 Protecting new players](34%20Protecting%20new%20players%20in%20FFA%20lobbies.md) · [Separate challenge dimensions before changing the difficulty ramp](../../Studio%20Mastery/Player%20Experience%20and%20Production/23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md)
