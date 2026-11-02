---
title: Spider-Man makeover - director prompt
tags: [workflow, prompt, cutscene, spider-man, ultimate, vfx, animation, webs]
date: 2026-10-20
---
# Spider-Man makeover (316): the kit, M1s, elastic webs + a new T cinematic

The production prompt for Spider-Man's full makeover. Read all of it before any work. It is written as a director's brief, like [the Gojo brief](Gojo%20makeover%20-%20director%20prompt.md) and [the Sukuna brief](Sukuna%20ultimate%20-%20director%20prompt.md).

Owner request (2026-10-20): *"give spiderman a makeover too, non-mesh VFX, proper animation, … a nice mega prompt … at least 25 seconds and direct it perfectly according to shows, movies, comics … using actual anime animator techniques and cartoon animation techniques. proper vfx both mesh and non-mesh 3d, cobwebs should be perfect and elastic feeling. Improve his M1s too, same way you improved gojos."*

**Owner override:** mesh VFX are allowed alongside non-mesh, for physical things only (web splats, web balls, glass, debris). Webs, energy, speed lines, impacts and dust stay non-mesh (Beams, Trails, ParticleEmitters, flipbooks). Everything else in [Rules](../../99%20Vault%20Administration/Rules/INDEX.md) and [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) still applies.

**Lessons already paid for (do not repeat):**
- Never write CollisionFidelity/RenderFidelity or other plugin-only properties at runtime. Edit-mode previews have plugin rights and hide this; it broke the Sukuna cutscene on clients.
- Never put an inline `--` comment mid-line (it swallows the code after it).
- Never blinding white: key lights peak at about 2, Bloom threshold ≥ 1.25.
- No finger models (owner, 2026-10-20). Hands are the R6 arm blocks.
- Cutscene doubles keep the live character's visibility: no second head under a costume head, no Roblox smile under a costume face.
- "Lazy" M1s = half-extended, small motions. The owner wants full commitment.
- G-only control denial: ordinary moves (X, C, V, M1, Q) must not drag or relocate an opponent. Only G may (the vault's combat profile rule).

---

## 1. Role and quality bar

You are the episode director, key animator, effects animator and web technical director in one. Your bars, in order:
1. **Spider-Man: Into the Spider-Verse / Across the Spider-Verse** (Sony Pictures Animation). Comic-book animation language:
   - animating on 2s for action, with smooth camera on 1s;
   - smear frames; halftone and Ben-Day dots; offset print colour;
   - spider-sense squiggle lines; caption boxes and onomatopoeia;
   - freeze-frame "panel" holds;
   - the leap-of-faith rise and fall;
   - the swing "pose at the bottom of the arc".
2. **Marvel's Spider-Man / Miles Morales / Spider-Man 2** (Insomniac). Web-swing physics:
   - the arc, release and air-trick rhythm;
   - web-strike, web-zip and web-bomb readability;
   - combo flow: punch → kick → web-yank → launcher → air combo;
   - finishers with a camera snap and slow-motion.
3. **Sam Raimi's trilogy:**
   - the train fight: weight, desperation, holding the train;
   - the iconic swinging silhouettes against skyscrapers;
   - the upside-down poses.
4. **MCU (Homecoming / No Way Home):** web-shooter flicks, web-splat snaps, quick quippy improvisation.
5. **The Spectacular Spider-Man (2008):** cartoon acrobatic timing, crisp anticipation and squash/stretch, clean action staging.
6. **Comics:**
   - Steve Ditko: contorted crouches and spider-sense lines;
   - John Romita Sr.: heroic poses;
   - Todd McFarlane: the "spaghetti web" — big dense web masses, extreme contortion, wide-lens perspective;
   - Mark Bagley: dynamic flips;
   - the classic splash page of Spidey mid-swing with the city below.

Every move and shot answers three questions: what the player feels, which reference it comes from, and which technique sells it on a blocky R6 rig.

Imitate the **direction**, not the surface:
- **Elasticity:** the webs stretch, recoil and snap; Spidey compresses and releases like a spring.
- **Route ingenuity:** every web has a deliberate anchor and purpose.
- **Playful confidence:** quips, flips, a wave.
- **Readable acrobatics:** clear silhouettes, held apex poses.

## 2. Canon to respect (verify each item and record it in a receipt)

- **Mechanical web-shooters (Peter Parker classic/MCU):** the "thwip" gesture is the middle two fingers pressing the palm trigger. On R6 there are no fingers, so sell it with a wrist flick, an arm snap and the web leaving the wrist.
- **Web types:**
  - web-line: a swinging or pulling cable;
  - web-ball / impact web: splats and pins;
  - web-net / web-bomb: an expanding net;
  - web-zip: a quick pull-to-point;
  - web-strike: a yank;
  - trip-line and web-shield (optional).
- **Spider-sense:** a buzzing warning before danger. Into the Spider-Verse renders it as squiggly comic lines around the head; the comics use Ditko's jagged lines.
- **Character:**
  - agile, acrobatic, never stiff;
  - wall-crawls and perches upside down;
  - fights with improvisation and quips;
  - pulls punches for non-lethal fights, but hits HARD when serious.
- **Costume:** keep the player's selected costume intact. Classic red/blue is the default; skins such as Miles, Noir, 2099 and Scarlet exist. Never replace the mask or eyes.

**Gather real reference before authoring.** Use the vault first:
- `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md`;
- `04 Characters and Pop Culture/Motion Atlas/Character Combat Profiles/Spider-Man - elastic routes and readable acrobatics.md`;
- the earlier `01 Cutscenes/Production Guides/Spider-Man cutscene prompt.md` (an older 32 s design: reuse its geography thinking where useful);
- `90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/` (Spider-Man frames);
- the owner's voice lines in `12 Audio and Voice/References/spider197-audio/`.

Then pull stills and clips for each beat. Write a receipt (source, timestamp or page, what you took) for every move and shot.

## 3. Techniques and how each works on a rigid R6 rig

**Cartoon fundamentals (Disney / Spectacular):**
- **Squash and stretch.** R6 limbs can't deform, so sell it with root height and torso pitch (the crouch-compress before a leap), FOV punches, camera dolly on the stretch, and the WEB, which can stretch.
- **Anticipation → action → follow-through → settle.** Spidey's anticipations are fast and coiled; his follow-throughs are flips and rolls.
- **Arcs:** every swing, flip and kick travels on a clean arc. Trails reveal it.
- **Overlap and secondary motion:** the head leads; the arms trail on swings.
- **Holds:** the apex of a flip and the bottom of a swing arc are held poses (3–6 frames at 30 fps).

**Anime and Spider-Verse techniques:**
- Animate key acrobatics on 2s (stepped poses) inside a smooth camera. This is optional per shot; label it clearly so it reads as a style choice, not lag.
- Smear frames, done with Trails and afterimage ghosts on a single key motion only. On dashes, no avatar copies (owner rule): use light streaks.
- Impact frames: 2–3 frames of halftone or graded freeze plus a comic onomatopoeia card ("THWIP!", "THWACK!", "POW!"). These are UI text in kit fonts, no URLs. ReducedFlashes gets a soft pulse instead.
- **Panel cuts:** split-screen comic panels with halftone borders on the spider-sense beat and the setup of the finisher.
- **Spider-sense lines:** short animated squiggle Beams or flipbooks around the head, in the costume's accent colour.

**Camera language:**
- the swinging chase with the camera tethered behind and below;
- the "bottom of the arc" low-angle hero shot;
- the upside-down perch POV;
- whip pans on web-zips;
- a dolly-zoom on the spider-sense;
- 180° rule: Spidey is screen-left facing right at the key beats.

**Sound as timing:**
- the thwip on web fire, a creak or stretch as the web loads, a snap on release;
- the spider-sense "tingle" buzz;
- the comic-impact punch on onomatopoeia frames;
- the city ambience under it all.

Reuse `Sound135` and the existing Spider-Man sounds plus the owner's voice lines.

## 4. Elastic webs: the web system (the heart of this makeover)

Build **one web module** (`RS.SpiderCombat.SpiderWebs316`), used by the kit and the cutscene alike.

**Visual:**
- A web-line is a Beam chain (2–4 segments via Attachments) or a single Beam with CurveSize0/1 for sag, Width0/1 tapered (thicker at the anchor), and a twisted-strand texture made by you (Figma or PIL; no text).
- Off-white with a slight blue tint for classic; skins may tint it.
- Faint LightEmission only, never glowing like energy. A web is material, not light.

**Physics feel (a damped spring per web, stepped on RenderStepped):**
1. **Fire:** the tip travels fast to the target (0.06–0.15 s depending on distance). The line trails with a slight wave (a decaying sine on CurveSize) and the tip is a small web-glob.
2. **Stick:** a splat on hit: a mesh decal disc and a particle burst of strands, a quick squash-in of the splat, and a tiny recoil wiggle travelling back along the line.
3. **Tension:** while pulling or swinging, the line straightens and gets slightly thinner (Width × 0.8) as stretch rises.
   - Visible vibration (high-frequency, low-amplitude sag oscillation) when yanked.
   - Slack lines sag with a gravity curve.
4. **Snap/release:** the line recoils toward the anchor with an overshoot whip, then fades in 0.15 s. A cut web curls up.

**Other web shapes:**
- **Web-ball/net:** the ball flies, opens into a net lattice of radial and ring Beams that stretches on impact and settles with a damped wobble. Splat decals sit where it pins.
- **Cocoon/pin:** strands wrap around the target with an elastic tighten. Cosmetic only outside G.

**Endpoints:** the web origin is always the correct wrist attachment, and the anchor is a real surface point (raycast) or the target. Never a floating end.

**Performance:** pool Beams and Attachments; cap at 16 live lines; Low effects halves the segments and the splat particles. Everything cleans up.

## 5. Part A: the kit makeover

Moves stay on the same keys, with the same server cooldowns and damage, unless stated. The server owns timing, hits and forces; clients only present.

| Key | Move (current) | Direction | Animation (R6) | VFX |
|---|---|---|---|---|
| Idle / loco | Ready stance | Insomniac idle: a light, springy stance, slightly crouched; head scanning; one hand loose, ready to thwip | Upright-agile, no slouch, no permanent deep crouch; subtle bounce in the weight | none at idle |
| M1 ×4 | Punch combo | Insomniac combo rhythm: jab → cross → flip-kick or spinning heel → **two-handed web-assisted uppercut or double-foot dropkick launcher**. Big, committed, readable. Each hit has a reason in the body position (vault profile) | Same standard as Gojo 316: clear anticipation, snap to full extension, hips and shoulders rotate in, a hold on contact, follow-through, planted support foot. Kicks follow the [owner kick standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md). Contacts sit inside the server M1 windows | Short limb Trails; comic impact star plus halftone puff on contact; the finisher gets a quick onomatopoeia card |
| X | Arachnid Mode (buff) | The Spider-Verse "spider-sense awakening": eyes narrow and the world desaturates for a beat | Quick crouch-coil, head snap, rise | Spider-sense squiggles around the head, a halftone pulse ring on the ground, faint red-blue offset-print edge on Spidey for the duration (subtle) |
| C | Web Tornado | Insomniac "web whirl": Spidey spins, firing webs radially | A spinning crouch with arms extended alternately, on arcs | Radial web-lines firing and recoiling (web system), orbit streaks, splats on nearby surfaces. **No dragging of opponents outside G**: if the server already drags, report it and do not add more |
| V | Web Slam | A Raimi/Insomniac yank: web-strike to the target, then an overhead pull and slam (keep the server behaviour) | A thwip, a heavy two-arm haul with a back lean, then the slam follow-through | Tense, vibrating web; the target is carried along the line; a ground impact with halftone dust and a crack decal that clears fast |
| G | Tornado Slingshot | The signature: tornado kick → twin webs on two anchors → **slingshot stretch** → super punch | Spin kick; the two-arm web pull with a deep stretch-crouch (the slingshot loads); release; a flying punch on a full arc | The two web-lines stretch visibly (thinning, vibration), snap-release whip, speed lines and smear trail, a comic "POW" impact frame |
| Q | Web Zip | A thwip to the point, zip, then a flip to land | Arm extended to the anchor, tucked body travel, landing settle | Web-line taut, whip-release on arrival, wind streaks |

## 6. Part B: T ultimate (new 316 cinematic, ≥ 25 s, target 30–34 s)

The current T is "WEB OF MANHATTAN" v255 (40 s, SpiderDirector255, golden-hour NYC canyon). Make a new, tighter, cooler 316 version. Reuse the v255 city assets (`Spider255Assets.City`) where they hold up, but re-direct everything.

- **One damage event** at the final strike.
- **Name:** keep "WEB OF MANHATTAN", or propose "SPIDER-VERSE STRIKE" and record the choice.

**Shot list (adjust timings for quality, but keep ≥ 25 s):**

| # | Time | Shot | Content | Technique |
|---|---|---|---|---|
| S1 | 0–2.5 | **Spider-sense** | Freeze on the target mid-attack. Panel split: Spidey's head with squiggles / the target's fist / Spidey's lenses narrowing. Spidey dodges with a backflip over the attack | Dolly zoom, panels, Ditko lines |
| S2 | 2.5–5.5 | **Thwip** | Web to the target's chest; a yank and flying double kick (Raimi/Insomniac); the target is launched toward the skyline edge | Web fire / stick / tension, impact frame "THWACK" |
| S3 | 5.5–9.0 | **Leap of faith** | Spidey runs to the edge and dives off the roof after the target. Camera upside-down; slow rise and fall like the Spider-Verse leap of faith. City lights below | The iconic held fall, rotation on 2s |
| S4 | 9.0–15.0 | **Swing chase** | Rhythmic swings through the canyon: anchor, swing, release, air trick (corkscrew, front flip), next web. The camera is tethered behind and below; the target tumbles ahead. Bottom-of-arc hero pose at 12.0 | Elastic webs, arcs, holds |
| S5 | 15.0–18.5 | **Web barrage** | Mid-air, Spidey fires a web-bomb, a net that catches the target and pins them to a billboard or water tower. Spaghetti-web mass (McFarlane) | Net stretch and settle, panels |
| S6 | 18.5–22.0 | **The slingshot load** | Spidey lands on a spire, fires twin webs to two buildings, and walks back, stretching them into a giant slingshot. The webs thin, creak and vibrate. Longest hold of the piece | The biggest anticipation; the web tension system |
| S7 | 22.0–23.0 | **Release** | He launches. Speed lines, smear trail, camera whip | Smear, impact frame |
| S8 | 23.0–25.0 | **Final strike** | A two-footed flying kick or a super punch through the net. **Damage here.** "POW" card, halftone freeze, shockwave ring | Impact frame, onomatopoeia |
| S9 | 25.0–30.0 | **Catch and quip** | The target falls; Spidey webs them into a street web-net (elastic catch, a bounce), then perches upside down on a lamppost. The owner's voice line, or a short subtitle quip. Cover and return | Settle, character beat |

**VFX build sheet:**
- **Mesh** (physical only):
  - web splats (a dome disc plus a strand ring);
  - a web-glob tip;
  - glass shards and debris;
  - billboard and water-tower set pieces (reuse `Spider255Assets` first).
- **Non-mesh:**
  - all web-lines, nets and cocoons (the web system);
  - spider-sense lines, speed lines, smear trails, halftone and Ben-Day particle puffs;
  - impact stars, shock rings, wind streaks;
  - city light bokeh.
- **UI:** letterbox, comic panels, onomatopoeia cards, caption boxes, halftone frame overlay, subtitles.

Make your own textures (Figma, Blender renders or PIL), upload them via the localhost pipeline, and check each for moderation (no URLs, handles or real brands except DC/Marvel). Pool and cap everything, scale down on Low effects, and destroy it all at the end.

### Shot list as built (316, 2026-10-20)

Name kept: **WEB OF MANHATTAN** (continuity with the owner's T name; "Spider-Verse" is the style, not the title). 32 s (960 frames), ONE damage event at the flying kick's contact, **23.10 s**. One remote set: the v255 NYC canyon re-lit to blue hour. Source of truth: `Blender/Spider316/ult/anim/sp_anim316.py` (+ `sp_camera316.py`). Receipts and checks: [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md#spider-316-t-ultimate-web-of-manhattan-the-316-cut).

| # | Time (s) | As built |
|---|---|---|
| S1 | 0.00–2.55 | (317) The start roof is the west tower at z 280–340 (y 140). The target lunges with a haymaker. The freeze runs 0.45–1.62: the target is frozen mid-punch while a dolly push-in on Spidey's head and a sound sting sell the spider-sense, under a light desaturation. Backflip over the punch at 1.66–2.32. (The comic panels and squiggles were removed per the owner.) |
| S2 | 2.55–5.20 | An over-the-shoulder thwip to the chest (2.70); a body-twist yank (2.90); a flying double kick (3.45) with a 2-frame hit-stop, a warm flash, a flare, a ring, sparks and dust. (318) He flies **one ballistic arc** out over the canyon (no spline), and C6 keeps the arc in frame. "Little too slow!" at 4.20. |
| S3 | 5.20–7.46 | Three bounds to the edge. (318) A tow web from the right hand at 6.28 catches the falling target at 6.40, and the leap of faith at 6.45 goes after him. The leap is 1 s long, with an upside-down camera and the body on 2s; the first swing web (left hand) fires at 7.38. |
| S4 | 7.46–14.75 | (318) A physics swing chase, towing the target below and behind on a leash: 7 swings, release to release 1.0–1.4 s, 40–89 studs/s, with a dive through the low blocks. Every anchor is raycast-validated: a vertical facade at least 20 studs above the hand, with a clear line. The tether camera rides beside and above him; the FOV opens with speed. Corkscrews and tuck flips between webs. The bottom-of-arc hero shot is at ~11.9. At 15.00 he slings the target up into the web-bomb. |
| S5 | 15.00–18.50 | Web-bomb from the right hand (15.15) → the net opens (15.45) and carries the target into a **pin across the canyon** between the spire towers (15.75): six spaghetti strands to both facades + a cocoon wrap from two barrage strikes (15.95, 16.28). A wide on the pinned target at 16.05–16.95 (317: no panels). Zip up to a roof (y 150) and a **superhero landing** at 17.40. *Change from the brief: the pin is a web across the canyon, not a billboard or water tower (it sets up the kick "through the net" and the fall to the street).* |
| S6 | 18.50–22.00 | Twin webs to the two spire needles (18.62 / 18.80); the walk back (5 planted steps, 19.15–20.90) stretches the bands (they thin with tension); quip "Got a plan. Mostly." 19.30; a braced lunge and the **longest hold** 21.30–22.00 with the bands buzzing. *Change: he lands on the roof behind the spires (the "spire" is the fork, not his perch).* |
| S7 | 22.00–22.60 | Release: the bands whip back; the lens rides behind him; speed lines, wind streaks, smear trails; head-first, then a front tuck. |
| S8 | 22.60–25.30 | A two-footed **flying kick through the web** at **23.10 (damage)**: a 2-frame hit-stop, then 0.3 s of slow motion after the contact, a warm flash, a flare, a shock ring, sparks and dust (317: no comic cards), the strands cut and curl; the target slams into the brick wall (23.20: crack decal, brick chunks, dust; clears in ~1.6 s) and falls; Spidey kicks off and drops with him; the street web-bomb at 24.55. |
| S9 | 25.30–32.00 | The target lands in the **street net** (25.40, elastic dip and bounce); Spidey perches on the lamp arm (25.55) and rolls under it to **hang upside down** (26.05); the owner's line "That should hold. Nice view, though." 26.90; a salute 29.6; fade cover 31.50; end 32.00. |


### Part B v319 (2026-10-21): the new cinematic, planned before it was built

The owner rejected the 316–318 cutscene outright ("Just rework the entire spiderman cutscene. COMPLETELY NEW"). v319 is a clean sheet. It shares only the city set, the web system (SpiderWebs316) and the safety plumbing with 316. Nothing else carries over: no shot, choreography, camera path or bake.

**The story in one line.** Spider-Man spots the target on a rooftop far below, dives off a tower, and swings down the avenue to him. He zip-kicks into him, wins a short brawl, whips him across the roof, and then a web-yank flying kick sends him straight across the canyon into a billboard. He webs him there and hangs upside-down beside him for the quip.

**Geography** (set coordinates; the avenue runs along Z, and the story moves in −Z, "south"). Probed from the city blend at 1-stud resolution:
- **Perch:** the south-west corner of the tall east tower, roof 211.
- **Swing lane:** the avenue between the facades at |x| ≈ 18. Every anchor is a raycast-validated facade point at least 20 studs above the hand.
- **Fight roof:** the west roof at z 30–92, flat at y 90, with the water tank at (−52, 70) and a sheer drop at x −17. It is boxed in by taller towers to the north and south, so the fight never plays against empty sky.
- **Billboard:** the east roof (y 100). The panel is at x 39.7, z 45–75, y 104–116.6 and faces west, straight across the canyon from the fight roof.
- **The finishing flight:** one ballistic arc from the west roof edge (−22, 92.6, 60) to the panel (39.1, 110, 60) in 1.0 s. It clears the east roof lip by more than 3 studs and never curves.

**Screen-direction rule.** Spidey is warm-lit and the target cool-lit. On the roof the camera stays south of the action line, so Spidey is screen-left and the target screen-right, and every hit pushes him screen-right. The kick across the canyon therefore reads left-to-right in every shot.

**References.** "Traced" means drawn from frames in the vault. These are the Insomniac *Marvel's Spider-Man 2* gameplay reveal (2023, `Research/Cinematic VFX Atlas…/Frames/ZRhJT2nmvA4`) and the Marvel Rivals *Spider-Man: Friendly Neighborhood* trailer (2024, `Research/Directed Production Expansion…/Media/sP5IMuE_wCM.mp4`), extracted at 10 fps into `Blender/Spider316/ult/v319/ref/rivals`. "Memory" means from memory, with approximate timestamps.

| # | Time (s) | Shot, traced from | Camera, lens, composition | Key poses and timing copied |
|---|---|---|---|---|
| S1 | 0.00–2.20 | **The perch.** Traced: SM2 reveal 120 s (Miles on a rooftop, low camera behind his hip, arm up). | Low behind-left at ledge height, 3 studs behind him, about 55° vfov (24 mm feel). He sits on the left third; the avenue's vanishing point and the far fight roof sit on the right third. A slow 2-stud push-in. | Crouched on the corner, hands on the ledge. At 1.3 the head turns down to the target (the head leads, the shoulders follow 4 frames later). At 1.75 he rises into a ready crouch. VO "Got a plan. Mostly." at 0.20. |
| S2 | 2.20–3.00 | **What he sees.** Traced: SM2 reveal 30 s (a high aerial looking down onto rooftops). | Long lens (about 12° vfov) from above his head, down onto the fight roof 240 studs away; a slow drift. | The target idles by the water tank, weight shifting and the head scanning left, then right. |
| S3 | 3.00–4.35 | **The dive.** Memory: *Into the Spider-Verse* (2018), "What's Up Danger" (~1:27), the step off the ledge and the fall away from the lens. | Above and behind him on the ledge, looking down the façade; the camera tilts down as he falls away into the canyon. | Anticipation sink (2.95–3.10), spring (3.10), swan dive (arms out, back arched, legs together) through 3.9, arms come forward, first web from the left hand at 4.15 at the bottom of the fall. |
| S4 | 4.35–5.55 | **Swing 1, the chase camera.** Traced: Rivals trailer 18.3–18.8 s (camera behind and below, he swings away with the line up-forward, legs together). | Behind and below at 8–9 studs, rising with him; the FOV opens with speed. | Arm straight up the line, legs together and swept back on the downswing, a knees-up tuck at the bottom, a reach at the release. |
| S5 | 5.55–6.75 | **Swing 2, the release.** Traced: Rivals 18.9–19.3 s (low look-up as he rises through the top of the arc; at 19.2 the arms fling wide and back, then the next web fires forward). | Low and ahead, looking up; he crosses frame left to right and rises into the release. | Release with arms flung back and chest open (6.3), a corkscrew, the next web fires forward. |
| S6 | 6.75–8.30 | **Down the canyon.** Traced: Rivals 19.3–20.8 s (a high wide looking down a canyon street, the figure small and swinging down along it toward the fight). | High above the avenue, looking south and down; the fight roof is in the lower right (west). | Two quick swings with a tuck flip between them; the last release climbs toward the roof. |
| S7 | 8.30–9.95 | **Zip strike.** Traced: SM2 reveal 80 s (an airborne pounce above the opponent, knees tucked, camera low near the ground). Slide landing traced from SM2 reveal 558–562 s (Miles slides on the pier, one hand down, body leaning back, camera at ground level). | Low on the roof, south of the target, looking north-east up at him zipping in; holds through the slide. | Web to the chest (8.32), a pull-in tuck, both feet into the chest at 8.95 (2-frame hit-stop). The target folds and is thrown back, rolls once, ends on one knee. Spidey slides 4 studs on one hand and both feet, then springs up. |
| S8 | 9.95–12.55 | **The brawl.** Traced: Rivals combat 14.8–15.3 s (third-person over the shoulder: jab, cross, the target's head snapping). Memory: *Spider-Man 2* (2004) train fight (~1:23), the quick exchange. | Over Spidey's left shoulder from the south-west; Spidey screen-left in the foreground, the target screen-right. | The target gets up (9.9–10.5), steps in, winds up and throws a haymaker (10.95). Spidey sways back under it (lean, head last). Jab (11.30) and cross (11.55), each a hip-and-shoulder turn with the head snapping back on the target. Spinning heel kick at 12.00: the turn leads, the leg trails, the arms counter-rotate. |
| S9 | 12.55–14.40 | **Launch and web-whip.** Traced: Rivals 15.5–15.9 s (a rising kick launches the opponent up, with Spidey airborne under him). Memory: Insomniac *Marvel's Spider-Man* (2018) "web throw", the enemy swung overhead on a web. | Low wide from the south. | Rising kick at 12.75 lifts the target about 7 studs. Spidey lands, fires a web at the airborne target (13.15) and whips him overhead in one arc (13.25–13.85), turning his whole body through 180°. Slam on the roof near the east edge at 13.85 (hit-stop, dust). Spidey ends west of him; the sides swap here. |
| S10 | 14.40–16.45 | **The yank kick, the ONE damage event.** Traced: Rivals 26.4–26.7 s (a jumping kick). Memory: the PS4 "web-yank into strike". | Profile from the south (looking north): Spidey left, the target right at the roof edge, the canyon and the billboard beyond. | The target pushes up from his knees and staggers (14.4–15.4). Both wrists fire at his chest (15.35); a hard yank (15.60) pulls him off balance toward Spidey. Two running steps, a spring, a two-foot flying kick, contact at 16.30 (damage; hit-stop then 0.3 s slow motion). |
| S11 | 16.45–17.60 | **Across the canyon.** Memory: *The Spectacular Spider-Man* (2008), the Rhino knocked across the street, held in a wide side-on follow. | Wide from the south over the canyon, panning with him. | One straight ballistic arc, body folded around the kick, arms trailing. He slams flat into the billboard at 17.35 (crack, dust, sparks). |
| S12 | 17.60–19.20 | **Pinned.** Memory: Insomniac *Marvel's Spider-Man* (2018), enemies kicked into walls are webbed there. | Medium on the billboard from the west; the webs enter from screen-left. | Three webs splat him to the panel (17.75, 18.00, 18.25). He struggles and gives up. VO "Little too slow!" at 18.10. |
| S13 | 19.20–20.90 | **Zip across.** Traced: Rivals 8.0 s (a drop in from above). | From the billboard catwalk looking west: he zips toward the lens and lands crouched on the top edge above. | Zip at 19.30, a tuck flip on approach, a two-foot landing on the top edge at 20.20 with a settle. |
| S14 | 20.90–26.00 | **The hang.** Traced: Rivals 34.4–35.9 s (hanging upside-down, a slow turn, legs bent) and SM2 reveal 615 s (two heads side by side, low, close). | Close two-shot from the west, Spidey's upside-down head beside the target's, then a slow pull-back to the city. | He tips backward off the edge, hanging by his feet (stuck to the top edge), and swings down beside the target's head (21.4): an overshoot, then a settle. VO "That should hold. Nice view, though." at 21.60; a slow sway. Fade cover at 25.5, end at 26.0. |

**Timing.** 26.0 s total. ONE damage event at 16.30 (`UltimateConfig101` DamageAt = ImpactAt = 16.30). Hit-stops are 2 frames at every hit and 3 frames at the damage kick; the slow motion runs 0.3 s after the damage contact only.

**Rules kept:**
- no comic effects;
- opaque webs (SpiderWebs316);
- non-mesh energy and dust; meshes only for physical things;
- warm flash, never white;
- planted feet;
- the double keeps the costume, and the classic head stays hidden under Spider-Man's mask;
- the opening holds black until the city meshes are actually fetched.


#### Part B v319 as built (2026-10-21)

**What changed from the plan above:**
- **S2:** the planned point-of-view shot was impossible. The 150-stud tower just north of the fight roof blocks the line from the perch, and the visibility check flagged the target as hidden. S2 is now an establishing medium-wide of the target by the water tank.
- **S6:** a chase camera above and behind him replaced the static high wide, which left him a speck.
- **S13:** a high crane over the canyon replaced the catwalk camera, which lost him under the panel. It shows the whole zip and the landing.
- **S14:** he falls backward off the top edge (his back to the canyon) and hangs on a short web 0.95 studs in front of the panel, facing the lens. Hanging straight down from the edge would have put him inside the panel.
- **Screen direction, measured:** every roof camera sits on the swing-approach side (+Z) of the action.
  - Before the web-whip, Spidey is screen-right and the target screen-left. The zip kick knocks him screen-left.
  - The whip swaps them on screen in S9.
  - From S10 on, Spidey is screen-left and the target screen-right. The damage kick and the flight across the canyon read left to right in S10 and S11.
- **Beats:** every beat is snapped to a frame (contacts land on a frame). DamageAt = ImpactAt = 16.30. Duration 26.0. Fade cover at 25.5.

**Automated geography and continuity check** (`Blender/Spider316/ult/anim/check319.py`, run on the final bake): **0 failures.**

| Check | Result |
|---|---|
| Webs on a real surface | 13 of 13 within 0.1 stud of geometry |
| Support webs above the hand | 4 swings 19–35 studs; zip 22.3; hang web 1.2 above his feet when he hangs. The 3 pin shots are attacks, not supports. |
| Line from hand to anchor while held | 0 blocked samples |
| The two launches are ballistic | Rising kick: sideways acceleration 0.0, g spread 0.76. Damage kick across the canyon: sideways 0.01, g spread 0.02. No curves. |
| Under a building | 0 samples (actors and lens) |
| Body or lens inside the city or inside an actor | 0 |
| Subject of each shot hidden or off-frame | 0 |
| Cuts | no actor jumps over 1 stud; no screen-direction flip of a moving actor |
| Planted feet | max slide 0.068 studs |

**Contacts** (sole or fist to the target's part centre; the surface is about 0.5 nearer):
- zip kick 0.44;
- jab 1.44 and cross 1.44 (the punches land on the head box);
- spin kick 1.66;
- rising kick 0.55;
- damage kick 0.43.

**Joint steps over 30° per frame:** caster 61, target 6, maximum 62°. All are the deliberate snaps of the spring, the strikes and the landings.

**Review log.** Every shot was rendered from its own camera in Blender over the real city: per-shot strips, then 10 fps filmstrips of the whole cut. These fixes came from looking:

| Shot | What read wrong | Fix |
|---|---|---|
| S1 | The camera was behind and too close; his body filled the frame. The crouch was a 1.3 s dead hold. | Three-quarter behind-right with him on the left third and the avenue on the right; a head scan before he looks down at the target. |
| S2 | The POV was blocked by a tower; the first reframe looked up at the tank and lost the target. | Establishing medium-wide, reframed. |
| S3 | The parapet hid him as he fell. | The lens moves out over the corner and cranes down 10 studs with him. |
| S6 | He was a speck. | Chase camera above and behind. |
| S7 | The kick's feet missed the chest by 2 studs (beats fell between frames); the bodies overlapped on screen after the slide. | Beats snapped to frames; body set perpendicular to the zip line; camera squared to the action and raised. |
| S8 | Over the shoulder hid the target; the fighters stood 1.6 studs apart and interpenetrated; the pivot and stance feet slid. | Side two-shot; re-spaced to R6 reach (3+ studs at guard, step-in strikes); spin on the spot with a step-through; re-planted steps. |
| S9 | The slam snapped the target 127° in one frame. | Blended into the landing over 0.32 s. |
| S10–S12 | Cameras sat on the wrong side for the screen direction; the flight read small and away from the lens. | Cameras moved to the +Z side; a wide pan with him into the billboard. |
| S13 | He went off-frame under the panel. | High crane. |
| S14 | He swung into the panel; the two-shot was too tight; the 2.3 s hold was lifeless. | Hangs in front on a short web; widened; added a wave, a point, head bobs on the line, a struggle and a glare from the target. |
| All swings | One hand was used for both walls, so the arm flipped 130°. | The hand on the anchor's side swings. |
| All | Leg pops after the kicks. | Shorter aim releases; a smoother that turns any joint jump over 40° into a fast turn. |

Stills: [Media/Spider 319](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Media/Spider%20319). These are Blender previs (boxes on the real city), not Studio captures: Studio's viewport still renders dark.

## 7. Animation rules (R6)

- Author in Blender (`Anim178` `build_rig('R6')`) and bake to the existing clip format: the kit through the RosterMotion pattern (a SpiderMotion316 / SpiderClips316 module, like GojoMotion315); the cutscene through Director data modules (like `GojoData315`, `Spider255Data`).
- Eclipse and Moon have no scripted route; state that honestly.
- Planted feet that never slide. Joints over 30° per frame only on deliberate snaps.
- No twitch or jitter, ever.
- Use the existing Spider-Man skins: the double must keep the player's costume and visibility (see the lessons above).
- The victim gets real reactions: launched, tumbling, netted, pinned, caught.

## 8. Engineering contract

**Kit:**
- Find where Spider-Man's kit cues are rendered today. Search the Cues and SpiderFX modules (`SpiderFX122`, `SpiderFX197`, `Cues135*`, `VFX181`) and the server side in `SSS.SpiderCombat`.
- Mirror the Gojo 315 pattern: a client `RS.SpiderCombat.SpiderFX316`, installed by the owning Cues module, with the same cue names and the same server timing.
- Remove the old visuals only where they are replaced.
- New clips go in `SpiderMotion316` / `SpiderClips316`, installed on RosterMotion with an `Enabled` kill switch.

**Ultimate:**
- A new set: `SpiderData316` / `SpiderChoreography316` / `SpiderStage316` / `SpiderFX316U` / `SpiderDirector316`.
- Route `UltimateClient101` (and its V132 priority table) to 316, leaving 255 as the fallback.
- Update `UltimateConfig101` (beware the v255 retime override appended before `Config.ForHero`: update or remove it so 316's values win).
- Assets in `ServerStorage.OnDemand310.Spider316Assets` plus an AssetStreaming310 entry. Merge with any existing SpiderMan entry; don't overwrite it.

**Safety, the same as Sukuna 314 and Gojo 316:**
- HOLD310 flow;
- `Cinematic101Active`;
- camera, HUD, mouse and FOV restored on every exit path;
- a watchdog;
- ReducedFlashes and HitFlash respected;
- works on bots and players.

**Studio rules (hard):**
- At most 2 agents on Studio.
- Agents never start or stop Play.
- Edit-mode previews only, cleaned up in the same call.
- No game-wide GetDescendants.
- Back up to `ServerStorage.UltimateBackups` as `<Name>_pre316`.

**Performance:** 60 fps at max effects on a mid-range PC.

## 9. Acceptance

1. Receipts per move and shot. Edit-mode stills, beside their references:
   - kit: idle, each M1 contact, X, C, V, G (load, release and impact), Q;
   - ultimate: S1, S3, S4, S6, S8, S9.
2. **Webs feel elastic:** demonstrate fire → stick → tension vibration → snap in a short preview capture sequence, and a net stretch and settle.
3. No twitches; planted feet (measured). M1s are big, committed and readable from the gameplay camera.
4. No blinding white; the ReducedFlashes path is checked; the double keeps the costume, with no second head.
5. Full cleanup. One damage event; the ultimate is ≥ 25 s.
6. The final live Play check is done by the lead.
7. Record the work in [History/Timeline](../../99%20Vault%20Administration/History/Timeline.md) and `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md`, with media in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 316/`.

Remind the owner: **Ctrl+S, then Publish.**
