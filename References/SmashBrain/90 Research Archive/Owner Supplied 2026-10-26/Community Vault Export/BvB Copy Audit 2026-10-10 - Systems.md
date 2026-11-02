> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Copy Audit 2026-10-10 - Systems

Read-only audit (no Studio, no edits). Area: everything NOT in the Fight / Match Flow / Economy / Progression / Lobby and HUD / Rolling / Map notes: settings, sound, toasts, badges, codes, emotes, chat, admin, group, AFK, server size, private servers, spectating, inventory limits, tutorial, update log, BvB updates since 2026-10-01.

Our systems (grep of `.tools/EggVsEgg/*.luau`): remotes Act / Fx / Match / Snap / State; windows Codes, Daily, Eggs, Gift(s), Help, Incubator, Mails, Odds, Offer, PickAny, Profile, SelectMode, Settings, Shop, Trade, TradeSign, Updates; Act kinds Bundle, Deal, ExtraHeart, Gems, Gift, PickAnyToken, Reroll, ServerLuck, Starter, Store, WinFx; EggTutorial; two-lock admin; VIP chat tag; Emotes button; codes UPD1-3.

Web, honest: BvB's last update on the Roblox API is still 2026-10-05 (51.9k playing, 101M visits, maxPlayers 25, VIP servers off, 0 badges, 0 passes). No site, wiki, video title or Reddit result describes BvB's Settings, toasts, sounds, emotes or tutorial. The wikis are fan-made and often AI-written. The only new fact since 10-01 is codes UPD6-UPD8 (Beebom 10-05, bo3.gg 10-06), with no feature text.

## BvB has, we don't

| # | BvB | Ours | Fix | File | Confidence + source |
|---|---|---|---|---|---|
| 1 | BvB shipped 8 weekly updates (UPD1-UPD8, 100 coins each, last on 2026-10-05). Contents of UPD4-UPD8 are not public. | Codes and log stop at UPD3 (10-10) | No code fix. Keep the weekly cadence: one UPDn code + one Updates line per release (the pattern already exists). Capture UPD4-8 contents from the BvB Gift > Updates window or Discord before copying anything | EggConfig.luau l.1370-1376, l.1705-1709 | High for the code count ([Beebom](https://beebom.com/ball-vs-ball-codes/), [bo3.gg](https://bo3.gg/games/articles/ball-vs-ball-codes)); contents unknown |
| 2 | Nothing else confirmed. After checking the API, games, wikis and the research note, there is no BvB system that we lack. | n/a | None | n/a | Medium: only public data was available. A video capture of BvB's Settings, toasts and sounds is the gap |

## Differences, ranked

| # | BvB | Ours | Fix | File | Confidence + source |
|---|---|---|---|---|---|
| 3 | Settings window: contents never seen, only the gear icon | Music + Sounds sliders only | Do nothing until captured (already "unknown" in Progression #9 and Lobby #11). Do not invent toggles | EggHud.luau l.553 | Unknown, no source |
| 4 | Server size 25 (API `maxPlayers`) | Creator Hub max 25 (Changelog l.185) | Same, nothing to do | Creator Hub | High: [games API](https://games.roblox.com/v1/games?universeIds=10685282333) |
| 5 | Private / VIP servers off (`createVipServersAllowed` false) | Off | Same | Creator Hub | High: games API |
| 6 | 0 badges (badges API empty) | 0 badges (no BadgeService) | Same. Optional: add 3-5 badges (Welcome, First Win, Hatch) as a cheap retention extra, but that is not a BvB copy | none | High: [badges API](https://badges.roblox.com/v1/universes/10685282333/badges) |
| 7 | 0 game passes | 7 passes (owner chose heavy monetization, see Economy #3) | Owner decision, already recorded | Economy note | High: API |
| 8 | Chat: no custom tag seen. Chat is Roblox default | `[VIP]` gold prefix + rainbow system line | Keep (owner VIP perk). Optional: drop the tag if "literally BvB" is wanted | EggShop.luau l.406-431 | Low: no BvB chat evidence |
| 9 | Emotes button, key R, left column; uses Roblox emotes | Same: SetEmotesMenuOpen, key R | None | EggHud.luau l.342 | High: [[Ball VS Ball Research]] section 15 |
| 10 | Codes: simple Redeem window, 100 coins each, one use, all still active (none expired) | Same; ours end 2027-01-01 | None. BvB codes never expire, ours do on 2027-01-01: push `Ends` out or remove it | EggConfig.luau l.1372, 1705-1706 | Medium: Beebom "no expired codes" |
| 11 | Group reward: "Like + Join" gives Advanced gacha | Join only, never likes (owner rule) | Keep | EggConfig.luau l.1324 | High |
| 12 | Tutorial: only a "?" help button, no forced tutorial | Full EggTutorial + tutorial match + Help window | Owner kept it for kids. Optional: add Skip so it is never forced | EggClient.luau l.93 | Medium: Lobby note line 24 |
| 13 | AFK: no public handling | No AFK kick; random pick / angle on timeout | Same as BvB, none | EggServer.luau | Medium: Match Flow #11 |
| 14 | Spectating: watch boards from the walkway; no spectator input | Same; cheer removed (owner) | None | EggSimTest.luau l.47 | Medium |
| 15 | Inventory sort / favourites / limits: nothing seen | No sort, no favourites, no cap | None. Do not invent | EggInventory.luau | Unknown (Progression #14) |
| 16 | Toasts and sounds: styles and cues unknown | Centred toast 2.5 s; Sound Kit | None until captured | EggUI.luau, Sound Kit.md | Unknown (Lobby #9, #10) |
| 17 | Admin: not visible to players | Two-lock admin, 2 owner ids | None | EggConfig.luau l.6, EggServer.luau l.27 | n/a |

Conclusion: the systems area is a near-complete copy. Only real action is #1 (watch for BvB update content) and #10 (code expiry date). Everything else is a match, an owner choice, or unknown.
