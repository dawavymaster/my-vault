> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: owner-spec
status: active
updated: 2026-10-17
---
# Owner overhaul order 2026-10-17 (newest owner order: wins over older rows)
The owner sent 20 images plus a long master prompt (written by ChatGPT; "follow all the images very carefully").
Images: `C:\Users\<user>\Notes\Roblox\Reference Images\UFO for Eggs\owner\overhaul_2026-10-17\OVH_01..20`.
**IMPORTANT:** the owner's descriptions are TARGET BEHAVIOUR, not bug reports. Example: the Shop/Gift icon "twitch, grow slightly, return" is WANTED. Only things he says he dislikes or wants removed get removed.

## Image index (what each one shows)
| # | What | Use it for |
|---|---|---|
| 01 | Throw an Egg right-side HUD, phone portrait: a "STARTER PACK 3X VALUE!!!" offer (money bag + pet render + Robux price 18, rainbow text) above 3 square right-side buttons: egg (red tile), paw (orange tile) and a rainbow wheel "Spin (1)" with a red "!" badge | right-side HUD column + side offers |
| 02 | TAE Index window: blue studded title bar "Index: Normal", red X; left tab column of MUTATIONS (Normal, Gold, Diamond, Ruby, Toxic, Rainbow, Inverted, Shark Event...) with coloured text; 3-column cards (silhouette "???" or a pet render + $/s + "Normal Common"); a reward line "Collect 25 Normal Animals For +25% Money Boost!", a progress bar "4/25 Collected", and a big green "CLAIM ALL: $154.5k" under the window. The HUD is also visible: left 2x2 tiles Shop / Index (red "!") / Rebirth / CLAIM! (gift); "Slow Mode" toggle; stats Speed / Power / Money / Friend Boost +0% with icons; top-right "X2 SPEED [3 MINUTES]" offer | Index by mutation, whole left HUD |
| 03 | TAE Rebirth window: purple studded title "Rebirth", red X; Before/After columns with a white arrow; green money row x1 → x1.5 and yellow power row x1 → x1.25 (studded tiles); "Rebirth resets your Money and Strength!"; orange progress bar "Power 205 / 1k"; a green "Rebirth" button and a rainbow "Skip ⓡ117" button. Bottom: hotbar of 5 equipped slots (UNEQUIP X + pet icons with multipliers) | Rebirth window |
| 04, 05 | TAE animal close-ups (elephant / gorilla): blocky part-built, 2-3 flat tones, stud texture on the faces, clean bevel-like stepped shapes, chunky feet; tags above: weight "71.1 t", gender ♀ symbol, name, $/s | animal model quality |
| 06 | TAE pens with floating PLOT NAME displays: each occupied plot shows a big player avatar headshot/pose image + the player name above it in white bold text (e.g. "Calcailhas", "Bla", "Darling_BlueWalkr"); stalls with striped awnings | plot name billboard |
| 07 | TAE gift tile, claimable state: green "CLAIM!" text, gift icon with a shine sparkle | playtime reward tile |
| 08 | TAE hub overview: pens with wooden fences, a "Upgrade Pen" sign board on a post at each pen, a yellow equip pad, leaderboards (Time Played / Top Money) as stone slabs, stalls row, "Safe Zone" floor text, an arch, plus a podium-like big pet display "458/1000 QILIN 200%/s" | hub layout |
| 09 | TAE "Safe Zone" floor text: an orange/white shield icon + bold white "Safe Zone" text with a dark outline, on a yellow two-tone checker; along the edge a row of glowing white separated line segments | Safe Zone / launch zone |
| 10 | TAE "Welcome back!" offline window: blue studded title "Hey!", "Your animals earned:", a purple "Get $546.9k ONLY ⓡ11!" (Robux 2x offer) and a green "Claim $182.3k" | offline earnings window |
| 11 | TAE Speed Upgrade stand: a red stall with a striped awning + a mascot model; on the ground in front a GLOWING CYAN CIRCLE with the text "Speed Upgrade"; standing in it opens the menu. Another stall with a red circle "Sell" | Speed stand + glowing circle |
| 12 | TAE "Upgrades" window: blue studded title, red X; one row: shoe icon, "+1 Speed", "0 ▶ 1", green "$50" button and a yellow "ⓡ18" Robux button | upgrade menu |
| 13 | OURS: ground upgrade boards ("Bigger Pens 2 12K Cash", "Thrust Training Lv 1 2K Cash"): **REMOVE these ground pads** | remove |
| 14, 15 | OURS: Thrust / Speed trainers with the floating upgrade sign, "E TRAIN" prompt, "Stop Training" button | training interaction (keep the upgrade at the object) |
| 16 | OURS: hub statue (dino on a plinth, "$96K/s"), the UFO arch "UFO FOR EGGS", ground boards | the hub |
| 17 | OURS: the launch zone with "LAUNCH ZONE" / upside-down "SAFE ZONE" text, YOUR UFO pad, launch squares: must become TAE-style Safe Zone (shield icon + moving glowing segment strip) | the launch zone |
| 18 | TAE pen: "Upgrade Pen Level 1 > Level 2 $1k" sign on a post at the pen, yellow "EQUIP BEST ANIMALS!" pad; the player name "Bla" + "$68/s" over the player | pen upgrade at the pen |
| 19 | TAE empty pens overhead: no plot name on empty plots; "You make $0 Offline A Day!" banner | empty plots show nothing |
| 20 | TAE floor close-up: two-tone checker where each check is 4x4 studs; the stud texture is small square outlines | checker 4x4 |

## Requirements by area (short; full text below)
1. **Ground pads:** remove all ground upgrade pads. Upgrade AT the thing: pen sign at the pen (OVH_18), trainer sign at the trainer (OVH_14/15), stalls with glowing circles (OVH_11).
2. **Training:** interact (E / tap / gamepad button) to start; stay until you exit; exit by JUMP or by interacting again. Smooth position, animation and camera; no glitchy states.
3. **Speed stand:** a TAE-style stall plus a glowing circle; stepping in opens the Upgrades menu (OVH_11/12). **Thrust stand:** same approach but its OWN upgrades. The owner will send the Thrust menu reference LATER, so don't invent its final layout or contents; build the stand plus circle with a placeholder that clearly reuses the Upgrades window shell.
4. **UI/HUD:** bigger menus and HUD that match TAE positions and sizes (OVH_01/02/03/10/12):
   - left 2x2 tiles Shop / Index / Rebirth / Gift-timer, then stats at the bottom left
   - right column egg / paw / Spin, then side offers (Starter Pack, X2 Speed)
   - bottom hotbar of equipped pets
   - Shop icon twitch/pop animation (WANTED, smooth)
   - gift tile shows a countdown, then green "CLAIM!" with a glimmer
   - menu title bars use a studded texture with progressively darker stud shading and a subtle white fade at the top, on EVERY menu
5. **Pets:** REMOVE the follow pet (the owner dislikes it). Fix bad or misplaced animals: every animal stands properly on its podium/display spot. Animal quality like OVH_04/05. Smooth movement: no snapping, jitter or teleport; network-stable.
6. **Plots:**
   - The starting pen matches the references; the checker square is EXACTLY 4x4 studs.
   - Plot name floats above the plot with the avatar image + name (OVH_06).
   - An EMPTY plot shows NOTHING (no "Free Plot").
7. **Launch zone:** TAE "Safe Zone" treatment: shield icon + text, and a glowing separated line-segment strip moving to the RIGHT (OVH_09).
8. **Index:** organised by MUTATION tabs (Normal / Gold / Diamond / Ruby / our other mutations), not by area (OVH_02), with a collect-N reward plus CLAIM ALL.
9. **Rebirth:** window like OVH_03, plus a working rebirth.
10. **Everything:** a full polish pass of every system (tutorial ... saving ... performance).
11. **Players per server: 5.** Plots, systems and tests for 5 players; join, leave and rejoin.
12. **Monetization:** small, attractive side offers on the HUD (OVH_01/02) plus a cheap Starter Pack. Research-based; never fake revenue claims.
13. **Research:** Roblox front-page games 2026 (retention, onboarding, monetization...), and tools (plugins, skills, MCP, GitHub, Luau tooling). Label verified vs speculation.
14. **Subagents:** many specialised seats with master prompts; reviews; integration by the lead.
15. **Playtest plus bug hunt everything;** never claim untested work.
16. **Sound list:** where, trigger, style, duration, loop, layering. The owner finds the assets.
17. **Metrics:** use real data only.
18. **Final reply when everything is truly done and verified:** "okay, done, ok". Keep replies extremely short.

## Rulings that change older rows (Claude)
- The follow pet is REMOVED (owner dislikes it). This reverses the 2026-10-16 "follow pet" row.
- Max players is 5 (was 6). Keep 6 plots built if cheaper, but the server size is 5: change the place setting in Creator Hub (owner-approved by this order) and test 5 players.
- Training Redesign (Engine Test Cradle + Fin Garage) is superseded by: interact-to-train objects with their upgrade AT the object, plus TAE stall + glowing-circle stands for the Speed / Thrust menus.
- Index tabs are mutations, not zones. Zone-based Index completion rewards move to mutation "Collect N" rewards.
- The checker is 4x4 studs per square everywhere it applies to pens/plots. The baked StudsCheck8 variant (4-stud cells) is the match; StudsCheck16 (8-stud cells) on big floors must be checked against this rule. The owner's words are about the pen, but use 4x4 consistently unless it looks wrong on the long lanes.
- Ground upgrade boards: removed.

## Full owner text
Kept in the conversation of 2026-10-17. The sections above carry every requirement; when in doubt, ask the lead dev.

## Addendum 2026-10-17 (owner sent 5 more images, OVH_21..25)
| # | What |
|---|---|
| 21 | TAE **Playtime** window: blue studded title with a round clock icon, a green "Skip All" button + red X; a HORIZONTAL scroller of reward cards (timer on top like "46s" / "1m 46s" (pink when special) / "4m 46s", a big reward render (chest + "$500", pet + "$8/s", chest + "+20 CANDY" + "$2K"), a grey "Locked" button), a scrollbar under it, and "Next reward: 46s" under the window. HUD bottom-right: a "Gold" event coin tile with a timer "1:08" |
| 22 | TAE **Weights** window (= our THRUST menu): yellow studded title, red X; a HORIZONTAL scroller of big cards ("Small Normal" dumbbell render, "+2 Power/s", green EQUIP; next card "Big Normal" "+4 Pow..." with a rainbow Robux button "4..."), with an orange scrollbar handle |
| 23 | TAE hub: Top Rebirths / Robux Spent stone leaderboards, a "Fuse Machine 0/3" machine on a magenta glow circle, a "FREE REWARDS" chest on a yellow circle, the Sell stall (red circle) + Speed Upgrade stall (cyan circle); a top banner "Gold Event In: 49:21" (yellow slanted bar); pens with a blue sign post + yellow equip pad |
| 24 | TAE **Fuse Machine** window: purple studded title, X; "Bring 3 same Pets to Fuse", "Combines your 3 pets -- sometimes even better ✤!"; 3 "Empty" slots with green + buttons, pipes into a centre black silhouette, a green "3 Pet Left" button; a side tip card (3 small → 1 big pet "≈", OK!) |
| 25 | TAE **Free Reward** window: purple studded title with a gift icon, X; a left card "FREE Gift!" (Llama $70/s & +1 WHEELSPIN); "Requirements: 1. Like the Game! 2. Join the Group"; a green "Claim!" button. Top-right offer: "PRO PACK 5X VALUE!!!" (Robux 90) |

Owner words:
- **Thrust menu** = a horizontal scroller like the Playtime one (OVH_21) / the Weights one (OVH_22), but "a little longer so it looks nicer, just make it look nice". Thrust items (our "weights") give +N Thrust; EQUIP / buy.
- **Weather/map events:** events change how the MAP looks. Example: the gold event (more money) turns the map gold-styled. Recolour the map per event, client-side, never Lighting.
- **Add:** Fuse Machine (3 same pets -> 1 fused, sometimes better) and Free Rewards (Like the game + Join the group -> free animal + 1 wheel spin).

Rulings (Claude): "Like the Game" can't be verified by the API, so it's an honor checkbox. "Join the Group" is verified with Player:IsInGroup(owner group id); if the owner has no group yet, ask him for the id. Thrust items are cash-bought tiers; a Robux button only if the owner approves Robux stat items (money question pending).
