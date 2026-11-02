---
title: "Track N: arena maps, lighting and art direction"
tags: [index, research, campaign, maps, lighting, art-direction, track-n]
date: 2026-10-25
---
# Track N: arena maps, lighting and art direction

Wave 2 of the [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). This track covers 71 notes on:
- arena layout for a 6-fighter R6 brawler;
- fighting-game stage philosophy (Smash, Brawlhalla, Injustice, plus Valorant and Halo lessons);
- superhero art direction;
- a full Roblox lighting deep dive, including the 2025 Unified Lighting and 120-stud light-range changes;
- optimisation (instancing, streaming, SLIM, overdraw, shadows), modular kits and tools;
- exact map recipes, a review checklist and a prompt pack.

Everything here is research and proposals. No live game changes were made. Most numbers are untested starting values; each note ends with the exercise that would test it.

**Read first:**
- [70 Map review checklist](70%20Map%20review%20checklist.md)
- [71 Claude prompt pack](71%20Claude%20prompt%20pack%20for%20arena%20maps%20and%20lighting.md)
- [37 Unified Lighting](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md)
- [62 to 68 recipes](62%20Recipe%20Metropolis%20sunny%20deco%20plaza.md)

## A. Arena layout fundamentals
- [Arena size versus player count](01%20Arena%20size%20versus%20player%20count.md): when choosing or judging how big a map or variant should be for FFA, 2v2 or duels
- [R6 movement metrics grid](02%20R6%20movement%20metrics%20grid.md): when sizing jumps, ledges, gaps, grapple anchors or the barrier ceiling
- [Building metrics for SMASH arenas](03%20Building%20metrics%20for%20SMASH%20arenas.md): when briefing builders on door, alley, ceiling, stair and cover sizes
- [Camera clearance for over-the-shoulder fighting](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md): when placing tall props, awnings or foliage near fight spaces
- [Sightlines and ranged versus melee balance](05%20Sightlines%20and%20ranged%20versus%20melee%20balance.md): when long boulevards or rooftops may favour beam heroes
- [Cover in a melee-first brawler](06%20Cover%20in%20a%20melee-first%20brawler.md): when choosing pillar, wall and breakable cover shapes and density
- [Verticality and floor planes](07%20Verticality%20and%20floor%20planes.md): when adding roofs, mezzanines and drops, or tuning for flyers
- [Lanes, chokepoints and circulation in FFA](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md): when checking routes for dead ends and loops
- [Spawn safety and spawn placement](09%20Spawn%20safety%20and%20spawn%20placement.md): when adding or auditing spawn points
- [Edges, boundaries and out-of-bounds](10%20Edges%20boundaries%20and%20out-of-bounds.md): when working on the energy barrier, backdrop or fall catches
- [Stage hazards that stay fair](11%20Stage%20hazards%20that%20stay%20fair.md): before proposing any environmental hazard
- [Interactables and destructible props](12%20Interactables%20and%20destructible%20props.md): when adding usable or breakable props
- [Camping spots and dominant positions audit](13%20Camping%20spots%20and%20dominant%20positions%20audit.md): when hunting overpowered positions
- [Symmetry and balance for FFA and 2v2](14%20Symmetry%20and%20balance%20for%20FFA%20and%202v2.md): when making a map fair across spawns or teams
- [Landmarks, callouts and orientation](15%20Landmarks%20callouts%20and%20orientation.md): when players get lost or callouts are needed
- [Spatial composition over shot composition](16%20Spatial%20composition%20over%20shot%20composition.md): before reviewing a map from screenshots
- [Layout process from parti to blockout](17%20Layout%20process%20from%20parti%20to%20blockout.md): when starting any new map
- [Greybox playtest protocol](18%20Greybox%20playtest%20protocol.md): when testing a blockout or layout change
- [Floor readability under a looking-down camera](19%20Floor%20readability%20under%20a%20looking-down%20camera.md): when choosing ground materials and patterns

## B. Fighting-game stage philosophy and case studies
- [Smash stage design philosophy](20%20Smash%20stage%20design%20philosophy.md): for the crossover-readability principles behind SMASH maps
- [Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md): before a map enters any competitive or ranked pool
- [Competitive variants and hazard toggles](22%20Competitive%20variants%20and%20hazard%20toggles.md): when planning duel or ranked versions of maps
- [Brawlhalla map sizes and moving platforms](23%20Brawlhalla%20map%20sizes%20and%20moving%20platforms.md): when considering size variants or timed layout changes
- [Injustice-style 3D arenas, transitions and interactables](24%20Injustice-style%203D%20arenas%20transitions%20and%20interactables.md): when borrowing from Injustice for SMASH
- [Valorant readability pipeline](25%20Valorant%20readability%20pipeline.md): when organising greybox-to-art handoff and readability passes
- [Chill Out lessons: friction, rooms and power positions](26%20Chill%20Out%20lessons%20friction%20rooms%20and%20power%20positions.md): when designing interiors or room-based arenas

## C. Art direction
- [Art direction pillars for a superhero arena roster](27%20Art%20direction%20pillars%20for%20a%20superhero%20arena%20roster.md): before any map art decision
- [Metropolis art direction](28%20Metropolis%20art%20direction.md): for Metropolis polish or briefs
- [Gotham art direction](29%20Gotham%20art%20direction.md): for Gotham polish or briefs
- [Themyscira art direction](30%20Themyscira%20art%20direction.md): if a Wonder Woman map is proposed
- [Space and orbital art direction](31%20Space%20and%20orbital%20art%20direction.md): for the Watchtower or any space map
- [Kahndaq desert art direction](32%20Kahndaq%20desert%20art%20direction.md): for Kahndaq polish or briefs
- [Value structure: fighter versus background](33%20Value%20structure%20fighter%20versus%20background.md): when checking hero readability with numbers
- [Palette limits and accent rules per map](34%20Palette%20limits%20and%20accent%20rules%20per%20map.md): when a map has "too much colour"
- [Night lighting that stays readable](35%20Night%20lighting%20that%20stays%20readable.md): for any night or dark map
- [Lighting passes and D6 strategies for arenas](36%20Lighting%20passes%20and%20D6%20strategies%20for%20arenas.md): before lighting a map from scratch

## D. Roblox lighting deep dive
- [Unified Lighting: LightingStyle and PrioritizeLightingQuality](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md): whenever a prompt mentions "Future" or Technology
- [Lighting service properties with SMASH ranges](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md): as the property reference while tuning
- [Atmosphere recipes](39%20Atmosphere%20recipes.md): when tuning haze, depth or ghosting
- [Sky, skybox and celestial bodies](40%20Sky%20skybox%20and%20celestial%20bodies.md): when choosing or uploading skies
- [Dynamic clouds and global wind](41%20Dynamic%20clouds%20and%20global%20wind.md): when adding clouds, wind or weather particles
- [Bloom without blinding](42%20Bloom%20without%20blinding.md): whenever bloom is touched
- [ColorCorrection and ColorGrading for map mood](43%20ColorCorrection%20and%20ColorGrading%20for%20map%20mood.md): before grading a map
- [SunRays and DepthOfField in gameplay and cinematics](44%20SunRays%20and%20DepthOfField%20in%20gameplay%20and%20cinematics.md): when using rays or blur
- [Local lights: range 120 and shadow cost](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md): when placing PointLights, SpotLights or SurfaceLights
- [Environment diffuse and specular scale](46%20Environment%20diffuse%20and%20specular%20scale.md): when metal or glass looks wrong
- [SurfaceAppearance, PBR, emissive maps and trim sheets](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md): when texturing Blender map meshes
- [MaterialVariants, overrides and the Material Generator](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md): when making tiling materials
- [Terrain Editor and Expanded Terrain](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md): when building dunes, cliffs or backdrops
- [Per-map lighting zones and client overrides](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md): before changing any lighting script

## E. Optimisation
- [Draw calls and instancing for map kits](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md): when a map is heavy or props are re-imported
- [Streaming versus Persistent under the complete-world rule](52%20Streaming%20versus%20Persistent%20under%20the%20complete-world%20rule.md): before touching streaming settings
- [SLIM level of detail and the R6 exclusion](53%20SLIM%20level%20of%20detail%20and%20the%20R6%20exclusion.md): when considering LOD for backdrops
- [Part settings: collision fidelity and query flags](54%20Part%20settings%20collision%20fidelity%20and%20query%20flags.md): when setting up imported meshes and collision
- [Transparency overdraw and foliage](55%20Transparency%20overdraw%20and%20foliage.md): when using glass, foliage, rain or mist
- [Shadow and light budgets across quality levels](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md): when checking low-end and mobile looks
- [Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md): before claiming any performance change

## F. Modular kits and tools
- [Modular kit design for Roblox maps](58%20Modular%20kit%20design%20for%20Roblox%20maps.md): when planning reusable building kits
- [Fighting art fatigue and kit-bashing](59%20Fighting%20art%20fatigue%20and%20kit-bashing.md): when maps look copy-pasted
- [Studio building tools for maps](60%20Studio%20building%20tools%20for%20maps.md): when choosing tools for each map step
- [Packages as the map asset backbone](61%20Packages%20as%20the%20map%20asset%20backbone.md): when organising reusable map assets

## G. Recipes (exact starting values)
- [Recipe: Metropolis sunny deco plaza](62%20Recipe%20Metropolis%20sunny%20deco%20plaza.md): Metropolis lighting preset
- [Recipe: Gotham night rain street](63%20Recipe%20Gotham%20night%20rain%20street.md): Gotham lighting preset and lamp layout
- [Recipe: Kahndaq desert late afternoon](64%20Recipe%20Kahndaq%20desert%20late%20afternoon.md): Kahndaq lighting preset
- [Recipe: Themyscira cliff temple](65%20Recipe%20Themyscira%20cliff%20temple.md): full layout plus lighting for a hypothetical new map
- [Recipe: Watchtower orbital deck](66%20Recipe%20Watchtower%20orbital%20deck.md): Watchtower lighting preset and ring fixes
- [Recipe: interior hall arena](67%20Recipe%20interior%20hall%20arena.md): template for indoor arenas
- [Recipe: small duel stage](68%20Recipe%20small%20duel%20stage.md): standard 1v1 arena-form geometry

## H. Review, tooling and prompts
- [Lighting preset as data and audit script](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md): when reading or recording a map's actual lighting values
- [Map review checklist](70%20Map%20review%20checklist.md): for every map acceptance
- [Claude prompt pack for arena maps and lighting](71%20Claude%20prompt%20pack%20for%20arena%20maps%20and%20lighting.md): when briefing a helper or starting a map session

## Sources and gaps
**Main sources:**
- Roblox creator docs (lighting, atmosphere, post-processing, sky, clouds, wind, light sources, materials, Material Generator, terrain and Expanded Terrain, SurfaceAppearance, streaming, SLIM, performance guides, the environmental-art curriculum, Mystery of Duvall Drive).
- Official Roblox DevForum announcements: Unified Lighting 2025, Compatibility sunset 2024, light range 120 in 2025.
- The Level Design Book (layout, flow, circulation, verticality, blockout, metrics, modular kits, composition, wayfinding, cover, balance, lighting, darkness, env art, optimisation, Chill Out study).
- Joel Burgess's GDC 2013 modular write-up.
- Riot's Valorant environment-art post.
- Smash developer comments via Source Gaming and the CEDEC 2019 report (leads).
- SmashWiki and Brawlhalla Wiki (community leads).
- Wikipedia on Injustice, the animated Batman and Superman series, Themyscira and Wonder Woman (2017), and the Atomhawk Injustice 2 page.

**Gaps:**
- No video was watched (Sakurai's stage episode, GDC talks).
- Battlegrounds-genre map data (TSB, JJS) couldn't be found: wiki fetches were blocked and searches returned junk.
- The fandom Injustice interactable pages were blocked.
- No live SMASH values were read and nothing was tested in Studio.
- No NetherRealm or Blue Mammoth primary design talk was found.

Related: [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Maps](../../SMASH%20Maps/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [World design hub](../../../14%20Studio%20Production/Knowledge/Development/World%20design/INDEX.md)
