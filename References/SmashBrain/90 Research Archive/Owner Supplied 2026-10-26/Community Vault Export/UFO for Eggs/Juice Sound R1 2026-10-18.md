> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: JUICE + SOUND (R1)
updated: 2026-10-18
tags: [ufo-for-eggs, juice, sound, tae-compare, sfx]
---
# Juice + Sound R1 2026-10-18

Scope: sound and juice only. Animal models, map builder and UI kit colours untouched. Inputs: `Sound Requirements 2026-10-17.md`, `Sound IDs 2026-10-17.md`, `TAE Compare R6` / `R7` (sound + juice rows J1-J7), `UfoUISound.luau`, `UfoConfig.luau` C.SFX.

Tags: **VERIFIED** = read in a file or ran it today. **ASSUMED** = inferred. **UNVERIFIED** = needs a Studio listen or console check.

## 1. Sound-permission errors (owner ask)
- The 23 "not authorized / share access" ids are the owner's reference guard Sounds in `ServerStorage.OwnerReference.Animals.<Zone>.Guard` (AfterWakeSound, FootstepSound, Hit, SleepSound). Source: `ASSET_REQUESTS.md` (scan of 8069 descendants, 0 scripts). VERIFIED (2026-10-16 scan, same 23 ids as the R4 console list).
- Cross-check today: none of the 23 ids appears in any `Ufo*.luau` or `UfoConfig.luau`. VERIFIED (grep). So no game sound is blocked by these ids and nothing in our code needed a swap.
- Fix is on the owner side: share access in Creator Hub for those 23 ids, or delete the Guard Sounds in OwnerReference (not touched by us, the owner's reference).
- Console re-check in Studio: UNVERIFIED this round (Studio not used, lock held by other seats).

## 2. No overlapping sounds (owner rule, TAE J1)
- Already in `UfoUISound.luau` U.sfx (R2 item 32): pooled Sounds, same key within 0.04 s skipped, within 0.12 s restarts, <= 2 voices per key, <= 10 one-shots overall with priority cut, High one-shot ducks Low + UI + Ambience to 45 % for 0.35 s. VERIFIED (code read today).
- Not changed. Audible result UNVERIFIED.

## 3. Music louder (owner rule)
- `C.SOUND_GROUPS.Music` 0.8 -> 1.0 (about +2 dB on hub, run and escape music). VERIFIED (config diff, commit fb39777).
- Music still ducks to 0 during the timing meter (UfoRun, Part 22.3) by design. ASSUMED that the owner means the loudness at play, UNVERIFIED by ear.

## 4. Feedback on every action (what fires now)
| Action | Cue | Status |
|---|---|---|
| Button press | Click / Pop (U.tapConnect + U.button) | VERIFIED wired (13 + 9 call sites) |
| Buy (coin) | UpgradeBuy / Pickup | VERIFIED wired |
| Buy (Robux) | purchaseRobux / purchaseFail | VERIFIED wired |
| Launch | launchRiser, meterTap, meterGo, launchLock, IgnitionBoom via touchdown | VERIFIED wired (UfoRun) |
| Hatch | hatchRoll, eggWobble, reveal<Rarity> | VERIFIED wired (UfoHatch) |
| Catch (caught) | caughtGrab | VERIFIED wired (UfoRun 1489) |
| Cash tick (income pop) | cashTick (was Cash) | VERIFIED changed (UfoHud 668) |
| Daily claim | dailyClaim (was Cash) + confetti 30 | VERIFIED changed (UfoHud 921) |
| Gift claim | giftClaim (was Cash) | VERIFIED changed (UfoHud 999) |
| Quest claim | questDone (was Cash) | VERIFIED changed (UfoHud 1091) |
| Index claim | indexClaim / indexClaimAll (was Pickup) | VERIFIED changed (UfoIndex 108) |
| Rebirth press | rebirthBlast + camera punch 0.6 / 0.35 s | VERIFIED changed (UfoRebirth 112); feel UNVERIFIED |
| Level-up (claim) | LevelUp | VERIFIED wired (UfoHud 801, 1546) |
| Window close | Close | VERIFIED wired (UfoUIWindow 193) |

- sfx_lint: 114 keys wired, 24 pending other seats (was 107 / 33). A seat trigger already cued now counts as wired. PASS.

## 5. Not done in R1 (honest list)
- No new Creator Store audio. No IsLoaded check in Studio, so no id was replaced. UNVERIFIED which C.SFX ids are silent in this place.
- Still pending seat wiring (24): stand enter/exit, train start/stop, event starts (gold / toxic / 2x), offer pulse, badge pop, shop twitch, page slide / tab switch, offline welcome-back, upgrade-at-cap, rebirth skip (Robux already plays the purchase cue), wheel big / win (wheel calls them through a ternary, so the lint still lists them).
- New tween pops, number pops and particle bursts on buy / catch / claim: not added. The TAE set (R7 J5, L1-L3) says the run already has count-up, confetti and bursts. New juice needs a Studio look first.
- Lunge flash rate (R7 J4, 3.5 Hz claim) not re-found in UfoEscape.luau; not changed.

## 6. Checks
- check.ps1: CHECK PASS (tests pass, selene 0 errors). luau-lsp WARN is the pre-existing UfoClient U-table list, not from this change. Commit fb39777.
- Selftest (ServerStorage.UfoTest "selftest"): NOT RUN. studio.lock was held by `map-r5-bevel` (09:08) and then `playtest-r7` (09:14). UNVERIFIED until a Studio slot is free.
