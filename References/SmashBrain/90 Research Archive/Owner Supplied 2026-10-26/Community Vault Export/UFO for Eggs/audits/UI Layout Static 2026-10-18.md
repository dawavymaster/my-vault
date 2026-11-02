> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Layout Static audit 2026-10-18 (file side, no Studio)

Numbers worked from code: HUD scale s = 0.5 (390x844), 0.557 (844x390), 0.587 (iPad 1024x768), 1.1 (1080p); root = CoreUISafeInsets (already under the top bar); jump button 70 px at (1,-95,1,-90) on small phones (Roblox default, ASSUMED).

| File | Element | Screen | Problem | Fix | Status |
|---|---|---|---|---|---|
| UfoHud.luau | Money / stat rows | all | rows 2 px apart; 46 px text + 4 px outline touched the next row | `ROW_GAP = 6`, MONEY_H uses it (main button / left grid follow) | ASSUMED (math only) |
| UfoHud.luau | Event tokens + CLAIM EGG | 844x390, 390x844 | on touch they sat LEFT of the chip: x 387-492 vs main button 275-475 (y overlap 246-293); portrait reached the left grid | touch: right-aligned ABOVE the chip, 6 px gap (beside the wheel, not over it); PC unchanged | ASSUMED |
| UfoHud.luau | Offers box vs right column | short touch (844x390) | no room above the column (column top ~42 px, offer 130 px): clamped to y 0 the offer button lay over Egg/Paw tiles | when it cannot fit above, the offer hides on that screen (owner rule: never beside); placeOffers re-runs every 1 s, writes once | ASSUMED - owner should confirm hiding offers on landscape phones |
| UfoHud.luau | Offer button pop | all | pop UIScale 0.7->1 grew from top-left | AnchorPoint 0.5 / Position 0.5 (same rect) | VERIFIED (code) |
| UfoHud.luau | Event chip Pulse, event bar Kick | all | pulse/kick UIScales anchored top-left | centre-anchored, same rect | VERIFIED (code) |
| UfoVip.luau | Own "VIP name" tag | all (V54 shot) | own tag sat mid-screen over the player | own tag not drawn on own client (like Roblox's nameplate); others still see it | ASSUMED |
| UfoHud.luau | Top-centre lines (V54) | all | TUTORIAL COMPLETE (U.announce), offline banner, "FREE ... Egg! Place it!" (U.toast) already go through U.topStack (max 3, 6 px gap) and do not overlap each other; the clash is with WORLD billboards: "Common Egg x1.0" (egg BillboardGui, UfoPlot.luau ~429), FURTHEST LAUNCH / TOP CASH/S / FREE REWARDS | none in HUD; world-tag fix belongs to UfoPlot / UfoWorldBuilder seats | UNRESOLVED (other seats) |
| UfoPlot.luau ~717 | UfoCashPop "+$8.6K" | close camera | BillboardGui sized in studs (2.6 x 0.9), so near the camera it grows huge and covers the Index tile | proposed: offset px size (e.g. fromOffset) + UITextSizeConstraint, or MaxDistance / smaller studs; HUD "+$" pop in UfoHud already starts at the money line | UNRESOLVED (UfoPlot not my file) |
| UfoWorldBuilder.luau ~2341 | Leaderboard TitleTag (WEEKLY TOP SPENDERS, TIME PLAYED) | 1080p shot | BillboardGui 18 x 3.2 studs at +16.5 studs, MaxDistance 220: floats over the boards into the top-left icon row | proposed: SurfaceGui on the board top, or StudsOffset ~11 and MaxDistance ~120 | UNRESOLVED (not my file) |
| UfoHud.luau | Top-row buttons | old 36 px top bar, touch | 30 px buttons, pads capped by 8 px gaps -> ~38 px wide taps | none (new 58 px bar gives 46 px) | UNVERIFIED |
| UfoHud.luau | Event bar / feed vs Offers | 390x844 portrait | full-width top lines can reach the offer (x 222-359, y 67-197) | none; needs Studio shot | UNVERIFIED |
| UfoUIWindow.luau | Window header / X / fit | all | title box ends 16 px left of the X; windows clamped under the top bar and inside 96 % safe width; titles TextScaled | none needed | VERIFIED (code) |
| UfoUIWindow.luau | U.moneyBars | - | unused helper (no callers) | none | VERIFIED (grep) |
