---
title: Gameplay restraint versus cinematic excess
tags: [vfx, principles, readability, cinematic, gameplay]
date: 2026-10-25
---
# Gameplay restraint versus cinematic excess

## Purpose
Decide which rules apply: the **gameplay** rules (short, small, readable from any angle, cheap) or the **cinematic** rules (staged for one camera, allowed to fill the frame). Most SMASH failures come from mixing them up: cutscene-sized effects in M1s, or tiny gameplay sparks in an ultimate.

## Mechanism (own words)
- Riot's duration rule: lingering particles clutter combat, hide silhouettes, block later spells, and cost overdraw on every extra frame. Even a few extra dissipation frames can drop frame rate on low-end machines.
- Genshin keeps 4-player co-op clear through hard contrast, graphic simplicity and restraint. Timing and contrast deliver impact more than heavy simulation does.
- The VFX Apprentice AoE guide notes that a third-person camera stretches a ground circle into an oval. Gameplay effects must read from oblique and inside-the-effect views.
- A cinematic is the opposite: one known camera, so effects can be planar and faked, and can own the frame. They still need a phase plan and must not hide broken animation (project rule 2026-10-19).

## Roblox recipe: two rule sets

| Rule | Gameplay effect | Cinematic effect |
|---|---|---|
| Camera | unknown; test front, side, top, inside | known per shot; test that shot plus 15° either side |
| Duration | 0.15-1.2 s | as long as the shot purpose needs |
| Max simultaneous particles per effect | about 40 (T1), about 120 (T2) | budget per shot; measured |
| Screen coverage | capped by tier ([note 01](01%20Visual%20impact%20must%20equal%20gameplay%20impact.md)) | can fill the frame for under 0.2 s at peaks |
| Planar tricks | only if they read from all sides | allowed when hidden from camera |
| Screen effects (flash, invert, colour correction) | attacker's and victim's client only, under 0.1 s, for T2+ | full, per shot |
| Ownership | client-spawned, server sends intent | cutscene timeline owns everything |

Gameplay checklist per effect: (1) remove all secondary layers and confirm the read survives; (2) view from inside the effect, from the victim's camera; (3) play it 5 times overlapping; (4) check the reduced tier.

## Failure checklist
- A cutscene effect reused in gameplay without trimming duration or density.
- Screen-space flashes on every M1 (fatigue, accessibility risk).
- A gameplay effect only tested from the hero shot.
- A cinematic beam built for gameplay readability, so it looks small (owner: Mogo blast should be much larger and seen from an angle that shows scale).

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; duration and overdraw rule.
- [Genshin stylized VFX breakdown](https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown): read; restraint in co-op.
- [VFX Apprentice: area-of-effect guide](https://www.vfxapprentice.com/blog/area-of-effect-aoe-in-games): read; perspective stretching, telegraph timing.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Mogo line 2026-10-16; quick dissipation preference 2026-10-14).

## Evidence limits
The particle ceilings are proposals. Inside-view and overlap tests haven't been run in this track.

## Next test
Take one existing SMASH ultimate effect and one M1 effect. Record both from the victim's camera and count frames where the victim's own character is unreadable.

Related: [Track index](INDEX.md) · [Performance budget](25%20Performance%20budget%20and%20mobile%20limits.md) · [Directed production expansion](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md)
