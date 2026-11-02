---
title: "Measured shot lengths across reference cutscenes"
tags: [research, cinematography, editing, measurement, asl, claude-campaign, track-j]
date: 2026-10-25
---

# Measured shot lengths across reference cutscenes

**Purpose:** replace guesses about "how fast should we cut" with measured average shot lengths (ASL) from real Roblox showcases, official fighting-game supers and official trailers already stored in the vault.

## Method (what was actually done)

An ffmpeg scene-change detector (`select='gt(scene,0.3)'`, 320 px proxy) was run on each file. A contact sheet was saved with one frame per detected segment, and every sheet was inspected visually. For the three official supers, frames were also sampled every 0.3 s across the super window and read in order. The detector counts **colour-inverted impact frames and white flashes as "cuts"**, so raw counts overstate real camera cuts for anime-style pieces. That's noted per row. This is sampled-frame evidence, not continuous viewing with audio.

## Results

| Reference (vault path under SmashBrain/) | Window | Segments | ASL | Inspected reading |
|---|---|---|---|---|
| Roblox: Sukuna Cutscene Showcase (`01 Cutscenes/References/cutscene-vfx/videos/Sukuna Cutscene Showcase…mp4`) | 0–11.3 s | 37 | 0.28 s raw | Opens on a 1.1 s wide gameplay-like shot, then 2.3 to 5.0 s of alternating inverted impact frames (0.05 to 0.3 s each), a 0.3 s whiteout and red-domain closes, and ends on two wide shots (1.9 s + 1.5 s). Real camera cuts are about 12. |
| Roblox: Asta Evo ultimate (`01 Cutscenes/References/cutscene-vfx/videos/Asta Evo…mp4`) | 0–14.3 s | 15 | 0.95 s | Silhouette-in-light open, red close-ups with flashes, a beam, a whiteout finish. Frame overlays (logo, Discord) cover half the image. |
| Roblox: Saber Excalibur Morgan showcase (`90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/RUrB7zh3Q7Q/reference.mp4`) | 0–35.4 s | 62 | 0.56 s | Long stretches where pink/purple VFX fills the frame and the body is barely legible. A useful negative example (note 28). |
| Roblox: Rell Seas vs Blox Fruits gravity (`01 Cutscenes/References/cutscene-vfx/videos/Rell Seas…mp4`) | 0–16.6 s | 19 | 0.87 s | Split screen. Blox Fruits keeps the HUD and gameplay camera, while Rell Seas uses authored cuts (feet ECU, rock lift, sky meteor). |
| Roblox: "Blackout" narrative cutscene (`…/Media/HGh44-tod-k/reference.mp4`) | 0–91.7 s | 13 | 7.06 s | Slow environmental storytelling with subtitles. Shows the opposite pacing pole. |
| Official: Injustice 2 Flash super (`04 Characters and Pop Culture/Directed Production/Character Direction/Media/XUjNuGvtyz8.mp4`) | 51.1–61.9 s | ~9 shots | ~1.2 s | See note 23. |
| Official: Injustice 2 Doctor Fate super (`90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/Media/Ix6TGSFEkSo.mp4`) | 59.1–69.6 s | ~12 shots | ~0.9 s | See note 24. |
| Official: Tekken 8 Steve Rage Art (`…/Media/Zc-yMi05vBA/reference.mp4`) | 97.0–109.1 s | 12 (threshold 0.2) | 1.08 s | See note 25. |
| Official trailer: Marvel Rivals announcement (`…/Character Direction/Media/DA4iVv4MARE.mp4`) | hook 9.5–22.7 s / gameplay 22.7–77.3 s / roll call 77.3–101.3 s | 28 / 9 / 29 | **0.47 s / 6.06 s / 0.83 s** | Fast stylised hook, then long readable gameplay takes, then fast named character cards. |
| Official trailer: Tekken 8 Steve reveal | whole 134 s | 34 | 3.94 s | Includes about 20 s of ratings and logos. |
| Official trailer: Injustice 2 gameplay reveal (`bmStDMvtAWg.mp4`) | whole 90 s | 40 | 2.24 s | Not inspected shot by shot. |
| Film (secondary): *M:I Fallout* bathroom fight | 42 s | 31 cuts | 1.35 s | StudioBinder count. |

## What this means for Smash Universe
1. **Official 3D supers sit at about 0.9 to 1.2 s per shot**, and each runs about 10 to 11 s. That's the AAA benchmark for a fast super. SMASH cutscenes are around 40 s, about four times longer, so they need **varied pacing**: some 0.5 to 1.2 s exchange sections plus 2 to 5 s establishing, acting and aftermath shots.
2. **Gameplay proof is slow even in hyper-fast trailers.** Rivals holds gameplay shots for about 6 s on average. Readability needs time.
3. **Roblox showcase pieces cut faster than AAA** (0.28 to 0.56 s raw) and lean on impact frames and full-screen VFX. That matches the owner's complaint that things are "too fast and hard to grasp". It's not a target to copy.
4. **The detector can serve as a QA tool.** Run it on SMASH cutscene captures, and flag any 3-second window with more than 6 real cuts, or any shot under 0.25 s that isn't an intentional impact frame.

## Failure checklist
- [ ] Copying Roblox-showcase ASL (under 0.6 s) for a whole 40-second cutscene.
- [ ] Treating impact-frame flicker as camera cuts when comparing.
- [ ] A uniform cut rhythm, with no slow sections.
- [ ] Gameplay-proof shots under 2 s in a trailer.

## Sources
The vault media files listed in the table (official publisher uploads and Roblox creator uploads already downloaded by earlier campaigns), measured locally. StudioBinder fight-scene article for the *Fallout* count: https://www.studiobinder.com/blog/how-to-shoot-dynamic-fight-scenes-that-keeps-audience-attention/

## Evidence limits
Scene detection misses soft cuts and dissolves and counts flashes as cuts. Super windows were read from sampled frames (0.3 s step), so shot boundaries are ±0.3 s. No audio was reviewed.

## Next exercise
Run the same detector on two current SMASH ultimate captures and add their rows to this table.

Related: [Shot pacing for faceless performers](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md) · [Roblox showcase ultimates measured](28%20Roblox%20showcase%20ultimates%20measured.md) · [Anatomy of a fighting-game super camera](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [INDEX](INDEX.md)
