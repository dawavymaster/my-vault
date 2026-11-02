> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: whole game (appeal of Throw an Egg vs UFO for Eggs)
updated: 2026-10-17
round: R5
tags: [ufo-for-eggs, audit, tae-copy, appeal]
---
# TAE Copy Audit 2026-10-17 - R5 Whole Game
READ-ONLY comparison, no code touched. Owner order: "find the appeal of TAE and improve on it ... make everything more enticing ... do research ... do not hallucinate" ([[OWNER_FEEDBACK_2026-10-17b]], [[OWNER_OVERHAUL_2026-10-17]]).

## 0. Evidence rules (read first)
- **Our frames used:** `Screenshots\V13_*` (26 files) plus the newest V12 frames for moments V13 never shot (meter, launch, chase, hatch, guardian, free reward). **There are NO `V14_*` files** in `Screenshots\` (checked); this audit does not cover any V14 work.
- **TAE frames used:** OVH_01..25, TAEVIS_*, TAEMAP_*, TAECHASE_*, TAEUI_*, TAEMOD_* (named inline). TAE **sound is UNVERIFIED** everywhere (the GX capture has audio off, see `references\Throw-an-Egg-Chase-Moments.md`); any sound row is our design, not a copy.
- A row says "(V12)" when the only frame we have predates the R5 work; those need a re-shoot before anyone calls them open or fixed. Stills cannot prove motion, so motion claims are marked UNVERIFIED.
- Not repeated: R5 HUD rows 1-14, 16 (done and visible in V13_hud_1080p); R4 Juice rows 1-6 are only re-listed where a new frame shows their state (rows 35, 44, 45).
- **Stale-frame warning:** `V13_Fuse / V13_Index / V13_Playtime / V13_Thrust / V13_Upgrades` still show the "UFOs" left tile and the "UN" hotbar that R5 removed, while `V13_hud_1080p` and `V13_alive_hub` show neither. Either those five were shot before R5 or removal is not global. See row 10.

## 1. What makes TAE appealing (all from frames; no revenue or retention numbers are claimed)
1. **Core fantasy = chunky mythical animals, big and proud.** Blocky 2-3 tone animals with stud faces (OVH_04/05), a gold wyvern with folded-plane wings (TAEMOD_01/43), a giant red T-rex dwarfing the avatar (TAEMOD_41), a pegasus walking at avatar scale (TAEMOD_45), a King Shark on a plinth in the hub (TAEVIS_31, TAEMOD_12). The collection is the point.
2. **The egg is the rarity chase.** The thing you throw is a named, rarity-coloured egg ("Mythic Egg", "Divine Egg 28x", TAECHASE_05, TAEMOD_24) so the gamble happens on the lane, not in a menu.
3. **A multiplier count-up is the reward moment.** 1x ticks up 1.01 -> 37x, ease-in, the egg grows until it fills the screen (TAECHASE_06..09); longer for bigger numbers (Chase Moments: 7x = 2.0 s, 37x = 4.75 s).
4. **Landing is a spectacle.** Light column + counter freeze (TAECHASE_03), rarity-colour shockwave over the whole screen (TAECHASE_04), smoke + crater tiles (TAEVIS_16, TAECHASE_17).
5. **A scripted 3 s chaser shot, then a hard cut to running home.** Wave far down the lane with an "Extra Fast" tag (TAECHASE_10/11), snap behind the player (TAECHASE_12). Tension without any button.
6. **Constant motion and "numbers going up".** Pets wander in the pen with floating "+$157" (OVH_08, TAEMOD_16), egg timers tick, offline banner "You make $1.6B Offline A Day!" (TAEMOD_24), Speed/Power/Money are three always-visible counters (OVH_02).
7. **Hatch is a pen event, not a menu.** Egg models grow on the pen with a clock timer and "E Skip Egg" prompt (TAEMOD_23/24), a big egg bursts with a "Hatch" prompt (TAEMOD_14/16), a Growing Eggs panel with Grow All (TAEUI_22, TAEMOD_05).
8. **A distinct palette per biome and a progress bar that sells the journey.** 13 named zones on one bar with a headshot marker and a climbing Luck counter (TAEMAP_08, TAECHASE_04); candy, sakura, volcano, space, hacker each look different (TAEMAP_11..24).
9. **Events re-skin the whole map.** Gold event recolour sweep far-to-near in about 0.5-1 s, coin tile + feed line appear (TAECHASE_25/26), gold sand, gold crater (TAEVIS_12, OVH_23); the arch counts down "Gold Event In" (TAECHASE_27).
10. **Social flex is everywhere.** Plot billboards with player avatar + name (OVH_06), stone leaderboards (OVH_23, TAEMAP_25), rarity text over a carried egg visible to others (TAEMOD_24), a giant community plinth "458/1000 QILIN 200%/s" (OVH_08), Friend Boost +0% row (OVH_02 label; its exact rule is UNVERIFIED).
11. **Interaction objects are readable from far.** Striped stalls with big glowing coloured rings (cyan Speed, red Sell, yellow Free Rewards, magenta Fuse; OVH_11, OVH_23).
12. **A "something to click" HUD that never nags.** Red "!" badges, gift timer to "CLAIM!", Spin timer "23h 6m", small pulsing offer tiles on the right edge (OVH_01/02, TAECHASE_09). Monetization sits at the screen edge, never in the lane.
13. **One toy-brick visual language.** Every surface has studs, 4-stud checker, brown X-brace fences, stepped trees (OVH_20, TAEVIS_44..47). It reads as one object, so colour can be loud.
14. **Pacing = short loop, long chase.** Throw (about 5 s) -> count-up (2-5 s) -> chase (3 s) -> run home -> pen income -> egg hatch timer ("15m 0s") -> repeat; the long timer is the reason to come back or pay (Chase Moments, TAEMOD_23).
15. **Collection scaffolding.** Index by mutation with collect-25 boost and CLAIM ALL (OVH_02), Fuse Machine (TAEMOD_03/44, OVH_24), Weights stall scroller (OVH_22), daily/playtime reward rows (OVH_21, TAEUI_05/08).

## 2. Gap table vs our CURRENT frames
Severity H = a first-session player feels it / broken or contradictory; M = polish a kid notices; L = nice to have. Effort S = under 1 h, M = a few hours, L = a day or more.

| # | area | TAE (frame) | ours (frame) | fix (concrete) | sev | eff |
|---|---|---|---|---|---|---|
| 1 | HUD top bar | gear, 31, "UPD 3" small pill (OVH_23) | gear, 31, scroll, **"UPD" text pill**, gift in every V13 frame (owner item 40 asks icon only + hover) | Replace the pill with a 40 px round icon, tooltip "UPD" on hover/long-press, click opens update logs; keep red "!" dot only for unread | H | S |
| 2 | HUD / arch sign | arch shows the NEXT event countdown (TAECHASE_27 "Gold Event In") | arch sign reads "Gold Rush Soon!" in the Gold Rush, Toxic, Ruby, Hatch2x and Meteor frames, i.e. also **while Gold Rush is live** (V13_event_GoldRush) | Drive the arch from the same event state as the bar: live event -> "<Event> LIVE" in event colour; idle -> "<Next> in m:ss"; never "Soon" while active | H | S |
| 3 | HUD event tile | coin tile with timer matches the event (TAECHASE_26, OVH_21) | tile label/icon looks one event behind in 3 of 5 frames: Hatch2x shows "Ruby" egg, Ruby shows "Toxic" gem, Toxic shows "Gold" blobs (Meteor and GoldRush match). VERIFY: could be shot order | Build the tile from the active event id in one place; selftest asserts tile.id == active.id | M | S |
| 4 | HUD left tiles | tile says "Rebirth" + red "!" when ready (OVH_02, OVH_23) | tile says "12%" (V13_hud_1080p), word "Rebirth" gone, so players do not learn the name | Always label "Rebirth"; show the % as a thin bar under the icon, pulse + "!" at 100 % | M | S |
| 5 | HUD hint text | tutorial text ends after tutorial (TAEUI_06) | "Claim your Index cash!" caption + bobbing yellow arrow over Index sit in the same spot in every event frame | Show once per claimable state, fade after 6 s, re-arm only when new cash is claimable | M | S |
| 6 | Monetization order | first offer = Starter Pack 3X VALUE, R$18 (OVH_01), later Pro Pack R$90 (OVH_25) | first-session frame (V12_hatch_plotname, money $4) already shows **PRO PACK 5X R$90**; V13 shows X2 CASH R$9 alternating with PRO PACK | Sequence: X2 Cash (R$9) -> Starter (cheap) -> Pro Pack only after first rebirth or $X earned; one offer on screen at a time | M | S |
| 7 | Monetization tiles | limited themed egg tile "CURSED EGG HALLOWEEN R$180", "UNDERWATER EGG LIMITED" (OVH_23, TAEMOD_03) | no limited-time themed egg tile in any frame | During each live event add a 5-minute "<Event> Egg LIMITED" offer tile on the right edge (our Meteor/Gold/Ruby eggs); price band owner-approved | M | M |
| 8 | Social growth | "Friend Boost +0%" with a green "+" (OVH_02, OVH_23); rule UNVERIFIED | row reads "Money Boost +0%" with a "+" icon (V13_hud_1080p); nothing tells the player friends help | Rename to "Friend Boost", "+" opens Roblox invite prompt (SocialService), +x % per friend in server (design our own number) | M | M |
| 9 | HUD layering | event bar, offline banner, plot name are separate lanes (OVH_23) | V12_hatch_plotname: "Ruby Night" bar sits ON the offline banner text and the plot name "Bla"; V13_hud_iphone14: banner text peeks around the Welcome modal | One vertical stack with fixed y slots: event bar, offline banner, toast; plot name stays world-space | M | S |
| 10 | Process | n/a | V13_Fuse, Index, Playtime, Thrust, Upgrades still show UFOs tile + "UN" hotbar (see section 0) | Re-shoot all five after R5 and add Rebirth, Spin, Free Reward, Pets and Growing Eggs windows, which have **no V13 frame at all** | H | S |
| 11 | Menus: title bars | studded title, darkening studs, white fade (OVH_02/03) | Index/Thrust/Upgrades/Playtime titles read as flat blue/yellow gradients at 1578 px (V13_Index); studs only faintly visible on Welcome back | Ship the stud tile at 2x density with 25 % darker bottom rows; verify at 1578 and 844 px | M | S |
| 12 | Menus: Thrust | big weight renders that change per tier, rainbow R$ button on the next card (OVH_22, TAEMOD_39) | first two cards use the **same grey capsule render** (Tiny Thruster, Puff Jet); third card clipped; X sticks out past the right edge (V13_Thrust) | One ViewportFrame render per tier, growing in size/colour; clamp the X inside the frame; add R$ rainbow button only if owner approves | M | M |
| 13 | Menus: Index | card shows a big pet render with a $ pill over it (OVH_02, TAEMOD_28/35) | cards are small renders with text stacked under (V13_Index); first card art only about 30 px tall | Enlarge the render to 60 % of the card, put "$0.8/s" in a pill over the lower third; CLAIM button full width | M | M |
| 14 | Menus: Upgrades | one compact row (OVH_12) | window keeps a dark **empty lower half** (V13_Upgrades) | Auto-size to row count, or add Luck / Pen / Egg Speed rows so the window is full | M | S |
| 15 | Menus: Shop | tabs filled; every item has art (TAEUI_23..27) | cards are strong (rays, rainbow R$, V13_hud_shop_boosters) but top-right says **"Gift(soon)"** and Exclusives (first tab) is empty per STATUS (pass ids 0) | Hide Gift until built; open on Boosters or a filled tab; get the real pass ids from the owner | H | M |
| 16 | Menus: Welcome back | readable on phone (OVH_10 is PC) | iPhone 14 frame: modal is cropped, the **Claim $ button is half off the bottom**, banner text collides above (V13_hud_iphone14) | Size modal to 80 % of safe height, scale text with a UIScale, keep Claim pinned inside the frame | H | S |
| 17 | Menus: Playtime | cards vary: money, pet, chest, candy (OVH_21) | cards repeat $288 / x2 Thrust / $288 (V13_Playtime) | Mix reward types: mini egg, chest, boost, pet egg; make the 5th card "special" with the pink timer | M | S |
| 18 | Menus: Spin | wheel plus two spin-pack tiles under it ("+3 Spins R$19", "MEGA DEAL R$89"), 23h timer (TAEUI_12) | HUD icon only; **no V13 frame of the wheel window** (STATUS says glow/chase lights/ticks built) | Re-shoot; confirm 2 spin packs + timer sit under the wheel; no popup stacking after a win | M | S |
| 19 | Map: hub density | hub is full: pens with animals, stalls row, boards, trees, plinth, leaderboards in view at once (OVH_08, OVH_23) | overhead (V13_layout_overhead): 5 small pens in a **huge flat lime slab**, rest empty; walking space dominates | Shrink hub depth about 35 %, enlarge pens, add 3 prop clusters (tree grove, pond, rock stack), put a plinth/statue on the axis | H | M |
| 20 | Map: navy slab | small blue sign board on a post at pen edge (OVH_08, OVH_18) | a **navy/black studded slab fills 35-50 % of the view** next to the avatar (V13_alive_hub, GoldRush, Toxic, Hatch2x frames). Object not named in the frame; probably the Upgrade Pen sign or its back face | Identify it; sign = 8 x 5 studs max on a post, back face hidden or lighter, rotated to face the pen gate | H | S |
| 21 | Map: stall circles | thick coloured ring per stall, 10 studs, readable (OVH_11/23) | circles read as thin white/yellow dashes along the ground in event frames (V13_event_Meteor, Toxic) | Filled translucent disc + pulsing ring, colour-coded: Speed cyan, Thrust orange, Sell red, Free yellow, Fuse magenta | M | S |
| 22 | Map: stall labels | stall names are floor text + world tags (OVH_23) | far stall labels ("Speed Upgrade", "Thrust Upgrade") are tiny and "Fuse Mo..." / "0/" is cut by the egg HUD tile on the right (V13_event_Meteor) | Scale labels with distance up to 1.6x; move Fuse/Free stalls left of the HUD safe band | L | S |
| 23 | Map: ambience in view | trees, balloons, tall props in every hub direction (TAEMAP_26, TAEVIS_09) | windmills sit on the far wall (V13_layout_overhead) and are not in the spawn sight line (V13_alive_hub); only trees show | Put 2 balloons + 1 windmill + a drifting UFO in the first-person arc above the stalls | M | S |
| 24 | Map: biomes | 13 zones incl. Volcano, Sakura, Space, Beach, Hacker (TAEMAP_08..24) | 8 zones (PIP PASTURE ... SUGARPOP LAND bar, V12_chase_SafeZone_strip) | Add Space (our theme), Volcano, Sakura as zones 9-11 after the economy sim agrees; reuse biome kit | M | L |
| 25 | Map: zone bar | player headshot marker on the bar, Luck climbs (TAECHASE_04) | brown nut marker, "Luck x1.0" (V12_launch_luck) | Use the player's headshot circle as the marker | L | S |
| 26 | Map: Safe Zone text | upright text with shield, glowing moving segments (OVH_09, TAEVIS_17) | seen from the pad the floor text reads **mirrored/upside-down** (V12_chase_SafeZone_strip); moving segments not provable in stills | Re-orient the decal so it reads upright from the launch side; shield icon left of text | M | S |
| 27 | Map: NPC | King Shark NPC with dialog bubble (TAEUI_31) | no NPC in any frame; a Starhoof showcase only (STATUS) | One alien shopkeeper NPC at the Free Rewards stall with 3-line dialog and a daily deal | M | M |
| 28 | Map: community goal | plinth "458/1000 QILIN 200%/s" (OVH_08) | none | Server-wide "Meteor charge" bar on the hub UFO arch, fills from every hatch, pays a server boost | M | M |
| 29 | Map: cosmetics | Trails shop (TAEUI_13), rainbow trail on lane (TAEVIS_41) | no trail / cosmetic frame | UFO exhaust trails as cheap shop + free-reward items; show on the lane for everyone | M | M |
| 30 | Pens: name tags | tags small, fixed, rarity-coloured (OVH_08); overlap only at camera range (TAEMOD_03) | V13_layout_player: **"Flufflé Lamb" tag is about 3x bigger than the others and sits on top of two other tags** ("Wobblechick", "Uncommon $2.0/s"); player name "@ez..." clipped at the top | Clamp tag scale 0.6-1.0, show full tag only for the nearest 3 pets, fade the rest to name + $/s; stagger y by pet index | H | M |
| 31 | Pets: scale | giants tower over the avatar (TAEMOD_41/45) | lineups V13_mystical_zone3/5/8: Legendary+ about 1-2x avatar height, kitsune/sprite/djinn are smaller than the dummy; no V13 pen frame of a Legendary+ | Check the pen size curve in a frame; make Mythic+ at least 3x avatar, Secret 5x (ceiling already 24 studs) | M | M |
| 32 | Pets: model posture | wings as folded planes angled up (TAEMOD_43), tails and legs shaped | Thunderbird and griffin wings are straight "T-pose" bars (V13_mystical_zone5, zone3); phoenix arms same | Angle wings 35 deg up/back, add a 2-bone flap in the idle animation | M | M |
| 33 | Pens: plot billboard | avatar render + name over the plot (OVH_06) | V13_layout_player shows "@ez..." text and a green COLLECT button; avatar headshot not visible (STATUS says UNVERIFIED) | Confirm the headshot loads in play; fallback silhouette; billboard 30 % larger | M | S |
| 34 | Pens: Legendary+ life | no aura on pen pets (Content Plan Mystical note) but egg landings glow (TAEMOD_21, 27) | AuraColor/AuraKind attributes exist but the pen sparkle is **not built** (Content Plan Mystical "Not built") | One Rate 2-4 emitter per Legendary+ pet using AuraKind; Low FX off | M | S |
| 35 | Run: landing | light column, counter freeze, shockwave, count-up to fill the screen (TAECHASE_03..09) | **no V13 landing frame**; V8_8_run_landed_candy_9250 is the last; R4 Juice rows 1-2 (column at t=0, tick sound) unverified | Film landing at t=0 / 0.25 / 1.6 / 3.0 s; implement R4 rows 1-2 if missing | H | S |
| 36 | Run: chaser readability | wave with "Extra Fast" tag, 3 s hard cut (TAECHASE_10/11) | V12_guardian_emerge_RUN: the chaser is a plain green cube with two arms and yellow orbs; no face, no tag | Give the guardian big eyes, a "Honk!" / "Extra Fast" tag and a rumble; keep the 3 s cut | M | M |
| 37 | Run: meter text | one label "Tap to Throw!" (TAEUI_16) | two overlapping captions "Tap on the green!" + "Press anywhere to set your launch power!" under the UFO (V12_meter) | One caption, bigger | L | S |
| 38 | Hatch | big egg grows on the pen, "E Hatch" prompt, burst with pets and a tag (TAEMOD_14/16) | **no V13 hatch frame**; V12_hatch_plotname shows only a toast "NEW! Wobblechick added to your Index!" and a small pet; owner item 31: hatch feels uneventful | 1.5 s hatch beat: camera dolly, rarity-colour light column from the egg, pet scale-pop 0 -> 1.2 -> 1, name tag slam, confetti by rarity; see Idea A | H | M |
| 39 | Hatch: timers | clock + "15m 0s" over each growing egg, "E Skip Egg" with R$ (TAEMOD_23/24) | skip/timer over eggs not visible in any V13 frame (Grow All exists in the Shop) | Confirm a per-egg timer + skip prompt on the pen egg; R$ price only per owner | M | S |
| 40 | Events: colour | gold event keeps 3 hues: orange sand, red walls, blue sky (OVH_23, TAEVIS_12) | Ruby = everything one red (fence, ground, sky, avatar, V13_event_Ruby); Gold Rush = one yellow wash (V13_event_GoldRush). Value contrast lost, owner "too bright" | Tint 55-65 %, keep sky as a separate hue, cap saturation, keep a darker ground vs wall | H | M |
| 41 | Events: Meteor | n/a (our own event) | Meteor frame is a purple night with **no visible meteors** (V13_event_Meteor) | Streak meteors across the sky every 4-8 s, glowing crater pickups on the ground; see Idea C | M | M |
| 42 | Events: purpose | event coin feed + tile (TAECHASE_26); what the coin buys is UNVERIFIED | event is a multiplier + timer; nothing to DO during it | One event action: collect 10 event tokens (hatch/throw drops) -> a bonus egg | M | M |
| 43 | Events: banner | gold bar with strong lettering (OVH_23) | bar is a plain gold rectangle with text, no event icon (V13_event_*) | Add the event icon at left, sliding gold shine; keep the owner's moving gold outline | L | S |
| 44 | Sound | UNVERIFIED (no audio in captures) | R4 Juice row 6: 78 of 125 sound ids had no caller; stills cannot show if fixed | Re-grep callers, then wire Reveal tiers, EventStart_*, Wheel*, Claim; one sound per moment | H | S |
| 45 | Reveal ladder | rarity colour in tag and egg name (TAECHASE_05, TAEMOD_29) | R4 Juice row 4: Epic uses the Rare sting, sparkle count flat; unverified in V13 | `Reveal<Rarity>` per rarity and burst counts {6,10,16,24,32,40,40} | M | S |
| 46 | Pen motion | pets wander; income floats (TAEVIS_13/30) | owner item 43 says animals did not move; a still cannot show motion | Record a 10 s clip of one pen before closing the item | M | S |

## 3. Improve on TAE (IDEAS ONLY, not owner orders)
- **A. Tractor-beam hatch.** The growing egg lifts into a UFO beam over the pen, spins, then a rarity-coloured beam lowers the pet in. Beam colour = rarity gives the TAE "light column" (TAECHASE_03) a theme TAE cannot copy.
- **B. Alien visitors.** A small friendly alien wanders the hub every few minutes and leaves a free egg or cash if you tap it (pop sound + trail). Gives a reason to look around; cheap to build with an existing model.
- **C. Meteor Shower as a hunt.** During the Meteor event meteors streak down and leave glowing craters; touching one gives cash or an event token. Turns a passive 2x into movement (row 41/42).
- **D. Constellation Index.** Each mutation tab is a star chart; every collected animal lights a star, tab completion draws the constellation and pays the collect-N boost (OVH_02 rule, our skin).
- **E. UFO as the flex object.** UFO parked on a hub stand with beam strength by tier; others see your tier and beam colour (we already have stands and tier meshes, V13_ufo_tiers).
- **F. Space zones that change the rules.** Zones 9-11: low gravity glide, rings that boost, a moon with craters. TAE has one Space biome; ours can be the headline.
- **G. Guardian as a character.** Name it, give it a personality bark ("HONK!") and a near-miss slow-mo, so being chased is funny and shareable.
- **H. Community meteor charge** (row 28). A server-wide bar on the arch that every hatch fills; at 100 % the whole server gets a short boost and a sky event.

## 4. Top 15 next fixes (ranked by feel-per-hour)
1. Hatch event beat (row 38, Idea A).
2. Landing beats + re-shoot (35): the single biggest TAE moment is unproven in V13.
3. Event colour contrast + arch sign + tile id (40, 2, 3).
4. Hub density and scale (19).
5. Name tag overlap/scale clamp (30).
6. The navy slab blocking view (20).
7. Re-shoot stale V13 windows + missing windows; UPD icon-only (10, 1).
8. Shop: hide "Gift(soon)", fill Exclusives (15).
9. Welcome-back Claim clipped on phone (16).
10. Sound callers (44, 45).
11. Mystical scale + wings (31, 32).
12. Offer order + limited event egg (6, 7).
13. Thrust per-tier renders + X clamp (12).
14. Stall circles bigger and colour-coded (21).
15. Zones 9-11 starting with Space (24).
