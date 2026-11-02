---
title: Rules at a glance
tags: [rules, index, summary]
date: 2026-10-25
status: summary-of-binding-rules
---
# Rules at a glance

One page of the **current** binding owner rules, de-duplicated. Every line links its source and date. Where a newer dated line overrides an older one, only the current rule is shown and the older one is named under "supersedes". The sources stay authoritative: if this page and a source disagree, the source (newest dated line) wins, and this page should be fixed.

Related: [Rules for Claude](INDEX.md) · [Owner preferences](Owner%20preferences.md) · [00 START HERE](../../00%20START%20HERE.md) · [Studio operating contract](../../14%20Studio%20Production/Studio%20Playbook/Studio%20operating%20contract.md) · [VFX and animation compliance checklist](../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md)

Sources used: [Rules for Claude](INDEX.md) (RI), [Owner preferences](Owner%20preferences.md) (OP), the project `CLAUDE.md` at `RobloxGames/CLAUDE.md`, [R6 crouches and kicks owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md), [Movement pack 322](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) and [Reference-first creation and visual acceptance](../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).

## Combat

- **Only G may knock down or stun.** "Only G abilities may knock down (X/C/V never knock down)"; "only G knocks down or stuns; punches slow more, very short tail." [OP 2026-10-12](Owner%20preferences.md)
  - **Approved short exceptions (2026-10-17):** X/C/V pull/grab freezes capped at **0.35 s** (drag stays, control returns fast); M1 hitstun **0.3 s** (was 0.43); parry stun **0.35 s** (was 0.55); finisher on the 4th hit; no endless lock when attackers alternate. [OP 2026-10-17](Owner%20preferences.md)
  - **Spider-Man X Haymaker Charge:** keeps the clip's ~0.6 s carry and pin before the launch (exception to the 0.35 s cap for this move only); the launch is knockback, not knockdown. [OP 2026-10-24](Owner%20preferences.md)
- **Cooldowns:** all ability cooldowns are ×1.38 in total (+20% on 2026-10-12, then +15% on 2026-10-14; `CooldownScale214`). Cooldowns written in hero notes are pre-scale. [OP 2026-10-17 correction](Owner%20preferences.md). Spider-Man X: 15.4 s in game (14 pre-scale), approved. [OP 2026-10-24](Owner%20preferences.md)
- **Ability damage −10%**, basic attacks unchanged. [OP 2026-10-11](Owner%20preferences.md)
- **Post-combo pause: 1.1 s** after a full M1 string. Supersedes 1.6 s (too long) and 0.6 s (2026-10-24, too short). [OP 2026-10-25](Owner%20preferences.md)
- **Round time 5:00** (was 4:00). [OP 2026-10-24](Owner%20preferences.md)
- **Feel: fast and punchy** ("boom boom bam"): short beats and hit-stops, not slow motion. Supersedes the earlier "slow it down" for Batman G. [OP 2026-10-13](Owner%20preferences.md)
- **Specials:** no RMB abilities; every special is a movement dash on Q (2 s cooldown, no damage); no flying specials; speedsters keep their old side ability. Grapple heroes always grapple: Spider-Man and Batman 4 s cooldown, shorter reach, zip only when the aim-assist circle is white. [OP 2026-10-10](Owner%20preferences.md)
  - Plain dashes **do** need effects that make sense for the hero (Iron Man thrusters, Thor lightning, Superman sonic boom); no avatar copies. Supersedes "keep the hero's old dash look, generic afterimage/ring/streak rejected". [OP 2026-10-10, newer line](Owner%20preferences.md)
- **Batman:** grapple goes higher; no flip on release; glide is press-and-**hold Space** (release ends it), not automatic. Supersedes the 2026-10-24 auto-glide on grapple release. Cape morphs smoothly into wings (no pop) with flowing air effects. [OP 2026-10-24 / 2026-10-25](Owner%20preferences.md)
- **Match flow:** rounds start automatically on a 15 s countdown + 10 s map vote; PLAY only marks you ready; no testing spawn option. No M menu during a match, no M MENU button and no old top match banner. [OP 2026-10-12](Owner%20preferences.md)
- **Bots:** sprint and stay active searching for fights, sometimes time parries. [OP 2026-10-11](Owner%20preferences.md). Bot-only rounds pick a random released map. [OP 2026-10-24](Owner%20preferences.md)

## VFX

- **Non-mesh 3D VFX for everything except Green Lantern.** Energy, light, fire, smoke, dust, sparks, streaks, auras, beams, rings, shockwaves and impact stars use ParticleEmitters, Beams, Trails and flipbooks with real 3D origins, depth and direction. Green Lantern's constructs stay mesh. Props, weapons, costume pieces and sets are not VFX and stay meshes. [OP 2026-10-17](Owner%20preferences.md)
  - Supersedes: "Effects must be geometry-built ... No flat picture sprites" (OP Visual style, 2026-10-11) and "Every ultimate ... uses Blender models and Figma textures for effects" (OP Cutscenes). Also restated in `CLAUDE.md` (2026-10-16 clarification).
- **Look:** colours match the element (fire orange to deep red, Reverse-Flash red); no blinding white or heavy bloom; nothing that blocks the screen; craters and cracks clear fast. [OP Visual style](Owner%20preferences.md)
- **Liked direction:** layered red/black or purple effects with curved directional shapes, expanding rings, brief bright releases and quick dissipation (a visual preference, not permission to change existing animations). [OP 2026-10-14](Owner%20preferences.md)
- **Speedsters:** Reverse-Flash-style trail (body ribbon + afterimages) in each speedster's own colour; A-Train keeps the blue running blur, Reverse-Flash the red; their idle blur was reduced 15%. [OP 2026-10-10](Owner%20preferences.md). **No see-through afterimages in The Flash cutscene.** [OP 2026-10-17](Owner%20preferences.md)
- **Green Lantern:** green aura, no green outline. [OP 2026-10-17](Owner%20preferences.md)
- **Superman-Prime:** gold, non-mesh glare/shine effect. [OP 2026-10-25](Owner%20preferences.md)
- **Tool:** VFX Forge for effects. [OP 2026-10-17](Owner%20preferences.md), [RI](INDEX.md)

## Animation

- **Default walk/run is the BZ1 Movement Animation Pack (322).** Stylised heroes are reworked on top of it; **flying characters stay exactly the same**; walking and running must look clearly different. Supersedes the Loco190 default (2026-10-10). [OP 2026-10-21](Owner%20preferences.md), [Movement pack 322](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md). (The [Studio operating contract](../../14%20Studio%20Production/Studio%20Playbook/Studio%20operating%20contract.md), dated 2026-10-17, still says "Preserve Loco190": read that as BZ1.)
- **Tool:** Eclipse Animator is the primary animation and camera tool, based on references; Blender stays available for justified interchange. Supersedes the Blender-only animation route. [OP 2026-10-17](Owner%20preferences.md), [RI](INDEX.md)
- **Crouches and kicks (hard requirement):** a crouch pitches the leg up into the torso so it reads as a bent knee, never the splits (hip roll 20° or less when the root drops more than 0.6 studs); kicks are whole-body with 0.15-0.3 s anticipation, hip/torso rotation, counter-lean and a planted, pivoting support foot. [Owner standard 2026-10-17](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- **No twitches or pops, planted feet that never slide, readable pacing:** hold key poses, give big moves anticipation and settle time, never cram several actions into a blink. [OP 2026-10-16](Owner%20preferences.md)
- **Snap:** strikes 4-8 frames, flurries with real hit reactions, little slow motion, no dead holds; author clean curves instead of heavy runtime smoothing. [OP 2026-10-11 (Spider197)](Owner%20preferences.md)
- **Fluidity and weight:** whole-body movement and elasticity ("that groove, that same twist, that same feel"): successive breaking/overlap, hip-shoulder coil and explosive unwind, clean arcs, squash/stretch within R6, anticipation, apex hang, settle. [OP 2026-10-25 (Haymaker)](Owner%20preferences.md)
- **R6 limits:** use real rigid-R6 body mechanics and a support/contact ledger; diagnose twitches before adding smoothing or keys; preserve approved locomotion. `CLAUDE.md` (2026-10-16/17)
- Do not reapply the reverted animation199 experiment; research requests do not authorize rewriting live animations. [OP 2026-10-11, 2026-10-16](Owner%20preferences.md)

## Cutscenes and ultimates

- **Direction:** every shot needs a purpose, readable timing and actor/support/prop/effect continuity; do not replace careful direction with longer duration or extra effects. [OP 2026-10-19](Owner%20preferences.md)
- **Length:** about 40 s per remade cutscene unless told otherwise. [OP 2026-10-16](Owner%20preferences.md)
- **Quality bar:** read [Cutscene and VFX references](../../91%20Shared%20References/Reference%20Collections/Cutscene%20and%20VFX%20references.md) first for every ultimate or cutscene. [OP 2026-10-11](Owner%20preferences.md). The [cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md) is flexible guidance, not a formula. [OP 2026-10-11](Owner%20preferences.md)
- **Presentation:** cutscene subtitles are plain white text with movie-style black letterbox bars. [OP 2026-10-11](Owner%20preferences.md). Voice-line subtitles are white text with no background. [OP 2026-10-25](Owner%20preferences.md)

## UI

- **Figma first**, match the [UI style guide](../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md); all UI art made in Figma (no hand-built shape icons). [RI](INDEX.md), [OP 2026-10-10](Owner%20preferences.md)
- **Look:** reuse the Theme089 Figma chrome (window art, gold PanelArt, bevel buttons, badges) with [Inked Steel](../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md) as the skin ("comic-ish but realistic-ish"); build from the Claude Design canvas's exact values. [OP 2026-10-12](Owner%20preferences.md)
- **No "AI look" borders:** no rounded rectangle with a thin coloured outline stroke and corner glints (examples: VIP ACTIVE pill, [VIP] tag, Weekly Mega Pack card, ALL HEROES / CUTSCENE buttons). [OP 2026-10-25](Owner%20preferences.md)
- **Never make HUD panels or buttons bigger** when changing UI; test self-sizing (AutomaticSize) panels in Play. [OP 2026-10-25](Owner%20preferences.md). (The 2026-10-12 one-off enlargement of ability buttons and the health area was a specific request, not a standing rule.)
- **Text:** Oswald Bold, caps, black outline everywhere [OP 2026-10-10](Owner%20preferences.md); readable sizes, except the combat ability cards (X/C/V/G/Q) keep their original size [OP 2026-10-10](Owner%20preferences.md); Inked Steel screens use the canvas sizes exactly (ExactType224), older screens keep the 191 readability rule [OP 2026-10-13](Owner%20preferences.md).
- **Shadows:** soft, blurred, offset bottom-right (4,5 px, blur 5, 80% black); never the hard offset shadow. [OP 2026-10-12](Owner%20preferences.md)
- **Ability cards:** colour-coded by type (blue ranged, red close up, green hold and release), black body with coloured top and bottom edge, exact existing card style. [OP 2026-10-10](Owner%20preferences.md)
- **Hero cards and HUD:** rarity background colours (Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, Special white); health/ultimate fills follow the slanted gold outlines, darker at the bottom, with a sliding red damage trail; TAB scoreboard shows the current character's head only. [OP 2026-10-10 / 2026-10-11](Owner%20preferences.md)
- **Art:** real Roblox hero renders, never AI-generated art or cheap vector silhouettes; previews frame the body, not weapons. [OP 2026-10-10](Owner%20preferences.md)

## Models and skins

- **Smooth and sculpted, never faceted:** shade smooth, 24+ segments on curved forms, FBX exported with smoothing; reviewers zoom in and fail any facet. Architecture keeps crisp edges only where real hard edges exist. [OP 2026-10-11](Owner%20preferences.md)
- **Bodies:** every hero, female included, uses the same blocky R6 body (no curved Woman package, no slim-waist shells; supersedes the 151/181 female bodies). [OP 2026-10-24](Owner%20preferences.md). Doomsday/Hulk/Beast Boy use classic Roblox avatar bodies with catalog clothing and accessories, no rounded muscle shells (the Blender rework is superseded). [OP 2026-10-10 correction](Owner%20preferences.md)
- **Hair:** never design or model hair; use the best-matching, high-quality real catalog hair (UGC allowed), not the basic classic free hairs. Refines the 2026-10-24 rule. [OP 2026-10-25](Owner%20preferences.md)
- **Skin construction (lantern method):** keep the hero's own base head pieces (cowl, jaw, hair, cape) and the slim blocky R6 body; print a bold flat comic suit as Figma clothing or a decal panel with real shading, seams and highlights; add only thin fabric panels, belt, boots, gauntlets, emblem and true signature props. **No bulky 3D armour shells.** Narrows the same day's earlier "model more of the suits as real 3D parts". [OP 2026-10-25](Owner%20preferences.md)
- **Specific:** OG Captain America uses only a striped heater shield on the arm (round shield hidden) [OP 2026-10-25](Owner%20preferences.md); Green Lantern's white lenses sit recessed inside the mask openings [OP 2026-10-24](Owner%20preferences.md).

## Maps and world

- **Edges:** a plain animated energy barrier (ForceField material walls and ceiling). Supersedes the styled glow-band border lines of the same day. [OP 2026-10-10, newest](Owner%20preferences.md)
- **Loading:** everything loads and stays loaded, no void at map edges [OP Maps](Owner%20preferences.md); Skip must never expose grey or missing content, joining should be fast [OP 2026-10-24](Owner%20preferences.md).
- **Map identity:** Gotham dark and gritty at night, characters must not glow; Metropolis bright art deco with animated ad screens and a monorail [OP 2026-10-10](Owner%20preferences.md). Kahndaq gritty and sandy, gold only as a rare accent, animated fire, sphinx centrepiece, terrain sand, visible carpets and coins (supersedes the "include gold" emphasis) [OP 2026-10-11](Owner%20preferences.md).
- **Lobby:** "scream heroes", spacious open centre, 2× statues away from walls, 6 DC + 6 Marvel heroes; RMB rotates the camera the normal Roblox way, no auto-follow. [OP 2026-10-10](Owner%20preferences.md)
- **Night-map ambience:** some lit windows flicker; rare dark silhouette ghosts pass behind lit windows (not glowing ghosts). [OP 2026-10-25](Owner%20preferences.md)
- **Pace:** ship a playable version early and polish in place rather than long review loops. [OP 2026-10-25](Owner%20preferences.md). Maps are detailed and textured and every model is reviewed by subagents [OP 2026-10-11](Owner%20preferences.md); review in Studio before telling the owner it is done [OP 2026-10-11](Owner%20preferences.md).

## Audio and voice

- Spawn voice lines play every spawn; other lines stay occasional. [OP 2026-10-12](Owner%20preferences.md)
- Other players' lines audible nearby without a jumble; your own lines subtitled bottom-right. [OP 2026-10-12](Owner%20preferences.md)
- Remove the Battle Beast hit sound. [OP 2026-10-25](Owner%20preferences.md)

## Moderation (the account had a ToS warning)

- Never put in any texture or image: web addresses or anything domain-like, hashtags, @handles, social-media names, phone numbers, "call/text/visit", mail-in money offers, dating or romance, diet or weight loss, self-harm words (e.g. "Suicide Slum"), gambling. Check every generated sign, ad, newspaper or poster before importing; imports upload textures even when the import fails. Real brands and IP are allowed. [RI](INDEX.md)
- Voice lines avoid wording moderation can read as harm to children. [OP 2026-10-12](Owner%20preferences.md)

## Shop, economy and release

- Character Pack odds: Common 50 / Uncommon 25 / Rare 14 / Legendary 8 / Mythical 3 (supersedes the 2026-10-10 rare-only odds); 1,750 Credits; revolving daily shop (3 skins + pack); Mythical gets special effects and a slightly longer reveal. [OP 2026-10-13 / 2026-10-10](Owner%20preferences.md)
- Public release is limited to [Public release](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md); the owner and chick291947 keep full access. Releasing anything new is the owner's call. [OP 2026-10-10](Owner%20preferences.md)

## Workflow and safety

- **Never save or publish the place.** Remind the owner to press Ctrl+S, then Publish. No automatic publishing. [RI](INDEX.md), `CLAUDE.md`
- **Back up any script before editing it** (`ServerStorage.UltimateBackups/<Name>_preNNN`). [RI](INDEX.md)
- **Only change what was asked;** don't remove existing features. Research or knowledge requests never authorize live-game changes. [RI](INDEX.md), [OP (repeated 2026-10-14 to 2026-10-24)](Owner%20preferences.md)
- **The owner is not a programmer:** do the technical work; give short click-by-click steps only when he must act. [RI](INDEX.md)
- **The vault is mandatory for every task:** read the rules and task notes first; record every change in the relevant note and [Timeline](../History/Timeline.md); unfinished work goes to [Open issues](../History/Open%20issues.md). `CLAUDE.md` (2026-10-10)
- **Reference-first:** open and actually inspect relevant footage and images before any visual creation, keep receipts, and never claim visual completion from code runs or self-scores; motion needs normal-speed review. [Reference-first workflow](../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) (2026-10-16), `CLAUDE.md`
- **Tools per job:** Blender for models, Figma for flat art and UI, Eclipse for animation and cameras, VFX Forge for effects. Blender is an addition, not a replacement priority. [RI](INDEX.md), [OP 2026-10-17 / 2026-10-24](Owner%20preferences.md)
- **Honesty:** don't promise perfection, claim model training or claim the whole library was viewed; state what was actually inspected and tested. `CLAUDE.md`, [OP 2026-10-16](Owner%20preferences.md)
- **Don't change model, permissions or account settings** to save cost. `CLAUDE.md`
- **If Roblox Studio closes, reopen it** and continue. [OP 2026-10-16](Owner%20preferences.md)

## Studio etiquette

- Don't fight the owner for the mouse; if he is playing or clicking, wait. [RI](INDEX.md)
- Studio's 3D importer rescales and rotates FBX files: apply Blender's true sizes (truth.json) after import. A blank white import window means Studio needs a save and restart. [RI](INDEX.md) (see [Importing into Studio](../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md) for the second-Studio workaround used for the Batcave)
- Check missing faces (single-sided rendering) with backface culling before export. [OP 2026-10-11](Owner%20preferences.md)
- Tested project lesson, not an owner rule: never raycast against Box-fidelity visual meshes; use the collision proxies ([Timeline 2026-10-25](../History/Timeline.md)).

## Spinoff modes only

These apply to the SMASH Ricochet and Backstretch modes, not the main fighter: one signature ability per hero (relaxed in Ricochet for Superman, Vader, Wolverine and Green Lantern), normal Roblox camera, ability on Space in Backstretch. [OP 2026-10-18](Owner%20preferences.md), [SMASH Ricochet](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/SMASH%20Ricochet.md), [SMASH Backstretch](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/SMASH%20Backstretch.md)
