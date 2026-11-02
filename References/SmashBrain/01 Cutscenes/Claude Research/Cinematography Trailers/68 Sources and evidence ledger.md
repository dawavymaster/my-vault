---
title: "Track J sources and evidence ledger"
tags: [research, sources, evidence, ledger, claude-campaign, track-j]
date: 2026-10-25
---

# Track J sources and evidence ledger

**Purpose:** one place listing every source Track J used, what was actually read or inspected, its evidence class, and the gaps. Use it to judge how much weight any claim in this folder can bear.

## Evidence classes
- **OFFICIAL:** Roblox Creator Docs (source YAML and markdown), read directly.
- **MEASURED:** vault video files analysed locally (ffmpeg scene detection plus inspected contact sheets or dense frame samples). These are *sampled stills*, not continuous viewing, and no audio was reviewed.
- **PRACTITIONER:** primary posts by a working professional (Derek Lieu).
- **SECONDARY:** educational or press articles (StudioBinder, Game Developer, EventHubs, 80.lv, Wikipedia).
- **COMMUNITY:** wikis, forums and community tutorials (Dustloop, Sakugabooru, Know Your Meme, YouTube tutorials). Treat these as leads.
- **COMPUTED:** geometry or arithmetic done locally (FOV tables, distances, letterbox sizes, Catmull-Rom checks).

## Official (Roblox)
| Source | URL | Read |
|---|---|---|
| Camera class (source YAML) | https://create.roblox.com/docs/reference/engine/classes/Camera | CFrame, FieldOfView, FieldOfViewMode, Focus, Interpolate (deprecated), methods list |
| CameraType enum | https://create.roblox.com/docs/reference/engine/enums/CameraType | all 8 values |
| FieldOfViewMode enum | https://create.roblox.com/docs/reference/engine/enums/FieldOfViewMode | full |
| RenderPriority enum | https://create.roblox.com/docs/reference/engine/enums/RenderPriority | full |
| RunService | https://create.roblox.com/docs/reference/engine/classes/RunService | BindToRenderStep, PreRender, RenderStepped |
| TweenService | https://create.roblox.com/docs/reference/engine/classes/TweenService | GetValue, SmoothDamp |
| TweenInfo / EasingStyle | https://create.roblox.com/docs/reference/engine/datatypes/TweenInfo | constructor, styles |
| CFrame | https://create.roblox.com/docs/reference/engine/datatypes/CFrame | Lerp |
| Customize the camera | https://create.roblox.com/docs/workspace/camera | full |
| Free camera mode | https://create.roblox.com/docs/workspace/camera/free-camera | full |
| Control the user's camera (tutorial) | https://create.roblox.com/docs/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera | full |
| Thumbnails | https://create.roblox.com/docs/production/publishing/thumbnails | full, including video policy and personalization |
| Icons | https://create.roblox.com/docs/production/publishing/experience-icons | full |
| Docs index | https://create.roblox.com/docs/llms.txt | used for link-following |

Source files were fetched from `raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/...` and `create.roblox.com/docs/en-us/<page>.md`.

## Measured (vault media; sheets in [Media](Media))
| File (under SmashBrain/) | Window | Notes |
|---|---|---|
| Directed Production…/Character Direction/Media/XUjNuGvtyz8.mp4 (Injustice 2 Flash) | 50.5–62.5 s every 0.3 s | 23 |
| Cinematic VFX Atlas…/Media/Ix6TGSFEkSo.mp4 (Injustice 2 Dr. Fate) | 58.4–73 s every 0.35 s | 24 |
| Roblox Development Encyclopedia…/Media/Zc-yMi05vBA (Tekken 8 Steve) | full detection; 69–117 s every 1 s; 97–109 s every 0.3 s | 25, 31, 38 |
| …/Character Direction/Media/DA4iVv4MARE.mp4 (Marvel Rivals announcement) | full detection plus sheet | 14, 31, 37 |
| …/Character Direction/Media/bmStDMvtAWg.mp4, 8uMh88xLKqA.mp4 (Injustice 2 trailers) | detection only (not inspected shot by shot) | 14 |
| 01 Cutscenes/References/cutscene-vfx/videos: Sukuna, Asta Evo, Rell Seas vs Blox Fruits | full detection plus sheets | 14, 15, 28 |
| …/Media/RUrB7zh3Q7Q (Saber Morgan), HGh44-tod-k (Blackout), CtO_XE2Nrho (impact frames reel) | detection plus sheets | 14, 15, 28 |
| …/Media/6D9T4iaQHAc (Ludius cutscene tutorial) | frames 57–498 s | 48 |
| …/Media/FhCNvyuZ-mE (BrawlDev camera tutorial) | frames 560–940 s | 50 |
| …/Media/5ykNGNBptaI (Starless camera system), 7-CZQ5xoX3M (ORBI cinematic) | frames every 3.75 s and 8.25 s | 67 |
| …/Media/XpMBxfqc67A (Derek Lieu GDC 2018) | metadata and chapter list only | 34, 46 |
| 11 UI and UX/References/thumbnail-icons/owner-20261011-2.png, -6.png | viewed | 41 |

## Practitioner (Derek Lieu, derek-lieu.com)
Creative brief (2024), freecam / marketing camera (2022), prepare music for editing (2017), Sheepherds makeover (2026), best debug tools for capture (2018). GDC 2018 slides PDF downloaded (78 MB). Text extraction didn't finish in this session.

## Secondary
StudioBinder: 180° rule, camera shots, camera movements, focal length, dutch angle, whip pan, dolly zoom, match cuts, film cut, zoom shot, fight scenes, coverage, shot-reverse-shot, storyboard rules, animatic, previs, shot list (https://www.studiobinder.com/blog/…). Game Developer (Eiserloh talk summary). EventHubs and 80.lv (MK11 Fatal Blow side camera). Wikipedia (Injustice 2, Mortal Kombat 11, Tekken 7, Guilty Gear Strive). Invenglobal (Katano interview). BlenderNation (Motomura talk post and comments). GoNintendo (MK11 slow-motion, lead). PC Gamer (search summary only).

## Community
Dustloop GGST Mechanics (frame data). Sakugabooru wiki tags (impact frames, smears). Know Your Meme (impact frames). Strayspark Godot docs (trauma defaults). RbxCameraShaker source (Sleitnick, MIT). DevForum playthrough-rate thread (search summary only). UT Austin course wiki, No Film School and Artlist (Murch summaries).

## Searches used
11 WebSearch calls (shared budget). Everything else came from link-following, official doc indexes, or vault media.

## Failed or blocked sources (gaps)
- **Motomura's GDC 2015 PDF** (ggxrd.com): connection refused. Guilty Gear camera specifics are unverified.
- **Unreal Engine GGST developer interview:** 403.
- **Fandom wikis** (MK, Injustice, Tekken): 402/403.
- **Amara transcript** of the New Frame Plus video: login required.
- **YouTube caption tracks** in vault info.json: expired (404).
- **GitHub API** tree listing: rate-limited (other tracks).
- **No measured Guilty Gear, MK11 or Street Fighter super footage** in the vault. The SF6 Ryu guide in the vault had only 3 shots, with no super.
- **No audio review** of any media. Music and sound claims are second-hand.
- **No Studio testing.** Every Roblox recipe is untested by rule. The Catmull-Rom formula was checked numerically in Python.

## Next exercise
When more search budget is available, fetch Arc System Works' official Overdrive reveal videos and an MK1 Fatal Blow official clip, then measure them with the same method to add rows to note 22.

Related: [INDEX](INDEX.md) · [Track A sources](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md) · [Studio Mastery sources and evidence limits](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/Sources%20and%20evidence%20limits.md)
