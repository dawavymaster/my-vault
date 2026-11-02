> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Robux

Universe 10769687650. Source of truth: `C.Passes` / `C.Products` in `.tools/EggVsEgg/EggConfig.luau` (ids also in `.tools/EggVsEgg/product_ids.json`). Regional pricing off on all. Created by Claude 2026-10-08.

## Game passes
| Key | Id |
|---|---|
| VIP | 2013146285 |
| Coins2x | 2014892274 |
| LuckyHatch | 2021714319 |
| FourPicks ("Free Reroll": 1 free reroll every match; was "4 Egg Picks" until 2026-10-09) | 2023550296 |
| PickAny | 2021936317 |
| FastHatch | 2022758305 |
| TradeSign (Trading Sign, 99, 2026-10-09) | 2026472380 |

## Developer products
| Key | Id |
|---|---|
| Reroll | 3716988508 |
| PickAnyToken | 3716988606 |
| ExtraHeart | 3716988678 |
| Starter | 3716988680 |
| Deal | 3716988682 |
| Gems1 | 3716988683 |
| Gems2 | 3716988687 |
| Gems3 | 3716988689 |
| Gems4 | 3716988694 |
| Gems5 | 3716988696 |
| ServerLuck | 3716988703 |
| Bundle | 3716988712 |
| Store1 | 3716988718 |
| Store2 | 3716988724 |
| Store3 | 3716988729 |
| WinConfetti | 3716988733 |
| WinFireworks | 3716988740 |
| WinRainbow | 3716988745 |
| GiftVIP | 3716988749 |
| GiftCoins2x | 3716988754 |
| GiftLuckyHatch | 3716988757 |
| GiftFourPicks ("Gift Free Reroll") | 3716988763 |
| GiftPickAny | 3716988767 |
| GiftFastHatch | 3716988772 |
| RandomEpic (Random Epic Egg, 9) | 3717353417 |
| EggOffer (12 Hour Egg Offer, 49) | 3717353443 |
| KeepStreak (Keep Streak, 19) | 3717598301 |
| Gems6 (Mountain of Gems, 2,499 = 3,000) | 3717598374 |
| Gems7 (Castle of Gems, 4,999 = 6,250) | 3717598385 |
| Gems8 (Galaxy of Gems, 9,999 = 14,000, BEST VALUE) | 3717598398 |
| GemDeal1 (Daily Gems, 49 = 80 gems, once a day) | 3717598409 |
| GemDeal2 (Daily Gems Deal, 49 = 50 gems + 2,500 coins, once a day) | 3717598420 |
| Limited (Nova Seraph Egg, 799, ends 2026-10-23 00:00 UTC) | 3717598436 |
| LimitedBundle (Nova Seraph Bundle, 1,599) | 3717598451 |
| Store4 (Daily Legendary Egg, 599) | 3717598498 |
| DailyCrackRare / Epic / Legendary (69 / 129 / 299) | 3717598520 / 3717598536 / 3717598553 |
| DailyFlyerRare / Epic / Legendary (149 / 399 / 799) | 3717598570 / 3717598589 / 3717598611 |
| GiftTradeSign (99) | 3717598621 |

## Limited drop rotation - products to CREATE in Creator Hub (2026-10-10)
One live drop at a time, a new one every 12 days from Oct 23 (8 Mythics, then 4 Secrets), schedule = `C.LimitedDrops` in EggConfig. Until a product has an Id it shows "Coming soon" and can't be bought. Create each as a **developer product** (regional pricing off), then put the Id in `money(...)` / the `Id = 0` of that key in EggConfig (and here). Slot 0 Nova Seraph is already done (Limited / LimitedBundle above).

| # | Key (exact) | Product name | Price | Egg | Live from (UTC) |
|---|---|---|---|---|---|
| 1a | LimitedGoose | Golden Goose Egg | 799 | Goose | Oct 23 |
| 1b | LimitedBundleGoose | Golden Goose Bundle | 1,599 | Goose (Rainbow) + Gold Burst Crack + Golden Wings Flyer | Oct 23 |
| 2a | LimitedKitsune | Kitsune Egg | 799 | Kitsune | Nov 4 |
| 2b | LimitedBundleKitsune | Kitsune Bundle | 1,599 | Kitsune (Rainbow) + Wisp Burst Crack + Fox-Fire Trail Flyer | Nov 4 |
| 3a | LimitedFrostWyrm | Frost Wyrm Egg | 799 | FrostWyrm | Nov 16 |
| 3b | LimitedBundleFrostWyrm | Frost Wyrm Bundle | 1,599 | FrostWyrm (Rainbow) + Ice Shatter Crack + Snow Trail Flyer | Nov 16 |
| 4a | LimitedCerberus | Cerberus Egg | 799 | Cerberus | Nov 28 |
| 4b | LimitedBundleCerberus | Cerberus Bundle | 1,599 | Cerberus (Rainbow) + Hellfire Burst Crack + Chain Trail Flyer | Nov 28 |
| 5a | LimitedLeviathan | Leviathan Egg | 799 | Leviathan | Dec 10 |
| 5b | LimitedBundleLeviathan | Leviathan Bundle | 1,599 | Leviathan (Rainbow) + Water Surge Crack + Wave Trail Flyer | Dec 10 |
| 6a | LimitedHydra | Hydra Egg | 799 | Hydra | Dec 22 |
| 6b | LimitedBundleHydra | Hydra Bundle | 1,599 | Hydra (Rainbow) + Triple Burst Crack + Hydra Heads Flyer | Dec 22 |
| 7a | LimitedFried | Fried Egg | 799 | Fried | Jan 3 |
| 7b | LimitedBundleFried | Fried Bundle | 1,599 | Fried (Rainbow) + Sizzle Burst Crack + Pan Flyer Flyer | Jan 3 |
| 8a | LimitedRotten | Rotten Egg | 799 | Rotten | Jan 15 |
| 8b | LimitedBundleRotten | Rotten Bundle | 1,599 | Rotten (Rainbow) + Stink Cloud Crack + Fly Trail Flyer | Jan 15 |
| 9a | LimitedChickTrain | Chicken Train Egg | 799 | ChickTrain | Jan 27 |
| 9b | LimitedBundleChickTrain | Chicken Train Bundle | 1,599 | ChickTrain (Rainbow) + Track Burst Crack + Train Trail Flyer | Jan 27 |
| 10a | LimitedShadowPhoenix | Shadow Phoenix Egg | 799 | ShadowPhoenix | Feb 8 |
| 10b | LimitedBundleShadowPhoenix | Shadow Phoenix Bundle | 1,599 | ShadowPhoenix (Rainbow) + Shadow Fire Crack + Chain Wings Flyer | Feb 8 |
| 11a | LimitedCelestial | Celestial Dragon Egg | 799 | Celestial | Feb 20 |
| 11b | LimitedBundleCelestial | Celestial Dragon Bundle | 1,599 | Celestial (Rainbow) + Star Burst Crack + Star Trail Flyer | Feb 20 |
| 12a | LimitedRainbow | Rainbow Egg | 799 | Rainbow | Mar 4 |
| 12b | LimitedBundleRainbow | Rainbow Bundle | 1,599 | Rainbow (Rainbow) + Rainbow Burst Crack + Rainbow Trail Flyer | Mar 4 |
| G | GiftLimitedBundle (already in code, Id 0) | Gift Limited Bundle | 1,599 | the live bundle, for another player | any drop |

25 products in all (12 eggs, 12 bundles, 1 gift). Bundle Cracks + Flyers are bundle-only (never in crates or the Daily Store); buyers keep them forever.

Prices: passes VIP 249, 2x Coins 149, Lucky Hatch 199, Free Reroll 149, Pick Any 99, Fast Hatch 99. Products: Reroll 5, Pick Any 9, Extra Heart 19, Starter 36, Deal 15, Gems 49/99/249/499/999/2,499/4,999/9,999 = 50/100/240/480/1,050/3,000/6,250/14,000 gems (2026-10-09 BvB-level, decoy: the middle packs are a weaker deal, 9,999 best; same ids for unchanged prices, only the descriptions changed), Daily Gems 49 x2, Server Luck 36, Bundle 449, Store eggs: Epic = Store2 149 (renamed "Daily Epic Egg"), Legendary = Store4 599 (Store1 99 / Store3 249 unused, kept for old receipts), Keep Streak 19, Nova Seraph 799 / bundle 1,599, Trading Sign pass 99, win effects 29/49/79, gifts = pass price.

Related: [[Egg VS Egg]] · [[Robux Prices]]


Server settings (2026-10-09): Max players 25 (place Access page, verified via develop API); private servers were already off (`allowPrivateServers: false`). All new items: icon = the shared product icon, for sale, regional pricing off.

## Regional pricing checks
Added 2026-10-10 so regional (managed) pricing can be turned on safely. Source: [Regional pricing docs](https://create.roblox.com/docs/production/monetization/regional-pricing), section "Protect your trades and gifts".
- **API:** `MarketplaceService:GetUsersPriceLevelsAsync({userIds})` (server, yields) returns `{UserId, PriceLevel}` per user. 1000 = full global price; lower = that player pays less. The docs give no id or rate limits, and they say not to keep results past a session. We keep each player's level for this session only and clear it when they leave (`F.priceLevel` in EggServer).
- **Gifts** (Gift menu pass gifts `H.Gift`, limited bundle gift `H.GiftLimited`): only to a player at the **same or lower** price level, as in Roblox's example. Otherwise the player sees "Sorry, you can't send gifts to this player."
- **Trades** (`TradeRequest` and `TradeRespond` in EggTradeServer): only between players at the **same** price level, as in Roblox's example. Otherwise: "Sorry, you two can't trade with each other."
- **Fail safe:** if the API call fails, gifts and trades are blocked with "Gifts/Trading can't work right now. Try again later!"
- **Selftest** `PriceLevel` (EggServer): checks that gifting down is OK and gifting up is blocked, that trades need the same level, that an API failure blocks both, and that the real trade handler refuses a player at a different level. Studio selftest PASS 224. In Studio the real API returned level 1000 for the tester.
