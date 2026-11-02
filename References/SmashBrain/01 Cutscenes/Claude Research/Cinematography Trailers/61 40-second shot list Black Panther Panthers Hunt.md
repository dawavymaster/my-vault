---
title: "40-second shot list: Black Panther, Panther's Hunt"
tags: [research, shot-list, cutscene, black-panther, deliverable, claude-campaign, track-j]
date: 2026-10-25
---

# 40-second shot list: Black Panther, Panther's Hunt

**Purpose:** a complete example shot list in the SMASH format (note 43) for a grounded predator-melee ultimate, built on the Tekken Rage Art model (stage dim, escalating closeness, orbit to cross the axis) and the seven-phase super anatomy (note 22). This is **script only**. It authorises no implementation, and the hero note currently lists no cinematic ultimate.

## Header
```
HERO / MOVE: Black Panther — G "Panther's Hunt" (catalog: pounce on one enemy from three
             directions, then drop from above to pin)
DURATION: 40.0 s real time (if authored on the 18 s clock, re-map first)
OBJECTIVE: the viewer feels hunted-with — a patient predator who reads the prey, strikes from
           three sides, absorbs a counter as kinetic energy, and ends it from above.
COLOUR: kinetic violet (hero RGB 156,84,220); claws silver; no blinding white
AXIS AT START: Panther L / victim R (gameplay over-shoulder side preserved)
SETS: real arena (01–07, 25–27) | stage dim violet (08–24) | no remote set
CONTACTS: c1 7.80  c2 12.50  c3 18.90  c4 26.90 (pin)   DAMAGE EVENT: 26.90 (server DamageAt)
BUDGETS: flashes 2/3 (c2, c4) · slow-mo 1/2 (apex 19) · graphic hold 1 (c4)
OWNER RULES: G may knock down; VFX non-mesh (claws/props are mesh); element colour; letterbox + white subs
```

## Shots

| # | In–Out | Dur | Size · angle · FOV | Move | L/R | Action | Contact | VFX (non-mesh) / SFX | Out · reason |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 0.00–0.40 | 0.40 | WS · gameplay over-shoulder · 70 | locked | P L, V R | trigger: Panther drops to a crouch, world freeze 0.3 s | — | violet world-space flash ring (seen by all players) / low thrum | cut · signal super |
| 02 | 0.40–2.40 | 2.00 | MCU · low 15° · 30→26 | push-in 1 stud, Sine InOut | P centre | head turns slowly toward the prey: the decision beat | — | violet kinetic veins pulse on the suit / heartbeat | cut on head stop · emotion: threat |
| 03 | 2.40–3.20 | 0.80 | ECU · eye level · 40→20 smash zoom | zoom 5 f, Expo Out | — | claws extend from the gauntlet | — | silver glints plus violet sparks / metallic ring | cut · story: weapon shown |
| 04 | 3.20–5.20 | 2.00 | WS two-shot · eye · 45 | locked | P L, V R | victim notices and raises a guard; Panther circles one step | — | dust at the feet / ambient drop | cut · story: both bodies, geography |
| 05 | 5.20–6.40 | 1.20 | MS on victim · eye · 15 (telephoto) | handheld drift (trauma 0.1) | V centre | predator's-eye view: the victim's guard shifts | — | none / breath | cut on Panther's launch (sound) · emotion |
| 06 | 6.40–7.40 | 1.00 | FS side-on · eye · 40 | truck with the leap | P L→R | **pounce 1** from the front | — | violet streak trail on the claws / whoosh | cut on action at 40% of the arc, 2 f overlap |
| 07 | 7.40–8.30 | 0.90 | MS receiver · eye · 35 | locked, roll kick 4° | V centre | rake across the guard, victim staggers | **c1 7.80** | three violet slash beams, 4 f / claw rip | cut · receiver completes the hit |
| 08 | 8.30–10.30 | 2.00 | FS · eye · 40 | **orbit 60°** following the vault | P L→R | victim counter-swings; Panther vaults over (resistance); stage begins dimming | — | ColorCorrection dim in over 0.3 s / swing whoosh | cut · axis legally redrawn |
| 09 | 10.30–11.30 | 1.00 | MCU · low 20° · 32 | locked | P R, V L | Panther lands behind the victim, coiled | — | violet motes drifting / soft land | cut · status: predator above |
| 10 | 11.30–12.20 | 0.90 | WS · eye · 50 | truck | P R→L | **pounce 2** from behind | — | trail / whoosh | cut on action |
| 11 | 12.20–13.00 | 0.80 | OTS on Panther · eye · 35 | locked, FOV punch +8 | P fg R | rake across the back | **c2 12.50** | **palette impact 3 f (flash 1)**, starburst flipbook / heavy rip | cut |
| 12 | 13.00–14.80 | 1.80 | FS · high 25° · 40 | slight pull-out | V centre | victim stumbles and turns, searching | — | dust / ambient | cut · status: victim losing |
| 13 | 14.80–16.80 | 2.00 | MCU · low 15° · 35→28 ramp | locked | P centre | Panther *absorbs* a late swipe: the suit flashes violet (kinetic charge, from his passive); voice line subtitled | — | violet charge particles converge on the suit / rising tone | cut · escalation variable introduced |
| 14 | 16.80–17.60 | 0.80 | WS · **overhead** · 45 | locked | — | two claw-scar marks glow on the floor around the victim; a third point lights (the hunt's triangle) | — | ground decal glow (flipbook) / tick | whip · story: shows the pattern |
| 15 | 17.60–18.60 | 1.00 | FS · eye · 40 | **whip pan** 90° (hidden cut) | P L, V R | **pounce 3** from the side | — | streak plus blur pulse / whip whoosh | cut on landing |
| 16 | 18.60–19.40 | 0.80 | ECU contact · eye · 30 | locked, hitstop 7 f, roll kick 5° | — | claws meet the torso | **c3 18.90** | slash beams, sparks / heaviest rip | cut |
| 17 | 19.40–21.40 | 2.00 | WS · low · 45 | tilt up, SmoothDamp look-at 0.15 | V up | victim launched upward (G-move launch) | — | violet trail on the victim's path / wind | cut |
| 18 | 21.40–22.40 | 1.00 | FS · low 30° · 55 | locked | P on a landmark | Panther springs off an arena landmark (statue or lamppost) to climb above | — | dust kick / scrape | cut on action |
| 19 | 22.40–24.40 | 2.00 | FS silhouette · low · 30 | slow orbit 20° | P centre, sky | **apex float**: speed 0.35 for 0.3 s, Panther above the falling victim, claws spread | — | violet rim light, motes / sound drops out | cut · **slow-mo 1** |
| 20 | 24.40–25.40 | 1.00 | MS · high (over P's shoulder, looking down) · 35 | locked | V below | victim falling, looking up | — | none / wind | cut · eye-trace to target |
| 21 | 25.40–26.60 | 1.20 | FS · vertical · 50 | crane down with the dive | P down | dive | — | violet streak / rising whoosh | cut on action, 2 f overlap |
| 22 | 26.60–27.40 | 0.80 | WS · **overhead** locked · 45 | **graphic hold 15 f**, then a vertical anime step shake | — | **pin**: Panther lands on the victim, claws pin to the ground | **c4 26.90 · DAMAGE** | **palette impact 3 f (flash 2)**, violet kinetic ring burst / boom | cut |
| 23 | 27.40–29.40 | 2.00 | WS · low · 55 | locked, trauma 0.6 decaying | P centre | kinetic release: a violet shockwave ring sweeps the ground | — | Beam ring plus dust particles (clear by 29.4) / sub-bass | cut |
| 24 | 29.40–31.40 | 2.00 | ECU · eye · 30 | slow push 0.3 studs | — | claws retract from the pinned victim; quiet | — | sparks die / silence then a breath | cut · emotion: control |
| 25 | 31.40–34.40 | 3.00 | MS→WS · eye · 40 | **pull-out**, dim lifts | P L, V R | Panther rises, victim down (knockdown, G allowed) | — | ColorCorrection out / ambience returns | cut · consequence |
| 26 | 34.40–37.40 | 3.00 | FS · low 10° · 35 | locked | P centre | settle pose, head turned toward the next prey (recovery bridge) | — | none / low growl | cut · character |
| 27 | 37.40–40.00 | 2.60 | WS · **shoulder-camera match** · 70 | hold 0.8 s, then a 0.4 s blend to gameplay at the end | P L, V R | handback | — | letterbox out 37.4–37.7 / music tail | → gameplay |

Duration check: the durations sum to 40.00 s.

## Footer
- **Return composition:** the victim on the screen-right side, as at activation. The shoulder-camera yaw is matched (note 30).
- **Cheat ledger:** 08 to 09 victim double rotated 180° (hidden by cut); 18 Panther double placed on the landmark (hidden by cut); 22 victim double snapped under the landing point (hidden by graphic hold). The real characters aren't moved.
- **Handback state:** restore camera, FOV, movement lease, HUD and lighting (note 55).
- **Risks:** the shot 08 orbit must clear the arena statues (swept-volume check). The overhead in 14 and 22 needs a managed up-vector (roll).

## Sources
Built from this track's notes 01 to 30 and 43, the [Black Panther hero note](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Black%20Panther.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), and the measured Tekken 8 Rage Art (note 25).

## Evidence limits
This is an original proposal. No animation, VFX or camera has been built or tested, and the timings need the animatic pass (note 44).

## Next exercise
Text timing pass (note 44, step 1): read every action against its duration and flag any shot that holds more than one key action.

Related: [Shot list format](43%20Shot%20list%20format%20for%20SMASH%20cutscenes.md) · [Tekken 8 Rage Art](25%20Tekken%208%20Steve%20Rage%20Art%20shot%20by%20shot.md) · [Fight choreography beats](45%20Fight%20choreography%20beats%20into%20shots.md) · [INDEX](INDEX.md)
