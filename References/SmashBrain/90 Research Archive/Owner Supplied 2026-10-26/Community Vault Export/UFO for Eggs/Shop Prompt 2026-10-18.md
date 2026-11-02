> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Shop Prompt (2026-10-18)

Paste into the UFO for Eggs chat. Written after reading the shop code (`UfoShop.luau`, `UfoShopServer.luau`, commits 1c9da14 -> 217d6d1), `Product IDs.md`, `DECISIONS.md`, `references/Throw-an-Egg-UI.md` (Shop row) and the open shop rows in `TAE Compare R9/R10`. The shop already exists. This is a copy-Throw-an-Egg finish pass, not a rebuild.

```
UFO FOR EGGS - SHOP FINISH PASS (copy Throw an Egg's shop; the shop already exists, don't rebuild it).
Load skills first: roblox-game-studio, ufo-for-eggs-dev, studio-agent-coordination, reference-game-copy, roblox-ui-checker,
roblox-dev:roblox-security, roblox-dev:roblox-ui, impeccable. Read: UFO for Eggs\STATUS.md (bottom), DECISIONS.md (every
shop / product / Robux line), Product IDs.md, references\Throw-an-Egg-UI.md (Shop row + rules 1-9), TAE Compare R10 (Menus
row + items 4/78), .tools\UFOForEggs\CONTRACT.md (shop / Robux sections), then UfoShop.luau + UfoShopServer.luau.
Reference frames: Reference Images\UFO for Eggs\video\TAEUI_23..28 (Shop, all sections) - put each next to our shot.

STEP 1 - AUDIT (read-only, one Opus subagent): a gap table, our Shop vs TAEUI_23-28, row by row: window size (TAE 49% W x
58% H), title bar, Gift button, section order + headers, card size/art/colours, ribbons, price buttons (rainbow R$),
purchase feedback (green top feed line "<item> purchased!"), scroll, empty states. Plus these known open rows:
  a. Cash tab: Cash1-4 (Cash Pack 9 / Bag 29 / Crate 89 / Vault 199) wired in 65a9797 but never re-shot - is it filled?
  b. Bundles: "empty band under a single card" (R10) - 217d6d1 says fixed; re-shoot.
  c. Owner item 13: "Shop more appealing; every gamepass/dev product has a matching icon" - list any card whose icon doesn't
     say what it sells (U.productIcon).
  d. Body stud contrast (MN1): faint - body alpha ~0.7 in UfoUI U.studs, judge on the shot.
  e. Phones NEVER shot (R10 #4): Shop at 390x844, 844x390, iPad, 1080p via roblox-ui-checker; R5 had a clipped button on
     iPhone 14.
  f. Batch 4 passes/products (VIP, 2x Cash, 2x Luck, Fast Hatch, Auto Hatch, Bigger Pen, +2 Active Pets, Deal, x2 Luck 15 min,
     Server Luck) - does each show in the right section, with a TRUE one-line effect, and "Owned" once bought?
  g. Contextual buys stay OUT of the shop (Skip Hatch on eggs, Thrust x1.5 / Thrust+Speed steps on their rows, Skip Rebirth in
     the Rebirth window) - confirm each is reachable where TAE puts it.
Show me the table (ranked H/M/L, each row VERIFIED/UNVERIFIED) before fixing.

STEP 2 - FIX (parallel Opus file agents by file ownership, AGENT_BRIEF prompts; only the lock holder touches Studio):
- Copy TAE's structure and look; never its names, numbers or art. Keep our tabs only if TAEUI_23-28 shows tabs - if TAE is
  one vertical scroll with section headers (Exclusives / Gamepasses / Booster Packs / Money), follow TAE and tell me.
- Prices: live from Creator Hub (Managed Pricing is ON) via the existing fetch; config prices are fallbacks only. Never type a
  Robux number into UI text. Id 0 = card hidden.
- Paid random (any egg/spin with odds) shows its real odds and is hidden for PolicyService-restricted players.
- Never prompt a purchase during a run (Board -> landing); never sell escapes or zone unlocks (DECISIONS). Robux on Thrust/
  Speed is only an ALTERNATIVE to the cash button for the same step.
- A NEW product (e.g. TAE's limited egg with "N remaining", a big bundle with % OFF) = list it with a proposed price and ASK
  me; don't create it. Any % OFF / "remaining" text must be true by construction.

SECURITY (server): ProcessReceipt grants once per PurchaseId (saved before PurchaseGranted), passes checked with
UserOwnsGamePassAsync, gifting (if the Gift button comes back) = one lock per gifter, target in server, can't gift an owned
pass. Selftest rows for every product kind (Studio grants only).

DONE WHEN: local\check.ps1 CHECK PASS; Studio selftest PASS (count it); every shop tab/section shot on 1080p + the 3 device
sizes next to the TAE frames (Screenshots\V5x_shop_*); one live test buy of a 9 R$ item in Studio (test purchase) shows the
green feed line + thank-you; analytics funnel Opened Shop > Tapped Buy > Bought still logs. Save (SaveStudio.ps1 "Ufo For
Eggs"), never publish. Log: STATUS line, TEST_CHECKLIST rows, DECISIONS for my answers, Design Rules for taste, Changelog.
Reply short: the table, what changed, what needs my yes.
```
