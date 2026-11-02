---
title: "Sakuga holds, impact frames and smears translated"
tags: [research, animation, anime, sakuga, impact, vfx, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Sakuga holds, impact frames and smears translated

**Purpose:** anime fight craft (sakuga) is the owner's target style for combat cutscenes. This note sorts its devices into what R6 bodies can do, what non-mesh VFX and camera must do instead, and what to avoid.

## Mechanism (own words)

- **Impact frames.** A split-second, graphically striking frame at the moment of a hit. Know Your Meme credits Yutaka Nakamura ("Yutapon") with popularising them in works like *Cowboy Bebop*, and notes Vincent Chansard's One Piece Wano work spread the term. Animetudes says the Kanada school turned impact frames into **black or white** flashes that emphasise force rather than hide it.
- **Smears.** One or two frames that stretch a form along its path when there are not enough frames to show the motion (CG Wire, RebusFarm). On Spider-Verse, head of character animation Josh Beveridge limited smears and ink lines to **one or two frames at most**, because longer ones overpower the animation (CG Spectrum).
- **Holds and timing.** Kanada-style timing: a hold, then a sudden pose with no in-between. Spacing is either very wide or very narrow. Strong key poses carry the scene (Animetudes).
- **Yutapon cubes.** Nakamura's signature cubic debris that bursts geometrically outward (Wikipedia, AnimeClick). A Roblox DevForum thread breaks it into two steps: fracture, then upward force, with pieces starting below the surface so they do not pop in (community).
- **Sakuga** generally means standout, high-effort animation cuts led by a key animator (Nihon Narratives).

## R6 translation table

| Device | R6 body can do it? | SMASH implementation |
|---|---|---|
| Hold → snap (Kanada timing) | **Yes** | Anticipation hold 6–12 frames (moving hold, ≤1° drift), then a 1–2 frame transition to the strike extreme (Constant or very short Linear), then a 2-frame contact hold (owner kick rule) |
| Impact frame (black/white flash) | **No: camera, lighting and VFX** | 1–2 frames (at 30 fps) of a full-screen high-contrast treatment via a ColorCorrection/post effect or a non-mesh flash at the contact point. Freeze the bodies for those frames. Use at most once per 8–10 s, or it loses power. Check photosensitivity: avoid rapid repeated full-screen flashes |
| Hit-stop | **Yes** | Both bodies hold 2–4 frames at contact while the VFX ring expands and the camera keeps a tiny drift (see the Directed Production anime accents note) |
| Smear | **No (rigid)** | Non-mesh Trail or Beam along the fist or foot path, visible 1–2 frames, then fading. Never a mesh smear; never longer than 2 frames |
| Multiples / echo | **Partly** | The Spider-Verse "echo". Not with translucent character clones for Flash (owner: off). Prefer non-mesh streaks |
| Speed lines | **No: VFX** | Screen-space or camera-attached non-mesh particles/beams for 4–10 frames on dash or approach. Sparingly |
| Yutapon cubes | **VFX or physical debris** | Prefer non-mesh square-sprite ParticleEmitters or flipbooks per the owner VFX rule. If physical rubble chunks are wanted as *set pieces*, that is a mesh-prop decision to confirm with the owner first. Start them below the surface; burst on the impact frame plus 1 |
| Exaggerated limb stretch | **No** | Replace with a pose push: torso lean +10°, a longer root lunge, and a camera lens or angle that makes the extension read |
| Perspective punch toward the camera | **Yes** | Position the camera so the fist travels toward the lens; wide FOV (60–80°) for 3–6 frames. Exact-FOV boundaries failed in the vault bridge tests, so verify FOV keys on export |

## Order of authoring

1. Body: hold → snap → contact hold → recovery (readable with effects off).
2. Camera: framing that shows contact; any perspective push.
3. Impact frame and hit-stop timing (frame-exact on the contact marker).
4. Non-mesh smear/trail, speed lines, debris.
5. Review with effects removed first (directed-production rule), then with effects.

## Failure checklist

- [ ] Body motion readable with all VFX off.
- [ ] Smears and trails visible ≤2 frames.
- [ ] Impact frames are rare (≤1 per 8–10 s) and photosensitivity-safe.
- [ ] No translucent character afterimages on Flash.
- [ ] Debris type (particle vs mesh prop) decided per owner rules.
- [ ] Hit-stop does not change gameplay stun (cutscene-only presentation).

## Sources and what was read

- Know Your Meme, impact frames: https://knowyourmeme.com/memes/cultures/impact-frames. Search summary.
- Animetudes, Kanada style: https://animetudes.com/2021/03/06/the-kanada-style-in-context/. Fetched.
- CG Spectrum, Beveridge smear rule: https://cgspectrum.com/blog/spider-man-into-the-spider-verse-how-they-got-that-mind-blowing-look. Fetched.
- CG Wire, smear frames: https://blog.cg-wire.com/smear-frames/. Search summary.
- Wikipedia, Yutaka Nakamura: https://en.wikipedia.org/wiki/Yutaka_Nakamura. Search summary.
- DevForum, "How to create Yutapon cubes" (community lead): https://devforum.roblox.com/t/how-to-create-yutapon-cubes/2884716. Search summary.
- Nihon Narratives on sakuga: https://nihonnarratives.substack.com/p/sakuga-animation. Search summary.

## Evidence limits

No anime clips were viewed in this session. The vault has sakuga material in earlier campaigns, so inspect relevant clips before authoring. Frame budgets are proposals. Photosensitivity guidance is general caution, not a measured standard here.

## Next exercise

Pick one existing cutscene punch. Retime it to hold → 1-frame snap → 2-frame contact hold, add one impact frame and a 2-frame trail. Compare old and new exports at normal speed, effects off and on.

Related: [Track B index](INDEX.md) · [Stepped timing](26%20Stepped%20timing%20on%20twos%20and%20threes%20for%20R6.md) · [Arcane hybrid lesson](28%20Arcane%20hybrid%20lesson%20body%20first%20effects%20painted.md) · [Anime accents without R6 twitching](../../Directed%20Production/Eclipse%20and%20Animation/06%20Anime%20accents%20without%20R6%20twitching.md) · [Manga Anime and Cartoon](../../Motion%20Atlas/Manga%20Anime%20and%20Cartoon/INDEX.md)
