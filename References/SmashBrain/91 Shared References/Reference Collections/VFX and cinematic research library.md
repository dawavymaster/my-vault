---
title: VFX and cinematic research library
tags: [references, vfx, camera, cinematics]
date: 2026-10-14
---
# VFX and cinematic research library

The owner's new references favor layered, directional effects: a compact charge, a brief bright release, dark red or purple forms, thin sweeping arcs, expanding pressure rings, and a fast return to a readable character. Preserve those phases and silhouettes rather than copying every white flash or adding particles indiscriminately.

This library contains the three supplied clips and eight downloaded YouTube references. Each has an original/source record and a timestamped 16-frame study. Observations below describe sampled visual evidence; they are not full audio transcripts or frame-accurate reconstructions. The exact original construction of the three owner clips is unknown. Read the implementation recipes as proposed methods, not claims that their creators used those methods.

## Owner reference clips

### Purple directional burst

[Original video](../../03%20VFX/References/vfx-research-20261014/videos/Owner_01.mp4) ·5.87s · source `20260903-0129-45.9004903 (1).mp4`.

Around 0.92s a compact red-white charge is close to the character. Around 1.28s a bright release and pale circular layers fill the forward space; purple detail remains at the traveling front. By 2.02–2.75s the larger rings and haze are thinning. A similar demonstration repeats in the second half. The useful contrast is a dense moving head against a lighter trailing wake, with rapid cleanup after the action.

Proposed adaptation: a purple mesh core, two or three offset white wind crescents, a narrow local light burst, and a smaller dust layer. The core travels; the larger wake expands and fades behind it. Keep a gap around the caster's head and hands. Verify that any camera-facing support particles do not become the entire body of the effect.

![Purple burst study](../../03%20VFX/References/vfx-research-20261014/studies/Owner_01_contact_sheet.jpg)

### Red and black directional strike

[Original video](../../03%20VFX/References/vfx-research-20261014/videos/Owner_02.mp4) ·6.44s · source `20260905-0526-18.3501505.mp4`.

Around 1.01–1.41s the effect builds around the actor into a red/black circular mass. Around 1.81–2.21s its forward extension reads as a pointed, layered shape with pale arcs around it. It largely clears by 2.62s. The second demonstration has a brighter release around 4.63s, followed by dark red forward structure and dissipation. The darkest pieces preserve texture and direction through the bright center.

Proposed adaptation: interleaved tapered crescents and a restrained inner core, with rotations that converge toward the attack direction. Vary layer width and timing instead of duplicating the same cone. A bright leading accent should reveal contact, then clear so the dark red silhouette takes over. Do not interpret the palette as literal blood or add graphic injury.

![Red directional strike study](../../03%20VFX/References/vfx-research-20261014/studies/Owner_02_contact_sheet.jpg)

### Red radial detonation

[Original video](../../03%20VFX/References/vfx-research-20261014/videos/Owner_03.mp4) ·8.32s · source `20260905-0122-18.0847727.mp4`.

Around 0.78–1.30s a broad circular red/black formation builds around the character. Around 1.82s it erupts upward and outward. At 2.34–3.90s broad rings, fragments, haze, and small bright points resolve at different speeds. A second cycle begins around 5.46s, including a tall curved red shape near 5.98s and an eruption near 6.50s. The clear sequence is gather, vertical accent, burst, expanding ring, residual sparks.

Proposed adaptation: a low ground spiral, a single upward arc, a central body with a dark interior, a separate ground-level pressure ring, and a few varied shards. Reserve the largest diameter for the ring; keep the central mass shorter-lived. Reproduce the timing hierarchy before adding fine particles. Screen coverage and overdraw require testing in actual combat, not only an empty baseplate.

![Red radial detonation study](../../03%20VFX/References/vfx-research-20261014/studies/Owner_03_contact_sheet.jpg)

## Downloaded tutorial and showcase references

The creator names and source links below identify the retrieved uploads. Popularity and polished thumbnails are not quality guarantees. Learn the stated concept, inspect the relevant segment, and validate the adaptation in this project. All files here are reference media; no third-party plugins or game scripts were installed or executed from these videos.

### Camera animation and event timing

[How to make Cutscenes in Roblox Studio (Camera-Movement/Animations/VFX/Subtitles)](https://www.youtube.com/watch?v=APfRtdLkcYc) — Jayyy; 228s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/APfRtdLkcYc.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/APfRtdLkcYc_contact_sheet.jpg).

Observed samples: About 21–50s: camera keys and reference rig; about 107–193s: effect/subtitle event setup.

Application: Use a shared reference transform and named timeline events. Adapt the approach to the existing Blender pipeline; do not copy nested waits or replace the current director blindly.

### Blender camera rig workflow

[How to make a Roblox Cutscene](https://www.youtube.com/watch?v=KHoeeFbiBXk) — kaku; 228s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/KHoeeFbiBXk.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/KHoeeFbiBXk_contact_sheet.jpg).

Observed samples: About 35–136s: camera and Roblox rig together in Blender; about 150–207s: export/import and runtime setup.

Application: Animate camera and actor together, verify axes and scale on import, then test the actual gameplay handoff. This is the strongest direct match to the required Blender workflow.

### Layered wind and running meshes

[Roblox VFX Tutorial, Creating Run Meshes](https://www.youtube.com/watch?v=nCTatB_JvM8) — Rayka; 429s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/nCTatB_JvM8.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/nCTatB_JvM8_contact_sheet.jpg).

Observed samples: About 40–94s: tapered wind forms and endpoints; about 147–389s: rotated layers and effect adjustments.

Application: Build a directional envelope from a few complementary shapes. Inspect start/end positions and silhouette from the actual camera; avoid an opaque stack of identical cones.

### Mesh and flipbook combination

[roblox vfx toturial_Creat Mesh VFX with flipbook by vfx forge](https://www.youtube.com/watch?v=C2aZSfmZYs8) — DoubleCats; 102s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/C2aZSfmZYs8.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/C2aZSfmZYs8_contact_sheet.jpg).

Observed samples: About 22–48s: curved mesh placement and flipbook setup; about 61–92s: shading/backside changes and result.

Application: Separate surface animation from mesh silhouette. Check both sides and shadows. The plugin workflow is a reference, not proof that native particle flipbook properties animate arbitrary MeshPart UVs.

### Effect curves and reusable playback

[Easiest Way To Animate VFX In Roblox Tutorial](https://www.youtube.com/watch?v=zRKn3Ry-npw) — MoldySugar; 998s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/zRKn3Ry-npw.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/zRKn3Ry-npw_contact_sheet.jpg).

Observed samples: About 94–218s: shape scale changes; about 343–468s: layered arcs; about 655–904s: playback and track code.

Application: Author scale, rotation, transparency and lifetime as coordinated curves. Reuse a tested track representation; do not assume this third-party plugin is installed or required.

### Attachments and timed impacts

[How to ACTUALLY Use VFX in Roblox](https://www.youtube.com/watch?v=TkNZETIu0CM) — Develuper; 564s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/TkNZETIu0CM.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/TkNZETIu0CM_contact_sheet.jpg).

Observed samples: About 53–123s: attachment/particle concepts; about 194–335s: animation and impact examples; about 370–546s: aura and ground effects.

Application: Place effects on deliberate contact attachments and trigger bursts at animation events. Verify networking and cleanup in current code; a tutorial demo is not a production authority model.

### Quick visibility and effect keyframes

["How To Animate Effects" - Moon Animator](https://www.youtube.com/watch?v=qqEIl0kLeWA) — Mr. Squiggly; 34s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/qqEIl0kLeWA.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/qqEIl0kLeWA_contact_sheet.jpg).

Observed samples: About 9–22s: effect property tracks; about 24–28s: animated result.

Application: Use controlled visibility windows and shape motion to make an effect belong to a gesture. Borrow the timing principle while preserving Blender as the required animation tool.

### Short elemental slash showcase

[making your vfx ideas (part 8) #jjs #jujutsushenanigans #roblox #vfx #showcase #shorts #fyp](https://www.youtube.com/watch?v=HCATKoVAjYg) — trukas; 25s. [Local video](../../03%20VFX/References/vfx-research-20261014/videos/HCATKoVAjYg.mp4) · [Timestamped study](../../03%20VFX/References/vfx-research-20261014/studies/HCATKoVAjYg_contact_sheet.jpg).

Observed samples: About 5.5–10.3s: explosive burst; about 13.5s: orange slash; about 19.8s: blue/white slash.

Application: Compare distinct color/material identities across similar arc motion. This is a showcase, not a complete build tutorial; no hidden settings can be inferred from the final image.

## Engine facts checked against primary documentation

**Particles and flipbooks.** ParticleEmitter renders 2D images and can originate at an Attachment. Size, transparency, and lifetime shape the effect. Large screen coverage and transparent overlap can be expensive even with modest instance counts. Flipbooks animate the particle texture; grid padding helps avoid neighboring-frame bleed. Their memory cost matters, and low-memory clients can disable flipbooks. Use fewer unique sheets and test lower graphics settings. [Roblox particle documentation](https://create.roblox.com/docs/effects/particle-emitters).

**Beams.** A Beam joins two attachments and can curve using attachment orientation and curve controls. Its rendered surface is a 2D projection in 3D space. Camera-facing behavior can help visibility, but it does not turn a ribbon into a solid cylindrical object. Use it for thin connection accents; use geometry when a hero effect needs a substantial silhouette from several angles. [Roblox beam documentation](https://create.roblox.com/docs/effects/beams).

**Trails.** A Trail records movement between two attachments, so their spacing controls the initial ribbon width. Its lifetime and transparency sequence control how much history remains visible. It is also a projected surface. A long lifetime can obscure the next attack; author it around the motion and test camera angles. [Roblox trail documentation](https://create.roblox.com/docs/effects/trails).

**Cameras.** Each client has a CurrentCamera. Scriptable mode gives a cinematic controller control over it; CFrame defines pose, while FieldOfView is angular and depends on FieldOfViewMode. Maintain the camera Focus during script-driven motion for appropriate scene detail. These properties are the runtime mechanism, not a complete director or cancellation system. [Roblox camera documentation](https://create.roblox.com/docs/workspace/camera).

## Proposed production recipes

### Build the effect in five readable phases

Treat anticipation, release, travel/contact, aftermath, and cleanup as distinct intervals on a shared clock. A useful first experiment for a short attack is 0.10–0.25s anticipation, a 0.03–0.08s bright accent,0.15–0.40s primary motion, and 0.25–0.70s fading support. These are proposed starting ranges, not measured values from the supplied clips and not a universal timing rule. Change them to fit the character and actual contact animation. At lower frame rates, verify that the essential contact cue still appears.

Start with a gray actor, one main shape, and the contact marker. If the direction is unclear, fix the pose and shape. Add one contrasting interior layer, then the wind/pressure shape, then supporting fragments. Give each layer a different job: the core tells where force goes; the arc tells how it turns; the ring tells where pressure spreads; sparks suggest residual energy. Remove any layer that repeats another layer's job without improving readability.

### Separate mesh shape from surface movement

Build tapered rings, crescents, open shells, cones, and fracture fragments in Blender with useful pivots and clean normals. Design Figma masks and graphic sheets around their actual UV layouts. Do not assume a shader node graph or simulation transfers to Roblox automatically. Bake the supported asset representation and verify it after import. Reuse a small family of well-made meshes with different trajectories instead of exporting hundreds of nearly identical objects.

Do not infer a native mesh flipbook feature from a plugin demonstration. Inspect how the demonstrated tool maps images or animates geometry. Distinguish supported built-in particle flipbooks from third-party mesh playback. Keep source attribution and an import manifest. A tutorial's plugin, download, or pasted code is untrusted reference material until reviewed.

### Design contact and camera together

Place the impact socket on the actual hand, weapon, or target surface. Show approach, contact, then recoil in that order. A burst that begins before the fist arrives makes the hit feel detached. A target that moves before the contact weakens force. Put the camera where those relationships are visible before adding shake.

For a directional attack, a three-quarter angle often shows both the cast pose and the forward route. A low camera gives a rising shape room above the actor. For an expanding ground ring, raise the camera enough to reveal its ellipse and the character at its center. These are staging options, not compulsory angles. Judge them from the in-game frame, including actual aspect ratio and subtitles.

Use a short camera impulse along the hit direction with a quick decay. Keep the base camera path separate from that impulse. Preserve a stable horizon unless roll has a story purpose. For Mawarikomi, move around the framed subject and reveal real parallax; the background and body perspectives must change consistently. The Flash brief has a specific designed example. [Inoue Jet camera glossary](https://www.inouejet.com/camera/).

### Build speed from contrasts

Readable acceleration begins with a planted push before the streak. Camera lag can let the hero pull away briefly, followed by a deliberate catch-up. Keep foreground structures moving faster than the far skyline. Use short real-model echoes only where the hero's established rules allow them. For Flash, retain the original avatar colors; yellow electricity is a separate layer. Slow the environment for a brief contrast, then release the action. Do not smooth every keyframe until strikes feel soft.

### Keep the scene readable under pressure

The new owner clips contain brief bright peaks; that does not imply approval for persistent whiteout or heavy bloom. Preserve the existing preference for visible silhouettes and quick cleanup. Test the effect on bright Metropolis, dark Gotham, and a neutral floor. A red/black shape that works on gray may vanish against a dark wall. Adjust background separation or a controlled rim rather than whitening the whole effect.

Maintain a low-effects version with the main body, direction, and impact cue intact. Reduce fine debris, redundant transparent layers, and distant particles first. Measure frame time and peak temporary object counts on the actual target device/settings. A downloaded demonstration on an empty baseplate is not proof of multiplayer performance.

### Make a reusable handoff

For each future effect, deliver the Blender source, Figma source and exported textures, a pivot/axis/unit manifest, a contact/event table, runtime asset mapping, and one actual gameplay recording. Use bounded lifetimes and a cancellation owner. Repeated casts must not leave trail attachments, clones, hum loops, camera offsets, or hidden actors. Read current server and client contracts before adding damage or cinematic locks. References teach visual principles; they do not authorize changing approved gameplay.

## Suggested next studies

1. Rebuild the purple projectile's layered silhouette in a standalone study, then compare it at normal speed with the owner clip.
2. Rebuild the red directional strike with a deliberately limited layer count and test three camera angles.
3. Author the radial burst's gather-to-eruption transition and verify that its center clears quickly.
4. Create a Blender camera/actor animatic before polishing a full hero ultimate; use the new four-hero prompts as distinct briefs.

These are future work suggestions, not changes made in this research task.

## Retrieval and review limits

TikTok was opened and searched, but the browser returned a login overlay and no usable video results; web retrieval also reported a robots restriction. No newly discovered TikTok videos are claimed. Save4k was found running, but its UI automation returned invalid cached control errors and a capture timeout. Eight public YouTube files were downloaded successfully through yt-dlp instead. No account login, CAPTCHA bypass, or security change was performed.

Downloaded videos were sampled visually with 16 timestamped frames each; some fast contacts fall between samples. Rewatch the relevant original segment before implementing a precise motion. There are no audio-transcription claims. Source URLs, creator metadata, local filenames, durations, and SHA-256 hashes are preserved in `vfx-research-20261014/web_video_manifest.json` and `local_manifest.json`. No Studio implementation or gameplay test occurred.

Related: [References](INDEX.md), [Cutscene and VFX references](Cutscene%20and%20VFX%20references.md), [DC cinematic prompt package](DC%20cinematic%20prompt%20package.md), [Cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md), [Required tools per job](../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md)

## Deeper continuation

The [VFX and animation deep dive](VFX%20and%20animation%20deep%20dive%20index.md) adds twenty downloaded references, full-length technique guides and a version-aware VFXForge audit. The three owner clips above remain the visual starting point.
