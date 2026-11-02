---

title: Owner preferences

tags: [taste]

date: 2026-10-11

---

# Owner preferences



## Visual style

- Effects must be geometry-built, physical, high-detail (Blender meshes + Figma textures). No flat picture sprites as the body of an effect.

- Colours match the element (fire = orange to deep red, Reverse-Flash = red). No blinding white or heavy bloom. Nothing that blocks the screen.

- Craters and cracks should clear fast; no lingering effects.

- Props and buildings: high-detail meshes, not part-built blocks.

- "Injustice: Gods Among Us in Roblox form."



## Maps

- 2026-10-10: Gotham is dark, gritty, night lighting; characters must not glow.

- Metropolis: bright, optimistic art deco, Times-Square style animated ad screens, a monorail.

- Everything should load and stay loaded, even far away. No void at map edges.



- 2026-10-10: map edges are visible animated energy barriers, edges glowier than the wall (Rematch / PUBG storm style), not invisible walls. Glow band on the ground AND along the ceiling edge; strong vertical gradient so the middle of the wall is barely visible; borders follow the ground; textures, not neon bricks.

- 2026-10-10 (newer): the wall gradient must be smooth (no visible steps) and the ceiling must be a VISIBLE energy roof, not just an invisible cap.

- 2026-10-10 (newest, overrides the lines above): drop the styled border; the map edge is a plain animated energy barrier (ForceField material walls + ceiling).



## Lobby (Hall of Justice)

- Must "scream heroes".

- 2026-10-10: spacious, with a big open centre, statues well away from the walls, 2x size statues.

- 6 main DC heroes and 6 main Marvel heroes on display; all heroes in the menu.

- RMB rotates the camera the normal Roblox way; the character faces the way it walks. No auto-follow camera.



## Cutscenes and ultimates

- Every ultimate is a full cinematic and uses Blender models and Figma textures for effects.

- Speedsters get the Reverse-Flash style trail (body ribbon + afterimages) in their own colour.

- 2026-10-10 (final): idle twitch for The Flash (real-model clones), A-Train (blue) and Reverse-Flash (red). Blurs fairly opaque, not faint.

- 2026-10-10: The Flash's copies (idle twitch and running) are see-through clones of the REAL character model, no colour tint.

- 2026-10-10: A-Train keeps the BLUE coloured running blur and Reverse-Flash the RED one (the original coloured afterimages).



- 2026-10-10: Reverse-Flash and A-Train idle blur reduced 15% (visibility about 38-51%).



## Abilities

- 2026-10-10: no RMB abilities. Every special is a movement dash on Q (2 s cooldown), no damage, same VFX where the old special already moved the hero. No flying specials. Speedsters keep their old side ability. See [Q dash](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md).

- 2026-10-10: grapple heroes always grapple (never dash). Spider-Man and Batman: 4 s cooldown, much shorter reach, zip only when the aim-assist circle is white.

- 2026-10-10: dashes keep the hero's own old dash look exactly; heroes without one get a directional dash animation. The generic afterimage/ring/streak look was rejected ("look terrible").

- 2026-10-10 (newer, overrides): plain dashes DO need effects, and they must make sense for the hero (Iron Man thrusters, Thor lightning, Superman sonic boom...). No avatar copies.



## Animation

- 2026-10-10: every regular hero (Spider-Man, Batman and the like) uses the Loco190 walk/run. Walking and running must look clearly different.
- 2026-10-21 (owner, overrides the Loco190 line above): "make this the default walking and running animation pack, and then for the different characters that have stylistic features rework them but completely based off of this new movement animation pack. Make sure to keep the flying characters the exact same." The purchased Movement Animation Pack (BZ1 Studios) is the default walk/run; stylised heroes are rebased on it; fliers are untouched. Walking and running must still look clearly different. See [Movement pack 322](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md).



## Arena AI pace — 2026-10-11

- Bots should sprint and stay active searching for fights, not linger or slowly follow an enemy. They should sometimes time parries. [Arena AI](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md) records the implementation and tests.



Related: [Rules for Claude](INDEX.md)



- 2026-10-10: Doomsday, Hulk and Beast Boy must look like proper blocky Roblox avatars, following the supplied Hulk and Doomsday references. Owner wants Codex to design and implement them directly. No rounded full-body muscle shells.



## 2026-10-10 — Owner correction: Roblox assets only for avatar rework

Owner explicitly rejected the Blender approach for Doomsday, Hulk, and Beast Boy. Use actual classic Roblox avatar bodies with found Roblox clothing and accessories. The earlier AvatarReworkCodex Blender package is superseded and must not be installed as the approved redesign. Catalog candidate IDs were gathered; appearance, asset loading, and fitting still require verification. Studio MCP currently reports no connected studios, so no live avatar modifications or tests have occurred.



## UI (2026-10-10)

- All UI art made in Figma (no hand-built shape icons). Hero cards: owner reference card (11 UI and UX/SMASH UI/refs/owner-73), rectangle is fine, background colour = rarity: Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, Special white (Superboy-Prime); a coloured rarity key sits on the hero page, heart + fist icons with numbers, no stars, little empty space, varied poses per hero. Text must be readable (names capitalised, bigger info text) across all UI, EXCEPT the combat ability cards (X/C/V/G/Q), which keep their original text size (owner 2026-10-10).



## Release (2026-10-10)

- Public release is limited to the lists in [Public release](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md); everything else is saved for future updates. The owner and chick291947 keep full access (CrazyMixedGamerYT removed 2026-10-10).

- 2026-10-10: ability cards are colour-coded by type (blue ranged, red close up, green hold & release) and must keep the exact existing card style; only the colour changes. Owner approved the current look: black body with a coloured top and bottom edge (screenshot 2026-10-10).



## Shop and packs (2026-10-10)

- Revolving daily shop (3 skins + Character Pack). Packs: 1,750 Credits, rare odds (Legendary 8%, Mythical 3%), Mythical gets special effects and a slightly longer reveal, hero card jumps out.

- Art must use our real Roblox hero renders, never AI-generated art or cheap vector silhouettes. Put real effort in.

- All UI text uses the same font as the menus (Oswald Bold, caps, black outline).

- The tear must look realistic and animate the tip tearing off.

- Previews: the character is the priority (frame the body, not weapons).



## Context usage (2026-10-11)

- Owner explicitly wants Codex to read SmashBrain from now on to reduce usage. Read indexes/rules and task-specific notes first; use focused searches and sections, reuse current context, and inspect raw scripts/transcripts only when necessary. The current vault is RobloxGames/SmashBrain; direct filesystem reads are available. The Obsidian MCP connector currently points to the older vault.



- 2026-10-11: Egyptian Village becomes KAHNDAQ (Black Adam's nation). Maps must be as detailed as possible, textured, colour scheme includes gold, inspired by references but fitting the game; every model is reviewed by subagents.



## Model style: smooth and sculpted, never faceted (2026-10-11)

- Owner rejected low-poly, faceted assets (Kahndaq planter bushes and clay jars showed flat triangle facets, screenshot 2026-10-11). **Every model must be purely rounded, smooth and sculpted**: no visible facets on anything organic or curved (plants, leaves, palms, jars, pots, pottery, fabric, statues, flames, rocks, dunes, coins, jewellery).

- Blender rule: shade smooth on every curved surface, enough segments that silhouettes read round (spheres/jars 24+ segments, cylinders 24+), subdivision or sculpt-style rounded forms for foliage (soft rounded leaf clusters, not icospheres), and export FBX with smoothing (`mesh_smooth_type='FACE'`). Architecture keeps crisp edges only where real hard edges exist (auto smooth about 35°, bevels with smooth shading).

- Reviewers must zoom into renders and fail any faceted surface.



## Kahndaq art direction correction (2026-10-11, after first Studio look)

- Owner wants a **grittier, dirtier, sandier** village. **Not too much gold or colour.** Overrides the earlier "colour scheme should include gold" emphasis: gold is a rare accent only (a few key pieces), paint is faded and sparse.

- Ground texturing had too many different colours (rings, medallions, coloured borders, gold strips). Rework it as a mostly uniform, dusty, sand-covered paving with dirt, grime, sand drifts and wear; minimal pattern.

- Fire must be **animated** (no static flame meshes).

- The Black Adam statue is removed; the plaza centrepiece is a **sphinx**.

- 2026-10-11: Kahndaq should be a bit bigger (scaled 1.2x). Too much colour on the ground is confusing; too much colour on walls and everything else too.

- 2026-10-11: cutscene/VFX references are the quality bar for every future ultimate/cutscene (read 91 Shared References/Reference Collections/Cutscene and VFX references.md first).

- 2026-10-11 (Kahndaq196 first look): floor textures must blend organically (no patchwork of separately textured tiles) -> walkable sand is Roblox Terrain. He wants VISIBLE old carpets, rags, gold coins and jewellery on the ground (the "few" cap was too strict). Everything must be positioned properly; review in Studio before telling him it's done. Missing faces (Roblox single-sided rendering) must be checked with backface culling before export.



## Scoreboard (2026-10-11)

- Use existing UI style and Figma. Hold TAB to list humans and bots with vanquishes and assists; plausible Roblox usernames for bots, listed until replaced.

- Show **head only of the character currently used**, including AI, rather than account thumbnails or full-body renders.



- 2026-10-11: thumbnail/icon art follows the supplied polished illustrated Roblox examples: block bodies, expressive faces, dynamic perspective, saturated effects. Requested SpongeBob, Superman, Spider-Man, Wolverine, Homelander and A-Train. See [references](../../91%20Shared%20References/Reference%20Collections/Thumbnail%20and%20icon%20references.md).



- 2026-10-11: health/ultimate fills must conform to the slanted gold outlines and shade darker at the bottom. Lost health turns into a red trailing segment that shrinks with a sliding damage animation. Figma first.





- 2026-10-11: Other fighters should move very smoothly, without snappy/laggy animation. Reduce abilities' damage by 10%; implemented while preserving basic attacks. See [Movement](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md) and [Game balance](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md).



## Cutscene and animation notes — 2026-10-11

- The owner requested a reusable [cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md) based on the [Wydkendrixk video](../../91%20Shared%20References/Reference%20Collections/Wydkendrixk%20cinematic%20reference.md). Strong camera work, dynamic angles, readable action and dramatic endings; check rig, timing, effects and cleanup rather than promise artifact-free results.

- The complete [animation quality workflow](../../02%20R6%20Animation/Production%20Guides/Animation%20quality%20workflow.md) was supplied for Obsidian notes, not immediate implementation. Reading it does not authorize changes. Preserve approved animation style; do not automatically reapply the reverted animation199 experiment. Future authorized work follows Inspect → Fix → Test → Improve → Report and the requested final format.



- 2026-10-11: The cinematic master prompt is flexible guidance, not a formula every cutscene must follow exactly. Adapt pacing, shot order, camera work and effects to each character and story; preserve explicit requirements and technical safeguards.

- 2026-10-11 (Spider197): cutscene movement was too stiff and too slow. Wants quicker movement and better fighting: snappy strikes (4-8 frames), flurries with real hit reactions, little slow-motion, no dead holds. Lesson: heavy runtime smoothing (8 passes) and a low per-frame rate limit dull the snap; author clean curves instead.

- 2026-10-11: Cutscene subtitles = plain white text; cutscenes get movie-style black letterbox bars.

- 2026-10-12: Spawn voice lines must play every spawn (other lines stay occasional).

- 2026-10-12: Players cannot open the M menu during a match.

- 2026-10-12: Only G abilities may knock down (X/C/V never knock down).

- 2026-10-12: Rounds start automatically on a 15 s countdown + 10 s map vote; PLAY only marks you ready; no testing spawn option.

- 2026-10-12: Voice lines must avoid wording moderation can read as harm to children (Wolverine 'more kids I have to put down' was removed).

- 2026-10-12: New UI must reuse the game's Theme089 Figma chrome (window art, gold PanelArt, bevel buttons, badges), not a fresh flat style.

- 2026-10-12: Other players' voice lines audible nearby (no jumble), own lines subtitled bottom-right; all ability cooldowns +20%; only G knocks down or stuns; punches slow more, very short tail.

- 2026-10-12: UI should be comic-ish but realistic-ish. Direction: [Inked Steel](../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md), applied as a skin over the Theme089 chrome.

- 2026-10-12: UI must be built from the Claude Design canvas's exact values (sizes, gradients, slants, strokes), not approximated.

- 2026-10-12: UI shadows are SOFT (blurred), a bit strong, offset toward the bottom-right (4,5 px, blur 5, 80% black). Never the hard offset shadow. Applies to lobby buttons and the in-game HUD.

- 2026-10-12: No M MENU button and no old top match banner; ability buttons bigger, raised off the screen edge, slightly bigger text; health area bigger.

- 2026-10-13: Inked Steel screens use the canvas text sizes exactly (attribute ExactType224 exempts them from the 191 readability raise). Older screens keep the 191 rule until they are redesigned.

- 2026-10-13: Owner wants combat moves fast and punchy ("boom boom bam"), not slow; use short beats + hit-stops rather than slow-motion. (Overrides the earlier "slow it down" for Batman G.)

- 2026-10-13: Character Pack must include Common; most pulls Common (Common 50 / Uncommon 25 / Rare 14 / Legendary 8 / Mythical 3).



## VFX examples — 2026-10-14



- Owner explicitly likes the [three new VFX clips](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20cinematic%20research%20library.md): layered red/black or purple effects with curved directional shapes, expanding rings, brief bright releases, and quick dissipation. Treat this as a visual preference, not permission to change existing animations or infer unknown source assets. Keep hero identity and readable action. The research note separates observations from proposed construction.



## VFX and animation research depth — 2026-10-14



- Owner requests an extensive deep dive into VFX, including non-mesh techniques and VFXForge, and an equally deep animation guide; at least 10,000 words for each. Study particles, beams, trails, flipbooks and hybrid approaches rather than imposing a geometry-only research restriction. Retain readable action and character identity.

- Owner explicitly approved the working alternative downloader when Save4k fails.

- These requests expand the knowledge base; they do not authorize reapplying reverted animation experiments or changing current gameplay. See the [deep dive index](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20animation%20deep%20dive%20index.md).



## Extended VFX reference research - 2026-10-14



- Owner explicitly requested at least twenty minutes of active searching for more references and visually impressive VFX. The [visual reference hunt](../../91%20Shared%20References/Reference%20Collections/VFX%20visual%20reference%20hunt.md) records a 21-minute pass, downloaded media, sampled review scope and access limits. Continue to treat this as knowledge-base research, not permission to change approved animations or gameplay.



## Broad quality research — 2026-10-14



- Owner requested a major knowledge-base expansion covering successful Roblox games/developers/studios, UI, VFX, cutscenes, animation, Blender modeling, Figma, gameplay, and useful tools for ChatGPT/Claude/Studio.

- Required at least 100 references with at least 900 words each, plus an extensive database for every roster character and further UI training material. Detailed observation must remain truthful: measured file dimensions and timestamps are separate from estimates or proposed settings.

- Use sustained research and parallel helpers, then integrate usable notes and references. This is research authorization, not permission to reapply reverted animation work, install plugins, or change gameplay. See [Quality Expansion](../../90%20Research%20Archive/Campaigns/Quality%20Expansion/INDEX.md).

## Arena fighter research archive — 2026-10-14

- Owner wants SmashBrain expanded toward roughly 30 GB with **written research plus tutorial/reference videos**. Do not inflate the archive with duplicate media, padding, or raw 3D models/materials/HDRIs. The mistaken raw asset collection was moved outside the vault and is excluded from the target.
- Add deeper 3D modeling, Blender animation, map building, UI/Figma and combat production knowledge. Research should suit a superhero arena/battlegrounds fighter with character movesets, using Jujutsu Shenanigans as a genre comparison. Emphasize repeated combat quality, counterplay and readable effects alongside cinematics.
- Owner authorized downloads of the previously recommended plugin tools, excluding Figma, the existing Blender integration, GitHub integration, VFX Forge and Rojo. Download availability and runtime compatibility remain separate; no new paid purchase is implied. See the [actual package status](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Tools/Plugins%20and%20tools.md).
- This pass adds research and local download packages only. It does not authorize automatic game changes or a return to reverted animations. See [Deep Archive](../../90%20Research%20Archive/Campaigns/Deep%20Archive/INDEX.md).


## Showcase research priority — 2026-10-15

Research finished VFX showcases, cinematic clips and anything with a strong visual preview as well as tutorials. Study the visible result and explain its appeal; tutorials and breakdowns help investigate how to achieve it. Keep written research plus tutorial/reference videos as the expansion scope, not raw asset packs.

<!-- knowledge:graph-preference -->
## Connected SmashBrain expansion — 2026-10-15

Owner confirmed: expand the existing SmashBrain vault for Roblox and SMASH Universe. Use the supplied large, colored knowledge graphs as organizational inspiration. Build substantive topic clusters and meaningful links between research, concepts and character records; keep evidence scope explicit. The friend’s E-RIDE work remains outside this expansion. [Reference screenshots](../../91%20Shared%20References/Reference%20Collections/Vault%20design%20references.md) · [Knowledge home](../../14%20Studio%20Production/Knowledge/INDEX.md).
<!-- /knowledge:graph-preference -->

<!-- knowledge:graph-feedback -->
## Graph depth feedback — 2026-10-15

Owner said the graph connections still looked similar after the initial expansion. Prioritize genuinely deeper subject relationships and substantive knowledge growth; a large number of links to broad indexes is not the same as a much larger knowledge base. [Actual graph and visual direction](../../91%20Shared%20References/Reference%20Collections/Vault%20design%20references.md).
<!-- /knowledge:graph-feedback -->
- 2026-10-16 (owner): the new Green Lantern cutscene must be original — not built off the Flash v250 cinematic.
- 2026-10-16 (owner, GL v251 review): quality is "AWESOME" but the scene is boring. Wants MORE constructs and really cool ones (not just shield/restraint/portal/cannon). The battery power-up must be the finale. Mogo must actively do something (blast/attack), not just send a pulse. The construct before "Sector secure" (cannon disassembly + rings) is lame and needs a stronger final image.

<!-- development:owner -->
## 2026-10-15 — Broader research and specialist agents

The owner said the graph still looked the same size and requested substantial expansion across all development aspects. They explicitly authorized research helpers, then requested powerful category-specialized subagents grounded in Obsidian. They subsequently asked to continue adding research and references after an accidental PC shutdown. Build useful connected knowledge, role-specific retrieval/methods/evaluation and reviewed learning; do not fabricate empty nodes or claim permanent model training. Keep this scope Roblox/SMASH Universe; the separate E-RIDE project remains excluded.

[Specialist roster](../../14%20Studio%20Production/Agents/INDEX.md) · [Verified work and limits](../../14%20Studio%20Production/Knowledge/Development/Expansion%20report.md)
<!-- /development:owner -->
- 2026-10-16 (owner): GL v253 finale = a giant GL titan built from battery power (picked over dragon / orbital fist); approved beat plan: construct combo (fist, gatling, hammer, grab hand, portal), Corps constructs (glove, artillery, chains), Mogo orbital beam, battery charge, titan punch, lantern prison + sky emblem ending.
- 2026-10-16 (owner): new Flash cutscene (v254): keep the same running technique (in-game sprint through continents) and make it satisfying. The Earth zoom on Flash's trail must transition perfectly into Flash running; do NOT slow down the final punch; add a barrage of punches and combos.
- 2026-10-16 (owner): after GL and Flash, rework Spider-Man's cutscene and make it 40 seconds.
- 2026-10-16 (owner): after Spider-Man, remake Superman's cutscene, then Batman's — around 40 seconds each.
- 2026-10-16 (owner, GL v253 review): the ending where the Corps members instantly dash into position looks awkward (they must travel smoothly / be placed believably). Replace the titan finale with a giant construct DRAGON (supersedes the titan pick).
- 2026-10-16 (owner): "improve vfx" (applied to the GL cutscene first, same layered treatment for Flash v254): lock-in flares on construct pieces, dissolve motes, layered impact stacks (burst + shockwave + arc + sparks + ground cracks), gatling muzzle flashes, beam/breath ripples.

<!-- atlas:owner -->
## 2026-10-16 — Cinematics and AI VFX research expansion

The owner requested substantially more connected research, prioritizing cutscenes, animation, famous character candidates including Larfleeze and Omni-Man, gigabytes of useful references, and hours of study on VFX creation, quality, design, appearance, animation and how AI can author effects. Continue the existing SmashBrain vault with substantive notes and meaningful links. The new campaign targets240active minutes, separate from the earlier completed pass; count only actual active work and do not double-count helpers.

[Campaign index](../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/INDEX.md) · [Actual time and outputs](../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Records/progress.json)
<!-- /atlas:owner -->
- 2026-10-16 (owner): new cutscene queue: Ant-Man (smooth transition into the quantum realm with atoms, rapid shrinking/growing combos, finale as a GIANT Ant-Man) -> Deathstroke -> Bane -> Joker -> Green Arrow -> Goku -> Darth Vader (~40 s each unless told otherwise).
- 2026-10-16 (owner): "slightly rework all of them, according to all the obsidian data regarding each category" — vault-driven polish pass over every new cutscene, per category (VFX, cinematography/lighting, animation, audio/UI).
- 2026-10-16 (owner): "direct everything extremely well, make sure animation is fluid. Use the vault EXTENSIVELY using references, videos, EVERYTHING. And continue to make a lot of cutscenes for the remaining characters that are currently available of the 60." Shared brief: Blender/CUTSCENE_BRIEF.md.
- 2026-10-16 (owner): "if roblox studio ever closes just open it back up again" — reopen Studio yourself and continue.
- 2026-10-16 (owner): "extremely random and weird animation things... twitchy movement, improper footwork and sometimes some stuff happen too fast and are hard to grasp." -> every cutscene: no twitches/pops, planted feet that never slide, readable pacing (hold key poses, give big moves anticipation and settle time, never cram several actions into a blink).

<!-- r6-reference-first-20261017 -->
## 2026-10-16 — Mandatory Obsidian retrieval, R6 craft and non-mesh effects

Owner: "claudes animation still sucks, it's r6 animation is weird and twitchy looking, and has weird footwork and still doesnt use non-mesh 3d more often." Requested extensive research and prompting focused on improving Claude's R6 and anime-style production.

Owner: "tell claude that it has to listen to obsidian, it has to learn the animating from obsidian, look at the thousands and gigabytes of footage and reference and image when making something, it has to be perfect."

Apply the [mandatory reference workflow](../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md). Actual relevant media inspection is required, even when a summary note exists. Maintain exact reference receipts, diagnose twitches and footwork at their actual stage, use rigid-R6-compatible body mechanics, and visually review the delivered result. The quality bar requires iteration and honest evidence; it does not justify false claims of perfection or viewing the whole library.

Use spatial non-mesh VFX more deliberately: particles, beams, trails and flipbooks, with coherent origins, depth, direction and phase timing. This supersedes the old blanket geometry-only/no-sprites instruction, including the stale line corrected in Blender/CUTSCENE_BRIEF.md. Meshes remain appropriate for solid constructs/props and required silhouettes. Preserve approved locomotion/UI and G-only control denial. This request changes research and instructions; it does not authorize rewriting live animations.
<!-- /r6-reference-first-20261017 -->
- 2026-10-16 (owner): Green Lantern - "the mogo blast should be the ending and it should be a much much larger blast and should be shown from a bit of an angle that can show how massive the beam is and it should last longer".

<!-- encyclopedia-20261017 -->
## 2026-10-17 — Whole-vault doubling and Roblox knowledge

Owner clarified: “literally double everything we have,” adding Roblox DevForum information, API coverage, development skills/code, animation research again and non-mesh 3D VFX. This broadens the baseline from the last focused VFX pass to the whole vault. Track documents, words, connections, media and bytes independently; distinguish licensed imported documentation from authored research and tested implementation. Maintain meaningful provenance and avoid duplicates or padding. The [new encyclopedia](../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/INDEX.md) records coverage and remaining gaps. This remains knowledge-base work; no live-game changes are implied.
<!-- /encyclopedia-20261017 -->
- 2026-10-17 (owner): "The VFX and animation quality is still lacking for Flash, Superman, Bane, and a bunch of the characters. I need you to follow each and every VFX note in obsidian each and every animation note in obsidian." -> build one checklist from every VFX/animation note, audit each live cutscene against it (Flash, Superman, Bane first), fix every failure, show evidence.
- 2026-10-17 (owner): kicks are lacking: just a leg raise. Kicks need whole-body movement and anticipation. Crouches look like the splits; instead the leg should pitch up into the torso so it reads as a bent knee (reference image). Hard rule: [R6 crouches and kicks owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).
- 2026-10-17 (owner, overrides older VFX lines): "I want non-mesh 3D VFX for everything except Green Lantern." Every effect (energy, light, fire, smoke, dust, sparks, streaks, auras, beams, rings, shockwaves, impact stars) is built from spatial non-mesh VFX: ParticleEmitters, Beams, Trails, flipbooks, with real 3D origins, depth and direction. Green Lantern's constructs stay mesh. Solid physical objects (props, weapons, costume pieces, sets) are not VFX and stay meshes.
- 2026-10-17 (owner): Green Lantern: remove the green outline and give him a green aura instead, like Green Lantern is supposed to have.

<!-- motion-atlas-20261017 -->
2026-10-17: Owner requests tripling the current vault, with real-life movement, mangaka/anime/cartoon craft and character combat identity. Continue actively without a new automation. [Motion, manga and character atlas](../../90%20Research%20Archive/Campaigns/Motion%20Manga%20and%20Character%20Atlas%202026-10-17/INDEX.md)
<!-- /motion-atlas-20261017 -->
- 2026-10-17 (owner): no see-through afterimages for The Flash cutscene (keep them off).

<!-- studio-capability-20261017 -->
2026-10-17: Owner requests Claude to operate at a professional studio standard across scripting, movesets, character knowledge, physics/gravity, playability, likability and sustainable game operation, with less redundant usage while preserving quality. Apply the [studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md), focused relevant references and actual acceptance evidence. The following graph request asks to triple the latest verified 7,803-note baseline to 23,409 real notes; distinguish imported reference, original research and tested work. No live-game or model/account-setting changes are implied.
<!-- /studio-capability-20261017 -->
- 2026-10-17 (owner): "Could you tweak the game a bit. Idk what could be better but make sure gameplay is good and fun, M1s, maybe even the M1 animation, VFX, abilities themselves. Making sure stuff is balanced." -> gameplay polish pass (M1 feel, M1 animation, hit feedback, balance), vault rules preserved (only G knockdown, approved locomotion/UI).

<!-- eclipse-forge-20261017 -->
## 2026-10-17 — Eclipse Animator and VFX Forge

Owner: "You're going to be using eclipse animator and VFX forge in my roblox plugins. So make sure you get taught as best as you can in obsidian." Use Eclipse for animation/camera authoring and Forge for effects, grounded in [plugin training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md). This supersedes the earlier Blender-only animation route. Keep Blender for models or justified interchange, Figma for flat art/UI, mandatory reference inspection and all current quality/control constraints. Record source study separately from actual plugin operation; do not invent integration APIs or claim proficiency without tested output.
<!-- /eclipse-forge-20261017 -->
- 2026-10-17 (correction from code audit): ability cooldowns are x1.38 in total (owner +20% on 2026-10-12, then +15% on 2026-10-14; CooldownScale214 SCALE 1.38). Hero-note cooldowns are pre-scale values.
- 2026-10-17 (owner decisions, gameplay pass): X/C/V pull/grab freezes are capped at 0.35 s (drag stays, control returns fast). M1 hitstun 0.3 s (was 0.43), parry stun 0.35 s (was 0.55), finisher on the 4th hit, no endless lock when attackers alternate.


## 2026-10-18 - Hero ricochet game concept (prompt only)

Owner requests adapting the supplied Ball vs Ball Roblox video concept around SMASH Universe characters, explicitly Dexter Morgan, Walter White and Superman, plus more of the existing roster. This request is for a Claude build prompt; it does not authorize changing the live SMASH Universe game. Hero-orb kits and spinoff mechanics proposed in that prompt are new design suggestions, not verified existing behavior.

- 2026-10-18 (owner clarification, hero ricochet concept only): each hero must have exactly one mechanic/ability, not multiple abilities. This overrides the initial proposed multi-move adaptation; no extra passive or ultimate kit.

- 2026-10-18 (hero ricochet prompt): owner requests more characters while retaining the one-mechanic-per-character rule. Proposed expansion increases the brief from 16 to 40 heroes; this is not an approved live roster or public-release change.


## 2026-10-18 - SMASH racing prompt

Owner requests a one-shot Claude prompt to remake the supplied Backstretch Battles race concept with abilities in the SMASH Universe style. This is a new racing brief, separate from the hero-ball concept and the live main game. The proposed design carries over one signature ability per hero and the 40-character roster as continuity assumptions; activation controls, race length, drafting and balance values are design proposals, not verified reference-game rules. No Studio edits or publication authorized by this prompt-writing request.

- 2026-10-18 (SMASH racing prompt correction): Iron Man must fire repulsor blasts from both sides of his car. Owner wants more interesting abilities rather than repeated forward boosts or forward teleports. Preserve one signature ability per car; revised racing abilities are prompt proposals, not changes to the main fighting game.

- 2026-10-18 (SMASH: Ricochet): balls slightly bigger, then ~30% bigger again; capes must fit the ball (rim), not a block; show each hero's cooldown. Characters should do what makes sense for them: Vader Force choke AND lightsaber, Captain America ricocheting shield that looks like the real one, Dexter "Dark Passenger", Superman frost breath + laser vision aimed at the ball but missable if the foe bounces out of the line ("not 100% aimbot"), Wolverine claws + pounce, Green Lantern builds walls and more interesting constructs. Add more characters; make the designs better. This relaxes the earlier one-mechanic rule for Superman, Vader, Wolverine and Green Lantern in Ricochet only.

- 2026-10-18 (SMASH: Backstretch): build the racing mode in Studio from the full spec. Track long, like Backstretch Battles' straights. Car models good, based on real race-car references. Pitting and contact "exactly like Backstretch Battles". When pitted, cars should blow out strongly (big launched, tumbling blowovers). The ABILITY REVISION supersedes 12 racing abilities. One activated ability per car still applies.
- 2026-10-18 (SMASH: Backstretch, playtest): physics-based racing with no input delay, but not at the cost of the arena (no place-wide Server Authority). Cars push each other hard, can be shoved side-by-side ("light cars"), slow down on the wall, and have free steering (no turn limit) with easy traction loss when swerving. Draft lines and stronger drafting, plus catch-up for cars behind the pack, like Backstretch Battles. Blowovers should come from real air and gravity and float like a feather, not a scripted launch. Normal RMB camera orbit.
- 2026-10-18 (SMASH: Backstretch): use the normal Roblox camera (no custom camera script, never mouse-locked); ability on Space; projectiles like the batarang and shield should be big.

<!-- directed-production-20261019 -->
## 2026-10-19 — Deliberate direction and broader research

Owner requests learning Eclipse Animator with Blender or Eclipse alone, better Roblox/R6 animation, unhurried carefully directed cutscenes, trailers, proper VFX/modeling and literal tripling of research across characters, tutorials, showcases, references and prompts. Use [directed production](../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) and its actual evidence. Every shot needs a purpose, readable timing, actor/support/prop/effect continuity and review of the delivered motion. Do not replace careful direction with longer duration or extra effects. Preserve current scoped gameplay rules; this is research, not live implementation. Track literal growth from the measured baseline without filler or claims of model-weight training. The owner reaffirmed “keep going” during this pass.
<!-- /directed-production-20261019 -->


<!-- studio-practice-20261024 -->
2026-10-24: Owner requests more professional-studio research across all development disciplines, especially fixing weak animation. Also requests concrete improvements to Claude's Blender modeling, reference accuracy and animation, authorizing necessary tools and implementation files. Owner explicitly clarified Blender is an addition, not a replacement or priority that drops other categories. This task added local review tooling and fSpy; it does not authorize unrelated installations or live-game changes.
<!-- /studio-practice-20261024 -->

## 2026-10-24 — Fast and complete loading

Owner requests fixing live SMASH Universe loading: Skip must not expose grey or missing content, and joining should be substantially faster. Prioritize a complete first playable lobby and current hero; preserve the approved loading artwork. This authorizes the loading repair, not automatic save/publish or changes to combat.


<!-- studio-second-pass-20261024 -->
2026-10-24: Owner requested “10x more” for the ongoing broad studio research expansion. Track measured substantive notes and useful source media against the latest snapshot; do not pad the graph with empty/duplicated notes. Blender remains additive. No new automation requested.
<!-- /studio-second-pass-20261024 -->


<!-- professional-knowledge-library-20261024 -->
## 2026-10-24 — Broad studio knowledge and genre optimization

Owner requests at least 10,000 additional useful notes supporting all previously requested development categories, with written knowledge the main focus and optional relevant media. Blender improvement is additive, not a replacement priority. New explicit scope: learn optimization for the owner’s games and genre-specific design across horror, FPS, realistic games, racing/simulation, trend or “brainrot” games and other genres. Translate training into reusable execution guidance, practical artifacts, measurement and evaluation. Preserve current project-specific approvals; this research does not authorize live changes. Do not fabricate sources or claim model-weight training or demonstrated mastery from note volume.
<!-- /professional-knowledge-library-20261024 -->
- 2026-10-24 (owner): replace Spider-Man's X Arachnid Mode with a punch that looks EXACTLY like the Ability Arena "Inferno Charge" clip 0:05.38-0:07.40 (C:/Users/hayks/Videos/Desktop/Desktop 2026.10.24 - 23.11.25.01.mp4), minus the fire. Decisions: keep the clip's ~0.6 s carry + pin before the launch (exception to the 0.35 s X/C/V hold cap for this move; launch is knockback, not knockdown); fire replaced by air/force + dust (white fist speed trail, skid dust, radial impact lines, shockwave dome of wind/dust/debris; red/blue only as small accents). Reference frames: [spider-x-punch](../../02%20R6%20Animation/References/spider-x-punch-20261024).

<!-- tool-integration-research-20261024 -->
## 2026-10-24 — Tool and integration research

Owner requests a substantial search for additional tools, plugins and connectable capabilities across the broader development workflow. Record practical fit, current identity/version, cost, compatibility and a concrete pilot. Research does not itself authorize paid accounts, public publishing, telemetry or changing the live game. See [the researched plan](../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md).
<!-- /tool-integration-research-20261024 -->
- 2026-10-24 (owner): automatic bot-only rounds pick a random released map (Metropolis or Kahndaq) instead of always reusing the map already up.
- 2026-10-24 (owner): Spider-Man X Haymaker Charge cooldown 15.4 s in game (14 pre-scale) approved.
- 2026-10-24 (owner): female heroes use the same blocky R6 body as every male hero (no curved Woman package, no slim-waist shells). Supersedes the 151/181 female bodies.
- 2026-10-24 (owner): improve Green Lantern's hair and his skins; white eye lenses sit INSIDE the mask's eye openings (recessed under the mask surface), not on top of it. Reference: 91 Shared References/Reference Collections/owner-screenshots/gl-head-20261024.png.
- 2026-10-24 (owner): the pause before you can start punching again after a full M1 string is 1 s shorter (1.6 -> 0.6 s). Round time +1 minute (4:00 -> 5:00). Batman: after a grapple release high enough, he spreads his cape into wings and glides.
- 2026-10-24 (owner): design Absolute Superman, Absolute Batman and Absolute Wonder Woman skins in Figma (Blender where needed), matching the references exactly. HAIR RULE: never design/model hair yourself; always use an actual Roblox catalog hair. References: [Absolute DC skins references](../../91%20Shared%20References/Reference%20Collections/Absolute%20DC%20skins%20references.md).
- 2026-10-24 (owner): Batman glide - the cape must morph smoothly into the bat wings (no instant pop), and the glide needs flowing air effects.
- 2026-10-25 (owner, angry): Haymaker Charge "does NOTHING that the actual video showed": the clip shows him JUMPING HIGH and SPINNING into the super haymaker punch. Coordinator misread it as a low lunge; reference note corrected; rebuild required.
- 2026-10-25 (owner): Batman's grapple takes him higher; the glide is now press-and-HOLD Space (release Space ends it), not automatic on grapple release.
- 2026-10-25 (owner): 0.6 s post-combo pause is too short -> 1.1 s (1.6 was too long).
- 2026-10-25 (owner): Batman does no flip on grapple release; he goes straight into the glide (hold Space).
- 2026-10-25 (owner): add skins Kingdom Come Superman, Superman-Prime (skin), Green Lantern Batman, OG (WWII) Captain America, OG classic Thor; references in References/Skins batch 2 references.md.
- 2026-10-25 (owner): Haymaker animation must have fluidity, whole-body movement, elasticity ("that groove, that same twist, that same feel"): successive breaking/overlap, hip-shoulder coil and explosive unwind, clean arcs, squash/stretch within R6, weight (anticipation, apex hang, settle).
- 2026-10-25 (owner): remove the obnoxious Battle Beast hit sound; voice-line subtitles are simply white text with no background.
- 2026-10-25 (owner): OG Captain America skin uses ONLY a newly modelled striped heater shield (held on the arm); the round shield is hidden for that skin.
- 2026-10-25 (owner): skin Figma designs are too simple; improve them (shading, seams, muscle highlights, material texture) and model more of the suits as real 3D parts in Blender.

## 2026-10-25 owner feedback: hair quality, skin quality, UI borders, Prime glow
- **Hair (refines the 2026-10-24 rule).** Don't settle for the "basic stupid ugly" classic free hairs. Pick the best-matching, high-quality catalog hair for each character; community-made (UGC) hairs are allowed. It must still be a real catalog hair, never modelled. The owner's example of a good Superman hair is a black slicked hair with a forelock curl: ![good Superman hair](../../91%20Shared%20References/Reference%20Collections/owner-screenshots/good-superman-hair-example-20261025.png)
- **Skin quality.** The first look of Green Lantern Batman and OG Cap in the shop was rejected ("did you even try?"): bulky blocky shells, an odd cyan collar, a blank shield face. ![GL Batman shop](../../91%20Shared%20References/Reference%20Collections/owner-screenshots/gl-batman-shop-20261025.png)
- **UI: no "AI look" borders.** Do NOT use the rounded rectangle with a thin coloured outline stroke and corner glints that AI-made UI is known for. Owner examples of what not to do: the VIP ACTIVE pill, the [VIP] tag, the Weekly Mega Pack card frame, the ALL HEROES / CUTSCENE buttons. Design UI in Figma with a different, deliberate visual language, keeping Theme089/Inked Steel.
- **Superman-Prime.** Add a gold effect: VFX that make him glare and look shiny (non-mesh).
- **Skin construction method (2026-10-25, owner: the lantern skins were "all perfect", the 327 shell skins "dogshit").** Build skins the way the lantern skins are built (YellowBatman099, Skin089 WhiteLanternSuperman, LanternCorpsSuit115):
  - keep the hero's own base costume head pieces (cowl, jaw, hair, cape) and the slim blocky R6 body;
  - print a bold, flat comic suit as Figma-designed clothing or a decal panel;
  - add only thin fabric panels, belt, boots, gauntlets, ring or emblem and true signature props (e.g. Cap's heater shield).
  - Do NOT wrap the limbs and torso in bulky 3D armour shells.
  Reference capture: [lantern-style previews](../../../Blender/Skins327/_studio_review_20261025/lantern_style_reference_previews.jpg)

- 2026-10-25 (Halloween map): the owner wants some lit windows to flicker, and ghosts to drift past windows **rarely**, as a surprise, not constantly. This is a spooky ambience pattern worth reusing on other night maps.
- 2026-10-25 (correction): Halloween window ghosts should be **dark silhouettes** passing behind lit windows, not glowing ghosts. The owner also finds the map is taking too long, so prefer shipping a playable version early and polishing in place over long review loops.
- 2026-10-25 (owner): UI changes must never make HUD panels or buttons bigger. When restyling a UI kit, test self-sizing (AutomaticSize) panels in Play.
- 2026-10-25 (owner): Haymaker v4 rejected as 'really terrible work'. Rebuild from scratch with pro subagents and the vault: frame-accurate reference study and an independent review before installing.
- 2026-10-26 (owner): all hero dashes travel the same distance (16 studs) and are smooth; special Q moves keep their own look, but travel uses one shared smooth curve, and blinks become fast smooth glides instead of teleports.

- 2026-10-26: Flash has no clone/afterimage or idle "vibration" copies; his speed reads through a dense, non-mesh trail. Anticipation matters: big moves need a readable wind-up (e.g. sinking into a sprinter set before a dash). Shop buttons in the lobby must never disappear.

- 2026-10-26: No countdown on the VIP card. Starter Pack lasts 10 days for every new player.
- 2026-10-26: Avengers Tower Christmas map must use the whole vault (all references, research and workflows), not a summary.

- 2026-10-26: Spider-Man Web Slam must not feel like aimbot: precise aim, short range (24 studs).

<!-- creative-priority-20261026 -->
- 2026-10-26 (owner): make VFX, animation and cutscenes the priority categories in the vault. Keep rigid R6 and all twelve animation principles, including purposeful exaggeration.
- 2026-10-26 (owner): expand comics and pop-culture character knowledge; acquire creator-traceable asset packs, VFX and moveset animations for study. This latest request supersedes the previous blanket no-raw-asset-packs research constraint. Inspect source/license/archive contents; no automatic execution, installation or game import.
- 2026-10-26 (owner): build at least 15 GB of high-quality Roblox cutscene and cutscene-animation reference media. Track actual distinct qualifying bytes and study state; do not count duplicate formats, unrelated gameplay, upscaling or derived retrieval indexes toward the target.

- 2026-10-26 (owner, supersedes the 2026-10-25 "everything should load and stay loaded"): only Metropolis is always loaded; other maps live in storage and load only when needed, and are unloaded afterwards. Loading must be lightning quick.
