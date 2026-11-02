---
title: Public release
tags: [release, roster, access]
date: 2026-10-10
---
# Public release (Release192)

Owner decision 2026-10-10 (CrazyMixedGamerYT removed from staff the same day): the public gets a smaller game for now; everything else is saved for future updates. **Staff** see and use everything.

## Staff (full access)
- The owner (game creator, UserId 93069364)
- chick291947 (UserId 3916197004)

## What the public gets
- **Heroes (60):** Spider-Man, Green Lantern, The Flash, Superman, Kratos, Batman, Naruto, Deathstroke, Ant-Man, Blue Beetle, Joker, Bane, Ash Ketchum, Battle Beast, Black Panther, Cristiano Ronaldo, Cyborg, Cyclops, Captain America, Doctor Strange, Doctor Octopus, Dexter Morgan, Doomsday, Darth Vader, George Washington, Gaara, Garou, Goku, Ghost Rider, Green Arrow, Harry Potter, Hulk, Harley Quinn, Hades, Zeus, Poseidon, Iron Man, Invincible, Wolverine, Lex Luthor, Magneto, Martian Manhunter, Luffy, Punisher, Rick Grimes, Saitama, Sasuke, Scarlet Witch, Sentry, SpongeBob, Sonic, Reverse-Flash, Supergirl, Sung Jinwoo, Thor, Thanos, Venom, Wonder Woman, Thragg, Aquaman (added 2026-10-10 so the lobby statue works). Released heroes are no longer all free (2026-10-10): Common heroes are free and the rest come from Character Packs, see [Daily shop and character packs](Daily%20shop%20and%20character%20packs.md).
- **Maps:** Metropolis (CrossroadsCity) and Sunfall Village (EgyptianVillage). Matches only ever pick these two.
- **Modes:** Free For All only. 2v2, Zombies and the CLASH tab (Versus duels, friend challenges, Story Campaign) are hidden and blocked on the server.
- **Skins (10):** Recovery Suit (Superman), Six Paths Sage (Naruto), Spider-Man 2099, Anakin Skywalker (Vader), Origins Batman, Super Saiyan (Goku), Stealth Captain (Captain America; no Stealth Superman skin exists, so this is the closest match), Blue Suit Invincible, War Machine Armor (Iron Man), Red Hulk.

## How it works
- One list: `ReplicatedStorage.SpiderCombat.Release192`. To release something later, add its id to `Heroes`, `Maps`, `Modes` or `Skins`, or set `Clash=true`. To add a tester, add their UserId to `StaffIds`.
- Server checks (cannot be bypassed from the client): `UniverseRounds` (hero pick, mode, test-spawn arena, map vote and match map, shop purchase, equip, skin shown on the body), `CampaignService162` (hero unlocks = release list; campaign requests blocked), `DuelService158` (duels need staff).
- Client hides: `UniverseMenu` (roster, arena cards, mode buttons), `PlayModes172` (CLASH tab), `DuelFriends163` (challenge UI).
- Studio check: set the workspace attribute `PreviewPublic192` to true to see the game as the public does (Studio only).

Related: [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md), [Economy shop and skins](Economy%20shop%20and%20skins.md), [Match flow](Match%20flow.md), [Campaign](Campaign.md), [Duels](Duels.md)

## Faster joining (2026-10-10)
- `ServerScriptService.ReleaseMaps192` removes held-back arenas (Watchtower, Safehouse, Gotham) from the world when a server starts, so players never download them (about 24k instances). If staff pick one, `UniverseRounds.loadMap` clones it back from `ServerStorage.UniverseMaps`.
- `LoadingScreen182` only waits for the lobby, released arenas, menus and pickable hero/skin previews; everything else loads quietly in the background afterwards. In a Studio test the loading screen was gone within about 6 s (before: 12 s+ and still loading).
