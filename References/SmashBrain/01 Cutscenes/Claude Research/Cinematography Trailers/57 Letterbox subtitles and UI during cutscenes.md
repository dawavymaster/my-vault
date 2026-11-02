---
title: "Letterbox subtitles and UI during cutscenes"
tags: [research, roblox, ui, letterbox, subtitles, claude-campaign, track-j]
date: 2026-10-25
---

# Letterbox subtitles and UI during cutscenes

**Purpose:** specify the letterbox bars, subtitles and HUD behaviour around SMASH cutscenes in line with owner rules, including the exact bar sizes for common aspect ratios.

## Owner rules (vault)
- 2026-10-11: cutscene subtitles are **plain white text**, and cutscenes get **movie-style black letterbox bars**.
- 2026-10-12: own voice lines are subtitled bottom-right in gameplay, and other players' lines are audible nearby.
- UI must not use the "AI look" (thin outlined rounded frames, glints).

## Letterbox geometry (computed)
On a 16:9 screen, bars for a target cinematic ratio R cover `(1 − (16/9)/R) / 2` of the height **each**:

| Target ratio | Each bar (% of screen height) | Feel |
|---|---|---|
| 2.39:1 (scope) | 12.8% | strong "movie" |
| 2.0:1 | 5.6% | light, modern |
| 1.85:1 | 2.0% | barely visible |

On a wider phone (19.5:9 ≈ 2.17:1), 2.39 bars are only about 4.7% each, and a 2.0 target needs no bars at all. Compute bars from the actual `ViewportSize` and add them only if the screen is narrower than the target.

**Recommendation:** target **2.2:1** as a compromise (about 9.6% per bar on 16:9). Bars animate in over 0.25 s with Quad Out at activation, and out over 0.3 s during the final hold (note 30), timed so gameplay HUD returns *after* the bars leave.

**Framing consequence:** the composition must keep subjects inside the unbarred area. Treat bar areas like the "bottom strip" of thumbnails: nothing essential goes there. Action-safe framing (Knowledge note) applies to the *inner* frame.

## Subtitles
- White, no box, with a subtle dark stroke for legibility over bright VFX. Owner said "plain white", so keep any stroke minimal.
- **Inside the lower bar** where bars exist (cinema convention), which keeps subtitles off the action. Otherwise in the lower safe area.
- Each line visible for at least `0.4 s + 0.06 s × characters`, and never across a hard location cut if avoidable.
- Text must pass moderation-safe wording (owner removed a Wolverine line in 2026-10-12).

## HUD and other UI
- Hide the gameplay HUD (health, cards, crosshair) during the cinematic. Hit feedback (HitFeedback198) already suppresses itself during cinematics, so reuse that flag.
- Keep a **skip indicator off** unless the owner requests skipping (it isn't in owner rules).
- The Core UI top bar can't always be hidden by experiences. Accept it, and keep the composition clear of the top-left.

## Failure checklist
- [ ] Bars hard-coded for 16:9, so phones get wrong bars.
- [ ] Subjects or subtitles under the bars.
- [ ] Bars snap in or out instantly (jarring) or linger after handback.
- [ ] Subtitles over the busiest VFX area.
- [ ] HUD reappearing before bars leave.

## Sources (what was read)
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (letterbox, white subtitles, voice-line rules), [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md) (HitFeedback198 suppression during cinematics).
- Roblox Camera `ViewportSize` (read-only, not replicated): https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- Bar percentages computed locally.

## Evidence limits
The 2.2:1 recommendation and the subtitle timing formula are proposals.

## Next exercise
Mock the 2.2:1 bars and a two-line subtitle in Figma at 1920×1080 and at 2532×1170 (a phone), and confirm that the subject-safe area works for both.

Related: [Action-safe framing across viewport shapes](../../Development%20Studies/Cinematography/Action-safe%20framing%20across%20viewport%20shapes.md) · [Aspect ratio and phone framing](58%20Aspect%20ratio%20and%20phone%20framing%20safety.md) · [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [INDEX](INDEX.md)
