> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Kit (Swoozy Games, 2026-10-10)

A shared set of sound effects for every Swoozy game, starting with Egg VS Egg. **Sound effects only. The owner picks the music himself** (Egg VS Egg music is `1840684529` only, see [[Asset IDs]]).

Every id below comes from Roblox's own audio library: creators **Roblox**, **ProSoundEffects** or **APMOfficial**. Checked 2026-10-10 in the Egg VS Egg place in Edit mode: every one loaded (`IsLoaded` = true) and is public (`IsPublicDomain` = true). Lengths are the real `TimeLength`. Volumes are starting points for a `SoundGroup` at 0.5; tune them by ear.

Sources: [[Ball VS Ball Gap List 2026-10-09]] (#12: crisp "tock" bounce + boom) and [[Egg VS Egg Fight Spectacle vs BvB 2026-10-09]].

## Kit

| Category | Pick (id) | Name | Length | Vol | Alternates | Notes |
|---|---|---|---|---|---|---|
| Bounce "tock" (egg hits wall/egg) | **9119981676** | Temple Blocks Impact 21 (yarn mallets) | 0.48 s | 0.35 | 9120917438 Wood Temple Blocks 1 (0.49 s), 9117559283 Plastic Impacts Planter 2 (0.51 s) | Plays a lot: random PlaybackSpeed 0.9-1.15, max ~8 per second |
| Strong thunk (big hit / crit) | **9119333597** | Soccer Chip Shots 10 (deep hollow thud) | 0.69 s | 0.6 | 9120950656 Wood Pound Dirt 7 (0.57 s), 9125654832 Marble Table Thuddy Hits (0.92 s) | Pair with a short hit-stop |
| Egg crack (damage) | **9113959343** | Crack Egg Crunchy 11 | 1.02 s | 0.5 | 9113959737 Crack Egg 15 (1.10 s), 9113959955 Crack Egg 18 (1.19 s) | Rotate all 3 so cracks don't repeat |
| Ability whoosh | **15675028888** | Roblox_UI_Whoosh_02 | 0.49 s | 0.45 | 15675012262 Whoosh_04 (0.35 s), 15674975792 Whoosh_03 (1.10 s), 9116411491 Magic Swoosh 15 (2.53 s, magic dashes) | Whoosh_01 15675024286 is already Build a Nest's roll sound |
| Ability zap | **9114277757** | Electric Zaps 12 | 0.97 s | 0.35 | 9114277338 Electric Zaps 4 (2.05 s) | Zap / Thunder / Rainbow bolts. Keep it quiet, zaps cut through |
| Ability boom (bombs) | **9116477065** | Massive Footstep Impact 8 (whomping boom) | 1.56 s | 0.55 | 9113263647 Balloon Pop 4 (0.50 s, cartoon pop for small bombs), 9125484359 Deep Hits Big Booms (4.30 s, fade out after ~1.5 s) | No gun-style explosions found in the licensed library; this soft boom is the kid-friendly option |
| Low-HP riser | **15675046931** | Roblox_UI_Sweep | 0.61 s | 0.3 | 15675021174 Roblox_UI_Loop_Air_Whooshes (10.6 s loop), 9116411491 Magic Swoosh 15 | No soft licensed riser exists (APM "Reverse Noise" ones are horror). Play the Sweep every ~1 s under 25% HP, raising PlaybackSpeed 1.0 -> 1.4, or loop Air_Whooshes at low volume |
| KO "craaack" | **9120801590** | Wood Break 1 (snap, crack, splinter) | 1.48 s | 0.65 | 9120965080 Wood Splinter 1 (1.27 s), 9119913337 Taillight Break 1 (1.23 s, glassy) | Layer with Crack Egg 15 at the same moment for an eggy KO |
| Round win sting | **15675043410** | Roblox_UI_Tonal_Stinger | 1.47 s | 0.5 | 1840076509 Through the Roof (sting) (2.25 s, APM) | |
| Heart break (lose a life) | **9113263649** | Balloon Pop 3 (cartoon) | 0.43 s | 0.5 | 9119913337 Taillight Break 1 (1.23 s), 15675075163 Roblox_UI_Delete (0.61 s) | Pop + the heart shatter VFX reads well for kids |
| Match win sting | **9114898840** | Kazoo Fanfare 9 | 2.54 s | 0.55 | 1841488866 Big and Bang Sting b (3.04 s, APM), 9048777175 Enchanted Butterflies Mnemonic1 (4.52 s, APM) | APM stings are music-like: duck the music while they play |
| UI click | **15675059323** | Roblox_UI_Bright_Click | 0.37 s | 0.4 | - | Same as Build a Nest / Catch a Crab |
| UI hover | **15675032796** | Roblox_UI_Small_Click | 0.13 s | 0.15 | - | PC only (no hover on touch) |
| Menu open | **15675055424** | Roblox_UI_Cute_Pop | 2.70 s | 0.4 | - | Mostly silent tail; fine to overlap |
| Menu close | **15675081158** | Roblox_UI_Cute_Goodbye | 0.28 s | 0.35 | 15675037413 Roblox_UI_Paper_Swipe (0.62 s) | |
| Purchase done | **10066947742** | RBLX UI Purchase | 0.87 s | 0.5 | - | |
| Reward / claim | **9126073001** | Synth Sparkle Bell Ding | 1.16 s | 0.45 | 9116394876 Magic Glows Chiming Hits 2 (2.01 s, bigger rewards), 9113849492 Coins Or Keys Jingle 6 (1.24 s, coins) | |
| Gacha roll tick | **15675032796** | Roblox_UI_Small_Click | 0.13 s | 0.3 | 9113885139 Computer Track Ball 44 (0.15 s) | One tick per card passing; raise PlaybackSpeed slightly as it slows |
| Gacha reveal | **9116395089** | Magic Glows Chiming Hits 4 | 2.46 s | 0.5 | 9125635442 Magical Exit Sparkling (3.48 s, Legendary+), 15675016548 Roblox_UI_Piano_Hello (4.04 s) | Add Kazoo Fanfare 9 on top for Mythic |

Ready to paste (Luau):
```lua
SFX = {
	Bounce = 9119981676, Thunk = 9119333597, Crack = {9113959343, 9113959737, 9113959955},
	Whoosh = 15675028888, Zap = 9114277757, Boom = 9116477065, LowHP = 15675046931,
	KO = 9120801590, RoundWin = 15675043410, HeartBreak = 9113263649, MatchWin = 9114898840,
	Click = 15675059323, Hover = 15675032796, Open = 15675055424, Close = 15675081158,
	Purchase = 10066947742, Reward = 9126073001, RollTick = 15675032796, Reveal = 9116395089,
}
```

## Rules for using the kit
- All SFX go in one `SoundGroup` ("SFX") with a Settings switch, separate from the music group.
- Battle sounds that repeat (bounce, crack, tick) get a small random PlaybackSpeed and a per-second limit so they never machine-gun.
- Only add new sounds from creators Roblox / ProSoundEffects / APMOfficial, and check each one loads in the place first (Sound -> IsLoaded / TimeLength). Uploaded audio from random users can be private or taken down.
- Search tip: `search_asset` (Studio MCP, assetType Audio, scope creator_store) works best with ProSoundEffects-style names ("Crack Egg", "Temple Blocks", "Kazoo Fanfare", "Magic Glows"). Searching "Roblox_UI" lists Roblox's whole UI pack.

## Added 2026-10-11 (Egg VS Egg powers sound pass)
All ProSoundEffects, checked in the Egg VS Egg place: IsLoaded = true. Used by EggBoard `POW_SFX` (power -> sound, volume, pitch, cooldown).

| Name | Id | PSE name | Length | Vol | Used for |
|---|---|---|---|---|---|
| Pew | **9120221621** | Toy Ray Gun 9 | 1.99 s (cut at 0.3 s) | 0.2 | Machine Gun (cooldown 0.25 s) |
| Clang | **9119072660** | Shield Clang As Hit Metal Sword Hubcap 1 | 0.74 s | 0.35 | Axe, Blade, Cannon, Shackles, Reforge |
| Dice | **9114073627** | Dice Roll Roll On Pavement 4 | 1.45 s (cut at 0.9 s) | 0.4 | Dice |
| Slurp | **9114688489** | Gulping Water Glottal Croaks Slurp Water 4 | 0.96 s | 0.4 | Vampire, Virus |
| Coins | **9113849492** | Coins Or Keys Jingle 6 | 1.24 s | 0.35 | Robux |
| Magic | **9116411491** | Magic Swoosh Fast Zooming Pass Bys 15 | 2.53 s (cut at 1.4 s) | 0.3 | Beam charge, Lightwing, Orbit |
| Zap2 | **9114277338** | Electric Zaps 4 | 2.05 s (cut at 1 s) | 0.3 | Electro King |
| SmallPop | **9113263647** | Balloon Pop 4 | 0.50 s | 0.35 | Cell (cooldown 0.4 s), Apple (1.5 s), Cactus, mini eggs popping at 0 HP |

Also: Draw round = Close (Cute Goodbye) at pitch 0.85; Rainbow entrance = Sparkle + Chime. Thrown things (Thief, Shuriken, Bow, Spear, Hook, Harpoon, Burst, Chess, Charge, Zone, Frost) reuse Whoosh at different pitches; Ray = Zap, Range = Boom, Ice Cone = Crack, Fibonacci = Reward.
BvB evidence: none. Every BvB video has creator music over it (Lobby and HUD audit #10, round 4 A9); the only facts are "hits read as a crisp tock" and that BvB has a music toggle.
