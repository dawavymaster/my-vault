---
title: "Acting and motion self-review rubric"
tags: [research, review, rubric, animation, acting, cutscene, claude-campaign, track-b]
date: 2026-10-25
---

# Acting and motion self-review rubric

**Purpose:** a scored rubric for reviewing an exported R6 cutscene candidate. It forces a timestamped verdict per category and separates measured facts from judgement. Use it with prompt R in the [prompt pack](38%20Claude%20animation%20acting%20and%20cutscene%20prompt%20pack.md).

## How to score

Score each line 0 (fails), 1 (partly) or 2 (passes). Give a timestamp for every 0 or 1. **Gate items (G)** must score 2, or the candidate is rejected regardless of the total. Record the review mode for each category: normal speed, slowed (state the speed and interval), single frames, or measured data.

## A. Acting (watch at normal speed, VFX off if possible)

| # | Check | Notes |
|---|---|---|
| A1 | Each beat's verb is readable without the beat sheet | [01](01%20Acting%20means%20pursuing%20an%20objective%20against%20an%20obstacle.md) |
| A2 | The obstacle is visible, and the turn is identifiable | [15](15%20Beats%20structure%20for%20a%2040-second%20hero%20cutscene.md) |
| A3 | Decisions read: the head leads, then an evaluate hold, then a commit | [02](02%20Thinking%20before%20moving%20the%20readable%20decision%20beat.md) |
| A4 | The status relationship is clear and changes at least once | [03](03%20Status%20transactions%20with%20blocky%20bodies.md) |
| A5 | The hero's signature gesture appears in the intro and the button | [04](04%20Psychological%20gesture%20and%20character%20rhythm.md) |
| A6 | One effort or choice moment, ≤3 s, with no dead hold | [05](05%20Empathy%20in%20a%2040-second%20fight%20cutscene.md) |
| A7 | Hit reactions: struck part first, direction correct, catch, register, decision | [32](32%20Receiving%20force%20as%20cinematic%20acting.md) |

## B. Posing and body mechanics (slowed and frames)

| # | Check | Notes |
|---|---|---|
| B1 | Silhouettes read at the shot camera; characters do not merge | [08](08%20Silhouette%20and%20line%20of%20action%20with%20rigid%20blocks.md) |
| B2 | No twinning in holds (≥15° offset) | [08](08%20Silhouette%20and%20line%20of%20action%20with%20rigid%20blocks.md) |
| B3 | Weight arrives over the support before a foot lifts | [09](09%20Weight%20shifts%20and%20contrapposto%20on%20R6.md) |
| B4 | Overlap cascade: parts peak on different frames; ≤1 overshoot | [11](11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md) |
| B5 (G) | Owner R6 standards: tucked crouch (hip roll ≤20°), whole-body kicks with anticipation | [owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) |
| B6 | No visible block interpenetration that staging could hide | [06](06%20Faceless%20acting%20lessons%20from%20LEGO%20and%20Minecraft.md) |

## C. Motion quality (measured where possible)

| # | Check | Measure |
|---|---|---|
| C1 (G) | Planted feet do not slide | Per-frame foot world drift <0.02 target; ≤0.05 owner limit |
| C2 (G) | No twitch | ≤1 reversal per joint per 0.5 s during holds; no competing writers |
| C3 | Holds are alive but calm | Drift amplitudes per [10](10%20Moving%20holds%20without%20twitch.md); no frozen frame >8 with nothing else moving |
| C4 | Strikes snappy, anticipation readable | Strike 3–6 frames at 30 fps (state the FPS); anticipation ≥2× the strike |
| C5 | Arcs: root and hand world paths curved | Plot or frame overlay |
| C6 | Locomotion travel matches stride | [20](20%20Foot%20planting%20and%20slide%20arithmetic.md) formula vs actual |
| C7 | Jumps: airtime consistent with height and gravity; apex key present | [24](24%20Jumps%20and%20landings%20as%20locomotion%20punctuation.md) |

## D. Cinematics

| # | Check | Notes |
|---|---|---|
| D1 | Axis respected or crossing motivated | [30](30%20Staging%20two%20characters%20axis%20distance%20and%20status.md) |
| D2 | ASL 1.5–3 s (report the value); bodies visible in exchanges | [29](29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md) |
| D3 | Cuts on action; none mid-anticipation | [29](29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md) |
| D4 | One-shot sections continuous (no teleports; camera curves smooth) | [31](31%20One-shot%20camera%20versus%20cutting%20for%20R6%20acting.md) |
| D5 | Clean end state and camera handback | [15](15%20Beats%20structure%20for%20a%2040-second%20hero%20cutscene.md) |

## E. Style and rules

| # | Check | Notes |
|---|---|---|
| E1 (G) | Gameplay animations untouched (BZ1 run exact, fliers unchanged) unless explicitly authorised | [Movement pack 322](../../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) |
| E2 (G) | VFX non-mesh except GL constructs; no translucent Flash afterimages | [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) |
| E3 | Body reads with effects off; smears ≤2 frames | [27](27%20Sakuga%20holds%20impact%20frames%20and%20smears%20translated.md) |
| E4 | Stepped/anime timing, if any, is deliberate, documented and owner-flagged | [26](26%20Stepped%20timing%20on%20twos%20and%20threes%20for%20R6.md) |
| E5 (G) | Reference packet inspected and cited with paths and times | [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) |

## Verdict format

```
Candidate: {path}  | Reviewed: {date}  | Modes: normal speed full; slowed 0.25x at {intervals}; frames at {times}; measurements {list}
Gates: B5 _, C1 _, C2 _, E1 _, E2 _, E5 _   -> PASS/REJECT
Score: A _/14  B _/12  C _/14  D _/10  E _/10   Total _/60
Top 3 defects (timestamp, symptom, stage, fix):
Not checked (and why):
```

A total score does not prove quality. It organises the review. The owner's eye is the final acceptance.

## Failure checklist

- [ ] Every 0/1 has a timestamp.
- [ ] Measured items carry numbers, not adjectives.
- [ ] Review modes are recorded.
- [ ] Unchecked items are listed.

## Sources and what was read

A synthesis of this track's notes and owner rules (see each linked note for external sources).

## Evidence limits

The rubric is untested on a real candidate, and its weights are arbitrary. Calibrate it by scoring one owner-approved and one owner-rejected cutscene and checking that the scores separate them.

## Next exercise

Score one approved and one rejected cutscene from the vault's history. If the scores do not separate clearly, adjust the categories and record why.

Related: [Track B index](INDEX.md) · [Prompt pack](38%20Claude%20animation%20acting%20and%20cutscene%20prompt%20pack.md) · [Proficiency benchmark and evidence gates](../../Directed%20Production/Eclipse%20and%20Animation/11%20Proficiency%20benchmark%20and%20evidence%20gates.md) · [Cutscene and trailer delivery review by actual export](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/12%20Cutscene%20and%20trailer%20delivery%20review%20by%20actual%20export.md)
