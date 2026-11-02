> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest + Breaker 2026-10-17 R4 (PT4)

Seat: kid playtester + breaker. Studio "Ufo For Eggs" (placeId 119930753740257), Play (solo), profile reset with `UfoTest "reset"`. No code edited, nothing saved or published, Play stopped, lock released.
Method: server `UfoTest get` for state, client `execute_luau` + mouse/keyboard tools for input, screenshots in `UFO for Eggs\Screenshots\PT4_*.jpg`.
Timing note: seconds are wall clock from the first screenshot and include my tool latency (about 3-10 s per step), so a real kid is probably 20-30 % faster on the button steps and slower on the reading steps. Targets are ASSUMED (no TUNING target was given): they are my kid-pacing guesses.

Everything below is marked VERIFIED (observed in this session, how) or UNVERIFIED.

## 1. Timeline (fresh profile)

| Milestone | Seconds | Target (ASSUMED) | Notes |
|---|---|---|---|
| Spawn on the pad, "Launch your UFO!" + Launch button | 0 | 0 | VERIFIED screenshot 01 |
| Click Launch -> meter shown | 13 | < 15 | meter text "Press anywhere to set your launch power!" |
| Meter tapped, launched | 22 | < 25 | |
| Egg grabbed (0 Thrust, 250 m) | 29 | < 35 | |
| FIRST RUN FAILED: no W held, back at the plot | 38 | - | 9 s after grab. 176 studs from the pad |
| Walk back to the pad (11 s walk, plus my latency) | 90 | < 55 | cost of one failure ~50 s |
| 2nd run escaped with W, egg in "pending" | ~117 | < 100 | tutorial step "Place your egg!" |
| Place Egg clicked (egg planted, 3 s timer) | 141 | < 130 | |
| Pressed E to hatch -> started THRUST TRAINING instead (bug B1) | 155 | - | |
| Hatched first animal (Wobblechick), "NEW in Index" | ~190 | < 150 | after jump-stop + walk |
| Cash $15 (upgrade price) | ~205 | < 200 | $0.8/s income |
| Upgrade bought (sign button, big on screen) | 234 | < 240 | Tut jumps 5 -> 11 |
| "Tutorial Complete!" + free Uncommon egg | 235 | < 240 | |
| Thrust circle window (hub) | 268 | - | |
| Free Reward window opened | 285 | - | claim worked, 1 egg + spin (fired via remote at 320, see C3) |
| Index CLAIM ALL ($50 + Thrust) | 380 | - | VERIFIED coins + IndexMutClaimed |
| Fuse window opened | ~400 | - | could not finish a fuse (see below) |
| 3 animals hatched, 5.6 $/s | ~525 | - | |
| Rebirth window (87 / 1.5M Thrust) | ~680 | - | refused correctly |
| Speed upgrade (hub circle, $250) | ~800 | - | |

VERIFIED fuse/rebirth gaps: a real FUSE SUCCESS was NOT reached (UNVERIFIED): I had 2 Wobblechick + 1 Buttercup Calf after ~9 min, and my last attempt got "Unequip your pets first!" (see B4); I then sold the three chicks by accident in the same test. A real REBIRTH was not reachable (needs 1.5M Thrust).

Overall: the tutorial (7 steps) took about 235 s with latency, so a quick kid ~3 min. The longest waits: walking back after a failed run, the hatch prompt range, and "Earn cash $2 / $15" (about 15 s of idle).

## 2. Confusion points (kid view)

1. After the first run fails (no W) the kid is sent back to the plot, 176 studs from the pad, and the Launch button disappears (it only shows within 12 studs of the pad). The arrow says "Launch your UFO!" but the kid has to figure out to walk back. VERIFIED (screenshot 03, MainButton.Visible=false).
2. "Hold W to fly home - A / D to steer" only shows during tutorial runs. Post-tutorial runs show no hint; a kid who does not press W loses the egg (run 5: Fails 1 -> 2). VERIFIED (Help label gone, fail). Touch/gamepad kid: UNVERIFIED (no way to test the thumbstick here).
3. Meter text says "Tap on the green!" but the meter bar is gold and grey, no green segment visible. VERIFIED screenshot 02 (could be a colour-blind-safe design, but the words do not match).
4. The "Hatch your egg!" step: the HATCH prompt is only visible within 12 studs of the egg model, eggs sit up to 20 studs away from where "Place Egg" is pressed (slot 3 egg was 19.8 studs away). The kid presses E and nothing happens. VERIFIED (distance read via execute_luau).
5. Trainer-sign billboards are huge. Standing at the Thrust or Flight station, the sign covers the whole screen (screenshot 07). On the plot spawn it covers both screen edges (screenshot 03, 05). VERIFIED.
6. Text stack at the top centre: "You make $48.3K Offline A Day!" + trainer sign title + "Gold Rush In: 0:18" timer + hatch toasts overlap each other (screenshots 06, 14). A truncated "Bla" label sits at the very top (screenshot 05, 14). VERIFIED.
7. Tutorial step "Upgrade your Thrust!" arrow points down-left while the Thrust sign is off camera. After the tutorial a nag "Upgrade your Flight Speed!" and later "Upgrade your Pen!" stays for many minutes, even when the kid has $2K+ and does not know to go to the hub (the Speed circle is ~320 studs away from the plot). VERIFIED (screens 08, later HUD text). 
8. Free Reward window: row 1 "Like the Game!" is shown as unticked, but the gift does not need it. Claim button still works. Low risk, wording only. VERIFIED.
9. Fuse window: bottom button reads "3 Pet Left" (grammar, and it is a disabled fuse button, looks like a clickable green button). "Bring 3 same Pets" while the kid has 1 pet and no hint where to get more. VERIFIED screenshot 12.
10. Rebirth window shows "Thrust 87 / 1.5M" with a big grey Rebirth button: a goal 17,000 times away. Fine as info, but it reads as impossible. VERIFIED screenshot 15.
11. Shop tile on the left HUD toasts "Coming soon!" (no Shop window exists). VERIFIED.
12. Playtime ("Gifts") window shows "0m 0s Locked" rewards in a horizontal scroller; X button overlaps the clipped 4th card (screenshot not saved, see B8).
13. Index card for Wobblechick shows "$0/s" while the animal earns $0.8/s. VERIFIED screenshot 13.
14. Gold Rush banner timer ("Gold Rush In: 3:24", "Gold Rush!", "Meteor Shower In: 12:08") is the most prominent thing on screen for a first-time kid and changes the whole world to yellow (screens 02-18). Only a note.
15. Sound: no audio at all in Studio (see B6).

## 3. Bugs, ranked

| # | Severity | Steps | Expected | Actual | Console | Screenshot |
|---|---|---|---|---|---|---|
| B1 | HIGH | Tutorial step "Hatch your egg!": stand on the plot (-225,3,54) and press E | E hatches the egg (hatch prompt) or at least does nothing | the Thrust-station TRAIN prompt (12 stud range) wins: the kid starts training (Thrust 0 -> 26 in 10 s), treadmill glide, the "Stop Training" button appears; the tutorial step is still "Hatch your egg!" | none | PT4_05 |
| B2 | HIGH | Look at the plot after spawn/fail, or stand at a training station | HUD signs readable, not covering the world | BillboardGui signs (size 8x5 studs) fill 100 % of the screen at 6-8 studs, hide the pen, the tutorial arrow and the Launch button (screen edge) | none | PT4_03, PT4_07 |
| B3 | HIGH (design/UX) | Launch with no W held, or press W late | a hint on every run, or a longer fail window | "Hold W" hint exists only in tutorial; post-tutorial a kid not holding W loses the egg (Fails 1 -> 2 in 2 runs) and is warped 176 studs back from the pad | none | PT4_16 (guardian) |
| B4 | MED | Open Fuse with 3 same pets that are Active (equipped), press Fuse (I fired Act Fuse with 3 chick ids) | fuse works, or the UI says what to click | server toast "Unequip your pets first!" (the UI sends no unequip flag in my remote test; the real UI button path was UNVERIFIED because the slot buttons all share one name and the tool clicks the first match). Kids probably never see the "unequip" boolean | none | - |
| B5 | MED | Walk to the hatch spot after placing eggs | egg within prompt range | HATCH prompt range 12, egg model up to 19.8 studs from the place-egg stand point | none | - |
| B6 | MED | Play in Studio, open console | sounds play | 23 unique sound asset ids fail "User is not authorized to access Asset" / "experience doesn't have access permission" (46 client lines, 83 server lines): all SFX/music silent. Needs asset permissions or group-owned uploads. | `Failed to load sound rbxassetid://96595477884583: User is not authorized to access Asset.` and `The experience doesn't have access permission to use asset id 129416806869914. Click to share access` | - |
| B7 | MED | Tap the left "Shop" tile | a shop | toast "Coming soon!", no window; shop is where Robux sales live | none | - |
| B8 | LOW | Open the Playtime/Gifts window | all cards visible or a scroll cue | 4th card clipped under the X, "0m 0s" labels on locked cards | none | PT4 (not saved) |
| B9 | LOW | Index window, Wobblechick card | $0.8/s | "$0/s" | none | PT4_13 |
| B10 | LOW | Fuse window with 0 pets picked | "Fuse (pick 3)" | button text "3 Pet Left" | none | PT4_12 |
| B11 | LOW | Rapid saves (Index claim, free reward, sells) | no queue warning | `DataStore request was added to queue` (Studio, 1 time on the server in this session; saves after claims) | `DataStore request was added to queue. If request queue fills, further requests will be dropped. Try sending fewer requests.Key = u3744109040` | - |
| B12 | LOW | Rebirth/Thrust numbers on tutorial | - | tutorial step "Upgrade your Flight Speed!" shows over a run (Escaping) | none | - |

No Lua errors or script warnings in the client or server console in the whole session apart from B6 and B11 (VERIFIED by reading LogService history for Error and Warning types and filtering the asset lines: 0 other).

## 4. Breaker results (all VERIFIED via client `ReplicatedStorage.UfoRemotes.Act:FireServer`, then server profile check)

| Test | Result |
|---|---|
| Upgrade with nil / 5 / {} / NaN / 5000-char string | silent drop, no state change |
| Upgrade PenCapacity / ThrustTraining with not enough cash | toasts "You need 500 Cash!" / "You need 2K Cash!" (cash unchanged) |
| PlaceEgg 5 / {} / NaN / 300 chars / unknown id | silent drop; unknown id with no egg = "You have no egg to place." |
| TrainStart "Nope" / {} / NaN / nil, TrainStop {} / 1e308 | dropped, state intact |
| Tut NaN / 1e308 / -5 / "x", Opened 9999 chars / {}, Setting NaN / 1e308 / {} / 1000-char key | dropped, Settings still `{Sfx=1, Music=1}` and Tut unchanged |
| ClaimIndex twice (all and per species), with {} / NaN / unknown / 1000 chars | "Already claimed!" x2, no double pay (coins only +$50 once, IndexMutClaimed = Normal/Wobblechick) |
| Fuse with a string / {} / 3 duplicate ids / mixed species / 2 ids / 4 ids / NaN ids / 500-char id | refusals ("Pick 3 different pets!", "All 3 pets must be the same animal!", "Pick 3 pets to fuse!"), no pet lost |
| Fuse x3 in one frame with equipped pets | one toast "Unequip your pets first!", extras dropped by cooldown |
| SellAnimals with the same id 3 times | sold once ("Sold 1 animal for $72!"); list of 500 junk ids dropped |
| Equip / EquipBest / BuyActive with junk, Rebirth x2 while not ready, Spin x2 without spin | no change, no crash |
| FreeRewardClaim x30 in one frame (after claim) | 1 grant only (egg count +1, Spins once), later "You already got your free gift!" |
| Resync x40 | rate limited (cooldown 2 s), no error |
| Board "Candy" (locked zone) | Fx Run "Boarding" with `choiceRefused = NotAllowed`, flies at max range; Board with NaN / 1e308 / {} / second Board while flying -> "You're already flying!" |
| StopTiming with {} / 100-char / NaN | ignored, run continued |
| EscapeState unreliable remote with 3-byte / empty / 100 KB / NaN buffers / string / table | no error, no state change |
| TradeRequest / Gift / Admin / Robux / TradeOffer with NaN, own id, 1e308 | no state change, no toast (plug-ins off or silent) |
| Unknown Act kind "ZzHaxKind" | NOT kicked in Studio (UNVERIFIED for live: contract says ban) |
| Roll / StoreBuy / Redeem / ClaimDaily x2 / ClaimGift / CollectOffline x2 / UfoTier Buy+Equip+Skin junk | toasts ("You need $1K!", "Get the UFO before this one first!", "Get this skin first!", "Already claimed!"), no double pay |
| Reset (Humanoid.Health=0) mid-timing | RunState Launching -> Idle, respawn at pad, Launch button back |
| Reset mid-training | state Training -> Idle, Thrust stable, no leftover AlignPosition / AlignOrientation, main button back |
| Reset with Fuse window open | window closed on respawn |
| Jump while starting training (E + Space same frame) | no training, no crash; jump after starting training = stops training (TrainStop("Jump")) |
| Walk out of a hub circle with a window open / flicker in-out x18 at 0.05-0.4 s | windows close, none stuck, no Dim left (VERIFIED by window list + blur) |
| Open 5 windows in one frame / open-close x10 / two tiles | only the last window stays, no stuck Dim/blur |
| Spam MainButton + meter clicks | one launch only (Launches 6 -> 7), no double egg |
| Rejoin (Stop / Start Play) | profile persisted: Coins, Thrust, Tut 11, Upgrades, FreeRewardClaimed, IndexMutClaimed, Stats, 3 animals all identical (Coins +$58 from income) |

## 5. Other observations

- Escape time from grab to egg delivered about 12-35 s depending on W timing. Fail window after grab about 9-20 s.
- Income 0.8 $/s with 1 chick, 5.6 $/s with 3 animals (Normal + Uncommon + Small), 3.9 $/s after I sold the Calf.
- Gold Rush (x2 cash) fires about 4 minutes after spawn and tints the whole map yellow. The offer icon alternates ProPack (R$ 90) / X2 CASH (R$ 9).
- The HATCH step took the longest real time in the tutorial (about 50 s) because of B1/B5.

## 6. Not verified

- Fuse success and the unequip button path in the real UI (no 3 same species in time; I accidentally sold the chicks).
- Rebirth success (needs 1.5M Thrust; refusal verified).
- Mobile/touch/gamepad (no device emulation used).
- Live ban for unknown Act kind (Studio does not kick).
- Free Reward button click: my first coordinate click did nothing and my later Index click did nothing as well; I traced it to the screenshot-to-input coordinate offset of my tools, not to the game (the same buttons worked when clicked by instance path). Not logged as a bug.
- Two real players at once (single-client session): other-player ids only tested as junk numbers.
