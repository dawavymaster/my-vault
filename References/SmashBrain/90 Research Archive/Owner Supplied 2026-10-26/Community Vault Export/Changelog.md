> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Changelog

- 2026-10-11 Egg VS Egg: round 11 visuals fixes (EggBoard/EggMatch/EggUI/EggProfile, rows 1 3 4 11 17) - Golden/Rainbow gold/rainbow Highlight outline + bigger sparkles in the box and aim preview, opaque halo rim behind variant eggs in every viewport; pick screen dim 0.55 + camera blur; All Eggs/Reroll stay lavender with Free/price; profile XP track navy + aligned under the photo; Luck x2 on a `fresh` kid = test hook kept the owner's real Lucky Hatch pass (fixed: fresh clears passes, restore returns them); VIP pass Retired = true. Selftest PASS 255, console clean, saved, not published.
- 2026-10-11 Egg VS Egg: map build r10 (EggWorldBuilder/EggWorld) - ToonTest + AI3DTest deleted; path chevrons (156 parts) -> 3 scrolling streak-texture strips (img/streak, id 130901943456347), speed lanes kept, path width unchanged; plaza dark strip + 3 big streak arrows; board pads = equal pink / blue hollow squares (pad glow pink too), bigger hexes; indigo spender board backs; Wins/Streak get float titles + header; Cracks title lower, Weekly 'Ends in' under the rim; see-through 2V2 cube; toon prop meshes (Gacha slate/red, MascotEgg + plinth, Flyers crate, Cracks box, Arcade) via props.json with part fallback (old collidable parts stay as invisible colliders). Map check clean (LOW only), selftest PASS 255, see [[BvB Copy Audit 2026-10-11 - Map Build]]. Saved, not published.
- 2026-10-11 Egg VS Egg: sound pass - all 33 BvB-copy powers get a sound (EggBoard POW_SFX, per-power cooldowns: Machine Gun 0.25 s, Cell 0.4 s, Apple 1.5 s, Range 1 s, Frost 1.5 s), 8 new ProSoundEffects ids (Pew, Clang, Dice, Slurp, Coins, Magic, Zap2, SmallPop; long clips cut), mini eggs (cells/bees/ducklings) pop small instead of the egg KO, Draw round = soft goodbye, Rainbow entrance = sparkle + chime; no BvB audio evidence exists (all audits: unknown); see [[Sound Kit]]. Selftest PASS 255, test match by ear, saved, not published.
- 2026-10-10 Egg VS Egg: playtest round 10 (whole game as a new kid, real UI) - reward pop-ups show the egg / coin / gem (F.rewardPic), leaderboards skip 0 values ("Be the first!"), "Tap PLAY!" tutorial step hidden while a window is open, Studio test hook fresh/set/restore (throwaway kid, never saved); open items in [[Playtest 2026-10-10 (round 10)]]. Full install, selftest PASS 255, saved, not published.
- 2026-10-10 Egg VS Egg: round 9 look check - full install + World rebuild; Install.luau now recreates the RS modules (Edit require() served the OLD EggConfig, so 60/63 lobby egg meshes were stale), 60 unused critter meshes removed; Golden/Rainbow mesh eggs get a gold/rainbow Highlight in the fight box (tint had multiplied vertex colours: olive Narwhal, plain red Dragon), Flyers prop = smooth UFO mesh + dome, thicker lobby title outlines, bigger 2V2; see [[BvB Copy Audit 2026-10-10 round 9 - Look]] + `EVE - Round 9 *`. Selftest PASS 255, saved, not published.
- 2026-10-10 Egg VS Egg: models round 8 (EggBoard rows 1, 3, 9, 19) - fight box face/bevels unlit (Play pixel (22,45,76) ~ BvB (23,43,77)), Rainbow eggs cycle the rainbow on board + aim preview, aim arrow clamped inside the box with a clear head, Golden = polished Metal gold; selftest PASS 255, saved, not published.
- 2026-10-10 Egg VS Egg: models round 8 (EggWorldBuilder/EggWorld) - spender boards 1.6x + bold float titles + Rank/Name/Amount header, Limited stand only "Ends in", Flyers rocket deleted, teal-steel floor (no seams), black edges off lobby props, slate Coins machine + 2-step caps + small icons + bright egg piles, decor eggs 2.6x half in the sea, glowing 2V2 cube, lighter arena boxes, UFO flyer prop, Cracks swirl + lamp, flat cyan pedestals; see [[BvB Copy Audit 2026-10-10 round 8 - Models]] + `EVE - Models round 8 before/after *`. Map check 0 HIGH, 0 z-fights; selftest PASS 255. Saved, not published.
- 2026-10-10 Egg VS Egg: security fixes 1-5, 7, 9-12 - RAP = median clamped to seed/3..x3 + 1 sample per pair/egg/day + one batched write per server per min; trades save both profiles before the record, replay never mints, pending ids kept until the record is deleted, start/valid re-checked; party 1v1 = friendly (no Wins/streak/steal/boards); quitter after a fight = stayer wins; corrupt/locked saves never load, release save tries 8x, ticket refunded on hatch error, restricted players get gems not tickets. Selftest PASS 249, saved.
- 2026-10-10 Egg VS Egg: limited-drop rotation - C.LimitedDrops schedule (Nova Seraph, then 8 Mythics + 4 Secrets, one per 12 days from Oct 23, egg 799 / bundle 1,599 + matching Crack + Flyer), server and Events tab follow os.time(), Id 0 = Coming soon, grandfathering + gift price-level checks kept, selftest LimitedDrops; 25 products to create in [[Egg VS Egg Robux]]. Saved, not published.
- 2026-10-10 Egg VS Egg: round 6 flow - one fixed level-reward track (Lv3 + Lv10 Legendary), trade refusals with kid messages (Lv10, pad, match, already trading), opponent leaves = back to finding an opponent (no result card), tutorial banner hidden while a window is open; see [[BvB Copy Audit 2026-10-10 round 6 - Flow and Progression]]. Saved, not published.
- 2026-10-10 Egg VS Egg: board lean copied from BvB (box leans back 6 deg), full install + playtest round 5, see [[Playtest 2026-10-10 (round 5)]]. Saved, not published.
- 2026-10-10 Egg VS Egg: BvB map copy audit - floor glass colour darkened to BvB mid-blue; Explosions spotlight beam fixed (it ran ~300 studs); see [[BvB Copy Audit 2026-10-10 - Map]]. Saved, not published.
- 2026-10-10 Egg VS Egg: regional pricing checks - gifts only to the same or lower price level, trades only at the same level (MarketplaceService:GetUsersPriceLevelsAsync, blocked if the call fails), selftest PriceLevel; see [[Egg VS Egg Robux]]. Installed, selftest PASS, saved.

## 2026-10-10 - Egg VS Egg: BvB fight copy (audit rows) - 30 BvB powers, extras removed - SAVED (not published)
- Source: [[BvB Copy Audit 2026-10-10 - Fight]] (every row now has a status). Files: EggSim, EggSimTest, EggConfig (abilities + egg stats), EggBoard, EggServer (Yolk out of the event list). Backups: scratchpad `bk_fight/`.
- **Removed (owner):** sudden-death shrink + wall damage, anti-stall, Golden Yolk, cheer super bounce (Sim.cheer), per-hit / bite / roar / mood camera shake (only the KO shake stays). Spike border gone from the board.
- **30 new BvB powers**, one per egg so no two eggs share a shell power (selftest checks it): Cactus (Dino), Machine Gun (Chick), Apple (Piggy), Cell (Frog), Burst (Turtle), Thief (Mouse), Frost (Penguin), Shuriken (Kitty), Cannon (Robot), Ray (Alien), Electric (Storm), Ice Cone (Yeti), Hook (Octopus), Dice (Dodo), Blade (Sabertooth), Zone (Dragon), Axe (T-Rex), Lightwing (Phoenix), Charge (Trike), Chess (Pegasus), Beam (Galaxy), Fibonacci (Hydra), Vampire (Cerberus), Electro King (Leviathan), Virus (Rainbow), Spear (Panda), Range (Nova Seraph), Robux (Robux Egg), Shackles (Shadow Phoenix), Bow (Owl). Old powers moved to hatches (Zap Kitty, Freeze Yeti, Split Hydra). Board: new Shot / Spot / Orb objects + coloured beams in each power's `Col`, yellow shock look, a ring for every new power.
- **Other rows:** every egg the same size (1/6 of the box); Bomb every 1.25 s, 15 + knockback; bumps 3-10; poison slows; one fixed bump number (no impact scaling); fight limit 60 s (HP% decides); leftover rounding carried to the next hit (fair P fine-tune); tiny seeded wall wobble + desynced first cooldowns (mirror matches can't loop).
- Results (EggSimTest 2000 1v1): Common 45 / Rare 48 / Epic 49 / Legendary 50 / Mythic 53 / Secret 60%, every egg 36-62%, Common vs Secret 47%, 0 draws, 1/2000 reached the limit, avg round 17.5 s. Local check PASS; Studio install, EggSimTest PASS 52577, selftest PASS 224; a practice match showed Apple, Burst and Ray (red laser across the box); HttpEnabled false. Saved.

## 2026-10-10 - Egg VS Egg: damage balanced by egg TYPE (BvB numbers) - SAVED (not published)
- Source: [[Ball VS Ball Damage Reference]] (new, with sources + our mapping) and [[BvB Copy Audit 2026-10-10 - Fight]]. Files: EggConfig (C.Abilities `Type` + numbers, egg S/H/P/B, rarities), EggSim, EggSimTest. Backups: scratchpad `backup/`.
- **Why:** the old per-egg power multiplier (P x 4.4, from 0.29 to 6.45) made the numbers random: one Heal pulse did 99-122 and a Zap did 203.
- **Now:** every number comes from the egg's power type. HP is about 55-77 in total (Shell + Heart). A hit is about 3-12, so a fight is about 14 hits for the loser (BvB's share: 3-8 of 100). There's **no rarity bonus on HP or damage** (BvB: "rarity means rarity, not strength"). Rarer eggs only have a showier kit, plus a per-egg P fine-tune from 0.8 to 1.3. All damage is in whole numbers, so the red number is exactly what the HP loses. Burn / poison tick every 0.5 s for 2-3.
- Sim fixes: Carton's bump = the number on its cell (4-15). Paint's poison / burn last 3 s. Double KO: an egg knocked out by an earlier egg's tick in the same step now also counts (the selftest's "no egg standing" fail).

| Type | Eggs (shell power) | Numbers shown |
|---|---|---|
| Bumper | Chomp, Bouncy, Dash, Frenzy, Ghost eggs | bump 5-11, bite / dash up to ~20 |
| Projectile | Bee, Griffin, Kitsune, Shadow Phoenix | spike / bee 3-4, flame 9, fireball 10-13 |
| Trap / zone | Hedgehog, Spider, Octopus, Bomb, Dodo, Crystal, Celestial, Nova Seraph, Chick Train | web / shard / spike 4-7, train / star 11-18, bomb 15 |
| DoT | Lava, Dragon, Cerberus, Fried, Rotten, Easter, Pan, Phoenix | ticks of 2-3 |
| Healer | Chick, Piggy, Unicorn | aura 4-5, green +2..+8 |
| Tank | Turtle, Trike, Panda, Rainbow, Goose, Robux | bash 6-14, shield blocks 3 |
| Summoner | Frog, Hydra, Mouse, Duck | minis / ducklings 4-12 |
| Beam | Storm, Galaxy (+ Thunder / Rainbow hatch) | 6-9 |
| Control | Penguin, Yeti, Basilisk, Frost Wyrm, magnet eggs | 4-10 + freeze / stone |
| Blast | Mammoth (+ Stomp / Roar hatch) | 7-12 |
| Transformer | Mood (x1 / x2 / x3), Carton (cell 4-15) | 4-18, a Monster head-on up to ~46 |

- Results (EggSimTest, 2000 random 1v1): Common 42.6 / Rare 48.9 / Epic 49.0 / Legendary 49.5 / Mythic 55.4 / Secret 58.6%. Common beats Secret 43.8% (no rarity bonus). Every egg is between 33% (Octopus) and 65% (Shadow Phoenix). Rounds average 17.0 s, 0 timeouts, 0 draws, double KOs 1/200. No hit is a 1. Test limits changed to match: Secret > 53%, Common vs Secret 14-50%, each egg 28-74%, plus a hit histogram for each type, max 55, and fewer than 3% 1-damage hits.
- Verified: local check PASS. Studio (Edit): EggConfig + EggSim installed, EggSimTest PASS 52390. Play: selftest PASS 219. A practice match showed -5 -5 -8 -9 -17 -18 -21 -21 and green +2s. HttpEnabled false. Saved.

## 2026-10-10 - Egg VS Egg: BvB economy + rolling copy - SAVED (not published)
- No passes/luck/Reroll/Pick Any/Extra Heart/win effects/49 R$ + 4,999 R$ gem packs for sale (all `Retired`, owners keep benefits, receipt handlers kept); BvB 6-pack gem ladder; Starter 49 (Robot Egg); Trading Sign 99 stays; Open 10/100 no discount (600/6000 coins, 60/600/6000 gems); free gems -> free Gems-gacha tickets (server `Tickets`); Gems 58/33/9, Coins 79/19/2 (no Mythic/Secret); Robot/Storm/Kraken Gems-only; fixed quest trio; roll rows square + dividers + one glow + light dim. Selftest PASS 219.

## 2026-10-10 - Egg VS Egg: BvB copy gaps (lobby / progression / match flow) - SAVED (not published)
- Loading screen in Michroma; Quests "Undone" 17 px on iPhone 14 (wider touch buttons); standalone Daily top button removed (Daily lives in the Gift menu); Daily day 5 = x2 EXP 15 min; profile labels Wins / Win Rate; path narrowed to 20 studs (lanes at +-4); plaza panel lines + cyan neck bars; neon-edged slabs per shop; "[E] Join" prompt on board pads (no more auto-join on touch). UI checker iphone_14 + hd_1080: no new HIGH.

## 2026-10-10 - Egg VS Egg: BvB round-4 lobby / menus (#2, #5, #6, #7, #9) - SAVED (not published)
- **Select Mode + party (#2)**: PLAY opens "Select Mode" (My Party n/4 column with your head + "+" slots, big 1V1 / 2V2 cards, "Your party will teleport together."); the tutorial's first Play still joins at once; the old 2V2 toggle now shows the last mode and opens the window. Parties are server-side (EggSocialServer): invites from the "+" slots or the player list "Party" button (30 s Accept / Decline pop-up), max 4, leader-only invite / kick / start, Leave Party, a leaving leader passes the lead, cleanup on leave. The leader's Play / 2v2 portal puts the whole party on ONE board (pair in 1v1 = both sides of an empty board; 2v2 = one team; 3-4 = 2v2 only).
- **Open 100 (#5)**: Gems machine only, 5,400 gems (100 x 60 with Open 10's same 10% off), real odds, blocked where paid random items are restricted. More than 10 rolls draw as one big grid (plainest first, best last with a glow, count-up, Skip) - all eggs in ONE ViewportFrame (100 separate ones blank out on the GPU).
- **"?" help (#6)**: round "?" in the Store and Egg Gacha headers opens "How it works": rarity is how rare not how strong, what wins a fight, Tradable vs locked, why collect (C.Help).
- **Trade values (#7)**: RAP per tradable egg in gems = average of its last 20 trade samples (DataStore EggVsEgg_RAP_v1, seeded per rarity, one sample per egg per finished two-sided trade, clamped x1/10..x10). Eggs detail shows RAP + a Price History mini graph; the trade window's Fair bar uses RAP.
- **Limited bundle window (#9)**: egg + Nova Burst + Seraph Wings previews turn on a dark pedestal; **Gift** button -> pick a player -> product GiftLimitedBundle (**Id 0 = shows "Soon": the owner must create a 1,599 R$ developer product "Gift Nova Seraph Bundle" and put its id in EggConfig**); the receipt gives the bundle to that player (buyer / gems fallback). Daily Store already had "Refreshes in"; the Daily Cracks & Flyers row got it too.
- Selftests added: Party (invite / accept / max 4 / expiry / leader-only / placement / kick / lead pass / cleanup), Open100 (price, refusals, 100 eggs from the Gems odds), GiftLimited (refusals), Rap (one sample per trade, clamp, gifts ignored, rolling window, EggRAP attribute). Files: EggConfig (Lobby section), EggServer (Hatch 100, F.clearCooldown), EggSocial(+Server), EggTrade(+Server), EggMoney(+Server), EggShop, EggInventory, EggHud. CONTRACT.md updated.
- Verified: local check PASS; installed in Edit; selftest PASS 214; console clean; all 41 client Act kinds have handlers; UI checker iphone_14 + hd_1080 on Select Mode / Help / Gift / Egg Gacha / Store: no HIGH in the new windows (fixed: Gift/? overlap, pop anchors, help text size, Open 10/100 price-label overlap). Saved after each install, HttpEnabled false. Studio's 3D renderer degraded during the grid test (world + viewport meshes went black, screen_capture timed out) - a Studio restart may be needed; the grid's overlay parts rendered in the right cells.

## 2026-10-10 - Egg VS Egg: optimization pass 2 (phones / busy servers) - SAVED (not published)
- **Mesh switch finished**: the Store gacha machine pictures (8 eggs: ~30 parts each -> 1 mesh + overlays), Cosmetics flyer icons + flyer flights, the Loading screen eggs and the aim / waiting eggs in the fight now use the cached Blender meshes (`ReplicatedStorage.EggMeshes` via `U.eggSpecs(..., true)` / `C.EggMeshSpecs`), parts fallback when a mesh isn't there.
- **Spectator LOD (server)**: `F.viewers` returns a snapshot divisor per viewer: fighters + within 50 studs every snap (20 Hz), 50-90 studs 10 Hz, 90-120 studs ~7 Hz; damage events still go out every tick. EggCosmeticsServer's call unchanged.
- **Client**: boards render one snapshot behind at any rate (`B.gap`, so 7-10 Hz boards still glide); boards off screen (not yours) skip their frame (snaps keep coming). World SurfaceGuis (leaderboards, signs, win TVs) get MaxDistance 220 (was 0 = always drawn). Studio-only workspace attr `EggBoardMs` = board render cost per frame.
- **Measured** (play, iphone_14 emulator, harness = 8 live 1v1 boards with real EggSim matches streamed to the player): snapshot data to a spectator standing mid-arena 47.2 -> 36.8 KB/s (less from the plaza); server send 4.0 -> 2.7 ms per second per watching player; sim 8 boards = 1.7-2.3 ms per second total (0.007-0.010 ms per sim step) = ~0.2% of a core, so 8+ matches are far under budget; board render 0.2 ms/frame facing 8 fights, 0 when they're off screen. Store window open = 93 ViewportFrames, closed = 3 (windows already destroy their lists on close). Lobby: 1,534 world parts, 36 cast shadows, 0 unanchored - already lean, left to the WORLD agent.
- Verified: local check PASS; installed in Edit; selftest PASS 214; console clean; UI checker iphone_14: 21 pages, one HIGH (Quests "Undone" label 12 px - existing, not from this pass). Emulator back to hd_1080, saved after each step, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: BvB lighting + speed arrows + clean pass - SAVED (not published)
- **Lighting like Ball VS Ball** (owner now allows it): EggWorldBuilder sets bright clear midday (ClockTime 14, Brightness 2.6, LightingStyle Soft, quality not prioritised so phones keep frame rate), the engine's default blue cumulus Sky (built-in, sun disc hidden), light Atmosphere (Glare 0), mild ColorCorrection, light Bloom; SunsetSerene sky, Blur and SunRays removed. Owner's old lighting backed up in `.tools/EggVsEgg/lighting_backup_2026-10-10.json`. The client fight-glare lighting hack in EggMatch is gone (no glare left to hide; lobby pieces still hide in the fight view).
- **Speed arrows** (BvB): new invisible `World.Path.Lanes` over both path arrow lanes + the plaza chevrons. EggWorld checks 10x a second: walking the way the arrows point ramps WalkSpeed 16 -> 28 (about half a second), off the lane or turning back ramps down; never in a match, and it backs off whenever the server sets WalkSpeed (fight freeze). The lane's chevrons near you pulse light cyan. Server has no speed checks, nothing changed there.
- **Clean**: island rims lost the bottom black bars + corner posts (BvB rims are just the light line), every outline 0.3 thick (arena boxes 0.2), every prop neon strip 0.4 wide. World 1932 parts.
- Verified: local check PASS. Studio: rebuild + full install in Edit, play: selftest PASS 214; walked the left lane toward the arenas: 16 -> 22.9 -> 26.6 -> 28, off the lane back to 16; the right lane against its arrows stayed 16, with them hit 28. Screenshots of the lobby and a practice fight: blue sky + clouds, no sun glare, close to the BvB shots. Map checker: 0 one-way spots, sight lines 6/6, 0 z-fights, only the known LOW by-design items. Console clean. Saved after each step, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: BvB round-4 match flow (#1, #3, #4, #8) - SAVED (not published)
- Source: [[Ball VS Ball Gap List 2026-10-10 (round 4)]]. Files: EggMatch, EggHud, EggWorld, EggBoard, EggServer (board attr `Who` + one selftest line).
- **#1 Round end like BvB**: the "Rewards" card + Play Again / Lobby are gone. After the steal step (kept), the camera goes straight back to the lobby, 8-14 coin icons burst from the screen centre and fly into the coin counter (it ticks up as they land), and a thin "Lv N -> Lv N+1" XP bar fills at the top centre (level-up pop) for ~2.5 s. Play Again = the HUD's Play button. Confetti + fanfare on a match win (no words).
- **#3 Aim titles**: "ADJUST YOUR AIM - N", then "WAITING FOR OPPONENT - N" after Lock Aim (pick-title spot, Michroma).
- **#4 Board screen**: while someone waits, the board's front shows their headshot + "VS" + "?" for empty slots (2v2: two per side); when every slot fills, both headshots + a giant 3 -> 2 -> 1 (the server's 3 s countdown) before the camera moves in. Client-side SurfaceGui on Box.Glass, seen by bystanders (MaxDistance 260); driven by new server board attr `Who` = "A:uid,B:uid" (cleared when the match starts). The box shell itself still only appears once the pads are full.
- **#8 Fusion copies**: Golden / Rainbow copies get an entrance effect when they enter the box (gold or rainbow ring, glow + star burst, sparkle trail 1.2 s, sparkle sound). Golden copies show a gold KO crosshair on their pick card + under the portrait (shown from 0).
- Fixed a day-dependent selftest fail: the quest check didn't count the "Duel with a friend" quest's stat.
- Verified: selene 0 errors; installed in Edit (EggSim left as Studio's working copy: the stats agent's EggSim edit was mid-way, EggSimTest failing on their side), practice match end-to-end: aim title "ADJUST YOUR AIM - 29", End -> no End card, 12 coins flying, XP bar "Lv 2 / Lv 3", camera back; board Who test: headshot + "?" + "VS", then two heads + countdown. Selftest PASS 214, console clean (only the selftest's expected lines). Saved, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: Blender meshes for every egg + critter - SAVED (not published)
- 120 meshes (60 looks incl. Mood#1/#2, egg + critter each): a rounded (squircle) voxel shell inside the recipe's 6 layers, flat patterns painted onto the voxels, raised features as exact boxes, boolean-unioned into ONE flat-shaded vertex-coloured mesh (all < 1.4k tris, origin = bbox centre, front -Z). Built headless from the same C.EggParts data (`.tools/EggVsEgg/blender/gen_eggs.py`, contact sheets `sheet_1..4.png`). Ids: [[Asset IDs]] + EggConfig `C.EggMesh`.
- Wired in behind one helper: `C.EggMeshSpecs(id, scale, phase, crack)` = {mesh spec (Name "Shell", white, Tint = shell colour), then the real overlay parts: cracks + Neon bits}; nil = no mesh -> the old parts. `U.eggSpecs(..., true)` + `U.specPart` (EggUI), EggBoard buildEgg (MeshParts pooled per template; variant tints, status tints, ghost transparency, board Scale all unchanged), `U.eggVP` icons, gacha machine piles (EggWorldBuilder). `C.LoadEggMeshes` fills ReplicatedStorage.EggMeshes (server start, pcall each, warn only on failures; the place keeps them from Edit).
- Instance counts: 10 sample looks 181 parts -> 32 instances; a board egg ~20-27 parts -> 1-5; gacha piles 501 parts -> 24 meshes + 38 parts (World 1972 -> 1533 parts). EggSimTest PASS 51205, selftest PASS 184, console clean. EggShop / EggCosmetics / EggMatch aim egg / EggLoading still use parts (pass `true` to U.eggSpecs + build with U.specPart to switch them).

## 2026-10-10 - Egg VS Egg: Sound Kit wired + no music in matches - SAVED (not published)
- Source: [[Sound Kit]]. All SFX now go through one kit table in EggUI (`U.KIT`: ids, volume, max plays per 0.1 s) into a client SoundGroup **"SFX"** that the Sounds slider drives. Random pitch +-5%, spam caps (bounce / thunk / ticks 1 per 0.1 s, cracks 2), the 3 egg cracks take turns, the whole kit is preloaded with ContentProvider at join. Old names (Pop, Land, Buy, Ding, Cash, Sparkle) point at kit sounds.
- Mapped: wall/egg bounce = temple-block tock, big hits (15+ dmg) = thunk, cracks rotate, Thorn/Pan/Blizzard = whoosh, Beam/Zap/Stare = zap, bombs = soft boom, KO = wood break + egg crack together, round win = tonal stinger, heart lost = balloon pop, match win = kazoo fanfare, windows open/close = cute pop / goodbye, purchase = RBLX purchase, claims = sparkle ding, gacha ticks rise as the roll slows, reveal = chiming hits (Legendary+ = magical sparkle, Mythic+ adds the kazoo). Low-HP riser: under 25% HP on YOUR egg the Sweep repeats, faster and higher as HP drops. Files: EggUI, EggBoard, EggMatch, EggShop, EggCosmetics (sound lines only).
- Owner rule: music fades out when a match starts (pick screen through end screen) and back in in the lobby (EggUI `musicOn` + `U.onMode`). Added to [[Design Rules]].
- Verified: local check PASS (config + EggSimTest, selene 0). Installed in Edit twice, play: selftest PASS 184, practice match logged every kit sound playing in the SFX group and loaded (Bounce, Thunk, Crack, KO, RoundWin/Error, HeartBreak, Whoosh, Boom, RollTick, Sparkle...), music playing 0.45 in the lobby, 0 during pick + fight, back to 0.45 after leaving. Console clean. Saved, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: selftest 4 FAILED -> PASS 184 (no new edits) - SAVED (not published)
- The 4 failures (3 cosmetics "owns no crate items" checks + steal pool) were already fixed by the BvB gap agent's 16:28 edits (see the entry below); nothing else needed changing.
- Cosmetics x3: the Money selftest granted the Nova Seraph bundle and restored the profile with `keep`, which can't hold a nil `LimBundle`. So `LimBundle = true` (plus the Rainbow egg in Fuse) stayed, and Cosmetics `F.fill` gave back Nova Burst + Seraph Wings. The Cosmetics test, running after it, saw items it didn't expect. Fixed in code (EggMoneyServer `keepLB`, cosmetics cleared after the fill check).
- Steal pool: STEALABLE had come from the gacha pools, so when Commons left the Coins gacha (deliberate rule change) the Common starters stopped being stealable. Fixed in code (EggServer: stealable = any egg that isn't Exclusive / RobuxOnly / BundleOnly).
- Verified: local check PASS, installed in Edit, play: selftest PASS 184 four runs in a row, console only the selftest's expected lines, saved, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: BvB gap list items 2-8 - SAVED (not published)
- Source: [[Ball VS Ball Gap List 2026-10-10]] (items 1 phone HUD + 9 sounds left to other agents). Files: EggMoney, EggMatch, EggSocial(+Server), EggCosmetics(+Server), EggMoneyServer, EggWorld, EggConfig (new "BvB gap fixes (2026-10-10)" section + Coins odds), EggServer (selftest line + stealable pool), EggSimTest, local/run_tests, CONTRACT.
- **Overhead streak** = flame icon + orange number (was the gold crown). Keep Streak offer keeps its crown.
- **Egg icon next to the overhead hearts** during a match: "?" until every pick is revealed, then the fighter's egg (Golden / Rainbow look).
- **Invite on the waiting card** (blue, left of Leave; same PromptGameInvite as the HUD tile, `U.promptInvite`). New daily quest **"Duel with a friend"** (1 match, 200 coins): counts a real match vs an opponent on your friends list (server `IsFriendsWith`, pcall, never holds up the match).
- **One limited offer**: Mega Egg Bundle retired (off sale, product key still grants old receipts). Lobby BundleDisplay now spins the Nova Seraph egg, counts down to its real end (Oct 23) and opens Store > Events.
- **Nova Seraph Bundle** now includes the exclusive **Nova Burst** Crack (violet star burst) + **Seraph Wings** Flyer (two pairs of wings + halo). Bundle-only: never in crates or the Daily Store; old bundle buyers get them on join. Events card shows both.
- **Coins Egg Gacha odds** like BvB's coin gacha: Rare 78.5 / Epic 19 / Legendary 2 / Mythic 0.5 (no Commons; Commons still come from starters, Daily Store, level rewards). Shown odds = real odds (tests). Commons stay stealable.
- **Codes UPD2 + UPD3** (100 coins, end 2027-01-01) + Updates entries "Update 2" / "Update 3".
- Verified: local check PASS (config + EggSimTest 51190, selene 0). Installed in Edit, play test: selftest PASS 184/184 (first run caught 2 of my bugs: Commons had left the steal pool, a selftest leaked `LimBundle`; both fixed), all 36 client Act kinds have handlers, overhead egg showed "?" then Octopus / Piggy after the reveal, the lobby display shows the Nova Seraph egg + "Ends in 12d 0h", console clean (only the selftest's expected lines). Saved after each install / test, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: map + UI checker fixes - SAVED (not published)
- Source: [[Egg VS Egg Map Check 2026-10-10]], [[Egg VS Egg UI Check 2026-10-10]] (both have a "Re-check after fixes" section).
- **Map**: StandFloor parts are in collision group `StandFloor`, which only collides with `Fighter` (EggWorldBuilder registers the groups; EggServer `F.fighterGroup` puts a fighter's character parts in `Fighter` in `F.toStand`, restores the old groups in `F.restore`). Tested: fighter idles on the stand (Humanoid Running), a lobby player dropped onto a stand floor falls through to the pad area. `GroupSign` got an invisible collidable `Cap` (3.6 x 6.6 x 2.2) over the head/marquee up to 13.4 studs - out of jump reach. `Workspace.MeshCheck` was already gone (Blender agent).
- **UI kit (EggUI)**: phones only - `U.MINPX = 14`: every non-scaled label in the HUD / windows / top bar is raised to 14 real px (TextSize / product of layout UIScales; re-checked when a layout UIScale changes). TextScaled labels left alone (forcing a minimum cut words off). Tap pads now grow buttons to 46 px (rounding gave 43). Gem "+" and the Store's gift button move 22 px left on touch (tap pads overlapped the Close X).
- **HUD (EggHud / EggSocial)**: phones: left column is 2 tiles per row (Odds|Offer, Store|Eggs, Emotes|Invite as half tiles with the label under the icon, `H.touchTile`) and uses the full HUD scale (0.41 -> 0.56 on iPhone 14); "Free Egg +1" under the Invite tile; Odds tile says "Epic Egg"; ODDS tag wider. Daily Quests panel at the HUD scale (was x0.85), 80-tall rows, plain-font buttons, Undone/Claimed/bonus buttons are taps that toast the progress. Settings slider: bar is a Frame, a 64-tall invisible `SliderHit` strip takes touches.
- **Other**: Shop tabs plain font on touch; gacha cards drop the trailing " Egg"; Profile reward-track dots are Frames (were tiny non-tappable buttons); iPad: the move area ends above the gem "+" when the big idle stick can't clear it (EggClient fitStick); offer price box 2 px taller. EggMoneyServer selftest no longer leaks the bundle Crack/Flyer into later selftests.
- **Re-check**: map - no StandFloor / GroupSign findings left. UI - 1 high / 38 med (was 21 high / 22 med on iPhone 14 alone); the high = "Undone" 12 px on iPhone 14. PC hd_1080 unchanged (3 med, all by design / scroll artefacts). Console clean. Selftest: 4 FAILED of 184 (3 cosmetics + steal pool) after other agents' 16:19-16:21 edits - PASS 178 on my first install before those.

## 2026-10-10 - Egg VS Egg: fight spectacle (all 10 recommendations) - SAVED (not published)
- Source: [[Egg VS Egg Fight Spectacle vs BvB 2026-10-09]]. Files: EggSim, EggSimTest, EggConfig, EggBoard + EggServer `SEND_KINDS` (+Heal, Pop). Backups in the session scratchpad.
- **Silent powers drawn** (EggBoard, no words): Chomp = 3 white teeth on the front edge while armed (snap st 128), white jaws snap shut + red ring + shake on the bite. Bouncy = gold pips (one per charge, snap `b`), pink trail from 4, gold "boing" ring on wall bounces, pips burst when spent. Heal = green ring growing to the real damage range + glow. Magnet = dashed blue tethers sliding in to every pulled enemy + a faint ring shrinking in. Ghost = 3 white afterimages + purple splash on a spook hit. Gold = slow gold sparkle, ting ring + gold chips when armour soaks. Roar = 3 orange sound rings to its range + blue slow tint (st 256). Blizzard = ring over the whole box + 1 s snow flurry + ice block on frozen eggs. Dash = gold afterimages. Poisoned eggs get BvB's green glow (see-through green shell + green light).
- **Green "+N" heal numbers** (sim `Heal` event from Heal, Rainbow, Golden Yolk).
- **New eggs / powers** (deterministic, `s.rng` only): Egg Carton Egg (Epic, every 7 s the whole box becomes a 3x3 cardboard grid with big numbers 1-40 for 5 s; its bump = its cell's number), Mama Duck Egg (Epic, Duckling Line: starts with 3, every touch / 3 s adds one, up to 8, they walk its path and hit + push enemies), Crystal Egg (Legendary, Shell Shards: wall touch / bump / getting hurt drops a glassy shard, up to 10, an enemy touching one takes damage and it shatters), Queen Bee (Bee Egg moved on: waves of 1-4 homing bees, poison), Mood Egg (Legendary, each real hit taken 22%: Happy -> Grumpy (red, frown, x2.5 bump) -> Monster (dark, glowing red eyes, jagged grin, horns, x5); `C.EggParts("Mood#2")`), Frying Pan Egg (Rare, Hot Pan: a cut line between it and the enemy, the enemy's half glows hot for 3 s with steam), Easter Egg (Legendary, Paint Splash: blobs arc in ahead of the enemy, always blue slow -> green poison -> red burn). Voxel egg + critter recipes for all (new styles: Happy eyes, Big / Frown / Jagged mouths, Bow / Lid tops, Facets / Cups / Yolk / Easter patterns, pan Handle); max 39 parts. Gacha odds, store, trade, level-reward pools all read C.Eggs, so displayed odds = real odds automatically.
- **Kits de-duplicated**: Bee -> Queen Bee, Phoenix -> Hot Pan, Dodo -> Shell Shards (shell + hatch), Mouse -> Duckling Line (shell + hatch). Dash hatchers 8 -> 4 (Turtle hatch Shield, Griffin hatch Thunder), Bouncy shells 5 -> 3.
- **Bolts**: Zap / Thunder / Rainbow / Stone Stare = jagged 4-segment bolts, white neon core + coloured glow (Rainbow: 4 colours), 0.45 s, star + ring where they land. **Quills**: Spike Shot = brown wedge triangle with a white tip + white trail. **Webs**: Max 4 -> 8. Chick Train: Max 3 rails, a train every 3.5 s (P 1: hits stay ~100, not 1,000+).
- **Balance** (EggSimTest, seeded 2000 random 1v1 + 320 Common v Secret; P auto-tuned with 6-7k-match batches, 3 rounds):

| Rarity | Win rate | Target |
|---|---|---|
| Common | 43.5% | 43 |
| Rare | 43.2% | 45 |
| Epic | 47.4% | 48 |
| Legendary | 50.4% | 52 |
| Mythic | 56.7% | 57 |
| Secret | 66.2% | 65-70 |

  Common vs Secret 23.1%, every egg 35-69%, avg round 15.6 s, double KOs 0/200, 0 draws, timeouts 20/2000 (hp% decides them). New eggs: Pan 45, Carton 48, Duck 46, Crystal 55, Mood 55, Easter 54, Bee 48.
- Verified: EggSimTest PASS 51205 (max parts 39), installed in Edit, play test: 8 boards streamed with the new eggs, the client drew carton grid + numbers, glass shards, bees, ducklings, paint, hot pan, bolts; console clean (only the selftest's expected warnings). Selftest 177/178: the failing check is the Progression plug-in's "day 3 grants the Owl once", which expects 2 Owls when the test player has VIP but F.give never doubles eggs (pre-existing test bug, not touched). Saved after the install and after the test, HttpEnabled false.

## 2026-10-10 - Egg VS Egg: UI diff vs Ball VS Ball (all 20 rows) - SAVED (not published)
- Source: [[Egg VS Egg UI Diff vs BvB 2026-10-09]]. Files: EggUI, EggHud, EggMatch, EggShop, EggSocial, EggProfile, EggTrade (backups in the session scratchpad).
- Kit: `U.wide(l, heavy)`: big-button labels get a solid 3 px black outline, titles keep the thin one. `U.flat` takes an edge thickness. Window title 64, header 84, X 66, `U.LINE` (50,110,200).
- Wide font (Michroma) on Play, 2V2, coins/gems, Store/Eggs/Emotes/Invite labels, quest timer, "0/3", "x200", Undone/Claim, Lv N Reward, Trade tab, store tab labels, Open 1/10, Skip, "Lv.7", "Level-Up Rewards", Player Name / Lv, Play Again / Lobby. Card names, descriptions, quest titles, player names and damage numbers stay bold sans.
- Lobby: Play 276x60, flat lime, no shine, dark-green edge. Coins/gems 56 px orange #FCAA08 on a slate bar. Tiles: 44 px label on the bottom edge, 3 px edge. Emotes and Invite 166x56 (R key inside). Quests panel 307 wide, 42 px tabs, 56 px rows. Lv pill flat (28,34,51). 2V2 125x55, flat when off.
- Store: Events tab blue, Featured teal. 76 px tab art pokes out the top. Machine box 256x220 with no grey overlay. Skip is muted lavender with a black edge.
- Match: pick panel uses BvB proportions (cards 283x460, 95 px gaps, bigger names, darker picture box). All Eggs 274 / Reroll 143 get a muted gradient and a bigger "Free". Lock Aim is 296x68 with an orange gradient and dark edge, placed lower. Corners: 96 px portrait, 46 px names with a black outline, bold 32 px egg label, 44 px hearts, inset 46/56. New `fitCorners()` keeps corners at most 1/5 of the screen wide. It also fixes the iPhone 14 corners covering the pick cards: the 2v2 code had reset their scale to the HUD scale. End card has a U.LINE border.
- **#3 empty Store eggs, root cause:** a capture problem, not the gacha code. When Studio's 3D renderer isn't drawing (unfocused window, or a device preset bigger than the viewport), the world is black and a ViewportFrame created then gets no image. Ones created earlier keep their last image. Reproduced: at hd_1080 a brand-new test ViewportFrame with a red cube stayed blank in every ScreenGui, while the ODDS/offer eggs made at startup still showed. In the normal Studio viewport the machines, Prize Preview tiles, the draw and the reopened menu all render. Every capture with empty eggs (V2_08, night S01-S04) also has a black world. No fallback image was added.
- Verified: installed in Edit (full install, then EggMatch again after the corner fix), selftest PASS 178 twice, console clean. Checked on hd_1080 + iphone_14: lobby, store, pick, aim, fight. Phone: thumbstick clear of the left column and 2V2, Lock Aim tap pad 44 px. Emulator reset to hd_1080. Saved after each install/test, HttpEnabled false.
- Left for the owner: no BvB round-end picture yet (row 19 follows the font rule only). The diff's Lock Aim glyph size (3.7%H) can't fit in Michroma at 296 px wide, so it scales to the button. Eggs can't be judged by eye in MCP captures (renderer off); check the Store in a real play window.

## 2026-10-09 (night) - Egg VS Egg: fight glare + night playtest fixes - SAVED (not published)
- **Fight glare (owner: "whatever BvB does")**: arena box front pane is no longer glass (invisible matte SmoothPlastic, Reflectance 0, no shadow; name `Glass` kept for the win TV). While your camera is on your own board, your client alone turns SunRays off, softens Bloom, hides the sun disc and Atmosphere glare, and hides the lit lobby pieces (leaderboards, shops, portal, bundle, machines, group sign + their lights/beams/particles). Everything goes back to the exact old values when the camera returns. Server lighting untouched. Recorded in Design Rules.
- Daily Rewards: no more "DAILY REWARD!" popup over the slot roll (server `Thanks` removed; the roll's "You got ...!" is the one reveal). Cards and roll show the VIP-doubled amount.
- Tutorial: the "Pick an egg!" line sits in the pick title's band (big line only), clear of the card names. "Tap FREE!" scrolls Store > Eggs until FREE is on screen.
- HUD: the left column fits between the top and the coin/gem panel (shrinks on short screens; thumbstick zone follows it).
- Gift icon: one tap closes an open window and opens the dropdown, right under the icon.
- Open 10 draw: at most 4 big rows on screen, the view slides down as rows land, Skip has its own strip and scales with the screen.
- "All 3 done bonus" label fits left of the gem; Rewards card shrinks to its rows (no Streak gap). Pick dim darker (0.25 transparency). Corner egg 140 px (was 100) and zoomed in. Profile says "Online Wins" / "Online Win Rate" (bot wins excluded, owner rule).
- Not changed: live Robux prices (the 10% is the owner's Roblox Plus discount shown in Creator Hub).
- Verified: world rebuilt + full install in Edit (twice, after a Studio restart), selftest PASS 178, practice match: SunRays off + sun disc hidden during the match view, restored to the original values (SunRays on, 0.483) after Leave; one-tap Gift with Daily open (dropdown at y 4 under the icon); left column ends 47 px above the coins at 1914x878; console clean; saved after each install/test; HttpEnabled false. 3D doesn't draw in MCP captures, so the glare was checked by values, not by eye.

## 2026-10-09 - Egg VS Egg: progression round (BvB gap items 6-8) - SAVED (not published)
- **Level rewards Lv 2-10 = 7 eggs out of 9**, still shuffled per player and the same pool for everyone. Two are Legendary: one lands on Lv 3 or 4, the other on Lv 10 (Unicorn / Griffin). The others are Turtle, Frog, Penguin, Spider, Octopus, plus 500 coins and 15 gems. Band 1's old coins / crate / XP boost are gone; band 2's 800 coins went up to 1,500. Code: EggConfig "Progression (2026-10-09)" section, which wraps `C.LevelRewardFor` for Lv 2-10.
- **Daily day 3 = new exclusive Epic "Night Owl Egg"** (`Owl`: purple owl, uses Dodo's tuned stats, never in a gacha, store, steal or trade). Day 7 is still Panda.
- **Fusion looks** (`U.varDeco` in EggCosmetics): Golden copies get a gold card frame and blue + gold sparkles twinkling on the egg. Rainbow copies get a rotating rainbow frame (UIGradient on the stroke), rainbow sparkles and a rainbow-gradient name. Shown on pick cards, corner eggs, the inventory grid + detail, and the Fusion tab. Board sparkles: Golden = pale blue + gold, Rainbow = full rainbow. Corner eggs now show each player's own look (before, everyone was drawn with your look).
- **Per-egg KO counter**: each round won adds 1 to `d.EggKOs[egg]` for the winner's picked egg (bot matches count). A small crosshair + number (`U.koBadge`; hidden at 0) shows on the pick card, under the corner egg (server sends `info = {[slot] = {v, ko}}` with Pick / Picks / Aim) and in the inventory grid + detail.
- Selftests (Profile plug-in "Progression"): Lv 2-10 egg count + Legendary spots for 5 players, day 3 exclusive granted once, KO +1 only on a round win, EggKOs in the view and kept by F.fill.
- Verified: installed in Edit, EggSimTest PASS 46154, selftest PASS 178 (Play), console clean, saved after the install and after the test, HttpEnabled false.

## 2026-10-09 - Egg VS Egg: BvB-style damage (abilities, not bumps) - SAVED (not published)
- Ball VS Ball gap #1: an egg-egg bump now does only the hitter's own `Bump`. That is **0 for 35 of 51 eggs**. Only 16 "bumper" eggs, whose power is about contact, hurt on a bump: Dino, Hedgehog, Shark, Bee, Robot, Sabertooth, Pterodactyl, T-Rex, Kraken, Mammoth, Triceratops, Megalodon, Golden Goose, Cerberus, Leviathan, Robux Egg (`EggDef.B` x `P` x rarity).
- All other damage comes from abilities, each scaled by its egg's power (`EggDef.Pow` = `P` x `C.PowScale` 4.4 x rarity; `P` is auto-tuned per egg, about 7,000 sims per pass). `C.HitScale` and `C.RarityHit` are gone.
- Touch powers work on any touch, even with 0 bump damage: Freeze hit + freeze, Burn, Frenzy water, a Chomp bite (+8), a Dash ram (+10), a Bouncy charge (+1.5 per bounce), a Ghost spook (+8 while see-through), a Shield bash (+8 while the shield is up).
- New ability damage: the Heal glow hurts foes near it, Web strands sting, Blizzard hurts as it freezes, and the Rainbow blast hits the nearest foe. The Shield grows back (1 every 5 s). Split pops a mini egg every 5 s (up to 2). Split and Swarm buddies are small bumpers. A bomb goes off at once when an enemy touches it.
- The anti-stall +25% now hits ability damage too (wall spikes excluded). "Winner survives at 1 HP" and 0 draws are kept. The egg card shows a "Bump" stat only for bumpers (no "Hit 0"). Kid-word descriptions updated for Bouncy, Freeze, Burn, Ghost, Shield, Heal, Split, Web, Blizzard, Rainbow.
- EggSimTest: new check that most eggs have Bump = 0 (at most 40% bumpers), every Chomp egg is a bumper, a per-egg table, a timeout count, and a rarity batch of 2,000 games. Round length must be 10-22 s.
- Win rates (6,000-sim batch): Common 43.3%, Rare 43.9%, Epic 45.0%, Legendary 52.0%, Mythic 56.0%, Secret 64.5%. Per egg: lowest 36%, highest 69%. Rounds average 15.7 s, about 1.4% end at the 40 s timeout (hp% decides), double KOs 0-0.5%. Common beats Secret 20.6%. After that batch I gave Secret eggs a small P bump. The EggSimTest run after it: Common 39.7, Rare 47.1, Epic 46.9, Legendary 50.5, Mythic 55.7, Secret 66.5.

  | Egg | Win | Egg | Win | Egg | Win | Egg | Win |
  |---|---|---|---|---|---|---|---|
  | Dino (B) | 46 | Chick | 42 | Bunny | 41 | Frog | 39 |
  | Hedgehog (B) | 45 | Turtle | 47 | Mouse | 42 | Piggy | 46 |
  | Penguin | 45 | Spider | 36 | Shark (B) | 48 | Ghost | 40 |
  | Bee (B) | 51 | Bomb | 44 | Kitty | 43 | Robot (B) | 46 |
  | Alien | 49 | Storm | 43 | Lava | 43 | Yeti | 51 |
  | Octopus | 39 | Dodo | 50 | Sabertooth (B) | 41 | Ptero (B) | 45 |
  | Dragon | 49 | Unicorn | 50 | T-Rex (B) | 55 | Kraken (B) | 50 |
  | Phoenix | 50 | Mammoth (B) | 61 | Trike (B) | 57 | Megalodon (B) | 55 |
  | Griffin | 51 | Pegasus | 54 | Basilisk | 50 | Goose (B) | 61 |
  | Galaxy | 52 | Hydra | 59 | Fried | 56 | Rotten | 54 |
  | Kitsune | 60 | Cerberus (B) | 53 | Leviathan (B) | 55 | Frost Wyrm | 53 |
  | Chick Train | 57 | Rainbow | 69 | Celestial | 66 | Shadow Phoenix | 66 |
  | Panda | 49 | Nova Seraph | 56 | Robux Egg (B) | 45 | | |
- Verified: installed in Edit, EggSimTest PASS 45309, selftest PASS 172 (Play), console clean, saved after every install and test, HttpEnabled false.

## 2026-10-09 - Egg VS Egg: money round (BvB copy) - SAVED (not published)
- Limited serial Mythic **Nova Seraph Egg** (violet + neon-cyan scales, big wings, gold crown, glitter aura; Star Fall egg power, Laser when hatched) in a new Store **Events** tab: 799 R$ alone, 1,599 R$ bundle (Rainbow look + 800 gems + 25,000 coins). Real end 2026-10-23 00:00 UTC, then "Ended" and the product is refused. Each copy gets a global serial (#1, #2...), handed out only after the receipt save succeeded; "#12" shows on inventory cards and details.
- Weekly top 50 spenders get the exclusive **Robux Egg** (gold coin shell, Gold power) at the weekly reset: one server claims each week (UpdateAsync + 10 min lease), offline players get it from an inbox on their next join, never twice.
- Gems like BvB: same 5 products with fewer gems (49=50 ... 999=1,050) + 2,499 / 4,999 / 9,999 packs (9,999 = 14,000, BEST VALUE; middle packs stay the weaker deal) + two 49 R$ daily gem deals.
- Keep Streak 19 R$: 10 s offer after a real loss with streak 2+; gold crown + streak number over heads.
- Trading Sign game pass 99 R$ (+ gift product): pick up to 3 wanted eggs from the trade panel; a "Want:" sign over your head.
- Daily Store: Legendary egg slot 599 R$ (Epic 149) + a Robux row of 2 cracks (69/129/299) and 2 flyers (149/399/799).
- Creator Hub: 16 new products + 1 pass created, 6 products updated (ids in "Egg VS Egg Robux.md"); Max players 25; private servers were already off.
- Verified: installed in Edit, selftest PASS 172 (new Money checks: decoy ladder, gem deals daily, serials unique + only after save, weekly grant exactly once, keep-streak only after a loss, limited refused after end), every client Act kind has a handler, console clean, Events / Daily Store / Gems / Keep Streak checked on screen (viewports don't render in screen_capture), saved, HttpEnabled false.
- Owner to-do: RTBF template for EggVsEgg_RewardInbox_v1; the next limited egg before Oct 23; new product icons use the shared icon.

## 2026-10-09 - Egg VS Egg: tutorial / offer tile / profile X follow-ups - SAVED (not published)
- Tutorial: removed the "Steal an egg" step (6). The tutorial match is a practice bot, and bot wins never steal, so that step could never show. The flow is now round/hearts (5) -> FREE Coins roll (7) -> "Have fun!" (8). The server's H.Tut refuses step 6 and anything above C.TutSteps (was 0..50), with a selftest check. Old saves at 5 or 6 go straight to the free roll. EggClient, EggServer, EggConfig comment, CONTRACT.
- 12 h Egg Offer tile: the layout is now timer 0-22, egg + disc 22-78, price 80-106, so "R$ 45" no longer covers the bottom of the egg. The egg is a bit smaller (56 px tall, was 70). (EggSocial)
- Profile: the name bar stops 56 px short of the right edge, so it ends about 12 px left of the window X. (EggProfile)
- KO sequence, checked in code only: the white flash + 0.25 s shake hold, then the 1.4 s zoom (EggMatch). The crack comes at 0.8 s and the flyer at about 1.15 s (EggCosmetics). The heart pops on the flyer hit at about 2.2 s, with a 3 s fallback. Nothing needed fixing.
- Verified: installed in Edit, EggSimTest PASS, selftest PASS 152, saved. Studio then closed during the session, so the on-screen practice match was NOT watched, and the offer tile / profile X still need a screenshot check. HttpEnabled false.

## 2026-10-09 - Egg VS Egg: match-feel playtest fixes - SAVED (not published)
- No more double KOs. In an egg-egg bump the egg that rammed harder deals its full hit and takes half back (`C.Match.BumpBack = 0.5`). An egg that gets knocked out can't hit back. If both eggs still fall in the same step, the winner (by hp%) stays up at 1 HP and only the loser shows a KO. EggSimTest: 0/200 double KOs (was 35%).
- Re-tuned Hit by rarity (`C.RarityHit` Common x1.08, Rare x0.96). Win rates: Common 42.9%, Rare 48.9%, Epic 43.7%, Legendary 49.7%, Mythic 52.5%, Secret 70.8%. Common beats Secret 25%. Rounds average 15.4 s, 0 draws.
- Steal screen: the timer bar now sits under the cards. "STEAL AN EGG!" turns into "YOU STOLE A ...!", so the titles no longer stack, and the timer hides. After your pick the other 2 cards flip face up, greyed out, so you see what you missed.
- The practice bot's egg is now Common 60% / Rare 28% / Epic 12%, so new players see more abilities (`POOL.botEgg`, with a selftest check). The tutorial bot still uses a weak Common.
- Sound and the KO moment: wall bounces play a wood "tock" (9120917813) instead of the stock jump-land. The vault has no custom boom yet, so the stock boom stays but is quieter. On the round-ending KO the frame holds for 0.25 s with a white flash and a small shake before the zoom. This is client-only; the server timing is unchanged.
- (coordinator) While you're in a match, the decor eye-eggs and the mascot are hidden locally with the other boards. The winner's Crack burst now scales with the board's `Scale` attribute (the flyer hit on the avatar does not).
- Verified: EggSimTest PASS, selftest PASS 152, a bot match in Play (1 KO per round), console clean. HttpEnabled false.

## 2026-10-09 - Egg VS Egg: systems / economy playtest fixes - SAVED (not published)
- Practice-bot wins no longer give a steal or count for the Steal quest (coins + XP only). The Extra Heart (19 R$) is never offered vs bots, so there is no 8 s pause.
- A loss pays 20 coins like BvB (no +30 steal money; 10 vs a bot). A win is still 100 + streak.
- Store > Eggs hatches from anywhere (the machine prompts still work). The country block and server checks are unchanged.
- New players get ONE free Coins roll after their first battle (server flag `FreeRoll`, once per player). Open 1 turns green "FREE!" and tutorial step 7 now says "Get a FREE egg here!" and then "Tap FREE!".
- Gems gacha odds are now Rare 55 / Epic 33 / Legendary 9 / Mythic 2.5 / Secret 0.5. The menu shows the real odds, and EggSimTest checks every rarity.
- Spender boards now count game passes too (the pass price is added once per pass, after UserOwnsGamePassAsync confirms the buy). Each viewer sees a blue "your rank" row under both boards ("-" if not in the top 100).
- 12 h Egg Offer tile: the egg is bigger and sits on a light disc, so it no longer looks like an empty card. The price (45 vs 49) was left alone.
- Kid fixes: with only 3 eggs, All Eggs and Reroll are grey with "Get more eggs!". New "All 3 done bonus" quest row (15 gems, once a day). The Lv 2-10 Bunny reward is now Turtle.
- 2v2: after 25 s with empty slots, practice bots (random Commons) fill them so the match always starts. These count as bot matches (half pay, no steal), and the signs and Live state update as usual.
- Server leaderboard rows now use BuilderSansBold instead of FredokaOne.
- Checks: selftest PASS 152, console clean, every client Act kind has a server handler (new: ClaimQuestBonus). EggSimTest passes every check except "double KOs 18/200": that comes from another agent's EggSim edit at 20:19 and is not part of this change. HttpEnabled off.
## 2026-10-09 - Egg VS Egg: arena boxes shrunk to BvB size (review item #1) - SAVED (not published)
- Boxes are now ~16 studs (3 avatars tall) instead of ~25. New Board attribute `Scale` = 16/24; the sim (22-unit playfield, physics, balance) is unchanged, only the drawing scales (EggBoard, EggMatch, EggCosmetics, EggWorldBuilder). Stands, floors and the Cam moved in so avatars still stand right beside the box.
- Fight camera now frames the box at 85% of the screen height (was ~75% in the playtest); the round-end KO zoom pushes in much closer, then back.
- Checks: contract check OK (incl. Scale + stands beside the box), z-scan 0, selftest PASS 151, EggSimTest PASS, console clean. Practice match on Board1: eggs ~1/5 of the box, bounce on the visible bevel edge, pointer -> launch angle exact (pointer at sim (2.01, 5.32) -> 33.4 deg expected, 33.2 deg measured from snapshots), FOV 53.7. 2v2 (Board11) framing checked by the same math (85%, stands fit); no live 2v2 fight was run.
- Backups: scratchpad `bak_scale/`.

## 2026-10-09 - Egg VS Egg: map round 4 (review items 2-8 + 10) - SAVED (not published)
- Arena boxes: neon frame strips removed (plain one-colour boxes). Screen size unchanged (box shrink #1 is for a separate agent).
- 2v2 pair (Board11/12) moved to the far end of the arena island (x -40 / +40, z -130; island now runs to z -156). The 2v2 annex island + bridge are gone, so the plaza's back edge opens onto the sea. Tested: Play "2v2" puts you on Board11 PadA1, and the portal prompt is live.
- Every map label now uses BvB fonts: Michroma for titles and names, BuilderSansBold for "0/2 PLAYERS", "Win 100" and the "Ends in" timers (stroke 2). No FredokaOne is left in World.
- Path widened 22 -> 30 (terraces 31 deep, island still 92 wide), both arrow lanes kept. Spender board titles now float above the frames.
- StoreStand deleted (the server skips it when missing; the Store stays on the HUD). Cracks + Flyers shops are ~1.6x bigger, Flyers moved to (27, 108), a 6-stud rocket floats and spins over Flyers.
- Mascot + 4 decor eggs are now smooth (ellipsoid + round disc eyes, about 10 parts each). Mascot is 20 x 26 on a taller column; decor eggs bob and sway (new EggWorld "floating props": Model attrs Bob / BobTime / Sway / Spin). Wins / Streak boards moved to either side of the mascot at the far end, so only the spender V + portal stand behind spawn.
- Checks: contract check OK, z-scan 0 hits, 1954 parts, Lighting untouched, selftest PASS 143, a practice match on Board1 ran Pick -> Aim -> Fight with snapshots, and the decor eggs + rocket animate on the client. HttpEnabled off. Studio viewport captures came back blank, so there are no screenshots this round.
- Still to do: the server-drawn leaderboard rows (EggServer `label`, EggSocialServer row labels) still use FredokaOne. That is a 1-line change in each shared file.

## 2026-10-09 - Egg VS Egg: windows / store / HUD fixes from the playtest - SAVED (not published)
- Egg Gacha opens at the top on PC (every window now opens scrolled to its top); it only jumps down to the Open buttons on short phone screens (height < 600). The "10% OFF" tag is a small red tag on the Open 10 button's top-right corner, clear of the text.
- Window X: a 56 px grey square inside the top-right corner (was 68 px sticking out over the quest panel).
- Store (HUD button) opens on a new first tab **Eggs** = the same Coins + Gems Egg Gacha panels as the machine menu; tab order Eggs / Cracks / Flyers / Featured / Daily Store / Passes / Gems. Store window is now 1180 x 810 so both machines fit side by side. Hatching from the Store tab reopens the Store after the draw.
- Daily Rewards: claiming plays a BvB slot roll over the 7-day grid (rarity bottom bars, orange centre line, Skip), lands on today's reward, pops it with "You got ...!" + OK, then the grid returns.
- HUD: Emotes button under Eggs (opens Roblox's emote wheel via GuiService:SetEmotesMenuOpen, key R on PC), avatar head first in the top bar (opens your Profile). Invite moved under Emotes.
- New 2nd Outline icons (Asset IDs): Codes (Codes), Mail (Chat bubble, Mails), Fuse (Golden Upgrade, Fusion tab), Emote (Full Body). The inventory title follows its tab (Eggs / Cracks / Flyers / Fusion).
- Owner rule "pops grow from the middle": `U.centre(g)` in EggUI. Kit buttons (tile / flat) re-anchor to their centre the first time they pop; buttons inside list / grid layouts darken on press instead of scaling (layouts ignore AnchorPoint). Fixed: window X, prompt key, Lv Reward pill, daily-roll + gacha-draw landing cards, pick cards (now a centred card in a fixed slot), the egg under each fight portrait, Lock Aim pulse, the heart pop (a centred copy pops outside the hearts row).
- Checks: installed in Edit, selftest PASS 143, console clean (no game errors), every client Act kind has a server handler. Studio captures: gacha (PC 1920x1080, top visible, tag clear), Store Eggs tab, daily roll mid-spin, emote wheel open, Profile from the head button; hover pop keeps the button's centre fixed.

## 2026-10-09 - Egg VS Egg: BvB lobby pieces wired (bundle display, spender pedestals, win TV) - SAVED (not published)
- **Bundle display**: its hidden `Prompt` part now has a "View / Mega Egg Bundle" prompt that opens the Store on the Featured tab (server sends Fx Open "Featured", EggWorld opens it). The "Ends in" text counts down to the real end date every second (server time) and shows "Ended" after; the prompt turns off once the bundle has ended.
- **Pedestals**: Pedestal1..3 show the top 3 all-time spenders (#1/#2/#3) as 1.4x avatars with the right arm raised, standing on the pedestal, with a name tag. Checked every 60 s with the spender board; only rebuilt when the player on it changes; empty board = empty pedestals. (Note: this follows the task, so the pedestal `For` attribute is not used yet.) Studio test: workspace attribute `EggFakeSpenders` = true (Studio only).
- **Win TV**: when a match ends (after the steal phase) the server puts the winners' UserIds on the board for 4 s (attribute `Winner`). Everyone within 200 studs sees the box's glass front turn into a blue scan-line screen with the winners' headshots (2 in 2v2) and a gold crown. No words. The box stays visible until it ends.
- Files: EggSocialServer.luau (prompt, pedestals, Winner attribute, 2 selftest checks), EggWorld.luau (countdown, Featured open, TV). No EggServer/EggShop edits.
- Verified in Studio: selftest PASS 143, fake top 3 dressed (feet on the pedestal, facing spawn, hand above the head, cached on refresh), TV shows with the headshot on the face toward the pads and clears, Featured tab opens, console clean, HttpEnabled false, saved.

## 2026-10-09 - Egg VS Egg: playtest MATCH/PICK fixes (no silent draws, Pick Any timer, pick buttons) - SAVED (not published)
- **No more draws** (EggSim): a double KO now goes to the egg that had more HP % before the last hit (the old code compared HP % after both were at 0, so it always came out "Draw" - 75 of 200 test rounds were double KOs). A timeout goes to more HP %. An exact tie is a seeded coin flip. EggSimTest: draws are now a failure, plus new double-KO / tie / timeout checks.
- **Pick Any window**: its title counts down ("Pick Any Egg - 12"), it closes when the pick phase ends, a late egg click is ignored, and launch clicks are ignored for 0.4 s after Aim starts, so a late pick click can't launch your egg.
- **Pick buttons**: "Free" and the gem price tag sit just above each button's top-left, clear of the border. "Reroll" + its icon now sit inside the button. The buttons moved down 26 px so the tags don't touch the cards.
- **Roulette**: each card's line now changes with the spinning egg (it used to go blank for 1-2 s after a Reroll).
- **Rewards card**: no "Streak 0" row, and no streak row after bot matches (server End data now has `bot`).
- **Corner egg name** now starts at the screen edge and shrinks to fit (it was centred near the edge, so long names like "Chicken Train Egg" ran off-screen). Card / grid / steal names were already auto-fit, and the test with "Shadow Phoenix Egg" fits.
- Verified in Studio: EggSimTest PASS (avg round 13.4 s, 0 draws), selftest PASS 141, practice match (Reroll roulette lines, Pick Any timer + auto-close, Rewards card without streak), console clean, HttpEnabled false, saved.

## 2026-10-09 - Egg VS Egg: map round 3 - BvB two-island layout - SAVED (not published)
- Rebuilt `EggWorldBuilder.luau` from "Ball VS Ball Map References.md" (crash-safe swap kept: new World built first, old destroyed after). Spawn plaza 76 x 70 + arena island 92 x 184, joined by a 22-wide black path neck with 45-degree flares; sea shows on both sides. Each island has its own black + blue-neon rim; arena terraces are glass, 2 studs above the sunken path, with a 1-stud step lip and a cyan edge line.
- Arenas: 5 x 1v1 per side, 36 apart (Board1..10). Board11/12 (2v2) sit on a small annex behind the spender boards, reached by a bridge or the 2V2 portal (the server teleports players onto the pads). The box stands on its slab with a slimmer shell (0.6 walls, 4.5 deep). The Screen stays 24 x 24 so the sim -> world mapping, egg size and fight camera don't change; the Cam and Stands moved down with the box. Remaining difference from BvB: our box is ~25 studs wide vs their ~15.
- Spawn plaza: the 2V2 portal is now BEHIND spawn (nothing blocks the view down the path to the mascot), between the spender boards, which stand in a V (24 x 12, bottom 7 up, 15 deg in). All 4 leaderboards now share one blue BvB frame (fixes the pale-grey Wins board). New glowing Pedestal1..3 (decor, attr `For`). Gacha machines front-left, group arcade cabinet (GroupSign) left of the path mouth, new `BundleDisplay` (spinning winged egg, "Ends in" text, glowing BUY box, Part `Prompt`) right of it, StoreStand front-right, Flyers right-middle (+ glider kite), Cracks left-back with a Beam spotlight + spark burst. Shops are dark plinth stands (no market stalls). 4 big static chevrons lead from spawn onto the path.
- Path: 22 wide, two opposite lanes of thin white neon chevrons, 3 studs apart (moving). Mascot egg (~22 tall) sits on a navy column at the far end. 4 giant voxel eye-eggs (blue left, orange and purple right, orange-red floating high behind the boards).
- EggWorld (client): join pads glow red / blue while a player stands on them (local 4 Hz check); the bundle item spins.
- Checks: contract check OK (check2 extended: 12 boards, BundleDisplay, Pedestal1..3, portal behind spawn), z-fight scan 0, 2,095 parts (limit 4,000), Lighting untouched. Play test: selftest PASS 141; practice match on Board1 (box Live, fight camera on Cam, idle boxes hidden); Play "2v2" puts you on Board11.PadA1 (sign 1/4), pad glow shows (fixed it lighting the PadArea slab too). Studio screen captures were black, so the map was checked with top-down / spawn front / spawn back / arena-row renders made from the part data. HttpEnabled false, saved.

## 2026-10-09 - Egg VS Egg: egg + creature art pass - SAVED (not published)
All 49 eggs + hatched creatures built in a temporary Edit grid (egg / egg with 3 cracks / creature), screenshotted before and after, critiqued, improved. Only the voxel recipe code in EggConfig changed (C.EggParts helpers + a few Look colours / body types); no stats, odds, abilities or ids.
- **Faces:** bigger eyes with a white highlight pixel on Dot / Big / Angry eyes; glow eyes get a dark socket on light shells (Frost Wyrm, Kitsune, Phoenix...) so they read; **Angry brows flipped** (inner ends down - they looked worried before; Dragon, Yeti, Sabertooth, Griffin, T-Rex, Shark, Storm, Bomb).
- **Cracks** are now real zig-zag crack lines (3 joined slanted segments per stage: one down from the top, two up from the bottom), bolder, each inside one shell layer.
- **Dino egg** (owner's reference): bigger white spikes with a tall middle one.
- **Creatures:** Frog is a squat frog (new "Frog" body: wide body, haunches, eye bumps); Dino / T-Rex get back spikes + a tapered tail; Hedgehog gets back quills; Dragon / Rainbow / Frost Wyrm / Shadow Phoenix get big raised 2-piece wings, Griffin / Pegasus too (Pegasus wings now sky blue so they show on white); Triceratops frill and Basilisk hood now sit behind the head (they were buried inside it); Lava Lizard has a long tail; Phoenix / Lava flames are bigger on the creature; Ghost has a wavy sheet hem + arm nubs; Spider has red back marks; Star Kitty is a lighter purple with glowing star dots (Unicorn gets star dots too); Bee wings + Spider / Bee / Stink Bug legs no longer float.
- **No z-fighting / floating parts:** a spec-level scan (both faces visible, same direction, < 0.025 studs apart, overlapping) went from 103 issues to 0 at scales 1, 1.6 and 2.2 (teeth / mouth tops, eye whites on shell layer lines, cat ears vs top layer, bellies, crowns, gems, tail tips, manes). Max 39 parts per model (limit 40).
- EggSimTest PASS (43,097 checks), server selftest PASS 141. Screenshots: `.tools/EggVsEgg/shots_artpass_2026-10-09/` (compare_1..6 = before over after; after_bigeyes_final = the Big-eye pupil fix that came after after_1..6).

## 2026-10-09 - Egg VS Egg: effects pass (BvB-clean fight VFX, custom texture pack) - SAVED (not published)
- New VFX texture pack made with Pillow (`.tools/EggVsEgg/img/vfx/`: glow, sparkle, shell chips 2x2 flipbook, yolk splat, ring, smoke puff, spark streak, soft line), uploaded via Open Cloud; ids in [[Asset IDs]] "Egg VS Egg VFX textures" (`U.VFX`).
- EggBoard: one pooled kit (8 invisible anchors x 7 disabled emitters, Emit() only - no per-hit parts) replaces the old sparkle/confetti bursts and the neon bomb ball. Egg-egg hit = the two Hit events are paired into ONE contact burst at the contact point (glow + small ring + tight sparks, scaled by damage; the white flash stays); lone shots get a small spark, burn/poison ticks none. Wall bounce = tiny dust puff at the wall (+ soft Land tick). Crack stage = shell chips fly off. Hatch = glow + yolk splat + gold ring + chips + sparkles, synced to the critter appearing, and the critter pops out (small -> overshoot -> settle). KO = shell explodes into chips + puff + ring (winner's Crack cosmetic still plays on top). Golden Yolk = gold sparkle ring. Bombs = hot flash + ring the size of the blast + sparks + smoke.
- Ability objects: wall spikes grow out of the wall with a little burst (+ soft pop), lasers get a soft glow Beam (replaces the blocky glow part) + a flash when they appear, fried-egg puddles drift embers, stink clouds use soft puffs. No word pop-ups added; no Lighting touched; only existing sound ids.
- EggCosmetics: cracks/flyers use the new sparkle + puff textures and about 40% fewer particles.
- Tested in Studio: install OK, selftest PASS 141, practice match + injected events/objects on Board2 (beam glow 22 studs, thorns grown, textures fetched), EggFx back to baseline after rounds (8 anchors + static box only), console clean, HttpEnabled false, saved.

## 2026-10-09 - Egg VS Egg: always 3 pick cards, "Free Reroll" pass, pick roulette - SAVED (not published)
- Owner: "make sure it's 3 eggs in the match selection and not four". The pick now offers exactly 3 eggs for everyone (EggServer `F.offerEggs` uses `K.Picks` only; EggMatch cards always 270 px wide).
- The "4 Egg Picks" pass (key `FourPicks`, id 2023550296; gift product 3716988763, ids unchanged) is now **"Free Reroll"** - "1 free reroll every match!" (EggConfig `C.Passes.FourPicks` Name/Desc; the gift product is named "Gift Free Reroll" automatically). Server: `F.freeReroll(M, e)` - H.Reroll skips the gem charge once per match for pass owners (before Reroll tokens / gems); the Pick message carries `freeReroll`, and the pick screen's Reroll button shows "Free" instead of the gem price.
- Pick roulette (owner: "it has this roulette animation"): when a match's 3 cards first appear and after a Reroll, each card flicks through random eggs from your collection, slows down and lands on the real option left to right (~1.5 s), tick per flick, pop + gold glow on landing. Client-only (EggMatch `spinCards`); one ViewportFrame per card, 4 egg models built once and swapped by Parent; picks wait until it lands, tapping a card skips it. Not replayed on later rounds of the same match.
- Selftest: 3 new checks (pass owner still gets 3 options; first reroll free; second costs 3 gems) - PASS 141. Roulette checked live in a practice match (match start + reroll).
- Creator Hub updated + read back: pass 2023550296 = "Free Reroll", product 3716988763 = "Gift Free Reroll", both "1 free reroll every match!" (price 149, for sale, managed pricing off - unchanged).

## 2026-10-09 - Egg VS Egg polish loop: devices + performance - SAVED (not published)
- Device sweep (Studio emulator: iphone_14, iphone_16_pro_max, ipad_9th_generation, hd_1080): lobby HUD, Store, Egg Gacha, Inventory, Daily, Trade, Gifts, Profile, pick, aim, fight. PC (hd_1080) unchanged (no tap pads, same window sizes).
- Touch targets: `U.tapConnect` (EggUI) gives every button drawn under 44 px on a touch screen an invisible, larger "TapPad" (same look; fixes quest Claim 37x20, Trade tab, Invite, gems "+", Gift, small window X on phones). Egg Gacha "View All" tap area enlarged (text where it was).
- Move area (EggClient fitStick): measured from the real buttons - stops left of the 2V2 button, starts below the left tile column, and right of the gems "+" when the idle stick still fits; the gem row's tap area is off on touch screens (the "+" still opens Gems). No button left in the thumbstick zone on iPhone 14 / 16 Pro Max.
- Match on phones: touch controls hidden while in a match (GuiService.TouchControlsEnabled; nobody walks there) so aiming never grabs the thumbstick; "Lock Aim" was cut off the bottom on iPhone 14 (fixed px offset) - aim + Extra Heart offer offsets now shrink with the HUD; pick cards ~20% bigger on touch (readable descriptions); hearts over fighters' heads scale with the HUD.
- Egg Gacha on short screens opens scrolled to the Open 1 / Open 10 buttons (they were below the fold on phones).
- Performance: the server no longer streams other boards' snapshots to players fighting on their own board (their client hides those arenas anyway); path chevrons only move near the camera (~300 parts were moved every frame); removed per-frame table allocations (HUD coin counter, chick train renderer, gacha display-egg spin). Measured a bot match on iPhone 16 Pro Max: instances flat (51.6K -> 51.6K over 60 s), EggFx parts back to ~12 after rounds, no leaks found in server loops / player tables.
- Selftest PASS 141, console clean. Saved; emulator left on hd_1080 (Studio has no "off" preset id).

## 2026-10-09 - Egg VS Egg: mythical + extinct eggs - SAVED (not published)
15 new creature eggs (EggConfig, EggSim, EggBoard, EggSimTest, CONTRACT). Every egg has its own voxel look (egg + hatched creature), up to 37 parts.
- **Epic (extinct):** Dodo (Bouncy / Dash), Sabertooth (Chomp / Roar), Pterodactyl (Dash / Swarm).
- **Legendary:** Mammoth (Stomp / Roar), Triceratops (Shield / Dash), Megalodon (Frenzy / Frenzy), Griffin (Spike Shot / Dash), Pegasus (Ghost / Thunder), Basilisk (Stone Stare / Stone Stare).
- **Mythic:** Kitsune (Spirit Fire / Spirit Fire), Cerberus (Burn / Chomp), Leviathan (Magnet / Frenzy), Frost Wyrm (Blizzard / Laser).
- **Secret (Gems gacha only):** Celestial Dragon (Star Fall / Star Fall), Shadow Phoenix (Spirit Fire / Fireball). Both have a glitter aura on the board.
- 4 new abilities, all things you can see: **Frenzy** ("Bites leave red water = super speed!": a red pool that stays all round, so own eggs in it move x1.35 and hit x1.2), **Spirit Fire** ("Magic flames spin around it!": up to 3 orbiting flames; each one pops on an enemy for damage and grows back), **Stone Stare** ("Its stare turns enemies to stone!": a beam that makes the nearest enemy a grey stone statue for 1 s), **Star Fall** ("Shooting stars stay as star traps!": a star falls from the top wall ahead of the enemy and waits as a trap, then booms when touched).
- Hatching: the creature is now the **same size as its egg** (no shrink; each creature model is scaled to fill its egg's box). Egg size vs box measured on BvB's fight shot (a ball is about 0.19 of the playfield) -> `C.SizeScale` 1.5 -> 1.25. The camera already frames the box at ~86% of the screen height like BvB, so it was not changed.
- Odds are unchanged per rarity, and each rarity's share is split evenly between its eggs: Coins gacha Common 60 / Rare 28 / Epic 9 / Legendary 2.5 / Mythic 0.5% (no Secret). Gems gacha Rare 50 / Epic 33 / Legendary 13 / Mythic 3.5 / Secret 0.5%, so each Secret egg is 0.125%. Counts now: Common 8, Rare 7, Epic 9, Legendary 11, Mythic 9, Secret 4 (+ Panda exclusive). New eggs are tradable because they come from the Gems gacha. They can be stolen and show up in the Daily Store / 12 h offer (Secrets never). Level rewards: Lava -> Dodo (Lv 11-20), Storm -> Sabertooth (Lv 21-30).
- Balance: every egg's Hit was retuned for base stats (no egg levels) with 10 sim rounds in Studio. Check run of 8,000 random fights + 2,000 Common vs Secret:

| Rarity | Win rate vs everyone |
|---|---|
| Common | 41.7% |
| Rare | 42.9% |
| Epic | 47.2% |
| Legendary | 48.5% |
| Mythic | 59.1% |
| Secret | 69.4% |
| Common vs Secret | 25.0% |

Average round 13.4 s; the longest hit the 40 s cap (the sim always ends). Win rates against everyone have to average 50%, so the asked-for 42 / 52 / 60 / 72 can't all be hit at once. Hit is very sensitive: +-30% Hit moves an egg from ~15% to ~95%.
- EggSimTest PASS (41,466 checks), server selftest PASS 138.

## 2026-10-09 - Egg VS Egg polish loop: map - SAVED (not published)
Compared against the BvB reference pictures (front/back of spawn, top-down, arena box, gacha, trade-list view). Only EggWorldBuilder.luau changed (EggWorld.luau needed nothing).
- Arenas: each board sits on a square dark slab (box stands on its far edge) with a thin light-blue edge line instead of neon. Pads = hollow blue/pink square outlines (the Pad parts are invisible), small blue/pink hexagon buttons either side. The leaning sign panel is gone: floating "0/2 PLAYERS" + "Win 100 [coin icon]" text just behind the pads. Boards moved out to x +-42, so there's a glass gap between the path and the slabs (BvB top-down).
- Path 18 -> 24 wide. Chevrons are white Neon (glowing light arrows), a bit bigger, still moving.
- Store = BvB "BUY" box: dark cube with a glowing pink tilted lid saying STORE on a dark plinth (awning, counter and display egg removed). Cracks/Flyers shops = dark plinth + low pedestal + crate + floating name (counter, back wall and big sign removed), so the plaza is less cluttered.
- 2V2 portal = glowing glass box with a dark frame on the round pad, white light disc at its floor (was a vertical ring).
- Mascot 30% smaller and lower, hovering just past the path's far end (visible over the portal from spawn). Platform rim glow band and top strip thicker.
- Crash-safe builder: the new World is built unparented and the old one is only destroyed after the build finishes.
- Contract check OK, z-fight scan 0, parts 1597, Lighting untouched. Saved.
- Still different: our floor is see-through light glass (owner rule) where BvB's is dark navy; pad colours stay A blue / B red to match the match UI (BvB has pink on the left); the mascot is a voxel egg, not a smooth ball; the arena boxes are a little deeper than BvB's thin boards (the glass pane at z +3.2 is in the contract).

## 2026-10-09 - Egg VS Egg polish loop: windows 2 - SAVED (not published)
- Fonts like BvB, set in the kit (EggUI): `U.FONT` = BuilderSansBold for body, cards and numbers (replaces FredokaOne everywhere). `U.WIDE` = Michroma, the thin wide font, applied with `U.wide(label)` (TextScaled, thin outline) to window titles, gacha/crate titles, "Daily Store" and Skip. The big X uses the bold font.
- Egg Gacha: a red "10% OFF" tag on Open 10. It's worked out from the real prices (5400 vs 6000, 540 vs 600), so it's not a fake price. There's one green "Tradable" (handshake) in the Gems panel title, as in BvB, replacing a tag on every prize card.
- Store: the Daily Store is now one navy panel with a blue line. The title and "Refreshes in" sit inside it, the cards are plain with no rays, and prices are full-width under each card. Featured/Passes/Gems cards are flat (the light top half is gone, the rays are calmer). The Daily Deal title doesn't repeat. Gem packs show the exact amount ("1,150 Gems") with "For the Gems Egg Gacha!" under it (the amount and BEST VALUE were repeated before). The Cracks/Flyers crate panels fit without scrolling.
- Inventory tabs (Eggs/Cracks/Flyers/Fusion) look like the Store tabs: picture on top, name along the bottom, 84 tall.
- Player list (Tab/Trade) rows are BvB's grey-blue, with a lighter header row.
- Profile: no extra "Profile" title (the big name bar is the title, in the wide font). The crowns behind Wins and Win Rate are faint grey. The window is shorter (no empty bottom). The Redeem Codes window is shorter too.
- End/Steal panels live in EggMatch (match agent's file): they only get the kit font/panel changes.
- Selftest PASS 138, console clean, HttpEnabled false.

## 2026-10-09 - Egg VS Egg: pick screen v2 - SAVED (not published)
- Cards like BvB's v2 picture: big bold egg name at the top (white with a dark outline), the egg in the grey square, a short one-line description, thin white border. Dark screen and the thin wide "CHOOSE YOUR EGG - N" title stay.
- Buttons under the cards: lavender "All Eggs" with a "Free" tag over its top-left (the first use each match). After that the tag shows a gem and 9. There's also a "Reroll" button with a drawn reroll icon and a gem 3 tag.
- Reroll (server H.Reroll): costs 3 gems (`C.Match.RerollGems`), or uses a bought Reroll token first. You need more eggs than your options. It gives a fresh set of options (eggs you weren't offered come first) and keeps them for the rest of the match. The Reroll Robux product still works.
- Hidden picks: Pick / Picks only show your own side's egg until every fighter, bot included, has picked. Everyone else is just a `picked` flag, so their portrait keeps the grey "?" egg with a green "Ready" under it. When all have picked, both eggs show at once (Picks + Aim carry them). Snapshots only stream during the fight.
- Selftest PASS 138 (new checks: reroll refused without gems, costs 3 + new options, stays for the next round, needs more eggs than options; picks hidden until both picked, then both revealed). EggSimTest PASS. Tested in a practice match: bot showed "Ready" + "?", both eggs showed at Aim, reroll changed the options and they stayed next round. Console clean.

## 2026-10-09 - Egg VS Egg: no egg levels
- Owner: balls in Ball VS Ball don't have levels, so nobody gets too OP. Eggs no longer level up from dupes: every copy fights with the same base stats (EggSim `mult = 1`, EggServer fight setup no longer reads a level, `C.LevelMult` returns 1).
- Save shape `Eggs[id] = {N = copies, T = tradable}` (profile V 2). Old saves convert in F.fill: Lv 5 + 2 dupes = 13 copies; old Golden/Rainbow copies are added to N. Trades / steals / gacha / daily / level rewards / store all add to N.
- Fusion = cosmetic skins only: 5 copies -> 1 Golden copy, 5 Golden -> Rainbow, usable any time (no Lv 6 gate, no +10% / +20%). Fusing only uses plain copies, never more than owned, T stays <= N; trading away copies keeps Golden/Rainbow <= N.
- UI: every egg "Lv N" label, level bar and "Lv 6+" gate removed (inventory, pick cards, Pick Any list, fusion, gacha summary). Shows "x3" copy counts; hatch summary says NEW! or x2.
- Selftests updated (migration, fusion copies, same stats for fresh vs many-copy eggs); EggSimTest updated.

## 2026-10-09 - Egg VS Egg polish loop 2: match flow looks + feels like Ball VS Ball - SAVED (not published)
- Camera: the box now fills ~85% of the screen height like BvB (was ~62%); the fighters stand just outside it. New `U.shake(amp, dur)` + `U.camZoom(pos, dur)` on the match camera.
- Box: the neon blue rim and glass haze are hidden locally (EggBoard), so it's BvB's matte navy box. The world model is unchanged.
- Aim: the other side's picked egg now waits at its start spot (BvB shows both). Flat white matte arrow (no glow), thicker dashes. Lock Aim is flat orange with wide caps text; the click icon has 5 burst lines.
- Fonts (match screens only): Michroma (thin wide caps) for "CHOOSE YOUR EGG - N", corner names, egg name under the portrait, Lock Aim, Free PICK ANY / All Eggs. Builder Sans Bold on the cards, Builder Sans ExtraBold for HP numbers + damage numbers. The Pick Any button is flat lavender.
- Practice bot: a plain blocky stand-in now stands on its stand with hearts over its head, so there are always two fighters and the flyer hits someone.
- Round end, BvB order: KO -> camera slowly zooms to the KO spot + shake -> (0.8 s) crack + winner's flyer -> the heart breaks in the corner AND over the head when the flyer hits (`U.flyerHit`, 3 s fallback) -> next pick. Server round pause 3 -> 4.5 s.
- Hits: the egg blinks white for a moment, small screen shake (bigger hits shake more), damage numbers pop in big and snap down.
- Selftest PASS 129, no console errors. Saved. (Studio screenshots stopped drawing 3D partway through; the 3D was checked in code: egg parts at x -6 / +6, Glow/Glass hidden, bot rig placed and cleaned up.)

## 2026-10-09 - Egg VS Egg polish loop: lobby HUD + windows match Ball VS Ball - SAVED (not published)
- EggUI kit: windows = one flat dark-navy panel, thin blue line, plain white title top-left, big light-grey square X on the corner (no blue gradient header/icon/studs). Cards (`U.navy`) flat dark navy with thin blue/rarity line; buttons (`U.tile`) soft gradient + thin darker edge, no studs. New `U.moneyBars(head)` (orange coin bar + blue gem bar + blue "+"), tokens `U.WIN/PANEL/LINE/TABOFF`.
- Screen dim now follows real window visibility (`U.syncDim`, hooked to every window's Visible) - a closed window can never leave the dim behind.
- HUD: "Daily Quests | Trade" tab pair like BvB (open tab bright blue, other dark grey, "Daily Quests" small / "Trade" big, no arrow), timer on its own line, flat grey rows, orange "x200", small grey "Undone" / blue "Claim". 2V2 = plain dark box; Gift top button = dark round like Roblox's. Gift dropdown = one dark panel with flat rows.
- Store: coin/gem bars in the header (Gift A Player = small gift square), tabs = big coloured tiles with picture + name, featured/pass cards dark navy with coloured rays. Egg Gacha: Open buttons orange/blue when affordable, light grey when not (BvB).
- Daily Rewards: dark cards, plain "Day N", padlocks on future days, green "Receive"; slot roll cards get rarity line + bottom bar. Profile tabs = light grey tiles.
- Selftest PASS 129, no console errors. Saved.

## 2026-10-09 - Egg VS Egg: round-end number glitch + selftest pop-ups - SAVED (not published)
- EggBoard: eggs hidden for the winner's flyer keep a `rec.hidden` flag (parts + HP number stay hidden even if the egg rebuilds), and an egg at 0 HP never shows a floating number (the "critter number without a model" glitch).
- EggServer: every Fx send goes through a wrapper that drops sends to a player whose profile is in the Studio selftest (no more hatch cards/windows popping on the tester's screen).
- Selftest PASS 129. Saved.

## 2026-10-08 - Egg VS Egg: "copy Ball VS Ball straight up" round (7 subagents) - SAVED (not published)
Source: [[Ball VS Ball Research]] + owner pictures. Plug-in loaders added (server ModuleScripts under EggServer, client ModuleScripts under EggClient, Install.luau installs EggCosmetics/Social/Trade/Profile/World files when present).
- World: Cracks + Flyers shops, 2V2 portal, giant mascot egg, group sign; all 4 leaderboards (Wins, Top Spenders, Weekly Top Spenders, Streak) behind spawn; moving path chevrons (client plug-in EggWorld, ~5 studs/s); arena boxes hidden until the board is Live (pads full / match).
- Cosmetics: Cracks + Flyers (10 each), crates 300/600 coins (Open 10 = 9x "10% OFF"), store + inventory tabs, winner's flyer hits the loser at round end, Fusion (5 spare copies -> Golden +10%, 5 Golden -> Rainbow +20%), old Robux win effects now grant special cracks.
- Social/HUD: ODDS tile (Random Epic Egg 9 R$, 3717353417, no fake crossed-out price), 12 h Egg Offer (49 R$, 3717353443), Invite "Free Egg +1", Gift menu (Codes UPD1, Daily, Online Rewards 6 stops/60 min, Updates, Mails), EXP/Coins x2 pills, 2V2 toggle left of Play, Quick Join, group free Gems roll (no likes), spender boards.
- Match: dark pick screen "CHOOSE YOUR EGG - 30" with 3 separate cards, the SAME 3 eggs per player all match, Free PICK ANY then All Eggs 9 gems, 30 s pick/aim with early advance, corner portraits + hearts + egg under portrait ("?" until picked), hearts over heads, fighters face the camera, Lock Aim, BvB box look, HP number only, lasting spikes/webs/lasers/bomb timers, new eggs Chicken Train (Secret), Fried + Rotten (Mythic), pair debounce 0.15 s, impact-speed damage, +10% speed at 15 s, +25% dmg at 35 s.
- Trade: Lv 10, only Gems-gacha copies (per-copy T count; trades received re-tradable; free group roll not tradable), trade records for crash safety + replay on load, Fair/Unfair bar, Confirm step, 5 s cooldown; custom player list replaces Roblox's (Tab).
- UI: 2nd Outline 256px icons (35 uploaded, [[Asset IDs]]), profile window (reward icon / player list), per-player shuffled level rewards (C.LevelRewardFor), flat BvB-style HUD. Gem decoy pricing 100/220/550/1,150/3,000.
- Final combined test: EggSimTest PASS 28,338 (Common 42% .. Secret 77%, rounds 13 s), server selftest PASS 129, no script errors. Saved.

## 2026-10-11 - Touchdown Valley: MASTER UPDATE (5v5 loop, battle pass, passes, 20 skins, auras, trails, codes, spectate fix) - IN PROGRESS
- Shared/Inventory.luau (comma-list attrs), new PROFILE keys (OwnedAuras/EquippedAura/OwnedTrails/EquippedTrail/OwnedEmotes/PassClaims/PassPremium/SeasonXP/Touchdowns/Hurdles), Install.luau pre-registers the new scripts and skips missing ones. Agents: LOOP, SKINS, COSMETICS, PASS, MONEY (lines below).
- MONEY: Passes.luau (VIP/Trail/Aura/Emote, id 0 = Coming soon; 7 emotes = Roblox R6 emote anims, Dance/Groove/Shuffle = pass + celebrations), PassService (Pass_* attrs on join/purchase/5 min, Remotes.Passes Prompt/Emote/SetCelebration), Emotes.client (wheel: hold G / EMOTE button / L1 / request "Emotes", locked = Emote pass prompt, centre = celebration picker; [VIP] gold chat prefix), PlayerTags VIP pill + gold Title line, codes ANTHONYISCOOL/RELEASS/TOUCHDOWN/WHFAN/ZARYYISLAME/ZAMMYISTUFF (KICKOFF dropped; active/expires/once + new messages), All-Star crate refused for PolicyService paid-random-restricted players, owner price list noted on Products (robux unchanged). Humanoid:PlayEmote/Animate hang here (R6 + BasicMovement disables Animate) -> emotes play on the Animator. Tested in Studio: tag, wheel, codes, VIP chat, all 7 anims; saved, not published.
- LOOP: RoundService rewritten for the 5v5 team loop (Home left / Away right, max 10, shuffled; kickoff -> Scramble (tackle = knocked down 2.5 s, no ping-pong) -> alternating attack phases, own skin ball each, Out = caught for the round, 6 phases then higher score, sudden death to 12 = draw; Wins/Coins/XP + SeasonXP, VIP x Passes.VIPBoost; Touchdowns/Hurdles/Catches attrs; celebration = Passes emote anim on the Animator); Abilities roles Scrambler/Attacker/Defender (Scrambler has hurdle + tackle); RoundUI = kickoff prompts + 3-2-1-GO; RoundStats card (winner, MVP, TDs, hurdles, catches, survival); GameHUD scoreboard bar, team/touchdown/winner banners, 3x3 side menu (+BATTLE PASS/AURAS/TRAILS/EMOTES), spectate fix (only Out/Spectator/lobby, toast otherwise, resets on Kickoff/Intermission, camera restored). Studio 2v2 with bots: wipe win, catch win, 6-phase 6-5 win, console clean; saved, not published.
- COSMETICS: Cosmetics.luau (25 auras / 30 trails, Common-Mythic, pass items VIP/Aura/Trail + Battle Pass ChampionAura/ChampionTrail, 4 crates with odds, 8-slice free aura spin every 10 min, dupes = 30% coins), CosmeticsService (Remotes.Cosmetics BuyAura/BuyTrail/OpenCrate/Spin/Equip/Unequip, DataLoaded + 0.35 s limit, Diamond crates refused for PolicyService paid-random-restricted; effects = one welded invisible part: aura = sparkle ring + rising particles at the feet + light, trail = Trail + moving-only particles, <= 2 emitters, Rate <= 20), CosmeticsUI (AURA SHOP / TRAIL SHOP: SHOP / CRATES / SPIN / INVENTORY, ViewportFrame dummy preview, crate reveal, Low Graphics + 12-nearest culling). Tested in Studio: buy, pass/battle-pass refusals, crate + reveal, spin + cooldown, equip, aura at the feet, console clean; saved, not published.
- PASS: BattlePass.luau (KICKOFF SEASON, ends 2026-11-10 UTC, 30 tiers x 300 SeasonXP, free + premium tracks incl. Chrono 15 / Godspeed 30 / ChampionTrail 10 / ChampionAura 20 / titles Rookie-Playmaker-MVP-Champion / Groove, Shuffle, Dance emotes / Cheer celebration / Cosmic Dust trail, 5 challenges, PremiumPass id 0 = Coming soon), BattlePassService (Remotes.BattlePass Claim/ClaimAll/ClaimChallenge/BuyPremium, tier/premium/season/claimed checks, 0.35 s limit, challenge progress from attr deltas + RoundState Ended, premium via UserOwnsGamePassAsync + purchase finished, restores Title/Celebration on join), BattlePassUI (request "BattlePass": two scrolling tracks, claim glow, lock tooltips, CLAIM ALL, CHALLENGES tab, 62 px buttons), PROFILE + PassChallenges/OwnedTitles. Tested in Studio: claims, refusals, claim all, challenges, panel; saved, not published.

## 2026-10-08 - Touchdown Valley: abilities by role (Push, timed hurdle + ragdoll, side dashes), round stats card, Robux currency shop, 8 new balls, sound settings, decor revert - SAVED (not published)
- Decor: NatureBuilder output (rocks, extra trees) removed from the lobby (it hid the map); Install.luau no longer runs it. Corner trees + polish stay.
- Abilities.client.luau replaces Dash + Hurdle. One dash key (Space / X / DASH button), direction = held keys: W front (everyone, 0.09 s = half), A / D left / right and S+A / S+D back diagonals (runners only, never defenders), S alone / standing still = nothing. Owner anims: right 93545065212526, left 72122075147571 (front dash: owner sends later -> ANIM.Front).
- Hurdle (Q / Y / HURDLE, runners only): client plays the anim + tells the server; it only "works" if a Defender's Push / touch lands within HURDLE_WINDOW 0.55 s -> that Defender is ragdolled (Motor6Ds -> BallSockets + PlatformStand, RAGDOLL_TIME 2.2 s, knock-back from their own client) and the carrier leaps over (server "Hurdled" -> client leap). Mistimed = nothing (3 s cooldown).
- Push (defenders: left click / R2 / PUSH button): server-validated, PUSH_RANGE 9 in a cone (PUSH_ARC 0.35, aim = client camera dir), 4 charges 0.7 s apart then 3 s reload (PushCharges / PushReadyAt attrs). Contact catch kept as a rare backup: CATCH_RANGE 4.5 -> 2.5. Bots push too.
- Ability bar: DASH + HURDLE (runners) / PUSH x/4 (defenders) side by side, same style; lobby = dash only. Same "DashBar" gui name so spectate hides it.
- Round end: RoundStats attr (JSON) -> RoundStats.client.luau card: MVP (winner > most catches > longest survivor), LONGEST SURVIVAL, MOST DEFENDER CATCHES. END_TIME 6 -> 8. Coins: winner 100, everyone else who played 15 (PLAY_COINS).
- Robux shop (subagent): Footballs.Products (6 packs, productId = 0 placeholders -> owner pastes Developer Product ids), ProductService.server.luau (ProcessReceipt: grant once per server, LobbyService.SaveNow saves the profile, then PurchaseHistory_v1 records the PurchaseId, else NotProcessedYet), CurrencyShop.client.luau ("GET COINS & DIAMONDS" panel; "+" next to both HUD counters, GET COINS button in the shop). Gems shown as Diamonds.
- 8 new balls (subagent, icons + 3D textures uploaded): Camo, CandyCane, Ocean (Common), Bubblegum, Lava (Rare), Toxic, Cosmic (Epic), Royal (Legendary). BallSkinsBuilder rerun: 18 balls.
- Settings (subagent): Music volume + Sound effects sliders (SoundGroups Music / SFX, every Sound assigned), looping Music (rbxassetid://1837849285 - verify), Kill sound chips gated by Footballs.KillSoundPass (= 0 placeholder -> "Coming soon"; server also checks the pass). Settings accept numbers / strings now.
- Audit fixes (roblox-reviewer): kill-sound pass checked server-side, purchases saved before PurchaseGranted, round rewards wait for DataLoaded (live), leavers' survival clock stops, SetSetting rate-limit key only for real keys, slider rollback value.
- Studio test hooks: player attribute TestDefender = true -> you defend vs 2 runner bots; the bot Defender always picks the real player.
- Tested in Studio: Push catch + charges/reload UI, hurdle-timing ragdoll + leap (13 studs, 5 high), all dash directions as a runner (W front, A/D side, S+D back-right, S / still = nothing), defender A/D blocked, stats card, +15 coins on a loss, settings sliders. Hurdle anim 2 (139798262663351) still has no access permission for the game. ViewportFrames (map vote previews, spin wheel) did not render in the MCP screen captures at all (even a plain test part) - looks like a capture quirk, not a code change.

## 2026-10-08 - Egg VS Egg: music, all passes, gem icon, machine icons, battle camera, idle stands - SAVED (not published)
- C.Music = 1840684529 (owner pick; loads + loops). All 6 passes created (LuckyHatch 2021714319, FourPicks 2023550296, PickAny 2021936317, FastHatch 2022758305) - no "Soon" buttons left ([[Egg VS Egg Robux]]).
- Gem icon = icon pack Blue Diamond (uploaded rbxassetid://124454899813949, U.ICON.Gem / U.gem). Coin + diamond images float on BillboardGuis above the two egg machines (3D coin/gem parts removed).
- Battle camera: FOV fits your box + stands; every other board + its eggs hidden on your screen during your match (restored after).
- Stands: invisible StandFloor parts under every stand; players stand idle (Humanoid Running, not Freefall), WalkSpeed/Jump/AutoRotate 0 during the match.
- Selftest PASS 60. Saved.

## 2026-10-08 - Egg VS Egg: owner fix lists 1 + 2 (subagents) - SAVED (not published)
Fix list 1 (owner played v1): no in-fight control (CHEER removed), aim with cursor/finger (click/tap launches toward the pointer, server accepts any finite angle), platform high (floor y 90), fully glass floor with black + blue-neon rims, simple floating box arenas, egg gacha machines (Incubators.Coins / Incubators.Gems, glass boxes full of real voxel eggs), BvB-style two-panel gacha menu (rarity %, prize preview, View All, Open 1 / Open 10: Coins 600/5400, Gems 60/540) + slot-row draw (one row per roll, Skip), owner lighting never touched (builder lighting code deleted).
Fix list 2: only damage numbers in fights (no word pop-ups), no WIN/LOSE/DRAW words (a heart pops instead; lost hearts drawn faded), eggs 1.5x bigger (C.SizeScale; sim uses it too; rounds ~15 s), BvB loading screen (black, square box, two eggs bouncing, Loading... + white bar + %), full tutorial (Play -> ready -> pick -> point+click -> watch -> hatched -> 3 hearts -> steal -> egg machine -> Have fun!; C.TutSteps 8; tutorial bot egg at 60%), map = BvB top-down (black path with thin white chevrons, smooth spawn, rows of arenas on both sides, plaza with machines/store/leaderboards).
- Creator Hub: 24 dev products + VIP + 2x Coins created, ids in EggConfig ([[Egg VS Egg Robux]]); 4 passes left (browser signed out).
- Tests: server selftest PASS 60, EggSimTest PASS. Saved (Ctrl+S), not published.

## 2026-10-06 - Egg VS Egg: whole game v1 built + audited (subagents) - SAVED (not published)
Owner: "we're making [Ball VS Ball] but egg vs egg ... combine with Steal an Egg ... heavy monetization, good gameplay, simple lobby + HUD for a young audience ... clean map above water, glass walkway, blue rim light, black outlines ... make it unique" -> design approved ("yes go") -> "build the entire game, I'll tell you what to fix after".
- Design: 2026-10-06-egg-vs-egg-design. Contract every file follows: `.tools/EggVsEgg/CONTRACT.md`.
- 4 parallel subagents: map (EggWorldBuilder, 918 parts, 0 z-fights), config + sim (31 voxel creature eggs, 24 abilities, crack -> hatch, Golden Yolk, sudden spikes; EggSimTest PASS 26,155 checks; win rate Common 44% .. Secret 70%), server (EggServer: session-locked saves, pads + Play auto-join, practice bot, rounds/hearts, cheer, Extra Heart offer, STEAL, incubators, daily store, quests, daily, gifts, levels, passes/products/gifts, leaderboards, analytics, admin, test hook; selftest PASS 53), client (HUD, match screens, board renderer, shop, eggs index, rewards, tutorial, loading screen).
- Integration fixes by Claude: Studio with API access OFF now plays on a throwaway profile (`NoSave` attribute) instead of never loading; tutorial line hides the "Pick an egg - Round N" title (they overlapped); incubator "Hatch x1/x3" labels were clipped; x3 hatch = 2.7x price (10% off, owner bundle rule).
- Played in Studio: Play -> practice bot after the tutorial -> pick -> aim -> fight (~15 snaps/s, ~20 s rounds) -> round result -> next round; shop + incubator windows open from the stands.
- Robux items show "Soon" (all product/pass Ids = 0): Creator Hub was signed out in Claude's browser.
- roblox-reviewer audit (1 critical, 3 high, 7 medium, 9 low) all fixed by a subagent: Bundle granted nothing (contents nested), "PickAny" pass/product key clash (product -> PickAnyToken), End screen covered STEAL (End now sent after steal), alt-account forfeit farming (no rewards if no fight finished; steal pool = eggs the loser fielded, no exclusives), PolicyService fail-open + coin hatches count as paid random (all hatches blocked for restricted players), leaving keeps streak, bot wins counted on leaderboards, launch angle clamp +-70, cheer numbers unified (C.Match.CheerTaps/CheerMaxPerSec), gift double grant, receipt FIFO, sim loop allocations/busy wait, Play join checks, lost-lock kick, Bounce events, 2v2 aim slots. Server selftest PASS 59, EggSimTest PASS 26,155.
- Saved to Roblox (Ctrl+S). NOT published: privacy couldn't be checked (Creator Hub signed out).

## 2026-10-06 - Touchdown Valley: hurdle (Q) - SAVED (not published)
Owner sent hurdle animations 121318664431569 (hurdle 1) and 139798262663351 (hurdle 2); chose "jump over" on Q. StarterPlayerScripts.Hurdle: Q / ButtonY / HURDLE touch button -> forward leap (30 studs/s forward held by a LinearVelocity for 0.42 s, 46 up) in the move direction (or camera forward), 3 s cooldown, chip "Q · HURDLE" above the dash bar; not while anchored/down/in the air; random loaded animation. Playtest: 13.7 studs forward, 5.3 high. Hurdle 2 FAILS to load in this game (PreloadAsync Failure) - probably not uploaded to the group / not shared; only hurdle 1 plays until it's fixed (the script picks it up automatically).

## 2026-10-06 - Touchdown Valley: nature, bigger stands, crate bob, skybox match, invisible barrier, 9 audited bugs fixed - SAVED (not published)
Owner: use subagents; crates bob gently without blocking the preview; stands a bit bigger; more nature (rocks, bigger tree variations) to fill empty space; checker on all faces; new skybox -> make everything match; all systems work. Then: barrier shouldn't be visible; solo message "Watch them!" not "Everyone else waits".
- Subagents: NatureBuilder written by a general-purpose agent; roblox-reviewer audit (9 bugs); two agents fixed them in parallel (round/dash vs save/leaderboard/lobby UI).
- `.tools/NatureBuilder.luau` (run by Install): 8 trees (oak / pine / young / twin, seeded), rock cluster(s), 10 bush+flower clumps, keep-outs around every feature + walkways; carryChecker() copies Top "Checker" textures to all 6 faces on lobby, lobby props and maps (825 added).
- Stands (shop, like reward, wheel, both crates) ScaleTo 1.25 in PolishBuilder (idempotent; wheel pad radius scaled). Crates: chest bobs 0..0.44 studs locally (pads, title, preview never move). Z-fight fixes: crate bands 0.08 taller than the body, shop back 6.84 wide. Scan = 0.
- Skybox: old Sky removed (two were stacked); Atmosphere 0.3 / haze 1 / colour (198,226,248), water (18,82,118), Terrain Clouds off (sky has its own), colour correction sat 0.08. Spawn back to a normal 12x12 spawn on the grass.
- Fixes: round-crash cleanup() shared by normal end + pcall failure (roles, groups, highlights, frozen, ball, walls, Spectator, kickoff panels); <2 actors cancels; carrier-left error; anti-teleport (85 studs/s, put back, no win/pickup that tick) - tested: teleport to the end zone = pulled back, no win; walking in = TOUCHDOWN; caught carrier on the runner side is moved past the DefenderWall; kickoff panels block other menus; no dash while anchored/down; leaderboards UpdateAsync max (never lower); saves retry 1/2/4 s, in-flight counter for BindToClose, session stamp + reload on fast server hops; LobbyUI crates set up on stream-in with timeouts.
- KickoffBarrier Transparency 1 (still solid). Solo message "X is going SOLO! Watch them!".

## 2026-10-06 - Touchdown Valley: no background lines in menus - SAVED (not published)
Owner: remove the lines in the background of all menus. UIKit.trim no longer draws the faint yard lines (only the gold/white bottom stripe stays). Checked: 0 YardLine frames left in PlayerGui.

## 2026-10-06 - Touchdown Valley: American-football UI theme - SAVED (not published)
Owner (the "read this" brief): theme the UI as American football, follow Huss Valley. UIKit: stadium navy panels (18,30,58), gold (250,196,64), turf green for "yours/done"; every headline (TextSize >= 20) in Oswald, upper-case; UIKit.trim = faint yard lines + gold/white jersey stripe along each panel's bottom. Round bar = scoreboard with a gold edge. Map vote panel navy + Oswald title + trim; loading screen title in Oswald. UIKit.blocked: nothing can open while the map vote is up (the shop showed through under it).

## 2026-10-06 - Touchdown Valley: dash is FORWARD only - SAVED (not published)
Owner clarified ("its instructions"): the dash should only go forward, not left/right; walking backwards + Space must not dash. Dash.client.luau: needs a forward input (MoveDirection . camera forward >= 0.6, so W or W with a little A/D), dashes straight where the camera faces; A/D, S, diagonals backwards and standing still don't dash (cooldown kept). Side-dash animations no longer play (they don't fit a forward dash; still loaded in case). Hint "Hold W + dash" / touch "Run forward + dash". Playtest: D no dash, S no dash, W -> 19.8 studs forward.

## 2026-10-06 - Touchdown Valley: dash is a real sidestep - SAVED (not published)
Owner: dash looked like a forward dash; dashing while walking backwards worked. Dash.client.luau: only a pure left/right input dashes (|MoveDirection . camRight| >= 0.85 and no backward component), so W/S, diagonals (W+D, S+A...) and standing still never dash. During the dash AutoRotate is off and the body faces the camera's forward, so it slides sideways instead of turning toward the key. Playtest: S+D no dash, S no dash, D -> 18.7 studs right while facing forward.

## 2026-10-06 - Touchdown Valley: solo carry rule + regular spawn - SAVED (not published)
Owner: regular spawn point again; if the chosen player picks CARRY, nobody else may run - others only run with the carrier if someone chose CHICKEN.
- RoundService: CARRY with no chicken before it = SOLO run: the carrier is stepped through the kickoff barrier, everyone else stays behind it. If anyone chickened, the barrier drops and everyone runs. If the ball later goes to someone still behind the barrier (loose-ball timeout), the barrier drops for everyone. Playtest: 3 solo rounds (carrier past, the other held), 1 chicken round (barrier gone, "EVERYONE RUN!").
- PolishBuilder: midfield spawn pad removed; default SpawnLocation visible with its normal decal.

## 2026-10-06 - Touchdown Valley: model polish (goalposts, end zones, lobby decor, spawn pad, shop) - SAVED (not published)
Owner: "polish up models". New `.tools/PolishBuilder.luau` (re-runnable, also run by Install after LobbyBuilder):
- All 3 maps: yellow goalposts (padded base post, neck, crossbar, uprights, red ribbons) at both field ends; tinted end zones (Valley blue, Barn red, Tundra blue, 0.55 transparent over the checker); "TOUCHDOWN" painted only in the scoring end zone (Line2 side).
- Lobby: stone curb round the edge (alternating 1.2/1.4 heights, no flicker), 4 orange corner pylons, 7 bush clumps on the sides, midfield spawn pad (gold ring, dark disc, football + TOUCHDOWN VALLEY; default SpawnLocation hidden), shop stall back shelf with Frost/Inferno/Galaxy skins + dark FOOTBALLS sign over the awning.
- Notes: a SurfaceGui on a part with Transparency 1 doesn't draw -> 0.99; top-face SurfaceGui canvas is rotated vs world -> wrap content in a Frame rotated -90.

## 2026-10-06 - Touchdown Valley: defender wall, Huss Valley dash, bigger carry ball - SAVED (not published)
Owner: defenders can't cross the white line where players spawn; bigger football in the carry menu; dashes like Huss Valley, left/right only.
- RoundService: invisible "DefenderWall" at TouchdownLine1 (60 tall, field width + 8) in collision group DefenderWall, which collides only with group "Defenders"; setRole puts Defender characters in "Defenders", everyone else "Default". Wall removed at round end. Playtest: runner walked across (-108 -> -84), Defender stopped at -97.6 (line -100).
- Dash: only while holding left/right relative to the camera (|MoveDirection . camRight| >= 0.3); direction = straight left or right of the camera; W/S alone = no dash, cooldown kept. Hint "Hold A / D + dash" (touch: "Move left / right + dash"). Playtest: W+Space no dash; D+Space 20.7 studs to the camera's right.
- RoundUI: carry panel 560x380, football 110 -> 200 px, buttons moved down.

## 2026-10-06 - Touchdown Valley: polished skins, 3D skins in hand, kickoff barrier, levels, leaderboards, sounds - SAVED (not published)
Owner: polish football icons + make skins look good and match; polish the game; Roblox leaderboard with Wins + Level; nobody runs until someone chooses CARRY (barrier).
- Icons: shared volume shading (dark rim + soft highlight), slimmer laces, Clay Court redesigned (terracotta + white court lines). New ids in Footballs.List.
- 3D skins: ball texture read out of Studio (EditableImage -> local receiver) -> `img/make_ball_textures.py` repaints it per skin (leather keeps its shading, laces/stripes white or accent, patterns: stars, speckles, neon, frost, flames, nebula, gold shine, facets, confetti). `BallSkinsBuilder.luau` -> ReplicatedStorage.Assets.Balls.<Id> with effects (Fire on Inferno, lights on Lime/Frost/Galaxy/Diamond, sparkle/confetti/dust particles). The ball in the carrier's hand = their EquippedBall; crate balls cycle through what the crate drops; shop stall shows Lime + Gold.
- Kickoff barrier: gold ForceField wall just in front of the starting line; runners can move behind it, only the Main Defender is frozen; it drops (with a whistle) when someone chooses CARRY. Playtest: running at it stops at the wall.
- Levels: XP (play 10, catch 15, last one standing 20, win 50) -> Level (L needs 50*L*(L-1) XP). Player list leaderstats Wins + Level. Stats Catches / LastManStanding tracked.
- Saving: Coins, Gems, OwnedBalls, EquippedBall, Wins, XP, Catches, LastManStanding now saved in PlayerExtras_v1.profile (live servers only - Studio never loads/saves them because of the 5000 test coins). Shop/crates/equip wait for the data to load.
- ServerScriptService.LeaderboardService: fills the 4 lobby boards from OrderedDataStores (TV_XP_v1, TV_Wins_v1, TV_LMS_v1, TV_Catches_v1), top 50, every 2 min; rank colours gold/silver/bronze; "Play a round to get on the board!" when empty; Studio never writes.
- Sounds (Creator Store, ProSoundEffects): whistle 9118113825 at kickoff, hit 9113568548 on a catch, crowd cheer 7755719721 on a touchdown. Confetti burst on a touchdown, dust on a catch.
- Fixes: map vote result no longer covers the kickoff (2 s pause + the vote window closes when the state changes); ALIVE label hidden outside rounds; crate titles raised above the floating ball.

## 2026-10-06 - Touchdown Valley: core game loop (RoundService) - SAVED (not published)
Owner's design: Defender picks -> Chicken or Carry -> run -> carrier caught -> ball drops -> fight for the ball -> touchdown wins (surviving alone never wins).
- ServerScriptService.RoundService: intermission 15 s (min 2 players) -> map vote 12 s (2 maps) -> KICKOFF: everyone frozen (anchored) at the starting line behind TouchdownLine1, random Main Defender at midfield -> Defender picks a runner (10 s, random on timeout) -> CHICKEN (ball to a random runner not yet asked; if everyone chickens, the last one must carry) or CARRY (8 s, no answer = carry) -> release, 3 min round.
- Catch: a Defender within 4.5 studs of the carrier (server-side distance, no touch exploits). Carrier lies down see-through, ball drops to the ground with a FOOTBALL marker; CAUGHT_JOINS_DEFENSE = true -> after 3 s they get up as a Defender (false = stay down all round). Loose ball: any living runner within 4.5 studs grabs it; Defenders can never pick it up; nobody in 5 s -> sent to a random runner. Carrier leaving/resetting drops the ball where they were.
- Win: carrier crosses TouchdownLine2 -> TOUCHDOWN banner, Wins +1, +100 coins. No runners left / time up -> defense wins. Then 6 s and everyone back to the lobby. Late joiners = Spectator. Crash-safe (pcall around a round).
- Gold outline on the carrier, red on Defenders (Highlight). Football = ReplicatedStorage.Assets.Football welded to the right hand.
- StarterPlayerScripts.RoundUI: "PICK WHO GETS THE BALL" (avatar cards) for the Defender, "CHICKEN OR CARRY?" for the chosen player, countdowns. Remote ReplicatedStorage.Remotes.Round (server validates sender + options).
- GameHUD: roles Defender / Runner / Carrier / Down / Spectator, state KICKOFF, ALIVE count replaces crossings, TOUCHDOWN! banner for everyone.
- Studio alone: a Defender Bot + Runner Bot join (STUDIO_BOT) so the loop runs solo. Playtests: kickoff + pick, carry (ball in hand, freeze released), catch -> defender, defense win -> lobby, touchdown (+1 win, +100 coins), bot caught -> ball drop -> 5 s -> sent to me, I grabbed a loose ball, chicken -> passed to the bot. Console clean.

## 2026-10-06 - Touchdown Valley: side-dash animations - SAVED (not published)
Owner sent group-uploaded animations: right dash 93545065212526, left dash 72122075147571 (game is group-owned, group 841991550, so they load: 0.58 s each). Dash.client.luau loads both on each character (Action2, not looped) and plays the side you're moving to relative to the camera (A = left, D = right, straight forward = right). Playtest: A+Space -> LEFT, D+Space -> RIGHT. Also reinstalled every script from the vault after Studio was reopened.

## 2026-10-05 - Touchdown Valley: button icon/text overlap fixed - SAVED (not published)
Owner screenshot: "INVITE REWARD" text ran under its icon on the shop card. UIKit.buttonIcon: icon in its own 42 px column at the left, text TextScaled with UITextSizeConstraint (max = the button's normal size), so long labels shrink to fit beside the icon and never overlap. Checked the shop cards (price, crate only, invite reward, equipped) and the invite popup buttons.

## 2026-10-05 - Touchdown Valley: crate preview boards - SAVED (not published)
Owner: "there should be a crate preview when you walk closer to the crates". LobbyUI builds a BillboardGui "Preview" per crate (client-side): crate name + every football it can drop (own art, rarity-coloured tile) + drop chance (rarity odds split evenly per rarity, same maths as LobbyService), most common first. Appears within 18 studs (fades in, replaces the floating title), hides again when you walk away. 3.6 studs above the title anchor so the bobbing crate ball never crosses it (AlwaysOnTop stops CanvasGroup rendering - don't use it). Rookie 9 balls 5+4, All-Star 6 balls 3x2.

## 2026-10-05 - Touchdown Valley: icons a bit bigger - SAVED (not published)
Owner: "make icons a tad bit bigger". Side menu buttons 76 -> 84 (icon 50 -> 60), coin/gem HUD icon 46 -> 54 (number 32 -> 34), icons on buttons 30 -> 36, dash bolt 26 -> 30.

## 2026-10-05 - Touchdown Valley: dash only while moving, in the camera's direction - SAVED (not published)
Owner: no dashing while standing still; hint is "Turn + dash" (turn the camera, then dash). Dash.client.luau: returns early (no cooldown used) if MoveDirection < 0.1; direction = camera LookVector flattened. Playtest: standing still -> 0 studs, still DASH READY; walking sideways (D) with the camera facing +X -> 15.7 studs along +X, RECHARGING.

## 2026-10-05 - Touchdown Valley: smaller water, 2-map vote, lag + bug pass - SAVED (not published)
Owner: remove some water, optimize (no lag / no bugs), map vote with only 2 options.
- Water: Terrain cleared and refilled as one 1024 x 1024 block centred at (0, -60) (was 3 x 3 x 2048), 1 SurfaceChecker sheet (was 9). Atmosphere Density 0.36 / Offset 0.15 / Haze 1.4 so the edge fades at player height (still visible from very high up).
- Vote: MapService.RunVote offers 2 random maps, never the one just played; MapVoteUI panel 720 x 520; vote closes any other open window first (spin popup stayed open under it before).
- Review (roblox-reviewer) fixes: PlayerExtras_v1 load retries 4x and never treats a failed load as a new player; spin cooldown / like claimed / invite claimed now saved there (rejoining no longer gives a free spin or a second like reward); spin/like/invite/settings/codes refused until loaded; saves via UpdateAsync merging codes, a code save happens immediately; BindToClose waits for saves (25 s cap); rate limit per action (and per setting key). PlayerTags: attribute connections once per player (leaked per respawn). LobbyProps ModelStreamingMode Persistent (no hanging WaitForChild / stale lobby on phones). Low graphics also hides decor that streams in later; a setting that fails to save flips back. Timers/spin text only rewritten when the second changes. Vote previews drop small props.
- Lag: map background columns CastShadow off (320 parts). Workspace = 294 BaseParts with one map.
- Playtest: 22/22 checks PASS (map swaps, vote, extras loaded, water/ocean, buy/equip guards, far crate/spin, early like, two quick toggles save, code once, spam limit, pad spin once). Console clean.

## 2026-10-05 - Touchdown Valley: wheel icons, game HUD (menu, round bar, settings, codes, spectate), full system check - SAVED (not published)
Owner: wheel needs reward icons; make sure all systems work; start the on-screen UI, settings, spectating; suggestions; look at Huss Valley (tag across a field, 1 chaser vs runners, 3 clean crossings to win, downed + revive, sideways dash, 30 players, Codes under a + menu).
- Wheel slices: pack icon (coin / gem / Neon Lime ball) + amount, same on the popup copy.
- StarterPlayerScripts.GameHUD: side menu SHOP/INVITE/CODES/SETTINGS/SPECTATE (pack icons Settings 1 / Codes / Magnifying Glass, 2nd Outline); round bar (state, timer, 3 football crossing dots, role chip) + big role banner, driven by workspace attributes RoundState / RoundEndsAt / Crossings / CrossingsNeeded / RoundMessage and player attribute Role (contract at the top of the script); Settings (speed lines, player tags, shadows, low graphics, moving leaderboards); Codes; Spectate (< > / EXIT, prefers players in the round, hides the dash bar).
- LobbyService: SetSetting + RedeemCode actions, DataStore PlayerExtras_v1 {settings, codes}, autosave 60 s + on leave + BindToClose. Footballs.Codes KICKOFF (250 coins), TOUCHDOWN (10 gems). UIKit: one panel open at a time across scripts (UIKit.current), UIKit.request for the menu.
- Checks (playtest): map swap x3 = 1 map each, map contracts x3, RunVote, all balls have icons, player attrs + tag; buy/equip/buy-again/crate-only/unowned-equip/far crate/far spin/early like/unknown action/bad setting/rate limit = 11/11 PASS; code redeem/again/bad; tags toggle saved server-side. Not tested: real 2-player spectate (needs Studio Test > 2 players).

## 2026-10-05 - Touchdown Valley: unique balls, wheel pad + popup, crash recovery - SAVED (Ctrl+S via SaveStudio.ps1, not published)
Owner: wheel smaller with a glowing pad in front that opens the popup (no interact button); every ball must look unique (icicles on the cold ball etc.); then Studio crashed - "make sure everything is there and keep polishing".
- Ball art: `img/make_balls.py` draws one full-colour icon per ball in the pack's outline style - Classic (stripes), Midnight (moon + stars), Clay Court (cracks), Neon Lime (glowing zigzags), Frostbite (snow cap + icicles), Inferno (flame body + flame trail), Galaxy (nebula), Gold Rush (shine + sparkles), Diamond (facets), Party (confetti + party hat). IDs in Footballs.List[].icon.
- Wheel: radius 9 -> 6, SpinPad (neon, breathing, PointLight) 11 studs in front; standing on it opens the SPIN THE WHEEL popup (live ViewportFrame copy of the wheel + 2D labels that turn with it, countdown, SPIN button). SpinWheel streams atomically; the copy is taken when the popup opens.
- Reveal card: rarity-coloured glow + turning rays (rbxassetid://118852315754255), ball pops in. Shop ball pictures 92 -> 124 px. Toast moved to the top edge.
- Crash: the place had rolled back to an older Dash/LobbyUI/LoadingScreen/SpeedLines; everything reinstalled from the vault with the new `.tools/TouchdownValley/Install.luau` (all 12 scripts + LobbyBuilder). From now on I save with `.tools/SaveStudio.ps1 "Touchdown Valley"` after each verified step.
- Tested: shop (all 10 arts), All-Star crate x2 (Neon Lime, Frostbite reveals), wheel pad popup spin (landed 100 coins / 250 coins, matched), console clean.

## 2026-10-05 - Touchdown Valley: Party Ball gets its own art - NOT SAVED/PUBLISHED (edit only)
Owner: the invite popup ball "doesn't look like a party ball" (it was the plain ball tinted pink). New full-colour icon `img/make_party_ball.py` -> rbxassetid://71715823456359: pink football, confetti dots, striped party hat with pom-pom, same outline style. Footballs entries can now carry `icon` (full art instead of tint); UIKit.football accepts the ball entry. Shows in the invite popup, shop and reveal card.

## 2026-10-05 - Touchdown Valley: lobby features + house UI + owner's icon pack - NOT SAVED/PUBLISHED (edit only)
Owner: simple minimal UI for all devices, loading-bar football that wiggles, dash cooldown bar, invite popup on join, spin wheel / shop / like-reward podium / football crates in the lobby, bigger lobby; then "use these icons (Free Icon Pack v3.1) for everything", "use 2nd Outline 256px", polish models, NFL Universe ball as the football reference.
- Lobby 128x96 at z 10 (`.tools/LobbyBuilder.luau`, split out of TouchdownValleyBuilder): leaderboards at the back (z 50), SpinWheel left, Shop + LikeReward right, Rookie/AllStar crates front. 16 map columns inside the new margin were removed from the templates.
- ReplicatedStorage.Shared.Footballs (10 balls, rarities, 2 crates, 6-slot wheel, timers) + Shared.UIKit (panel/buttons/icons/toast/fit-to-screen). ReplicatedStorage.Remotes.Lobby (RemoteFunction) -> ServerScriptService.LobbyService (server decides spins/crates/buys/like/invite; proximity checks; 0.35 s rate limit; referrals in DataStore InviteReferrals_v1). State = Player attributes Coins, Gems, OwnedBalls, EquippedBall, SpinReadyAt, LikeReadyAt, LikeClaimed, InviteClaimed (Studio gives 5000 coins / 100 gems to test).
- StarterPlayerScripts.LobbyUI (HUD coins/gems, shop, crate reveal, wheel spin animation to the server's slot, invite popup once per session) and .Dash (Space / ButtonX / touch button, 70 studs/s for 0.18 s, 2.5 s cooldown, bar bottom-centre; Space no longer jumps - ALLOW_JUMP flag). LoadingScreen: football rides the gold bar with a small wobble.
- Icons: 14 from the owner's pack (2nd Outline 256px; gem = Blue Diamond 1st Outline, no 2nd exists) + a football icon drawn in the same style (`img/make_football.py`, tinted per ball). IDs in UIKit.Icons.
- 3D football: generated mesh (NFL style, laces + stripes) saved as ReplicatedStorage.Assets.Football; used on crates + shop. Crates rebuilt as treasure chests (rounded lid, gold bands, keyhole).
- Tested in playtests: invite popup, wheel landed on the server's slot (5 gems), Rookie crate (-750, Galaxy Epic reveal), shop states, dash + cooldown bar. Console clean.

## 2026-10-05 - Touchdown Valley: speed lines toned down - NOT SAVED/PUBLISHED (edit only)
Owner: "a little less subtle so its not annoying" (read as: tone it down). SpeedLines now 48 lines, 20 re-rolls/s, opacity 0.75, 2.5-7 px, 38-73% visible, lines start 48-84% of the way out (edges only, centre stays clear). A 0.6-opacity / 2-5.5 px pass was almost invisible.

## 2026-10-05 - Touchdown Valley: speed lines when running fast - NOT SAVED/PUBLISHED (edit only)
Owner (Discord ref: anime radial speed lines, "for when u run fast").
- StarterPlayerScripts.SpeedLines: 64 white lines on rotated arms around the screen centre, fading toward the middle (UIGradient), re-rolled 30x/s for the flicker. Intensity from the character's real horizontal speed: starts at 19, full at 25 (walk 16, sprint 24 in BasicMovement), so dash/boosts also trigger it. GUI disabled below 2% intensity (no cost while walking).
- Tuning: first pass (1.5-4.5 px, 0.55 opacity) was invisible on the bright sky -> 3-9 px (scaled for big screens), 0.9 opacity, lines start 38-80% of the way out. Tested in a playtest at 25.5 studs/s.

## 2026-10-05 - Touchdown Valley: 3 maps + map swapping, vote popup, loading screen, player tags, boards face the player - NOT SAVED/PUBLISHED (edit only)
Owner: 3 maps on release, no lag, lobby not centred, simple device-sized loading screen that waits for assets, leaderboards follow the player, player tag, maps swap instead of all sitting in the world, CHOOSE A MAP popup like the reference.
- Maps are templates in ReplicatedStorage.Maps: TheValley (green), TheBarn (dirt field, stone rim with hay + pumpkins, big red barn on a yard past the +X end), TheTundra (snow field, blue lines, ice pillars, snowy pines). Each ~330-350 parts; contract Field / TouchdownLine1 / TouchdownLine2 / Borders / Decor, attributes DisplayName + Order.
- Field moved to x 0 (centred on the lobby). Columns/decor have CanCollide/CanQuery/CanTouch off; small props also CastShadow off.
- ServerScriptService.MapService (module): Load(name) swaps Workspace.Map (old one destroyed), RunVote(seconds) -> winner, Current(). MapBoot loads TheValley at server start. Remote ReplicatedStorage.MapVote (votes validated against the options, broadcasts batched to 4/s).
- StarterPlayerScripts.MapVoteUI: dark teal panel, CHOOSE A MAP, gold countdown, X button, one card per map with a 3D ViewportFrame preview (camera FOV 34, 640 studs out), "Tap to vote · n" / "✓ Your vote · n", footer "Vote counted · tap another map to change", winner in gold, closes 2.5 s after. Scales to the screen.
- ReplicatedFirst.LoadingScreen: black card WELCOME TO / TOUCHDOWN VALLEY / Ready for kickoff? / gold bar; waits for game loaded, character, RequestStreamAroundAsync + Lobby/LobbyProps/Map, PreloadAsync; 25 s cap; scaled by min(85% width, 45% height).
- ServerScriptService.PlayerTags: billboard name + "Lv. X · Y wins" (+ orange AFK) from Player attributes Level / Wins / AFK; default Roblox name hidden.
- StarterPlayerScripts.LeaderboardMotion (replaces LeaderboardSway): boards turn up to 40 degrees toward the player + the bounce.
- Playtest: tag shows, vote popup works (vote -> TheBarn won and loaded), 1 map in the world, 316 BaseParts in the workspace. Script sources: .tools/TouchdownValley/*.luau, installer .tools/TouchdownValleyInstall.luau.

## 2026-10-05 - Touchdown Valley: real water, borders, leaderboard polish - NOT SAVED/PUBLISHED (edit only)
Owner: "make the water actually look like water", fainter lines, polish + subtle side-to-side bounce on leaderboards, borders so players can't jump off or onto the map.
- Water: Terrain water y -28..-24 (colour 10,52,66, transparency 0.8, reflectance 0.25, waves 0.12/8). Terrain water hides parts under it, so the checker is a black 16-stud Texture (0.4) on invisible sheets 0.3 above the surface (Ocean.SurfaceChecker). The old water parts are gone.
- Touchdown lines: SmoothPlastic, Transparency 0.55.
- Borders: invisible 80-tall walls hugging the field and the lobby (TheValley.Borders, LobbyProps.Borders). Playtest: walking off the lobby edge stops at z -35.5.
- Leaderboards: each is a Model (Panel + 0.8 trim frame, pivot bottom centre, Atomic streaming), spaced 15.6 apart on a 66-wide stand, neutral grey. Gui has Title/Subtitle/Divider/List + hidden List.Template row (Rank, Avatar, PlayerName, Value).
- StarterPlayerScripts.LeaderboardSway (client): sine sway of 0.18 studs + 1.1 degree tilt + 0.1 bounce, staggered per board, paused beyond 150 studs. Checked in a playtest.
- Hill rock widths are 4k-2, so the grass caps line up with the checker. Two lobby trees moved in so their canopies stay over the lobby. Z-fight scan: 0.

## 2026-10-05 - Touchdown Valley: "The Valley" map + lobby dressing - NOT SAVED/PUBLISHED (edit only)
Owner brief: rebuild the vote-screen map "The Valley" (football field between two white touchdown lines, lobby island beside it, dark checkered water, grass-capped stone hills), studs + 4x4 checker, lobby trees + leaderboards, match lighting.
- Builder: `.tools/TouchdownValleyBuilder.luau` (rebuilds Workspace.TheValley / LobbyProps / Ocean; reshapes the Lobby part to 72x3x72).
- Field 240x112 at (20, -116), top y -0.59, TouchdownLine1/2 20 studs in from each end. Water top y -24, 3x3 x 2048 parts, CanCollide off. 48 hill groups (seed 42).
- Leaderboards: LobbyProps.Leaderboards.{HighestLevel, MostWins, LastManStanding, MostCatches} (attribute Stat), fill Gui.List from scripts.
- Lighting: Ambient 95, OutdoorAmbient 140, Atmosphere 0.22, ColorCorrection "ValleyColor", Terrain Clouds.

## 2026-10-06 - Roll a Lumberjack: loading screen rebuilt like Build a Nest's - PUBLISHED by Claude
Owner brief "NEW LOADING SCREEN, BUILT LIKE BUILD A NEST'S" ("use this instead").
- LumberLoading.luau rewritten on NestLoading's structure: game-icon wallpaper (one tiled ImageLabel, 170 px, drifting 16 px/s, 0.6 under a 0.5 shade), big icon 330 px UICorner 0.12 popping in, 5 axe emojis that bob in a wave and light up (transparency 0.65 -> 0, pop 1.25 -> 1 + click) as the game really loads (game / save / camp streamed in / pictures + outfits / sounds + character + touch + HUD), "Tap/Click anywhere to skip" (skips only after axe 3), 25 s cap, diagonal black wipe from NestLoading. Logo words, hero viewport, bar, %, step line, tips, blur deleted.
- Every step is in a pcall: an error still wipes away and sets LoadingDone (tested with workspace TestLoadError in Studio).
- Tested: hd_1080 (2 lit, 5 lit held with HoldLoading, release -> game), iphone_14 + forced error. Emoji renders on PC + iPhone emulation. Selftest 97/97.

## 2026-10-06 - Roll a Lumberjack: owner's game icon on the loading screen - SAVED + PUBLISHED
- Downloads/iconlumber.png (chef lumberjack chopping) uploaded (rbxassetid://73553858285706, owner account) -> square framed icon left of the ROLL A LUMBERJACK logo, hero on the right.

## 2026-10-06 - Roll a Lumberjack place v20: quieter Rebirth % - PUBLISHED (confirmed v20, still Private)
- Owner: the % bubble was "too intruding" -> small gold % text inside the tile's top-left (H.pct); "!" unchanged.
- Managed pricing: owner said "agree"; I accepted the one-time agreement, but Save Changes on the product page sends no request (no error shown) - not on yet.

## 2026-10-06 - Roll a Lumberjack place v19: badges + stance - PUBLISHED by Claude (confirmed v19, still Private)
- Number badges: fixed-size white bubble, number dead centre, firm outline (widens only for "57%").
- REBIRTH tile: always the % to the next rebirth (bubble top-left) + the icon-pack "!" when you can rebirth OR buy in the Rebirth Shop. H.alert / H.badge split (Daily + Quests use H.alert).
- "Lean" stance (Farmer Joe) no longer tilts the body / turns the head - it read as standing sideways.

## 2026-10-05 (evening) - +1 Anime Awakening: one-tap rebirth for phones - PUBLISHED as v538 (5:28 PM, owner asked to publish)
- Tutorial step 8 box now says "Tap here to Rebirth for 2x Power!" and tapping the box rebirths you.
- The Next Goal bar "Rebirth now for Nx Power!" rebirths you when tapped (other goals still open their menu). The server still checks you are ready.
- On short screens (phones) the Rebirth window no longer shrinks to 74% (its Rebirth button was ~37 px).
- Why: phone players finish the tutorial as well as computer players, but rebirth 3.5x less (see Analytics Log 2026-10-05 evening).

## 2026-10-06 ~00:25 UTC - Catch a Crab v77 + game page: 4 thumbnails, NEW line, favorite prompt - PUBLISHED by Claude
- Owner: "check the game page (icon, thumbnails, description, any join problem) and why likes are low; fix what you can, publish, and log it" (data to Oct 5 3 PM: 85 onboarding, Seaweed 60% of new players after v70 (was 39%), likes 3 up / 6 down, ads 491 clicks CTR 1.9% but ~45 new visits).
- Biggest leak found (not fixable in code): the game is "Maturity: Minimal - Ages 16+" (audience reach "Ages 16+ and trusted friends", highly engaged players 0/250). Ad clickers under 16 open the page but can't play. See [[Analytics Log]] 2026-10-06 for the owner's options.
- Game page THUMBNAILS: the Experience Detail Page had only 1 (the Oct 4 three were a Home-page personalization test). Added thumb2 Common vs Secret, thumb3 $30 vs $30,000,000 and NEW thumb4 "REBIRTH CRABS!" (`img/make_thumb4.py`), ordered hero first (develop API thumbnails/order). Now 4 images.
- DESCRIPTION: second line "NEW: Rebirth Shop + 4 Rebirth Crabs, and new beaches open faster!" (public page shows it; the place-level description field reads back as #### - not the one on the page). Code RELEASE still works ($250). "customers (your friends' avatars!)" is true.
- v77: one FAVORITE prompt (AvatarEditorService:PromptSetFavorite) 4 s after opening Shipwreck, once a session, no reward (Community Rules). Selftest 97/97.

## 2026-10-05 ~5:20 PM PT - Build A Nest v174: get every new player to 3 rings - PUBLISHED by Claude (version confirmed on Creator Hub)
- Owner (from the daily analytics routine): "40% of new players quit between the first ring and 3 rings. Find why, fix it."
- Data (to Oct 5 3 PM): v173 worked (bird on ring 174 of 177 = 98%), but only 104 of 174 new players reached Placed 3 Rings.
- Why: (1) after ring 2 the guide jumped to the Index / Daily / Rebirth, and nothing pointed at ring 3; (2) start cash $300 - $50 Twig = $250, so a Straw roll ($300, 31% of rolls) couldn't be bought; (3) that gap opened the "Get the Rest" Robux card in the player's first minute.
- Fixes: guide step 1 now says "Roll more rings! (n/3)" and only moves on at 3 placed rings (NestClient tutorial; the advance on "Bought" is removed). C.StartPending 300 -> 500 (Twig + Straw affordable). No "Get the Rest" before 3 rings: a toast "Collect your cash, or pull the lever again!" instead (NestServer BuyOffer).
- Selftest 143/143 (new: "no Robux offer before 3 rings", "start cash buys a Twig AND a Straw"). A live new-player run reached 3 rings in 3 rolls; the guide showed "Roll more rings! (2/3)" and then moved to the Index.

## 2026-10-06 ~00:02 UTC - Roll a Lumberjack place v18: UI look + feel pass - PUBLISHED by Claude (confirmed v18, still Private, Max Players 6)
Owner brief "UI LOOK + FEEL PASS" + "go ahead with everything" (audit shown first; skin B = my recommendation, owner said go ahead).
- Skin B for every window through U.window only: forest header tones (Shop/Rebirth/Admin maple, Gift/Offline/Gifts/News pine, Index/Quests/Settings oak, Daily birch), carved-wood LuckiestGuy cream title with bark outline, a thin wood-plank strip under the header, warm dark-brown glass body (45,36,30).
- Big announcements = carved-wood LuckiestGuy (rarity colour kept), no yellow FredokaOne.
- Prices on screen come from GetProductInfoAsync (U.price, cached, config price until Roblox answers; one shop redraw per batch) - shop, gift list (gift products' own price), side cards, Get the Rest, Claim X3.
- HUD on touch = the PC layout: cash bottom-left, 2-column tiles top-left; the thumbstick area starts 55% down and to the RIGHT of the cash, idle stick resting low beside the cash (Roblox draws it at frame left+166 / bottom-156). Side buys start under the settings gear on touch. Rebirth bounce 1.06 (was 1.12, overlapped neighbours).
- Quests: timer + ready-to-claim first, each quest its own picture (tree / dice / lumberjack / cash), button text fits. Settings: square slider, shorter window. What's New: icons + "UPDATE 1". Shop ribbons square. Mutation line: "An AUTUMN...", never over a window, max one per 6 s. Tutorial arrow 44 px.
- Loading screen: dim wall of icon tiles (0.75) under a 65% black shade, logo + your lumberjack bright, tiles scale with the screen.
- Kit colours U.BUY / U.GREY / U.DARK / U.CREAM / U.BARK / U.FOREST; the remaining Color3s in UI files are per-card tints (rarity, weather, card colours).
- Selftest 97/97, gameplay untouched.
- NOT DONE: managed pricing - Creator Hub shows a one-time "Managed Pricing" agreement (Terms of Use) before the first switch saves; waiting for the owner's OK / click.

## 2026-10-05 ~23:44 UTC - Catch a Crab v75: "Have fun!" on every join fixed - PUBLISHED by Claude
- Owner: "whenever i join the game it says have fun with confetti". The tutorial flag was read when the client started, before the save loaded (Tut nil = 0), so every returning player looked new and got "Have fun!" + confetti once Tut=9 arrived. Now only a LOADED step under 9 marks the tutorial. Tested: returning player (Tut 9) = nothing; new player finishing = "Have fun!".
- SaveStudio.ps1: restores a MINIMIZED Studio window before sending the publish keys (Windows reported it as foreground but ignored the keys: 3 publishes did nothing until it was restored).

## 2026-10-05 ~23:17 UTC - Catch a Crab v74+: reviewer fixes + error-report fix - PUBLISHED by Claude
- Owner: "continue". Read-only reviewer agent over v66-v72 (no exploits found). Fixed:
  - Index total had gone 38 -> 46 (rebirth crabs + shinies), which would drop 100% players to 82% and take the Rainbow Crab buddy / milestone bonuses away. Rebirth crabs are now BONUS entries like the Golden Crab: total back to 38.
  - "Here, have this!" layer: a safety restore (if the Roblox menu is closed but MenuClosed was missed, the HUD comes back), no double shake loop on fast reopen, the gift popup never opens behind the skill tree.
  - Bottom-right row timers use server time (a wrong device clock cut the weather short).
  - Head Start cash is logged as an economy source.
  - Funnel step names: , " ' stripped in the shared funnel() (live error report: "stepName is invalid", from King's Rock before v70).
- Live error report (first data): 14x MeshContentProvider "could not fetch" (the game has no meshes of its own: avatar items of players / customers, not fixable), 5x stepName (fixed), 5x PBR texture load, 2x DataStore queue warning.
- Not changed (reviewer, low): Fast Trap counts backwards over a running trap (small one-time bonus); rebirths on old servers don't give tokens until they restart.
- Visits 92 (was 47).

## 2026-10-05 - Roll a Lumberjack: side buys like Catch a Crab's + loading caption gone - SAVED + PUBLISH SENT
- Side buys = Catch a Crab's side card (owner ref): orange card, icon on spinning sun rays with copies falling, white name, green "ONLY" + Robux + gold price; up to 3 stacked; a running boost hides its card.
- Loading screen: no "Your best lumberjack:" / "Can you roll him?" caption, just the lumberjack + his name.

## 2026-10-05 ~14:35 UTC - Catch a Crab v72: managed pricing ON (25/25) + bottom-right status row - PUBLISHED by Claude
- Owner: "make all products managed pricing and publish" -> "yeah agree" -> gifting question: "All products anyway". Agreed to Roblox's one-time Managed Pricing acknowledgement; Monetization > Managed pricing > Manage items > select all > Enable: 25/25 items (18 dev products incl. the 7 Gift: products, 7 passes). "Protect your revenue": chose "My experience implements the appropriate checks" (same as Build A Nest). Known risk: gifts bought in cheaper regions (revenue only). Not done: Price Levels API check on gifts.
- In-game price tags already read each player's real price (GetProductInfoAsync), so they match managed prices.
- Owner: "everything like boost and weather events (also friend inviting) should be in the bottom right corner, reference in obsidian vault" (ref [[BN ref - boosts bottom right]]). Bottom-right row now: active boosts, admin events (2x/3x luck, 2x cash), the weather (Low Tide / Storm / Full Moon / Rainbow icon, timer above, x2/x3/x5 under; tap = what it does), and FRIENDS always (+0%..+30%, tap = invite). Removed from the line under NEXT GOAL (only the bonus job stays there). Row sorted by LayoutOrder, FRIENDS rightmost.

## 2026-10-05 - Roll a Lumberjack: Quests tile uses the red icon-pack "!" (owner) - SAVED + PUBLISH SENT

## 2026-10-05 - Roll a Lumberjack: shop rebuilt like Catch a Crab's "Exclusive Shop" - SAVED + PUBLISH SENT by Claude (version not confirmed: browser logged out)
Owner (4 Catch a Crab shop screenshots): "shop should be structered like this with falling icons of that thing in the background with sun rays that spin. In obsidian."
- Ported Catch a Crab's ClientShop layout: "Exclusive Shop" header with blue Gift A Player, tab bar FEATURED / BOOSTS / CASH / PASSES (jumps to the section), wide FEATURED cards (Starter Pack with real end time, Rebirth Pack, Daily Deal with "New deal in" timer), 2-column grid cards: big icon on spinning sun rays, shine sweep, 4 faint copies of the icon falling + turning behind, tilted chip (x2 / +25% / AUTO / x5 / ALL / weather mult), green "ONLY (R) N" buttons, OWNED, ribbons (FOR EVERYONE, WHOLE SERVER, BEST VALUE = worked out as most cash per Robux = Vault of Cash).
- Golden Axe pass hidden from the shop + gift list while the Lumberjack Games are off (it only helps there).

## 2026-10-05 ~7:30 AM PT - Build A Nest: Managed Pricing ON for all 29 items (owner request) + publish
- Owner: "make all products managed pricing and publish". The 6 passes already had it; now the 23 developer products too (Creator Hub > Monetization > Managed pricing: 29/29 items, 100%).
- Roblox's "Protect your revenue" step: the owner chose "My experience implements the appropriate checks" (Build A Nest has gifting; risk = a player in a cheaper region gifts passes for less - revenue only). Not done: Price Levels API check on gifts - add it if gift abuse shows up.
- Game code already fits: the client reads each player's real price with GetProductInfoAsync, and the server never checks the Robux amount paid, so regional prices can't break grants.
- Prompts that say "managed pricing OFF" (Roll a Lumberjack Shop Prompt) are outdated for Build A Nest; the owner now wants it ON.

## 2026-10-05 - Roll a Lumberjack step 9: ADMIN PANEL + security audit - SAVED + PUBLISH SENT by Claude (version number not confirmed: the in-app browser lost its Roblox login; public API still shows the game hidden = Private)
Owner: "continue" (plan step 9).
- ADMIN panel (copy of Catch a Crab's), owner + B13 only (both locks), button next to Cabin: MESSAGE to every server (TextService filter, avatar card), 2x Luck / 3x Luck "ADMIN ABUSE" / 2x Cash for 1-120 min, Cash Rain (N min of each player's own cash/s), any weather now, FREE ITEM FOR EVERYONE (15-min boosts or a lumberjack Viking..Thunder Viking), STOP ALL. MessagingService + MemoryStore "LumberAdmin" ("LumberAdmin_Studio" in Studio). "ADMIN: 3x LUCK 0:46" line under the weather banner for everyone.
- Reviewer-agent audit: fixed - no ban points when Roblox's pass check says "no" right after a real buy (retries 3x), no ban points for 60+ actions/s (lag can bunch real taps), a pass gifted to someone offline who already owns it now refunds a Bag of Cash, leaving during load no longer keeps a plot forever, "Opened" analytics only take the 7 real window names, shutdown no longer saves twice.
- BUG FIX (also in v13): the chop animation errored every frame (CHOP_IN used before it was set) so lumberjacks didn't swing. Fixed + checked (rigs move, console clean).
- Selftest 97/97 (new: non-admins can't use ANY admin command incl. a one-lock fake; admin events 3x/2x/rain/weather/junk/STOP).

## 2026-10-05 - +1 Anime Awakening: managed pricing on every item (owner)
- VIP pass and Lucky Spin x1 / x5 / x15 now use Roblox managed pricing too: 70 of 70 products and passes. Roblox sets regional prices; it starts working right away (no game update needed).

## 2026-10-05 ~7:10 AM PT - Build A Nest v173: the starter bird hops on the first ring by itself - PUBLISHED by Claude (version confirmed on Creator Hub)
- Owner: "Look at analytics and everything, then improve". See [[Analytics Log]] 2026-10-05.
- Data (to Oct 5, 5 AM): v168 auto-place works (42 of the 42 rings bought since then were placed). The drop then moved one step later: 42 placed a ring, only 25 put the free Pigeon on it (40% quit at "open Build, tap bird, tap ring").
- Fix (NestServer handlers.BuyOffer): when the first ring places itself, the starter bird in the bag is auto-placed on it too. The tutorial ends right away (Tut 2), part 2 starts with "Collect your cash again!", and the toast says "...is on your nest with your bird!".
- Selftest 141/141 (new: "first ring: the starter bird hops on it and the tutorial ends"; the pickup test setup now clears Perch). A live run of a reset player: 1 roll, then Buy gives ring + Pigeon on the nest and Funnel step 6.

## 2026-10-05 - +1 Anime Awakening: Next Goal bar stays until Rebirth 4 - PUBLISHED as v537 (owner OK)
- The "Next Goal" bar used to vanish after the first rebirth, right when the tutorial ends. 44% of players then left before Rebirth 2 (which takes about 30 seconds). It now keeps guiding (rebirth ready > new fighter > next stage) until Rebirth 4, where under 10% of players leave.

## 2026-10-05 ~14:10 UTC - Catch a Crab v70: early-game wall removed (from live analytics) - PUBLISHED by Claude
- Owner: "Look at analytics and everything, then improve". See [[Analytics Log]] 2026-10-05.
- Zone prices: Seaweed $7.5K -> $3K, Shipwreck $100K -> $50K, King's Rock $1M -> $600K (signs updated in place). Paper pacing 0/4/11/21/22/37 -> 0/2/5/13/22/37 min (79 total to the first rebirth).
- Progress funnel step for King's Rock had a blank name (the apostrophe) -> "KINGS ROCK".

## 2026-10-05 ~06:52 UTC - Roll a Lumberjack place v13: owner fix list - PUBLISHED by Claude (confirmed, still Private, Max Players 6)
Owner: "yeha its okay to set max players to 6. Replace the guy in the loading screen with one of the current lumberjacks ... tailored to the player and their device ... moose rider text would be rainbow ... why is there a scroll on some of the menus ... these arent black sihlloutes. stances look broken. this red notification thing looks very ugly ... why is there a shop button in two places? make micro transactions on the side ... settings is a slider ... they dont even hit the tree correctly ... if nothing is on the podiums, its just black r6 characters with a question mark ... rotating slowly".
- Max Players = 6 (Creator Hub > Places > Access).
- Loading screen: YOUR best lumberjack in his real outfit (new players: a random Epic-Mythic "Can you roll him?"), name in rarity colour, exclusives + Secrets rainbow. 7 real steps with a line saying what loads ("Building your camp...", "Dressing your lumberjacks...", "Getting your phone ready..."): your camp streamed in with every lumberjack on an unlocked spot, all 18 outfits, HUD pictures, sounds, then device (touch controls on phones/tablets, character, HUD fitted).
- Silhouettes really black (the HumanoidDescription repainted body colours - removed in silhouette mode).
- Stances: shoulder pivots moved to Roblox's R6 spot (0.5 below the arm top); Shoulder = axe resting low, Ready = both hands on the axe, Flex = axe raised + hand on hip.
- Chop: arms angle in, each lumberjack stands 3.18 x his size + 0.45 from his tree, so the blade lands in the bark (measured: blade 0.46 from the trunk axis on every rig).
- Empty podiums: a black R6 lumberjack with a white "?" (outline on your plot), bobbing + turning slowly (Build a Nest's mystery box).
- Badges: icon-pack exclamation (wiggling) for "!", see-through white bubble with dark numbers for counts.
- One Shop button (left tiles); top = Cabin only.
- Right side: up to 3 cheap buys stacked (x2 Cash pass rainbow "Only 19", 2x Cash 15m 6 R$, 2x Luck 15m 9 R$, Auto Collect) - owned passes drop out, paid-random hidden where restricted.
- Settings: Music + Sounds sliders (drag = live preview, release = saved).
- Scroll bars only when content doesn't fit (also hides the faint track). Fixed `plotOfModel` (podiums never matched your plot: no shuffle clicks).
- Selftest 95/95.

## 2026-10-05 ~06:31 UTC - Roll a Lumberjack place v12: step 8 retention + leaderboards + polish - PUBLISHED by Claude (confirmed, still Private)
Owner: "remove the lumberjack games in the middle and add leaderboards on the opposite side of the 'roll a lumberjack'. too many layers on the button, make sure the game doesn't look ai ish because of the timber text and also the lumberjack text ... continue with step 8 and polish game".
- Lumberjack Games OFF (`C.GamesEnabled = false`, code kept); the clearing is gone. Top buttons are now Cabin + Shop.
- LEADERBOARDS at the far end of the main path facing spawn: TOP CASH/S, TOP REBIRTHS, MOST LOGS on wooden boards with log posts (OrderedDataStores `RollALumberjack_LB_*`, `_Studio` in Studio).
- Roll button = one grey base + the red button (was 4 layers).
- New lettering instead of the yellow FredokaOne "AI look": carved-wood LuckiestGuy (cream, brown outline, warm gradient, dark shadow copy) on the welcome board, leaderboard titles, loading logo; TIMBER! = wood letters that drop in and tip over one by one like the tree.
- STEP 8: Daily rewards (6 cards + big rainbow Day 7 = exclusive Moose Rider; a missed day restarts), 12 playtime gifts (to 120 min), 3 daily quests + bonus, Settings (music/sfx, codes: RELEASE, TIMBER), What's New, a join pop-up queue (never stacked), friend boost (+10% cash per friend, max 4), Lucky Saturday, friend invite after cabin piece 2.
- Polish: device sweep iPhone 14 / 16 Pro Max / iPad 9 / 1080p. Touch screens (iPads too) put cash top-left and the side tiles 3x2 under it - nothing in the move area. Pop-ups smaller; the Welcome back pop-up lost its empty strip; "+$" pops rise from the cash number. Selftest 95/95.

## 2026-10-05 ~06:14 UTC - Roll a Lumberjack place v10-v11: map rework + SHOP (step 7) - PUBLISHED by Claude (still Private)
Owner: "different stances for different characters ... black silhouettes and a shuffling sound like in build a nest ... [signs] tilted downwards ... button more clean ... improve map design and decoration ... roll is too close to the entrance ... keep automatic placing. You can create all the passes and stuff" + "podiums and button color should still be the gray ... pay to unlock more slots ... (Trees chop offline!) rainbow animated text ... both signs look like this ... closer to the button and angled in ... mountains shouldn't have gaps".
- Plot deeper (120): roll station 28 studs inside the gate; log-post GATE with "<name>'s Camp" board, walkway, lanterns, log piles, stumps with axes, flowers, bushes, tree line; chevron arrows on the paths; giant golden axe + welcome board at spawn; ONE unbroken terraced ridge around the map (strips butt end-to-end).
- Roll station in grey stone: clean red button (red cap, white ring, 2-step grey base); signs like the reference: thick grey frame, studded green / yellow board, icon-pack clover + bright green "Luck: x1", rarity-coloured pity lines; beside the button, angled in.
- Shuffle like Build a Nest: black silhouettes with a rarity-tinted outline, fast then slower, a click per swap, a pop; reveal = white flash + sparkles in the rarity colour.
- Each lumberjack has a stance (Shoulder / Proud / Ready / Flex / Lean / Wave) + subtle breathing.
- PAID TREE SPOTS: 3 to start (+1 per rebirth, +2 pass); the next spot glows purple with "Unlock $X" (60 / 250 / 900 / 3K / 9K / 25K / 60K / 150K / 400K x (1 + rebirths)); reset on rebirth. Cabin pieces now = +10% cash only.
- SHOP: 7 passes + 18 products + 7 gift products created on Creator Hub (ids in [[Asset IDs]], managed pricing off, icons from `img/make_store_icons.py`). Shop window (FEATURED Starter Pack + Rebirth Pack + Daily Deal with real timers, BOOSTS incl. 4 weathers, CASH PACKS biggest first, GAMEPASSES), Gift a player, thank-you card, rainbow chat line for pass buys/gifts, VIP chat tag, active boost timers, Get the Rest card, CLAIM X3 in the offline popup, ONE side offer (rainbow "Only 19 x2 Cash"), paid-random items hidden where restricted.
- Roblox menu open: big rainbow wavy "TREES CHOP OFFLINE!" across the top (owner ref).
- Selftest 81/81. PaceBot (free player): 2nd lumberjack 0:43, spots 1:23-9:03, cabin 8:39, rebirth 11:00.

## 2026-10-05 ~05:48 UTC - Roll a Lumberjack place v9: Roll a Fisher look - PUBLISHED by Claude (confirmed, still Private)
Owner: "wood is glitched. ... walk up to this button ... three podiums, it shuffles through black silhouettes ... lumberjacks should be r6 models and have good animations when chopping ... follow [the reference pictures] closely" + "axe is faced the wrong way" + music 1840684208 + "the models should actually look good ... roblox outfit ids" + "stances like this and slight breathing".
- WOOD GLITCH fixed: flying logs froze mid-air (NumberValue tweens garbage-collected mid-flight). All client animations now run on one frame loop (`W.animate`) + Debris backstop.
- ROLL STATION (front of each plot): red ROLL button (ProximityPrompt "Roll Lumberjack"), 3 stud podiums behind it; black R6 silhouettes shuffle 1.6 s, then 3 lumberjacks with name / rarity / [1 in N] / $price and their own "Buy $X" prompt. Green "Luck: x1" sign left, yellow PITY sign right ("Epic in 25 rolls / Legendary in 105 / Mythic in 250" - an honest guarantee). First roll = 3x Rookie Rick, start cash $25. HUD roll card removed.
- COLLECT PADS: a green "Collect $X" pad beside every tree spot; the single log pile is gone.
- R6 LUMBERJACKS dressed from the Roblox catalog (`C.Outfits`: classic shirt + pants + hat/hair/beard, HumanoidDescription -> templates in ReplicatedStorage.LumberRigs at server start). Procedural Motor6D animation: two-handed overhead chop (wind-up, strike with lean + knee dip, recover, wood chips) and an idle stance like the reference (axe arm up, other arm out, feet apart) with subtle breathing. Axe blade faces the trunk on the strike.
- Tutorial = dark band across the top (reference style) + arrow + beam to the button / podium / tree / pad. Side tiles hidden until the tutorial ends.
- "Cabin" + "Redwood" teleport buttons top middle; goal bar under them; weather / Games banners under that.
- Loading screen = reference: blurred game, ROLL A / LUMBERJACK logo + Paul Bunyan, green-over-red bar "N/100%" (real loading steps), tips, then the diagonal wipe.
- Music 1840684208 (owner). Selftest 63/63.

## 2026-10-05 ~03:25 UTC - Catch a Crab v67: new music - PUBLISHED by Claude
- Owner: "1841647093 music assest id". C.MusicId 9039523277 -> 1841647093 ("Life in an Elevator", APM, 3:31). Loads and plays in a playtest; the Music slider still controls it.

## 2026-10-05 ~08:00 UTC - Roll a Lumberjack v4: LUMBERJACK GAMES - saved + publish sent by Claude
- Every 15 min at :00/:15/:30/:45 (same in every server) a Giant Redwood grows in the centre clearing; 2 minutes to fell it. 60 s countdown banner + a "GIANT REDWOOD" marker over the clearing (only after the tutorial).
- Everyone within 26 studs of the trunk chops by themselves (3 + their whole team's chop speed per second) - no tapping (phones). Your best lumberjack runs over and chops next to the trunk (everyone sees him).
- CROSSCUT SAW: a yellow pad each side of the trunk; two players on the two pads both chop x3, the blade saws back and forth.
- HP = 40% of what the whole server could chop in 2 min (min 150): half the server = tense, everyone = easy. Live HP bar + "You chop N/s (SAW x3!)".
- Felled: everyone who chopped gets 6% of their rebirth goal ($3K at rebirth 0), top chopper x2 / 2nd x1.5 / 3rd x1.25, + a REDWOOD SEED (the next new tree on your plot is a Redwood). Time up: 20% thank-you. Top 3 names shown.
- Analytics: funnel Games (Joined > Felled/TimeUp), custom FirstGames, SawCoop, RedwoodFelled/RedwoodFailed. Studio hook `games <secs>`.
- Selftest 57/57. Live test: solo player 12/s vs HP 571 = felled in ~48 s.

## 2026-10-05 ~07:20 UTC - Roll a Lumberjack v3: weather + mutations + Index - saved + publish sent by Claude
- WEATHER (same in every server, from the clock): 3 min at +7:30 of every 15 min (the Games get :00). Rain -> Mossy x1.5 (30% of new trees), Windy -> Autumn x2 (25%), Blizzard -> Snowy x3 (20%), Thunderstorm -> Lightning x5 (15%), Golden Hour -> Golden x10 (10%, weight 3%). Sundays UTC: every other weather is a Golden Hour. Banner under NEXT GOAL with time left, rain/snow/leaves/sparkles/lightning flashes + tint (Build a Nest recipe).
- INDEX (left tile, blue): 17 lumberjacks (dark shape + real odds until found) + 9 trees x 6 looks = 71. Milestones 10/25/50/75/100% = +5/5/10/10/20% cash, applied by themselves (nothing to claim).
- Offline popup made smaller (540 x 300). Selftest 49/49.

## 2026-10-05 ~06:40 UTC - Roll a Lumberjack v2: rebirth + Rebirth Shop - saved + publish sent by Claude
- REBIRTH (left tile, purple, % badge, bounces when ready; also tap the NEXT GOAL bar): needs the finished cabin + $50K x 4^r. Gives x(1 + 0.5r) cash, a bigger cabin (+4 wide / +2 deep, up to r 3), +1 tree spot, r Rebirth Tokens. Keeps the best lumberjack (no $0 soft-lock), the trees, Index, shop.
- REBIRTH SHOP (same window): Sharp Axes +10% chop, Lucky Rolls +15% luck, Rare Seeds +20% rare trees (5 levels), Night Shift +2 h offline (3), Head Start $2.5K/$25K/$250K (3). Level k costs k tokens.
- Onboarding funnel now 9 steps ending FirstRebirth ("FirstGames" = custom event: the Games can happen any time). Rebirth funnel Opened > Rebirthed.
- Selftest 43/43. PaceBot: rebirth 1 at 9:41, rebirth 2 at 19:22 (steady).

## 2026-10-05 ~06:00 UTC - Roll a Lumberjack v1: foundation + core loop - saved + publish sent by Claude
Owner approved the build plan ("yeah i approve go ahead"). Place 116451001007692, universe 10769445920 (group Swoozy Games 33045014).
- Map: 6 plots (3 each side) around a centre clearing (Giant Redwood stump + LUMBERJACK GAMES sign for step 5), checkered grass, paths, fences, the owner's trees/rocks. Builder `.tools/RollALumberjack/LumberWorldBuilder.luau`.
- Core loop: ROLL (HUD card, free, 2.5 s) -> lumberjack on the podium + card (name, tier, real "1 in N", x cash, set tree) -> BUY (first one FREE) -> he walks onto a tree spot by himself (team full: replaces your weakest only if better) -> chops (axe swing, chips, HP bar) -> TIMBER! (tree falls, logs fly to the LOG PILE) -> walk on the pile to collect -> a new tree sprouts (rolled type).
- 17 blocky lumberjacks (7 tiers, real odds 50/30/13/5/1.6/0.39/0.01%), 8 rollable trees + Redwood seed, 5 weather mutations (data ready for step 4), set bonus x2 chop.
- Log cabin: 5 pieces (Floor 1, Floor 2, Roof, Chimney, Porch) stack log by log; each = +1 spot, +10% cash. NEXT GOAL bar shows logs to the next piece.
- Offline: half speed up to 8 h, cash in a CLAIM popup, logs keep building the cabin.
- Security: server-authoritative Act remote, two admin locks, auto-ban only for impossible requests (non-string / unknown action, >60 actions/s), _Studio stores.
- Selftest 33/33. PaceBot (free player, real handlers, clock x6): first TIMBER 0:10, 2nd lumberjack 0:50, Floor 1 1:35, cabin done 9:27, rebirth ready 10:00.
- Not confirmed on Creator Hub yet (browser signed out).

## 2026-10-05 ~03:10 UTC - Catch a Crab v66: Rebirth Shop, rebirth crabs, "Here, have this!" - PUBLISHED by Claude
Owner: "yeah do 2 and 3 ... the pop up when you open the roblox menu should be Here have this and then 2x cash ... gift icons shaking on the edges of the roblox menu so players still see it"
- REBIRTH CRABS (one per rebirth beach, only after that many rebirths): Bubble Crab (Epic, Rock Pools, rebirth 1), Frost Crab (Legendary, Seaweed, 2), Magma Crab (Mythic, Shipwreck, 3), Candy Crab (Mythic, Coral Reef, 4). Never at King's Rock (Giant King stays exactly 1 in 9,342,584). Index 38 -> 46; locked ones say "REBIRTH n CRAB". Rebirth window: "New crab in the sea: ...", toast after rebirthing.
- REBIRTH SHOP (bottom of the Rebirth window): rebirth n gives n Rebirth Tokens (old saves get theirs back). Head Start ($2.5K/$25K/$250K start cash, 1/2/3 tokens), Lucky Charm (+15% luck a level, 5), Big Tips (+10% cash a level, 5), Fast Trap (25/20/15 min, 3). Icon pack "!" on the REBIRTH tile when a buy is ready.
- "HERE, HAVE THIS!": the Roblox menu opening hides the HUD and shows shaking gifts down both edges ("WAIT!" / "FREE GIFT!") + come-back lines ("Day N reward tomorrow!", "Your crab trap keeps catching!"). On close: a popup with 5 min 2x Cash FREE, once a day (server). Already claimed: calendars + "SEE YOU TOMORROW!". Studio test: CrabStay attribute TestMenu.
- Icons (green screen): BubbleCrab 135975329651596, FrostCrab 94856542341272, MagmaCrab 134595216031704, CandyCrab 99525599739093.
- Selftest 97/97. Studio cmd CrabTest "rebirths <n> <tokens>".

## 2026-10-05 ~02:45 UTC - Catch a Crab v64: first live polish round - PUBLISHED by Claude
- Live check (Creator Hub): 9 visits, 0 errors, no analytics yet. Audience reach "Ages 16+ and trusted friends" (new-game limit until ~250 highly engaged players; never pay the expedited review).
- Side deals: removed the "for 15 minutes" header on PC/iPad (it floated over the world and ran into the CRAB TRAP sign). The deals now sit 12 px under DAILY / GIFTS / QUESTS on every device (phones already had no header).
- "Turn on notifications?" no longer pops up on join (the DailyDay value "changes" when the profile loads). It now asks only after a real daily claim, after the tutorial.
- Selftest 88/88; UI audit on PC, iPhone 14, iPhone 16 Pro Max, iPad: no window off-screen or under the top bar.

## 2026-10-05 ~02:20 UTC - Catch a Crab v62: tutorial test mode REMOVED + umbrella fix - PUBLISHED by Claude
- Owner (live, after making the game public): "the tutorial test thing is still on, just remove the thing all together". Removed the owner test mode (server flag, Settings switch, TUTORIAL TEST label); the owner loads their real profile like everyone.
- Beach umbrellas: the free-space check now covers the whole canopy (one stuck into the Hut awning); 8 umbrellas fit.

## 2026-10-05 ~02:05 UTC - Catch a Crab v61: card style, Have fun!, phone event line, plaque, daily icons - PUBLISHED by Claude
- Catch / sale card: a coloured studded card with the shine (sold = green, caught = the rarity colour), white name + gold line.
- "Have fun!" + confetti after the tutorial never showed (the last step jumps straight to 9) - fixed.
- Phones: the event line shows one event at a time, taking turns every 3 s.
- Best Catch plaque on its own stand left of the steps (it stuck into the stone tier). (The overlap check flags Tier1 = box-vs-cylinder false positive; real gap ~1 stud.)
- Daily cards: icons fill the card, text fits on phones.

## 2026-10-05 ~01:50 UTC - Catch a Crab v60: owner's real-phone test fixes + world dressing - PUBLISHED by Claude
- Rewards (daily / gifts / quests / welcome back) show a short line, no big card (purchases keep the card).
- Side deals = the reward tiles' size + spacing (108 tall, 12 apart, 348 wide), same scale on phones: rows line up.
- Tutorial arrow 80 -> 44 px (hid the crab). Rich tourist: no big announcement (gold sale card + sound only).
- Customers stood on the ground before they can move (they dropped from the sky test spot and tumbled) + can't trip/ragdoll. 3 watched: 0 tilted.
- World: lamp posts + flower beds along the main path, a CATCH A CRAB welcome arch (with a King Crab) at spawn, beach umbrellas + towels on every beach, a lighthouse on the far island.

## 2026-10-05 ~01:30 UTC - Catch a Crab v59: crab traps, Rebirth Pack, new description, rare-catch clip - PUBLISHED by Claude
- Description posted (Roblox rejected "1 in 9,342,584" again -> "about 1 in 9 million").
- CRAB TRAP (lobster pot on every beach, left of the spawn): 1 crab every 30 min, up to 6 (3 h), also offline. Crabs rolled when the trap is set (newest beach, luck then). COLLECT: bucket, then stall, the rest sold. Sign "CRAB TRAP n/6 + next crab in mm:ss"; "your trap caught N crabs" when you come back. Studio test cmd CrabTest "trap <minutes>". Selftest 89/89.
- REBIRTH PACK: dev product 3716596718, 15 R$, once - 2 Bags of Cash + 15 min 2x Cash + 15 min Customer Rush. Pops up once after the FIRST rebirth (never over a window), also in the shop's FEATURED until bought.
- Rare-catch clip: Marketing/CatchACrab/rare_catch_glowing_king_crab.mp4 + .gif (Studio frames: walk up, MYTHIC! Glowing King Crab, worth $600K).

## 2026-10-05 ~01:10 UTC - Catch a Crab v57: release-readiness round (friend boost, invites, 2-hour gifts, tap boosts) - PUBLISHED by Claude
Owner: "keep polishing the game, do you think it's ready for release? what suggestions do you have? refer to obsidian"
- Playtime gifts now run to 2 hours (16 cards; 75 / 90 / 105 / 120 min added, the 2-hour one is the best).
- Friend boost: +10% cash per Roblox friend in your server (max +30%), shown on the event line.
- Invite prompt (Roblox's own) once a visit at a happy moment: when Seaweed opens.
- Tapping an active boost icon (bottom right) opens the shop at BOOSTS ("sell where players look").
- Found for the owner: the game description still says "each one fights back in a quick catch game" and "Admin Abuse every Saturday" (both removed); genre still "All"; content questionnaire still not done (blocks public play).

## 2026-10-05 ~00:57 UTC - Catch a Crab v56: auto-ban, icon-pack "!" badges, Neon Crab, diagonal wipe, RTBF, daily reminders - PUBLISHED by Claude
- AUTO-BAN (owner: "exploiters automatically banned, regular players never false banned"): points only for things the real client can never send - a non-admin admin command, a non-owner tutorial switch, an action name the game doesn't have or isn't text (10 = instant), a fake gamepass "bought" signal (4, needs 3), 60+ actions in a second (5). 10 points = Roblox Ban API, 7 days, every server; logged (custom event ExploitBanned + DataStore CatchACrab_Bans_v1 with the reason). Never the owner or B13; Studio only records. Lag / teleport jumps / bad numbers are refused, never points. Selftests: bans a non-admin, normal fast play = 0 points, never admins. 88/88.
- Badges: the icon pack's red "!" (86516311827566) on the DAILY / GIFTS / QUESTS tiles and the skill hexes.
- Neon Crab: new look (dark navy body, glowing cyan shell + claws, pink spikes) + new icon 121755236802091.
- The "silhouette" crab / bucket the owner saw: new icons were still waiting for Roblox's image review (Pending) - Coral, Lava, Reef Bucket are approved now; Neon v2 pending.
- Loading screen ends with a black band wiping diagonally across (loading screen removed while covered).
- RTBF templates (owner OK): CatchACrab_v1 / Gifts_v1 (u{UserId}), Bans_v1 ({UserId}), Ordered LB_PerSec / LB_Rebirths / LB_BestCatch ({UserId}).
- Daily reminder notification (owner OK): string "Daily reward ready" 7690af63-e73c-7943-af76-524c2e8fddcb; Open Cloud package 16584168800 in ServerScriptService.OpenCloud; MemoryStore sorted map CrabDailyRemind; live only.

## 2026-10-05 ~00:45 UTC - Catch a Crab v53 (big polish request, ROUNDS 4+5: world, weather light, Coral Reef, daily streak, bonus jobs, rich tourists) - PUBLISHED by Claude
- WORLD (CrabWorldPolish.luau, re-runnable, all named Polish*): a turquoise sandy shelf around the island fading to a navy deep sea; 8 far islands with palms + rocks; 4 sailboats that bob (client, tag CrabBob). Each crab zone has its own details at the lane edges (shells/starfish, tide pools/rocks, kelp, barrels/planks, crystals/gold, coral). Stall: lanterns, two crates of crabs, a small crab on the sign. Hut: barrels + the next buckets on the counter.
- WEATHER LIGHT: each weather tweens its own colour correction, exposure and haze over 3 s, then back (Storm grey + foggy, Full Moon purple dusk, Rainbow saturated, Low Tide warm).
- CORAL REEF: a 6th beach ($5M, ocean 40 studs longer) with Coral Crab (Common), Neon Crab (Rare), Lava Crab (Legendary); Reef Bucket (25 spots, $8M). Icons made on a GREEN screen (pink objects key out of magenta) - make_icons.py now picks green when the corner is green.
- First rebirth goal $50M (pacing bot with 6 beaches: zones at 0.4 / 3.0 / 11.7 / 24.1 / 30.6 min, $25M reached at ~35 min -> doubled to keep ~45 min perfect play / ~60 real).
- DAILY REWARDS (owner prompt, Build a Nest's): Day 1 10 min of cash (floor $500), 2 2x Cash 15 min, 3 20 min (floor $2K), 4 the Rare crab of your newest beach, 5 40 min (floor $8K), 6 2x Cash 30 min, 7 EXCLUSIVE Golden Crab (never in the sea, Index bonus). VIP = 2x non-crab. A missed day starts again at Day 1. One row of 7 cards, today outlined, CLAIM DAY N!, real countdown; opens by itself once per join (after the tutorial + 20 s, never over a window); after a claim Roblox's notification opt-in prompt. Selftests: streak +1, missed day -> Day 1, once a day, VIP 2x.
- BONUS JOBS (owner pick): every 200-320 s a short goal (catch 6 / 2 Rare+ / sell 6) with a real timer on the event line; reward = 3 min of your cash. RICH TOURISTS (owner pick): 1 in 12 customers glow gold with sparkles and pay 3x.
- Selftest 85/85.

## 2026-10-04 ~23:56 UTC - Catch a Crab v49 (big polish request, ROUNDS 2+3: security, funnels, leaderboards, owner signs, Best Catch podium) - PUBLISHED by Claude
- SECURITY (audit by roblox-reviewer): CRITICAL fix - a gamepass "purchase finished" signal is only trusted after UserOwnsGamePassAsync says yes (exploit tools can fire it and got passes free). Codes moved to ServerStorage.CrabCodes (CrabCodes.luau) - clients could read them. Gift locks expire after 60 s. Anti-teleport: server samples positions 4x/s, grabs refused 3 s after an impossible jump (server moves / respawns allowed). Reopening a window within 10 s can't fake funnel runs. An autosave after the leave save never re-locks. Admin panel confirmed safe (two server locks).
- Gamepasses: all 7 ids match Creator Hub + on sale; every effect wired (selftest "passes stack").
- Onboarding funnel follows the whole tutorial: 1 Joined, 2 FirstGrab, 3 StockedStall, 4 FirstSale, 5 FirstZone, 6 RockPoolsCrab, 7 BiggerBucket, 8 FirstSkill, 9 TutorialDone, 10 FirstRebirth (10 recurring funnels are Roblox's max - already used).
- LEADERBOARDS (copy of Build a Nest's): TOP CASH/S, TOP REBIRTHS, BIGGEST CATCH at the north end of the path facing spawn (CrabHubExtras.luau). OrderedDataStores CatchACrab_LB_<Stat> (Studio CatchACrab_LBStudio_<Stat>), written every 2 min + on leave, top 50 read once a minute, names in one batch. Player list: Cash/s (IntValue, first) + Cash. Selftest "leaderboard: write -> read back".
- PLOT OWNER SIGNS (copy of Build a Nest's): avatar headshot + name band in studs, 18 studs higher than first planned (sign is 32 tall, centred on the anchor); yours only when zoomed out, none right in front of the camera.
- BEST CATCH THIS HOUR podium replaces the King Crab mound: 3 stone tiers with gold rims, steps, 4 glowing lamp posts, a plaque. Shows this hour's best catch from ALL servers (MemoryStore CrabBestCatch, Studio _Studio) with "caught by <name>", else last hour's, else the King Crab; the crab bounces + sways (client, only when near).
- Selftest 82/82.

## 2026-10-04 ~23:44 UTC - Catch a Crab v47 (big polish request, ROUND 1: UI fixes) - PUBLISHED by Claude
- Side deals: icons shake every 6-8 s; 2x Cash name gold, Lucky Bait name rainbow (owner ref "CAC - side deal icons").
- NEXT GOAL bar: the fill is its own pill inside the bar (it stuck out, owner ref "CAC - next goal bar green sticks out").
- REBIRTH %: bigger, gold, no faint red background, thick black outline.
- Settings: MUSIC + SOUND EFFECTS volume sliders (saved 0-100%, old ON/OFF saves still work). Codes moved to the bottom of the SHOP (card with the icon pack Codes icon 126949705322458).
- Customers: own collision group - players can't bump, push or trap them. Buckets sit on the back (out by half the torso depth + the bucket radius; bigger buckets further out).
- Phones: tile grid 15% smaller and Roblox's move area starts 60% down (50% on iPad) so a walking thumb never hits a button.
- Skill hexes: halos and the gold glow hug the hex frame (they floated apart).

## 2026-10-04 ~23:38 UTC - Catch a Crab v46: Claim x3 live, nicer skill tree, customers on a timer (real pacing fixed), review fixes - PUBLISHED by Claude
Owner: "yeah create it, polish up the skill tree it looks kinda weird ... Work on the whole game, bug test and playtest on all devices. Make sure gameplay isnt too fast or too slow ... is the game interesting?"
- Dev product "Claim x3" created (owner OK): id 3716581030, 25 R$, managed pricing off. The button shows the player's real price.
- Skill tree (vs the owner ref): hexes close together (gap 1.08), unlocked hexes get a soft halo of their own colour BEHIND them (two bigger hex copies; the old tinted gold glow came out muddy teal), red hexagon "!" badges, locked hexes solid black with a white "?".
- PACING BUG found by a pacing bot (Studio-only CrabTest "botstep"): customers came one at a time and the next only started after the last walked away, so a sale took ~20 s instead of 8 s - Seaweed took ~14 min instead of ~4. Now a customer comes every customerEvery seconds (up to 3 on the path, never more than crabs in the stall); Customer Rush / skills really speed it up. Bot after the fix: Rock Pools 0.4 min, Seaweed 4.6, Shipwreck 14.8, King's Rock ~30 (projected), first rebirth ~50-55 (projected, perfect play).
- Review fixes: offline time measured from the load (an autosave during the pass checks wiped it); CLAIM then CLAIM X3 paid 4x -> now only the extra 2x; a sky-parked customer is tracked + removed if the player leaves; admin timed events capped at 3 h where they're made (later servers never get longer ones); junk Admin calls type-checked before logging.
- Devices: PC, iPhone 14, iPhone 16 Pro Max, iPad (skill tree, offline popup, HUD). Selftest 81/81.

## 2026-10-04 ~22:58 UTC - Catch a Crab v43: offline earnings popup, reference-size glowing skill tree, full sound set + music - PUBLISHED by Claude
Owner refs "CAC - offline earnings window (ref)" + "CAC - skill tree glow + size (ref)", sound list (Build a Nest's), music 9039523277.
- OFFLINE EARNINGS: what the stall sold while you were away now waits in a popup (d.OfflinePending, saved): CASH: $X, CLAIM, CLAIM X3 (25 R$ dev product "OfflineX3", Build a Nest's price). No offline items (owner). Opens by itself after the tutorial. CLAIM X3 is hidden live until the product exists (Id 0) - waiting on the owner's OK to create it on Creator Hub.
- Skill tree: R 74 -> 92 and sized per screen (hex ~23% of the screen height on PC / iPad, ~40% on phones so Start + the first ring fill it); unlocked hexes get a glow in their own colour behind them; affordable ones keep the gold glow.
- Sounds (C.Sounds): Click (Bright Click, every press), Hover (Small Click, quiet, mouse over a button), Pop (menu opens), Grab (Mud Puddle Splash, grabbing a crab), Splash (Whoosh 01, bucket swing / pour), Place (Wood Temple Blocks 1, crabs into the stall), Cash (Cash Register 2, a sale, offline claim), Rare (Chiming Hits 4), Buy (RBLX UI Purchase), Rebirth (Magical Exit Sparkling), Code (Synth Sparkle Bell Ding: codes + cash packs), Starter (Chiming Hits 2: Starter Pack, gamepasses, daily / gift / quest rewards, tutorial done, admin events), Error (Roblox UI Delete). Loading screen crabs light up with Small Click.
- Music: the owner's track 9039523277 loops at 0.3; Settings has a Music ON / OFF switch (saved).
- Selftest 81/81 (new: "offline cash: CLAIM once, CLAIM X3 = 3x"). Studio test command: CrabTest "offline N".

## 2026-10-04 ~22:49 UTC - Catch a Crab v42: admin panel (Build A Nest copy), no weekly Admin Abuse, calmer phone HUD - PUBLISHED by Claude
Owner prompt "Make the Catch a Crab ADMIN PANEL - a copy of Build A Nest's" + mid-task: "very crowded on phone screen, also remove the admin abuse in whatever days. I dont like it ... remove one of the micro transactions on the side" + "make sure these line up".
- Security: two locks (CrabConfig C.Admins + server-only SERVER_ADMINS, owner 3744109040 + B13 352164159); unknown commands ignored; every refusal logged ("AdminDenied" + a server warn). New selftests: "admins: owner + B13 only" and "non-admins can't use ANY admin command" (every command from a fake non-admin, and from one only on the shared list, changes nothing). 80/80 pass.
- Panel (admins only - never created for anyone else): crown ADMIN tile RIGHT of NEXT GOAL (Roblox's menu buttons covered it on the left on a real phone); shop-style window: MESSAGE (avatar + name + box + SEND, filtered with TextService PublicChat), EVENTS (- / + minute picker 1-120: 2x Luck, 3x Luck "ADMIN ABUSE!", 2x Cash, Cash Rain = N minutes of each player's own earnings), WEATHER (4 cards), FREE ITEM FOR EVERYONE (< > picker: 4 boosts 15 min, 7 crabs; full bucket = its price), STOP ALL + what's on.
- Admin messages rise up the screen and slide away; no chat lines for weather / admin events / messages any more (chat = gamepass buys + gifts only).
- Weekly Admin Abuse (Saturday 18-19 UTC 3x luck + cash rain) REMOVED (owner). Admins can still start 3x Luck by hand.
- Side deals: 2 cards (Customer Rush is in the shop only), smaller on phones; on phones DAILY/GIFTS/QUESTS is a column left of them, both starting at the same height.
- Tested as admin (message, rain +$1,125 for 5 min, Lucky Bait, Hermit Crab, 3x Luck, Rainbow weather, STOP keeps paid boosts, junk args ignored) and as a fake non-admin (selftest). Screens: PC, iPhone 14, iPhone 16 Pro Max, iPad.

## 2026-10-04 ~22:37 UTC - Catch a Crab v40: walking customers, longer tutorial, stacked side deals, cleaner menus - PUBLISHED by Claude
Owner: walking animation + reach for the crab, tutorial too short, item-specific playtime text, improve menus/icons, side deals stacked (no swapping) with falling icons + spinning rays, shop icons fill the space, cleaner skill tree.
- Customers: the server plays Roblox's default R15 walk / idle, the "point" emote to reach for the crab and the "holding a tool" arm to carry it away (the model's Animate LocalScript never runs on an NPC - they used to slide). A customer that errors is removed instead of standing frozen at the stall.
- Tutorial: 3 more steps after the Rock Pools - grab a Rock Pools crab, buy the Tin Bucket at the Hut, open SKILLS and buy a skill (SKILLS spotlighted; the left grid shows from that step). Then "Have fun!" + confetti.
- Side deals: 2x Cash, Lucky Bait, Customer Rush stacked one on top of another (a running boost hides its card), each a living card (spinning rays, its own icon falling). Phones: top-right corner, the DAILY/GIFTS/QUESTS tiles to its left; touch screens keep the stack above the jump button.
- Playtime gifts + Daily: each card says what it is ("Handful of Coins $50", "Lucky Bait 5 minutes", "Treasure Chest!") with a matching icon (coin / cash / chest / boost), bigger icons.
- Shop: grid icons 130 -> 184 px, wide-card icons 170 -> 204 px (they fill the left of the card).
- Skill tree: gaps between hexes, names kept inside, bigger icons, "?" hexes faded, "!" moved off the names.
- Index milestones show a prize icon (cash / clover / buddy, tick when done); Hut window has a bucket icon (was the shop basket).
- Selftest switches live events (weather / Admin Abuse / admin boosts) off while it runs - a Low Tide made 5 luck checks fail. 79/79 pass. Checked PC, iPhone 14, iPhone 16 Pro Max, iPad 9th gen.

## 2026-10-04 ~22:13 UTC - Catch a Crab v36: dimmer loading background - PUBLISHED by Claude
Owner: "make the background during loading screen more dim so it doesn't overwhelm players". Tiled icon wall 0.6 -> 0.75 transparent, black shade 50% -> 65%. The big icon and crab row are unchanged and stand out more.

## 2026-10-04 ~22:10 UTC - Catch a Crab v35: loading screen waits for everything - PUBLISHED by Claude
Owner: "does the loading screen give time for the assets to load? ... based on players device ... makes sure everything is loaded".
- It already waited on real steps (world parts, server data, player GUI, preloading), with only ~0.85 s of fixed "pop" pauses and a 25 s safety cap for very slow devices.
- Now it also preloads every picture listed in CrabConfig (all crab / shop / reward icons), all sound effects, the Studs + Weld textures (C.MaterialTextures) and waits for your character, before it fades out. Checked: King Crab icon, a sound and the studs texture are all "Success" before any menu opens.

## 2026-10-04 ~22:05 UTC - Catch a Crab v34: polish - FULL! SELL tag - PUBLISHED by Claude
Owner: "keep polishing the game". New-player playthrough on PC (spawn, grab, bucket, hut, index, stall): no bugs found; one gap fixed:
- A red bouncing "FULL! SELL" tag over the bucket tile when the bucket is full (after the tutorial - the tutorial has its own arrow). Nothing on screen said the bucket was full before.
- Note: Studio screen captures don't show PlayerGui BillboardGuis (GRAB / SELL prompts, tutorial arrow) - they are there (checked by code), don't "fix" them from screenshots.

## 2026-10-04 ~21:56 UTC - Catch a Crab v33: polish pass - code review fixes (Robux gifts, receipts, saving) - PUBLISHED by Claude
Owner: "keep polishing game, refer to obsidian and make sure that everything is good."
- Independent code review (roblox-reviewer): no client cash/item/pass exploit. Fixed every Robux/data risk it found:
  - a gift to a player who left is only "paid" once it is really stored (the receipt stays unprocessed and Roblox retries); a gift to a player in the server is saved right away (+ gift store backup);
  - waiting gifts are read, given and SAVED before they are removed (were wiped first - lost if the player left during the pass check);
  - a retried receipt is only "granted" once the save works; receipts list capped at 100;
  - leaving while loading frees the save lock (no 2-minute "still loading" kick on rejoin); an autosave can't re-lock a profile after the leave save (Leaving flag);
  - admin panel ignores NaN/broken numbers (a NaN Cash Rain made every price free in every server);
  - offline sales now run after the pass check (VIP / 2x Cash / Golden Crab counted);
  - small: "Earn" quest counts only stall sales ("Sell crabs for $X"), friend-look cache capped at 300, per-player tables can't come back after leave, Hold logs a funnel step only for a real crab, gift "already had" refund doesn't use up the Daily Deal, load cap uses the player's own skills.
- Selftest 79/79 (test mode) + a normal (saving) Studio join: 78/78, console clean. Test mode ON again for the owner.
- Launch checklist (vault): max players 8, devices PC/phone/tablet, icon + 3 thumbnails, description + Discord link, BindToClose, ProcessReceipt, funnels - OK. NOT DONE (owner): content maturity questionnaire (Creator Hub shows "Game unplayable - missing a content maturity rating") - answers in Open Items. Genre (Simulation > Incremental Simulator) didn't save from the browser - set it on the same page.

## 2026-10-04 ~21:49 UTC - Catch a Crab v32: minigame removed + Task 8 (badge, device pass) - PUBLISHED by Claude
Owner (screenshot "CAC - minigame toast overlaps tutorial"): "remove the minigame actually, I dont think it would appeal to younger audience, continue with task 8".
- Catch minigame REMOVED (CrabClient.Catch + C.Catch deleted). Back to GRAB: Commons/Uncommons instant, Rare+ hold GRAB (0.5-1.5 s, Quick Grab halves; server checks the hold). Quest "Win the catch game" removed. Pacing stays customer-capped (~70 min to rebirth).
- Fix from the screenshot: messages (toasts) now sit ABOVE the tutorial line (were on top of it on phones). Fix: C.QuestsOf crashed with a 5-quest pool (hard-coded 6).
- TASK 8: Welcome badge created on Creator Hub (free, id 4194243100564144, "HI!" King Crab badge img/store/WelcomeBadge.png) and given on join (never for owner test runs). Device pass with UIAudit on hd_1080 / iPhone 14 / iPhone 16 Pro Max / iPad: all 11 windows fit, under the top bar, text >= 22 px; console clean. Analytics: 10 funnels + onboarding + custom + economy events (v28). Icon + 3 thumbnails live (v21). Selftest 78/78.

## 2026-10-04 ~21:38 UTC - Catch a Crab: Discord social link changed to https://discord.gg/pXbaN3YQa (owner)

## 2026-10-04 ~21:35 UTC - Catch a Crab: game description + Discord social link (Creator Hub)
Owner: "link the discord to our game's description https://discord.gg/usnCCgAfu".
- Roblox REJECTS Discord links in the description (tested: full URL and "discord.gg/..." both refused) - so the link is the game's Discord **Social Link** ("Join our Discord!", id 35398585), the official button on the game page. The description (kid-friendly, emoji list) says "tap the Discord button below" + Code: RELEASE.
- Roblox also rejected "1 in 9,342,584" in the description (long digit strings) -> "the rarest crab of all!". Privacy still Private.

## 2026-10-04 ~21:28 UTC - Catch a Crab v30: every crab uses the catch minigame - PUBLISHED by Claude
Owner: "add a minigame to catching crabs because you can pick them up really quick and people would progress too quick".
- Commons now fight too (C.Catch.Common: 1.5 s, box 0.42, slow crab - the easy one); Uncommon..Mythic unchanged. No more instant grabs; the server refuses any catch faster than the minimum. Auto Catch pass still skips it; Quick Grab halves it.
- Quest "Win the catch game" 8 -> 25 (every catch counts now). Selftest 78/78; played a Sand Crab in Studio: the minigame opens, no instant catch, losing = it gets away.

## 2026-10-04 ~21:15 UTC - Catch a Crab v29: stall grows with the bucket - PUBLISHED by Claude
bentley_3 (forwarded, owner: "to match bucket progression"): "the amount of crabs the players stall can hold should be way more and increase by 2 instead of 1".
- Stall = 2 spots per bucket spot: Wooden 6, Tin 10, Coral 16, Big Barrel 24, Golden 32, Diamond 40 (C.StallSlotsFor). Bigger Stall I-III now +2 each (+6 total). Hut window: "Holds 5 crabs, stall 10".
- Income unchanged (customers come at their own pace) - fewer refill trips + more offline sales. The tray shows the 9 best crabs; the HUD shows the full count. Fixed: the load-time stall cap used every Stall skill in the game instead of the player's.
- Selftest 78/78.

## 2026-10-04 ~21:12 UTC - Catch a Crab v28: analytics funnels for every part of the game - PUBLISHED by Claude
Owner: "setup analytic funnels for all parts of the game."
- 10 recurring funnels (the limit): Catch (Started > Caught), Sell (Stocked > Sold), Shop (Opened > Prompted > Bought), Gift (Opened > Prompted > Bought), Hut (Opened > Bought bucket), Skills (Opened > Bought), Rebirth (Opened > Rebirthed), Daily (Day 1..7 per 7-day round), Quest (Opened > Claimed one > All done, per day), Progress (Rock Pools > Seaweed > Shipwreck > King's Rock > Rebirth 1, once per player).
- Fixed: every funnel used ONE session id per player forever (repeat visits merged into one) - now each step 1 opens a new run with its own id. Fixed Shop step 1 being "Bucket" (now its own Hut funnel).
- Onboarding funnel unchanged (Joined, FirstGrab, StockedStall, FirstSale, FirstZone, TutorialDone, FirstRebirth). Moved to custom events (to stay at 10): CodeRedeemed, CodesOpened, StarterPackBought, DailyDealBought, DailyOpened, GiftsOpened; IndexMilestone, PlaytimeGift, QuestClaimed, CrabEscaped, CrabMutated, RareCatch, OfflineSales, SkillBought, Rebirth, AdminAction already there. Economy events on every cash source/sink unchanged. Test profiles log nothing.
- Selftest 78/78. Data shows in Creator Hub > Analytics > Funnels after real players (Roblox needs some traffic before charts appear).

## 2026-10-04 ~21:09 UTC - Catch a Crab v27: Task 7 (tide weather + mutations, Admin Abuse Saturday, admin panel) - PUBLISHED by Claude
Owner: (final ad thumbnail = the bucket version, saved as Marketing/CatchACrab/ad_thumb3_odds_bucket.webp; dice version removed) "and continue with task 7".
- TIDE WEATHER (same in every server, clock based): every 15 min a 3-min event, picked by Random.new(slot): LOW TIDE 2x luck / STORM (Shocked x3, 25%) / FULL MOON (Glowing x2, 35%) / RAINBOW (Rainbow x5, 15%, rarer). During the 3 events a caught crab can mutate; a shiny stays shiny. Client: rain / glowing motes / rainbow sparkles around the camera (never the lighting), a coloured line under NEXT GOAL with the timer, a toast + chat line when it starts.
- Mutations use the shiny id trick: "SandCrab:Shocked" etc. built on demand by C.Variants (price multiplier + tint). They sell for more but don't count for the Index.
- ADMIN ABUSE SATURDAY: every Saturday 18:00-19:00 UTC every server runs 3x luck + each player gets one Cash Rain (3 Bags of Cash for their beach). Shown on the event line.
- ADMIN PANEL (C.Admins: owner + B13; two server locks; refused attempts logged "AdminDenied"): message to every server (TextService filter, admin avatar card + chat line), 2x/3x Luck and 2x Cash for 5/15/30/60 min, Cash Rain 1-5 Bags, any weather for 3 min, STOP ALL. MessagingService "CrabAdmin" + MemoryStore "CrabAdmin" (Studio: "_Studio"). ADMIN button left of NEXT GOAL, admins only.
- Tested: selftest 77/77 (weather schedule, mutation prices, Saturday window, non-admin refused, storm mutates a catch); real clicks on PC: 3x LUCK -> player luck 3 for 15 min, STOP ALL -> back to 1 + weather cleared; message + storm screenshot; iPhone 14 fits. Console clean.

## 2026-10-04 ~21:05 UTC - Catch a Crab ad thumbnails saved (owner's own)
Owner: "these are our thumbnails for when we run ads" - 3 images saved in `Marketing/CatchACrab/` (ad_thumb1_common_vs_secret, ad_thumb2_before_after, ad_thumb3_odds_dice) + Reference Images. Owner decision: ad thumbnail numbers do NOT have to match the game ("it doesn't matter if it matches our game").

## 2026-10-04 ~20:57 UTC - Catch a Crab v26: invisible map barrier + fences that connect - PUBLISHED by Claude
From bentley_3 (Discord, forwarded by the owner): "add an invisible barrier across the map to avoid players jumping down into the water" + "MAKE EVERY PLOTS FENCE CONNECT AND NOT EXTEND PAST THE CONNECTING FENCE".
- World.Barrier: 10 invisible walls (60 tall, no raycasts) - both island ends, the outer side of the two outermost oceans (just past their piers), the corners between. Ocean far ends already had EndWalls. Playtest: walking + jumping stops at the island end (z 148), the outer pier (z 131) and the corner (x 79).
- Fences: the hub's edge fence now runs exactly from the outermost plot line to the other (z +-128, was +-131 = past the end fence) with a post every 8 studs, so a post stands on every plot line; every plot divider starts ON that line and shares the post (was a 2-stud gap at x +-41). 0 double posts, 0 z-fighting, 0 non-water clips.

## 2026-10-04 ~20:54 UTC - Catch a Crab v25: Task 6 (daily, gifts, quests, offline), slower pacing, King Crab moved, shop polish - PUBLISHED by Claude
Owner (screenshot "CAC - king crab blocks the hub path"): "go ahead with task 6, move the king crab back so it doesn't block the path. Make shop look more appealing. Make sure that progression isn't too fast so players don't leave quick."
- KING CRAB moved to the very end of the main path (kz -102 -> -122): the cross path to the first two beaches is clear. MapAudit: 0 non-water clips; ZFightScan 0.
- PACING (was ~12 min to the first rebirth): zones $150 / $7.5K / $100K / $1M, rebirth $7.5M (x3 each), buckets 0/100/2.5K/25K/250K/2.5M, skill rings 2-3 x2.5-4. Base-speed minutes: Rock Pools ~0.4, Seaweed ~4, Shipwreck ~11, King's Rock ~21, rebirth ~33 = ~69 min. `C.PacingMinutes()` + a selftest check keep it in 50-100 min.
- DAILY: 7-day calendar (cash scaled to your beach / 15-min boosts / day 7 = 5 Bags + Super Bait), once per UTC day, missing days PAUSES the streak.
- GIFTS: 12 playtime gifts (1-60 min this session, resets on rejoin), the best last; the tile counts down to the next one.
- QUESTS: 3 a day (same for everyone) from Catch / Sell / Rare / Win the catch game / Earn; each pays a Bag of Cash, all 3 = bonus (2 Bags + 15 min Lucky Bait).
- OFFLINE: your stall keeps selling while you're away (half speed, until it's empty) -> "WELCOME BACK! Your stall sold N crabs" card.
- Tiles DAILY / GIFTS / QUESTS on the right above the cheap offer (phones: under it), red "!" + bounce when ready, hidden during the tutorial. All claims checked on the server.
- SHOP: tab bar (FEATURED / BOOSTS / CASH / PASSES) that jumps to each section, a big tilted effect chip on every boost/pass card (x2, x5, +4, AUTO, ALL, +50%, +25%), honest tags: BEST VALUE on the Chest of Cash, FOR EVERYONE on Server Luck.
- Tested: selftest 72/72; UIAudit on hd_1080 / iPhone 14 / iPhone 16 Pro Max / iPad (all windows fit, text >= 22 px on phones); daily claim by real click on PC; console clean.

## 2026-10-04 ~20:30 UTC - Catch a Crab v21: new icon live, 3 thumbnails live, device bug pass - PUBLISHED by Claude
Owner: "yes upload the icon and thumbnails, but use this icon and replace it with the loading screen. Continue to work on the game and bug test on all devices and polish" (ref "CAC - official game icon v2 no text (owner)").
- Creator Hub: game ICON = the owner's v2 icon (King Crab + hand with blue bucket, no text). THUMBNAILS: thumb1_secret, thumb2_common_vs_secret, thumb3_before_after uploaded and all 3 active (personalization test; shows "off" until 1,000+ daily users). Privacy still Private.
- Loading screen uses the v2 icon (asset 93194411532708) as the big icon + tiled wallpaper.
- Bug pass: new `.tools/CatchACrab/UIAudit.luau` (temporary ModuleScript, require()() on the client) opens every window and checks fit / top bar / smallest text / HUD overlaps. hd_1080, iPhone 14, iPhone 16 Pro Max, iPad: all windows fit, smallest text 22-24 px on phones, no HUD overlaps. Full tutorial played through on PC with real prompts (grab x3 -> stall -> customer sale -> Rock Pools -> confetti, left grid appears). Console clean.
- Fix: U.open with an unknown/empty window name now just closes windows (was an error).

## 2026-10-04 ~20:18 UTC - Catch a Crab v20: loading screen + SECRET Giant King Crab + 3 thumbnails - PUBLISHED by Claude
Owner: official icon (ref "CAC - official game icon (owner)": King Crab + hand with a blue bucket, rainbow "1 in 9,342,584"), "make at least three thumbnails", "Make the Catch a Crab LOADING SCREEN - a copy of Build A Nest's, but with crabs".
- LOADING SCREEN (ReplicatedFirst.CrabLoading, `.tools/CatchACrab/CrabLoading.luau`, copy of NestLoading): navy bg, the official icon tiled edge to edge (170 px, drifts 16 px/s, ImageTransparency 0.6 under a 0.5 shade), the icon big in the middle (330 px, rounded, Back pop), 5 crab silhouettes grey -> crab red (235,85,60) with a pop sound + bounce, wave bob; "Loading..." then "Tap/Click anywhere to skip". Real steps: IsLoaded, Loaded + Plot attributes, your plot's Beach + Hut, PreloadAsync of every PlayerGui image, sounds + World textures; skip only after step 3; 25 s cap; 0.3 s fade. No UIScale on the root. Studio-only workspace attribute HoldLoading keeps it up for screenshots. Tested hd_1080, iPhone 14, iPhone 16 Pro Max, iPad.
- Assets: official icon 512 = 134660017708089 (`img/icon/GameIcon_Official_512.png`), crab silhouette 82265426514973 (`img/icon/CrabSilhouette.png`, drawn by Claude - the icon pack has no crab).
- SECRET Giant King Crab (makes the icon's number TRUE): King's Rock, weight 96/9,342,583 = exactly 1 in 9,342,584 at base luck, size 1.7, sells for $30,000,000, rainbow sparkles in the water, the whole server gets an announcement + confetti. Index is now 32 entries. C.OddsText() writes odds with commas everywhere (Index too).
- THUMBNAILS (`img/make_thumbs.py`, `img/thumbs/`, 1920x1080 + 1024x576 upload size + 384x216 phone check): thumb1_secret (giant King + Golden Bucket, rainbow "1 in 9,342,584", SECRET!), thumb2_common_vs_secret (Sand Crab "1 in 1.4 Common" vs King "1 in 9,342,584 Secret" split), thumb3_before_after ($30 Sand Crab + wooden bucket vs $30,000,000). No avatars. Not uploaded yet.
- Selftest 64/64.

## 2026-10-04 ~20:00 UTC - Catch a Crab game icon drafts (not uploaded)
Owner (ref "CAC - game icon ref (Anime Dice style)"): King Crab as the character, a bucket instead of the dice, rainbow odds text on top.
- Two versions, 1024 + 512 px, in `.tools/CatchACrab/img/icon/` (made by `img/make_game_icon.py` from Studio renders on a magenta wall in `img/raw_icon/`): red King Crab "1 in 96" and gold Shiny King Crab "1 in 4,800" (2% shiny chance) - real odds only (owner rule). Blue sunburst, thick dark outlines, Golden Bucket bottom-right, FredokaOne rainbow text.

## 2026-10-04 ~19:48 UTC - Catch a Crab v19: catch minigame + customers' hair back - PUBLISHED by Claude
Owner: "hair isn't on customers. continue with whatever you need to do. For more challenge in the game, we should add a little minigame to catch the crabs, similar to fish but make it match our game".
- CATCH MINIGAME (new ModuleScript CrabClient.Catch): Uncommon and rarer crabs fight back. A sandy studded bar with the crab's icon darting around; HOLD (click / touch / R2) to slide your green bucket box right, let go to drift left. Crab inside the box = the CATCH meter fills (starts at 30%), outside = it drains; full = caught (bucket swing), empty = "It got away! Try again." Rarer = faster crab + smaller box (C.Catch: Uncommon 1.8 s / box 0.34 ... Mythic 3.4 s / 0.19). Commons stay a quick grab. Quick Grab skill halves the time; Auto Catch skips it. Walking away cancels. Phones: bigger panel in the middle (text >= ~22 px). The tutorial line steps aside while you catch.
- Server: "Hold" starts the clock, "Grab" for a fighting crab only counts after 70% of its time (minus a little lag); "Escape" logs CrabEscaped. Holding GRAB (rarity Hold) is gone.
- Hair: friends' accessories now come from GetAccessories(true) (hats, hair incl. layered hair, face, eyebrows, eyelashes). The size check measured the model BEFORE it was in the world (accessories not attached = 65 studs wide) and stripped everything; now it's measured high in the sky with the root anchored, and only the biggest accessories go first.
- Studio test command "spawn <crab>". Selftest 63/63.

## 2026-10-04 ~19:35 UTC - Catch a Crab v18: bucket pour into the stall + safe friend avatars - PUBLISHED by Claude
Owner: "when someone puts the crabs on the stand there should be an animation ... turning the bucket upside down and shaking it to pour it in there, also make sure that the avatars from the friends list dont break the game, make all friends in default body type".
- Pour (everyone sees it): the bucket comes off the back to the front, flips upside down over the stall, shakes 3 times; the crabs (up to 12) fly in a little arc into the tray. The bucket on the back empties when it flips (0.55 s); the stall shows the crabs when they land (1.5 s). Splash sound for the player who poured.
- Friend customers: built from a SAFE copy of their look - classic blocky body, standard sizes (height/width/depth/head 1, body type 0, proportion 0); keeps skin colours, face, classic shirt/pants/t-shirt and only hat/hair/face accessories. After building, anything bigger than 7 x 8 x 7 studs loses its accessories, and if still too big becomes a plain shopper.
- Selftest 61/61 (receipt checks run with test mode off for a moment; new check: test mode makes receipts wait).

## 2026-10-04 - +1 Anime Awakening: tutorial guides the first rebirth - PUBLISHED as v536 (12:39 PM, owner OK)
- The tutorial box keeps going after the egg: step 7 "Train to Level 10! (x/10)" with arrows to the bag, step 8 "Tap Rebirth for 2x Power!", then the confetti "Tutorial complete!". Why: every tutorial step keeps 95-99% of players, but 76% left after it ended without rebirthing.
- During steps 7-8 the normal HUD is back (so the Rebirth button shows), the box sits at the top under the boss timer, and the Next Goal bar hides so there's one guide. The box steps aside while Daily Rewards or a menu is open.
- The funnel step "Finished Tutorial" still fires after the egg, so funnels compare with before. Players who finished the old tutorial without rebirthing also get steps 7-8. Skip still works.

## 2026-10-04 ~19:29 UTC - Catch a Crab v17: Task 5 (Rebirth, beaches, Index milestones) + owner tutorial test mode - PUBLISHED by Claude
Owner: "go ahead with task 5, make it so i can test the tutorial every time i load in to make sure it's good".
- REBIRTH: needs King's Rock open + $1M (then x3 each time: $3M, $9M ...). Gives cash 1x > 1.5x > 2x ... (+0.5x per rebirth) and the next beach: Sunny Shore > Coral Cove > Frosty Bay > Lava Lagoon > Candy Coast (your plot's zone floors, wet sand, hut roof/awnings and palm leaves change colour; the owner sign says "<NAME>'S CORAL COVE"). Keeps skills, bucket, gamepasses, Index and your best crab; cash, zones and the other crabs start over.
- REBIRTH tile (replaces CODES in the 2 x 3 grid) with a red % badge that bounces when ready; Rebirth window with the REBIRTH! button at the top, real numbers, what you keep / lose. NEXT GOAL bar: zones, then REBIRTH. "CORAL COVE!" + confetti on rebirth.
- CODES moved to the top of the Settings window (keeps the left grid 2 x 3, clear of the phone joystick).
- Crab Index: shinies count (30 entries). Milestones 10% +5% cash, 25% +5% luck, 50% +10% cash, 75% +10% luck, 100% Rainbow Crab buddy (follows you on the left, colours cycling). Bar + milestones at the top of the Index, "+SHINY" on rows.
- Skill tree = the upgrade shop (kept through rebirth) - no separate Shell Tokens.
- TUTORIAL TEST (owner only, two server locks): every join is a fresh profile that is never saved (your real save is untouched), plays like a new free player (no passes, no waiting gifts), buying is off, analytics skip it; a small "TUTORIAL TEST - nothing saves" label under NEXT GOAL. Switch in Settings (ON by default), stored in CatchACrab_Flags_v1 (Studio: _Studio_v1).
- Analytics: onboarding step 7 FirstRebirth; funnels Rebirth (Opened, Rebirthed) and Index (milestones); custom Rebirth, IndexMilestone.
- Selftest 60/60. Tested PC (real click on REBIRTH!) + iPhone 14.

## 2026-10-04 ~19:17 UTC - Catch a Crab v16: shop polished like Build A Nest's Exclusive Shop - PUBLISHED by Claude
Owner brief (pasted): make the Catch a Crab SHOP look and work like Build A Nest's "Exclusive Shop".
- Sections, best value first: FEATURED (Starter Pack with real end timer + DAILY DEAL with a real "New deal in" timer) > BOOSTS (2x Cash, Lucky Bait, Customer Rush, Super Bait, Server Luck) > CASH PACKS (Chest > Bag > Handful) > GAMEPASSES (most expensive first).
- Every card: colour card, big Free Icon Pack icon, turning light rays, a shine sweeping across, faint copies of the icon drifting down (one shared loop; cards only exist while the shop is open - closing destroys them). Cards grow a little on hover (PC). Green studded Robux buttons ("ONLY" on small buys), grey OWNED.
- NEW products (Creator Hub, managed pricing OFF): Handful of Coins 5 R$ (0.2x Bag) id 3716544597, Chest of Cash 36 R$ (1.75x Bag) id 3716544669. Bigger packs = more cash per Robux.
- DAILY DEAL (no new product, no fake discount): one small buy a day (UTC) counts DOUBLE (2x boost time / 2x cash), once per player per day (profile DealDay). Rotates Cash2x15, CoinHandful, LuckyBait, TinyCash, Rush, CashChest.
- Gifts: "Gift A Player" in the header -> pick a pass -> pick a player (players who own it show OWNED; the server refuses too). Target+pass locked while a gift prompt is open; released on cancel (PromptProductPurchaseFinished), on delivery and when the buyer leaves. If they got it meanwhile, the buyer gets a Bag of Cash. Recipient card: "A GIFT! <pass> from <name>"; buyer: "THANK YOU! You gifted <pass>".
- Funnel Shop: Opened -> Prompted -> Bought (was "Tapped Buy"); funnel Deal step 3 Bought.
- Text >= ~22 px on phones (iPhone 14 smallest 22.5 px). Tested hd_1080 (real clicks), iPhone 14, iPhone 16 Pro Max, iPad. Selftest 55/55.

## 2026-10-04 ~19:08 UTC - Catch a Crab v15: shop cards in 2 columns + cheap side offer - PUBLISHED by Claude
Owner (refs "CAC - shop layout (exclusive shop cards)", "CAC - side micro offer 2x Cash 6 R"): "shop should be structured like this and also the micro transactions on the side that are very cheap".
- Shop = big coloured 2-column cards (rays, big icon, name + line, Robux button / OWNED), "Exclusive Shop" title, "Gift A Player" in the header.
- Right side of the screen: one cheap timed boost at a time ("for 15 minutes", "ONLY [R] 6/9"), rotating every 20 s between 2x Cash, Lucky Bait, Customer Rush; skips boosts already on; hidden during the tutorial. Phones: top-right under the top bar, above the jump button.

## 2026-10-04 ~19:00 UTC - Catch a Crab v14: skill tree = click to buy, hover for details - PUBLISHED by Claude
Owner: "skill tree is just click to buy and when you hover you can see the details".
- PC: hovering a hex shows the dark details box (name, what it does, price + "Click to buy!" or "Need $x" in red); clicking the hex buys it. No BUY button any more.
- Phones (no hover): a tap buys it and also shows the details box.
- Not enough cash -> "You need $x more!"; a "?" hex -> "Buy the skill next to it first!". The box shrinks for bought skills (no empty price row).
- Tested on PC in Studio: hover shows the box, a click bought Luck I and opened Luck II.

## 2026-10-04 ~18:56 UTC - Catch a Crab v13: phone HUD = PC layout smaller + clean skill tree background - PUBLISHED by Claude
Owner (ref "CAC - mobile HUD same layout smaller"): "mobile ui is the same layout, but its just made smaller to fit the screen's layout. Also for the skill tree the background should still be transparent but faint, like in the picture."
- Phones: the left tiles use the SAME 2 x 3 grid as PC (Shop/Skills, Index/Codes, Settings/Home), scaled down, starting right under Roblox's top bar, clear of the joystick (was a 3 x 2 block).
- Skill tree: every other screen UI (HUD, NEXT GOAL, windows, joystick) hides while it is open, so only the faint, blurred game shows behind the hexes; it all comes back on close.
- Tested PC + iPhone 14.

## 2026-10-04 ~18:50 UTC - Catch a Crab v12: skill tree - PUBLISHED by Claude
Owner: "Lets make a skill tree like this for extra content" (refs: CAC - skill tree layout / tooltip / skills button badge). Owner pick: skills stay forever (also through rebirth).
- 20 skills on a hex grid around an orange Start hex: Luck I-III, Sell Price I-III, Faster Customers I-II, Bigger Bucket I-II, Bigger Stall I-III, Walk Speed I-II, Unlock Shiny Crabs (2x price, gold sparkle), Shiny Chance I-II, Quick Grab (rare crabs 2x quicker). Prices $75 -> $150K.
- Look: bought = coloured (orange for Start/unlocks, blue for upgrades), next = dark hex with price, gold glow + red "!" when you can afford it, the ring after = dark hex with a white "?". Game blurred + dimmed behind. Drag to look around; tap a hex for a dark tooltip (name, what it does, price, BUY or "NEED $x").
- SKILLS tile (green, up arrow) with a red count of skills you can buy now.
- Server checks every BuySkill (parent owned, enough cash, cooldown); effects are applied on the server (luck, sell price, customer speed, bucket/stall spots, walk speed, shiny chance, quick grab).
- Touch screens: the tree scales with the screen height so Start + the first ring fit under Roblox's top bar with readable names. Tested PC, iPhone 14, iPhone 16 Pro Max, iPad 9th gen. Selftest 53/53.

## 2026-10-04 ~18:38 UTC - Catch a Crab v11: Task 4 Robux shop - PUBLISHED by Claude
Owner: "go ahead with task 4, code should be release". Code RELEASE = $250.
- 7 passes + 7 gift products + 7 small buys created in Creator Hub (managed pricing off, house badge icons) - see [[Catch a Crab Robux]].
- Shop window (Starter Pack card with real end time, GAMEPASSES with Robux + GIFT buttons, BOOSTS), Gift window (players in the server), thank-you card after every purchase, rainbow chat line in every server for pass buys + pass gifts only, active boost icons bottom-right (timer + multiplier, only while on), VIP rainbow tag + chat tag, Golden Crab buddy that follows its owner, Index odds use your current luck.
- Server: ProcessReceipt grants once per PurchaseId and only reports granted after a real save; gifts to players who left wait in a gift store (`CatchACrab_Gifts_v1`, Studio `_Studio_v1`); MessagingService topic `CrabShout` (Studio `CrabShout_Studio`); paid random-luck items hidden + refused when PolicyService restricts them; Auto Catch loop.
- Owner (with a Build a Nest phone screenshot): "screen feels very crowded" -> Catch a Crab keeps the phone HUD to one row of 5 tiles, no offer tiles, no popups; the Starter Pack is inside the shop with a small NEW tag on SHOP.
- Selftest 44/44 (runs as a free player). Tested PC + iPhone 14.

## 2026-10-04 ~18:14 UTC - Catch a Crab v10: crab stall + friend customers - PUBLISHED by Claude
Owner: "when you collect crabs there should be a little thing you put them in at the front of your plot and people come to buy your crabs, fetch the player's friend's list". Owner picks: the stall sells crabs (bucket only carries them), customers look like your friends, a market stall.
- The bucket no longer earns per second; a full bucket refuses the grab ("Your bucket is full! Put your crabs in your stall.").
- Crab stall at the front of every beach (wooden counter, crate, striped awning, CRABS FOR SALE). E "SELL CRABS" moves the bucket's crabs into the stall (6 spots); they show on the crate.
- A customer walks in from the island path about every 8 s, buys the best-paying crab (Price = 30x the old $/s: Sand $30 ... King $300K) and walks off holding it. Customers wear the player's Roblox friends' avatars + name (GetFriendsAsync up to 60, GetHumanoidDescriptionFromUserId cached), random blocky shoppers when there are none. One customer at a time per stall.
- HUD: "Stall x/6" replaces "$/s"; "Sold to <friend>! +$x" card; Bucket + Index windows show sell prices.
- Tutorial: Grab -> fill the bucket -> Put your crabs in the Stall -> a customer buys -> Open the Rock Pools -> confetti.
- Analytics: onboarding Joined, FirstGrab, StockedStall, FirstSale, FirstZone, TutorialDone; funnel "Sell" (Stocked, Sold); BucketBought custom event.
- Selftest 32/32. Tested PC + iPhone 16 Pro Max.

## 2026-10-04 ~18:02 UTC - Catch a Crab v9: Task 3 (HUD buttons, NEXT GOAL, Index, Codes, Settings, tutorial) - PUBLISHED by Claude
Owner: "go ahead with task 3, ui example from build a nest" (ref: Reference Images/CAC - UI example from Build a Nest.webp).
- Left tile grid in the Build a Nest style: INDEX, CODES, SETTINGS, HOME (2x2; one row under the top bar on short phones). SHOP + REBIRTH join it with Tasks 4 + 5 (no dead buttons).
- NEXT GOAL bar (top middle, thin, half see-through): next zone, then next bucket, with $ progress.
- Crab Index: every crab by zone, dark "???" shape until caught, real odds "1 in N", $ per second, "Found X / 15".
- Codes window (case/space-proof, once per player, code CRABS = $250 for now). Settings: Sound Effects ON/OFF (saved).
- Tutorial (one big line, spotlight or bobbing arrow + beam): Grab a crab -> Tap your Bucket -> Grab more crabs / your bucket makes cash -> Open the Rock Pools -> "Have fun!" + confetti. New players see only cash + bucket until it ends.
- Fixes: every window's contents appeared 2 s late (waited for a PlayerModule that doesn't exist - removed); one shared spam timer dropped a tutorial step right after a grab (now per action).
- Selftest 27/27. Tested PC + iPhone 14.

## 2026-10-04 ~17:50 UTC - Catch a Crab v8: GRAB in the crab's rarity colour - PUBLISHED by Claude
Owner (with a screenshot of the green GRAB prompt): "make this grab text a different color based on what you catch". The prompt word and the hold fill now use the crab's rarity colour (Common grey, Uncommon green, Rare blue, Epic purple, Legendary gold, Mythic red); other prompts stay green. Prompt attribute `Color` (set in ClientCrabs), read in the ClientUI prompt style.

## 2026-10-04 ~17:45 UTC - Catch a Crab v7: map v2 + core loop + clean UI - PUBLISHED by Claude
Owner: "start that but improve on the map, it's very ugly. Make the ui clean like in build a nest" + "make the buckets/crabs an icon like this with a black outline (starter bucket)".
- **Map v2** (Build a Nest look): checkered grass hub with a light stone path + branches to every beach, the owner's chunky trees / grass clumps / rocks / flowers, wooden fences (open at each beach), one checkered sand strip per side with fences between plots, wooden piers between the oceans, rock line at the ocean ends, wet-sand band + foam at the shore, blocky palms, plank huts with a coral roof, two-tone dock, framed wooden signs, King Crab on a sand + rock mound with the shared crown. ~3,900 parts. MapAudit + ZFightScan clean.
- **Core loop**: 15 crabs on Beach 1 (3 per zone, each its own silhouette), per-player crabs that walk sideways (Epic+ run away a bit), GRAB prompt (rare = hold), server-checked grab (range, ownership, zone, hold time, cooldown), bucket on your back (wooden staves + 2 metal bands + handle, best 3 crabs poke out) with a 0.8 s swing, keep / swap weakest / sell when full, $ per second, 5 zones bought at the price sign, 6 buckets in the Hut Shop, session-locked saves (CatchACrab_v1 / _Studio_v1), analytics (onboarding 1-6, Catch/Zone/Shop funnels, economy, RareCatch).
- **UI** copied from Build a Nest's house style: cash + $/s bottom-left, bucket tile bottom-middle, caught card, My Bucket + Hut Shop windows, custom E/TAP prompts with a hold fill.
- **Icons**: every crab + bucket is an outlined picture (Studio shot on a magenta wall -> `img/make_icons.py`), uploaded, ids in `C.Icons`.
- Selftest 23/23. Tested PC, iPhone 14, iPhone 16 Pro Max, iPad 9th gen. HTTP off, privacy Private.

## 2026-10-04 17:11 UTC - Catch a Crab v5: longer ocean + colours for the owner's lighting - PUBLISHED by Claude
Owner: "the water path feels short" + installed a lighting preset (Simulator) - don't touch it, make everything complement it. Ocean zones 24 -> 40 studs (ocean now 200 long). Muted base colours (the preset adds +0.7 saturation, cyan atmosphere, Bloom 2): softer grass/sand/leaves, coral hut roofs instead of teal, sea = SmoothPlastic deep blue (Glass mirrored the cyan sky). Sea parts 2048 wide. Lighting checked unchanged. MapAudit + ZFightScan clean. Versions 4 + 5 published, privacy Private, Max Players set to 8 (Creator Hub Access).

## 2026-10-04 - Catch a Crab: map v1 built + published (Claude)
Place 130687795450001 (Swoozy Games). `CrabWorldBuilder.luau` builds the hub (King Crab on its rock, facing spawn), 8 beach plots in two rows of 4 (owner: own beach + own ocean + hut with dock on the side), 5 ocean zones with buoy ropes, gates and price signs. Two rows instead of the spec's ring so the 8-stud checker lines up. MapAudit: only rocks poking through the water (on purpose); z-fight scan 0. Admins: owner + B13 (owner OK'd). See [[Catch a Crab]].

## 2026-10-04 - Catch a Crab: kickoff + design spec (not built yet)
New game Catch a Crab 🦀 (Swoozy Games, 8 players). Spec: 2026-10-04-catch-a-crab-design. Beach plot + own ocean with 5 zones, hut + dock shop, bucket on your back with a short grab animation. Waiting for owner review + place id.

## 2026-10-04 (10:46 PM PT) - Build a Nest v171: Community Chest join pop-up + starter code hint - PUBLISHED + verified by Claude
- Owner: "check analytics and improve". Funnels (data to 7 PM - before v167/v168): onboarding unchanged (307 > ... > placed ring 122 > bought bird 50 > rebirth 7). New leaks: **Chest** opened 33 > tapped Claim 12 > claimed **2** (it needs the Swoozy Games group; players were told to go join outside the game); **Codes** opened 28 > redeemed **2** (nobody knew a code). Offline x3: saw 12 > tapped 1. Shop 25 > 12 taps; Rebirth window 51 > 8.
- Chest: tapping Claim when not in the group opens Roblox's own GroupService:PromptJoinAsync pop-up in the game and claims right after joining (Joined / AlreadyMember).
- Codes window: "New here? Try RELEASE for $5,000! More codes in our Discord." (checked on iPhone 14).
- v169 (8:19 PM) = the music change confirmed live. Studio reopened twice: current studio id a3a6322a-e8b1-4b64-9324-87dd7d974aba. Selftest 140/140.
## 2026-10-04 (~9 PM PT) - Build a Nest: new music "Cool Vibes" - PUBLISHED by Claude (not verified: browser signed out)
- Owner picked rbxassetid://1840684529 "Cool Vibes" (APM Official, Roblox-licensed) as the only music; replaces 9039523277. (1840684208 "Playground Of The Stars (A)" was offered too but not chosen.) Tested: loads, plays, loops (126 s), same volume slider. Selftest 140/140. Studio was reopened: new studio id d49ce1d4-ab10-4cb2-b8fc-65997a3cfa7c.
## 2026-10-04 (8:11 PM PT) - Build a Nest v168: everything you buy goes on your nest by itself - PUBLISHED + verified by Claude
- Owner: "keep polishing build a nest". Funnels (data to 4 PM): Roll = 393 lever pulls > 272 rings bought > **59 placed**; Bird = 170 pulls > 70 bought > **13 put on a ring**. Players buy things, can't work out Build, see no progress and leave.
- New `autoPlace` (server): every bought ring goes on the nest (empty spot nearest the middle, else the shortest stack, else swaps out the weakest ring if better - that one goes back to the bag); every bought bird sits on the richest stack with no bird, else replaces the weakest bird if better. Build still lets players rearrange. Replaces v167's first-ring-only rule.
- Tested: 25 buys -> 25 rings on 9 stacks, bag empty; 41 buys on a full 36-ring nest -> better Leafs swapped out 5 Twigs (back in the bag). Selftest 140/140 (new: "bought rings + birds go on the nest by themselves").
- Other funnels (small): Shop opened 25 > tapped buy 12; Starter Pack opened 24 > tapped 1; 2x Cash tapped 34; Rebirth opened 51 > rebirthed 8. No completed Robux purchase step showing yet.
## 2026-10-04 (7:45 PM PT) - Build a Nest v167: fix the two biggest funnel leaks - PUBLISHED + verified by Claude
- Owner: "where is build a nest falling short? ... fix it" (the benchmark screenshot earlier was NOT Build a Nest). Onboarding funnel, data to Oct 4 3 PM, 305 users: Joined 305 > Collected 260 (-15%) > Lever 240 > Bought ring 215 > **Placed ring 121 (-44%)** > Bird on ring 110 > 3 rings 105 > Rolled bird 105 > **Bought bird 49 (-53%)** > First rebirth 7 (-86%, mostly before the $150K change + the rebirth-tip bug).
- **Leak 1 fix:** the FIRST ring you buy places itself in the middle of your nest (+ "Your Twig Ring is on your nest! It makes cash now."). Build -> ring -> glowing spot was 3 steps; the Build menu is now learned at the bird step (91% pass it).
- **Leak 2 fix:** Robin $3,000 -> $1,000 (new players roll it 1 in 3 and couldn't afford it); after the tutorial, players who never bought a bird get "Pull the bird lever!" then "Buy the <bird>! Birds make MORE cash!" pointing at the bird podium until they buy one.
- Tested the whole new-player path in Studio (auto-place, "Open the Build menu!" for the bird, bird hints, hint gone after buying). Selftest 139/139 (buy test updated: "the first ring you buy places itself in the middle").
- Retention/playtime on the Overview still empty (needs days of data).
## 2026-10-04 (5:50 PM PT) - Build a Nest v166: no flickering parts in any bird - PUBLISHED + verified by Claude
- Owner: "make sure all bird models and parts have no glitching parts into eachother". A scan of every bird's parts (faces in the same spot, same direction, different colour = z-fighting flicker) found 41 spots: every bird's eyes (0.01 out of the head side), beak tips on Toucan / Flamingo / Eagle / Parrot, the Owl's pupils, the Toucan's cheek, and the new Pigeon's neck bands. All moved/sized to >= 0.03 apart (invisible). Tilted parts checked by hand: the Peacock's 7 tail feathers shared one slice with alternating colours -> now staggered 0.035 front-to-back; the other tilted parts are single pieces.
- New selftest "bird models have no flickering faces" (scans all birds) -> 139/139.
- Prompt saved: [[Catch a Crab Screen Wipe Prompt]].
## 2026-10-04 (5:45 PM PT) - Build a Nest v165: diagonal black wipe after the loading screen - PUBLISHED + verified by Claude
- Owner: "after the loading screen finishes, it has a black screen wipe diagonally" ... "no i meant add it". The loading screen no longer fades: a near-black band tilted 25 degrees sweeps in from the left (0.35 s), covers the screen, the loading screen is removed behind it, then it sweeps off to the right (0.4 s) and shows the game. Sized from the screen so it always covers phones and PCs. Tested: loading done in 2.4 s, wipe seen, gui removed; slow-motion screenshot shows the slanted edge.
## 2026-10-04 (~5:00 PM PT) - Build a Nest v164: auto-ban false-positive check - PUBLISHED by Claude
- Owner: "make sure that regular players dont get false banned". Verified:
  - Only NestClient fires the Action remote (script_grep over the whole place); every request it sends is a handler, with the allowed argument types; the volume sliders send once on release; building sends one request per tap; Admin requests only come from the admin window (only admins have it).
  - Studio now records "would ban" for EVERYONE (admins too) and warns "[Nest] would ban: ...". Play-test: all 38 real request kinds with real arguments + a 12-taps-a-second burst for 2 s = 0 would-bans, no kick. 4 fake cheat requests (unknown "GiveMeCash", Collect over the remote, Place with a table, Quest with a string) = 4 would-bans. Live behaviour unchanged.
## 2026-10-04 (~4:56 PM PT) - Build a Nest v163: Cardinal + Pigeon (match the thumbnail) + auto-ban + security fixes - PUBLISHED by Claude
- **Thumbnail match** (owner's "1 in 2 Common vs 1 in 999,999 Secret"): the common bird is now a grey **Pigeon** (id stays "Sparrow" for saves; shiny green/purple neck band, dark wing bars, no tuft). New secret bird **Cardinal** (red, tall crest, black mask, Rarity "Secret", Boost 5000) with its own roll at exactly **1 in 999,999** (C.SecretPick now gives each secret its own Chance; Galaxy Bird stays 1 in 1,000,000). The server-wide "X rolled a ...!" message now shows the real odds; C.OneIn adds commas ("1 in 999,999"). Couldn't screenshot the models (Studio renders the 3D view black this session).
- **Auto-ban** (owner: "exploiters should be automatically banned"): `exploitBan` uses Roblox's Ban API (all servers, alt accounts, permanent; never in Studio, never an admin; logs ExploitBan). Triggers = only things the real client can NEVER send: unknown request names, Collect/BuyOffer/BuyBird over the remote, a non-admin Admin request, wrong argument TYPES (Place/Pickup/Code/Opened/Gift/Quest/Playtime/IndexClaim/Guide). Floods: 15 requests/s budget (extra dropped), 40+/s = kick (no ban - lag bursts).
- **Security review fixes** (roblox-reviewer, no free-cash/dupe/admin holes found): gamepass purchase now verified with UserOwnsGamePassAsync (a faked purchase signal could give a free pass); one gift lock per gifter (lock griefing); Offline x3 after the free claim pays 2x more, not 3x (was 4x total); Receipts keep a time and drop after 30 days; FriendJoins only keeps today.
- Selftest 138/138 (new: cardinal odds, Wet Pigeon, auto-ban on admin request, client requests all have handlers, ban types match the client, offline 2x).
## 2026-10-04 (4:43 PM PT) - Build a Nest v161: bug hunt fixes - PUBLISHED + verified by Claude
- Owner: "make sure there is no bugs ... so players dont leave" + follow the polish prompt. A roblox-reviewer agent audited all scripts; 3 real bugs, all verified + fixed:
  - **Saves could fail for the rest of the day:** claiming daily quest 2 or 3 before quest 1 left a gap in d.Quests.Got ({[2]=true}); DataStores can't save arrays with gaps. questsOf now always keeps 4 booleans. New selftest "claiming quest 2 first still saves (no gaps)" -> 133/133.
  - **"You can Rebirth!" tip never went away** until the player rebirthed: `local rebirthSeen` in tutorial() shadowed the global the REBIRTH tile sets. Now one global.
  - **Roll confirmation skipped the first ring of each rarity** (RANK kept the last ring per rarity). Now the first.
- Also checked: new-player tutorial on iPhone 14 with the new phone layout (all 4 part-2 spotlights line up, finishes to "Have fun!", Daily opens after); Error report = only network/asset errors; ProcessReceipt, session locks, remotes, admin locks, FirstDeal, fit(), weather tap, playtime 13/14 all fine per the review.
- Pace bot (perfect free player): first rebirth at 7.9 min with $150K (was 8.4 min at $250K - income ramps fast just before it).
## 2026-10-04 (~2:45 PM PT) - Build a Nest: Discord on the game page (Claude, owner asked)
- Social link (Creator Hub > Social links): Discord "Join the Swoozy Games Discord!" -> https://discord.gg/usnCCgAfu (owner's invite; lands in #rules; EXPIRES 2026-11-03).
- Replaced the same day with a never-expiring invite Nest Bot made (max_age 0) to 📜┃rules: **https://discord.gg/sqrGdq7cTc** (the owner's 2nd invite pXbaN3YQa also expired 2026-11-03). Use this one everywhere.
- Description: added "💬 Join our Discord for codes + event pings - link under Social Links below!" (Roblox only allows off-platform links as Social Links - a URL in the description gets hashed and can get the game flagged).
## 2026-10-04 (1:51 PM PT) - Build a Nest v160: cheaper first rebirth + new game description - PUBLISHED + verified by Claude
- Analytics review (owner: "look at everything (analytics) and improve"). Onboarding funnel (12 users, data to Oct 4 8 AM): 91.7% collect, 83% roll/buy/place, 75% bird on ring, 58% 3 rings, 42% buy a bird, **17% first rebirth (60% drop at the last step)**.
- **First rebirth $250K -> $150K** (C.RebirthCost(0)); rebirth 2+ unchanged ($1.5M, ...). Goal bar shows $150K. Selftest 132/132.
- **Game description** rewritten (owner OK): rolling rings + birds, weather + Rainbow mutations, Rainbow Sundays, Admin Abuse Saturdays, Rebirth Shop, quests/daily/playtime gifts, offline cash, Index + Golden Phoenix. Privacy still Public. Genre was already Simulation > Tycoon (the old public API just says "All"). "Exclude from recommendations" is off (good).
- Owner said no (for now) to uploading the Oct 3 thumbnails/video and to making fresh thumbnails.
## 2026-10-04 (1:31 PM PT) - Build a Nest v159: room to move on phones + tablets - PUBLISHED + verified by Claude
- Testers: "you can barely move without touching a button". Cause: Roblox's touch-anywhere-to-move area (TouchGui DynamicThumbstickFrame, left 40% of the screen from 1/3 down) had the lower tile rows + Starter Pack in it.
- On every touch screen the move area now starts 55% down (bottom 45% of the left side, where thumbs rest); the 2 x 3 tile column (same layout as PC) sits under Roblox's top bar and is scaled to end just above it. Re-applied whenever Roblox resets it (screen size change / turning the phone) and when the HUD resizes.
- Measured: no button inside the move area on iPhone 14 (tiles 43 px), iPhone 16 Pro Max (51 px), iPad (77 px). PC unchanged. Selftest 132/132.
## 2026-10-04 (12:41 PM PT) - Build a Nest v158: loading screen wallpaper visible again - PUBLISHED + verified by Claude
- Owner: "you can barely even see the loading screen background icons, dont make it that dark". Wallpaper ImageTransparency 0.9 -> 0.6, black shade 0.25 -> 0.5 (about 8% -> 20% visible); still the slow 16 px/s drift.
## 2026-10-04 (11:48 AM PT) - Build a Nest v157: phone HUD = the PC layout, smaller - PUBLISHED + verified by Claude
- Owner (reference "BN ref - mobile HUD same layout smaller"): "mobile ui is the same layout, but its just made smaller to fit the screen's layout". Short phones now use the PC 2 x 3 tile column on the left (SHOP/REBIRTH, INDEX/CODES, SETTINGS/HOME) instead of the 3 x 2 top-left block; it is scaled so the 3 rows fill the space between Roblox's top bar and the thumbstick (scale ~0.5 on iPhone 14 / 16 Pro Max). The Starter Pack sits beside the top row. iPad / PC unchanged. Selftest 132/132.
## 2026-10-04 (11:23 AM PT) - Build a Nest v156: device test fixes - PUBLISHED + verified by Claude
- Device round (iPhone 14, iPhone 16 Pro Max, iPad 9th gen, PC 1080p) of everything new since v152.
- **First-rebirth deal card:** owner "feels crowded" (iPhone screenshot). Now sized to the screen (min of 52% height / 42% width, so it sits between the HUD tile columns on phones), the screen behind dims like a menu, a tap on the dim closes it, it waits until no other window is open (it stacked on top of Daily Rewards on the 16 Pro Max), and opening any window closes it.
- **Weather tile -> shop scroll** went too far on phones (the WEATHER row was cut off): CanvasPosition is in on-screen (scaled) pixels, so the v152 divide-by-UIScale was wrong (only right on PC where the scale is ~1).
- Checked OK on all 4: 14 playtime gift cards (scrolls), What's New Update 2, shop WEATHER cards. Selftest 132/132 in a fresh session.
## 2026-10-04 (~11:05 AM PT) - Discord: Anime Awakening channels like Build A Nest (Claude, owner "yeah do all that")
- New read-only channels (members can't post, Nest Bot can), ids in `.tools/discord_ids.json`: ℹ️┃aa-info (game icon, PLAY NOW link, how to play, channel list), 📢┃aa-updates (Saturday update v534 notes), 🎟️┃aa-codes (REBIRTH1 = 2 Power Boosts, STAGE6 = 3 Power Boosts).
- Merged 💬┃aa-discussion into 👋┃aa-general: aa-discussion had 0 messages, so it was deleted (nothing lost); aa-general topic now covers strategy talk.
- Order: info, updates, codes, general, feedback, suggestions, bug reports.
- Posts are NOT pinned: Nest Bot's role has no Pin Messages permission (403) and can't grant itself one.
## 2026-10-04 (~10:55 AM PT) - Discord: Rainbow Sunday post + Anime Awakening category tidied (Claude, owner asked)
- #bn-updates: "UPDATE 2 - RAINBOW SUNDAYS!" embed (no pings).
- Owner: "improve the anime awakening part of the discord". Renamed to match Build A Nest's style + added topics. Old names (for undo): category "+1 Anime Awakening" -> "+1 Anime Awakening 👊"; general -> 👋┃aa-general; 💬discussion -> 💬┃aa-discussion; 📢feedback -> 📣┃aa-feedback; 💡suggestions -> 💡┃aa-suggestions; 🐛bug-reports -> 🐛┃aa-bug-reports. No channels created or deleted.
- Funnels check: all 11 funnels (Onboarding + Roll, Bird, Rebirth, Chest, Codes, Shop, Starter, OfflineX3, Gift, Boost) show on Creator Hub > Analytics > Funnels. Onboarding (data to Oct 4 6 AM): 12 users, 16.67% reach step 10 (First Rebirth) - the biggest drop is first rebirth.
## 2026-10-04 (10:45 AM PT) - Build a Nest v155: Rainbow Sunday + "Update 2" news - PUBLISHED + verified by Claude
- **Rainbow Sunday** (playtest report "weekend weather"): on Sundays (UTC) the :00 weather each hour is always a Rainbow (5x mutation). The weather tile tip says "Rainbow Sunday: a Rainbow every hour!". C.RainbowSunday(t) in NestConfig; selftest 132 pass (new check).
- **What's New = UPDATE 2** (was still Update 1): Weather + bird mutations, Rainbow Sundays, Daily quests + Index prizes, Playtime gifts up to 2 hours. NewsVersion 2, so returning players see it once.
## 2026-10-04 (10:24 AM PT) - Build a Nest v154: first-buy offer, 2 h playtime gifts, daily reminder notifications - PUBLISHED + verified by Claude
- **First cheap buy:** right after a player's FIRST rebirth, a small "NICE FIRST REBIRTH!" card shows today's Daily Deal (same 15 R$ product + real timer as the shop card; not shown if already bought today). "No thanks" closes it. No new product needed.
- **Playtime gifts 13 + 14:** 90 min = 2x Luck 20 min, 120 min = 60 min of your cash (min $25K). Added after the Toucan so it stays gift 12. Fixed: the 60-min card's timer crashed for players who already had the Toucan (repeat reward has no `At`), so CLAIM showed too early.
- **Phone notifications:** notification string "Daily reward ready" (asset 9bd40f4b-af6f-aa4c-9fe3-b9fd1bd4f60b, Creator Hub > Engagement > Notifications): "Your daily reward is ready! Come back to your nest to claim it." Official Roblox "Open Cloud" package (asset 16584168800) in ServerScriptService.OpenCloud. On leave, the server queues the player in MemoryStore sorted map "NestDailyRemind" for the next UTC day (>= 20 h later); running live servers send due ones every ~1 min. Roblox's own opt-in prompt shows 2.5 s after a daily claim (13+, max once per 30 days). Live only - never runs in Studio. Only sends while some live server is running.
- Selftest 131 pass; popup + 14 gift cards checked on PC in Studio.
## 2026-10-04 (10:16 AM PT) - Build a Nest v152: tap the weather tile to buy weather - PUBLISHED + verified by Claude
- Playtest report suggestion 4: tapping / clicking the weather icon (bottom right, shown during weather) opens the Exclusive Shop scrolled to the WEATHER cards; its tip now ends "Tap to start one yourself." Swipes across it don't count. Tested on PC in Studio; selftest 131 pass.
## 2026-10-04 (~04:30 UTC) - Build a Nest: code review polish - PUBLISHED by Claude
- Buttons work with gamepad / keyboard again (tapConnect keeps an Activated path for non-mouse/touch presses; swipes are still ignored). Slow taps up to 1.5 s count (was 0.5).
- Gifting: the "someone is already gifting this" lock now clears when the buyer cancels the prompt, gets the gift delivered, or leaves (before it blocked for 60 s). New selftest "a cancelled gift frees its lock" - 131 checks pass.
- Placement ghost follows only the finger that started on the world (not the thumbstick finger); the hidden glowing spot can't flash back on.
- Tutorial step cooldown 0.05 s so quick steps aren't dropped.
- Checked: SHOP / backdrop clicks open + close windows on PC.
## 2026-10-04 (~04:00 UTC) - Build a Nest: clearer placement preview - PUBLISHED by Claude
- Owner: "this yellow bright thing makes it hard to see what birds you place". The glowing spot under the preview hides while you point at it; all spots are dimmer (Transparency 0.45 -> 0.6); the ghost is more solid (0.55 -> 0.3).
## 2026-10-04 (~03:50 UTC) - Build a Nest: placement preview - PUBLISHED by Claude
- Playtester silo: "there should be preview for grid placement". In Build mode a see-through ghost of the selected ring/bird shows on the spot under the mouse (PC) or under your finger while it's down (touch), at the real height on top of the stack; it moves up after you place and clears when you point away. Folder workspace.PlaceGhost, 30 Hz raycast, rebuilt only when the spot/stack/selection changes.
- Studio has drawn the 3D world black since the crash (screen_capture), so the ghost was checked by part count/position, not by picture.
## 2026-10-04 (~03:35 UTC) - Build a Nest: tutorial part 2 got stuck - fixed, PUBLISHED by Claude
- Owner: "now theres no have fun pop up and the tutorial doesn't continue". Collecting / buying a ring during PART 1 called GUIDE_ADVANCE, the server (correctly) refused because part 1 wasn't done, but the client remembered the step as sent and never re-sent it -> part 2 stuck at "Collect your cash again", no "Have fun!". Now the client only sends the step right after the server's Guide value, only after part 1, and re-sends after 2 s if it didn't take. Tested a real new-player path (collect + buy in part 1): part 2 runs to the end and "Have fun!" shows.
## 2026-10-04 (~03:25 UTC) - Build a Nest: tutorial end fixes - PUBLISHED by Claude
- "Have fun!" + confetti moved from the end of tutorial part 1 to the end of part 2 (it said have fun, then "Collect your cash again!").
- Auto Collect owners skip the "Collect your cash again" step (they have nothing to collect).
- Analytics check: 10 recurring funnels, 10-step onboarding funnel, 26 custom events, economy events all fire with no errors (Studio run). Creator Hub numbers need the owner to sign in to the built-in browser.
## 2026-10-04 (~03:10 UTC) - Build a Nest: red "!" badges + calmer loading screen - PUBLISHED by Claude
- Owner: the UPGRADE! tag on REBIRTH is back to the red icon-pack "!" (top-left; % top-right), and the REBIRTH SHOP button gets a red "!" too when an upgrade is affordable.
- Playtester suli: the loading screen's wall of identical birds was "overstimulating". The tiled icon wall is now 90% transparent under a darker shade and drifts slowly (16 px/s, was 50); the big icon and the filling birds stay.
## 2026-10-04 (~03:00 UTC) - Build a Nest: first playtester fixes - PUBLISHED by Claude (publish sent; version not verified - browser signed out)
Playtester suli (iPhone 16 Pro Max): chest + daily menus close when swiping; tutorial too short; UIs too small and unorganized.
- **Swipes are no longer taps:** tapConnect only fires when the finger goes down and up without moving (>14 px = swipe). Window bodies are Active, so touches inside a menu never reach the dark background (which closes the menu).
- **Tutorial part 2** (d.Guide 0-5, attribute "Guide"): after the first bird - collect your cash again, roll a better ring, open your Index, get your Daily reward (skipped if not ready), "Fill this to Rebirth" (6 s). Each step moves on when you do it. Old players skip it. Analytics custom event "GuideDone".
- **Phone HUD bigger + organized:** touch screens under 600 px tall scale with min(w/1250, h/700) (was w/1500, h/860, so phones sat at the 0.5 minimum and the left tiles at 0.37). On those phones the six tiles form a 3x2 block in the top-left under Roblox's menu, Starter Pack beside it. ADMIN keeps a 12 px gap from Roblox's buttons. Tested on the iPhone 16 Pro Max preset, iPhone 14, PC (unchanged).
- Selftest 130/130.
- **Privacy is now Public** - changed by the owner (Claude never changes privacy).

## 2026-10-04 (02:28 UTC) - Build a Nest: tutorial arrow + rebirth spotlight - PUBLISHED by Claude (v141, still Private)
- Tutorial arrow (icon pack Downgrade, tip leans right in the file) rotated 22 deg so it points straight down at its target (14 = still right, 34 = left).
- Rebirth window: when you can rebirth, the screen goes dark except REBIRTH! with a solid gold box - same look as the tutorial spotlight (frames in NestWindows above the window, follow the button every frame, removed when the window closes).
- Privacy: **Private**.

## 2026-10-04 (02:21 UTC) - Build a Nest: pre-playtest polish - PUBLISHED by Claude (v140, still Private)
- Rebirth window: progress bar + REBIRTH! button at the TOP (phones saw only the top) and a pulsing gold tutorial-style box around REBIRTH! when you can. Rebirth tile: the bare "!" is now a green "UPGRADE!" tag (Rebirth Shop upgrade affordable), top-left corner.
- 2x Cash tile: the rays/bills stay behind the cash icon and text.
- Weather particles cover 220x220 studs around the camera (looked local before), heavier rain/snow; 55% on phones.
- No message when you buy a bird.
- Chat: rainbow lines ONLY for gamepass buys and gamepass gifts ("Bla gifted VIP!"). No admin events/messages, dev products or free items in chat.
- Gifts: buyer sees the THANK YOU card ("You gifted B13 VIP!"); receiver sees "A GIFT!" card ("Bla gifted you VIP!") + confetti. A pass can't be gifted to someone who owns it (was already checked), and now only one person at a time can be gifting the same pass to the same player (60 s lock) so nobody pays twice.
- Plot avatar signs: dark rounded frame (no orange square); any sign within 70 studs of your camera hides (tall nests).
- Build: tap ANY ring of a stack to place on top of it (no zooming out).
- Performance: closed windows drop their contents (their 30 Hz animations stopped running hidden). PC with heavy rain ~240 FPS.
- Selftest 129/129. Checked PC, iPhone 14, iPad. Privacy: **Private**.

## 2026-10-04 (01:54 UTC) - Build a Nest: final polish, security, rebirth rings - PUBLISHED by Claude (v138, still Private)
Owner: "Basically the final stretch so make it good".
- **Cash board** (ref "BN ref - big earnings board"): a big framed board (posts, brown frame, studded panel) behind each Collect pad: "Nest Cash" + (step on the pad) + the cash waiting + "+$X per second". Numbers only on your own plot.
- **HUD:** rebirth % bigger, white with black outline, poking out of the tile. DAILY + GIFT moved down. 2x Cash tile has turning rays + falling golden bills. Bigger Robux icons. Icon pack Calendar (1st Outline 256px, 134259073619632), Plus (friend tile) and Downgrade arrow (tutorial pointer, 137365247454866).
- **Playtime cards:** faint studs now visible (tile() put the studs under the card when the card had a higher ZIndex - fixed for every card, incl. the Admin panel), grow on hover, the 2x Cash titles lift one after another left to right (no pulse). No confetti for playtime gifts or quests.
- **Lever sounds:** the newest roll owns the roll sounds, so two levers never play over each other.
- **3 rebirth rings:** Starlight (Godly, rebirth 5, $9B / $24M/s), Aurora (Transcendent, rebirth 10, $54B / $115M/s), Void (Infinite, rebirth 15, $320B / $550M/s). Index shows "Rebirth 5+" until then. Index total now 63.
- **Security:** admin powers need BOTH `C.IsAdmin` and a server-only `SERVER_ADMINS` list (owner + B13); denied tries are logged (custom event "AdminDenied"). Selftest: a non-admin firing every admin command changes nothing. 2,464 junk remote calls (wrong types, NaN, huge/negative numbers, fake ids, unknown actions) changed nothing and caused no errors. Place scan: only the 4 game scripts, no require(id)/loadstring/getfenv backdoors. **Allow HTTP Requests turned OFF** (not needed; was left on).
- **Found + fixed: Studio admin tests reached LIVE servers.** MemoryStore/MessagingService are shared with live, and a Studio "3x Luck" (335 min left) was saved in the live NestAdmin store. Cleared; Studio now uses NestAdmin_Studio / NestBuys_Studio.
- Selftest 129/129. Privacy: **Private**.

## 2026-10-04 (01:50 UTC) - Vault: Roblox Wiki (571 notes)
- Owner: "i want the obsidian vault graph view to be a lot of nodes ... MASSIVE in nodes and look really good". New folder `Roblox Wiki/` with 10 areas (Luau, Engine Services, Networking and Security, Building and Physics, UI and Interface, Monetization and Economy, Analytics and Growth, Game Design, Studio and Tooling, Policy and Safety): 571 short atomic notes, ~5,900 wikilinks, shared anchor notes that cross-link the areas, linked from Roblox Dev Index and [[Build a Nest]]. Graph view: one colour per area (`.obsidian/graph.json`), tighter link distance. Vault total ~780 notes.
- Numbers that change (DevEx rate, quotas, UGC fees) are marked "about" in the notes - check the docs before relying on them.

## 2026-10-04 (01:28 UTC) - Build a Nest: readable menus on phones - PUBLISHED by Claude (v136, still Private)
- Owner: Index "hard to see", "make sure all menus are readable", "top bars are blocked by roblox top menu". Windows no longer shrink with the HUD on short screens: they keep ~90% of the screen width (scale up to 1.1) and get shorter instead (lists scroll), placed in the space BELOW Roblox's top bar (+ room for the header icon). The open animation pops to that size ("Fit" attribute). Checked on iPhone 14: Index, Shop, Starter Pack, Daily (+quests), Settings, Playtime, Rebirth. PC unchanged.
- Privacy: **Private**.

## 2026-10-04 (01:22 UTC) - Build a Nest: playtest + bug audit fixes, DAILY QUESTS - PUBLISHED by Claude (v134, still Private)
Owner: "playtest and do a bunch of bug testing and fixing and make suggestions". Creator Hub analytics: no data yet (private game). Report: [[Playtest Report 2026-10-04]].
- **Bug: Golden Phoenix bird had the same id as the Phoenix Ring** - placing the ring could fail or perch the bird. Bird renamed `GoldenPhoenix` (+ save migration).
- **Bug: paid weather could be lost** when someone bought a different weather (or during an admin weather). Now: same weather = +3 min; different weather waits in a queue and starts right after ("Your Rain starts right after the weather that's on now!").
- **Bug: rejoining farmed the "exclusive" Toucan** every 60 min. Toucan is once; later 60-min gifts give 20 min of cash (`C.PlaytimeReward`, `d.ToucanGot`).
- **Bug: save() reported success when another server held the lock** -> a purchase could be granted but not saved. Now returns false (ProcessReceipt retries).
- **Bug: storm lightning flash could leave the screen dark** after a storm ended. Fixed.
- **Collect only at your pad** (the remote could be fired from anywhere, skipping what Auto Collect sells). Per-player table leaks fixed. Money text past trillions: Qa / Qi / 1.23e21.
- **NEW Daily Quests** (in the DAILY window, "!" on DAILY when one is ready): 3 a day from Roll rings / Roll birds / Buy rings / Place rings / Catch a mutation / Play 15 min. Each = 10 min of cash; all 3 = +1 Rebirth Token + 2x Luck 10 min. Analytics custom event "QuestClaimed".
- **Client hit Roblox's 200,000-char script limit**: install `NestClient.min.luau` (made by `strip_comments.py`, whole-line comments removed); the vault file keeps the comments.
- Selftest 127/127 (new: Phoenix ids, weather queue, Toucan once, big money text, 4 quest checks). Pace bot (perfect free player): rebirth 1 at 8.4 min, 3 at 12.4, 6 at 18.0, 9 at 22.8 min, tier 14/15 at 20 min. Privacy: **Private**.

## 2026-10-04 (00:52 UTC) - Build a Nest: second admin B13 - PUBLISHED by Claude (v133, still Private)
- Owner: add user 352164159 to the admin panel, name "B13", their avatar. New `C.Admins = {[3744109040] = true, [352164159] = "B13"}` + `C.IsAdmin` / `C.AdminName`: the ADMIN button, the Admin panel and the server check all use it. B13's global messages show their own avatar and "B13:". Same powers as the owner (messages, events, cash rain, free items, weather, stop).
- Selftest 119/119 (new: admins check). Privacy: **Private** (B13 can only join while the game is private if they have access, e.g. group role / collaborator).

## 2026-10-04 (00:49 UTC) - Build a Nest: weather dev products created - PUBLISHED by Claude (v132, still Private)
- Owner: "create the weather products for me". Claude created them on the dashboard (for sale, managed pricing OFF, icons = the weather icons): Rain Weather 19 R$ (3716348143), Snow Weather 29 R$ (3716348310), Thunderstorm Weather 49 R$ (3716348366), Rainbow Weather 99 R$ (3716348434). Ids set in `C.Robux.Weather*` - the shop WEATHER section is now live. (Owner's Plus account sees 18/27/45/90.)
- Selftest 118/118. Privacy: **Private**.

## 2026-10-04 (00:41 UTC) - Build a Nest: Royal Pack banner + weather row fixes - PUBLISHED by Claude (v131, still Private)
- Royal Nest Pack banner: the turning rays now sit behind the cash only (they covered the Royal Ring); ring icons 72 -> 96 px to fill the space.
- Shop WEATHER cards centred (UIListLayout) - there was more space right of Rainbow than left of Rain.
- Price breakdown written to [[Robux Prices]]. Privacy: **Private**.

## 2026-10-04 (00:37 UTC) - Build a Nest: bigger NEXT GOAL bar + ADMIN button - PUBLISHED by Claude (v130, still Private)
- Owner: "goal bar and admin abuse things look too small". The top row was sized to fit inside Roblox's 58 px top bar (x0.94). Now it scales with the HUD x1.25 (PC x1.3, iPad x0.9, phones x0.85 minimum) and may hang a little below the top bar; top-aligned, ADMIN's middle lines up with the bar. Still centred on the screen (PC + iPad exact).
- Selftest 118/118. Privacy: **Private**.

## 2026-10-04 (00:33 UTC) - Build a Nest: icon-pack "!" badges, rebirth % uncovered, top row centred - PUBLISHED by Claude (v129, still Private)
Ref: Reference Images "BN - top row not centered".
- **"!" badges** (DAILY, GIFT, REBIRTH) are now the icon pack's red Exclamation Mark (1st Outline, asset 86516311827566), gently wiggling - global `alertBadge(parent, anchor, pos, z)`.
- **REBIRTH "!" moved to the top-LEFT corner** - it covered the rebirth % (top-right).
- **NEXT GOAL centred on the screen** (it was centred in the free top-bar area, which starts after Roblox's buttons, so it sat right of centre). ADMIN sits just left of it. On small phones the row shrinks (not below 0.7) to stay centred; players are exactly centred on PC, iPad and iPhone 14 - only the owner's phone view is ~60 px right because ADMIN needs the room.
- Selftest 118/118. Privacy: **Private**.

## 2026-10-04 (00:25 UTC) - Build a Nest: CONTENT UPDATE (endless rebirths, Rebirth Shop, Index milestones + mutations) + weather fixes - PUBLISHED by Claude (v127, still Private)
Owner: "fix rain drops being sideways. make rainbow thicker and look better. rainbow effects should move sequentially so its clean. Do whatever you think is good for our game (dont do trading)". Built items 1 + 5 of Content Plan 2026-10-04.
- **Endless rebirths:** no more "plot is as big as it gets" after 3 - rebirth up to 50. The plot stays 6x6, but every rebirth still gives +x0.5 cash, +2 build height (max 16) and **Rebirth Tokens** (rebirth n gives n tokens). Price after the 3rd grows x4 a time (was x6). Rebirth window shows "Plot size MAX", "+N Rebirth Tokens" and a REBIRTH SHOP button. Old players get the tokens for the rebirths they already did.
- **Rebirth Shop** (window "Upgrades"): Golden Beak +10% cash/level (10), Lucky Feather +10% luck/level (10), Cozy Nest +1 h offline cash/level (8), Storm Chaser +10% mutation chance/level (10). Level L+1 costs L+1 tokens (all maxed = 201 tokens, about rebirth 20). Red "!" on REBIRTH when you can afford one.
- **Index milestones:** the Index now counts every ring (15), bird (9) and every bird's 4 weather mutations (36) = 60. "INDEX 15%" bar + 5 reward cards: 10% 1 token, 25% 3 tokens, 50% **Golden nest rim**, 75% 10 tokens, 100% **Golden Phoenix** (new exclusive bird, golden Firebird, +1500%). New MUTATIONS section: one row per bird with a chip per mutation (caught = its colour, Rainbow in rainbow letters).
- **Rain** falls straight down (the streaks were sideways). **Rainbow arc** much thicker, bands touch, soft fade into the ground. **Rainbow birds** = one smooth gradient that flows through the colours (no more jumpy neighbouring parts); icons match.
- Tests: selftest 118/118 (new: endless rebirth + height cap, shop costs, no tokens no upgrade, Golden Beak +20%, Cozy Nest offline hours, milestone waits, 10% once, 100% Phoenix). Played: rebirth 1->4 in Studio (10 tokens), Rebirth window + Shop, Index with milestones + mutations, rain + rainbow looks. Privacy: **Private**.
- Studio test hooks: client BindableFunction `PlayerGui.NestTestOpen:Invoke(panelName)` (Studio only); NestTest "givebird" marks mutations seen.

## 2026-10-04 (00:14 UTC) - Build a Nest: weather looks + products, nicer mutations, playtime text, two-tone rim - PUBLISHED by Claude (v125, still Private)
- **Weather changes the world:** each weather tweens the atmosphere, clouds and light on the client (the server keeps owning day/night Ambient): Rain grey haze + heavy clouds, Snow bright white haze, Thunderstorm dark blue-grey + lightning flashes, Rainbow sunny and clear with glare. Back to the place's own look after.
- **Mutated birds look much nicer:** the whole bird changes - Wet darker/bluish with dripping water, Frozen icy blue with an ice cap + frost sparkles, Shocked yellowish with crackling sparks around it and a flickering yellow glow, **Rainbow literally rainbow** (colour bands that keep cycling) with rainbow sparkles. The floating drops / halo parts are gone.
- **Rainbow text** like the VIP tag for Rainbow birds: the RAINBOW tag in the inventory, the bird's name in the hover box, the Rainbow card in the shop, the exclusive Toucan card. (Global `rainbowText(label)`; the VIP loop animates every gradient tagged "RainbowText".)
- **Balanced chances (Claude):** weathers Rain 45 / Snow 30 / Storm 17 / Rainbow 8 (4 an hour). Chance ONE bird on your nest mutates during one whole weather: Wet 25%, Frozen 15%, Shocked 8%, Rainbow 5% (per-tick chance worked out from it). A 9-bird nest: ~2 Wet birds per rain, a Rainbow bird about every 2-3 hours.
- **Weather products (owner: "good product idea"):** shop section WEATHER - Rain 19, Snow 29, Thunderstorm 49, Rainbow 99 R$: that weather in your server for 3 min (buy again = +3 min), starts at once, everyone sees "Bla started SNOW!". **Not on the dashboard yet** - Claude's attempt to create them was blocked by the safety check; Ids are 0 (Studio gives them free, the live shop hides the section until the Ids are set).
- **Playtime gifts use a purple gift** (GIFT tile + window header now purple) so they never look like the Starter Pack's green/orange gift.
- **Playtime card text by type:** cash = green with a shine sweeping across, 2x Cash = gold and pulsing, 2x Luck = green waves, birds = their rarity colour with a matching outline, the exclusive Toucan = rainbow.
- **Nest rim: light and dark brown in turn** (the raised segments are the dark ones - still no flicker).
- Tests: selftest 110/110 (new: weather product starts + extends, chance maths). Played: Storm / Rainbow / Snow looks, Snow bought in the shop, rainbow + shocked + frozen birds close up, playtime window. Privacy: **Private**.

## 2026-10-04 (00:02 UTC) - Build a Nest: WEATHER + mutations, Playtime Rewards window, top bar row, polish - PUBLISHED by Claude (v123, still Private)
Refs: Reference Images "BN - goal bar fill sticks out at start", "BN - goal bar should move up beside ADMIN", "BN - stack info box off style", "BN - roll prompt shows while rolling", playtime ref `2026-09-26 ref 035`.
- **Weather events (like Grow a Garden):** every 15 min a 3 min weather in every server (same clock for all, `C.WeatherAt`): Rain 50% / Snow 25% / Thunderstorm 17% / Rainbow 8%. Birds SITTING ON YOUR NEST can catch the mutation (every 5 s per bird: Rain 2.5%, Snow 2%, Storm 1.5%, Rainbow 0.8%): **Wet x1.5, Frozen x2, Shocked x3, Rainbow x5** boost. Only ever upgrades (a Rainbow bird never turns Wet). A mutated bird is its own item ("Sparrow:Wet") - it keeps the mutation in your backpack, in Equip Best, everywhere.
- Weather shows: a tile in the bottom-right boost row (icon, time left, name; hover/tap says what it does), rain / snow particles around the camera, storm lightning flashes, a big rainbow arc in the sky, a soft colour tint, a big "RAIN!" message and a toast when one of your birds mutates.
- Mutation looks on the bird: Wet = rain drops, Frozen = ice cap + icicles, Shocked = yellow lightning bolts, Rainbow = a rainbow halo. Inventory tiles show a coloured tag (RAINBOW / SHOCKED...).
- Admin panel: new WEATHER row - start Rain / Snow / Storm / Rainbow in every server for 3 min. "Stop all events" ends it.
- **Playtime Rewards window** (owner ref): 12 gifts in one visit at 2, 5, 8, 12, 15, 20, 25, 30, 40, 45, 50, 60 min - cash, 2x Cash, **2x Luck** (new personal luck boost), Robin, Blue Jay and the exclusive **Toucan** at 60 min. Claim any ready one; CLAIMED / countdown on each card. The GIFT tile opens the window (no more tap-to-claim).
- **NEXT GOAL bar + ADMIN moved up into Roblox's top bar row** (a ScreenGui with `ScreenInsets = TopbarSafeInsets`, scaled to the bar's height) - uses the empty space; fits PC, iPhone 14, iPad. The green fill is now clipped to the bar's round ends (it stuck out at the start).
- **Stack info box** ("1 Ring +$20/s") now in the house window style: green gradient header "THIS STACK MAKES" with the shine, dark glass body with studs.
- **"Roll!" prompt hides while your roll spins** (comes back when it lands).
- **VIP tag** above VIP players: "~ VIP ~" (rainbow, tildes on each end).
- Tests: selftest 108/108 (new: any-order playtime claims, gift once, Toucan + luck gift, mutation lookup, weather schedule, mutate only upward, mutation kept in backpack + can be placed back). Played: a real Wet Sparrow mutation during rain, a real scheduled Rainbow event, roll prompt hidden 1.5 s during the spin. Checked PC, iPhone 14, iPad. Privacy: **Private**.

## 2026-10-03 (23:45 UTC) - Build a Nest: tutorial highlight back on its button - PUBLISHED by Claude (v121, still Private)
Ref: Reference Images "BN - tutorial highlight below Build button".
- The gold tutorial box (and the shaded spotlight) sat ~58px below the Build button, the ring tile and the bird tile. Cause: v120 moved NestHUD inside the safe area (`IgnoreGuiInset = false`) but `spotlight()` and `showItemTip()` still added `GuiService:GetGuiInset()`. Both now measure from the HUD root's own corner (`AbsolutePosition - root.AbsolutePosition`).
- Checked: PC (Build button off by 1px = the 8px padding, ring tile 2px) and iPhone 14 (ring tile 1.5px). Selftest 101/101.

## 2026-10-03 (23:45 UTC) - Vault: graphify graph updated
- 17 changed notes re-extracted (3 agents, ~341K tokens), merged: 1,032 ideas, 1,696 links, 96 topic groups (was 720 / 1,123 / 61). New groups include Phone and Touch UI Rules, Shop Card Style, Roll Station Design, Discord and Patch Notes, Ads Manager. graph.html + GRAPH_REPORT.md rebuilt. Today's fixes are findable (e.g. `graphify query "bird glitch streaming"`).

## 2026-10-03 (23:32 UTC) - Build a Nest: owner polish (bird glitch, rim, popups, phone top bar, TALLEST NEST) - PUBLISHED by Claude (v120, still Private)
Refs: Reference Images "BN - bird bought big popup", "BN - birds glitching on tall stacks", "BN - nest rim not clean", "BN - Saturday label above x2 luck", "BN - phone starter pack under Roblox top bar".
- **Bird models glitching after adding a ring:** the place has StreamingEnabled, so a rebuilt bird's parts could arrive one by one and the client's bob/flap recorded a half-built bird. Bird + stack models are now `ModelStreamingMode = Atomic` (sent whole), and the client only animates a bird once all its parts arrived (attribute "Parts").
- **Nest rim cleaner:** one colour (was two alternating), more even segments (16 + 6 x grid size), small overlap; every other segment 0.06 taller/deeper (no flicker, looks even).
- **No big popup on a bird buy** - just a small message "Got a Blue Jay! Put it on a ring in Build." (no confetti).
- **"Saturday!" label removed** above x2 Luck. Hover (PC) / tap (touch, hides after 3 s) on any active boost shows a small box saying where it comes from (2x Luck Saturday / Admin event / Server Luck / 2x Cash / night). Scales on phones.
- **Phone: HUD was under Roblox's top bar** (Starter Pack + ADMIN under the Roblox menu buttons). NestHUD now `IgnoreGuiInset = false` + `ScreenInsets = CoreUISafeInsets`; left column a bit smaller on short phones so it clears the thumbstick.
- **Leaderboard "TOP NEST" -> "TALLEST NEST"** (owner pick; a tester didn't know what it was), values "2.6 studs".
- Selftest 101/101. Checked on iPhone 14 + PC 1080p.

## 2026-10-03 (23:07 UTC) - Build a Nest: slower ring climb (best +1) - PUBLISHED by Claude (v117, still Private)
- Owner picked "rolls reach best +1": ring and bird levers roll your best -2 .. +1 (was +2). Same start.
- Free-player bot (perfect, non-stop, Saturday 2x luck): tier 7 at 8 min (was tier 10), rebirth 1 at 7.5 min, 2 at 8.8 min, 3 at 11 min, tier 14 at 14.6 min (was everything by ~11 min). Real players (walking, looking) are slower. If still too fast: next lever is steeper rebirth cost (6^n -> 10^n). Selftest 101/101.

## 2026-10-03 (23:05 UTC) - Build a Nest: deep playtest fixes + EQUIP BEST - PUBLISHED by Claude (v116, still Private)
Played as a new player many times (scripted sessions up to 12 min, free player = no passes, plus the real taps on PC + iPhone 14).
- **Bug: Index reward snowballed** - it paid minutes of your cash/s, so new birds paid $705K / $1.06M and the first rebirth came at 3 min. Now it pays **25% of the item's price** (secret/free items: 10 min of cash), min $250.
- **Bug: soft-lock** - a new player could spend the $300 start cash on birds with no ring and earn $0 forever. Birds can't be bought before your first ring ("Get a ring first - birds sit on rings!").
- **Bug: bird lever had no reach check** (ring lever did) - both now need you near your own lever.
- **Bug: full nest = stuck** - better rings/birds sat in the bag because every stack was full / every perch taken. Placing a better ring on a full stack now swaps out its weakest ring; a better bird swaps the one sitting there (worse ones are refused).
- **New: EQUIP BEST button** (Build menu, next to PICKUP): one tap puts your best rings round the whole nest (strongest at the bottom) and your best birds on the strongest stacks; nothing is lost; can finish the tutorial. Custom event "EquipBest".
- ADMIN button now shrinks with the HUD on phones (it covered the top left).
- Selftest 101/101 (+ Index never snowballs, no birds before a ring, better bird swaps / worse refused, equip best keeps everything + best bird on best stack). Studio test switch NestTest "nopass" (play as a free player).
- **Open for the owner: pace.** Free player (Saturday 2x luck): first rebirth ~7.4 min, rebirth 2 at ~8.8 min, ring tier 8->10 in 20 s. Cause: rebirth keeps the whole nest, and the roll pool reaches your best ring +2.

## 2026-10-03 (22:08 UTC) - Discord: automatic Admin Abuse Saturday reminders
- `.tools/discord_admin_abuse.py` + Windows Task Scheduler task "NestBot Admin Abuse Saturday" (every Saturday, every 30 min, pythonw, no AI needed). Works in UTC: 17:00-17:59 UTC posts "STARTS IN 1 HOUR" and 18:00-18:59 UTC posts "IS LIVE" in #admin-abuse, each pinging @Event Ping, each once per Saturday (state file), with Discord timestamps in every reader's own time. Log: `.tools/discord_admin_abuse.log`. Dry-tested on a fake Saturday. Needs the PC on (and logged in) on Saturday mornings US time.
- If C.AbuseHourUTC changes in NestConfig, change HOUR in the script too.

## 2026-10-03 (22:02 UTC) - Discord: owner on top of the member list
- New hoisted role "Owner 👑" (pink) for the server owner (areyouslo1); "Co-Owner ★" recreated so it sorts just below (same position -> older role id sorts higher; the bot can't move roles next to its own). bentley_3 re-given Co-Owner. Member list now: Owner 👑, then Co-Owner ★, then everyone else.

## 2026-10-03 (21:58 UTC) - Discord: Co-Owner role
- New role "Co-Owner ★" (gold, shown separately in the member list), given to bentley_3 (id 1534766721464926318). Has the bot's own permissions (manage channels/roles, send, embed...) - the bot can't give more. Owner: drag it up under Owners ★ and add Administrator if wanted (Server Settings > Roles).

## 2026-10-03 (21:55 UTC) - Discord: Build A Nest section styled and filled
- Emoji channel names (🐦┃bn-info, 📢┃bn-updates, 🔥┃admin-abuse, 🎟️┃codes, 💬┃bn-chat, 🪺┃nest-showcase, 💡┃bn-suggestions, 🐛┃bn-bug-reports) + new 📜┃rules at the top of Official (read-only).
- Styled posts with the game icon/thumbnail: welcome + how to play + channel guide (bn-info), 9 kid-safe rules, Admin Abuse Saturday with a live Discord timestamp (each user's own time zone), codes "drop on launch day" (real codes NEST1/EGGRAIN/RELEASE kept secret until release), Dev Update #1, showcase guide, bug-report template, pinned-style "How to suggest" forum post.
- Slow mode: bn-chat 3 s, showcase 15 s, bug reports 10 s. Forum tags Idea/Birds/Rings/Shop/Map/Events/Added! + 👍 default reaction.
- Bot can't pin (no Manage Messages) - not needed in read-only channels. Script: `.tools/discord_setup.py` (reads the token from the file, never stores it), ids in `.tools/discord_ids.json`.

## 2026-10-03 (21:47 UTC) - Discord: Build A Nest category created by Nest Bot
- Owner OK'd the plan. New category "Build A Nest 🐦": #bn-updates, #admin-abuse, #codes (read-only for members, the bot can post), #bn-chat, #nest-showcase, #bn-suggestions (forum), #bn-bug-reports, each with a topic. New role "Event Ping" (pink, mentionable). +1 Anime Awakening channels untouched. No messages posted yet.

## 2026-10-03 (21:43 UTC) - Build a Nest: FREE 2x CASH framed board - PUBLISHED by Claude (v110, still Private)
- Owner ref "REF board sign - framed board on posts": 8 x 5.4 board on two dark posts, thick brown frame, mauve studded panel (0.06 proud, no z-fight), "Free 2x Cash" / "(Watch a short video!)" (blue) / big "15 MIN" / "of double cash!" (green), TextScaled. Bottom 2.6 studs up (reachable, prompt 11). Beside the chest, 1.5 studs gap, facing the same way. All 6 plots, no overlaps; `adBoard()` in NestWorldBuilder.
- Discord: Nest Bot is in the "Swoozy Games" server and works (read the server's channels + roles). Channel plan sent to the owner for OK - nothing created yet.

## 2026-10-03 (21:38 UTC) - Build a Nest: FREE 2x CASH sign bigger, beside the chest - PUBLISHED by Claude (v109, still Private)
- Owner: "make the sign bigger and next to the chest on its side". AdSign scaled 2x (board 9.2 x 6.4), stands beside the chest on the plot side, 1.5 studs from it, facing the same way; prompt reach 12. No overlaps (all 6 plots). Builder places it after the chests are built.

## 2026-10-03 (21:34 UTC) - Build a Nest: FREE 2x CASH sign text fits - PUBLISHED by Claude (v108, still Private)
- The sign's text used fixed sizes (46/26 px on a 184 px board) and stuck out. Now TextScaled inside a 6-8% margin, SurfaceGui clips; "FREE 2x / CASH" wraps to two lines. All 6 plots + builder.

## 2026-10-03 (21:30 UTC) - Build a Nest: owner messages newest on top, quicker fade - PUBLISHED by Claude (v107, still Private)
- Newest message at the top of the stack; each shows 5 s (was 8) and fades in 0.5 s (was 1).

## 2026-10-03 (21:29 UTC) - Build a Nest: owner messages stack at the top - PUBLISHED by Claude (v106, still Private)
- Owner: messages at the top, fade out, stack like a chat if a new one comes first. Now: under the NEXT GOAL bar, avatar + "Bla: text", newest at the bottom, max 4 lines (oldest drops), each fades after 8 s, small pop-in.

## 2026-10-03 (21:27 UTC) - Build a Nest: owner message style + shop-style Admin Panel - PUBLISHED by Claude (v105, still Private)
- Owner messages: no confetti, no "Message from the dev". "Bla: hi guys" (name in gold) with the owner's round avatar headshot floats up the screen (78% -> 22% over 7 s) and fades; chat line "Bla: hi guys" in rainbow. Fx "AdminMessage" {Name, Id, Text}.
- Admin Panel restyled like the shop: "~ MESSAGE ~" card (avatar + name + box + Send), "~ EVENTS ~" duration chips + 4 living cards (rays, shine, falling mini-icons: 2x Luck clover, 3x Luck purple clover, 2x Cash, Cash Rain), "~ FREE ITEM FOR EVERYONE ~" card in the item's rarity colour with its 3D model, Stop + "ON:" status.
- Collect pad for Auto Collect owners with no rings: "Place a ring!" instead of "+$0/s".

## 2026-10-03 (21:23 UTC) - Build a Nest: ADMIN ABUSE SATURDAY - PUBLISHED by Claude (v103, still Private)
- Every Saturday 18:00-19:00 UTC (2 PM US East / 11 AM US West), every server by itself: 3x Luck for the hour (on top of the all-day 2x Luck Saturday) + each player online gets one Cash Rain (15 min of their cash/s, min $1K), players joining during the hour too; banner + confetti + rainbow chat line. `C.AbuseHourUTC/AbuseMinutes/AbuseRainMinutes`, `C.AbuseWindow(t)`, profile `AbuseWeek`. Custom event "AdminAbuseSaturday".
- Studio test: NestTest "abuse" fakes the hour - luck 16 -> 48 (3x), Cash Rain +$27K once, not twice. Selftest 96/96 (+window check).
- Discord: no Discord connector exists for Claude; options given to the owner (bot token in a local file, or the owner signed in to Discord in the browser pane with per-action OK).

## 2026-10-03 (21:20 UTC) - Build a Nest: owner Admin Panel + global messages - PUBLISHED by Claude (v102, still Private)
- **ADMIN button** (crown, left of the NEXT GOAL bar) - only built for the owner's account (C.OwnerId 3744109040); the server re-checks the id on every action (selftest: "admin panel refuses anyone but the owner").
- **Panel (all servers via MessagingService "NestAdmin"):** global message (filtered by TextService, big banner + confetti + rainbow "[DEV] ..." chat line); 2x Luck / 3x Luck "Admin Abuse" / 2x Cash for 5-15-30-60 min (own timers AdminLuck2Until / AdminLuckUntil / AdminCashUntil, shown in the boosts row as x2/x3 Luck, x2 Cash; saved in MemoryStore "NestAdmin" so new servers join running events); Cash Rain (N minutes of each player's cash/s, min $1K); free ring/bird for everyone online (pick with < >); Stop all admin events (all servers; paid Server Luck keeps running).
- Tested in Studio: message, cash rain ($1.9K -> $29.4K), free Feather Ring, 2x Cash, 3x Luck, stop. Selftest 95/95. Custom event "AdminAction".

## 2026-10-03 (21:12 UTC) - Build a Nest: Index on purchase, fewer lane arrows, curved leaderboards, analytics - PUBLISHED by Claude (v100, still Private)
- **Index** only fills (and pays its cash reward) when you BUY a ring/bird, not when it pops up on the podium (owner). Items already below your best tier don't pay twice. Selftest 94/94 (+"rolling alone does not fill the Index").
- **Speed lanes:** one faint chevron every 21 studs (own image `img/lane_arrow.png` = rbxassetid://92426411724011), slow scroll; walking on them = speed 48.
- **Leaderboards:** side boards curve in 40 degrees around their inner pillar; path widened 40 -> 44 so all boards stand on it; titles narrower (10.5 studs) so they don't overlap from an angle.
- Empty Build menu text: "Roll rings and birds at the levers!" (was rings only).
- NEXT GOAL bar bigger again (400x66, title 26, bar 26 tall, numbers 21) - still see-through.
- **Analytics:** the 10 recurring funnel tabs stay (Roll, Shop, Starter, OfflineX3, Rebirth, Boost, Gift, Codes, Bird, Chest) + onboarding funnel. New Custom Events for everything else: IndexRing/IndexBird (rarity), OfflineClaimed, IndexOpened, DailyOpened, FeedbackOpened, InviteOpened, BuildOpened, BridgeShown, SpeedLane (once per visit). Existing: Rolled, RolledBird, DailyReward, PlaytimeGift, CommunityChest, AdWatched, FriendJoined. Economy events on every cash source/sink.
- Tested: PC 1080p (fresh player roll -> buy -> "NEW in your Index: Straw Ring! +$500"), iPhone 14 (Build menu, HUD), iPad (loading "Tap anywhere", HUD).

## 2026-10-03 (20:57 UTC) - Build a Nest: invisible spawn - PUBLISHED by Claude (v97, still Private)
- Owner: "just make spawn not visible". SpawnLocation is fully transparent, no texture, its top flush with the path (0.4 thick at y 0.3) so there is no invisible step.

## 2026-10-03 (20:55 UTC) - Build a Nest: regular checkered spawn - PUBLISHED by Claude (v96, still Private)
- Owner: "just make it the regular spawn with checkered texture". Nest spawn removed; the square SpawnLocation is back with the 4x4 checker, offset 5 studs so its squares line up with the path's.

## 2026-10-03 (20:51 UTC) - Build a Nest: living shop cards, Index rewards, nest spawn, calm lanes - PUBLISHED by Claude (v95, still Private)
Owner picks (asked): lanes = walk faster on them; Index reward grows with rarity; spawn = round nest; shine on all shop cards.
- **Shop cards** (ref "REF shop gamepass cards - shine rays falling icons"): white light rays turning behind the big icon (own image `img/rays.png` = rbxassetid://118406383650603), a shine sweeping across every 3 s, 4 faint copies of the icon drifting down and slowly spinning (clovers on luck, dice on Faster Roll, cash on packs...). All cards: passes, packs, MEGA, Server Luck, Daily Deal, featured pack. `fancyCard()` global + one RenderStepped loop.
- **Index rewards:** first time you roll a ring or bird -> cash = minutes of your cash/s by rarity (Common 2 ... Secret/Galactic 30, min $500), shown after the roll as "NEW in your Index: <name in rarity colour>! +$X". `C.DiscoverMinutes`, `C.DiscoverCash`. Selftest 93/93 (+1).
- **Rebirth %:** no red box any more - just the outlined number in the corner, the icon shows.
- **Speed lanes:** no push. Walking on them = speed 48 (28 elsewhere). Only faint dark arrows painted into the path, scrolling slowly.
- **Spawn:** a round woven twig nest (2 offset layers, alternate blocks raised 0.1) on a straw floor with a warm light, open toward the plots; the SpawnLocation is now invisible underneath. No overlaps.
- **Lighting:** checked - the owner's "Simulator" preset is intact (Ambient 165,118,212, Bloom 2, CC sat 0.7, Atmosphere 1.19/1.28, sky 6295671667). No re-import needed.

## 2026-10-03 (20:42 UTC) - Build a Nest: our own E-key prompts, new mailbox, speed lanes, fixes - PUBLISHED by Claude (v94, still Private)
Owner screenshots (all in Reference Images, "BN - ..." 2026-10-03) + team request from Discord (bentley_3).
- **Interaction prompts** in our style (ref "REF prompt style - E key + green action text"): dark rounded key with a white outline ("E" on PC, "TAP" on phones, the button on gamepad) + the action word in green FredokaOne, no panel. Smaller on phones. Tap/click the prompt to use it (tested on iPhone 14). Prompt key stays E.
- **"Money making isn't working":** the Collect pad said $0 for anyone with the Auto Collect pass (cash goes straight to you). The pad now says **AUTO COLLECT +$30/s** for pass owners. Earning itself worked (+$30/s, cash going up).
- **Mailbox rebuilt** (all 6 plots): round-top box on a post, dark door + handle, red flag on the side; every joint overlaps a little so nothing floats or pokes through. Checked clear of the fence.
- **FREE 2x CASH sign** moved 4 studs into the plot (it looked stuck in the fence) and clear of the chest square.
- **Podium signs level:** both "Pull the lever!" / offer signs at the same height (14 studs).
- **Hub path:** checkered like the ground; the dark cross strips (looked like glitch lines) are gone.
- **Speed lanes** (team request): two blue lanes along the path with scrolling arrows - right lane carries you to the far leaderboards, left lane back (24 studs/s, plus your walk).
- **One walk speed everywhere** (28; was 24 on your plot, 32 outside).
- **Map audit:** 342 props - none cut into walls/hills; 2,462 parts - 0 z-fighting pairs (scan proven on a planted test pair).
- Selftest 92/92, console clean. Privacy: **Private**.

## 2026-10-03 (20:30 UTC) - Vault: graphify knowledge graph built
- Owner: "yeah do that". Claude ran graphify on the vault's 200 notes (screenshots, videos and .tools code left out - Reference Images.md describes the screenshots). Output in `graphify-out/`: **graph.html** (interactive, open in a browser), **GRAPH_REPORT.md** (hub ideas, surprising links, questions), graph.json (for Claude's `graphify query`).
- 720 ideas, 1,123 links, 61 topic groups (Build a Nest Features, Claude Memory and Lessons, Data Saving and Purchases, Policies/Trading/Safety, ...). Biggest hubs: Build a Nest (game), Lessons Learned, Roblox Dev Index, Building and Lighting, Security and Anti-Exploit.
- Cost: ~1.18M tokens (11 extraction agents). Later updates only re-read changed notes (`graphify --update`).
- Honest gaps: some agents read only the first part of long notes (Graph hubs, Growth, Studio seats, some Ideas), so deep details there are thinner; 259 ideas are weakly connected.

## 2026-10-03 (20:20 UTC) - Vault: graph view restyled (owner: "I want our vault to look like this")
- `.obsidian/graph.json`: 8 colour groups by topic - red = vault memory (Changelog, Lessons Learned, Design Rules, Open Items, Claude Context), green = Build a Nest, light blue = Roblox Dev, orange = Growth/Marketing/Trend Scout, purple = Graph hubs, yellow = Ideas/Plans, teal = Studio/LiveOps, dim grey = Request History. Labels always shown, bigger nodes, thinner lines, more spread out. Backup of the old settings: %TEMP%/graph.json.bak.
- Refs saved: `Reference Images/VAULT - graph look inspiration 1/2`.

## 2026-10-03 (20:14 UTC) - Build a Nest: lighter NEXT GOAL bar - PUBLISHED by Claude (v90, still Private)
- Owner (screenshot `Reference Images/BN - Next Goal bar too intrusive.png`): the top bar was "kinda intruding". Now 320 wide (was 440), thin rounded bar (21 tall, was 26) with a half see-through dark back (55%) and a soft outline; title 20 (was 24). Numbers 18 so they stay readable on phones.
- Checked at 1080p, a small PC window and iPhone 14. Selftest 92/92.

## 2026-10-03 (20:10 UTC) - Build a Nest: rainbow chat line for every purchase, in every server - PUBLISHED by Claude (v89, still Private)
- Owner: "rainbow text in the chat when someone buys something, globally". Every Robux buy (products + passes, not the free ad reward) is sent with MessagingService (topic `NestBuys`) to all servers; every player sees a rainbow system line in chat: "Bla bought 2x Cash!", "Robin gifted VIP!", "Bla got some extra cash!" (Get the Rest). One colour per letter, FredokaOne, bold. If the publish fails, at least the buyer's server sees it.
- Bug caught in testing: SubscribeAsync at the top of NestServer yielded before PlayerAdded was connected, so saves never loaded when MessagingService was slow. Now subscribe + publish run in task.spawn. Selftest 92/92, loads in 1 s.

## 2026-10-03 (19:55 UTC) - Build a Nest: Daily Deal is LIVE - PUBLISHED by Claude (v87, still Private)
- Owner: "no you do it for me" -> Claude created the dev product **Daily Deal, id 3716301383, 15 R$** (for sale, managed pricing off like the other products) and set `C.Robux.DailyDeal.Id`. The shop card now shows live (no Studio-only gate).
- Checked in Studio: the card reads the live price (owner sees 14 = Roblox Plus 10% off). Selftest 92/92. Privacy: **Private**.

## 2026-10-03 (19:45 UTC) - Build a Nest: DAILY DEAL (tiny Robux offer) - PUBLISHED by Claude (v86, still Private; deal hidden live until its product exists)
Owner: "micro transactions are our best friends" - Claude picked the Daily Deal (vault Tiny MTX Playbook: "daily rotating deals with honest timers" was the missing piece).
- One 15 R$ offer a day, same for everyone, changes at 00:00 UTC; shop card in FEATURED with a real "New deal in 4h 14m" timer; once per player per day ("Got it!" after buying).
- Rotation (C.Deals): 1 Hour 2x Cash (4 normal boosts = 24 R$) / Big Cash Bag (20 min of your cash, min $5K) / 2x Server Luck 15 min (36 R$ normally, and everyone in the server sees who bought it).
- No fake "was" prices. Paid deal is always delivered, even if midnight passes while buying.
- `C.Robux.DailyDeal.Id = 0` until the dev product exists: Studio grants it free for testing; live hides the card. Claude's Creator Hub click to create it was blocked by the safety check -> owner creates it (or allows Claude).
- Selftest 92/92 (+4 deal checks). Tested on iPhone 14: card, timer, buy, "Got it!", server luck on.

## 2026-10-03 (19:38 UTC) - Build a Nest: shop shows each player's real price - PUBLISHED by Claude (v85, still Private)
- Claude saw every product ~10% cheaper on Roblox than in the shop (149 -> 135). Owner: that's **Roblox Plus** (members get 10% off). The client now reads each product's price for that player from Roblox (GetProductInfoAsync) before the HUD is built, so Plus members see their discounted price and everyone else sees the normal price. Config prices are the fallback.
- Playtest (PC 1914x878 + iPhone 14): shop, cash packs, passes, 2x Cash tile, Starter Pack all fine. Studio's purchase window would not open in this session (no window even from a direct PromptProductPurchase call); grants are covered by the selftest (88/88).

## 2026-10-03 (19:35 UTC) - Build a Nest: RTBF template for the old TOP CASH store
- Added Ordered Key template `BuildANest_LB_Earned / global / {UserId}` (Creator Hub > Analytics > Data stores > RTBF Deletion). `BuildANest_LB_PerSec` already had one. 8 templates; every live store keyed by player is covered. No game change, no publish needed.

## 2026-10-03 (19:28 UTC) - Build a Nest: leaderboards = cash/s, phone/iPad fixes - PUBLISHED by Claude (v84, still Private)
Replayed the whole tutorial + menus on iPhone 14, iPad and PC after the fixes.
- **Leaderboards are cash/s** (owner): the in-world board is now "TOP CASH/S" (new ordered store `BuildANest_LB_PerSec`, value = your cash/s when saved, every 2 min + on leave; the old Earned board is gone). Roblox's player list "Cash/s" is now a number (IntValue), so it ranks players correctly (as text "$9" sorted above "$100").
- Phones/tablets: loading screen says "Tap anywhere to skip" (was "Click"); no "B" key on the Build button and "PICKUP" without "(Q)".
- Phones/tablets: the boost/News row covered Roblox's jump button - it now sits left of it, and the active boosts (x2 Cash/x2 Luck/night) line up left of that row at any screen size (on the iPad they were piled on top of each other).
- Selftest 88/88, console clean. Privacy: **Private**.

## 2026-10-03 (19:17 UTC) - Build a Nest: iPad + PC playtest - PUBLISHED by Claude (v81, still Private)
Claude played the whole tutorial on the iPad (1080x810 touch), PC 1080p (mouse + keyboard), and checked laptop 1366x768.
- Touch screens: cash/income moved next to the Build button so it never sits under the thumbstick.
- Tutorial says **"Click"** on PC and **"Tap"** on touch.
- "Click a glowing spot!" / "Put your bird on your ring!" now point the yellow beam + arrow at the nest (after buying you face away from it).
- Buy stays on **E** (owner: Roblox only triggers the prompt that shows its pop-up). Claude briefly moved it to F in v80; reverted in v81.
- Selftest 88/88, console clean. Privacy: **Private**.

## 2026-10-03 (19:05 UTC) - Build a Nest: full iPhone 14 playtest + phone fixes - PUBLISHED by Claude (v78, still Private)
Claude played the whole game in the Studio iPhone 14 emulator (750x369, touch) with real taps: loading -> collect -> lever roll -> buy -> Build -> tap ring -> tap spot -> bird on ring -> HUD -> shop -> Server Luck info -> daily claim.
- **Loading screen broken on phone (owner report):** a UIScale on the full-screen root shrank the whole screen into a corner, and the safe area left strips where the game showed through. Now only the icon/birds/hint shrink, and the screen is full-bleed (ScreenInsets None).
- **BIG phone bug: taps inside scrolling lists did nothing** (inventory tiles, shop buttons, daily claim...): on touch, a button in a ScrollingFrame got Down + Up but never Activated. New `tapConnect(button, fn)` runs the action on Activated or on a quick Down+Up (once per tap); all 26 button hookups use it.
- Tutorial spotlight didn't darken the screen edges on phones (safe area) - shades reach past the edges, HUD ScreenGui ClipToDeviceSafeArea off.
- Big messages ("Rings make cash! Birds make MORE!") were cut off on phones - now max 92% of the screen width, font shrinks to fit.
- "+$300" money pop sat mid-screen on phones - now scales with the HUD next to the cash.
- Left button column overlapped the cash line on short phones - 12% smaller and a little higher there.
- Daily Rewards no longer pops up on top of the tutorial's "Have fun!" - waits 20 s after the tutorial (and never while in Build mode).
- Selftest 88/88, console clean. Privacy: **Private**.

## 2026-10-03 (18:55 UTC) - Build a Nest: real loading screen, iPhone 14 fixes, 5 thumbnails live - PUBLISHED by Claude (v75, still Private)
- **Loading screen now waits for the real things** (owner: "make sure all of the player's things are loaded"): each of the 5 birds lights up when a step is done - 1 game loaded, 2 your save (server set Plot + NestJson), 3 your plot + nest + podium are in the world, 4 every HUD picture preloaded (ContentProvider:PreloadAsync on all ImageLabels/Buttons in PlayerGui), 5 sounds + world textures/meshes. Tap-to-skip only works once your save and plot are there (pictures keep loading behind). Never more than 25 s.
- **iPhone 14 (Studio device emulator, 750x369 touch):** the tutorial line and messages sat at the top of the screen (their bottom offset didn't shrink) - now they scale with the HUD. "FREE CHEST", COLLECT and the mailbox signs had fixed pixel sizes and covered half a phone screen - now sized in studs (same size in the world on every screen).
- **Thumbnails uploaded** (Creator Hub > Places > Thumbnails): the 5 new ones are active as a personalization test (before/after, 1 in 1,000,000, Common vs Galactic, +$1M, Earn Offline); the old one is off. Roblox notes personalization only really kicks in at 1,000+ daily users. Uploaded at 1024x576 (Studio upload_image caps images at 1024 wide).
- **Icon:** unchanged (owner: keep the main icon).
- **Video:** not uploaded - the browser pane can't read local files; owner drags `Marketing/BuildANest/BuildANest_Gameplay_RobloxPage.mp4` into Places > Videos > Upload Video (2 of 3 uploads left this month, shared across the group's games).
- Selftest 88/88, console clean. Privacy: **Private**.

## 2026-10-03 (18:35 UTC) - Build a Nest: GALACTIC 1-in-a-million items + all thumbnails remade + icon - PUBLISHED by Claude (v73, still Private)
- **Galactic items (option 1, owner-approved):** every ring roll has a 1 in 1,000,000 chance (x luck) of the **Galaxy Ring** (+$25M/s, free to take) and every bird roll of the **Galaxy Bird** (+5000% on its ring, free, glowing star crown + neon spots). They never change your roll pool. When anyone rolls one, the whole server gets an announcement + confetti. Rarity "Galactic" (pink). This makes the "1 in 1,000,000" on the thumbnails TRUE.
- Nest birds now show part materials (the Galaxy Bird's neon stars glow on nests too).
- **Thumbnails remade** from the owner's references (`Marketing/BuildANest/`, script `make_thumbs.py` + `make_before_after.py`):
  - thumb0_before_after.jpg - $0 twig nest vs rainbow $1,542,848 giant nest (no avatar)
  - thumb1_odds.jpg - Galaxy Bird + hand holding a die, speed lines, rainbow "1 in 1,000,000"
  - thumb2_common_vs_galactic.jpg - "1 in 2 / Common" Sparrow vs "1 in 1,000,000 / Galactic" Galaxy Bird
  - thumb3_cash.jpg - the big rare-bird nest with "+$1M" pops
  - thumb4_offline.jpg - Golden Chick up front + giant nest behind, "EARN OFFLINE!"
  - icon_512.png - Galaxy Bird + die, rainbow "1 in 1M" (checked at 150 px)
- NestTest: "forceoffer" (Ring/Bird, id) for staging.
- Selftest 88/88 (new: galactic chance math, galactic bird is free + keeps the pool), console clean. Privacy: **Private**. Not uploaded yet.

## 2026-10-03 - +1 Anime Awakening: Saturday update - PUBLISHED as v534 (11:26 AM, owner OK)
- Fewer kicks when Roblox saving has a hiccup: loading your progress now tries 7 times over about 40 seconds (was 3 times over 6 seconds). A Roblox DataStore outage at 4:29 AM kicked a player. A failed autosave no longer kicks you; it keeps your progress and tries again. You are only kicked if another server really owns your save (protects progress).
- New codes (Saturday plan): REBIRTH1 = 2 Power Boosts, STAGE6 = 3 Power Boosts. Once per player, any capitals.
- Analytics (data to Oct 3 8 AM): 634 players in the onboarding funnel (was 399). The first new-version day reached first rebirth at about 25% (was about 15-17%). One day only - check again before calling it.

## 2026-10-03 (17:52 UTC) - Build a Nest: TOP CASH = total cash, 2x Luck Saturdays, thumbnails + gameplay video - PUBLISHED by Claude (v71, still Private)
- **Release code** RELEASE = $5,000 kept (owner OK; ~ the first 10-15 minutes of early cash, a strong start).
- **TOP CASH leaderboard** now ranks the total cash your nest has ever made (`d.Earned`: every second's earnings + offline). Store `BuildANest_LB_Earned` (new - needs an RTBF template, see Open Items).
- **2x Luck Saturday:** all Saturday (UTC) everyone's luck is x2 (stacks with passes and Server Luck). Clover "x2 Luck / Saturday!" in the boosts row + a message. It was Saturday during testing: luck 8 -> 16.
- **Thumbnails** (vault Thumbnails and Icons + Pre-publish Checklist): 3 different 1920x1080 shots from a real staged nest, 2-3 big FredokaOne words, nothing important at the bottom, readable at phone size: `Marketing/BuildANest/thumb1_hero.jpg` (BUILD A NEST!), `thumb2_birds.jpg` (RARE BIRDS!), `thumb3_plot.jpg` (STACK IT HIGH!). Not uploaded yet (owner decides).
- **Game-page video** (vault rules: real recorded gameplay, no text, no music): `Marketing/BuildANest/BuildANest_Gameplay_RobloxPage.mp4`, 19 s 1920x1080 - camera orbits a full nest, then a bird roll on the podiums. Recorded with ffmpeg gdigrab from the Studio game view while a client camera script flew the shots. Not uploaded yet (3 uploads a month).
- NestTest: new "givebird" and "rebirths" commands for staging.
- Devices (Creator Hub): Computer, Phone, Tablet, VR on; Console off (menus have no gamepad navigation yet - vault rule).
- Selftest 86/86, console clean. Privacy: **Private**.

## 2026-10-03 (17:46 UTC) - Build a Nest: owner polish list (14 items) + checkered sand rim - PUBLISHED by Claude (v70, still Private)
- Next Goal bar see-through (only title + bar). Starter Pack price shows the Robux icon.
- FREE 2x tile removed; DAILY + GIFT tiles bigger (112). The free ad now lives on a **FREE 2x CASH sign** inside your plot entrance (off to the chest side, E = Watch) and a **FREE 2x Cash card in the shop** - both only when Roblox has an ad for you (`AdReady`, client).
- Community chest corners fixed (posts stopped poking past the gold band); sign is just **FREE CHEST**, big, FredokaOne.
- Code **RELEASE** = $5,000; codes ignore case, spaces and punctuation ("Release!" works). Code rewards show as a message in the Codes menu + money pop (no big screen text).
- Index: "Put birds on your rings!" removed.
- Daily Rewards: bigger cards and icons fill the window; after claiming, "Next reward in 6h 14m" countdown; Day 7 "Golden Chick" in gold with a moving shine.
- Other players' COLLECT text and both podium texts (titles + offer signs) are hidden; only yours show.
- Mailbox rebuilt: open front, rounded slatted roof, dark inside, a letter with a stamp waiting.
- Night comes gently: lighting and the screen tint follow a smooth dusk (17:30-19:00) and dawn (5:00-6:30) curve (`C.Darkness`), no snap.
- Birds on rings 1.3x bigger (`C.NestBirdScale`).
- No more big "RARE! ..." text: when a roll beats your best, a light pillar + ring wave in the rarity colour + sparkles on the podium.
- Sand rim around the island is checkered like the grass (top only, lined up with the grass tiles) - owner message during the task.
- Phone (844x392) checked: DAILY/GIFT row now scales with the screen (was off the top).
- Tests: selftest 84/84 (new: Release! code, smooth night curve), overlap check (ad sign, mailbox, chest) clean, console clean. Privacy: **Private**.

## 2026-10-03 (17:27 UTC) - Build a Nest: instant placing + performance pass - PUBLISHED by Claude (v69, still Private)
Owner: "placing is a little slow and delayed, optimize game and make sure nothing is lagging and all systems work".
- **Why placing was slow:** every place/pickup waited 0.5 s on purpose (a debounce) and then destroyed and rebuilt the WHOLE nest (every ring of every stack + all birds).
- **Fix 1 - one stack at a time, at once:** each stack is its own model (`Stack_x,z`, bird `Bird_x,z`); place/pickup rebuilds only that stack immediately. Measured: change visible on the client in ~15 ms (was 500+ ms). Whole-nest rebuild only on join / rebirth / reset (leading edge, at most every 0.3 s).
- **Fix 2 - instant on your screen:** the client shows the ring/bird (same shapes) and moves the glowing spot + inventory at the tap, before the server answers; the real stack replaces it on the next nest update (2 s safety cleanup if the server refuses).
- **Fewer parts:** rings with a ring on top are walls only (their floor + top pieces were hidden anyway). 36 rings = 531 nest parts.
- **Less physics work:** touch detection off on every world/nest part except the 6 Collect pads (925 -> 6 touch parts).
- **Less network + CPU:** the nest data is only sent when it changed (was re-sent every second); the client only decodes it when it changed (was decoded several times a second).
- Checks: selftest 82/82 (new: lower rings are walls only; placing rebuilds only that stack), walking onto the Collect pad still collects, server 59 fps, client ~239 fps in Studio, whole map ~3,100 parts, console clean. Privacy: **Private**.

## 2026-10-03 (17:20 UTC) - Build a Nest: livelier roll shuffle, invite in friend boost, smooth bounces, messages in menus, rainbow VIP - PUBLISHED by Claude (v67, still Private)
Owner play test (refs `BN - right side too crowded.png`, `BN - code message outside menu.png`).
- **Roll shuffle:** each silhouette's outline takes the colour of its rarity (Common white, Uncommon green, Rare blue...), and it turns a little on every swap, so you see every change. Sparrow and Robin now have different shapes (Sparrow head tuft; Robin raised tail + round chest) - new players only roll those two.
- **Invite** moved into the Friend Boost tile (bottom right): tap it to invite, green "+" badge, tooltip "Tap to invite". The INVITE tile is gone.
- **Less crowded right side:** FREE 2x / DAILY / GIFT tiles smaller (92) and higher up, clear of the 2x Cash tile.
- **Smooth bounces:** all bounces (DAILY, GIFT, Rebirth tile) and the 2x Cash pulse now run every frame on a soft sine (the old abs(sin) hit the bottom hard and ran 4 times a second - choppy).
- **Messages inside menus:** while a menu is open, every message ("That code doesn't work.", "You need $50.", gift timers...) shows in a dark strip at the bottom of that menu - in Codes right under the typing box. Without a menu it still shows at the bottom of the screen.
- **VIP:** the tag over a VIP's head is rainbow with the colours sliding across the letters; chat messages from VIPs start with a rainbow [VIP].
- Tests: selftest 80/80, Codes message in the menu, shuffle outline colours change, VIP tag rainbow, console clean (only Roblox's ads-not-enabled note). Privacy: **Private**.

## 2026-10-03 (17:10 UTC) - Build a Nest: style fixes, placing fix, VIP + Auto Collect, invites, next goal, ad reward, charm prices - PUBLISHED by Claude (v66, still Private)
Owner play test (refs in [[Reference Images]] "owner play test (2026-10-03, v64)") + "add all those things" (rest of the plan in [[Open Items]]).
**Fixes**
- **Placing rings landed on the wrong spot:** the tap was turned into a ray with `ViewportPointToRay`, but tap positions are below Roblox's top bar - so the ray was a whole top-bar height (58 px) off and hit the spot above. Now `ScreenPointToRay`, and only the glowing spots (or your own nest in Pickup) can be hit. Tested: clicked spot 3,3, the ring landed on 3,3.
- **Podium glow hid the RINGS/BIRDS signs:** the white Neon disc flared under the owner's Bloom 2. Now a pale blue-white SmoothPlastic disc + small light (no bloom).
- **Roll silhouettes:** a white outline (Highlight) now follows each shuffled item's real shape, so every ring/bird reads as a different shape.
- **Stack popup** in the house style (square, gradient, faint studs, thick dark outline).
- **Daily Rewards:** calendar icon (Simulator Icon Pack 17368188494) on the window and the DAILY tile; day cards coloured like the shop (cash green, boosts orange, birds blue, Day 7 gold) with a dark DAY strip; claimed days grey with a check.
- **Server Luck Info** opens a house-style box inside the shop (was a toast behind the window).
**New**
- **VIP pass 249 R$** (2005892859): +25% cash, gold "VIP" tag over your head, Daily Rewards cash/boosts x2. Gift: VIP 249 (3716271718).
- **Auto Collect pass 99 R$** (2005256851): cash goes straight to you. Gift: Auto Collect 99 (3716271765).
- **INVITE** tile (SocialService invite). When a friend joins your server you get cash (10 min of your cash/s, min $1K) once per friend per day ("<name> JOINED!").
- **NEXT GOAL bar** top middle: the ring/bird on your podium you can't afford yet, else the next rebirth, with a progress bar.
- **FREE 2x tile (rewarded video ad):** shows only when Roblox has an ad for the player; reward = product "Free 2x Cash" (3716271604, 5 R$, never sold) -> 15 min 2x Cash and a "THANKS FOR WATCHING!" message. Live it stays hidden until Roblox allows ads (public game, 2,000+ monthly visitors, maturity questionnaire, 13+ players only). Studio shows a test ad, so the tile shows there.
- **Charm prices:** 2x Luck 135->149, 4x Luck 207->199, Faster Roll 117->99, 2x Cash 162->149 (passes and their Gift products, managed pricing off). The account's API shows the Roblox Plus 10% price (e.g. 149 -> 135); creators still earn the full price.
- Tests: selftest 80/80, placing, roll outline, Daily menu, shop (6 passes) + Server Luck info, Next Goal, VIP tag, console clean (only Roblox's "rewarded video ads are not enabled for this universe"). Privacy: **Private**.

## 2026-10-03 (16:51 UTC) - Build a Nest: daily streak, playtime gifts, "Get the Rest", boost reminder - PUBLISHED by Claude (v64, still Private)
Owner picked the first 4 items of the revenue + retention plan ([[Open Items]]).
- **Daily Rewards (7-day streak):** DAILY tile (right side, red "!" + bounce when ready) and a window that opens by itself once a visit (after the offline/news popups, never in the tutorial). Day 1 cash (10 min of your cash/s, min $500), Day 2 2x Cash 15 min, Day 3 cash (20 min), Day 4 Robin, Day 5 cash (40 min), Day 6 2x Cash 30 min, **Day 7 Golden Chick** (new exclusive bird, +250%, gold crown - shown from day 1). Miss a day = back to Day 1. One claim per UTC day.
- **Playtime gifts:** GIFT tile counts down this visit's next gift: 5 min cash, 10 min 2x Cash, 20 min cash, 30 min Robin. Resets when you leave (vault rule).
- **Get the Rest (19 R$, product 3716269628, managed pricing off, icon done):** tapping Buy on a ring/bird you can't quite afford (gap up to 10 min of your cash, or $500 early) shows "Need $X more for <item>?" with a 19 R$ button. The player taps it (never an automatic prompt); the card hides after 7 s. Gives the missing cash (at least $500).
- **Boost reminder:** in the last 90 s of a 2x Cash boost the tile says "Ends in 1m 08s! +15 min?" and pulses.
- Analytics: custom events DailyReward (day) and PlaytimeGift (number); Get the Rest goes through the Shop funnel + economy "IAP Bridge".
- Bug caught in testing: the client hit Luau's 200-register limit again - the new parts now run inside their own functions `;(function() ... end)()` (a `do` block still counts toward the limit).
- Tests: selftest 77/77 (new: streak continues, once a day, missed day resets, Day 7 Golden Chick, playtime waits, playtime after 5 min, get-the-rest only for small gaps, get-the-rest gives the missing cash), claimed Day 1 + a gift + get-the-rest in a play test, boost reminder seen, console clean. Privacy: **Private**.

## 2026-10-03 (16:41 UTC) - Build a Nest: "THANK YOU!" after every Robux purchase - PUBLISHED by Claude (v62, still Private)
- Every game pass and developer product now shows a pink "THANK YOU!" card that drops in at the top with "You got <item>!" and a sound. It sits on its own screen layer, so the item's own message ("2x CASH for 15 minutes!") still shows. Sent by the server only after the purchase is really granted and saved (ProcessReceipt) or the pass is bought.
- Bug caught before publishing: the client hit Luau's limit of 200 top-level locals and stopped loading (no HUD). New sections now live in their own `do ... end` blocks.
- Selftest 69/69, console clean. Privacy: **Private**.

## 2026-10-03 (16:36 UTC) - Build a Nest: owner's lighting preset tested with day/night - PUBLISHED by Claude (v61, still Private)
- The owner re-applied their **"Simulator" lighting preset** (Ambient 165,118,212, OutdoorAmbient 123,201,225, Brightness 1.5, ColorCorrection saturation 0.7 / brightness 0.08, Bloom 2, Atmosphere haze 1.19 / glare 1.28, Geographic latitude 41.7, ClockTime 7.8, skybox 6295671271...). Checked in Studio: the builder no longer touches it; play tests never change the saved values.
- The day now starts at the preset's own time (7:48) instead of 8:00.
- **Night look:** the custom skybox stays bright cyan at night, so nights didn't look like night. Each player's screen now fades to a soft blue tint at night (ColorCorrection tint 165,175,235, a bit darker and less saturated) and fades back to the exact preset in the morning. Checked at 7:48, 12:30, 17:50, 23:00 and back to 9:00.
- Fix: tapping Rebirth now clears the "You can Rebirth!" hint right away (it waited for the next cash change).
- Selftest 69/69, console clean. Privacy: **Private**.

## 2026-10-03 (16:29 UTC) - Build a Nest: birds sit on rings, woven rings, day/night, stack popups, funnels - PUBLISHED by Claude (v59, still Private)
- **Birds sit on rings (new loop):** rings make cash by themselves; a bird sitting on a ring stack adds its boost to THAT stack. Everyone starts with **1 Sparrow**. Buy more birds at the BIRDS podium, then in Build mode tap the bird and tap a stack (yellow spots = stacks without a bird). One bird per stack. Pickup takes the bird off first. Boosts / prices: Sparrow +50% ($150), Robin +100% ($3K), Blue Jay +150% ($25K), Parrot +200% ($75K), Flamingo +300% ($500K), Snowy Owl +400% ($5M), Peacock +600% ($75M), Golden Eagle +800% ($400M), Firebird +1000% ($8B) - about 90 s payback at the stage you meet each bird. The old "best bird boosts everything" is gone.
- **Tutorial:** after the first ring: Open Build > "Tap your bird!" (lit up) > "Put your bird on your ring!" > done ("Rings make cash! Birds make MORE!" + confetti).
- **Nest birds = podium birds:** one shared shape list (`C.BirdParts` in NestConfig) for nest, podium and icons. Every part overlaps its neighbour (no floating eyes, wings or feet - checked part by part). Birds sit nestled inside their top ring and still bob + flap.
- **New rings (owner: the old ones looked rushed):** each ring is two woven layers of blocks (top layer turned half a step, leaning in/out), a dark floor inside, and pieces that belong to it: twigs poking out, straw tufts, moss balls, mud blobs, clay tiles, leaves, shells, feathers, silk wraps, gold gems, crystal spikes, rainbow blocks + clouds, cosmic stars, phoenix flames, dragon horns. Same shapes on the nest, the podium (tipped toward you) and as 3D icons. Only one invisible part per ring collides; the decor parts don't (keeps it light).
- **Stack popup:** stand next to any stack (any plot) and a box shows "N Rings +$X/s" and the bird's "+$Y/s", with the owner's boosts included.
- **Day / night:** 8 min day, 4 min night (the server turns the sun). Night = **1.5x cash**, a moon icon with "x1.5 Cash" and the time left in the boosts row (bottom right), and a "Night time!" message. Nights keep bright shadows so the plot stays easy to see. The owner's new "Simulator" lighting preset + skybox are kept: the world builder no longer touches Lighting.
- **Shadows:** flat parts (ground, pads, trims, borders, paths) no longer cast shadows.
- **Collect pad** glows a little more (soft see-through neon top + a small green light).
- **Index birds** are the real 3D birds (black shapes until found). Hover tick sound a bit louder (0.22).
- **Funnels (precise markers):** onboarding is now Joined > Collected > Pulled the Lever > Bought a Ring > Placed a Ring > Put the Bird on a Ring > Placed 3 Rings > Rolled a Bird > Bought a Bird > First Rebirth. Recurring funnels (10, Roblox's max): Roll, Shop, Starter, OfflineX3, Rebirth, Boost, Gift, Codes, **Bird** (Pulled the Bird Lever > Bought > Put on a Ring), **Chest** (Opened > Tapped Claim > Claimed).
- **Devices:** checked at phone size 844x392 (Studio window shrunk): the build panel is shorter on short screens so it never covers the cash line; on touch screens tapping an inventory item shows its stats box (phones have no hover). A real phone + gamepad test is still the owner's.
- Tests: selftest 69/69 (new: start bird, bird needs a ring, bird boosts only its stack, one bird per stack, pickup takes the bird first, nights 1.5x, funnel limit), tutorial walked, big nest with 9 birds, podiums, night, Index, console clean. Privacy: **Private**.

## 2026-10-03 (16:07 UTC) - Build a Nest: owner play-test polish - PUBLISHED by Claude (v57, still Private)
Owner refs saved in [[Reference Images]] ("Build a Nest owner play test (2026-10-03, v54)").
- **Tutorial line fixed:** the dark tutorial shade drew a thin line across the screen (pieces overlapped by 1 px). Now every piece is placed on whole pixels and they meet exactly.
- **Build inventory:** the green "picked" box sits under the "x1" count (count moved into the corner). Hovering a ring shows a **stats box** above it (name, Rarity, Cash +$/s) with a little arrow, kept on screen.
- **Buttons:** every tile grows a bit more on hover (1.08) and makes a soft tick sound.
- **Confetti** rains down from above the top of the screen in waves.
- **Birds have their own shapes** so the roll silhouettes really change: Robin red chest, Blue Jay crest, Parrot hooked beak + long tail, Flamingo long legs + neck, Snowy Owl ear tufts + big eyes, Peacock fan tail + crown, Golden Eagle spread wings + white head, Firebird flame crest + tail.
- **Rebirth %** is now a red corner badge on the Rebirth tile (like the SKILLS "2" badge ref). Still bounces at 100%.
- **NEST PARTS renamed RINGS** (same length as BIRDS, so both titles are the same size). Titles moved down in front of the pads, so they never hide the item.
- **White box icons fixed:** Claim x3, 2x Cash (15 min) and Gift: 2x Cash had icons with white corners on the dashboard (uploaded from the white-background jpg). Re-uploaded the see-through PNGs; all 14 products + 4 passes checked.
- **Leftover arrow removed:** the "you can afford it" down arrow over the ring podium is gone. The tutorial arrow now floats above the podium sign (+17) so it never covers text.
- **Ring icons** in the inventory, shop and Index are now small 3D rings (real material, band, hollow, their own twigs/leaves/crystals) instead of two flat circles. Locked ones are black silhouettes.
- **Ring materials:** each ring body has its own material: Twig wood, Straw fabric, Moss leafy grass, Mud mud, Clay sandstone, Leaf grass, Shell marble, Feather carpet, Silk smooth, Golden + Cosmic + Royal foil, Crystal glass, Rainbow ice, Phoenix cracked lava, Dragon slate, Cloud fabric. Band and top rim keep the studs.
- **Shop sections** have tildes: "~ FEATURED ~", "~ CASH PACKS ~", "~ GAMEPASSES ~".
- Bugs found in the play test and fixed: "Collect your cash!" could show again for a player who already finished the tutorial (tutorial steps now only for new players); Index said "Locked" on rings you already found (now "Found").
- Tests: selftest 62/62, tutorial walked (no line, stats box, green box, confetti), shop, Index, bird shapes, materials, console clean. Privacy: **Private**.

## 2026-10-03 (15:45 UTC) - Build a Nest: podium signs, mailbox, walk speed - PUBLISHED by Claude (v54, still Private)
- **Podium signs** (offer sign + NEST PARTS / BIRDS titles) are now sized in studs, so they shrink with distance and the two signs never overlap from far away. Up close the text stays its normal size.
- **Mailbox** moved off to the side of the collect pad, along the side fence. It used to stand between the entrance and the pad, in the tutorial's way.
- **Walk speed** on your own plot is 24 (was 16). Outside your plot it is 32 (was 30).
- Selftest 62/62, mailbox overlap check clean, screenshots from far and from the spawn checked, console clean. Privacy: **Private**.

## 2026-10-03 (15:41 UTC) - Build a Nest: two podiums (rings + birds), smaller plot, ring look, leaderboard titles - PUBLISHED by Claude (v53, still Private)
- **Smaller plot, Build and Kill Zombies layout** (owner refs, see [[Reference Images]] "Two roll podiums"): plots are now 96 x 80 (were 100 x 92). Two roll podiums stand **side by side at the back**, facing the entrance, each with its lever in front; the nest is in the middle; the collect pad + mailbox are in one front corner, the free chest in the other. Build cells are 8 studs (were 9) so the biggest nest still fits.
- **Bird podium (new):** pull its lever to roll a bird, buy it with cash. Your **best bird boosts all your cash**: Sparrow +10%, Robin +25%, Blue Jay +50%, Parrot +100%, Flamingo +200%, Snowy Owl +350%, Peacock +600%, Golden Eagle +1000%, Firebird +2000% ($250 up to $6B). The birds on your nest wear your best bird's colours (a yellow chick before your first bird). Same roll rules as rings (your best +-2, luck counts). Index has a new BIRDS section.
- **Podiums:** the ring and bird both fit the 6-stud glowing disc (not too big, not too small). Signs raised to 12.5 so big items never cover the text.
- **Rings look better:** every ring has a band, a lighter rim on top and a dark hollow in the middle (nest and podium).
- **Leaderboards:** "TOP CASH", "TOP REBIRTHS", "TOP NEST" (no "50").
- Tutorial done message: "Rings make cash! Roll birds for MORE cash!"
- Tests: selftest 62/62 (4 new bird checks), overlap check of a whole plot clean, rolled both podiums + bought a bird in a play test, Index checked, console clean. Privacy checked after publishing: **Private**.

## 2026-10-03 (15:28 UTC) - Build a Nest: tutorial arrow above the signs - PUBLISHED by Claude (v51, still Private)
- The tutorial's bobbing down arrow covered the COLLECT sign text (ref `BN - tutorial arrow covers collect text.png`). It now floats 13-14.5 studs above its target, above the COLLECT (+7), price (+10) and NEST PARTS (+9.5) signs. Matches the older vault rule "the big arrow above the target, never blocked by text" (Request History 2026-09-27). Screenshot checked.
- Alt+P did not publish this time (save worked): published with File > Publish to Roblox through UI Automation instead (see Playbook).

## 2026-10-03 (15:26 UTC) - Build a Nest: 15 rings, nicer lighting - PUBLISHED by Claude (v50, game still PRIVATE)
- Owner: the game isn't public yet (keep it private), nobody has saves, so materials can go anywhere. **Ring list rebuilt to 15** with a smooth climb (each pays itself back a bit slower, ~25 s Twig to ~5 min Dragon): Twig, Straw, **Moss**, Mud, **Clay**, Leaf, **Shell**, Feather, **Silk**, Golden, Crystal, Rainbow, Cosmic, Phoenix, Dragon (new ones bold). New podium shapes (moss balls, clay blocks, shell, silk strands), 15 bird colours. Pack-only Royal/Cloud rings now earn 1500/600 per second to stay worth the pack.
- **Lighting polish** to match the bright Build and Kill Zombies look: warm 2 pm sun, softer shadows, richer colours (saturation 0.22), white puffy Terrain clouds, light blue haze only far away, gentle bloom.
- Selftest 58/58, console clean, screenshot checked. Privacy checked after publishing: still **Private**.

## 2026-10-03 (15:22 UTC) - Build a Nest: shorter, clearer tutorial, clean first screen, rebirth tile, 3 new rings - PUBLISHED by Claude (v49, confirmed)
Owner play-test feedback (refs `BN - chest text blocks tutorial view.webp`, `BN - tap a glowing spot (needs highlight).png`, `BN - roll again text annoying.png`):
- **Tutorial:** one big line only (no small line under it); the thing to tap is always lit up. Steps: Collect your cash > Pull the lever to Roll > Buy the ring > Open the Build menu > **Tap your ring** (the ring tile in the build panel is lit up) > Tap a glowing spot > ends as soon as the first ring is placed: "Your rings make cash! Better rings = new birds!" then confetti + "Have fun!". The "roll again for a better ring" step is gone.
- **Clean first screen:** while the tutorial runs, a new player only sees the Build button and their cash; everything else appears when it ends.
- **Picking a ring:** no ring is auto-picked any more; the ring you tap gets a green box (everywhere in the game).
- **Rebirth tile** moved to where INDEX was (INDEX moved down), with a 0-100% bar of your cash vs the cost; it bounces when you can rebirth, and the first time it's ready (before your first rebirth) the tutorial lights it up: "You can Rebirth! Your plot gets bigger!" (until you open the Rebirth menu).
- **3 new rings** after Rainbow (added at the end so saves stay right): Cosmic Ring (Celestial, $200M, +$2M/s), Phoenix Ring (Ancient, $1.6B, +$16M/s), Dragon Ring (Eternal, $12B, +$120M/s), with podium shapes (stars, flames, horns + spikes), new bird colours and Index rows. Tallest nest now ~36 studs, still under the owner sign (54).
- **Chest text** smaller and only shown when you're within 40 studs of your own chest.
- **Leaderboard titles** all at the same height.
- Fix: a 1-pixel bright line between the tutorial's dark pieces.
- Tests: selftest 58/58 (tutorial check now "placing the first ring finishes it"), full tutorial walked through with screenshots (clean screen, lit ring tile, green box, done message, UI comes back), rebirth bar 50% / 100% + bounce + rebirth hint, console clean.

## 2026-10-03 (15:08 UTC) - Build a Nest: signs, boosts row, cleaner chest, loading wave, Studio fresh start - PUBLISHED by Claude (v48, confirmed)
- **Owner signs:** centred over the middle of each plot (70 studs up). Your own sign only shows when zoomed far out; other players' signs always show, so you can see friends' plots from yours (ref `BN ref - name signs over other plots.png`).
- **Leaderboard titles** raised above the pillar tops ("TOP 50 REBIRTHS" was inside the board, ref `BN - leaderboard title overlaps board.png`).
- **Loading screen:** the 5 birds bob up and down in a wave going left to right (ref `BN ref - loading icons wave.png`); click or tap anywhere to skip ("Click anywhere to skip" hint; the SKIP button is gone).
- **Active boosts bottom right** (ref `BN ref - boosts bottom right.png`): next to the friend boost, an icon per running boost with the time left above and "x2 Cash" / "x2 Luck" under it (2x Cash boost incl. the Community Chest boost, Server Luck). The old timer texts by the 2x Cash tile are gone.
- **Free chest cleaner** (ref `BN ref - free chest.png`): gold stud frame, brown panels and stepped lid, gold straps, round gold emblem with a dark keyhole, "FREE CHEST" in gold with "JOIN THE GROUP: $2.5K + 2x CASH!" in green (the ref says "like game and join group" - we only reward joining, Roblox rule). No z-fighting (band top 0.05 below the body top).
- **Studio fresh start:** every Studio play test starts as a brand-new player so the owner can test the tutorial each time (`C.StudioFreshStart = true` in NestConfig; set false to keep a Studio test save). Live saves are not affected.
- Tests: selftest 59/59, chests clear, screenshots of tutorial start, chest, boards, boosts, loading screen; click-to-skip works; console clean.

## 2026-10-03 (14:56 UTC) - Build a Nest: owner sign raised - PUBLISHED by Claude (v47, confirmed)
- The plot owner sign now floats at 70 studs (bottom edge ~54) so even the tallest nest (6x6 plot, 10 rings of 3 = ~30 studs + birds) never runs into it. Still only shown when zoomed out.

## 2026-10-03 (14:50 UTC) - Build a Nest: owner signs only when zoomed out - PUBLISHED by Claude (v46, confirmed)
- Owner: the plot name signs block the view in normal camera. Now each player's screen only shows them when the camera is zoomed out past 45 studs (`SIGN_ZOOM` in NestClient). Tested: hidden in normal view, shown zoomed out, hidden again zoomed in. Console clean.

## 2026-10-03 (14:47 UTC) - Build a Nest: owner name signs, chest text only on your plot, all chat pictures saved - PUBLISHED by Claude (v45, confirmed)
- **Owner sign above every plot** (ref `Reference Images/BN ref - plot owner name sign.png`): the owner's avatar headshot in a rounded gold frame with their display name under it, floating high above the back of the plot (anchor OwnerSignAnchor, 34 studs up), sized in studs so it reads from anywhere; removed when they leave. (Avatar pictures stay blank in Studio tests; they load in the live game.)
- **Community Chest "FREE $2.5K + 2x CASH!" text only shows for your own plot** (other plots' signs are hidden on your screen).
- **Every picture from the chats is now in the vault** (`Reference Images`, indexed at the bottom of [[Reference Images]]): 42 were already there, 7 new ones saved with clear names.
- Selftest 59/59, console clean, screenshots checked.

## 2026-10-03 (14:38 UTC) - Build a Nest: blocky studded birds - PUBLISHED by Claude (v43, confirmed)
- Owner ref `Reference Images/BN - blocky bird.webp`: birds are now built from studded blocks in code (simpler + matches the game's stud style better than the round Blender mesh): block head with a dark face mask, eyes on the sides, red beak with a black tip, white collar, block body, side wings with a small square, tail, grey legs + feet. Body/head take the colour of your best ring, wings/tail a bit darker. Wings (and their squares) flap from the shoulder and stay attached (measured). The Blender bird template was removed (its uploaded meshes stay in the group's assets, unused).
- Selftest 59/59, console clean, close-up screenshot checked.

## 2026-10-03 (14:32 UTC) - Build a Nest: leaderboards at both ends of the path + run faster outside your plot - PUBLISHED by Claude (v42, confirmed)
- **3 leaderboards at each end of the stone path** (owner ref 2026-09-26 ref 118: slate stud pillars with X-pattern caps, header, list, coloured "TOP 50 ..." title): TOP 50 CASH/S (green), TOP 50 REBIRTHS (red), TOP 50 TALLEST NEST (gold). Gold/silver/bronze #1-#3, names + values, scrollable list. Titles sized in studs so they never overlap; middle one a bit lower like the ref.
- Data: 3 OrderedDataStores `BuildANest_LB_PerSec / _Rebirths / _Height` (Studio: `BuildANest_LBStudio_*`), written per player every 2 min and on leave, top 50 read once a minute per server, display names fetched in one batch (vault: Data and Saving). RTBF Ordered Key templates added for the 3 live stores (7 templates now).
- **Run faster outside your plot:** walk speed 16 on your plot, 30 anywhere else, so the walk to the leaderboards / other plots is short. Tested 16 -> 30.
- Tests: selftest 59/59, boards clear of other parts, board filled with the owner's row after a refresh (screenshot), console clean.

## 2026-10-03 (14:25 UTC) - Build a Nest: bird wings fixed, silent selftest - PUBLISHED by Claude (v40, confirmed)
- Owner: "the way their wings flap is wrong, also their wings are not even attached". Cause: each wing's resting spot was kept in a weak-keyed table, and Roblox drops Instance keys from weak tables almost at once, so every frame re-measured an already-flapped wing and the wings drifted ~10 studs off (one floated in a tree). Now the rest spot is stored on the wing (attribute "Rest"), measured in the bird's upright frame, and the wing swings out a little from its shoulder (top inner edge). Measured: wings stay on the body; screenshot checked.
- Selftest is silent: during the test the server's pop-up remote is swapped for a no-op, so nothing reaches the tester's screen (a test pop-up had closed the offline popup and claimed it). Checked: offline popup stays open, cash unchanged. 59/59.

## 2026-10-03 - Build a Nest: Blender birds in, BIG Community Chest, price audit - PUBLISHED by Claude (place v37)
- **Blender birds are in the game:** imported by Claude through Studio's File > Import (driven by Windows UI automation), meshes uploaded under Swoozy Games, scaled 0.01 (Blender cm), turned upright (beak -Z). Saved as `ServerStorage.NestBirdTemplate`; every nest bird is a clone coloured by your best ring; wings flap from the shoulder. Screenshot checked.
- **Community Chest rebuilt from the owner's refs** (Request History 2026-09-28, ref 229-233): a BIG red chest (14 x 9, ~10 tall) with a gold stud frame, stepped lid and black lock in each plot's back corner, facing the spawn spot, "FREE $2.5K + 2x CASH!" above it (seen from 220 studs), and a glowing yellow dashed square in front whose dashes run round it; walking in opens the "Group Reward" popup (blue header + check icon like ref 229: "1. Join the Group!", reward, Join Group / Claim). Likes/favorites are asked for but never rewarded (Roblox rule).
- **Price audit (API):** all 4 passes + 14 products: game price = dashboard price, all on sale, all have icons, every id in the game exists on the dashboard.
- **Math check:** income, multipliers (rebirth +50%, friends +10%, 2x pass, 2x boost), offline 8 h cap, cash packs (base or minutes), rebirth x6, luck up to 16x (still every first roll affordable), money rounding - all consistent; selftest 59/59.
- Studio crashed mid-work; crash recovery kept everything except the bird's upright fix, which was redone and saved immediately.
- Note: the selftest fires real UI events; one of them closed the offline popup during the test, which claimed the owner's Studio offline cash (free claim, Studio test store only, live save untouched).
- Claude's browser got logged out after the restart (Creator Hub checks need the owner to log in there again).

## 2026-10-03 (latest) - Build a Nest: limited pack, Server Luck, gifting, Community Chest, ground fix - PUBLISHED by Claude (v35, 05:45 UTC)
- **Platform "texture glitching"** (owner screenshot): big flat plates cast shadows onto themselves, giving light/dark patches that moved with the camera. Ground, sand, cliff, path and plot plates no longer cast shadows (trees, fences, players still do). Screenshot checked.
- **FEATURED: Royal Nest Pack** (limited time, real end 2026-10-17 00:00 UTC, product 3716146269, 249 R$): 3 Royal Rings + 3 Cloud Rings (new pack-only "Exclusive" building rings that can't be rolled; they don't change your roll pool) + $25K. Card like the reference's Zeus Pack: "Limited Time!" badge, real countdown, contents, Robux button. Disappears when it ends.
- **2x Server Luck** (product 3716146224, 36 R$, like the reference card "1x > 2x, +15 minutes, Info (?)"): everyone in the server rolls with 2x luck for 15 min; buying again adds time. Announced to the server; timer under the 2x Cash tile.
- **Gift A Player** button in the shop header (like the reference): pick a player in your server, then a pass (2x Luck 135, 4x Luck 207, Faster Roll 117, 2x Cash 162 - same prices as the passes; products 3716146323 / 3716146421 / 3716146459 / 3716146500). Gifts are saved in their own store `BuildANest_Gifts_v1` (key = receiver's UserId, UpdateAsync, so a profile save can never overwrite a gift) and checked on every join. Can't gift yourself or a pass they already have. Own funnel "Gift".
- **Community Chest** in every plot (next to the mailbox): one-time +$2.5K and 2x Cash for 10 minutes for joining the Swoozy Games group (checked by the server). "Favorite the game" button too, but it gives NO reward: rewarding likes/favorites breaks Roblox rules (vault: Roblox Dev/Social and Multiplayer). Not tested by opening it on the owner's save.
- All 6 new products have house-style icons; managed pricing off.
- Birds in Blender: model made (simple round bird, crest, beak, wings, tail; `.tools/BuildANest/blender/make_bird.py`, FBX exported). Not in the game yet: Roblox can't import a mesh from a script, so it needs Studio's File > Import 3D (owner step, or Claude when Studio is in front).
- Tests: selftest 59/59 (new: pack rings, pack-only ring placement, server luck, no self-gift, gift mapping). Shop, gift and chest windows checked with screenshots; console clean.

## 2026-10-03 (latest) - Build a Nest: deeper plots, roll station into the open, icons, RTBF, new Rebirth + Index menus - PUBLISHED by Claude (05:26 UTC)
- **Nest moved back:** the biggest nest already almost touched the back fence, so plots are now 100 deep (was 92; width stays 92) and the island is 336 wide. The hub-side fence did not move; the nest sits 4 studs further back (biggest nest: 6.8 studs from the fence). Decor rules updated; nothing placed on the plots.
- **Roll station:** 32 studs toward the entrance, 32 to the side, with the lever on the INNER side so players at the lever stand in open space (third-person camera never pinned against the fence). Collect pad mirrors it on the other side (z -32). Lever 21 studs from spawn, nothing overlapping, 7.6 studs inside the plot edge.
- **Every product and pass has an icon:** Claim x3 (106549683208431) and 2x Cash 15 min (96621523093510) had Roblox's default image; new badge icons in the house style (`img/make_store_icons.py`, FredokaOne from Roblox's own font folder). All 8 products + 4 passes checked via the API.
- **Data deletion (RTBF) set up** in Creator Hub > Monitoring > Data stores > RTBF Deletion: 3 Standard Key templates `BuildANest_Profiles_v2 / global / {UserId}`, `BuildANest_Profiles_v1 / global / {UserId}`, `BuildANest_Studio_v2 / global / {UserId}`. Keys checked in the Manager (owner's key = `global / 3744109040`). Roblox now deletes a player's save automatically when they ask to be forgotten.
- **Owner Roblox user id: 3744109040** (ezeefu4), group Swoozy Games 33045014.
- **Index menu:** FOUND x / 8 with a bar + your luck; cards have a rarity-coloured strip with the odds (or Locked), the ring, name, rarity and "+$2/s" for rings you've found.
- **Rebirth menu:** now > after rows (Plot size 3x3 > 4x4, Build height 4 > 6, Cash x1 > x1.5) with icons, a progress bar to the cost, a button that says REBIRTH! or "Need $X more", and "You keep your nest and birds!". Updates live with your cash.
- Blender: owner OK'd using it for simple things (birds, materials) - "keep it highly simple, nice and clean". Not used yet.
- Tests: selftest 54/54, clearance checks, top-down + menu screenshots, console clean.
- Build height arrow now uses the "2nd Outline" 256px icon (109132652886153, owner request); installed, screenshot checked, published 05:29 UTC.

## 2026-10-03 (latest) - Build a Nest: roll station moved into the open, Max Players 6 - PUBLISHED by Claude (05:03 UTC)
- Owner: players spawned cramped next to the NEST PARTS station. It now sits in the open side of the plot, mirroring the Collect pad (both 28 studs toward the entrance, 28 to each side), so the spawn spot (Stand) is in open space between them. Checked: no overlaps, 31 studs from spawn, clear of the biggest (6x6) nest, 7.6 studs inside the plot edge. Top-down screenshot checked.
- Max Players set to 6 in Creator Hub (Places > Access > Maximum Visitor Count), confirmed on Roblox (maxPlayers 6). Matches the 6 plots.
- Selftest 54/54, console clean.

## 2026-10-03 (latest) - Build a Nest: longer tutorial, new lever, less crowded entrance - PUBLISHED by Claude (05:00 UTC)
- **No more "You got a Straw Ring! Open the Build menu..." popup** after every buy (just the buy sound). The tutorial says what to do the first time.
- **Tutorial explains more** (vault tips: one simple sentence per step, a big arrow above the target, end with confetti + "have fun"): each step now has a big line plus a small "why" line under it, and a bobbing down arrow above the target as well as the guide beam. Steps: Collect your cash (walk onto the green pad) > Pull the lever to Roll (each roll shows a random ring, rare rings make more cash) > Buy the ring / Roll again (honest price) > Open the Build menu > Tap a glowing spot > NEW: Your nest makes cash now, collect it > NEW: Roll for a better ring and buy it > confetti + "You did it! Have fun building!". Old saves skip the 2 new steps.
- **Lever like the reference** (`Reference Images/BAKZ - roll lever 2.png`, the owner's CAR PARTS picture): grey-lavender base, two side walls with round tops, the light-blue stick + red ball standing in the slot, grey rod to the pad. It is pulled back for the whole shuffle and springs home (elastic) on the reveal, together with the white flash and a burst of sparkles in the ring's rarity colour.
- **NEST PARTS title** now floats above the lever with a gold dice ("RNG") icon next to it, same FredokaOne font (like the reference's lucky block + CAR PARTS). The egg emoji is gone.
- **ROLL ODDS board removed** (odds are still in the Nest Index). **Collect pad moved further out** (12 studs further from the roll station). The mailbox label only shows up close and COLLECT within 80 studs, so signs stack less.
- Tests: selftest 54/54 (new: tutorial steps), overlap check (none), screenshots of the lever mid-roll and the tutorial; console clean.

## 2026-10-03 (latest) - Build a Nest: 6 R$ 2x Cash micro transaction, Collect pad ring, mailbox in every plot - PUBLISHED by Claude
- Owner: "just publish for me from now on". Claude now saves AND publishes (Alt+P in Studio) after tests pass; checked with Roblox's "updated" time (04:50 UTC).
- **2x Cash micro transaction** (reference: `Reference Images/2026-09-30 ref 248.png`, "+2x Power ONLY 4"): new product "2x Cash (15 min)" 6 R$ (id 3716139648, managed pricing off). Orange tile on the right of the HUD with the cash icon poking out, "2x Cash", green "ONLY" + Robux 6, and a timer above ("for 15 minutes" / "2x ON! 14m 32s"). Buy again to add 15 more minutes. Stacks with the 2x Cash pass. Own analytics funnel "Boost" (Tapped 2x Cash > Bought).
- **2x Cash signs removed** (the blue Robux boards at every plot + the hub). The 2x Cash pass stays in the Shop.
- **Collect pad:** the see-through neon square cut through its COLLECT sign at some camera angles. Now a solid round green pad with a ring of 16 glowing green dashes turning around it (like the reference's glowing pad); the sign sits a bit higher.
- **Mailbox in every plot** (the corner by the entrance, away from the roll station), facing into the plot; the one by spawn is gone.
- Tests: selftest 52/52 (new: boost doubles cash, buying again adds 15 min), overlap check on all mailboxes + pads (none), screenshots of pad, mailbox, HUD; console clean.

## 2026-10-03 (latest) - Build a Nest: Mega Nest removed, final icon, dimmer loading wallpaper, ring shapes in the shuffle
- **Mega Nest removed** (owner: "I don't like it at all"): the giant tree + nest, donate pad, world bar, the MEGA NEST bar at the top, the shared 2x cash boost and the golden egg rain are all gone (world, server, client, config, sounds). Cash multiplier = rebirths x friends x 2x Cash pass.
- **Final game icon** (asset 130323641453941, `Reference Images/BN - official game icon.png`) on the loading screen and the What's New card.
- **Loading screen:** the drifting icon wallpaper is dimmer (55% see-through on a dark background) so it isn't overwhelming; the big icon in the middle stays bright.
- **Shuffle shapes** (owner: "it doesn't change shape, it just looks the same"): the shuffle only uses rings you can roll (Twig and Straw for new players), which were nearly the same disc. Now every ring has its own podium shape: Twig = crossed sticks, Straw = straw tuft, Mud = 3 mud blobs, Leaf = 2 leaves, Feather = tall feather, Golden = gold crown spikes, Crystal = crystal fan, Rainbow = rainbow arc; rarer rings are a bit bigger. Each swap pops so you see it change with the sound. Nest rings are unchanged.
- The mystery box is now its own part (its "?" faces stay reliable). Fixed a per-frame error this caused while testing.
- Tests: selftest 50/50, roll shuffle + reveal + box screenshots, console clean. Owner's real offline popup ($16) showed on rejoin and was left unclaimed. Saved by Claude (Ctrl+S); owner republishes.

## 2026-10-03 (latest) - Build a Nest: "?" printed on the mystery box
- Owner: the question mark belongs on the box (blacked-out box with a real "?" on it), not floating. Now a white "?" is printed on every face of the black box and turns with it; the floating label is gone. It disappears once a ring is revealed. Screenshot checked, console clean. Saved by Claude (Ctrl+S); owner republishes.

## 2026-10-03 (latest) - Build a Nest: official game icon on the loading screen
- The owner's official icon (red bird + dice, `Reference Images/BN - official game icon.png`, uploaded as 98398901865470) is now the big icon in the middle of the loading screen and the drifting wallpaper. The wallpaper tiles touch edge to edge with no gaps (owner rule). The What's New card uses it too. Checked with a screenshot of the loading screen; console clean. Saved by Claude (Ctrl+S); owner republishes.

## 2026-10-03 (latest) - Build a Nest: full analytics ("a funnel for everything")
Data shows on the Creator Dashboard (Analytics) after release. Everything is logged on the server.
- **Funnels** (Analytics > Funnels, Roblox shows up to 10 tabs; we use 7):
  - Onboarding (once per new player): Joined > Collected Cash > Pulled the Lever > Bought a Ring > Placed a Ring > Placed 3 Rings > First Rebirth.
  - Roll (every roll): Pulled the Lever > Bought the Ring > Placed the Ring.
  - Shop (every time the shop opens): Opened Shop > Tapped Buy > Bought (which item is in the event's field).
  - Starter: Opened Starter Pack > Tapped Buy > Bought.
  - OfflineX3: Saw Offline Popup > Tapped Claim x3 > Bought.
  - Rebirth: Opened Rebirth > Rebirthed.
  - Codes: Opened Codes > Redeemed a Code.
- **Economy** (Analytics > Economy, currency "Cash"). Cash in: Collect, Offline, Code, Starter Pack, cash packs, Claim x3. Cash out: buying rings (per ring), Rebirth.
- **Progression:** "Rebirth" (level = rebirth count) and "Best Ring" (a new best ring placed, level = ring tier).
- **Custom event** "Rolled", with the rarity, so we can see how often each rarity comes up.
- Tests: selftest 50/50 (new: each shop open is its own session, every Robux item has a funnel). Studio log shows every event type firing with no errors. Saved by Claude (Ctrl+S); owner republishes.

## 2026-10-03 (later) - Build a Nest: no more "Too pricey" for new players + onboarding funnel
- Owner: "It says too pricey wayyyy too much, players would leave." Cause: new players had $100 but the first roll can be a Straw Ring ($300); the owner's Studio account owns 8x Luck, so it got Straw ~78% of the time (normal players ~31%). Fix: the first Collect now gives **$300**, enough for whatever the first roll gives, even with 8x luck. Odds unchanged (honest).
- **Roblox onboarding funnel** (Creator Dashboard > Analytics > Funnels, shows data after release): 1 Joined, 2 Collected Cash, 3 Pulled the Lever, 4 Bought a Ring, 5 Placed a Ring, 6 Placed 3 Rings, 7 First Rebirth. Each step is logged once per new player; saves from before release are skipped, so test accounts don't count.
- Tests: selftest 48/48 (new: any first roll is affordable, funnel only moves forward, old saves not counted). Console clean. Saved by Claude (Ctrl+S); owner republishes.

## 2026-10-03 - Build a Nest: roll animation, new podium + lever, offline earnings, HUD like the reference, trees
- **Roll animation (~4 s, Faster Roll = 2 s), drawn on each player's screen for every plot:** the lever pulls back and springs home, black silhouettes with a glowing white rim shuffle through your pool and slow down, the last one drops in with a bounce, a white flash shows its real colours, then the ring spins on the podium until you buy it or roll it away. Before a roll: a black mystery box with white edges and a "?", bobbing and spinning slowly. Buying makes the ring spin away and the box come back. The price sign stays hidden until the reveal; you can't buy during the roll.
- **Every visit starts with the mystery box** (owner: "there should be no twig ring to buy there in the first place"). Old saved offers are cleared on join.
- **Podium + lever restyled like the reference:** red pad, yellow trim, purple border with purple corner cubes, a white glowing disc (with a light) in the middle. Lever: purple round base with a dark slot, light-blue stick, red ball, a grey rod joining it to the pad.
- **Tutorial no longer gets stuck** on "Pull the lever to Roll!": if the ring is too pricey it says "Too pricey! Pull the lever again!" and points at the lever; nothing shows while the roll plays.
- **Offline earnings popup** after the loading screen (like the reference): "CASH: 261", green CLAIM and purple CLAIM X3 (25 R$, new product 3716134359, managed pricing off). Closing it any way claims the free cash. Offline cash no longer goes to the Collect pad.
- **HUD like Build and Kill Zombies:** top Nests/Home/Leaderboards bar removed. Left: Starter Pack + 2x3 square tiles SHOP / INDEX / REBIRTH / CODES / SETTINGS / HOME. Bottom-left: lightning + cash per second over a big green cash number. Bottom-right: friend boost + News. Bottom-middle: one BUILD button (key B); PICKUP (key Q) is inside the build panel. Mega Nest bar at the top. Leaderboard = Roblox's player list (Cash/s).
- **Trees** now turn by the golden angle (no two neighbours face the same way) and lean up to 5 degrees.
- Tests: selftest 45/45 (new: can't buy while rolling, buying clears the podium, offline claim, claim x3). Played: roll shuffle + reveal, mystery box, offline CLAIM ($100 + $261), B/Q keys. Console clean. Test cash removed from the owner's Studio save. Saved by Claude (Ctrl+S); owner republishes.

## 2026-10-02 (night, latest) - Build a Nest: sound effects (Claude picked, owner to listen)
- Owner asked Claude to find the sounds. Only Roblox's own sound pack and ProSoundEffects (Roblox's licensed partner) were used - many Creator Store "free" sounds are copied from other games (Poppy Playtime, Doors, Minecraft, Half-Life) and can be taken down. All 15 checked: they load in the game.
- New sounds (ids in NestConfig `C.Sounds`, one place to swap): button click (every tile), menu pop, collect cash (cash register), lever roll (whoosh), rare roll Epic+ (magic chimes), buy ring (Roblox purchase), place / pick up ring (soft wood blocks), rebirth (magic sparkle), code + cash packs (bell ding), Mega Nest full (kazoo fanfare), golden egg (coin jingle), Starter Pack + pass unlocked (chimes), refusals like "You need $50" (soft Roblox delete), loading-screen birds (small pop, rising pitch).

## 2026-10-02 (night, later) - Build a Nest: the owner's rocks
- The owner's rock (one 2.6 x 2.6 x 1.95 grey studded block) is now map decor with variations: 30 groups of 1-3 stones, different sizes (0.6-1.7x), turns, small tilts and 4 grey shades, sunk 0.15 so none float. Stones in a group are spaced by size, and groups keep clear of trees, the path, plates, fences, signs and spawn. Old blocky plot rocks replaced too. Original in ServerStorage.DecorTemplates.
- MapAudit: 0 clipping props; 0 rock overlaps (55 stones). Saved by Claude (Ctrl+S).
- Owner liked the plot's checker: the 4x4-stud checker is now on the lavender plot plates too, and a bit stronger + neutral (overlay 134161170868987) so it no longer looks stuck under the studs.

## 2026-10-02 (very late) - Build a Nest: shop, passes, products, badge, icons, music, settings, decor
- **Dashboard (created by Claude, owner said "do all the passes and only one badge"):** 4 passes on sale, managed pricing OFF (the price players see = the price in the shop): 2x Luck 135 (2005460632), 4x Luck 207 (2005892597), Faster Roll 117 (2008328551), 2x Cash 162 (2004530686). 6 products: Starter Pack 36 (3716122550), Tiny 23 (3716123816), Small 135 (3716123887), Medium 450 (3716124368), Large 780 (3716124998), MEGA 1620 (3716126098). One badge: "Welcome to Build a Nest!" (2528429728581800), awarded on join. Ids are in NestConfig.
- **Exclusive Shop** like the reference: CASH PACKS (4 cards + a big MEGA PACK "BEST DEAL!") and GAMEPASSES (2x Luck, 4x Luck, Faster Roll, 2x Cash cards with the Robux button). Cash packs give the base amount or that many minutes of your own cash (5 min to 12 h), whichever is more, so they stay worth it later; bigger packs always give more per Robux (selftest).
- **Luck:** 2x and 4x Luck stack (8x). Luck makes every ring except the most common one in your pool more likely; the Nest Index and the ROLL ODDS board show the odds with your luck.
- **Starter Pack** (left HUD, like the reference): $5K + 2 Leaf Rings + 1 Feather Ring (OP!), 36 R$, one time only, on sale for your first 24 hours (real timer, no fake countdown).
- **Settings** window: Music + Sound effects sliders, Roll confirmation (Off / Epic+ / Legendary+ / Mythic+: asks "Roll away your Legendary Feather Ring?" before you roll it away). Saved with your nest.
- **Music:** the owner's track 9039523277 loops (Settings slider). Sound effects still use the old placeholders (owner to pick, see Open Items).
- **Mailbox** by spawn: E opens Roblox's own "Share Your Feedback" box.
- **Icons:** every HUD/menu icon is from the owner's Free Icon Pack v3.1, always the 256px "1st Outline" file (owner rule). Left HUD is a 2x2 grid of square tiles: SHOP / REBIRTH / CODES / SETTINGS.
- **Nest Index** looks like the reference: a grid of cards with "1 in N" on top; rings you haven't rolled yet are a black "???" shape.
- **Map:** the owner's tree ("Ground tree 2") and grass clump ("Grass clump 15") are rebuilt in code with variations (size 0.95-1.7x, any turn, 4 leaf shades): 61 trees + 200 grass clumps on the open grass only (never on the path, plates, fences, signs, spawn). Everything uses the owner's stud texture ("Studs" MaterialVariant); canopies + grass use the owner's "Weld" texture. The checker is a see-through 4x4-stud overlay on the owner's studs. Originals kept in ServerStorage.DecorTemplates.
- **Loading screen:** about 2.9 s (owner: 2.5-3 s) with a green SKIP button bottom right.
- **Code review fixes:** Studio play-tests save to their own store (BuildANest_Studio_v2), never the real one; pass ownership is re-checked on every join; a product with no reward can never take Robux; the roll pop is animated on the client (no server tween traffic); the tutorial can't stop the HUD if the roll station hasn't loaded; What's New waits for the profile + loading screen.
- Tests: selftest 41/41 (new: luck odds, luck stacking, cash pack value, Starter Pack once + 24 h, unknown product never granted, settings range). Console clean.

## 2026-10-02 (late night) - Build a Nest: rolling, new look, loading screen (owner's Build and Kill Zombies references)
- **Rolling replaces the UPGRADES sign and the 5-minute shop.** Each plot has a NEST PARTS roll station: pull the lever (free, every 1.2 s), a random ring lands on the pedestal with "1 in N / rarity / price", press Buy to pay cash for it. You always see what you get before paying (no paid random items). The ROLL ODDS board shows the exact odds; the pool is your best ring +-2 tiers (new players: Twig 1 in 1.5, Straw 1 in 3.2). Rarities: Common, Uncommon, Rare, Epic, Legendary, Mythic, Secret, Divine. Epic and up get a big announcement.
- **Build menu** like the reference: a BUILD MODE panel on the left with your rings as tiles (x count + name), a red X to close. Tapping Build or Pickup again now really closes them (an old bug kept the mode on).
- **Tutorial:** Collect your cash -> Pull the lever to **Roll**! -> Buy the **Twig Ring**! -> Open the **Build** menu! -> Tap a glowing spot (names in green/yellow like the reference). A down arrow floats over your pedestal when you can afford the ring on it.
- **New look:** bright lime grass in a 4x4-stud checker, lavender build plates, faint studs on every face of every part (new "Studs" / "StudsChecker" MaterialVariants), brighter crisp lighting (more sun, a little more colour, almost no haze). Shiny rings (Golden/Crystal/Rainbow) are studded colour with a glowing band (full neon washed out to white).
- **Loading screen** (about 1.5 s): small game icons drifting diagonally, the big icon in the middle, 5 birds that turn from grey to red, then it fades. The icon is a real in-game shot of a big nest.
- **Menus:** still glisten on every window header + an icon poking out at the left; Store / Codes / Rebirth windows sized to fit (no empty space or scrollbar). Nests button opens the **Nest Index** (all rings, rarity, your odds, locked ones). **What's New** popup (opens once per update for returning players, News button any time). Friend boost is now a square tile with "+0%" and a tooltip, next to a News tile.
- **Store:** 2x Cash (49) and **Faster Roll** (49, rolls twice as fast) - both passes, ids still 0. Restock Now is gone with the shop.
- Welcome badge code is in (awards on join once the badge id is set).
- Tests: selftest 33/33 (new: odds add to 100%, new players roll Twig/Straw, pool follows your best ring, exact pick, "1 in N" text, buy needs a rolled ring, roll cooldown, buy needs cash). Played as a new player: collect -> roll -> buy -> build -> place. Console clean. Owner save reset to a new player.

## 2026-10-02 (late night) - +1 Anime Awakening: full play-test fixes - PUBLISHED as version 531 (7:38 PM, after the owner play-tested)
- Power pop-ups show the real amount: "+1.6", not a rounded "+1". With a boost such as VIP x1.5, the tutorial counter (x/10) was going up by the real 1.6 while the pop-up said "+1" (owner report).
- After your first Rebirth, the Rebirth menu closes by itself, so you see the game again and the arrow pointing at "2x Power ONLY 4" (it used to stay open with the "Skip Rebirth" Robux button).
- Level bar: the right side says "Rebirth!" once you're past the rebirth level (it used to say "Level 24 ... Level 20").
- Full play-test as a new player, all OK: tutorial (train, Stage 1, Win, buy Luffee, hatch egg) -> Daily Rewards -> Next Goal -> first rebirth -> Stages 2-6 -> Stage 6 boss line and outline -> every menu opens. Tests 67 / 340 / 33, console clean.

## 2026-10-02 (night) - +1 Anime Awakening: cleaner top bar + one font
- Top bar was too cluttered: Playtime Reward moved to the right (just left of the calendar/settings), and Lucky Spin is its mirror on the left. The boss timer and Next Goal have the middle to themselves. Phones use the same mirror rule.
- One font everywhere (FredokaOne): Punch / Heavy Punch buttons, the code box, and the lobby signs (FREE 15K POWER, EGGS, TRAINING ZONE; HEROES renamed FIGHTERS) in World 1 and World 2. The pixel font on the stage entrance signs stays (owner-approved map style).
- After the Studio crash, all of today's analytics fixes were checked and are still there. They are also saved as one re-runnable file: .tools/AnimeAnalyticsFix.luau. Tests 67 / 340 / 33.

## 2026-10-02 (night) - Build a Nest: full play-test, no code changes
- Played as a player: collect pad, UPGRADES sign (Buy prompt), Build mode + glowing spots, placing (+$2/s per Twig, birds sit on the stacks), Home, Nest Shop (timer, stock, Locked/grey prices), Store, Rebirth, Codes, Leaderboards, Mega Nest bar filling. Selftest 26/26, console clean.
- Studio crashed while restarting Play. After the restart all 3 scripts still match the vault byte for byte and the map is complete (World 920 parts). Selftest 26/26 again.
- The owner's save was reset to a brand-new player ($0, $100 waiting at Collect) and checked by rejoining. No test boosts or 2x Cash left on.

## 2026-10-02 (late) - +1 Anime Awakening: first rebirth + Stage 6 fixes (from analytics)
- **No pay pop-ups before your first Rebirth:**
  - The Revive/Revenge Robux screen, the special training bag pop-ups and the 10x Wins pad pop-up wait until after Rebirth 1.
  - Before that, the bags and the pad show a short message instead ("Special bags unlock after your first Rebirth!").
  - The Rebirth menu hides "Skip Rebirth" (Robux) until then.
- **Rebirth menu shows what you keep first:** a green line "You keep your Fighters, Pets, Items and Wins!" and a small line "Power and Level start over - with 2x Power!".
- **Rebirth button:** gets the "!" as soon as the tutorial is done and a rebirth is ready (until the first rebirth).
- **After the first Rebirth:** one bouncing arrow points at the cheap "2x Power ONLY 4" tile for 12 seconds. There is no buy prompt. The owner didn't like the big "REBIRTH! 2x POWER FOREVER!" text, so it was removed.
- **Stage boss:**
  - A line under the boss bar says "BOSS needs X Power. You have Y. Train or Rebirth!", or in green "BOSS! Hit the boss to win!".
  - The boss has a red outline that shows through walls.
- **Phone notification ask** ("Turn on Notifications", Roblox's pop-up) now only comes after a spin by a player who has rebirthed at least once. Brand-new players never see it.
- A Studio crash lost the first copy of these fixes; they were redone. Build a Nest had older scripts after the crash; reinstalled from the vault (tests 26/26).

## 2026-10-02 - Build a Nest v2 (Racetrack-style) + new game-page video
- Round nest: build spots are round, the twig rim is sized so every spot fits inside it, and on big rebirth plots the far corner spots drop out (the nest stays round). Plots got more room. Tests 26/26.
- Top buttons (Nests / Home / Leaderboards) all the same size and text size. Bird wings hinge at the shoulder and flap outward. Birds sit on top of the tallest stacks (max 4 per stack, never inside a ring or the rim). Owner's test save wiped back to a brand-new player; the Mega Nest boost from testing is cleared.
- Fixed parts glitching into each other (z-fighting): Mega Nest twig ring (neighbours now differ 0.1 in height/depth, round floor), plot nest rims, ring bands, dirt patches, fence corners (one post, crossing rails at different heights), flowers. Audit: 0 shared surfaces left.
- Build a Nest rebuilt to the owner's spec: cash per second, build nest pieces piece by piece on a 6-plot map, UPGRADES sign, 5-minute restock shop, offline cash, rebirth that grows the plot, codes, friend boost, Mega Nest. 24 tests pass; a fresh code review's 6 important findings fixed.
- +1 Anime Awakening: a real recorded gameplay video (no text, no music, no claims) for the Roblox game page: Marketing/AnimeAwakening_Gameplay_RobloxPage.mp4.

## 2026-10-02 - Build a Nest (new game)
- First playable version built in the "Build A Nest" place: island map, your own tree and nest, first egg hatches in 8 s, birds earn coins, 3 heights to climb (you stand in your nest), extra eggs, Mega Nest donations with golden egg rain + 2x coins for everyone, saving. Details: [[Build a Nest]].

## 2026-10-02
- **Paid random items (Roblox rule):**
  - Players in countries where Roblox restricts these (PolicyService says ArePaidRandomItemsRestricted) can't buy Robux eggs, crates, spin packs, Luck potions, the Starter Pack or anything that sells Wins. They see "Sorry, this item isn't available where you live." Free spins, free eggs and rewards still work.
  - Egg odds are now exact and include an active Luck potion: "(Luck x2)" on the egg, with a rounding note.
  - The Reward Crate and Starter Pack have an "Odds" button that lists every pet they can give.
- **Fighter, boss and item names respelled, same pronunciation:** Luffee, Dekku, Tanjirou, Nezukko, Zenittsu, Leevai, Kilua, Zorro, Itadorri, Denjii, Ichiggo, Narutto, Gonn, Toudou, Rengokku, Erren, Bakugou, Sasukke, Vejita, Gojou, Sung Jinwu, Maddara, Aizenn, Gokuu, Saitamma, Gear 5 Luffee, Ultra Instinct Gokuu, Kurama Narutto. Bosses: Sukkuna, Muzann, Kaidou (+ their items). Saves are unchanged because the internal IDs stayed the same. The pass names on the dashboard are renamed too.
- The Gear 5 pass description on the dashboard said "125% of your best fighter". The game gives a flat +500 Power per click, so the description now says that.
- Lucky Spin wheel shows icons instead of words: red/green/yellow potions, trophy with 2x / 10x, flexing arm for Power Boost, arm with 10x for MEGA Power, three potions for Potion Pack. The real chances stay on every slice. The icons turn with the wheel.
- Lucky Spin window restyled to match the other menus (orange header with the wheel icon, icon-pack X, dark glass with faint studs, studded square buttons).
- Lucky Spin button moved to the top, just left of the boss timer, the same size as Playtime Reward on the right. It follows the timer when a boss name is longer.
- Lucky Spin HUD button now uses the wheel icon from the Simulator Icon Pack (RNG/Wheel, rbxassetid://17368197534), still turning.
- LUCKY SPIN: new button under the gift. 1 free spin a day + 1 spin for every 20 minutes played in one session + spin packs (1 = 19, 5 = 79, 15 = 199 Robux). 8 prizes with the real chance printed on each slice (potions, Wins and Power that scale with you, rare Potion Pack and MEGA Power).
- VIP game pass (199 Robux): +50% Power and Wins forever + gold [VIP] chat tag. In the Store under "VIP".
- Roblox Premium members get +10% Power and Wins (Store card with a "Get Premium" button). (Note 2026-10-02: Premium Payouts actually ended in July 2025 - see Monetization Systems.)
- "Your free spin is ready" phone notifications (players 13+ who say yes after their first spin; max 1 a day).
- Like-goal sign removed (owner). Lucky Spin button moved to the empty area on the left above the Store: just the wheel, always turning, "!" when a spin is ready.
- Studio crashed before the spin/VIP/Premium/notification update was saved; all of it was rebuilt with the same dashboard IDs.
- Playtime rewards now count one session: the timer and claims start over every time you join (they used to reset once a day).
- Trailer made (16:9 + 9:16, 29 s, original music) - in Marketing/.
- Level-up messages moved below the Next Goal bar (they overlapped).
- Frost Egg ice crown shortened (it poked into its price label).
- Vault reorganized for all games: Home -> Game Dev Playbook (reusable) + one note per game.
- The first time a player can rebirth, the Rebirth menu opens by itself once (after the Daily Rewards pop-up), because only 24% of players ever found the rebirth.

## 2026-10-01
- Stages now go: normal enemies -> ELITE enemies (bigger, darker, red sparks, "Elite ..." name) -> boss + 3 elites, in every area of both worlds.
- Stage bosses show a big health bar at the top with their name, HP and what they can drop (3 items with real chances: 8% / 15% / 25%).
- Fighters menu: all World 2 fighters (Gojo, Ultra Instinct Goku, ...) now show their picture (their menu models were never made). The server now fills in any missing one automatically.
- Red "!" on Fighters/Quest only shows when there is something to do in that menu, and goes away after you open it.
- New Snow Egg (white, snow cap, blue scarf) and Frost Egg (icy blue, ice-crystal crown, frost band) models in the World 2 lobby.
- Map clean-up: 39 trees, rocks and grass clumps that were stuck in cliff walls/hills moved to clear ground (both lobbies, World 1 sakura stage, World 2 pine stages). Fixed flickering (z-fighting) on cabin roofs, gates, ice crystals, the reward chest, egg pedestal, portals and tree leaves. All tests pass.
- Portal fix: the swirl now fills the arch completely (no thin gap at the top).
- Portals redone (v2, after feedback "not over the top"): simple studded arch like the reference, a bit bigger than the original (about 12.5 wide x 13.5 tall), darker inner rim, square gems, light snow on top of the World 2 one, soft slow swirl. Both face their lobby spawn diagonally. World 2 = blue, World 3 = dark purple "Coming Soon". Tested: walking through takes you to World 2.
- Skipping the tutorial hides the Next Goal bar for good.
- Power boost flex icon now sticks out of the bottom-left of each tile, under the text (like the reference).
- Power boost buttons under the level bar (36 / 180 / 360), restyled to match the reference (yellow / red / rainbow).
- Auto Rebirth game pass + toggle above Power.
- "World 2 Unlocked!" big announcement.
- Next Goal bar: added, then only until first rebirth, shown in stages, moved to top of screen.
- Rebirth menu shows real multipliers (1x → 2x), "Ready to Rebirth!".
- Rebirth 2/3 easier (levels 20/32). Stage 6 needs 20K.
- Next Fighter card removed. Enemies despawn when you walk back past the stage sign.
- Phone fixes: menu taps (joystick was blocking them), SKIP no longer covers the calendar.
- Button press/hover on every button, numbers count up, menus pop open, egg popup fits phones.
- Win pad: no more missed claims or landing before the lobby loads.
- Lag pass: lobby showcase + pad outlines throttled.
- Calculation test (54 checks) added.

## 2026-09-30
- Full improvement pass: quests, boss queue, revive/revenge, settings, store rebuild, worlds menu, sounds, music.
- All 43 pets rebuilt (cube style), Dominus/Domortus/Neon redone from references.
- Lighting retuned. Animators fixed (others now see walking). Moves replicate.
- Start made easier (enemy HP ×1.6 not ×4; stages 3-5 eased; Basic Egg 5 wins). Damage numbers + knockback.
- Golden Emperor 3× best pet, stock 100.
- Boss escapes when arena is empty.

## 2026-09-29
- World 2 Frozen Peaks built.

## 2026-10-02 06:37 — Grok Bot vault sync
- Added Market Snapshot 2026-10-02, Discord and Patch Notes, Playtest Triage, [[Grok Bot Studio]]
- Updated [[Home]], Thumbnails and Icons (pre-publish checklist), Genre Playbooks (Steal An Egg CCU)
- Source: Trend Scout / Patch Writer / Thumbnail Coach / Playtest Triage + prior vault research (same-day)

## 2026-10-02 06:37 — Bot domain dumps folded in
- Added Trend Scout/ folder (README, Sources, Standards, intake, weekly template, marketing checklist, steal/raid snapshot)
- Upgraded Discord and Patch Notes + Playtest Triage from bot paste
- Added Pre-publish Thumb Checklist (Thumbnail Coach)

## 2026-10-02 06:44 — New bots
- Added Analytics Watcher, LiveOps Planner, Monetization Coach
- Roblox Fans at capacity (6); created Roblox Ops for LiveOps + Monetization (+ Analytics)
- Standing rule: bot learnings → this vault for Claude

## 2026-10-02 06:45 — Filed Analytics Watcher daily checklist → Growth/Daily Creator Hub Check.md

## 2026-10-02 06:45 — Tiny MTX playbook from research → Growth/Tiny MTX Playbook 2026-10-02.md

## 2026-10-02 06:46 — Filed Monetization Coach Cheap Hooks + LiveOps 4-week calendar

## 2026-10-02 06:46 — Analytics weekday reminder routine (10:47 AM PT)

## 2026-10-02 06:48 — Ideas/Batch 2026-10-02.md (10 named concepts)

## 2026-10-02 06:50 — Ideas/Batch B Kid Names (simple + monetized)

## 2026-10-02 06:51 — Competition filter + Batch C (no dice/anime roll)

## 2026-10-02 06:52 — Naming keywords + Batch D
- 2026-10-10 Egg VS Egg: BvB copy leftovers - Play bar avatar head + "+" circle, quest rows fade, coin icon 80, Money "+" no longer overlaps its button, Daily Claimed button 64 design px on phones, quest button text min 21; UI check iphone_14 + hd_1080 clean for these (no HIGH). Unknown-behaviour rows left alone.
- 2026-10-10 Egg VS Egg: UI check (economy) - no HIGH on 4 devices; text floor 18 px on phones, Shop/HUD/ODDS/Offer boxes resized (EggUI/EggShop/EggHud/EggSocial); 2 MED left (quest row names, Trade tab) - see [[UI Check 2026-10-10 (economy)]]. Installed + saved.
- 2026-10-10: Update codes UPD1-3 no longer expire (BvB codes never expire) - EggConfig only; goes into Studio with the next install.
- 2026-10-10 Egg VS Egg: Gift-a-player window now says "GIFT WHAT?" and lists live passes + the limited bundle (a lone item skips the picker); unreachable "Free Gifts" panel and its top button removed (EggShop/EggMoney/EggHud/EggSocial). Installed, selftest PASS, saved.
- 2026-10-10 Visual check round 5: Play-mode screenshots of fight powers, pick, XP bar, store, gift, board VS; issues in Visual Check 2026-10-10 (round 5).md (no code changes).
- 2026-10-10 Egg VS Egg: models round 6 - arena boxes stand straight (no 6 deg lean, EggBoard still on Screen.CFrame); every lobby stand rebuilt on one clean base (black edges, inset panel, blue neon band), round drum counters for Cracks/Flyers, clean purple Cracks crate, floating kite removed; Limited stand shows the live drop egg mesh + its Crack burst + Flyer wings + name/extras labels (EggWorld swaps it when the drop changes); giant floating eggs are real meshes (Dragon/Galaxy/Phoenix/Kraken) bobbing + spinning over rarity rings with name labels. Map check: no HIGH, 0 z-fight. Shots "EVE - Models round 6 before/after *". Saved.
- 2026-10-10 Egg VS Egg: UI polish - every animated button is AnchorPoint 0.5,0.5 from creation (popFx centres right after placement, positions kept); new U.press (same hover/press on hand-made buttons: window X, HUD gem +, Lv pill, PlayHead/PlayPlus, trade rows; tabs shade only) and U.pop (one pop for toasts, window messages, trade pop-up, party invite, +coins); toast/msg re-anchored on the same spot; window titles re-centred 2 px. UI check iphone_14 + hd_1080: 0 high ([[Egg VS Egg UI Check 2026-10-10 (polish)]]). Installed UI/Hud/Trade/Social, saved. Selftest 8/227 FAIL in bot matches (EggServer:1056 nil mul - not UI).
- 2026-10-10 Egg VS Egg: cosmetic prices vs BvB - daily Crack/Flyer Robux already = BvB (69/129/299, 149/399/799, all 3 tiers per kind; selftest added); crates 300/600 = BvB, Open 10 now 3,000/6,000 (no discount, BvB x10 unknown, audit r6 #8). Installed EggConfig + Cosmetics, cosmetics checks pass, saved. No Creator Hub changes.
- 2026-10-10 Egg VS Egg: HATCH REMOVED (owner) - eggs are single-life like BvB balls: one HP bar (100, tanks 110/120), one power all round, pop at 0 (no Crack/Hatch events, critter powers/fields/tutorial/inventory text gone; critter meshes kept unused); every egg 33-65% (4000-match table, avg 21.6 s, timeouts 7/4000); exact ties = Draw (BvB Tie); new BvB powers Harpoon/Reforge/Orbit (Narwhal/Armadillo/Planet eggs); snapshots routed by size (no Unreliable drops), Dice big number, Cannon orange, Zone see-through red. Local PASS, full install, selftest PASS 249, saved.
- 2026-10-10 Egg VS Egg: egg meshes v2 - all 60 eggs rebuilt smooth in Blender (lathe egg, crisp cut-in patterns, round eyes, features bent onto the shell, 1.7-4k tris), uploaded to the group, C.EggMesh updated (only that block), EggConfig + mesh cache installed, lobby/machine display eggs swapped, selftest PASS 249, board + pick checked. Previews: EVE - Egg mesh v2 *.png. Saved, not published.
- 2026-10-10 Egg VS Egg: models round 7 (BvB copy audit r7 rows 1-14) - matte slate-navy floor (no glass), floating bright-blue leaderboards (no posts/back, striped rank rows via EggWorld), decor eggs without ring/label at 1.3x, cyan glowing 2V2 cube, darker opaque sea, clean gacha glass (no posts, thin cap), plain navy stands (no neon rims), bigger arcade + joystick, pink BUY lid, white Cracks spark, wings on the Flyers box, big sparse chevrons on a grey path, neutral ambient/saturation 0; v2 meshes loaded, World rebuilt (1544 -> 1339 parts, arenas upright), map check 0 HIGH, selftest PASS, saved. Shots: EVE - Models round 7 before/after 1-7. Rows 15-18 (EggBoard) left for the QA owner.
- 2026-10-10 Egg VS Egg: single-life visual QA ([[Visual Check 2026-10-10 (single-life)]]) - pop, Draw (no words), Harpoon/Reforge/Cannon/Cell/meshes/lobby OK; EggBoard fixes: dice number tag was missing (now own part, rebuilt if lost), Zone see-through red (0.72, non-Neon rim), Blade/Thief knives (silver blade + brown handle), Golden reflectance (audit r7 Models rows 15-18 DONE). Local PASS, installed, selftest PASS 249, saved.
- 2026-10-10 Egg VS Egg: floating neon on v2 eggs - gen_eggs.py now raycasts every Neon overlay onto the finished mesh (BVH, stacks move as one) -> blender/snap.json -> generated C.EggMeshSnap, applied in C.EggMeshSpecs (scaled, so board/lobby/shop/every scale). Only Celestial's whiskers really floated (0.33); the other listed parts sit on their stalks/heads (old GAP list measured to the bare shell). Local PASS, EggConfig installed, selftest PASS 249, saved.
- 2026-10-10 Egg VS Egg: titles (BvB UPD6 Veteran) - C.Titles / C.TitlesEarned in EggConfig (Veteran = joined before C.LaunchWeekEnds; nil until launch day = everyone), server grants on load and keeps them (d.Titles, d.TitleOn, Act EquipTitle, attribute "Title"), coloured title over the head (EggMoney billboard) and a tap-to-change chip on the profile name bar; 6 title selftests. UI MEDs fixed: KO number, phone quest names/progress/rewards (2 lines, 18 px), Trade tab, Online cards (EggSocial). Cosmetics selftest no longer depends on test order. Selftest PASS 255; UI check iphone_14 0 high/0 med, hd_1080 2 false-positive med ([[Egg VS Egg UI Check 2026-10-10 (titles)]]). Saved.
- 2026-10-10 Egg VS Egg: EggBoard - Orbit moons now render (root cause: shot/orb pieces were removed and re-added to the scene every frame), KO chips stay in the box (slower, more drag), Harpoon = silver head + shaft + rope from the shooter. Selftest PASS 255, saved.
- 2026-10-10 Egg VS Egg: mesh round 8 (audit rows 2, 14, 15) - Narwhal/Armadillo/Planet now have smooth v2 meshes (recipes dumped with Lune `blender/dump_recipes.luau`); every egg add-on (ears, wings, horns, beaks, feet, teeth) is a smooth rounded box, protruding pieces stay rigid and attached; all 63 eggs re-uploaded (group), C.EggMesh/EggMeshSnap regenerated. New smooth flyer meshes for 10 flyers (`blender/gen_flyers.py`, EggConfig colours, 1.5x size = V.K), C.FlyerMesh + C.FlyerMeshSpecs, loaded by C.LoadEggMeshes; EggCosmetics V.flyerSpecs swaps the solid parts for the mesh (neon bits stay parts). Lobby egg models re-meshed in place. Local PASS, selftest PASS 255, saved. Previews: [[Asset IDs]] round 8.
- 2026-10-10 Egg VS Egg: round 9 look rows 1-7 ([[BvB Copy Audit 2026-10-10 round 9 - Look]]). Pick-screen Free / price / Reroll labels are big, white and bold-outlined (Reroll = 3 gems, not the retired product). Golden / Rainbow now show on the egg in every viewport (U.varGlaze, plus a Highlight in the aim preview). HUD left column re-fits after a window resize (short-window overlap fixed). Fight-box rim is dark navy, eggs are drawn 1.15x, flyer preview riders are scaled up, gacha globes are full. Local PASS, selftest PASS 255, UI check 0 high, saved.
- 2026-10-10 Egg VS Egg: round 10 playtest fixes ([[Playtest 2026-10-10 (round 10)]] rows 6-12). Added Update 4 with code UPD4 (100 coins). Rainbow viewport eggs now have a bright Neon glaze. Cactus shots look like real cacti (trunk, arms, spikes). Daily roll coins and "+N" wait until the roll lands. Machine pile eggs now fit inside the glass. Spender boards fade when the camera is behind them, and their frames are solid. Coins Prize Preview starts with its own best eggs. BEST VALUE still uses live prices (row 5 is the owner's, in Creator Hub). Local PASS, full install (WORLD), selftest PASS 255, console clean, saved.
- 2026-10-11 Egg VS Egg: performance check v2 on iphone_14 ([[Performance Check 2026-10-10 (v2)]]). Lobby draw calls 570 -> 294 (sea 4096 -> 2048, the water was 480 of them); 8 fights seen from the plaza send 47 -> 27 KB/s (spectator snapshots 20/10/7/5 Hz by distance, fighters still 20 Hz). Busiest fight OK, no unreliable drops, no ViewportFrame leak. Local PASS, install, selftest PASS 255, console clean, saved.
- 2026-10-11 Egg VS Egg: toon egg PROTOTYPE (Chick/Dragon/Robot): smooth lathe egg + painted 1024 px Pillow texture (SurfaceAppearance ColorMap), 1-2 clean add-ons, 2.3-2.6k tris; `.tools/EggVsEgg/blender/toon/`; Studio Workspace.ToonTest (vs v2); ![[EVE - Toon egg prototype.png]] - awaiting owner approval, live meshes unchanged.
- 2026-10-11 Egg VS Egg: toon eggs in the game - C.EggToon (Chick/Dragon/Robot) loaded as EggMeshes.<id>_Toon (MeshPart + SurfaceAppearance), C.EggMeshSpecs prefers them everywhere (board, picks, shop/rolls, inventory, trade, profile, HUD, lobby; no Neon add-ons / EggMeshSnap), EggBoard pool keeps the texture + status tints via SurfaceAppearance.Color, Golden/Rainbow lighter Highlight/glaze, KO pop OK; lobby DisplayDragon + Robot pile swapped (ToonDecorSwap.luau). ids_A/ids_B.json partly in (Alien, Armadillo, Megalodon merged + installed, 6 toon eggs live); as more land re-run `python -I .tools/EggVsEgg/blender/toon/import_toon.py`, install, `C.LoadEggMeshes()` in Edit, run ToonDecorSwap.luau, save. Local PASS, selftest PASS 255, Play match + menus checked, saved, not published.
- 2026-10-11 Egg VS Egg: all toon eggs live - import_toon.py merged ids_A (31, new deeper-blue Robot) + ids_B (30): C.EggToon covers all 61 eggs + Mood#1/#2, none missing; full install, C.LoadEggMeshes (61 new templates, 0 failed), ToonDecorSwap (37 lobby/pile eggs). Look check (lineup of all 61, Play pick cards + fight, shop gacha, lobby piles): colours rich, every face reads, no texture re-runs needed (Ghost pale by design, 0.25 see-through). Captures `EVE - Toon eggs live *.jpg`. Selftest PASS 255, console clean, saved, not published.
- 2026-10-11 Egg VS Egg: map build audit (read-only) vs BvB next to the toon eggs - [[BvB Copy Audit 2026-10-11 - Map Build]], 20 pieces; mesh candidates = gacha machines, mascot egg, Flyers crate, Cracks box, arcade; leftover Workspace.ToonTest eggs block the spawn view. Captures `EVE - Map build audit 1-7.jpg`. No edits, not saved/published.
- 2026-10-11: Join pads back to red (owner 2026-10-09 'they're red pads'), blue/red squares - EggWorldBuilder PadB + live place recoloured (92 parts), saved.
- 2026-10-11 Egg VS Egg: round 11 visuals audit (read-only) - [[BvB Copy Audit 2026-10-11 round 11 - Visuals]], 18 rows; top: Golden invisible on toon eggs, shop machine preview still part-box, pick screen too dark (no blur), grey pick buttons for new players, flat store tab icons. Captures `EVE - Round 11 *.jpg` (14). No edits, not saved/published.
- 2026-10-11 Egg VS Egg: round 11 visuals rows 2 5 6 7 8 9 10 (EggShop/EggHud/EggWorldBuilder; ToonDecorSwap also covers ReplicatedStorage.EggProps) - shop machine picture = lobby toon cabinet + packed pile on navy, Store tabs Eggs/Cracks/Flyers = real renders popping above, HUD "Inventory" with coloured icons and no tile gaps, slate arcade, limited stand sparkles + round feathers, bigger brighter 2V2 portal; spender titles verified. UI check 0 HIGH ([[Egg VS Egg UI Check 2026-10-11 r11 shop-hud]]), map check 0 HIGH, World rebuilt + ToonDecorSwap, selftest PASS 255, saved, not published.
- 2026-10-11 Egg VS Egg: r11 #6 follow-up (EggHud) - left tiles now copy BvB: white glyph Store / Inventory icons (uploaded 130142190193118 / 91518555610393) and 8 px gaps. Hud installed, checked on iPhone 14, saved, not published.
- 2026-10-11 Stack For Eggs: loop/economy/systems copy audit (read-only) - [[Stack For Eggs Copy Audit 2026-10-11 - Loop Economy Systems]], 28 rows; top: lifting undiscoverable (no first-weight step/hotbar weight), dead Gems rewards + Gems refunds, no NEW RECORD/FIRST STACK, unnamed 11-zone bar vs ref 13, no CLAIM/playtime (PlaytimeAll hook missing), no tutorial Mystery Egg, rebirth 8k vs ref 1k, wheel 20 min vs 24 h. No edits.
- 2026-10-11 Egg VS Egg: BvB rolling copy (EggShop draw + gacha buttons, EggCosmetics crates) - 1 roll = one big reel 5 s + 1.5 s hold, 2-9 = stacked reels 3.5 s, 10/100 = 5-row slot-reel grid in batches (one ViewportFrame per row), Skip / Skip All; result cards one per prize (xN, sunburst, Receive / Receive All), no summary / NEW tags; Open buttons two at a time with < > and C.BoxCost prices + 10% OFF only on sale; Cracks/Flyers tabs show coin + Gems crate (Tradable, act Crate kind count cur). Local check PASS; not installed (parent installs).
- 2026-10-11 Egg VS Egg: BvB video copy - FIGHT + MATCH FLOW (EggConfig fight/match, EggSim tests, EggBoard, EggMatch, EggServer) - every egg 14.3 speed (0.65 box/s, no ramp, no bounce loss) + radius 2.09 (0.19 box), Dash/Burst 2x for 1 s (red trail), 0.1 s white flash on both eggs + cyan spark, ring only on 10+ hits, no KO shake, damage numbers 0.5 s, KO = orange flash + 8 orbs; round limit 90 s with a top-centre "27.2s" clock only in the last 30 s, no sudden death; new 3 offers every round, "?" cards flip L-to-R 0.3 s apart (replaces the roulette), reroll 3/6/12 gems per match, All Eggs free once then a Pick Any card (no gem price); KO->pick 4.5 s, final KO->crown 2.6 s, crown screen 3.5 s (lobby ~6.2 s after KO, measured), win 100 (1v1) / 200 (2v2); 15 egg P retunes (all 36-62%). Local PASS, Play match timed, selftest: match rows pass (13 economy/cosmetics fails = economy agent WIP), saved, not published.
- 2026-10-11 Egg VS Egg: economy/rewards/rolling from BvB video numbers (EggConfig/EggServer rewards/EggHud/EggSocial*/EggProfileServer/EggCosmetics*/EggInventory/EggShop + selftests) - quests 100 each; Online 10m 100c / 20m x2 Coins 10m / 30m Pick Any / 45m 300c / 60m Coins gacha roll (rewards gain PickAny + Roll); Daily 30/Owl/50/30/100/50/Panda; welcome gift 3 Coins rolls (Claim card, 3 reels, old players skip); first-battle gacha Claim card; XP 20+10xLv, win 20 / loss 14 XP, loss 30c, flat win (no streak coin bonus); Lv2 = x2 EXP 15 min, UPGRADE! + Receive level card; crates coin 87/10/2.5/0.5 (Cracks 300/3000, Flyers 1000/10000) + Gems crates (Cracks 30/300, Flyers 100/1000/10000, 79/18/3); C.Sale.On toggles 10% OFF on Gems Open 10 (540/270/900); codes PROCESSING->SUCCESS/INVALID/CLAIMED + coin spray, no toast; top-centre reward toast pill; Fusion 6->Shiny, 6->Rainbow + serial, inventory Owned Classic/Shiny/Rainbow; BvB ? help text. Full install, selftest PASS 261, UI check iPhone 14 (Codes/Shop/Incubator clean), saved, not published. Audit rows marked DONE.
- 2026-10-11 Egg VS Egg: BvB Trade tab copy (EggTrade/EggTradeServer/EggProfile; EggHud tab pair already matched) - player rows open that player's profile directly (old Trade/Profile/Party pop-menu gone), other players' profiles show the Profile / Eggs / Cracks / Flyers tabs (others' tabs toast "Trade with X to see their tradable eggs"), their Lv + XP bar (new player attr `XpK`) and a big green Trade button (+ Party) in place of the Level-Up track; all trade rules stay server-side (Lv10+, pad/match, price level). UI check iPhone 14 + 1080p: panel text 12-13 px -> 18 px, "Trade Requests:" + CLOSE fit. Selftest PASS 261, console clean, saved, not published.
- 2026-10-11 Egg VS Egg: round 12 kid playtest + visual check after the BvB video fixes ([[Playtest 2026-10-11 (round 12)]], shots `EVE - Round 12 *.jpg`). Timings match BvB (pick 30, flip 0.3 s, reroll 3/6/12, KO->pick 4.5 s, crown 3.4 s, Open 1 6.5 s); fixes: lobby tutorial banner hidden under reward cards/rolls, tutorial pick line keeps the countdown, no second LEVEL N REWARD pop-up after the level card, Online Pick Any / gacha icons, Inventory title on every tab. Open: bot fights 9-17 s vs BvB 22-42, daily reel, no 1/7 bar, no bot 3-2-1. Local PASS, full install, selftest PASS 261, console clean, saved, not published.
- 2026-10-11 Egg VS Egg: round 12 open items ([[Playtest 2026-10-11 (round 12)]]) - fight length: aim made no difference, cause = 6.3 dmg/hit (BvB ~5) -> `C.Match.DmgScale` 0.7 on every hit + heal (tiny hits carried, ticks may show 1), Dice uses egg power, 6 egg P retunes; EggSimTest round-length check (PvP median 27.3 s / bot 27.0 s, 10-90% ~19-37 s), all eggs 33-65%, 90 s clock kept. Daily "N/7" bar, practice-bot pad 3-2-1 (VS screen BOT), welcome/first-battle cards show the Coins machine, aim arrow 1.5 egg widths, Store keeps its scroll after a roll; daily reel left as is. Local PASS, full install, selftest PASS 261, console clean, saved, not published.
- 2026-10-12 Egg VS Egg: round 13 ([[BvB Copy Audit 2026-10-11 round 13]]) - BvB has no UPD9 (API updated 10-05, wiki codes UPD1-8, new wiki pages = existing balls). On screen: bot 3-2-1 + BOT OK (pad panel now 'Players 2/2'), welcome/first-battle cards = BvB dark panel + fanned machine stack + blue Claim, Online 60 min = gacha machine icon, aim arrow OK, Store keeps scroll OK, bot rounds 23.8-39.2 s (median ~31), coin fly-in fires (hook, not by eye). EggHud/EggUI/EggServer/EggMatch. Local PASS, full install, selftest PASS 261, console clean, saved, not published.
- 2026-10-12 Egg VS Egg: full UI sweep ([[UI Check 2026-10-12 (full)]], 4 devices, HUD + 19 windows + toast/gift card/reels/pick) - 2 HIGH + 9 MED fixed: phone pick panel compact + bigger card lines (13->19 px), title/corner names fit, lobby reward cards hidden during matches, BvB short gift card capped to the screen, Profile level-reward names readable (EggMatch/EggHud/EggProfile); selftest PASS 261, saved.
- 2026-10-16 UFO for Eggs: every icon now matches the 2nd Outline icon pack style. The paw comes from the pack; Claude drew UFO, fence, price tag, scroll, trophy, box, dice, gem and speaker icons in the same style and swapped them in.
- 2026-10-18 UFO for Eggs: shop finished. One scroll with sections Exclusives, Gamepasses, Booster Packs and Cash (no tabs). Shop cards have no studs (menus keep studs on buttons). Green FREE tag on the Gift button when a gift credit is held. VIP gets a gold name tag and gold UFO trail. Gift races give a credit instead of a second charge. Buy prompts are blocked during a run. Test purchase of the 9 R$ Cash Pack in Studio: the Buy item prompt opens, money is granted (Studio test, not real money).
