> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Stack For Eggs Test 2026-10-11
TEST agent, after LOOP / BASE / MONEY / HUD / WORLD. Main note: [[Stack For Eggs]]. Screenshots: `.tools/StackForEggs/shots/01..07`.

## Results
- `local/check.ps1`: CHECK PASS (29 files, config 650, StackSimTest 5224, econ 4734, selene 0).
- Act kinds: all 40 client kinds (`FireServer` + `act()` wrappers) have a server `H.<Kind>` handler. No auto-ban risk.
- Full Install.luau (EDIT, WORLD=false, HttpEnabled false after), fresh play: `StackTest selftest` = **PASS 175** (twice). Console clean (only Studio API-access + selftest lines).
- Kid playthrough (character_navigation + real walking): spawn -> Stack Zone -> Stack -> meter -> fall (77 m NEW BEST, Forest) -> egg -> "Wolves woke up!" -> run home 278 studs (Saved, ~12 s, chickens never closer than 47 studs) -> egg in bag -> Place -> hatch 9 s -> Dog $12/s (72 cash in 6 s) -> BigNormal weight $630 -> Lift 8 s = Power 48 -> stack again 52 m (higher). **The whole loop works.**
- UI checker (iPhone 14, iPhone 16 Pro Max, iPad 9th, 1080p; 23 pages): 1080p clean, iPad 2 MED, phones listed below.
- Map checker (step 3, walk 24): 31k/35k spots reachable, 0 pits, 0 one-way, 0 z-fights. Only fence/stall tops (2.9 studs) and floating luck rings (by design).

## Fixed by TEST (installed, CHECK PASS, selftest PASS, saved)
- StackClient tutorial step 5 "Place your egg" finished as soon as the egg reached home (it read `Plot.Eggs` = the egg bag). Now it reads `Plot.Pen`, points at the Eggs button and says "Tap Eggs, then Place it on your plot".
- StackClient thumbstick fit: the Slow Mode switch hung below the Left column and sat in the phone move area (HIGH on both iPhones). The move area now starts below the switch.
- StackLoop: "Wolfs woke up!" changed to "Wolves" (also "Mushroom Men").

## Remaining issues (ranked)
| # | Sev | Issue | Owner |
|---|---|---|---|
| 1 | HIGH | **New kids never get stronger.** Lifting can only be turned on in the Weights window (at the Weights stall). Nothing tells you, no weight Tool in hand (the ref gives you a weight to click). Power 0 + PERFECT = 48 m = always Plains. Fix: hand the weight as a Tool / auto-lift button on the HUD + a tutorial step "Lift to get stronger". | BASE (+HUD tutorial) |
| 2 | HIGH | MODELS assets (eggs, items, creatures, pets in `assets.json`) are not in `ReplicatedStorage.StackModels` yet, so stack items, creatures and eggs are plain boxes (see shots 03, 05, 06). | MODELS / install |
| 3 | MED | Standing still after "X woke up!" = Caught in ~2.4 s with no "RUN!" cue on screen first. The "Run home! N studs" bar only shows after Run starts. Add a big "RUN!" + arrow home at Run start. | LOOP |
| 4 | MED | No rating word (PERFECT / GREAT...) seen big in the middle after Tap to Stop (ref shows a huge "PERFECT!"). Check it shows for 1+ s. | LOOP |
| 5 | MED | HUD tile labels 13 px on iPhone 14 (Shop/Items/Index/Rebirth/Invite). Slow Mode "OFF" text cut off on both iPhones. Top-bar "!" badges poke above the safe area (y -60) on all touch devices. | HUD |
| 6 | MED | Floating "+$" income popup draws over the "Speed: 24" stat (shots 06/07). | HUD / BASE |
| 7 | MED | No overhead name + $/s tag over the player (ref "KeiBlox $1.3k/s"). | BASE |
| 8 | LOW | Profile still has template starter items `ItemA` / `ItemB` (C.Starters); quest `Roll5` can never finish (no gachas). | Rewards / config owner |
| 9 | LOW | `Hatched` Fx sends slot "2" while the pet went into pen slot 1 (check the 4th arg). | BASE |
| 10 | LOW | Roblox pathfinding can't route to `Plots.PlotN.Base` (MoveTo works; the target is inside the slab). Only matters for tests. | WORLD |
| 11 | LOW | Fence rails / Trails stall top are standable (2.9 studs). Harmless. | WORLD |
| 12 | LOW | Stack Zone floor text reads upside-down when you walk in from the lobby (fine from the lane camera). | WORLD |
| 13 | LOW | UI checker LOWs: window titles 1.6 px off centre, small (19-21 px) secondary text, pops not anchored 0.5. | HUD |

Note: 3D screenshots come out black when Studio is minimized; `StudioOffscreen.ps1` only parks it when it is minimized at that moment.
