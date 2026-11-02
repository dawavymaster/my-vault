> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Transcript Findings 2026-10-10

Research only. No game files touched. Linked from [[BvB Copy Audit 2026-10-10 - Rolling]], [[BvB Copy Audit 2026-10-10 - Economy]], [[BvB Copy Audit 2026-10-10 - Progression]], [[BvB Copy Audit 2026-10-10 - Systems]].

**Method.** Video list from the YouTube search API (27 queries, 135 unique videos, 67 left after dropping IDs already used in the audit notes and anything older than about 6 months or under 4 minutes). Transcripts: the innertube caption and get_transcript endpoints returned empty or "Precondition check failed" from this machine today, so I read each video's transcript panel in the Browser pane (page JavaScript, read-only, nothing clicked that posts or changes anything). Keyword hits were pulled per video with timestamps. **41 new transcripts** read (list at the bottom). One extra video (IljisgHnhhc) was opened as a test before the used-ID check and is not counted.

**Caveat.** Text is YouTube auto-captions, so spellings are off ("bull gotcha" = "diamond ball gotcha"). Quotes are under 15 words each. Song lyrics in the captions were skipped on purpose. Most creators talk about play, not menus, so most rows stay low confidence.

Confidence: High = read out clearly and matches a known number. Med = one clear spoken line. Low = a hint, a vague mention, or a second meaning possible.

| Topic | Quote | Video + timestamp + link | Confidence |
|---|---|---|---|
| Gacha roll: spin machine (animation length) | "these machines that you could spin for new balls." | Roblox BALLS vs BALLS... (mqwasa9InG8) 3:42 - https://www.youtube.com/watch?v=mqwasa9InG8&t=222s | Low. Confirms a spin machine. No durations anywhere. |
| Gacha roll: spin again | "Spin again. Come on. I want the rarest one." | ROBLOX BALL VS BALL.. (Odbx7XCe3L8) 5:35 - https://www.youtube.com/watch?v=Odbx7XCe3L8&t=335s | Low. Same point; no timing. |
| Pick screen: how cards reveal | "You basically get to choose your ball from this little spin thing." | Roblox BALLS vs BALLS... (mqwasa9InG8) 0:17 - https://www.youtube.com/watch?v=mqwasa9InG8&t=17s | Low-Med. One speaker. Suggests a spinning picker, not a card-by-card flip. |
| Pick screen: three choices | "we each have three lives and we get to choose a random ball." | Cash & Nico Ball vs Ball.. (dPOP54X6UK4) 0:23 - https://www.youtube.com/watch?v=dPOP54X6UK4&t=23s | Med. Three random options per pick. |
| Pick screen: reroll | "you don't get to choose your balls. Rerolls. Reroll." | ROBLOX BALL vs BALL.. (yNscZgHPAOw) 5:17 - https://www.youtube.com/watch?v=yNscZgHPAOw&t=317s | Med. A reroll exists on the pick screen. |
| Open 10 exists / summary screen | "I'mma open 10 of them." | ROBLOX BALL vs BALL.. (4mthJLI-r78) 10:39 - https://www.youtube.com/watch?v=4mthJLI-r78&t=639s | Low. Open 10 seen. No transcript describes a summary screen. |
| Open 6 is not an option | "Why can't I open six?" | ROBLOX BALL vs BALL.. (yNscZgHPAOw) 3:28 - https://www.youtube.com/watch?v=yNscZgHPAOw&t=208s | Low. Suggests fixed sizes (1 / 10 / 100), no 6. Same line blames missing diamonds. |
| Gems Open 10 price (540 or 600?) | "Oo, 10 of them for 6,000 Robux." (diamond balls gacha) | Cash & Nico Ball vs Ball.. (dPOP54X6UK4) 7:43 - https://www.youtube.com/watch?v=dPOP54X6UK4&t=463s | Low. Says Robux, probably gems. Does not settle 540 vs 600; 6,000 for ten fits neither cleanly. |
| Open 10 price, second mention | "it's time to open 10 of these things." (after "5500 diamonds") | ROBLOX Balls vs Balls (a0xF9rowb9Q) 10:28 - https://www.youtube.com/watch?v=a0xF9rowb9Q&t=628s | Low. A 5,500-diamond purchase before the Open 10. Not a clean price. |
| NEW / duplicate tags | "I already have the harpoon." | ROBLOX BALL VS. BALL.. (GUrEgV3wnlw) 11:27 - https://www.youtube.com/watch?v=GUrEgV3wnlw&t=687s | Low. Players know a roll is a repeat. No tag described on screen. |
| Duplicates counted | "Can we get three? I already have two." | ROBLOX BALL vs BALL.. (yNscZgHPAOw) 1:17 - https://www.youtube.com/watch?v=yNscZgHPAOw&t=77s | Low. Repeats are tracked by the player; no tag wording. |
| Ball feel: speed | "These things move so fast. I can barely even see their health." | This 2v2 COMBO CANT LOSE! (W5f67x9gMAI) 6:32 - https://www.youtube.com/watch?v=W5f67x9gMAI&t=392s | Low-Med. Qualitative. No numbers. |
| Ball feel: bounce | "It's just who can get better bounces." | THIS TACTIC NEEDS TO BE REMOVED! (XYeJ6fb0JrQ) 2:14 - https://www.youtube.com/watch?v=XYeJ6fb0JrQ&t=134s | Low. Bounce matters to outcomes. No physics. |
| Ball level-ups in a fight | "Every time my balls collide, they level up more." | Roblox Balls vs Balls (a0xF9rowb9Q) 6:34 - https://www.youtube.com/watch?v=a0xF9rowb9Q&t=394s | Low. Balls gain levels during the match on hits. Not in the audit. |
| Settings menu options | "Turn this down. Turn that on." | KreekCraft Tries Roblox Ball VS Ball for the First Time.. (hAGYpPFEAWU) 0:35 - https://www.youtube.com/watch?v=hAGYpPFEAWU&t=35s | Low. A settings toggle is implied. Options not named. |
| Settings menu: music | "Um okay. Uh music off." | ROBLOX BALL VS. BALL.. (GUrEgV3wnlw) 0:10 - https://www.youtube.com/watch?v=GUrEgV3wnlw&t=10s | Low. Music toggle exists. Nothing else. |
| UPD6 contents | "flyer crate, diamond ball gotcha, and the veteran title." (lead-in: "update six. And they've added a bunch of stuff down here.") | THIS TACTIC NEEDS TO BE REMOVED! (XYeJ6fb0JrQ) 1:58 - https://www.youtube.com/watch?v=XYeJ6fb0JrQ&t=118s | Med. One speaker. UPD4, UPD7 and UPD8 still not described. |
| UPD5 code value | "We got 100 coins from uh redeeming UPD5." | *NEW* ALL WORKING CODES FOR BALL VS BALL IN 2026! (1U_PQJgZ3Wc) 0:50 - https://www.youtube.com/watch?v=1U_PQJgZ3Wc&t=50s | High. Already known (100 coins). UPD5 contents not given. |
| Trade gate | "You need to be level 10 to trade." | ROBLOX BALL vs BALL.. (4mthJLI-r78) 35:21 - https://www.youtube.com/watch?v=4mthJLI-r78&t=2121s | Med. Trading unlocks at player level 10. No cap or cooldown. |
| Trade lock | "Untradable. Oh, I can trade." | Ball VS Ball is ADDICTING! (uZbJSdWxBQI) 48:53 - https://www.youtube.com/watch?v=uZbJSdWxBQI&t=2933s | Med. Some balls are trade-locked. Trade limits not mentioned. |
| "Track limit" (NOT a trade limit) | "Track limit reached. I can only place on 25." | ROBLOX BALL VS BALL.. (Odbx7XCe3L8) 28:15 - https://www.youtube.com/watch?v=Odbx7XCe3L8&t=1695s | Med that it is a track-placement cap. Do not use as a trade cap. |
| Ball level rewards | "Level four reward balls." | ROBLOX BALL vs BALL.. (4mthJLI-r78) 7:01 - https://www.youtube.com/watch?v=4mthJLI-r78&t=421s | Low-Med. Balls are unlocked at set levels. No XP numbers. |
| Ball level rewards | "Level 9 gives you the axe. Level eight is like a pirate ball." | B A L L S (that's the game) (t3bZQnjfEmg) 13:57 - https://www.youtube.com/watch?v=t3bZQnjfEmg&t=837s | Low-Med. Same point. |
| XP per level (not found) | "Current level zero. Level 100 required." | ROBLOX BALL vs BALL.. (yNscZgHPAOw) 1:25 - https://www.youtube.com/watch?v=yNscZgHPAOw&t=85s | Do not use. Looks like a reset or prestige, not XP per level. |
| Gems not free | "Nobody knows how to get gems. It's impossible to get gems, guys." | Ball VS Ball is ADDICTING! (uZbJSdWxBQI) 1:11 - https://www.youtube.com/watch?v=uZbJSdWxBQI&t=71s | Low. One creator. Supports audit Economy #2 (gems are paid). |

**Not found in any of the 41 transcripts (stay unknown):** roll animation length; Open 10 and Open 100 summary screens; NEW tag look; pick-card reveal order; ball speed or bounce numbers; the full settings list; UPD4, UPD7, UPD8 contents; crate Open 10 price; the Gems Open 10 price (540 vs 600); trade caps and cooldown; XP per level.

## Audit rows: settled status after this pass

**Fully settled: 0.**

**Partly settled (new facts, the row stays open):**
- Systems #1 (UPD4-8 contents): UPD6 now has one spoken list. UPD4, UPD7, UPD8 still unknown.
- Progression #8 (trade limits): the level-10 trade gate is now known. Caps and cooldown still unknown.
- Rolling #1 (pick cards): the picker is a spinning reveal with three options and a reroll. Card-by-card detail still unknown.

**Still unknown, conflicting or too weak to use:** Rolling #3, #4, #6, #7, #8, #9, #13; Economy crate Open 10 price and gems Open 10 (540 vs 600); Progression #9, #10; Fight #19, #21, #22; Lobby #9, #11; Systems #3.

## Sources (41 new transcripts)

pfaMTij2bnA, tmodQmWWAtc, Jst7OojVeEs, 0WWK4C9PYaU, aVPvTzNQaBk, ghJ4OX0BjWY, W5f67x9gMAI, 9b9Nii8d_LI, trz593JCLoI, LPDi1TvLv3k, 8W_L0KosXDU, 1U_PQJgZ3Wc, p7o2r3rBRKo, TY5Jp4fQdh0, dPOP54X6UK4, JFSSUlD1b1o, y8fuSwCLW-M, XYeJ6fb0JrQ, ljxM33qfIeQ, HK9xwFxd5Qc, MvHZX9Vodc4, 7F6U69mOIaE, 9h7WNUkE0wY, Odbx7XCe3L8, Gr7JD_d4mqc, hAGYpPFEAWU, t3bZQnjfEmg, WxNWyXrftPk, vwEJIy1cg_E, uVgRbKSF0YE, sNfOGVKjM_8, a0xF9rowb9Q, 6trOYtf2298, uZbJSdWxBQI, 4mthJLI-r78, KULejiFG8q0, GUrEgV3wnlw, fY1uiQ90DZI, yNscZgHPAOw, wYgXnSkywj8, mqwasa9InG8

Scratch files (search results, not in the vault): C:\Users\<user>\AppData\Local\Temp\claude\C--Users-<user>-Notes-Roblox\d1ec2a4a-1285-4875-a587-9ecffc36a834\scratchpad\bvb\candidates.json
