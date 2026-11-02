---
title: "40-second shot list: Doctor Strange, Eye of Agamotto"
tags: [research, shot-list, cutscene, doctor-strange, deliverable, claude-campaign, track-j]
date: 2026-10-25
---

# 40-second shot list: Doctor Strange, Eye of Agamotto

**Purpose:** an example shot list for a **time-control caster** ultimate. It uses a match cut (iris to time circle), a dolly zoom, bullet-time drift around frozen bodies, asymmetric slow motion (from Guilty Gear's one-sided slowdown, note 27) and a "mechanic in one wide" tableau (from Injustice's Doctor Fate, note 24). Script only, with no implementation authorised.

## Header
```
HERO / MOVE: Doctor Strange — G "Eye of Agamotto" (catalog: freeze time in a marked circle;
             when it snaps back, everything caught takes the hit at once)
DURATION: 40.0 s
OBJECTIVE: the viewer understands that Strange stops time, calmly loads every attack into
           the frozen moment, and then releases them all at once — composure beats force.
COLOUR: Strange orange (hero RGB 255,169,58) for spells; time effects in a muted green
        accent (the Eye) — confirm with owner; desaturated world during the freeze
AXIS AT START: Strange L / victim R
SETS: real arena throughout (time-frozen variant of the arena, not a remote set)
CONTACTS: c1 18.10 ("frozen contact", no damage)   c2 26.50 (all hits at once)
DAMAGE EVENT: 26.50
BUDGETS: flashes 2/3 (17, 18) · slow-mo 1/2 (the freeze itself is fiction; asymmetric) ·
         graphic hold 1 (18) · dolly zoom 1 (05)
OWNER RULES: non-mesh VFX (mandalas, bolts, bands as particles/beams); G knockdown allowed
```

## Shots

| # | In–Out | Dur | Size · angle · FOV | Move | L/R | Action | Contact | VFX / SFX | Out · reason |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 0.00–0.40 | 0.40 | WS · shoulder-match · 70 | locked | S L, V R | trigger: Strange's hand rises, freeze 0.3 s | — | orange world-space sigil flash / chime | cut |
| 02 | 0.40–2.90 | 2.50 | MS · low 10° · 30 | breathe ±2°, cloak lift | S centre | Strange levitates; twin mandala shields form at his hands | — | orange mandala particle rings, cloak trail / hum | cut · identity |
| 03 | 2.90–4.40 | 1.50 | ECU · eye · 45→18 smash zoom | zoom 6 f, Quint Out | — | the Eye of Agamotto opens | — | green iris glow flipbook / deep tick | **match cut** on the iris (centre screen) |
| 04 | 4.40–5.40 | 1.00 | XWS · **overhead** · 40 | locked | — | a clock-face circle expands on the floor around the victim, at the same screen point as the iris | — | green ring decal plus rising motes / ticking accelerates | cut · story: area shown |
| 05 | 5.40–7.40 | 2.00 | MS on victim · eye · 30→~75 | **dolly zoom** (in plus widen, `k = d·tan(FOV/2)`) | V centre | victim freezes mid-lunge; the world desaturates (Saturation −0.8) | — | ColorCorrection, frozen dust / tick stops, silence | cut · emotion: time stops |
| 06 | 7.40–9.40 | 2.00 | FS · eye · 40 | **orbit 90°** around the frozen victim | V centre | bullet-time: suspended debris and a frozen sweat or energy trail | — | static particles (TimeScale 0 or frozen) / low drone | cut · shows the freeze in 3D |
| 07 | 9.40–11.40 | 2.00 | FS · eye · 35 | truck with Strange | S L→ | Strange floats calmly into the circle at full speed (asymmetric) | — | orange motes around him only / cloak flutter | cut · power contrast |
| 08 | 11.40–13.40 | 2.00 | MCU · eye · 25 | locked | S centre | Strange studies the frozen victim; voice line (subtitled) | — | Eye glow / quiet | cut · thinking beat |
| 09 | 13.40–14.60 | 1.20 | MS side-on · eye · 35 | locked | S L, V R | fires three Bolts of Balthakk, which stop mid-air | — | orange bolt beams that freeze / zap then a dead stop | cut |
| 10 | 14.60–16.10 | 1.50 | ECU · eye · 30 | slow push 0.2 studs | — | bolts hanging an inch from the victim's face | — | bolt cores glowing / held tone | cut · story: hits queued |
| 11 | 16.10–17.60 | 1.50 | WS · eye · 45 | locked | S L, V R | Crimson Bands lash out and freeze around the victim | — | red-orange band beams (non-mesh) / whip then stop | cut |
| 12 | 17.60–19.10 | 1.50 | CU · low · 30 | locked | S fg L | Strange's palm strike stops *at* contact, frozen | **c1 18.10 (frozen)** | small orange ring at the palm / thud muted | cut |
| 13 | 19.10–21.10 | 2.00 | WS · **overhead** · 45 | locked | — | the full tableau: victim ringed by frozen bolts, bands and the palm, all readable (mechanic in one wide) | — | all elements still / drone | cut · story: everything loaded |
| 14 | 21.10–23.10 | 2.00 | FS · low 20° · 35 | crane up 2 studs | S rising | Strange rises out of the circle; a crack sound | — | cloak, Eye glow / crack | cut on crack · resistance begins |
| 15 | 23.10–24.10 | 1.00 | ECU · eye · 30 | locked | — | the time ring cracks at one edge (the victim is straining) | — | green ring fragments (flipbook) / glass crack | cut · resistance |
| 16 | 24.10–26.10 | 2.00 | MCU · low 10° · 35→30 ramp | locked | S centre | Strange closes the Eye and makes a snapping gesture | — | Eye glow collapses / inhale | cut |
| 17 | 26.10–26.40 | 0.30 | — | — | — | **gate**: a tinted green-orange flash (3 f at 0.5 opacity) plus a rewind whoosh | — | ScreenGui tint (flash 1) / reverse whoosh | cut |
| 18 | 26.40–27.40 | 1.00 | WS side-on · eye · 40 | **graphic hold 12 f**, FOV punch +10 | S L, V R | colour returns; every queued hit lands at once | **c2 26.50 · DAMAGE** | palette impact 2 f (flash 2), bolt bursts, band snaps / layered hit stack | cut |
| 19 | 27.40–29.40 | 2.00 | WS · eye · 45 | truck, SmoothDamp look-at 0.15 | V →R | victim blasted back across the arena | — | orange trail, dust / wind rush | cut |
| 20 | 29.40–31.40 | 2.00 | FS · eye · 40 | locked | V centre | victim crashes and is knocked down near a landmark (receiver lands) | — | dust, small debris (clears fast) / crash | cut · consequence |
| 21 | 31.40–33.90 | 2.50 | MS · eye · 30 | locked | S centre | Strange descends; the cloak settles and the mandalas fade | — | particles dissipate / soft chime | cut |
| 22 | 33.90–36.90 | 3.00 | MS→WS · eye · 40 | **pull-out** | S L, V R | the arena is restored and the time ring fades from the floor | — | decal fade / ambience returns | cut · release |
| 23 | 36.90–40.00 | 3.10 | WS · shoulder-match · 70 | hold, then a 0.4 s blend | S L, V R | handback | — | letterbox out / music tail | → gameplay |

Duration check: the durations sum to 40.00 s.

## Footer
- **Freeze implementation notes:** the victim double's animation gets AdjustSpeed(0). ParticleEmitter freeze behaviour must be tested (note 9). Strange runs at normal speed.
- **Cheat ledger:** 07 Strange double starts inside the circle edge (hidden by cut); 19 victim double launched along a pre-planned clear lane.
- **Risks:** the dolly zoom must stay under FOV 118. The overhead shots need an up-vector. Too much desaturation hides the victim, so give them a rim light.

## Sources
Notes 08, 11, 18, 19, 24, 27 and 43; the [Doctor Strange hero note](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Doctor%20Strange.md); [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
This is an original proposal and hasn't been built. The Eye's green accent conflicts with "colour matches the element" only if the owner treats orange as Strange's sole element. Ask first.

## Next exercise
Greybox shots 03 to 05 to test the match cut and the dolly zoom first, because they're the riskiest techniques.

Related: [Doctor Fate super](24%20Injustice%202%20Doctor%20Fate%20super%20shot%20by%20shot.md) · [Dolly zoom recipe](11%20Dolly%20zoom%20recipe%20for%20Roblox.md) · [Hitstop freeze and held camera frames](19%20Hitstop%20freeze%20and%20held%20camera%20frames.md) · [INDEX](INDEX.md)
