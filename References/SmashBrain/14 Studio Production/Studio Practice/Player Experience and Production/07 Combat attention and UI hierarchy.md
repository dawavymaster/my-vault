---
title: Combat attention and UI hierarchy
date: 2026-10-24
tags: [studio-practice, ui, ux, visual-clarity, combat]
status: researched-proposed-method
implementation: false
---

# Combat attention and UI hierarchy

Related: [Study index](INDEX.md) · [Accessibility](08%20Accessibility%20without%20changing%20competitive%20promises.md) · [Contact clarity](03%20Separate%20contact%20clarity%20from%20correctness.md)

## Primary evidence and its limits

Riot's clarity article connects recognizable silhouettes, understandable abilities, attention hierarchy and restrained noise. It treats cosmetic variations as needing comparable readability and describes checking effects against different maps. These are production principles; they do not establish measured HUD limits for Roblox or authorize replacing SMASH's approved interface. [bananaband1t, Clarity in League, 2021-03-12](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/). Article text was read; embedded before/after media was not visually reviewed.

## Original attention ledger

Treat the screen as a set of competing decisions. During an exchange, the player may need the opponent's commitment, their own permitted action, a nearby third-party threat and the outcome of contact. A reward animation or decorative portrait should not demand the same immediate attention. The relevant priority changes with state, so a single static mockup cannot prove the hierarchy works.

Create a ledger for approach, commitment, impact, recovery and disengagement. For each state, name the primary decision, the minimum information required and the distracting elements that should recede. Preserve Theme089/Inked Steel's approved visual identity. Proposed refinements should target a demonstrated comprehension failure rather than rebuilding the interface because another game has an attractive layout.

Evaluate information through more than brightness. Position, motion, shape, timing, size and sound can establish priority. A constantly pulsing control makes change harder to notice. A quiet ready indicator can become meaningful when its transition is consistent. Reserve the strongest accents for actual state changes, and distinguish prediction from confirmation.

## Worked example: ability ready during an opponent attack

Suppose an ability becomes ready at the same moment an opponent begins a dangerous commitment. A large cooldown-completion burst may pull attention away from the threat. A proposed adjustment could retain a stable readable ready state while reducing the transient flourish. Test whether players still identify their available action and whether the opponent cue becomes easier to interpret. Do not assume reducing visual intensity always improves performance; the ready signal might become invisible at small sizes.

Prepare four review captures: ordinary desktop, touch controls at realistic hand coverage, lower visual quality and a crowded fight. Include the actual approved HUD and gameplay camera. If only isolated UI frames are available, state that occlusion and motion competition remain untested. A design viewed at several times its final pixel size is not evidence of readability in play.

The same principle applies to non-mesh VFX. A particle or beam can still overwhelm the screen. Describe what the effect communicates: warning boundary, travel direction, confirmed contact or decorative residue. If residue survives into the next important decision, test whether it is mistaken for a continuing hazard. Its construction method does not determine its information quality.

## Review procedure

Use short clips with the names and explanation hidden from the reviewer. Ask what happened and what was actionable next. Then show the event record. Differences between the intended and perceived sequence become concrete issues. Do not ask only whether the scene looks expensive or exciting; those answers do not identify mistaken game-state interpretation.

For each proposed visual change, record the protected invariant. A shape adjustment should not imply a wider accepted hit region. A quality setting should not delete the only warning. A cosmetic variation should not make a hero harder to recognize. A font change should not push a button beneath the user's normal touch area. The invariant is more useful than a vague instruction to maintain quality.

## Failure signatures and acceptance

Fail when every move uses an equally large flash, when a cosmetic animation resembles an empowered state, or when a cooldown color is the only readable distinction. Fail when an attractive layout is approved from a still but the animated notifications cover the opponent in motion. Another failure is confusing text size with the physical space available for a control.

A pass requires comprehension of the tested state changes on the relevant configurations, consistency with accepted geometry and preservation of the approved UI. Record failures by severity and evidence, not an invented universal clarity percentage. No UI modification or player study was performed here; this is an original review method intended to make later work specific and accountable.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Onboarding transfer](06%20Learning%20transfer%20and%20unbiased%20playtests.md)
- [Map blockout and readability](05%20Map%20blockouts%20and%20reference%20fidelity.md)
- [Reference fidelity review](11%20Reference%20fidelity%20and%20production%20reviews.md)
