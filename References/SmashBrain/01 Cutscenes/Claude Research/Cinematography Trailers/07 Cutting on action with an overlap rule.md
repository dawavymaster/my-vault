---
title: "Cutting on action with an overlap rule"
tags: [research, cinematography, editing, cut-on-action, claude-campaign, track-j]
date: 2026-10-25
---

# Cutting on action with an overlap rule

**Purpose:** make cuts inside a fight invisible and energetic by placing them mid-motion, with a concrete frame rule SMASH can implement.

## Mechanism (own words)

The eye follows movement. If a cut lands while a punch is travelling, the viewer's attention is carried by the motion and the cut barely registers. If a cut lands on a still pose, the change of angle is noticed. Editors therefore cut **during** an action, usually just after it starts and before the contact, and continue it in the next shot.

Three refinements matter for a runtime cutscene:
1. **Overlap, don't gap.** Repeating 2 to 4 frames of the motion across the cut reads smoother than an exact match, because perception "loses" a few frames at a cut. Skipping frames makes the action jump. A deliberately larger repeat (showing the same impact twice from two angles) is a stylised anime and Hong Kong action device, and it should look intentional.
2. **Never cut on the contact frame itself.** Show the contact in one shot. The receiving shot can start one or two frames after contact on the victim's reaction (Studio Mastery note 06: the receiver completes the explanation).
3. **Keep eye trace.** Where the motion leaves the frame in shot A, put the next point of interest in shot B (Murch's eye-trace criterion, note 13).

## Application to Smash Universe

A frame rule for the director modules (at a 60 fps timeline):
- Cut point = action start + 25 to 60% of the anticipation-to-contact interval.
- Shot B starts at the cut point minus 2 frames (a 33 ms overlap) unless the cut is an impact-frame transition.
- Contact must be on screen ≥ 3 frames in a single shot before any cut.
- After contact, hold ≥ 6 frames (100 ms) on the receiver or a wide before the next cut, so the hit registers. This matches the owner's "snappy 4 to 8 frame strikes" and still gives each one a beat.

Engine note: if the hero's animation track and the camera track are on separate clocks, the overlap must be computed against the animation's `TimePosition`, not a guessed `task.wait` (note 49).

## Failure checklist
- [ ] A cut lands on the frame of contact, so the hit disappears between shots.
- [ ] A cut lands on a static pose with no motion to carry it, which looks like a jump.
- [ ] Frames skipped across the cut, so the fist teleports.
- [ ] Every punch repeated across a cut, which wears out the device.
- [ ] Shot B's subject is somewhere other than where the eye was led.

## Sources (what was read)
- StudioBinder "What is a film cut": cut types, including cutting on action and match cuts: https://www.studiobinder.com/blog/what-is-a-film-cut-definition/ (secondary).
- Murch's rule of six summaries (emotion, story, rhythm, eye trace, 2D plane, 3D space): UT Austin RTF wiki https://wikis.utexas.edu/display/rtf318/Murch%27s+Rule+of+Six and No Film School https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch (secondary; the book itself was not read).
- The overlap-frame numbers are SMASH proposals derived from common editing practice, not a cited standard.

## Evidence limits
The 2 to 4 frame overlap is a working editor's rule of thumb, stated here without a primary citation. Test it.

## Next exercise
Edit the same punch three ways: an exact match cut, a 2-frame overlap and a 3-frame gap. Ask a viewer which is smoothest, then lock the rule.

Related: [Matching action across cuts without hiding the hit](../../Development%20Studies/Cinematography/Matching%20action%20across%20cuts%20without%20hiding%20the%20hit.md) · [Murch rule of six](13%20Murch%20rule%20of%20six%20for%20cutscene%20edits.md) · [The receiver completes the strike](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/71%20The%20receiver%20completes%20the%20visual%20explanation%20of%20a%20strike.md) · [INDEX](INDEX.md)
