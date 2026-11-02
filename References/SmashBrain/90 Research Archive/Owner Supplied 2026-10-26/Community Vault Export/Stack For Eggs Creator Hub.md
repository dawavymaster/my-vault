> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Stack For Eggs - Creator Hub checklist
Made 2026-10-11 by the MONEY agent. Universe 10770128989 (group Swoozy Games). Source of truth: `.tools/StackForEggs/StackConfig.luau` MONEY section.
Copy of Throw An Egg: **95 developer products, exact prices, NO gamepasses**, plus 4 gift products (template gifting). Nothing is created yet (all Id = 0 -> "Soon" in game).

## Settings (owner clicks)
- Create every item as a **Developer Product** (Monetization > Developer Products > Create). No gamepasses.
- Managed pricing / regional pricing: owner decides. The game already has the checks (gifts only to the same or lower price level; prices shown from GetProductInfoAsync). On the prompt pick "My experience implements the appropriate checks".
- Icon: 512x512 PNG, bright, one big object, no text except a short "2x"/"+3" badge. Description: one kid-simple line.
- After creating: paste each id into `IDS` in StackConfig MONEY (`IDS.CashTiny = 123...`), run `local\check.ps1`, install, selftest.
- Experience: max players **5** (like the ref), private servers off, genre Simulation/Tycoon. Egg packs = paid random: odds are shown in the Shop; PolicyService blocks them where restricted.

## Developer products (95)
| Done | Key | Name | R$ | Icon idea |
|---|---|---|---|---|
| [x] | `FlyingEgg1` | Flying Egg x1 | 99 | winged egg, 'x1' badge |
| [x] | `FlyingEgg3` | Flying Egg x3 | 249 | winged egg, 'x3' badge |
| [x] | `FlyingEgg10` | Flying Egg x10 | 699 | winged egg, 'x10' badge |
| [x] | `UnderwaterEgg1` | Underwater Egg x1 | 149 | blue bubbly egg, 'x1' badge |
| [x] | `UnderwaterEgg3` | Underwater Egg x3 | 399 | blue bubbly egg, 'x3' badge |
| [x] | `UnderwaterEgg10` | Underwater Egg x10 | 1099 | blue bubbly egg, 'x10' badge |
| [x] | `PetQilin` | Qilin | 549 | golden qilin pet |
| [x] | `PetShark` | Shark | 349 | shark pet |
| [x] | `PetMammoth` | Mammoth [100% BEST ANIMAL] | 99 | mammoth pet |
| [x] | `BuyCoins2x` | 2x Cash | 149 | cash stack '2x' |
| [x] | `BuyStrength2x` | 2x Strength | 149 | flexed arm '2x' |
| [x] | `BuyLuck2x` | Super Luck! | 449 | glowing clover |
| [x] | `BuyVIP` | VIP! | 199 | gold crown 'VIP' |
| [x] | `Starter` | Starter Pack | 19 | small gift box |
| [x] | `ProPack` | Pro Pack | 99 | purple gift box 'PRO' |
| [x] | `CashTiny` | Tiny Cash Pack | 9 | cash pile (tiny) |
| [x] | `CashSmall` | Small Cash Pack | 29 | cash pile (small) |
| [x] | `CashMedium` | Medium Cash Pack | 89 | cash pile (medium) |
| [x] | `CashLarge` | Large Cash Pack | 199 | cash pile (large) |
| [x] | `CashMega` | MEGA Cash Pack | 499 | cash pile (mega) |
| [x] | `Spins3` | +3 Wheel Spins | 19 | wheel '+3' |
| [x] | `Spins9` | +9 Wheel Spins | 89 | wheel '+9' |
| [x] | `SpeedUp1` | Speed Upgrade +1 | 19 | shoe '+1' |
| [x] | `Speed2x` | X2 SPEED [3 MINUTES] | 9 | shoe '2x' clock |
| [x] | `Offline3x` | 3X Offline Reward | 12 | moon + cash '3x' |
| [x] | `PlaytimeAll` | Claim All Playtime Rewards | 219 | gift pile |
| [x] | `ServerLuck` | 2X Server Luck [15mins] | 99 | clover '2x' |
| [x] | `ServerLuck4` | 4X Server Luck [15mins] | 399 | clover '4x' |
| [x] | `ServerLuck8` | 8X Server Luck [15mins] | 799 | clover '8x' |
| [x] | `SkipRebirth1` | Skip Rebirth 1 | 129 | rebirth star '1' |
| [x] | `SkipRebirth2` | Skip Rebirth 2 | 199 | rebirth star '2' |
| [x] | `SkipRebirth3` | Skip Rebirth 3 | 399 | rebirth star '3' |
| [x] | `SkipRebirth4` | Skip Rebirth 4 | 799 | rebirth star '4' |
| [x] | `SkipRebirth5` | Skip Rebirth 5 | 1599 | rebirth star '5' |
| [x] | `SkipRebirth6` | Skip Rebirth 6 | 3199 | rebirth star '6' |
| [x] | `SkipRebirth7` | Skip Rebirth 7 | 6399 | rebirth star '7' |
| [x] | `SkipEggs1` | Skip egg timer (1) | 19 | egg + clock |
| [x] | `SkipEggs2` | Skip egg timer (2) | 49 | egg + clock |
| [x] | `SkipEggs3` | Skip egg timer (3) | 99 | egg + clock |
| [x] | `SkipCommon` | Skip Common egg timer | 3 | common egg + clock |
| [x] | `SkipUncommon` | Skip Uncommon egg timer | 7 | uncommon egg + clock |
| [x] | `SkipRare` | Skip Rare egg timer | 12 | rare egg + clock |
| [x] | `SkipEpic` | Skip Epic egg timer | 20 | epic egg + clock |
| [x] | `SkipLegendary` | Skip Legendary egg timer | 36 | legendary egg + clock |
| [x] | `SkipMythic` | Skip Mythic egg timer | 54 | mythic egg + clock |
| [x] | `SkipDivine` | Skip Divine egg timer | 79 | divine egg + clock |
| [x] | `SkipPrismatic` | Skip Prismatic egg timer | 109 | prismatic egg + clock |
| [x] | `SkipGodly` | Skip Godly egg timer | 139 | godly egg + clock |
| [x] | `SkipOcean` | Skip Ocean egg timer | 179 | ocean egg + clock |
| [x] | `SkipHacker` | Skip Hacker egg timer | 219 | hacker egg + clock |
| [x] | `SkipTropical` | Skip Tropical fish egg timer | 79 | fish egg + clock |
| [x] | `SkipSeaBeasts` | Skip Sea Beasts egg timer | 179 | sea-beast egg + clock |
| [x] | `SkipPrehistoric` | Skip Prehistoric egg timer | 329 | dino egg + clock |
| [x] | `SkipAll` | Skip All Eggs | 299 | egg pile + clock |
| [x] | `BundleAll` | ALL IN ONE BUNDLE! | 799 | chest with all 4 perk icons |
| [x] | `BundleCashStrLuck` | BUNDLE 2x Cash + 2x Strength + Super Luck | 629 | chest with those perk icons |
| [x] | `BundleVipStrLuck` | BUNDLE VIP + 2x Strength + Super Luck | 669 | chest with those perk icons |
| [x] | `BundleVipCashLuck` | BUNDLE VIP + 2x Cash + Super Luck | 669 | chest with those perk icons |
| [x] | `BundleVipCashStr` | BUNDLE VIP + 2x Cash + 2x Strength | 419 | chest with those perk icons |
| [x] | `BundleStrLuck` | BUNDLE 2x Strength + Super Luck | 499 | chest with those perk icons |
| [x] | `BundleCashLuck` | BUNDLE 2x Cash + Super Luck | 499 | chest with those perk icons |
| [x] | `BundleCashStr` | BUNDLE 2x Cash + 2x Strength | 249 | chest with those perk icons |
| [x] | `BundleVipLuck` | BUNDLE VIP + Super Luck | 539 | chest with those perk icons |
| [x] | `BundleVipStr` | BUNDLE VIP + 2x Strength | 289 | chest with those perk icons |
| [x] | `BundleVipCash` | BUNDLE VIP + 2x Cash | 289 | chest with those perk icons |
| [x] | `WeightBigNormal` | Big Normal Weight | 4 | big normal dumbbell |
| [x] | `WeightSmallBone` | Small Bone Weight | 6 | small bone dumbbell |
| [x] | `WeightBigBone` | Big Bone Weight | 9 | big bone dumbbell |
| [x] | `WeightSmallMarshmallow` | Small Marshmallow Weight | 13 | small marshmallow dumbbell |
| [x] | `WeightBigMarshmallow` | Big Marshmallow Weight | 18 | big marshmallow dumbbell |
| [x] | `WeightSmallElectro` | Small Electro Weight | 24 | small electro dumbbell |
| [x] | `WeightBigElectro` | Big Electro Weight | 32 | big electro dumbbell |
| [x] | `WeightSmallPancake` | Small Pancake Weight | 45 | small pancake dumbbell |
| [x] | `WeightBigPancake` | Big Pancake Weight | 62 | big pancake dumbbell |
| [x] | `WeightSmallIce` | Small Ice Weight | 80 | small ice dumbbell |
| [x] | `WeightBigIce` | Big Ice Weight | 99 | big ice dumbbell |
| [x] | `WeightSmallCandy` | Small Candy Weight | 124 | small candy dumbbell |
| [x] | `WeightBigCandy` | Big Candy Weight | 180 | big candy dumbbell |
| [x] | `WeightSmallLava` | Small Lava Weight | 260 | small lava dumbbell |
| [x] | `WeightBigLava` | Big Lava Weight | 360 | big lava dumbbell |
| [x] | `WeightSmallToxic` | Small Toxic Weight | 489 | small toxic dumbbell |
| [x] | `WeightBigToxic` | Big Toxic Weight | 629 | big toxic dumbbell |
| [x] | `WeightSmallPlanet` | Small Planet Weight | 849 | small planet dumbbell |
| [x] | `WeightBigPlanet` | Big Planet Weight | 1099 | big planet dumbbell |
| [x] | `WeightSmallNature` | Small Nature Weight | 1149 | small nature dumbbell |
| [x] | `WeightBigNature` | Big Nature Weight | 1399 | big nature dumbbell |
| [x] | `WeightSmallCoral` | Small Coral Weight | 1559 | small coral dumbbell |
| [x] | `WeightBigCoral` | Big Coral Weight | 1899 | big coral dumbbell |
| [x] | `WeightSmallBeach` | Small Beach Weight | 2099 | small beach dumbbell |
| [x] | `WeightBigBeach` | Big Beach Weight | 2499 | big beach dumbbell |
| [x] | `WeightSmallPrehistoric` | Small Prehistoric Weight | 2999 | small prehistoric dumbbell |
| [x] | `WeightBigPrehistoric` | Big Prehistoric Weight | 3499 | big prehistoric dumbbell |
| [x] | `WeightSmallFood` | Small Food Weight | 4099 | small food dumbbell |
| [x] | `WeightBigFood` | Big Food Weight | 4999 | big food dumbbell |
| [x] | `WeightHacker` | Hacker Weight [150% BEST WEIGHT] | 329 | green code dumbbell |

## Gift products (4, not in the ref)
| Done | Key | Name | R$ | Icon idea |
|---|---|---|---|---|
| [x] | `GiftVIP` | Gift VIP! | 199 | crown + gift bow |
| [x] | `GiftCoins2x` | Gift 2x Cash | 149 | cash + gift bow |
| [x] | `GiftStrength2x` | Gift 2x Strength | 149 | arm + gift bow |
| [x] | `GiftLuck2x` | Gift Super Luck! | 449 | clover + gift bow |
