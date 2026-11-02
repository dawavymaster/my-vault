---
title: "Impact frames measured and translated"
tags: [research, cinematography, anime, impact-frames, claude-campaign, track-j]
date: 2026-10-25
---

# Impact frames measured and translated

**Purpose:** pin down what an anime "impact frame" is, how long it lasts in real references, and how SMASH can use it with non-mesh tools without blinding players or hiding the hit.

## Mechanism (own words)

An impact frame is a specially drawn frame (or a few) shown for a split second at a big contact. It usually swaps the palette to stark black, white or inverted tones, simplifies the image into silhouettes and radiating shapes, and then snaps back. Sakugabooru's wiki tag defines them as special frames that appear for a split second to make an impact more pronounced. Know Your Meme traces that tag description to 2013, and to 1990s TV anime usage, crediting Yutaka Nakamura's work among early mainstream uses (popular-culture source, a lead only).

**What the measurements show** (frames inspected from vault copies):
- *Impact frames reel* (`90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/CtO_XE2Nrho/reference.mp4`, 2D animation): from about 15.2 s, single frames of 0.05 s alternate: blade close-up, white starburst, inverted hatch, white, back to colour. Each burst is about 3 to 8 frames, then colour shots resume. The *contact* is drawn as a silhouette inside a star-shaped white burst with radial lines.
- *Sukuna showcase* (Roblox): from 2.77 to 4.77 s the image alternates between inverted white-silhouette frames with red slash lines on black and normal frames, each 0.05 to 0.30 s. That's about 2 seconds of impact-frame language standing in for a flurry of slashes. It ends in a 0.23 s whiteout.
- *Saber Morgan showcase* (Roblox): pure black-and-white silhouette frames at 20.90 s and 29.03 to 29.18 s, each 0.05 to 0.07 s.

So in practice: **1 to 3 frames per impact frame, grouped in bursts, aligned to contacts.**

## Translation to Smash Universe (non-mesh, owner-safe)

Owner rules: no blinding white or heavy bloom; nothing blocks the screen; VFX colour matches the element.

| Element | Recipe |
|---|---|
| Palette swap | A ColorCorrectionEffect (local, created for the cutscene): Saturation −1, Contrast +0.6 to +1, optionally TintColor in the hero's element colour (Atrocitus red, Lantern green). Duration 2 to 4 frames. Avoid Brightness above +0.3 (no white-out). |
| Silhouette | For 2 frames, set a Highlight on the hero and victim with FillColor black and FillTransparency 0, or white with an element-coloured outline. This keeps both bodies readable as shapes. |
| Radial burst | One camera-facing flipbook or ParticleEmitter burst at the contact point (a starburst in the element colour), 3 to 6 frames, non-mesh. |
| Rhythm | Use them only on the 1 to 3 biggest contacts of a 40-second cutscene, plus one burst in the finisher. |

Pair impact frames with hitstop (note 19). The world freezes while the palette flips, then everything snaps back with shake.

## Failure checklist
- [ ] Full-white frames over 2 frames long (owner: no blinding white). Prefer inverted or tinted.
- [ ] Impact frames on every hit, so they become flicker. Flag photosensitivity risk if flashes exceed about 3 per second.
- [ ] The silhouette hides *which* body is which (give the victim a different outline colour).
- [ ] Effects left on after the burst (ColorCorrection not destroyed).
- [ ] Impact frames hide a missing contact pose. The underlying pose must still make contact.

## Sources (what was read)
- Sakugabooru wiki "impact_frames" tag text (one-line definition): https://www.sakugabooru.com/wiki/show?title=impact_frames (community wiki).
- Know Your Meme "Impact frames" (history lead, popular culture): https://knowyourmeme.com/memes/cultures/impact-frames
- Measured vault media as listed. Contact sheets saved: [Impact frames reel](Media/Impact%20frames%20reel%20shot%20sheet.jpg), [Sukuna showcase](Media/Roblox%20Sukuna%20showcase%20shot%20sheet.jpg).

## Evidence limits
Sampled frames only, no continuous viewing. The Highlight and ColorCorrection recipe is a proposal and hasn't been run. The photosensitivity threshold is a general accessibility caution, not checked against a Roblox policy page.

## Next exercise
Build a 3-frame impact burst on one SMASH heavy hit in a test copy. Capture at 60 fps and check that the frames really appear (Roblox may drop very short effects at low frame rates).

![Sukuna showcase sheet](Media/Roblox%20Sukuna%20showcase%20shot%20sheet.jpg)

Related: [Track D: anime impact frames and screen punctuation](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/09%20Anime%20impact%20frames%20and%20screen%20punctuation.md) (VFX-side recipe; this note adds measured durations) · [Sakuga holds, impact frames and smears](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/27%20Sakuga%20holds%20impact%20frames%20and%20smears%20translated.md) · [Hitstop freeze](19%20Hitstop%20freeze%20and%20held%20camera%20frames.md) · [Flash frames and whiteouts](21%20Flash%20frames%20and%20whiteouts%20on%20a%20budget.md) · [INDEX](INDEX.md)
