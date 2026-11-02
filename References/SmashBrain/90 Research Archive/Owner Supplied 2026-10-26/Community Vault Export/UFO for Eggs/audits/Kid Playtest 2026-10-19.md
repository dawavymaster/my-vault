> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: KID PLAYTEST (R13 rows 2-4)
updated: 2026-10-19
tags: [ufo-for-eggs, audit, playtest, first-10-minutes]
---
# Kid Playtest 2026-10-19 - PARTIAL (run 1 only)

Tags: VERIFIED = seen in a shot, console or readback today. UNVERIFIED = seen once, cause unknown. ASSUMED = from code. The "confusion" notes are my readings of the screen and the numbers, not a child's feelings. Nothing here is a real child's view.

## Setup (VERIFIED)
- Fresh throwaway scope: commit 4d357c6 (`UfoFreshTest` workspace attribute, Studio only) moves every store to `_StudioFresh<time>_`. Set in Edit, Play, cleared in Edit before the save (readback nil). Owner Studio keys never loaded.
- Proof of fresh profile: Money $0, Thrust 0, Speed 0, Rebirths 0 at join. (The owner profile in the audit is $4.3M.)
- Caveat: the Studio account owns the VIP pass in real Marketplace, so VipTag and VipTrail are true. This is not a true new-player view.
- Install: `Install.luau` 58 items via 127.0.0.1:8766. Other seats' uncommitted WIP went into Studio with it.

## Timeline (PDT, real clock)
| Time | Moment | Result | Shot |
|---|---|---|---|
| 06:59:15 | Join | Plot 1, Money $0 | V65_01_join |
| 06:59:45-07:00:03 | Walk plot 1 to launch plaza | ~20 s of WASD, no prompt on the way | - |
| 07:00:10 | At pad 1 (-60,8) | Banner "Tap LAUNCH UFO to board your UFO" clipped at the bottom edge | V65_02_pad1 |
| 07:00:37 | Tap LAUNCH (MainButton) | Boarded; character lifts onto the UFO; Gold Rush 5:18 banner | V65_03_boarded |
| 07:00:57 | Tap LAUNCH again | "Fly to the gate: 190 m", "Hold W to RUN!" | V65_04_launch |
| 07:01:02-07:01:12 | Hold W | 190 m -> 53 m | - |
| 07:01:17 | Hold W | 41 m (ahead of the gate) | - |
| 07:01:22 | Hold W | 114 m (distance UP while W held) | - |
| 07:01:24 | Mid escape | Green guardian at left, "WATCH OUT!" | V65_05_escape_mid |
| 07:01:33 | Hold W | 243 m (distance still UP) | - |
| 07:01:50 | Run ends | Character back on the orange star pad at the launch plaza; no caught or escape text seen | V65_06_run_end |
| 07:02:01 | Tap CLAIM (Lv 2 reward) | No visible change; the run egg was never claimed | - |
| 07:02:08 | Readback | Money $0, Objective still "Launch your UFO!" | - |
| 07:02:22 | Stop Play, clear attribute, save, release lock | Saved | - |

Not reached: run 2 (no upgrades, caught), escape after Speed L1, landing frames at 0 / 0.25 / 1.6 / 3.0 s, hatch frames every 0.3 s, carry, place, hatch, collect, pen expansion, run 3.

## Issues, ranked
1. **Distance rose while W was held** (41 -> 114 -> 243 m). The gate may sit behind the UFO, or the chase pushes it back. UNVERIFIED cause. A new player would think the controls are broken.
2. **Run ends with no outcome.** No caught or escaped text, no egg, $0. UNVERIFIED which one happened.
3. **Tutorial stuck.** After the first run the objective is still "Launch your UFO!". UNVERIFIED whether the run has to succeed to advance.
4. **Banner clipped** at the bottom edge at 1920x1040 (V65_02, V65_03).
5. **No pointer to the pad.** Nothing says where the launch pad is, about 60 studs from the spawn plot. A red arrow appears only once you are close (V65_02).
6. **Console: sound assets not authorized.** About 50 rbxassetid lines ("User is not authorized to access Asset" / "experience doesn't have access permission"). Kids will hear missing cues. VERIFIED in console. Owner action: grant the asset permission or replace the ids.
7. **Label overlap.** "Common Egg 1x" sits on the guardian's glow (V65_05). Minor.

## Owner calls
- Issue 1 and 2 need a code look before a second run: `UfoRunServer.luau` / `UfoGuardianServer.luau` (flight, gate, caught). Not changed here.
- Issue 6: owner to grant audio permission in Creator Hub for the listed ids.

## Session 2 (HEAD 384ce82, installed from a git archive on port 8767, fresh scope)
- Install: HEAD export, 58 items. Attribute set in Edit, cleared before the save (readback nil). Lock released.
- VERIFIED run 1 ends with a visible outcome: the character reached the gate (distance 190 -> 53 m by W), the run ended with the egg in hand ("Eggs" badge 1), and the tutorial advanced to "Place your egg!" (V65_11_r2_w3s). The exact caught/escape text was not captured.
- VERIFIED tutorial advances: Launch -> Place Egg -> hatch -> "Tap LAUNCH UFO again" -> "Upgrade your Thrust!" (V65_16, V65_17, Money $141).
- Place mode: ghost is red outside the pen with "Place your egg inside your own pen!", and goes green inside the pen (V65_16). The HUD button stayed "Place Here" for ~10 s after the placement (UNVERIFIED cause, minor).
- Hatch: the egg was already a Wobblechick when the first capture landed about 1.6 s later. Shake, crack and pop frames were NOT captured. The capture interval was ~1.6 s, not 0.3 s.
- Not done: the 90 deg and 180 deg steering test (the W direction changed with camera turns, but no controlled test ran). Carry, the full 3-run timeline, landing frames, and Speed L1 escape.
- Console: ~50 unauthorized sound asset ids (session 1, unchanged).
