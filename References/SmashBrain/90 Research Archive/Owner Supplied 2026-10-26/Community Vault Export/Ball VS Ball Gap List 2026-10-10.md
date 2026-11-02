> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Ball VS Ball Gap List (2026-10-10)

Round-3 comparison of **Ball VS Ball** (BvB, universe 10685282333) against [[Egg VS Egg]] as it is today: `.tools/EggVsEgg/` files as of 16:08, plus a short read-only Studio check (Edit mode, no play test, no script edits, lock taken and removed).
Builds on [[Ball VS Ball Gap List 2026-10-09]], [[Egg VS Egg UI Diff vs BvB 2026-10-09]], [[Egg VS Egg Fight Spectacle vs BvB 2026-10-09]], [[Ball VS Ball Research]], [[Ball VS Ball Map References]] and the Changelog up to "fight spectacle" (2026-10-10). Owner rules: [[Design Rules]] "Egg VS Egg". I viewed every `Reference Images/EVE - BvB*` picture again. Nothing was downloaded or saved.

**Rule filter:** no fake crossed-out prices, never reward likes, Lighting is the owner's, no words in fights, eggs have no levels, fusion is cosmetic only, BvB fonts, exactly 3 picks. **OK?** = the owner decides.

## What I checked in our build
- Studio (Edit): 58 eggs (4 exclusive), 38 abilities, pick / aim 30 s / 30 s, 12 boards, 2,194 World parts, music 1840684529. The leftover `Workspace.MeshCheck` from the map check is **gone**. `ReplicatedStorage.EggMeshes` is empty in Edit (an egg-meshes agent is mid-change: EggConfig / EggServer / EggWorldBuilder were edited at 16:08 and are not in the Changelog yet).
- Code: EggConfig (odds, prices, quests, daily store, bundle, limited), EggServer (`BotWait = 12`), EggMatch (waiting card, overhead hearts), EggMoney (overhead crown), EggUI (sound ids), EggProfile, EggTrade, EggSocial, EggShop.
- BvB, new this round: the Roblox API (100.26M visits, 39.3k playing, 153.9k favourites, **still no update since Oct 5**, 25 players) and a guide confirming that **the pad's waiting panel has Invite + Leave** ([allthings](https://allthings.how/?p=173774)).

## Top 10 (ranked by player impact)
1. **Phone HUD is too small to read** (quest rows 5-13 px, left column at 0.41 scale). See B1.
2. **The overhead streak is a crown. BvB uses a flame + number** everywhere. See B2.
3. **No egg icon next to the hearts over fighters' heads.** See A1.
4. **No Invite button on the waiting card, and no "Duel with a friend" quest.** See A2.
5. **The limited bundle has no exclusive Crack + Flyer**, and the lobby display sells a different, older bundle. See A3 and B3.
6. **The Coins machine is still 60% Commons.** BvB starts at Rare. See B4.
7. **No weekly update rhythm yet**: we have only UPD1, BvB has UPD1-8. See A4.
8. **The KO boom is still Roblox's stock sound.** See B5.
9. **No game-page video or thumbnail tests.** See A5.
10. **The Daily Store is eggs only.** BvB's 4 slots mix ball, Explosion and Flyer. See B6.

---

## (A) Still missing vs BvB

| # | Gap | BvB (source) | Egg VS Egg should... |
|---|---|---|---|
| 1 | **Equipped-ball icon over fighters' heads** | In the lobby arena shots, each fighter has hearts plus a small icon of their ball over the head (a smiley next to "Rose 6", a bomb next to "Roise67", a web ball next to "tville777") ([[EVE - BvB arena board bombs.png]], [[EVE - BvB arena board spikes.png]]). People walking past can see who is fielding what. | ...add a 30 px egg icon (the picked egg's look, "?" before the reveal) to the right of the hearts row in EggMatch `drawOverhead`. Use the same `info` data as the corner portraits. |
| 2 | **Invite on the pad + a friend quest** | The waiting panel on a pad has **Invite** and **Leave** ([allthings](https://allthings.how/?p=173774)). The daily quest "Duel with a friend 0/1, x200" appears in every HUD shot. An avatar head with a "+" sits right of Play ([[EVE - BvB front of spawn.webp]]). What it does is unconfirmed; probably invite a friend to duel. | ...add an "Invite" button beside "Leave" on the EggMatch waiting card (reuse the Invite tile's `PromptGameInvite` code). Add a `Friend` quest ("Duel a friend", goal 1, 200 coins) that counts a real match against someone on your friends list. Hold the "+" by Play until a video shows what it does. |
| 3 | **Exclusive cosmetics in the limited bundle** | "LIMITED-TIME BUNDLE Lightwing: **Ball + Explosion + Flyer**", with View > and a price ([[EVE - BvB daily store + bundle.png]]). The lobby bundle display spins that bundle's items. | ...make the Nova Seraph bundle "Egg + Crack + Flyer": a violet star-burst Crack and a winged-seraph Flyer, both bundle-only and never in crates. Keep the gems / coins if the owner wants them. **OK?** |
| 4 | **Weekly updates with codes** | UPD1-8 in about 8 weeks, one 100-coin code each. A new limited Mythic about every 2 weeks. | ...plan UPD2 (with 1-2 new eggs plus an Updates entry) before launch week ends, and the next limited egg before Nova Seraph ends (Oct 23). This is ops work, not code. |
| 5 | **Game page media** | A preview video plus 2 thumbnails, which they test (10-09 list A11). | ...at launch, upload a 15-30 s clip (pick -> launch -> crack -> hatch -> flyer -> steal) and 2 thumbnails, then run Roblox's thumbnail test. |
| 6 | **"?" help button in the Store** | A grey "?" sits under the tabs ([[EVE - BvB gacha menu (Coins + Diamonds).png]]). | ...add a small "?" that opens a 3-line how-it-works card (machines, Tradable, Cracks / Flyers). Low priority. |
| 7 | **Round-end / Rewards card picture** | Still no BvB screenshot of it anywhere (searched again). | ...nothing yet. Grab a frame from a new BvB video before changing our card further. |

## (B) Different from BvB

| # | Difference | Egg VS Egg should... |
|---|---|---|
| 1 | **Phone readability.** [[Egg VS Egg UI Check 2026-10-10]] (iPhone 14): quest rows 5.5-13 px, Undone / Claim 37x20, "Free Egg +1" 8 px, ODDS text 6 px, store tab names 8-12 px. The left column is scaled to 0.41. BvB's lobby text stays at full size. Most Roblox players are on phones. | ...scale the quest panel and left column with the window fit, not the HUD scale, with text at least 12 px. Give quest buttons `U.tapConnect` pads. Then run the other 3 devices of the UI check. |
| 2 | **Streak icon.** Ours is a gold crown + number over heads (EggMoney). In every BvB picture it is an **orange flame + number**: over heads ("2 CoolestPersonEver" in [[EVE - BvB spawn smooth + black path.webp]]), in the player list and in "Best Streak" on the profile. The 10-09 "crown" came from a video frame where the crown was most likely an avatar hat. Our player list and profile already use the flame. | ...swap `U.ICON.Crown` for the flame icon in the overhead streak (keep the orange-gold number). Keep the crown on the Keep Streak offer only if the owner likes it. |
| 3 | **Two limited offers at once.** "Mega Egg Bundle" (449 R$, ends Oct 20) on the lobby BundleDisplay and Featured tab, plus Nova Seraph (799 / 1,599, ends Oct 23) in Events. BvB runs one limited bundle, and the lobby display shows that one. | ...point the BundleDisplay (spinning item + "Ends in" + prompt) at Nova Seraph, and retire the Mega Egg Bundle when it ends on Oct 20 rather than renewing it. **OK?** |
| 4 | **Coins machine odds** are still Common 60 / Rare 28 / Epic 9 / Leg 2.5 / Mythic 0.5. BvB's Coins gacha is Rare 79 / Epic 19 / Leg 2. Most coin rolls are duplicate Commons. | ...drop Commons from the Coins machine (starters and level rewards cover them), e.g. Rare 77 / Epic 19 / Leg 3.5 / Mythic 0.5. The menu shows the real odds automatically. **OK?** |
| 5 | **Sounds:** the wall tock is fixed, but KO / bomb is still `impact_explosion_03` (stock), played quieter. | ...add one custom crisp "pop-crunch" shell-break boom for the KO and bombs (owner picks or uploads it). |
| 6 | **Daily Store contents.** Ours: 4 eggs (2 coin, 1 coin-or-149 R$ Epic, 1 Legendary 599 R$) plus a separate Robux row of cracks and flyers. BvB: one row of 4 mixing a Legendary ball (599), an Explosion (299), a Flyer (149) and **one coin item** (a 2,000-coin flyer). | ...fine as is. Optionally put 1 Crack or Flyer into the main 4 slots so the daily row looks varied. Low priority. |
| 7 | **Quests:** our pool is Play 5 / Win 3 / Hatch 5 / Crack 15 / Steal 2 at 200-250 coins, plus a 15-gem all-done bonus. BvB has Duel with a friend / Win 3 / Play 10 at x200. | ...keep ours (Steal / Crack teach our hooks). Add the friend quest (A2). |
| 8 | **Practice bot after 12 s** (`K.BotWait`). BvB has no bots. | ...keep for launch. Raise it to about 20 s when CCU > 200. |
| 9 | **Egg look:** voxel creature eggs (owner rule), being moved to Blender meshes (not finished: `EggMeshes` is empty in Edit). BvB balls are smooth and glossy. | ...finish the mesh pass and re-check part counts and pick-card renders. Voxel style stays (owner rule). |
| 10 | **Gems machine** has Mythic 2.5 + Secret 0.5 on top of Leg 9. BvB has no Mythic in machines. | ...keep (owner wanted Secret show-stoppers in the Gems machine). |
| 11 | Kept on purpose (owner): game passes + gifts, decoy gem ladder, shuffled level rewards, Golden instead of Shiny, Crack -> Hatch two lives, STEAL, glass floor. | ...no change. |

## (C) Now matching (fixed since the 10-09 lists)
- **Ability damage, not bumps:** 35+ eggs have Bump 0, double KOs about 0, no draws (10-09 A1 / B1).
- **Fight spectacle:** every power has a look (Chomp teeth, Bouncy pips, Heal ring, Magnet tethers, Roar rings, Blizzard, Gold ting), green "+N" heal numbers, jagged bolts, quills, poison green glow, webs up to 8.
- **BvB signature mechanics copied:** Egg Carton = WDC number grid, Mama Duck = Snake tail, Crystal = Glass shards, Queen Bee = Hive, Mood Egg = Verity, Frying Pan = Zone, Easter Egg = Potion zones. Samey kits split up (Dash 8 -> 4 hatchers, Bouncy 5 -> 3).
- **Money copy:** Nova Seraph limited Mythic with serials, 799 / 1,599, Events tab, real end date. Robux Egg for the weekly top 50. Keep Streak 19 R$. Trading Sign 99 R$. Daily Legendary 599 / Epic 149 plus Robux cracks / flyers. Gem packs at BvB levels up to 9,999. Two 49 R$ daily gem deals. 25-player servers, private servers off.
- **Progression:** Lv 2-10 = 7 eggs out of 9 (2 Legendary). Day 3 exclusive Night Owl (Epic). Per-egg KO crosshair counter. Golden / Rainbow sparkles, frames and gradient names.
- **Gacha numbers:** Coins 600 / 5,400 (10% OFF), Gems 60 / 540, Gems odds Rare 55 / Epic 33 / Leg 9 (+ Mythic / Secret).
- **UI diff (all 20 rows):** wide font + heavy stroke on big buttons, BvB Play bar (276x60 lime), orange wide-font money, tile labels on the edge, Emotes 166x56 with R inside, 307-wide quest panel, store tabs with art poking out (Events blue), BvB pick proportions, Lock Aim gradient, bigger corner portraits / names / hearts, BvB window title sizes. "Empty gacha eggs" was a capture artifact, not a bug.
- **Lobby:** two islands, 5 + 5 boards, spender V + 2V2 portal + pedestals behind spawn, bundle display + group arcade at the path mouth, smooth mascot and eye-eggs, ~16-stud boxes framed at 85%, win TV with a crowned headshot, red / blue pad glow, BvB fonts on map labels. Map check: stand floors now only collide with fighters, the group sign top is capped, MeshCheck removed.
- **Fight glare:** client-only "BvB look" in the fight view (no sun rays / glare, matte box).
- **Already matched before and still OK:** pick screen (3 cards, Free All Eggs -> 9 gems, Reroll 3 gems, hidden picks), Lock Aim, HP numbers on eggs, red damage numbers, Cracks / Flyers crates 300 / 600, Gift menu (Codes / Daily / Online / Updates / Mails), daily slot roll with Skip, Online track (400 coins + x2 EXP + x2 coins), ODDS 9 R$ tile, 12 h offer, Starter pack, Invite "Free Egg +1", join-group free roll (no likes), Quick Join, 2V2 toggle, trading (Lv 10, Gems copies only, BvB popup text), player list with flame streaks, profile with left tabs + Best Streak flame + Level-Up Rewards track, loading screen (black box, two bouncing eggs, bar + %), music.

## Sources
[Roblox games API](https://games.roblox.com/v1/games?universeIds=10685282333) · [allthings trade / pad guide](https://allthings.how/?p=173774) · [allthings full guide](https://allthings.how/ball-vs-ball-full-guide-for-roblox-gems-money-and-store/) · vault reference images `Reference Images/EVE - BvB *` · earlier sources in [[Ball VS Ball Gap List 2026-10-09]].
