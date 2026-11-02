---
title: "Aspect ratio and phone framing safety"
tags: [research, roblox, camera, mobile, aspect-ratio, claude-campaign, track-j]
date: 2026-10-25
---

# Aspect ratio and phone framing safety

**Purpose:** numbers for how much more or less a SMASH cutscene shows on tablets, PCs and phones, because Roblox keeps the **vertical** FOV constant by default, and rules to keep compositions safe across them.

## Mechanism (own words)

With `FieldOfViewMode = Vertical` (the default), the vertical angle is fixed and the horizontal angle grows with screen width: `hFOV = 2·atan(tan(vFOV/2) × aspect)`.

| vFOV | 4:3 (iPad) | 16:9 (PC, TV) | 19.5:9 (modern phone) | 21:9 (ultrawide) | 9:16 (portrait) |
|---|---|---|---|---|---|
| 70 | 86.1° | 102.4° | 113.2° | 117.1° | 43.0° |
| 50 | 63.7° | 79.3° | 90.6° | 94.8° | 29.4° |
| 35 | 45.6° | 58.5° | 68.7° | 72.7° | 20.1° |
| 20 | 26.5° | 34.8° | 41.8° | 44.7° | 11.3° |

Concrete example: a **full shot at FOV 70** (camera 4.4 studs away) shows a frame **8.2 studs wide on 4:3, 11.0 on 16:9 and 13.4 on 19.5:9**. A victim placed 5 studs to the side of the hero is in frame on a phone and a PC but *cut off on an iPad*.

Consequences:
- **Wider screens see more at the sides.** Set dressing must extend further, and unbuilt edges of remote sets show on phones and ultrawides.
- **Narrower screens (4:3 tablets) crop the sides.** Two-shots with fighters at the edges break.
- **The FOV doc warns** that FOV covers the full screen, which may be occluded by notches or cutouts on some devices (`ViewportSize` notes).
- Alternatives: `FieldOfViewMode.MaxAxis` keeps the *longer* axis constant, so wide screens no longer gain extra width, but tall or portrait screens change instead. Switching modes for cutscenes only is possible but changes framing logic. Test before adopting.

## Rules for SMASH compositions
1. **Compose for 4:3 inside 16:9.** Keep both fighters and key action inside the central 75% of 16:9 width (≈ the 4:3 area).
2. **Build sets for 21:9.** Dress remote sets and backgrounds wide enough for the ultrawide frustum.
3. **Letterbox from the real viewport** (note 57).
4. **Check with a frustum test:** for each shot, project both fighters' bounding boxes with `WorldToViewportPoint` at 4:3 and 21:9 widths, and require them inside the frame.

## Failure checklist
- [ ] A two-shot with the victim at the 16:9 edge (lost on iPad).
- [ ] Remote set edges visible on phones and ultrawides.
- [ ] Letterbox computed for 16:9 only.
- [ ] Subtitles or bars under a notch area.

## Sources (what was read)
- Roblox `Camera.yaml` (FieldOfView vertical with uniform scaling by aspect; note on notches and cutouts) and `FieldOfViewMode.yaml` (Vertical default, Diagonal, MaxAxis behaviours) (official creator-docs source).
- Angles computed locally.

## Evidence limits
How Roblox treats notches and safe areas in the viewport wasn't tested. The device aspect list is generic.

## Next exercise
In Studio's device emulator, preview one cutscene shot at iPad (4:3), PC (16:9) and phone (19.5:9) and capture all three. Confirm rule 1 holds.

Related: [Action-safe framing across viewport shapes](../../Development%20Studies/Cinematography/Action-safe%20framing%20across%20viewport%20shapes.md) · [Letterbox and subtitles](57%20Letterbox%20subtitles%20and%20UI%20during%20cutscenes.md) · [Roblox FOV as a lens kit](02%20Roblox%20FOV%20as%20a%20lens%20kit.md) · [INDEX](INDEX.md)
