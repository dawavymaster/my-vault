> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Monetization QA 2026-10-18 (partial, lock released early for URGENT anim seat)

Scope: 7 game passes + 38 developer products from Product IDs.md Batch 4. Commit 31bd592.

## Done (VERIFIED)
- Batch 4 ids: all 45 match UfoConfig.luau (script cross-check, 45/45).
- Live Studio Play (Client): no visible "Soon" / "Coming soon!" text on the HUD. Server selftest PASS 536.
- Wiring checked in code: every pass has UserOwnsGamePassAsync checks (UfoServer join + PromptGamePassPurchaseFinished).
  Gift versions: Gift<Pass> products mapped via IDS.gift / F.giftId; H.Gift uses PromptProductPurchase.
- Button surfaces found in code: passes + Deal + BoostLuck15 + ServerLuck + FastHatch/AutoHatch/BiggerPen/ActivePlus2 in UfoShop;
  ClaimGifts in UfoHud (line ~936) and UfoRewardsServer; SkipHatch1 in UfoPlotServer; SkipHatch2-5, ThrustMult1-4,
  SkipActive1-5, SkipPen1-8, Skin*, Gift* are built dynamically in UfoShop from key prefixes (no literal key).

## NOT done (UNVERIFIED)
- Per-item click in Play and reading the Roblox purchase prompt (name + price). No prompt was opened, so no item is VERIFIED as prompt OK.
- Gift flow opening, skin buttons, Hatch Now tiers 2-5, thrust tiers 2-4, pen/active tiers in Play: not clicked.
- Screenshots Screenshots/V50_* not taken.

## Wiring bugs found
- None confirmed in code. No commit made.

## Checks
- check.ps1 (run twice): CHECK PASS (tests + selene 0). One earlier run reported tests FAIL with no reproducible failure
  on rerun (an uncommitted UfoConfig.luau edit by another seat was in the tree at the time; UNVERIFIED cause).
- Selftest PASS 536.
