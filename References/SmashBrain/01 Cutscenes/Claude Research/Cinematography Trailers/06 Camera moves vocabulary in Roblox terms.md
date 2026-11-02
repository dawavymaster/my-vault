---
title: "Camera moves vocabulary in Roblox terms"
tags: [research, cinematography, camera-move, cframe, claude-campaign, track-j]
date: 2026-10-25
---

# Camera moves vocabulary in Roblox terms

**Purpose:** map each named film camera move to the CFrame change that produces it, along with when to use it, so shot lists stay precise.

## Mechanism (own words)

| Move | What physically changes | Roblox implementation | Use it for |
|---|---|---|---|
| **Pan** | camera turns left or right on its spot | rotate the CFrame around its own Y axis; position fixed | follow a dash, reveal a second actor |
| **Tilt** | camera turns up or down on its spot | rotate around its own X axis | reveal height (flier, giant, falling meteor) |
| **Roll** | camera rotates around its lens axis | rotate around its own Z axis | Dutch angle (note 12), impact jolt |
| **Push-in / dolly in** | camera moves toward the subject | lerp the position along the look vector; FOV fixed | rising tension, realisation |
| **Pull-out** | camera moves away | the opposite | reveal consequence or scale, ending |
| **Truck / track** | camera moves sideways, parallel to the action | offset along the camera's right vector, keeping the look | follow a runner and keep screen direction |
| **Pedestal / crane** | camera moves straight up or down | change world Y, often while tilting to keep the subject | power-up rise, overhead reveal |
| **Orbit / arc** | camera circles the subject at fixed distance | `CFrame.lookAt(center + offset rotated by angle, center)` | show a pose in the round, legally cross the axis |
| **Zoom** | only the FOV changes | tween `FieldOfView` | flat "TV" zoom, smash zoom accent (note 17) |
| **Dolly zoom** | move and FOV in opposite directions | note 11 | vertigo, a realisation |
| **Whip pan** | very fast pan with blur | note 10 | transition, energy |
| **Handheld** | small irregular drift | low-amplitude noise on rotation (note 16) | documentary tension, aftermath |
| **Locked off** | nothing moves | constant CFrame | let the performance carry the shot |

The key distinction from Studio Mastery note 18 and the Knowledge note on dolly vs FOV: moving the camera changes parallax (how foreground and background slide), while zooming only crops. Parallax makes 3D space feel real.

Derek Lieu's freecam article adds a craft point. Digital cameras look "game-y" when they jump from still to full speed instantly, or orbit at a perfectly fixed distance while matching a runner's speed exactly, because no real camera crew can do that. Give moves **ease-in and ease-out**, limit top speed, and avoid perfectly constant orbits for "real" footage.

## Application to Smash Universe
- Each shot list line names **one primary move** (push, orbit, crane and so on) plus at most one secondary (a small FOV breathe or handheld). Avoid stacked compound moves except for one hero moment per cutscene.
- **Locked-off shots are allowed.** The owner asked for readable pacing, and a locked shot on a strong pose is the most readable thing there is.
- Use orbits of 30° to 120°. A full 360° orbit is a cliché unless the moment is a transformation showcase.
- Motivate every move. A camera that drifts with nothing happening reads as filler.

## Failure checklist
- [ ] A move starting and stopping at full speed (no easing).
- [ ] Constant-radius, constant-speed orbit that looks like a turntable.
- [ ] Zoom used where a push was intended, so the image flattens.
- [ ] Three or more moves stacked in one shot, so the viewer can't track the subject.
- [ ] Camera moves while the subject also moves fast in the same direction, so there's no apparent motion (keep relative motion).

## Sources (what was read)
- StudioBinder "Different types of camera movements": https://www.studiobinder.com/blog/different-types-of-camera-movements-in-film/ (secondary; standard move definitions).
- Derek Lieu, "How to make a freecam or marketing camera for game trailers" (2022): "less digital" camera behaviour, sensitivity, easing, unrealistic orbits: https://www.derek-lieu.com/blog/2022/11/19/how-to-make-a-freecam-or-marketing-camera-for-game-trailers (primary practitioner).
- Roblox CFrame reference (`lookAt`, `Lerp` behaviour): https://create.roblox.com/docs/reference/engine/datatypes/CFrame (official).

## Evidence limits
The mapping table is our own translation. No Studio clip was produced.

## Next exercise
Make a 12-shot "move sampler" place: one 2-second clip per move on the same dummy. Use it as SMASH's visual dictionary when the owner asks "what's a crane?".

Related: [Time-sampled camera tracks](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md) · [One-shot camera versus cutting](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/31%20One-shot%20camera%20versus%20cutting%20for%20R6%20acting.md) · [INDEX](INDEX.md)
