> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Ball VS Ball Gap List (2026-10-10, round 4)

Round-4 comparison of **Ball VS Ball** (BvB, universe 10685282333) against [[Egg VS Egg]] as of 16:47 on 2026-10-10.
Builds on [[Ball VS Ball Gap List 2026-10-10]] (round 3) and the Changelog entries above it: BvB gap items 2-8, selftest 184, Sound Kit + no music in matches, Blender meshes. Owner rules: [[Design Rules]] "Egg VS Egg". I viewed the `Reference Images/EVE - BvB*` pictures again, plus [[Ball VS Ball Research]] and [[Ball VS Ball Map References]].

**New this round: real frames from this week's BvB videos.** I looked at the YouTube storyboard frames (view only, nothing downloaded or saved) of:
- BemmyBlock, "i got MY FIRST MYTHIC BALL" (1 day old)
- Default, "HUGE WINSTREAK" (10 h old)
- STUD, "#1 LEADERBOARD" (Oct 8)
- SSundee, "BALL vs BALL is CRAZY" (Oct 8, a brand-new account)
- GOOBER GANG, "ROBLOX BALL VS BALL"
- squareheads, "3 Idiots Gamble"

These videos finally show **the round-end screen**, the **new-player flow** and things added in the Oct 5 update.

**Studio check (Edit only, lock taken and removed, about 1 min):** 58 eggs, music 1840684529, codes UPD1-3 present, `EggMeshes` holds 120 meshes, 1,533 Workspace parts, HttpEnabled false.

**BvB stats:** still **no update since Oct 5** (API `updated` 2026-10-05). 100.36M visits, 38.7k playing, 154k favourites, 25 players per server. UPD8 is still the newest code.

**Rule filter:** no fake crossed-out prices, never reward likes, Lighting is the owner's, no words in fights, no WIN / LOSE words, eggs have no levels, fusion is cosmetic only, BvB fonts, exactly 3 picks. **OK?** = the owner decides.

## Top 10 (ranked by player impact)
1. **Round end is different.** BvB has no Rewards card: the camera goes straight back to the lobby, coins fly into the counter and an XP bar slides along the top. Ours stops on a "Rewards" card with Play Again / Lobby. See B1.
2. **No "Select Mode" window and no parties.** BvB's Play opens 1V1 / 2V2 cards plus a "My Party 1/4" column ("Your party will teleport together"). See A1.
3. **No "ADJUST YOUR AIM - 25" / "WAITING FOR OPPONENT - 23" title** over the aim screen. See A2.
4. **No board countdown.** BvB's pad board shows "VS" while you wait, then a giant 3-2-1 with both avatars before the camera moves in. See A3.
5. **Gems gacha has no Open 100.** BvB's Diamonds machine sells Open 10 / Open 100 with a big draw grid and Skip. See A4. **OK?**
6. **No "?" help window.** BvB's says "Rarity means rarity, not strength", what decides a fight, and what "locked" means. See A5.
7. **No trade values.** BvB's inventory detail shows a **RAP** (gems) and a **Price History** button. See A6.
8. **Fusion copies have no entrance effect or kill tracker.** BvB Shiny = "look + entrance FX, tracks kills"; Rainbow adds a serial. See B3.
9. **The Daily Store and limited window look different.** BvB's Lightwing window has "Ball only" / "Complete bundle" rows, a Gift button, a turning preview, and a Daily Store refresh timer. See B4.
10. **Still ops-only:** weekly updates (UPD4+ and the next limited before Oct 23), plus game-page video and thumbnail tests. See A7 / A8.

---

## (A) Still missing vs BvB

| # | Gap | BvB (source) | Egg VS Egg should... |
|---|---|---|---|
| 1 | **Select Mode + Party** | Pressing Play opens a "Select Mode" window: a left column "My Party 1/4" (your head + 3 "+" slots) and two big cards, **1V1** (red + blue ball) and **2V2** (four balls), with "Your party will teleport together." and a red X (BemmyBlock). The bottom bar's toggle reads "1V1" or "2V2" (Default). 2v2 pads say "0 / 4 PLAYERS Win 100". | ...add a party: invite friends from the player list or with a "+" slot, up to 4. When the leader presses Play, the whole party joins one board: 2 = same side in 2v2, or both sides of a 1v1. Then make Play open a small Select Mode card (1V1 / 2V2 + party column) in place of the separate 2V2 toggle. Bigger job, **OK?** |
| 2 | **Aim-phase titles** | "ADJUST YOUR AIM - 25" (thin wide caps, top centre) during aim, then "WAITING FOR OPPONENT - 23" after Lock Aim (Bemmy, STUD, Default, squareheads). | ...show the same title in the pick title's spot: "ADJUST YOUR AIM - N", then "WAITING FOR OPPONENT - N" once you lock (EggMatch aim panel; reuse `pickTitle` styling + WIDE font). These are menu words, not fight words, so the rule allows them. |
| 3 | **Board screen while waiting + countdown** | Waiting: the arena board shows your avatar + "VS" + an empty slot, with a "1 / 2 PLAYERS Win 100" billboard and Invite / Leave buttons. When the 2nd player joins, the board shows both avatars, hearts and a giant **3 -> 2 -> 1** before the camera zooms in (Bemmy, STUD, squareheads). | ...draw the waiting player's headshot + "VS" on the board's front screen, then a 3-2-1 number with both headshots before `camToBoard()` (client only, server timing unchanged if it fits in the existing join delay). |
| 4 | **Open 100 on the Gems machine** | Diamonds gacha: Open 10 / **Open 100** (STUD: "Open 10 600 / Open 100 6000"). The draw shows a big grid of all balls with a Skip button. Coins machine: Open 1 / Open 10. | ...add Open 100 (5,400 gems, the same 10% off) to the Gems machine only, drawn as a fast grid with Skip and the best rarity glowing last. Big whale button. **OK?** |
| 5 | **"?" help window** | A popup with sections: "Rarity means rarity, not strength", "What decides the outcome?", "What does a locked ball mean? Locked = you own and can use it, but can't trade it. Gifted or free balls are auto-locked; balls from gacha purchases trade freely", "What's the point of having more balls?" plus OK (SSundee). | ...add a "?" in the Store and Inventory that opens a 4-section card in kid words: what rarity means, what decides fights (pick + aim + luck), Tradable vs locked eggs, why collect. Raised from low priority (round-3 A6): new players see it. |
| 6 | **Trade value: RAP + Price History** | The inventory detail of a tradable ball shows "RAP [gem] 40" and a blue **Price History** button (SSundee, STUD). | ...after launch, log each finished trade's gem-equivalent per egg. Show RAP (the average of the last 20) + a small price-history line on Tradable eggs in the inventory and trade window. Skip until trading has volume. |
| 7 | **Weekly updates** | Still UPD1-8 (UPD8 = Oct 4-6). No new update since Oct 5. | ...UPD2 + UPD3 exist now. Keep one small update per week with a code, and line up the next limited before Nova Seraph ends (Oct 23). Ops. |
| 8 | **Game page media** | Preview video + 2 tested thumbnails. YouTubers' thumbnails all show 2-3 big faced balls, one chained or spiked, with no text. | ...at launch: a 15-30 s clip + 2 thumbnails (big eggs with faces, one action, no text), then run Roblox's thumbnail test. |
| 9 | **Music / sound detail** | Still unknown: every video has the creators' own music over it, and no site lists BvB's audio. | ...nothing. Our Sound Kit + "music fades out in matches" (owner rule) stands. |

## (B) Different from BvB

| # | Difference | Egg VS Egg should... |
|---|---|---|
| 1 | **Round end.** BvB (Bemmy at about 5:55, Default at the end): when the match ends, the camera is already back on the lobby view. The winner's board becomes a **win TV** (blue screen, gold crown, the winner's ball + name, green banner). Gold coin icons **burst across the screen and fly into the coin counter**, and an **XP bar "Lv 30 ---- Lv 31"** fills at the top centre. No card, no buttons: you're free to walk or press Play. Ours: a navy "Rewards" card (+Coins / +XP / Streak) with Play Again / Lobby, which closes after 20 s. | ...replace the End card with BvB's flow: `camBack()`, then a coin burst (8-14 coin icons from screen centre into the coin label, the counter ticking up), then a thin XP bar at the top (Lv N -> N+1, fills, a pop on level-up) for 2.5 s. Keep the streak as the overhead flame number (already there). Drop Play Again (Play is on the HUD). The win TV crown already matches. |
| 2 | **Pick screen extras.** BvB: "Select Any Ball - 26" opens a grid of all owned balls with red NO / green YES. The cards appear one by one: for a moment only the first is drawn and the other two are black "?" silhouettes (Bemmy). Ours: PickAny grid window. | ...fine. Check that ours confirms with NO / YES the same way. Low priority. |
| 3 | **Fusion copies.** BvB: filters All / Classic / Shiny / Rainbow. Shiny = "Shiny look + entrance FX, tracks kills". Rainbow = "Rainbow look + entrance FX, unique serial number". "Confirm Fusion! Your materials include a trade-locked ball. The resulting ball will also be trade-locked." Ours: Golden / Rainbow looks with sparkles; the KO counter covers all copies of an egg. | ...add a short **entrance effect** for Golden / Rainbow copies when the egg appears in the box (gold or rainbow ring + sparkle burst, 0.6 s, client only). Give Rainbow copies a serial (#N, like Nova Seraph). Add the trade-lock warning if a Fusion uses non-tradable copies. Golden stays (owner rule). |
| 4 | **Limited bundle window + Daily Store.** BvB Lightwing window: "Ends in 8d 22h", "Ball only" row with price, "Complete bundle" row (Ball + Explosion + Flyer, each with "#0001"-style serial art), green price + **Gift** button, and a big turning 3D preview on a dark pedestal with "Custom Preview". The Daily Store shows "Refreshes in 22:49:1x" and mixes balls + explosions + flyers; the 4th slot (Zone Ball) has a gold coin price. Ours: Events tab card with both items, Daily Store eggs + a separate cracks / flyers row. | ...give the Nova Seraph card a turning preview of egg + Nova Burst + Seraph Wings and a Gift button (we have gifting). Show a "Refreshes in" timer on the Daily Store. Mixing a crack or flyer into the main 4 is still optional. |
| 5 | **Streak over heads.** BvB: flame + number over the head in the lobby ("🔥1", "🔥5"). Ours: the same since round 3. | ...matches now (moved to C). |
| 6 | **New-player flow.** SSundee's fresh account: 30 coins, straight into the lobby. A "Like + Join Group / Advanced Ball Gacha +1" sign, the "Lv 3 Reward" pill, no tutorial arrows seen. The first pick shows "Free" over All Balls. BvB teaches with the "?" help popup instead (A5). Ours: a full guided first match (owner rule 2026-10-08). | ...keep our tutorial (owner rule). Add the "?" help (A5) for the "why did I lose" questions. |
| 7 | **Practice bot after 12 s.** BvB has none. Every video shows real opponents in seconds at 38k CCU. | ...keep for launch. Raise it to about 20 s above 200 CCU. |
| 8 | Kept on purpose (owner): passes + gifts, decoy gem ladder, shuffled level rewards, Golden not Shiny, Crack -> Hatch two lives, STEAL, glass floor, tutorial, voxel-style eggs. | ...no change. |

## (C) Now matching (fixed since round 3)
- **Overhead streak** = flame + orange number (round-3 B2). BvB videos confirm the flame over heads.
- **Egg icon next to the overhead hearts**, "?" until the reveal (round-3 A1).
- **Invite on the waiting card + "Duel with a friend" quest** (round-3 A2). The Invite + Leave pair matches BvB's pad buttons exactly.
- **One limited offer** (Mega Egg Bundle retired), and the lobby BundleDisplay spins Nova Seraph with a real "Ends in" (round-3 B3).
- **Nova Seraph = Egg + Nova Burst Crack + Seraph Wings Flyer**, bundle-only (round-3 A3). Same shape as BvB's "Lightwing: Ball + Explosion + Flyer".
- **Coins machine odds** Rare 78.5 / Epic 19 / Leg 2 / Mythic 0.5, no Commons (round-3 B4). BvB: 79 / 19 / 2.
- **KO sound** is no longer stock: the Sound Kit gives KO = wood break + egg crack, bombs = soft boom, plus a low-HP riser, rising gacha ticks and spam caps (round-3 B5).
- **Egg looks:** 120 Blender meshes (egg + critter), smoother rounded voxel shells, far fewer parts (World 1,972 -> 1,533) (round-3 B9).
- **Codes UPD2 + UPD3** + Updates entries (part of round-3 A4).
- **Phone HUD** (round-3 B1): `U.MINPX = 14`, a 2-per-row left column at the full HUD scale, 80-tall quest rows. The UI re-check is down to 1 high (Undone 12 px on iPhone 14). Mostly matching; finish that last one.
- **Still matching from earlier rounds:** pick screen (3 cards, All Eggs Free -> 9 gems, Reroll 3 gems, hidden picks), Lock Aim, HP numbers on eggs, red damage + green heal numbers, win TV with crown, pad sign "N/2 PLAYERS", Invite / Leave, Cracks / Flyers crates, Gift menu, daily slot roll, Online track, ODDS tile, 12 h offer, trading (Lv 10, Gems copies), player list, profile, loading screen, fight-view glare off, BvB fonts, music.

## Sources
YouTube storyboards: [BemmyBlock](https://www.youtube.com/watch?v=BKDeGb6NnGI), [Default](https://www.youtube.com/watch?v=r6AafE53gNA), [STUD](https://www.youtube.com/watch?v=ELiUua6QNIU), [SSundee](https://www.youtube.com/watch?v=IljisgHnhhc), [GOOBER GANG](https://www.youtube.com/watch?v=_qAFuhcRuDY), [squareheads](https://www.youtube.com/watch?v=XQIlj9Q91xU) · [Roblox games API](https://games.roblox.com/v1/games?universeIds=10685282333) · [ballvsballgame.wiki](https://ballvsballgame.wiki/) (no round-end / tutorial / sound info) · [rocodes](https://rocodes.gg/codes/ball-vs-ball) (UPD1-8) · earlier sources in [[Ball VS Ball Gap List 2026-10-10]].
