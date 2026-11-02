> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab - Robux prices (2026-10-04, v11)

Source of truth: `C.Passes` / `C.Products` in `.tools/CatchACrab/CrabConfig.luau`. Managed pricing OFF on everything. Your account shows 10% less (Roblox Plus). Icons: `.tools/CatchACrab/img/make_store_icons.py` (house badge style).

## Game passes (forever, every one giftable for the same price)
| Pass | R$ | What it does | Pass id | Gift product id |
|---|---|---|---|---|
| Auto Catch | 149 | grabs the closest crab in reach every 2.5 s | 2006985316 | 3716536294 |
| Bigger Bucket | 99 | +4 bucket spots | 2005977332 | 3716536334 |
| 2x Luck | 99 | rare crabs 2x more often (hidden where paid random items are restricted) | 2004921289 | 3716536400 |
| 2x Cash | 149 | customers pay double | 2006973322 | 3716536425 |
| Fast Customers | 99 | customers come 2x as often | 2005329307 | 3716536479 |
| Golden Crab | 199 | a golden crab buddy follows you, +50% cash | 2006373262 | 3716536507 |
| VIP | 249 | +25% cash, rainbow ~ VIP ~ tag + [VIP] in chat | 2006595325 | 3716536559 |

## Small buys (developer products)
| Product | R$ | What you get | Id |
|---|---|---|---|
| 2x Cash | 6 | double cash 15 min (stacks by adding 15 min) | 3716535977 |
| Lucky Bait | 9 | 2x luck 15 min | 3716536089 |
| Customer Rush | 9 | customers 2x as often 15 min | 3716536159 |
| Super Bait | 19 | 5x luck 15 min (replaces Lucky Bait while on) | 3716536190 |
| Handful of Coins | 5 | 0.2x the Bag (v16) | 3716544597 |
| Chest of Cash | 36 | 1.75x the Bag, best value (v16) | 3716544669 |
| Bag of Cash | 23 | $250 x 5^(zones-1): $250 / $1.25K / $6.25K / $31K / $156K | 3716535833 |
| Server Luck | 36 | everyone in the server 2x luck 15 min | 3716536224 |
| Starter Pack | 36 | $500 + 15 min Lucky Bait + 15 min 2x Cash, first 24 h, once | 3716536242 |

Code: RELEASE = $250 (owner 2026-10-04).
Most stacked: 2x Luck x Super Bait x Server Luck = 20x luck; VIP x Golden x 2x Cash pass x 2x Cash boost = 7.5x cash.

## Daily Deal (v16)
No extra product: today's small buy (UTC day, `C.DealOf`) counts double once per player per day - 2x boost time or 2x cash. Rotation: 2x Cash, Handful of Coins, Lucky Bait, Bag of Cash, Customer Rush, Chest of Cash.
