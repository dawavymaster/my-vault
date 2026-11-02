> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: polish
status: done
updated: 2026-10-17
game: "Throw an Egg (tsunami) - place 90796158856427"
tags: [reference, ufo-for-eggs, throw-an-egg, chase, juice]
---
# Throw an Egg - chase moments (grab -> chaser -> run home -> safe -> events)

Builds on (not repeated here): Throw an Egg Research (return feel, caught), [[references/Throw-an-Egg-UI]] (tsunami tag, feed lines), [[references/Throw-an-Egg-Visual-Bible]] (event recolours), [[audits/TAE Copy Audit 2026-10-17 - Pets and Run]] (reveal + tag DONE, caught -> pen DONE).

## Sources (NEW this round - not cited in any earlier note)
| key | video | creator | upload | used for |
|---|---|---|---|---|
| **GX** | `hMXpxchhgMI` "THROW AN EGG ROBLOX" 29:06, 720p | GXZ ARMY | 2026-10-17 | 4 full throw cycles at 4 fps (Epic 7.14x, Mythic 37x, Mythic 17x, Divine caught), Gold event start, Throw Strength window, arch timer |
| **TW** | `buqCsSvWfgQ` "Roblox Throw An Egg Part 2" 44:44, 360p | TheWhiteMusketeer (Part 3 + 1 were already cited; Part 2 is new) | 2026-10-16 | Gold-event runs, wide run camera, near-miss remark, English auto-captions |
Method: yt-dlp (scratchpad only), ffmpeg 1 fps sheets for the whole GX video, 4 fps strips around every landing / reveal / safe / caught, full-res zooms, audio RMS per 0.1 s. Times below = video time (GX 17:26.75 = 1046.75 s). Frames: `Reference Images\UFO for Eggs\video\TAECHASE_01..29_*.jpg`.
Sound: **GX has the game sound off or very low** (RMS drops to -85..-95 dB between voice lines) and TW is music + talk. So **every sound below is UNVERIFIED/ASSUMED**; the only hint is a regular RMS pulse every ~0.25-0.5 s during the GX count-up (17:21-17:25) = probably a tick per step (UNVERIFIED).

## 1. Egg grabbed -> chaser appears (VERIFIED GX, 2 cycles at 4 fps, 2 more at 1 fps)
TAE's "grab" = the landing. It has two halves: the **size count-up (the reward)** and then a **3 s scripted chaser shot**.

**Cycle A - Mythic Egg 37x (GX 17:10-17:42, Speed 126, landed Mushroom 1,450 m)**
| t (s) | beat | camera / UI |
|---|---|---|
| 1030.5 | "PERFECT!" pop above head (pink->purple gradient, white outline) + "$5.9k/s" | over-shoulder, sand zone (TAECHASE_01) |
| 1032-1037.75 | flight ~5 s, distance counter bottom-centre 743 -> 1,347 m, "Luck x9.x" under zone bar | chase cam behind/above egg, lane walls frame it (02) |
| 1038.0 | impact: tall white light column on the egg, counter freezes "1,450m" | camera stops ~25 studs back, slightly above (03) |
| 1039.0-1039.25 | **rarity-colour shockwave** (pink for Mythic) bursts over the whole screen | same shot (04) |
| 1039.5 | dust clears; **"Mythic Egg" (rarity colour) + "1x" big, scale-popped** | (05) |
| 1040.25 | first tick: **gold ring flashes round the egg + 6-8 yellow cubes fly out**, "1.01x" | (06) |
| 1040.5-1045.0 | **count-up accelerates**: 1.10, 1.20, 1.42, 1.69, 2.13, 2.69 (1.5 s) ... 3.54, 4.66, 5.73, 8.18, 11, 14, 18, 23, 29, 31, 33, 35, **37x** - every 0.25 s; egg grows with the number | camera does NOT pull back: the 37x egg fills the whole screen red (07-09) |
| 1046.75 | **hard cut: chaser shot** - camera just past the egg looking AWAY from home down the lane; lane-wide blue tiled wave far ahead with tag "[scared emoji] Extra Fast" over it; carried egg + "Mythic Egg 37x" in the foreground | wave visibly advances toward camera (10-11) |
| 1049.75 -> 1050.0 | **one-frame snap** to behind-the-player, facing HOME; player already running; egg overhead with name + mult + light beam trail | (12) |

**Cycle B - Epic Egg 7.14x (GX 16:10-16:21, Speed 117, Underwater 1,272 m)**: hits water 972.0 -> white/pink burst 972.25 -> pink smoke + "Epic Egg 1x" 972.5 -> "1X" pop 973.0 -> gold ring "1.00x" 973.5 -> 1.29 / 1.56 / 2.62 / 3.28 / 5.47 / 6.72 / 7.13 / **7.14x at 975.5 (2.0 s)** -> ring pulse + hold to 976.75 (1.25 s) -> **chaser cut 977.0-980.0 (3.0 s)**, wave starts far and grows -> snap behind player 980.25 (TAECHASE_17-20).
**Cycle D - Mythic 17x (GX 18:00-18:31)**: PERFECT 1080 -> land 1089 -> count 1.07 / 2.73 / 9.68 / 17x over ~4 s -> chaser cut 1095-1097 -> run 1099.

Rules seen in all 4: count-up length grows with the multiplier (7x = 2.0 s, 17x ~4 s, 37x 4.75 s) and is **ease-IN** (slow at 1x, fast at the end); the chaser cut is **always ~3 s**, a fixed scripted shot (player does not move); the wave is NOT next to the player at the cut - it starts at the far end of the lane (beyond the egg) and rolls toward them; no "RUN!" banner, no sound text, only the tag.

## 2. The run home (VERIFIED GX + TW)
- **Camera:** default Roblox follow cam behind the player looking home; the chaser is never on screen during the run (it is behind). TW plays zoomed far out (avatar tiny, 29). No FOV change seen, no shake.
- **Speed feel** comes from: lane walls + props streaming past, biome floor colours changing every ~1-2 s (Mushroom -> Underwater cyan -> Snowy white -> Desert sand -> Forest -> Plains), the egg's light beam + the player's **trail** (white streak, TW 3:18-3:22), and your headshot sliding back along the zone bar.
- **Durations:** Mushroom 1,450 m -> sand 11.75 s (A, 1050.0 -> 1061.75); Underwater 1,272 m -> ~10.5 s (B); 17x run ~11 s (D). So a deep run is **10-12 s** at Speed 117-126.
- **UI during the run:** zone bar + headshot, the egg billboard "<Rarity> Egg / 37x" over your head, normal HUD. **No warnings, no distance-to-safe, no threat meter, no rear view.** (VERIFIED: none in any of the 4 runs.)
- **Near-miss:** never shown on screen. TW: "and I just barely made it" (~3:35, auto-captions) - the player only feels it afterwards. The tension is created entirely by the 3 s chaser shot + the speed tag.
- **Caught (Cycle C, Divine Egg 1.58x, GX 26:19-26:23, "Extra Fast", Mushroom):** chaser shot 1579.0-1582.0 already shows the wave close -> control back 1582.25 -> blue tiles roll over the player 1582.5 -> **1583.0 at the pen, small red feed line "You are too slow!"** under the offline banner, egg gone (21-24). 0.75 s from control to caught; no slow-mo, no death animation.

## 3. Reaching safety + the reward moment (VERIFIED GX 1061.2-1063.5)
- 1061.4: player crosses from grass onto the sand ("Safe Zone" floor text) (14).
- 1061.75: **the egg billboard + light beam switch off at once**, the egg appears in the hotbar (slot icon) and in hand, rainbow "Throw" button shows (you are in the throw zone again). No banner, no confetti (15).
- 1062-1063.5: walk ~2 s to the pen, click to place: egg billboard "Egg / 15m 5s" timer on the plot (16, 24).
- **The big reward moment in TAE is the landing count-up (section 1), not the arrival.** Arrival is quiet; the second reward is the hatch later (already copied, Pets and Run audit).

## 4. Events + things at spawn that pull you back (VERIFIED GX)
- **Arch countdown** over the lane mouth: orange board "Gold Event In: 9:24" (27) - visible from the sand every throw.
- **Gold event start (GX 27:19.5):** map recolours **far -> near in ~0.5-1 s** (the far lane turns yellow while the foreground is still green, 25), then a **green feed line top-centre "Gold event! Gold mutation chance is massively increased fo[r ...]"** + a **gold coin icon bottom-right "Gold 9:59"** = 10 minute event (26). Eggs landing during it show a "GOLD" prefix above the name; TW: "I just wasted a gold event" (8:35) = players plan around it.
- **NEW (UPD 2): "Throw Strength" window** (pencil button next to Power): "Your Power 145.9k / Throwing with: Full Power", type box "50%, 1.5m, 20k..." + SET, "A perfect throw lands in Candyland", **"Or pick the area you want to land in"** chips with the power needed (Snowy 19.2k, Underwater 47.9k, Mushroom 115.2k, Candyland Full), red FULL POWER (28). = players can choose a shorter, safer run.
- Seen at the hub every session: offline banner "You make $51M Offline A Day!", King Shark NPC "Leaves in 1d 4h / Wants: Cat", Playtime gift timer, wheel "23h 6m", "UPD 2" pill, NEW UPDATE board (Visual Bible). Each one is a timer = a reason to come back.

---
## BUILD NOTES for our version (twist: the guardian bursts out of the ground behind the egg during extraction, then chases the piloted UFO)
Current code (read 2026-10-17): `C.RUN.EXTRACT = 3.0`, `C.EMERGE {AT 1.3, RISE 1.2, TAG_SECS 2.5}`, egg count-up 0.9 s ease-out at 1.6-2.5 s (`UfoRun.luau` onExtracting ~l.692-783), Reveal glance 1.2 s with steering live (`UfoEscape.luau` l.72, 216-234), SAFE/CLOSE/DANGER pill + red edge pulse + WATCH OUT. All numbers below = TUNING proposals (ASSUMED until the owner plays); change [[TUNING]] first.

**Beat sheet to build (extraction 3.0 s -> ~6.5 s total before steering):**
| t | ours | copied from |
|---|---|---|
| 0.0 | beam hits ground, crack ring, lid pops (keep) | landing impact |
| 0.4 | rarity-colour shockwave ring along the ground + white light column on the egg (0.3 s) | A 1038-1039.25 |
| 0.7 | "<Rarity> Egg" + **"x1.00" scale-pop 1.4 -> 1.0 in 0.15 s**; gold ring flash + 6-8 yellow cube particles | A 1039.5-1040.25 |
| 0.7 -> 0.7+D | egg rises into the beam **while** the count-up runs: **D = clamp(1.2 + 1.0*ln(mult), 1.5, 4.5) s**, value = 1 + (mult-1)*e^2.2 (ease-IN), label updates every 0.1 s, tick SFX every step with pitch 1.0 -> 1.5, egg scales with it | A/B/D durations 2.0-4.75 s |
| end of count | final "thunk" + ring pulse, **hold 0.8 s** | B hold 1.25 s |
| +0.0 | **guardian shot (3.0 s, fixed):** camera cuts to just past the UFO looking AWAY from home at the crack behind the egg; 0.3 s ground shake (0.25 studs) + cracks, 0.5 s guardian bursts up with dirt/voxel debris + roar, wings unfold, tag "[face] HONKZILLA / Extra Fast" pops (0.15 s), guardian already moves toward camera for the last 1.5 s | the 3 s wave cut (A 1046.75-1049.75, B 977-980) |
| +3.0 | **one-frame snap** to the flight chase cam behind the UFO facing home; steering live; Grace starts here (not earlier) | A 1050.0 snap |

### Top 8 build notes (ranked by how much a player feels it)
1. **Make the count-up the reward moment:** ease-IN, length by multiplier (1.5-4.5 s), 0.25 s steps visible, scale-pop "x1.00" + gold ring + cubes on the first tick, pulse + hold 0.8 s on the final number. Ours is 0.9 s ease-out = over before kids read it. (`UfoRun.luau` ~l.771-783, new `C.RUN.COUNT_*` keys)
2. **Pull the extraction camera back with egg size** (TAE's 37x egg fills the screen - don't copy that bug): distance = 46 + 6*ln(mult) studs. (`UfoRun.luau` camTo ~l.788)
3. **Turn the Reveal into a fixed 3.0 s scripted shot** looking from the UFO back at the guardian's crack (away from home), inputs ignored, no catching (server phase "Emerge" covers it), then a hard cut - not a 1.2 s glance while steering. Move `EMERGE.AT` so the burst happens at the START of this shot, after the count-up. (`UfoEscape.luau` REVEAL_GLANCE, `UfoRunServer` Emerge timing, `C.EMERGE`)
4. **The guardian must visibly advance during the shot** (TAE's wave grows from far to near): rise 0.5 s, then fly 40-60 studs toward the camera in the last 1.5 s; start gap after the shot = today's StartGap.
5. **Run HUD = TAE quiet:** zone bar + headshot + egg tag only; drop the SAFE/CLOSE/DANGER pill + red edge pulse + "Safe in N m" during normal chases (UI audit row 23 agrees). Keep the lunge "!" telegraph only (that is our animal's tell, like the speed tag).
6. **Speed feel without HUD:** UFO trail always on during escape, egg light beam under the UFO, props/biome borders every 150-250 studs so colours change every 1-2 s, target run length **10-12 s** for a deep zone at the matching Flight Speed (TAE 10.5-11.75 s). Check with the guardian sim.
7. **Safety = quiet + instant:** at the Safe Gate switch the egg tag + beam off in the same frame and put the egg in the hotbar/hand; keep our short "EGG SECURED!" (owner-approved COMBINE piece) but no long confetti hold. **Caught = instant:** 0.5 s max from catch to pen + small red "You are too slow!" (already DONE - keep it that fast, no slow-mo).
8. **Events + spawn pull (later phase, IDEAS_BACKLOG):** arch board over the launch mouth with "Gold Event In: mm:ss"; at 0 recolour far -> near in 0.8 s, green feed line "Gold event! Gold mutation chance is massively increased for 10 minutes!", coin icon bottom-right "Gold 9:59"; and a **"Launch Strength" picker** (pick the zone you land in, needed Thrust per zone, FULL POWER) so low-Speed kids can choose a shorter escape - TAE added it in UPD 2.

### Sounds (ASSUMED - none verified, game audio absent in GX)
Impact boom 0.0; whoosh on the shockwave 0.4; tick per count step, pitch +3 % each; "thunk" + sparkle on the final number; low rumble 0.3 s before the burst, crack + roar on the burst; music bed ducks -6 dB during the 3 s shot; chase loop starts on the snap; soft "pop" on Safe Gate; "fail" sting on caught. Use `Sound Kit.md` ids only.

### Still unknown (needs footage with game sound on, or an owner playtest of TAE)
Real SFX; whether the 3 s chaser shot blocks input (looks like it - player stands still in all 4); wave start distance per speed word; whether caught removes the zone-bar headshot first.
