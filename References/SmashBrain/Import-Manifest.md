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
From `D:\24243\SmashBrain.rar` (84,006 files, ~143 GB): **83,596 files (~142 GB) imported** into `References/SmashBrain/`. The only files not imported are **410 junk files (~1 GB)** that were skipped on purpose. Text is in git; images, video, audio and other binaries are on disk only (gitignored).

## Import history
| Date | Batch | What |
|---|---|---|
| 2026-11-02 | Initial | `.md`, `.json`, `.txt`, `.luau`, `.py`, `.canvas` + images |
| 2026-11-03 | 1 | `.lua`, `.csv`, `.html`, `.jsonl`, `.vtt` |
| 2026-11-03 | 2 | `.rst`, `.cc`, `.hh`, `.adoc` + Blender `AUTHORS`/`COPYING` licenses |
| 2026-11-03 | 3–4 | `.pdf`, `.zip`, `.rbxm`, `.rbxmx`, `.glb`, `.mp3`, `.blend`, `.blend1`, `.mov`, `.pptx` |
| 2026-11-03 | 5 | `.mp4` (1,055 videos, 135 GB) |

## In git (text)
| Type | Files |
|---|---|
| `.md` | 45,466 |
| `.json` | 9,054 |
| `.txt` | 2,710 |
| `.luau` | 1,520 |
| `.rst` | 1,137 |
| `.py` | 461 |
| `.cc` / `.hh` | 312 |
| `.vtt` | 39 |
| `.html` | 17 |
| `.lua` | 8 |
| `AUTHORS` / `COPYING` | 8 |
| `.csv` | 7 |
| `.adoc` | 5 |
| `.jsonl` | 3 |
| `.canvas` | 2 |

## On disk only (gitignored)
| Type | Files | Size |
|---|---|---|
| `.mp4` | 1,055 | 135 GB |
| `.pptx` | 1 | 4.0 GB (`motion_matching_in_tlou2_nd_final.pptx`) |
| `.jpg` / `.jpeg` | 18,702 | 1.16 GB |
| `.png` | 2,741 | 485 MB |
| `.pdf` | 9 | 79 MB |
| `.blend` / `.blend1` | 56 | 65 MB |
| `.zip` | 16 | 57 MB |
| `.webp` / `.gif` / `.svg` | 73 | 39 MB |
| `.mp3` | 182 | 13 MB |
| `.mov` | 2 | 7 MB |
| `.rbxm` / `.rbxmx` | 4 | 3 MB |
| `.glb` | 6 | <1 MB |

Gitignore patterns live in the `# SmashBrain import` block of `.gitignore`.

## Skipped on purpose (still only in the rar)
| Type | Files | Why |
|---|---|---|
| `.mp4.part` | 4 (995 MB) | Unfinished downloads |
| `.log` | 390 | Download/tool logs |
| `.pyc` | 8 | Python bytecode cache |
| `.ytdl` | 1 | Downloader state |
| `.obsidian/*.json`, `.gitignore` | 6 | Source vault config |

`Graph/Economy.md` → `Graph/SB-Economy.md` (renamed to avoid clashing with the GDD Economy note; verified present). Other import changes: 38 links pinned to LihFolk paths; lint and graphify skip this folder.

## Related
- [[References/SmashBrain/00 START HERE|SmashBrain start]]
- [[System/Master-Index]]
