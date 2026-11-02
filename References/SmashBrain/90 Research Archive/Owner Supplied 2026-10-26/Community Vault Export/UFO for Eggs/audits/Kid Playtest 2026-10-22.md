> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Kid Playtest 2026-10-22 (V95 seat, report only, no code edited)

Build: HEAD 02e0943 installed in Studio "Ufo For Eggs" (EDIT), selftest **PASS 719** (fresh play session). Fresh test profile (UfoFreshTest = true, left TRUE). Played with the Studio mouse/keyboard harness as a 9-year-old: clicks on real buttons, no cheats until the UI sweep (`vis tutdone` only for the sweep). Seconds are session time, about plus or minus 15 s (wall clock, not logged to the frame); run phases are exact (client log).
Report-a-bug check: test report sent, `UfoTest:Invoke("feedback:1")` returned `[]` because that reads the LIVE store; the Studio store read `feedback:1:studio` returned the report (Kind Confusing, Ctx PlaySec 326, Cash 4924). Reader works, default read is empty in Studio (row 12).
Screenshots: `UFO for Eggs\Screenshots\V95_*.jpg` (12 copied; the rest were viewed live).

## Ranked findings
| # | Second | What happened | Sev | Likely file |
|---|---|---|---|---|
| 1 | 0:00-0:45 | **FIXED 5f02028** (first launch boards from anywhere, pad reach 12 -> 22; Studio UNVERIFIED) Tutorial says "Tap LAUNCH UFO to board your UFO" but no Launch button exists: the player spawns 16 studs from Pad1 and the button needs 12 (PAD_MAX_DISTANCE). Kid stands still, 30-45 s lost. Only a tiny arrow at the bottom of the tutorial card. V95_02 | HIGH | UfoConfig (RUN.PAD_MAX_DISTANCE 12 vs spawn), UfoClient tutorial step 1 / UfoRun nearPad |
| 2 | 1:15 (Escaping) | **FIXED 5f02028** (chase starts after grace 2.5 s first 3 escapes / 1 s later, cam frames guardian, big HOLD W/GO ▲ cue; Studio UNVERIFIED) Escape gives under 1 s: with no W held, Escaping 41.4 s to Caught 42.2 s (0.8 s). With W held it ends in 2.8 s ("EGG SECURED"). Banner "RUN! Hold W to fly home!" appears the moment it starts; a 9-year-old cannot read and press in 0.8 s, fails the first escape. No guardian seen on screen. V95_41 | HIGH | UfoRunServer / UfoGuardianServer (grace before the first catch), UfoEscape |
| 3 | 1:20 | Whole loop Launch tap to EGG SECURED is about 15 s (Timing 1.3 s, Launch 3.3, Extract 4.6, Escape 2.8); the "guardian chases" moment never reads. Boring fast, or broken guardian in the first run | MED | UfoRunPhases / TUNING |
| 4 | 4:30-5:10 | The first menu views: when the tutorial ends about 12 things appear at once (Shop, Index, Rebirth, Claim, Spin, X2 Cash, Starter Pack, Friend Boost, Next event, 3 stacked toasts). Overload. V95_18 | MED FIXED | UfoHud reveal order |
| 5 | 4:10 | **FIXED 5f02028** (card text FitWidth, never left small, shown 3.2 s; Studio UNVERIFIED) Wheel result shows in the tiny hub circle and is cut ("You $4."): the prize amount is unreadable. Money jumps 462 to 4.8K with no clear message. V95_23 | MED | UfoWheel |
| 6 | 3:30 | Rebirth: "x1 > x1.5" icons have no labels, "Reach Mossy Hollow" but the bar says "Thrust 50 / 1360" (two different goals). Skip costs 117 Robux, right under it. V95_20 | MED FIXED | UfoRebirth |
| 7 | 2:40 | Egg placing: two red arrows point at different spots, neither at the egg; the egg lands on the fence line, partly outside the pen; hint text breaks mid-line "move your egg -". V95_10 | MED | UfoPlace, UfoPlot tutorial arrows |
| 8 | 4:50 | World billboards "Thrust Upgrade" and "Mystery Egg" overlap and clip ("Thrust Upgrad"). V95_25 | MED | UfoStands / UfoWorldBuilder (label size or spacing) |
| 9 | 5:50 | Top-bar gift icon tooltip says "Social" but opens "Rewards"; rewards also reachable from the Claim tile, Daily icon and Spin button (4 entries, 3 names). V95_32 | MED FIXED | UfoSocial / UfoTopbar |
| 10 | 3:10 | Timing meter: tutorial says "Tap on the green" but the bar is grey/yellow bands with no green and no marked sweet spot; later runs say only "Click to Launch!". Kid taps randomly. V95_05 | MED | UfoRun meter UI |
| 11 | 3:20 | Speed window ("Upgrades", vertical list) is built differently from Thrust (horizontal cards, titled "Thrust"). Thrust card tutorial arrow sits on the "+15 Thrust" text. V95_33 | LOW | UfoUIWindow / Stands windows |
| 12 | 5:30 | `feedback:1` is empty in Studio (reads LIVE store); the test report is under `feedback:1:studio`. Also Ctx Client = "?" | LOW | UfoVisServer, UfoFeedbackServer |
| 13 | 4:40 | Eggs panel shows duplicate lines ("1 egg to place! Walk into your pen." and "Place your egg in your pen!") in a half-empty box. V95_24 | LOW | UfoHud eggs panel |
| 14 | 0:05 | First screen after spawn: camera faces a wall, the pad plaza in the corner, giant UFO fills the view on the pad (V95_03). Toxic Fog event plus dark green sky in the first minute looks scary | LOW | UfoEventFx (no event in tutorial), camera |
| 15 | 6:00 | Update log newest entry 2026-10-17, stale; shop opens on a Robux 33 offer | LOW | UfoSocial UpdateLog data |

Harness notes (not game bugs): mouse wheel in Settings zoomed the camera to 128 studs (CameraMaxZoomDistance 128, a real kid on a PC could do this too: LOW, UfoClient camera clamp); the mouse tool needs GUI coordinates (screenshot Y minus 58).

## UI checker (roblox-ui-checker, read-only, fresh profile + `vis tutdone`, HEAD 02e0943)
| Device | Viewport | HIGH | MED | Notes |
|---|---|---|---|---|
| iPhone SE (iPhone 7) | 667x375 | **0** | 31 | LOW only 21 px tile labels |
| 480x320 | 480x300 | **4 (FIXED, cc3a678: gap 8, 60% width, wider labels; UNVERIFIED in Studio)** | 48 | HUD tile labels Shop / Index / Rebirth / Claim render **10 px** (was 12 px in V93: worse); the 4 left tiles overlap each other by 21 px; Spin, NextEvent outside safe area |
| iPhone 14 | 750x390 | **0** | 24 | Spin over jump gone; Claim near thumbstick gone (the 2 earlier HIGHs were on iPhone 16 Pro Max, not re-run here) |
| iPad 10th gen | 1180x820 | **0** | 7 | clean |

Earlier HIGHs: Spin over jump FIXED on iPhone 14 (not re-verified on 16 Pro Max); Claim near thumbstick FIXED on iPhone 14 (same caveat); 12 px labels STILL HIGH and now 10 px on 480x320 (UfoHud tile label size on tiny screens).
Repeated MED on phones: top-bar buttons overlap 6-10 px (Settings / Daily / Updates / Social); Index tabs 35-37 px tall (need 44) and Index Claim All outside the safe area; Quests "0 / 2" cut off (Quests is feature-off but built); Wheel odds text overlap; Settings "Sound" / "Display" headers cut off; Thrust cards overlap the left arrow by 18-21 px; "TUTORIAL TEST MODE" tag overlaps Next event (Studio only). Known blind spots: emulator top bar, keyboard reported on phones.

## Verification
VERIFIED: selftest PASS 719; full first loop played with real clicks; console clean after sweep (only Analytics throttle during the scan); UfoFreshTest true, HttpEnabled false, Lighting/Sky untouched, scan scripts removed from ReplicatedStorage, device simulator stopped, saved, lock released. UNVERIFIED: iPhone 16 Pro Max, 4K, guardian visuals (never on screen), real-phone thumb reach.
