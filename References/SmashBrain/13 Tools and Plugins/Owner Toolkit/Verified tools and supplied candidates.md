---
title: "Verified tools and supplied candidates"
tags: [tools, provenance, claude]
date: 2026-10-26
---

# Verified tools and supplied candidates

Use the tool for a defined production problem. Availability, installation, authorization, source review and successful use are separate states.

| Tool | Useful role | Evidence and current state |
|---|---|---|
| Blender | Model, rig, animate, UV and export | Existing owner-selected modeling tool; [official site](https://www.blender.org/) |
| Roblox Blender plugin | Selected asset upload through Open Cloud | [Official repository](https://github.com/Roblox/roblox-blender-plugin) inspected; MIT reference implementation. Not installed or configured in this pass. Upload is an external action, not a local preview. |
| Photopea | Layered raster edits and PSD interchange | [Official site](https://www.photopea.com/) inspected. Browser editing candidate; does not replace the required Figma design workflow. |
| Paint.NET | Windows raster editing | [Official site](https://paint.net/) inspected. Candidate; not installed here. |
| Dataview | Optional metadata queries in Obsidian | [Project repository](https://github.com/blacksmithgu/obsidian-dataview) inspected. Static indexes remain usable without it; avoid executing imported DataviewJS. |
| FFmpeg and ffprobe | Read metadata, extract precise frames, create review clips | Downloaded portable Windows essentials build through the provider linked by [FFmpeg](https://ffmpeg.org/download.html). Published SHA-256 matched; version command succeeded. See FFmpeg workflow. |
| Creator Store | Discover models, plugins and audio | [Owner-supplied route](https://create.roblox.com/store); verify asset creator, permissions, dependencies and code before use. |
| yt-dlp | Save permitted source footage and metadata | [Owner-supplied project](https://github.com/yt-dlp/yt-dlp). Preserve creator, URL, license, original quality and study state. A publicly visible video does not itself provide a reuse license. |
| rclone / Syncthing | Backup transport / device synchronization | [rclone](https://rclone.org/) and [Syncthing](https://syncthing.net/) supplied by owner; no accounts, synchronization jobs or services configured. |
| 7-Zip | Archive creation and verification | [Owner-supplied site](https://www.7-zip.org/); no installer run. |
| WizTree / WinDirStat | Locate large storage consumers | [WizTree](https://diskanalyzer.com/) / [WinDirStat](https://windirstat.net/); supplied candidates, not run. |
| CrystalDiskInfo | Inspect available drive SMART information | [Owner-supplied site](https://crystalmark.info/en/software/crystaldiskinfo/); not run. A clean SMART report alone cannot prove a drive will not fail. |

For storage, retain three copies across two media types with one offsite when practical. Versioned backups and a tested restore path are essential; a synchronized deletion can propagate. Keep credentials out of notes and exported source archives.

For assets, searching only for numeric require or getfenv is insufficient. Inspect every Script, LocalScript and ModuleScript, nested packages, obfuscation, external HTTP calls, dynamic loading, plugin access and dependency changes. A keyword match is a review lead; a clean keyword scan is not proof of safety.

## Caveman: evaluate, do not silently activate

The [repository](https://github.com/JuliusBrussee/caveman) describes token-saving skills and tooling. Its savings are publisher claims, not a benchmark measured on SMASH. Do not install a proxy, reroute credentials or change Claude's permissions as a shortcut. Prefer concise task packets with exact references, explicit constraints and required evidence. Any compression experiment must retain animation contact ledgers, source attribution, security checks and unresolved defects. Measure quality and total work before asserting savings.


Related: [Vault home](../../INDEX.md)
