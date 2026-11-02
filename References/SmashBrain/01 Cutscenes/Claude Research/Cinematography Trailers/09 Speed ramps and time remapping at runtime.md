---
title: "Speed ramps and time remapping at runtime"
tags: [research, cinematography, speed-ramp, timing, claude-campaign, track-j]
date: 2026-10-25
---

# Speed ramps and time remapping at runtime

**Purpose:** use slow motion and speed-ups (a "speed ramp") in SMASH cutscenes without breaking the owner's rule against dull slow-motion and without desyncing animation, VFX and camera.

## Mechanism (own words)

A speed ramp changes playback speed *inside* a shot: fast, then slow at the key moment, then fast again. Unlike a cut to a slow-motion shot, the ramp keeps continuity and puts emphasis on one instant. Good ramps are:
- **short at the slow end:** a few hundred milliseconds of slow time, not seconds;
- **eased:** speed changes over a few frames, not instantly, unless a hard snap is the stylistic point;
- **motivated:** they emphasise contact, a reveal or the apex of a jump.

MK11's slow-motion finishers took great effort to get right. Ed Boon called the slow-down and blood work very repetitive and painful but worth it (lead from GoNintendo's coverage of an interview). The Tekken 8 Rage Art measured in note 25 holds about 0.9 s around the final punch (106.9 to 107.8 s in the reference) before snapping back to speed for the swoosh.

**The owner's constraint:** Spider197 feedback (2026-10-11) asked for little slow-motion and no dead holds, and Flash v254 said "do NOT slow down the final punch." So SMASH ramps should be accents before or after a hit, never a slowdown that drains a finisher's force.

## Application to Smash Universe

**Single master clock.** Implement a `cineTime` that advances by `dt * speed(t)`. Sample everything from `cineTime`: animation via `AnimationTrack:AdjustSpeed()` or by setting `TimePosition`, camera tracks and VFX emit schedules. Without one clock, a ramp desyncs the camera from the body.

Ramp shapes (60 fps timeline):
- **Apex float:** speed 1 → 0.35 over 4 frames at a jump apex, hold 10 to 18 frames, then → 1 over 3 frames. This is for airborne beats (Black Panther's pounce peak).
- **Pre-impact breath:** speed 1 → 0.5 for 6 frames just *before* contact, then a hard snap to 1.0 (or 1.2 briefly) at contact. The slowdown builds anticipation and the snap sells force. This respects "don't slow the final punch".
- **Aftermath settle:** after the finisher, run at 1.0 and use a camera pull-out plus debris rather than slow motion.

Particle effects: Roblox ParticleEmitters simulate on engine time. Scaling `TimeScale` on emitters, where supported, or authoring a slow variant may be needed. Test what actually happens before relying on it.

## Failure checklist
- [ ] Slow motion on the final contact itself (owner rejected this).
- [ ] Animation slowed but the camera tween not, so they drift.
- [ ] Particles keep full speed during a ramp, so effects look detached.
- [ ] Sound stays at full speed during a long ramp, so mouths and impacts misalign (use a whoosh down plus an impact hit instead).
- [ ] Ramps used more than twice in 40 s, so they stop meaning anything.

## Sources (what was read)
- GoNintendo item on MK11 slow-motion fatality moments (lead, summary only): https://gonintendo.com/stories/326935-mortal-kombat-11-s-slow-mo-fatality-moments-were-very-painful-t
- This track's Tekken 8 Rage Art frame sample (note 25), from the vault copy of Bandai Namco's official trailer.
- Owner preferences (Spider197, Flash v254 lines).
- `AnimationTrack:AdjustSpeed` is a standard Roblox API; the official page was not re-read in this session.

## Evidence limits
No ramp was implemented. The ParticleEmitter `TimeScale` behaviour is unverified here.

## Next exercise
Build the "pre-impact breath" ramp on one existing finisher in a test copy. Compare against no ramp and against a ramp on contact, and log which one the owner prefers.

Related: [Hitstop freeze and held camera frames](19%20Hitstop%20freeze%20and%20held%20camera%20frames.md) · [Time-sampled camera tracks](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [INDEX](INDEX.md)
