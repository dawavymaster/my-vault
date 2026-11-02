---
title: "Arcane hybrid lesson: body first, effects painted"
tags: [research, animation, arcane, stylisation, vfx, claude-campaign, track-b]
date: 2026-10-25
---

# Arcane hybrid lesson: body first, effects painted

**Purpose:** *Arcane* is often cited as the model for "stylised 3D". Its lesson for SMASH is about **division of labour**: 3D bodies carry the acting, and graphic or painted elements carry energy and atmosphere. That maps neatly onto R6 bodies plus non-mesh VFX.

## Mechanism (own words)

- Fortiche's head of character animation is quoted (RedShark News) as saying the characters are animated with **3D models and rigs**, while **2D animation** adds texture and effects such as smoke, water, fire and dust. Backgrounds are painted.
- Art director Julien Georgel (VFX Voice, 2025): the mixed 2D/3D workflow is unusual, so **how each element will be made is planned at the concept stage**. Smoke and fire were treated as 2D to support the look.
- Riot's Jason Chan (VFX Voice): signature props such as Vi's gauntlets and Jinx's gun were **designed before storyboarding**, and animators built combat moves around them. Designs must stay readable from the game's top-down view.
- 3DVF on the VIEW Conference 2024: season 2 used a more hybrid FX technique mixing 2D and 3D. Reusing topology and UVs across tertiary characters helped the teams.
- A secondary review says frame rates vary between Arcane's 3D and 2D elements. A blog claims twos for punch, but this is unverified.

## R6 translation

1. **Plan the medium per element at the beat-sheet stage.** For every beat write: body (R6 animation), prop (mesh), effect (non-mesh: particles, beams, trails, flipbooks), camera. This is the Georgel rule. It prevents Claude from hiding weak animation under effects, because the body's job is defined separately.
2. **Signature props first, choreography second.** Before blocking a hero's cutscene, list the props and powers (Cap's shield, Batman's grapple, GL constructs) and design moves *around* them. GL constructs are the owner-approved mesh exception for effects.
3. **Painted-look effects = flipbooks.** Arcane's 2D smoke/fire layer corresponds to flipbook ParticleEmitters in Roblox (non-mesh). Hand-drawn-looking flipbooks on 3D bodies are the closest analogue. Mind Roblox texture moderation rules (no text with links and similar).
4. **Different rates for different layers.** Effects may run on stepped flipbook frames (8–12 fps flipbook) while the body runs smoothly. That gives a hybrid look *without* stepping the body, which avoids the "laggy" risk (see [stepped timing](26%20Stepped%20timing%20on%20twos%20and%20threes%20for%20R6.md)).
5. **Readability from the game camera.** Chan's top-down readability rule equals SMASH's requirement that cutscene poses and effects read at game camera distance and at owner-review resolution.

## Failure checklist

- [ ] Every beat has a stated medium per element (body / prop / effect / camera).
- [ ] Props and powers were listed before choreography.
- [ ] Effects are non-mesh, except GL constructs.
- [ ] The body reads with effects removed.
- [ ] A stepped look, if used, lives in the effect layer (flipbooks), not in the gameplay body.

## Sources and what was read

- VFX Voice, "Riot Games and Fortiche get revolutionary with Arcane season 2" (2025): https://vfxvoice.com/riot-games-and-fortiche-get-revolutionary-with-arcane-season-2/. Fetched.
- 3DVF, Fortiche at VIEW Conference: https://3dvf.com/en/fortiche-production-shares-the-secrets-behind-arcane-season-2-at-view-conference/. Fetched.
- RedShark News, Arcane pipeline: https://redsharknews.com/why-netflixs-arcane-looks-so-good-how-fortiche-ramped-up-the-animation-pipeline. Search summary (quote attribution via search).
- Netflix Tudum Arcane S2 behind the scenes: https://netflix.com/tudum/features/arcane-season-two-behind-the-scenes. Search summary.

## Evidence limits

No Arcane footage was viewed. Frame-rate claims for Arcane are unverified, so this note does not rely on them. The R6 mapping is original.

## Next exercise

For one queued cutscene, write the per-beat medium table before blocking anything. After the first export, check whether any beat's readability depends on an effect, and fix the body first.

Related: [Track B index](INDEX.md) · [Sakuga translated](27%20Sakuga%20holds%20impact%20frames%20and%20smears%20translated.md) · [Direct nonmesh VFX around the body performance](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md) · [Set props and VFX as directed performers](../../../01%20Cutscenes/Directed%20Production/Direction%20and%20Trailers/05%20Set%20props%20and%20VFX%20as%20directed%20performers.md)
