---
title: Anticipation inside a responsive move
tags: [research, animation, r6, anticipation, game-feel, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Anticipation inside a responsive move

**Purpose:** give R6 strikes visible anticipation (the owner's kick standard requires it) without making player inputs feel delayed.

## Mechanism

Film animation can spend as long as it likes on anticipation. A game cannot: input-to-effect delay is felt as lag. Jonathan Cooper's *Game Anim* framework, as summarised on gameanim.com, puts **Response** under the first fundamental, **Feel**. Secondary summaries of the book quote the mantra "gameplay wins". Professional combat solves the conflict three ways:

1. **Small, fast anticipation for player pokes.** Published jabs start in 2–4 frames (Smash, SF) and about 10 in Tekken. There is no time for a wind-up, so anticipation becomes a 1–3-frame *counter-movement*: a shoulder dip or torso counter-turn of a few degrees.
2. **Long, readable anticipation where the reaction is the point.** For heavies, enemy attacks and supers, the telegraph lets the opponent respond. Smash's forward smash has 15 frames of startup. God of War's combat talk describes attack indicators and enemy aggression tokens so off-screen threats can be read.
3. **Moving anticipation into the previous action.** The tail of the last move (or of the guard idle) already holds the loaded pose. The new input then starts at "release". Morimasa Sato's comment in the PlayStation Blog roundup frames close combat as tension built through motion and foreshadowing, then released on impact.

Community feedback on a first Moon Animator punch adds a useful negative: a reviewer found the wind-up "very erratic" and noted it carried as much force as the punch itself. Anticipation should be *smaller in amplitude and slower* than the release, and point opposite to it.

## R6 translation

| Move class | Anticipation length at 60 fps | Amplitude on R6 | Where it lives |
|---|---|---|---|
| M1 jab | 2–4 f | Torso yaw counter 5–10°, striking shoulder back 10–20°, root drop 0.05 | Startup |
| M1 finisher / heavy punch | 9–18 f (0.15–0.3 s) | Torso yaw away 35–60°, arm pitch −30 to −60 (behind), root drop 0.2–0.35, weight onto the rear leg | Startup (gameplay-approved length only) |
| Kick (owner standard) | 9–18 f | Root yaw or torso pitch change ≥15° within −0.3 s of the strike, kicking leg chambered (hip pitch +40 to +70), arms loaded opposite | Startup |
| Ability / G move | per design | Full-body coil plus a non-mesh charge layer at the origin | Startup; the VFX begins where the body gathers force |
| Cinematic | as directed | Can include a held "tame" pose (anime-style hold) of 6–20 f | Shot timing |

**Opposite-direction rule:** anticipation moves the *lead mass* opposite to the strike:

- a straight punch: the torso yaws away and the root shifts back;
- an overhead slam: the root rises and the torso pitches back;
- a sweep: the root drops.

**Amplitude ratio:** anticipation is about 30–50% of the release angle and takes 1.5–3× longer per degree. A 60° unwind preceded by a 25° counter over 6 frames reads as loaded. A 60° counter over 2 frames reads as a twitch.

## Failure checklist

- [ ] Wind-up uses Back/Elastic easing that overshoots, producing an erratic preparation (community lead).
- [ ] Anticipation as large and fast as the strike.
- [ ] A player M1 has more than about 6 frames of visible startup without design approval.
- [ ] Anticipation only in the arm; the torso and root are static (the owner's "leg raise" kick failure, applied to punches).
- [ ] Anticipation direction is the same as the strike (no contrast).

## Sources and what was read

- [gameanim.com, five fundamentals](https://www.gameanim.com/?p=52801): read the list (Feel → Response, Inertia & Momentum, Visual Feedback). The page itself does not explain the trade-off.
- [PlayStation Blog roundup on God of War combat](https://blog.playstation.com/?p=370399): read the developer quotes, including Sato on tension and release.
- [God of War, Evolving Combat, GDC 2019 summary](https://videohighlight.com/v/hE5tWF-Ou2k): a third-party summary with timestamps on off-screen indicators and aggression tokens. The talk itself was not watched.
- [DevForum, first punch critique](https://devforum.roblox.com/t/starting-my-animating-journey-1/998241): a community lead on erratic Back-eased wind-ups.
- Frame values from [note 02](02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md).
- Owner kick standard (vault).

## Evidence limits and next exercise

The amplitude and length ratios are original proposals for testing. **Exercise:** author three versions of one punch with identical contact frames: counter-movement 2 f / 10°, 4 f / 20° and 6 f / 30°. View them at normal speed from the gameplay camera and note which reads as "loaded" without feeling late.

Related: [Index](INDEX.md) · [Startup active recovery](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md) · [Easing and spacing](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) · [Weight shift](13%20Weight%20shift%20over%20the%20support%20foot.md) · [Owner kick standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
