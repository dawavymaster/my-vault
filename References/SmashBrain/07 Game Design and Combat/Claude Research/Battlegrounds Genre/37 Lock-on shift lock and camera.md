---
title: "Lock-on, shift lock and camera"
tags: [research, battlegrounds, genre, camera, lock-on, shift-lock, deep-dive]
date: 2026-10-25
---
# Lock-on, shift lock and camera

**Purpose.** Describe how the genre handles aiming melee in third person, including console lock-on and the balance problems it creates. Read this before changing combat camera, aim assist or controller support.

## Mechanism, in my words
- **Shift lock is the default way to fight.** JJS recommends keeping shift lock on at all times because running, wall-climbing and dashing are designed around it. HBG's dash page says shift lock lets you redirect dashes and curve into backs. Shift lock makes the character face the camera direction, so aiming M1s and dashes is just turning the camera.
- **Camera angle affects hits.** The JJS "M1 range extender" tech (turn the camera about 20°) shows hitboxes follow facing tightly.
- **Console lock-on:** JJS gives consoles a lock-on button that latches the camera onto a target. For balance, many abilities temporarily disable the lock-on camera follow (a long list on the wiki), JJS V1.81 disabled lock-on for 1.5 s after Boogie Woogie, and the JJS wrap-around tech notes "the feature that prevents unfair advantage for lock-on players". HBG's Whiplash counterplay says dodging is hard against console lock-on users.
- **Camera options:** JJS "Camera Follow" (focus on head), zoom with I/O or scroll, console cycles normal, first person and enlarged views.

So lock-on is necessary for controller players but is a balance liability: it tracks dodges too well, so games switch it off during teleports and tricky moves.

## Application to Smash Universe
SMASH's lobby camera follows normal Roblox rules (RMB rotates, no auto-follow; owner 2026-10-10). In combat, zoom is 6.5 to 11.5.
- Confirm SMASH supports shift lock in combat and that dashes and M1s face the camera direction when it is on.
- **Proposal:** a soft lock-on for gamepad and touch only: when enabled, the camera gently tracks the nearest target in front; it is suspended during the target's dash and teleport abilities for 0.5 s so dodges still work. The existing Spider-Man/Batman aim-assist circle is a precedent for "assist only when a white indicator shows".
- Keep PC mouse aim fully manual.

## Failure checklist
- [ ] Lock-on keeps tracking through a target's dash, making dodges useless.
- [ ] Shift lock is off by default and new players fight facing the wrong way.
- [ ] Camera auto-follow is reintroduced in the lobby (owner rejected it).
- [ ] Touch players have no aiming help at all.

## Sources
- JJS Quality-of-Life tabs (shift lock, zoom, layouts, lock-on and disabling list): https://jujutsu-shenanigans.fandom.com/wiki/Template:QoLTabs
- JJS Tips & Techs (range extender, wrap around): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- JJS update log V1.81.1 (lock-on disabled after Boogie Woogie): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- HBG Dash and Ultimate Mode (shift lock curving, lock-on note): https://heroes-battlegrounds.fandom.com/wiki/Dash , https://heroes-battlegrounds.fandom.com/wiki/Ultimate_Mode
- SMASH: [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md), [Q dash](../../SMASH%20Systems/Q%20dash.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
Wiki and patch-note descriptions; lock-on behaviour wasn't tested.

## Next exercise
Play SMASH with a gamepad for 10 minutes against bots and log every miss caused by aiming rather than timing; that number decides whether soft lock-on is needed.

Related: [Track G index](INDEX.md) · [38 Mobile and console](38%20Mobile%20and%20console%20parity.md) · [19 Side and back dash](19%20Side%20and%20back%20dash%20as%20the%20evasive%20verb.md) · [42 VFX and camera](42%20VFX%20and%20camera%20readability%20conventions.md)
