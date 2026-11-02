---
title: Battlegrounds-genre conventions as community leads
tags: [research, animation, r6, battlegrounds, community, genre]
date: 2026-10-25
status: community-leads
implementation: false
---

# Battlegrounds-genre conventions as community leads

**Purpose:** record what the Roblox battlegrounds genre (The Strongest Battlegrounds, Jujutsu Shenanigans and similar) and the Roblox animator community suggest about R6 combat animation, clearly marked as **leads, not verified practice**, and note where SMASH's rules differ.

## Evidence state first

This pass hit the shared research campaign's web-search limit before it could reach Reddit, YouTube transcripts or a genre-specific breakdown. **No battlegrounds game footage, creator video or developer statement was viewed.** What is below comes from DevForum threads that were actually read, from marketplace and portfolio listings seen as search results, and from general genre knowledge. Treat every genre claim as a hypothesis to verify by watching footage from the vault or new captures.

## What the community material actually says

| Lead | Source | Strength |
|---|---|---|
| Fighting animation speed matters a lot: a 45-frame and a 30-frame version feel very different | [DevForum, Tips on smooth animation](https://devforum.roblox.com/t/tips-on-smooth-animation/1025384) (OP) | Opinion; the comparison videos could not be viewed |
| Some motions should be near-instant (a fast head turn) rather than gradual | Same thread | Opinion; consistent with snappy combat practice |
| Back/Elastic easing created an "erratic" wind-up; mix easing styles | [DevForum, first punch](https://devforum.roblox.com/t/starting-my-animating-journey-1/998241) | Several reviewers agreed |
| Look forward, not at the fist; the head snapped too fast | Same thread | Reviewer comments |
| Constant easing is the snappiest; Moon Animator has many easings but no IK; 60 fps is usually enough; mixing 1s/2s is valid | [DevForum, how to get better](https://devforum.roblox.com/t/how-to-get-better-at-animating/1270068) | One experienced contributor, with a self-correction |
| Viewers read the forearm and hand more than the upper arm | Same thread | One reply |
| An R6 firefight rig looked "too calm"; the reaction needs tension and a held moment | [DevForum, feedback on animation](https://devforum.roblox.com/t/feedback-on-animation/1778632) | Reviewer comments |
| Play the attack on an "action" layer over a "movement" layer to punch while running | [DevForum thread on two R6 animations](https://devforum.roblox.com/t/how-do-i-play-two-r6-animations-at-once-without-interfering-with-eachother/4035178) | Search snippet only |
| Paid R6 combat packs advertise readable silhouettes, strong easing and anticipation/follow-through | builtbybit/Fiverr/portfolio listings in search results | Marketing copy; no evidence value |

## Genre conventions to verify (hypotheses)

From general familiarity with the genre (unverified in this pass):

- Short M1 strings of 4–5 hits ending in a launcher or knockback finisher.
- Heavy camera shake and screen effects on finishers.
- Ragdoll knockbacks.
- Dash cancels and evasive side-dashes.
- Very fast startup (a few frames) on M1s.
- R6 rigs posed with strong torso lean and wide arm arcs to compensate for missing joints.

## Where SMASH must differ (current dated owner rules)

- **Only G abilities stun or knock down.** X/C/V never knock down; grab holds are capped at 0.35 s (Spider-Man's X punch has a named exception). Genre-typical ragdoll finishers on M1s or abilities are **not allowed**.
- **The M1 string is a 4-hit finisher**, with 0.3 s hitstun, 0.35 s parry stun and a 1.1 s post-combo pause.
- **Dashes keep each hero's own look**; generic afterimage/ring/streak dashes were rejected.
- **Non-mesh VFX only** (except Green Lantern constructs).
- The approved BZ1 Movement Pack 322 locomotion is preserved; combat animation must not rework it.

Comparing with Jujutsu Shenanigans is allowed as a source of design questions (owner 2026-10-14). It does not authorize copying its stun or escape rules (see the vault concept note on startup threat and recovery).

## Failure checklist

- [ ] Treated a forum opinion or marketing listing as proven technique.
- [ ] Imported genre ragdoll or stun conventions that violate the G-only rule.
- [ ] Claimed to have studied TSB or JJS animation without viewing footage.
- [ ] Copied a creator's animation instead of adapting principles.

## Evidence limits and next exercise

This note is the weakest-evidenced in the folder by design. **Exercise:** with owner-approved access, capture 20 seconds of TSB or JJS M1 strings at 60 fps. Measure contact spacing, finisher hitstop and shake duration frame by frame, and add a "Measured" table here, labelled with capture date and game version.

Related: [Index](INDEX.md) · [Fault tree](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md) · [Easing and spacing](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) · [Combo strings](25%20Combo%20strings%20and%20repetition%20control.md) · [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md)
