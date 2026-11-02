> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roll a Lumberjack Shop Prompt

Paste into the Roll a Lumberjack chat. Build A Nest's shop + everything its launch-day funnels taught (2026-10-04). Related: [[Roll a Lumberjack Starter Prompt]], [[Catch a Crab Shop UI Prompt]], [[Analytics Log]].

```
Build the Roll a Lumberjack SHOP (UI + products + server) - like Build A Nest's "Exclusive Shop", plus the fixes its real data asked for.
Before starting: use your skills (roblox-ui, roblox-dev security/new-system), read the vault (Design Rules, Lessons Learned,
Analytics Log, Robux Prices, Monetization notes, Roblox Wiki "Monetization and Economy") and run
`graphify query "Build a Nest shop store robux products funnel"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): .tools\BuildANest\NestClient.luau (Store section in refreshPanel, card(), fancyCard(), robuxButton(),
priceButton(), glisten(), window(), the FirstDeal card), .tools\BuildANest\NestServer.luau (handlers.Robux, grantRobux,
ProcessReceipt, handlers.Gift + gift locks), .tools\BuildANest\NestConfig.luau (C.Robux, C.Deals, C.StarterPack).

WHAT TO SELL (charm prices, lots of cheap buys, managed pricing OFF, real odds, real timers, no fake "limited" offers):
- Gamepasses (99-249 R$): 2x Luck, 4x Luck, Faster Chop, 2x Cash, Auto Collect, VIP (+cash, VIP tag, 2x daily). Every pass
  giftable (separate "Gift: X" dev products).
- Cheap buys (5-36 R$): 2x Cash 15 min (6), Daily Deal (15, one a day, real timer), "Get the Rest" for small cash gaps (19),
  Server Luck 15 min for everyone (36), Starter Pack (36, real 24 h, rare lumberjack + cash).
- Lumberjack-specific: Lucky Seeds (rarer trees grow), weather products (Snow / Storm / Autumn / Golden weather for this server,
  3 min, like Build A Nest's), a Giant Redwood skip/extra chop boost for the Lumberjack Games, cash packs (bigger = more per Robux).
- Robux per payer is usually tiny at launch (buyers take only the cheapest thing) - give real value bundles at 49-99 R$ too.

LOOK (same style as Build A Nest):
- Studded header with the shop icon poking out, big FredokaOne title, blue "Gift A Player" button, icon-pack red X.
- Sections "~ FEATURED ~" (Starter Pack + Daily Deal with real timers), "~ BOOSTS ~", "~ WEATHER ~", "~ CASH PACKS ~", "~ GAMEPASSES ~".
- Cards: big Free Icon Pack v3.1 "1st Outline 256px" icon, turning rays, shine sweep, drifting faint icons (one shared loop, only
  while open); green Robux button with a big Robux icon; "OWNED" for owned passes.
- Phones first: same layout scaled, ~90% wide, scrolling, text >= ~22 px, never under Roblox's top bar.

SELL WHERE PLAYERS LOOK (Build A Nest's funnels: only 25 of 307 players ever opened the shop):
- Tapping a boost / weather / luck icon on the HUD opens the shop scrolled to that section.
- After the FIRST rebirth: one small dimmed card with today's Daily Deal ("No thanks" / Buy) - never on top of another window.
- When a roll is a little too expensive: "Get the rest" card.
- Starter Pack tile on the HUD while it's on sale (real countdown).
- Thank-you card after EVERY purchase; global rainbow chat line ONLY for gamepass buys/gifts.

SAFETY (non-negotiable):
- Server decides everything: prices/ids from the server's own config; ProcessReceipt grants exactly once (receipt ids saved, only
  PurchaseGranted after a successful save); gamepasses verified with UserOwnsGamePassAsync (PromptGamePassPurchaseFinished alone
  is NOT proof); gifting: target must be in the server, can't gift an owned pass, one gift lock per gifter released on
  cancel / delivery / leave. Robux request types are in the auto-ban type list (never ban for cooldowns/lag).
- Funnel every product: Opened Shop > Tapped Buy > Bought (plus Starter, Boost, Gift, Weather funnels) - max 10 recurring funnels.

DONE WHEN: selftest covers every product grant (Studio test grants only), screenshots on iphone_14 / iphone_16_pro_max /
ipad_9th_generation / hd_1080 (show me), products created on Creator Hub (ask me before creating them), installed in EDIT mode,
HTTP off, saved + published, version checked on Creator Hub, vault Changelog / Lessons / Request History updated.
```
