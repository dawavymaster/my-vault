---
title: Impact anatomy - transient, body, tail
tags: [research, audio, impact, layering, sfx]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Impact anatomy: transient, body, tail

**Purpose:** give Claude a precise vocabulary for building or choosing a hit sound, so "make the punch feel heavier" becomes a specific layer change instead of "make it louder".

## Mechanism
A good impact is three short sounds stacked so tightly that the ear hears one event:

1. **Transient (first ~0-15 ms).** The click or crack that tells the brain *exactly when* contact happened. Mostly upper mids and highs (roughly 2-8 kHz). Sources: a slap, a whip crack, a snapped stick, a cloth snap, a knuckle on leather. Without it, hits feel late or mushy.
2. **Body (~15-120 ms).** The thump that tells the brain *how big and heavy* the event is. Low mids and lows (roughly 60-400 Hz). Sources: a fist into meat, a kick drum, a heavy bag, a wood thud.
3. **Tail (~120 ms onward).** What the world does afterwards: debris, ring-out, room reflections, a low swell. It reports *how much energy* was released and *where*.

Designers usually blend three or four sources so no single one is recognisable. A Daredevil (TV) designer described mixing meat hits with something unexpectedly bright, such as a whip crack. A God of War designer stressed layering until the individual elements disappear. A practitioner tutorial splits a punch into transient, low body, grunt and a short noise burst for aggression.

Each layer has its own tuning axis:
- **Heavier:** lower and longer body, slightly darker transient, longer tail. Not more gain.
- **Faster/lighter:** brighter, shorter transient, very short body, almost no tail, add an air or cloth snap.
- **Sharper/cutting:** metallic transient, ring-out tail, thinner body.
- **Magical/energy:** keep a physical transient, add or swap a tonal tail (shimmer, synth swell, crackle).

## Application to Smash Universe
Roblox plays one asset per AudioPlayer (or Sound), so SMASH has two options:
- **Pre-mixed composites** (one file per tier per hero family). Cheapest at runtime; variation comes from 3-6 alternate files ([06 Shuffle selection](06%20Shuffle%20selection%20and%20anti-repeat.md)).
- **Runtime layering** of 2-3 short files started together (transient+body file and an optional hero sweetener). More flexible, but more players and wires, and phase smear if the files have different leading padding.

Recommended default: a pre-mixed transient+body composite, plus a separate optional tail or sweetener that can be choked or skipped under load. Trim every file to its first transient before upload.

## Failure checklist
- [ ] Leading silence before the transient (the hit feels late).
- [ ] Body and tail long enough to overlap the next M1 (mud).
- [ ] "Heavier" achieved by gain instead of a lower or longer body.
- [ ] One recognisable stock source that players have heard in many games.
- [ ] Energy below ~60 Hz that phones cannot reproduce and that only eats headroom.

## Sources
- [MotionPictures.org: Daredevil punch sound design](https://www.motionpictures.org/2016/08/how-daredevils-emmy-nominated-sound-designer-makes-punches-pop/): search-result summary only (3-4 layers, meat plus whip).
- [SoundBridge fighting-game tutorial](https://soundbridge.io/game-audio-soundbridge-fighting-game-scene): search-result summary only; lead.
- [A Sound Effect: God of War (2018) sound](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (blend until sources disappear).
- [Violet Recording: UI sounds](https://violetrecording.com/how-to-design-ui-sounds/): read via fetch (trim to first transient).

## Evidence limits
Frequency bands and millisecond windows are working ranges from general audio practice, not measurements of a shipped game's assets.

## Next exercise
Open three candidate punch files in Audacity. Measure time from file start to the transient peak and time until the tail falls 30 dB. Reject files with more than ~5 ms leading silence or a body longer than ~150 ms for an M1.

Related: [Index](INDEX.md) · [03 Weight tiers](03%20Weight%20tiers%20matched%20to%20hitstop.md) · [09 Target material response](09%20Target%20material%20response%20families.md) · [Impact tails and overlapping frequency space](../../Development%20Studies/Audio/Impact%20tails%20and%20overlapping%20frequency%20space.md)
