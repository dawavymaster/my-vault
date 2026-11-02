> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Release Readiness 2026-10-19 (read-only audit, no Studio run)

Sources: STATUS.md, DECISIONS.md, TEST_CHECKLIST.md, Product IDs.md, GAPS.md, RC Checklist 2026-10-19.md, Playtest Sweep / Verify Batch / UI Check 2026-10-19, V49 prepublish report, code at HEAD f814878.

## BLOCKERS (fix before publish)
1. **ServerStorage.OwnerReference still in the place.** Roblox publishes everything; save a backup .rbxlx and delete OwnerReference from the published copy (owner OK needed). It holds all the "not authorized" sounds.
2. **No release-candidate pass on the build being published.** RC Checklist rows all UNVERIFIED; prepublish report is from 10-18 (V49). Needed: commit/revert loose hunks, Install, selftest all PASS (last 635 on f814878), rerun local/prepublish_check.luau, save.
3. **Event Egg shown odds != granted roll** (blocks only once a real Id is set). Shop shows Farm odds at luck 1 from Rare; grant rolls a weighted unlocked zone (best 60 %), luck 2 x event, MinRarity Rare (Epic in Hatch2x). Fix the display or grant before an Id.

## OWNER ACTIONS (Creator Hub)
| Item | Name | Price | Where |
|---|---|---|---|
| Dev product | Event Egg | 49 R$ placeholder (owner OK) | C.Products.EventEgg.Id (fix blocker 3 first) |
| Game pass | Faster Helper | owner decides | UfoHelperConfig H.PASS.Id + C.Passes row (Claude wiring) |
| Notification strings | "Your free spin is ready", "Your eggs finished hatching" | - | C.NOTIFY.MSG (Notifications Setup.md) |
| API key | scope user.user-notification:write, universe 10771133692 | - | experience secret UfoNotifyKey (never paste in chat) |
| Optional | Robux step for Thrust 14-17, badges, pass icons | owner | - |
| Before publish | UfoFreshTest OFF (Studio-gated anyway); remove OwnerReference | - | - |

## UNVERIFIED (needs a Studio check)
- Guardian escape after buying Speed (sims only); A/D steering.
- Hatch shake/crack/pop frames; real-tap LAUNCH on phone.
- Mystery Egg prize from paid spins shows no inner odds (owner/policy call).
- Notify opt-in prompt on screen; Helper panel opening from its 3D sign.
- Phone: Online/Gifts text 13 px; zone bar, wheel, store icons, HUD plates shots.
- Return glide seated; cyan bar / yellow glow over dome.
- UFO walk-speed %, objective banner after tutorial, purchase fireworks, landing hole removed, hub one-line safe zone + pens z 70.
- Leaderboard values; multiplayer (plots, trade, gifts, guardian targeting); SCOPE print per Play.

## OK (checked in code)
- UfoFreshTest, test label, every UfoTest/Vis verb are Studio-gated; live scope "_".
- Event Egg / Faster Helper / notify ids hidden or skipped cleanly while unset.
- PolicyService fail-closed for all paid random items; analytics 10 funnels, 77 custom events.
- Only live debug: SCOPE print to server log (optional to gate).

## Owner orders 2026-10-19 (status)
VERIFIED: guardian spawn clear + contact catch (Farm, Candy); zone 9 + Zorblax; Cluckzilla; index no freeze; pen steps; walk speed; leaderboard title removed; Auto Place toggle; Thrust any order / Speed in order; pen gate; Equip Best pad (look needs owner OK); outskirts empty; launch bar; yellow beam removed; HUD plates Eggs+Pets; head inside dome (measured); wind streak; chase sounds/music.
PARTIAL/UNVERIFIED: escape after Speed; egg hatch pop frames; fireworks; landing hole; objective banner; hub single line / pens z 70; chest animal size; zone bar shots; glide.

## Code audit 2026-10-19 (roblox-reviewer) -> RELFIX seat
HIGH: receipt double grant on failed save; paid egg lost at pending cap; load sanitizer drops records; helper bypasses pending cap. MEDIUM: guardian loop no pcall; helper loop no pcall; rehomePen geometry guard; EventEgg buyable without event. LOW: Tut act cooldown; pass re-check; cleanEgg re-roll only pending/growing; dead Max=20. + EventEgg odds display = grant (blocker 3).
