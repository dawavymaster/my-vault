> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Shoot For Eggs - Research (reference D for UFO for Eggs)
Pulled 2026-10-12. Read-only: Roblox public APIs (curl), YouTube transcripts + frames, web guides. No Studio, no scripts run.
Brief role: "one stat, visible tool upgrades, unlock goals".

## Sources
- APIs: games/v1 (universe 10766240516), votes, favourites, badges/v1, game-passes/v1, developer-products/v2, thumbnails/v1.
- YouTube: BearModeWiFi "I went from NOOB to MASTER... HALLOWEEN UPDATE" (8nx66NSMj-M, 17:25; transcript + frames 0:28-1:30, 6:22-7:05); CHALLS "Shoot For Eggs GUIDE" (1mRErZ_icbg, transcript); VendoPlus "How to Play" (AZwLx1zFeX4, transcript). Skipped: an exploit-script video (NG7LeO9mKWo).
- Web: bloxodes.com rebirth + beginner guides. No fandom wiki (404), no Reddit/DevForum hits.
- Images saved in `Reference Images\UFO for Eggs\`: `SFE_icon.png`, `SFE_thumb1-9.png`, `SFE_tutorial_scope_hatch_target.jpg` (tutorial flow, every 3 s), `SFE_scope_hits.jpg` (1 fps scope + hit puffs), `SFE_destroyer_boss.jpg`.

## VERIFIED (source in brackets)
### Identity [games API]
- Name **"[🎃] Shoot For Eggs"** (seasonal emoji prefix), root place 135911818477576, universe 10766240516. Creator group **"Eggs are the coolest thing ever!"** (361099344, 496k members, owner SomeDudeNamedDev).
- Created 2026-09-13, updated 2026-10-13. Simulation > Tycoon. **Max 5 players/server**. No private servers. Supports desktop/mobile/console/tablet.
- **5,319 playing**, 6,305,131 visits, 7,135 up / 1,176 down (**85.8%**), **386,326 favourites** (unusually high vs votes).
- Description loop: shoot eggs across the map to crack them -> hatch into animals on your plot -> collect cash -> "Train on your DamageAuto pad to grow your damage" -> "Upgrade your target and unlock bigger pads" -> "Buy better guns from the pistol all the way to the RPG" -> rarer eggs, animals, **sizes and mutations** -> "Rebirth to multiply everything and reach the locked guns".
- Badges: 5 letter badges "S","H","O","O","T" (~2.91M each, 100% of sampled players) - a spell-the-name collection gag.

### Signature action: shooting an egg, and how it is staged [frames 8nx66NSMj-M 0:28-1:30]
- Tutorial chain (top-centre text): "Head to the shooting range!" -> stand at a ledge -> **"Click to shoot the egg!"** -> "Head back to your plot!" -> "Wait for the egg to be ready!" -> "Stand on your target and train up 25 damage!" -> "Buy the Machine Pistol!" (Gun Shop, FREE first pistol).
- Aiming = **full-screen black sniper-scope ring** with crosshair and red centre dot over the map, a white bouncing arrow points at the target egg. Hits show small orange explosion puffs on the egg; eggs have big **HP bars** ("989,962,853,210,061 HP" on thumbnails; in play: lucky egg 600K, jungle egg 16M, epic egg 60M, strawberry 69M) [CHALLS + BearMode transcripts].
- Duration scales with HP: early eggs a few seconds; strong eggs "maybe 1 more minute"; guides say switch eggs if the bar barely moves. Click-spam is tiring ("my hands are getting tired") -> **Auto Shoot** product sells relief.
- On crack the egg goes to your **backpack**; you walk back to the plot and place it; short timers early ("5 seconds until it's ready"), confetti burst on hatch with label e.g. "Chicken / Common / $3.8/s".
- Camera: normal third-person, scope overlay replaces view while aiming (right mouse aims, left mouse shoots, E interact) [bloxodes].
- Sound: NOT reviewed (UNKNOWN).

### Return-or-lose risk
- **None observed.** The egg is banked into your backpack when cracked; nothing chases you home. Guide only notes an egg "may disappear before you break it" (reason UNKNOWN) [bloxodes]. Risk lives in timed boss fights instead.
- **"The Destroyer" boss event** [frames 6:22-7:05]: "THE DESTROYER ARRIVES IN 5", winged demon with server HP bar (4.31M), "Enrages in 3:00, 5:00 left" timer, **red telegraphed ground zones** to dodge ("jump, jump"), reward eggs + an animal on VICTORY ("Fish Egg (5x luck)", "Gold Wing Imp").

### One-stat progression + visible tool upgrades [description, transcripts, products]
- **One stat: Damage.** Raised by standing on your **DamageAuto target pad** at your plot (passive, works while you play minigames there: Flappy Egg, egg merge, nest strike), by guns, by merchant items, and by rebirth.
- **Target levels 1-10** (upgrade = bigger pad / faster training); also sold for Robux (Target Level 2 = 16 ... Level 10 = 1040).
- **Guns = visible tool ladder**, bought sequentially (must own the previous one) [bloxodes], pistol -> RPG. Robux unlock prices: Machine Pistol (Uzi) 29, Horn Pistol (Bow) 39, Slingshot 49, Matchlock Pistol (Flintlock) 59, Heavy Revolver 69, Hunter Rifle (Musket) 79, Trench SMG (MP5) 99, Crank Crossbow 119, Bullpup (M16) 149, Disco Gun (P90) 179, Viking Rifle (AK47) 199, Crystal Blaster 249, Plasma Carbine 299, Eagle Rifle (Lever Action) 349, Twin Flamer (Flamethrower) 429, Star Sniper 499, Meteor Launcher (Grenade Launcher) 649, Laser Minigun 799, Kraken Launcher (RPG) 1299.
- **Unlock goals**: some guns are rebirth-locked ("you do need a rebirth to get" them [8nx66NSMj-M 4:19]; guide: Flamethrower, Sniper, Grenade Launcher, Minigun, RPG ~$5M after rebirth [web guide, single source]).
- **Rebirth**: costs cash only, resets Cash, Damage and levels; permanently raises cash and damage gain rates [bloxodes]. Creator: "I don't think you lose anything" (incorrect per guide) - players misread it. Several rebirths early, next one "two million more dollars" [CHALLS].
- Eggs per area (lucky, jungle, epic, strawberry, snowman, neon, cat, fish, Hacker, Cursed/Halloween...), **sizes and mutations** (ice seen). Late animals "109 billion a second".
- Extras: Prize Wheel (free spins), Merchant (+% items), High Striker, Slap Battle minigame, Halloween candy currency + Candy Blaster, group-join free "67 egg", Friend Boost +x% on HUD.
- **Offline earnings: yes** ("x2 Offline Earnings!" product, 5 R$).

### Monetization [APIs, exact Robux]
Game passes (2): **2x Damage 99**, **VIP 79**.
Developer products (82):
| Robux | Product |
|---|---|
| 1 / 3 / 7 / 14 | 1.5x / 2x / 4x / 8x Training Damage (permanent, 8x = max) |
| 19 / 39 / 69 / 49 | +1 / +5 / +10 Damage; Damage Boost |
| 69 | Auto Shoot (permanent) |
| 19 | One-Shot Bullet (next hit instant kill) |
| 16, 32, 56, 96, 160, 240, 400, 640, 1040 | Target Level 2-10; 1049 Target Upgrade (+1) |
| 29-1299 | 19 gun unlocks (list above) |
| 9, 19, 29, 49, 59, 79, 99, 149, 199, 249 | Instant Hatch (1)-(10) by time left (2 min -> 16 h) |
| 49 | Skip Rebirth |
| 49 / 99 / 199 / 799 | 100K / 1M / 10M / 1B Cash |
| 99 / 249 / 799 | Hacker Egg x1 / x3 / x10; 99 Gift Hacker Egg |
| 99 / 249 / 799 | Cursed Egg x1 / x3 / x10 (Halloween) |
| 129 | Exclusive Rainbow Wyvern (limited stock, "best animal") |
| 64 / 120 / 280 | x2 / x4 / x8 Server Luck |
| 19-99 | Merchant items: Lucky Clover/Golden Clover (+10/20% Luck), Sharp Bullets/Laser Sight/Hacker Bullet (+5/10/20% Damage), Money Bag/Diamond Wallet (+5/10% Cash), Dumbbell (+20% Training), Speedy/Turbo Egg (10/20% faster hatch) |
| 9 | Starter Pack (MP5, Hacker Egg, 1M Cash, 2x Luck 15 min) |
| 9 / 39 | Wheel Spin / x5 |
| 9 | Ad Token; 5 High Striker; 49 2,500 Candy |
| 5 | x2 Offline Earnings! |

### Thumbnail / icon [thumbnails API, images saved]
- Icon: first-person hands holding a chunky green sniper rifle firing at a **giant galaxy/lava egg** with orbiting rocks, a planet ring and Halloween pumpkin faces, huge **yellow crosshair** in the centre, sparkles, blue sky + green grass.
- Thumbnails rotate one formula: **giant glowing egg + big crosshair + gun** (scope view, first-person, or noob sniper diving sideways), a few with an absurd green **HP bar** ("989,962,853,210,061 HP"), one with rainbow "OG" text, Halloween variants.

## UNVERIFIED
- Exact damage numbers per gun, cash prices of guns, Target pad gains per level.
- What makes an egg "disappear before you break it" (despawn timer or other player?), whether players share/compete on an egg.
- Which guns need rebirth (single guide), rebirth cost curve and multipliers.
- Size tiers and mutation list beyond "ice".
- Sound design.

## ADAPT for UFO for Eggs
1. **One readable stat with a passive pad at the plot**: their DamageAuto pad = our Thrust test seat (owner-only machine, server-time gains). Their target levels 1-10 = a clear upgrade ladder for our training station.
2. **Visible tool ladder with named tiers** (19 guns, each looks different in hand). Our UFO tiers must change silhouette/lights/beam visibly per tier, and a few top tiers can be **rebirth-locked** as unlock goals.
3. **Big number on the target**: an HP bar over the egg makes progress legible. Ours: show the distance reached vs the zone needed, and the extraction beam progress during the 2-3 s rise.
4. **Strong tutorial chain** of one-line top-centre prompts + bouncing arrow to every next step (range -> shoot -> plot -> wait -> train -> buy). Copy the pattern for launch -> extract -> escape -> place -> train.
5. **Thumbnail formula**: one giant glowing hero egg + one bold UI motif (crosshair) + the tool. Ours: giant glowing egg rising in a green tractor beam under a silver saucer.
6. **Cheap multiplier ladder** works (1/3/7/14 R$ training multipliers, 9 R$ starter pack, 5 R$ x2 offline), plus 2x stat pass 99, VIP 79, Auto Shoot 69 (we would not sell auto-escape).
7. Timed server **boss event** with telegraphed red zones and a shared HP bar = later live-ops idea (not prototype).

## Must stay DIFFERENT
- They have **no return risk** (egg banked on crack); our identity is the **guardian chase back to the SAFE line** where the carried egg can be lost.
- No guns, scopes, crosshairs, shooting, or click-spam; our input is one timing stop + manual flight. No first-person.
- Eggs are not static HP sponges on a map; ours are hidden underground at a distance set by Thrust x timing.
- Don't sell outcome power for the core risk (no "One-Shot Bullet"-style instant escape, no auto-fly).
- Never copy their art, gun/egg names, letter-badge gag, or exact prices/balance.
