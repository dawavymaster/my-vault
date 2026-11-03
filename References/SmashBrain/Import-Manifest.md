---
title: SmashBrain Import Manifest
created: 2026-11-03
tags:
  - smashbrain
  - import
  - reference
type: reference
status: reference
---

# SmashBrain Import Manifest

## TL;DR
From `D:\24243\SmashBrain.rar` (84,006 files, ~143 GB): **80,729 files (2.7 GB) imported** into `References/SmashBrain/`; **3,277 files (140.3 GB) left in the rar**. ~98% of what was left out by size is video (`.mp4`). Images are on disk but gitignored.

## Added to the vault
| Type | Files | Size | In git? |
|---|---|---|---|
| `.md` notes | 45,466 | 291 MB | yes |
| `.json` | 9,054 | 697 MB | yes |
| `.txt` | 2,710 | 23 MB | yes |
| `.luau` | 1,520 | 1 MB | yes |
| `.py` | 461 | 5 MB | yes |
| `.canvas` | 2 | — | yes |
| `.jpg` / `.jpeg` | 18,702 | 1.16 GB | no (gitignored, local only) |
| `.png` | 2,741 | 485 MB | no (gitignored) |
| `.webp` / `.gif` / `.svg` | 73 | 39 MB | no (gitignored) |

Import changes: `Graph/Economy.md` → `Graph/SB-Economy.md` (name clashed with GDD Economy; verified present, same 512 B size, so no `.md` was lost); 38 links pinned to LihFolk paths; lint and graphify skip this folder.

## Left out (still only in the rar)
| Type | Files | Size | Where |
|---|---|---|---|
| `.mp4` video | 1,055 | 135 GB | Research Archive campaigns (Dev Encyclopedia 45 GB, Deep Archive 25 GB), `01 Cutscenes/Media` (Creator Showcases 33 GB, Selected Intervals 14 GB) |
| `.pptx` | 1 | 4.0 GB | `motion_matching_in_tlou2_nd_final.pptx` (Studio Practice Expansion) |
| `.mp4.part` (unfinished downloads) | 4 | 1.0 GB | Cutscenes / Research Archive |
| `.pdf` | 9 | 79 MB | GDC/studio talks (Guilty Gear Xrd, Valve, Bungie, Insomniac, TLOU audio, GDC2017 VFX) |
| `.blend` / `.blend1` | 56 | 65 MB | R6 Animation labs, Models, Optimization QA |
| `.zip` | 16 | 57 MB | Kenney packs (`15 Asset Library/Creator Packs`), Kenney Particle Pack, luau-lsp / wally / Blender add-ons |
| `.rst` | 1,137 | 32 MB | `08 Scripting and APIs/.../Engine Architecture Reference`, Blender API ref |
| `.vtt` subtitles | 39 | 14 MB | Research Archive |
| `.mp3` | 182 | 13 MB | `12 Audio and Voice/References/hero-vo`, `spider197-audio` |
| `.cc` / `.hh` | 312 | 10 MB | Blender Python API Reference source |
| `.mov` | 2 | 7 MB | Cutscene/VFX reference clips |
| `.jsonl` | 3 | 4 MB | Download manifests |
| `.html` | 17 | 3 MB | Saved source pages; `11 UI and UX/SMASH UI/handoff/canvas/*.dc.html` |
| `.rbxm` / `.rbxmx` | 4 | 3 MB | BT Plugin 2.2.0, Moon Animator 2 cache, luau-lsp Studio bridge |
| `.log` | 390 | 1 MB | Download/tool logs |
| `.lua` | 8 | 0.3 MB | `07 Game Design and Combat/SMASH Systems/Media/MVP 314` and `MVP 330` source |
| `.csv` | 7 | <1 MB | VFX catalogs, devforum discovery, 100STYLE mocap lists |
| `.glb` | 6 | <1 MB | `10 Optimization and QA/.../BlenderEvidence` |
| `.pyc`, `.adoc`, `.ytdl`, no-ext | 23 | — | Build/cache leftovers |
| `.obsidian/`, `.gitignore` | 6 | — | Source vault config (not needed) |

> [!tip] Worth pulling in
> The 8 `.lua` MVP files, 7 `.csv` catalogs and 6 `SMASH UI` handoff `.html` files are small text that was skipped. Extract with `Rar.exe x` if needed.

## Related
- [[References/SmashBrain/00 START HERE|SmashBrain start]]
- [[System/Master-Index]]
