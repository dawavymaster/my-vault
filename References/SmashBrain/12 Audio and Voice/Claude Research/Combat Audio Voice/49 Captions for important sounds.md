---
title: Captions for important sounds
tags: [research, audio, accessibility, captions, ui]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Captions for important sounds

**Purpose:** make sure no game-critical information in SMASH is carried by sound alone, for deaf and hard-of-hearing players and for the many players who play muted.

## Mechanism
XAG 104 distinguishes **subtitles** (speech) from **captions** (all important audio, including sound effects and music cues), and asks for spatial indicators such as arrows when the source is off-screen. Its examples: Gears 5 captions "music intensifies" because the music change signals danger; Minecraft Java shows "footsteps" with left/right arrows; Far Cry New Dawn shows an explosion icon with direction. The Game Accessibility Guidelines state the core rule: ensure no essential information is conveyed by sounds alone. Roblox audiences include many players with sound off (school, public places), so this helps more than deaf players.

## Application to Smash Universe
SMASH's fast combat cannot caption every hit, and the owner's style rejects comic onomatopoeia overlays in cutscenes. So focus on the few cues that carry decisions:

| Audio cue | Visual equivalent | Status |
|---|---|---|
| Enemy G activation off-screen | edge-of-screen directional marker (small, Inked Steel style) | proposal |
| Charged attack telegraph behind you | directional edge pulse | proposal |
| Round countdown ticks | countdown number (already visual) | exists |
| Voice lines (own) | subtitles bottom-right | exists |
| Others' voice lines | none needed (flavour) | fine |
| Parry success | visual flash already in VFX | check |

Rules:
- Visual equivalents are small and directional, never comic text in gameplay unless the owner approves.
- Offer a "Sound indicators" toggle (off by default to protect the clean HUD; owner decision).
- The existing `ReducedFlashes`/`HitFlash` settings must not remove the visual equivalent of a critical cue.

## Failure checklist
- [ ] A dangerous attack with only an audio warning.
- [ ] Directional indicators that clutter the HUD in every fight.
- [ ] Captions that duplicate obvious on-screen action.
- [ ] Accessibility setting that hides threat visuals.

## Sources
- [Xbox Accessibility Guideline 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104): read in full (captions vs subtitles, directional examples).
- [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-that-subtitlescaptions-are-cut-down-to-and-presented-at-an-appropriate-words-per-minute-for-the-target-age-group/): read via fetch summary; resource list on XAG page links "Ensure no essential information is conveyed by sounds alone".
- Vault: Battle Beast 324 brief (no onomatopoeia overlays), [Accessibility choices before overload](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Accessibility%20choices%20before%20overload.md).

## Evidence limits
Proposals only; the existing HUD was not inspected.

## Next exercise
List every move whose counterplay depends on hearing it (telegraph family in [21](21%20Threat%20telegraph%20cues.md)) and check if its VFX already reads from behind the camera.

Related: [Index](INDEX.md) · [48 Subtitles](48%20Subtitles%20for%20voice%20lines.md) · [21 Threat telegraph cues](21%20Threat%20telegraph%20cues.md) · [UI style guide](../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md)
