---
title: Top G Vault Asset Library (full edition parts)
date: 2026-10-25
tags: [index, research, imported-reference, asset-library, catalog]
evidence_status: catalogued from verified archive parts; assets not imported or tested in SMASH
---

# Top G Vault Asset Library (full edition parts)

Related: [Top G Vault index](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/INDEX.md) · [FBX Asset Library hub (free edition)](../FBX%20Asset%20Library/FBX%20Asset%20Library%20-%20Hub.md) · [Asset licences and credits](../FBX%20Asset%20Library/Asset%20Licenses%20and%20Credits.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) · [Timeline](../../../99%20Vault%20Administration/History/Timeline.md) · [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md)

**Evidence state:** catalogued from the archive. None of these assets has been opened in Blender, imported into Roblox or checked in the game. The owner downloaded 7 of the 30 full-edition parts on 2026-10-25 ("ADD THESE TO OUR VAULT").

## Where things are

- **Binary assets** (FBX, textures, EXR maps, previews, per-asset LICENSE.txt): outside OneDrive at `C:/SmashAssets/TopG/<Part NN - name>/20 FBX Asset Library/...`. The archive's own folder structure is kept, so an asset is at `.../<Source>/<Category>/<Asset>/` with its FBX, `preview.png`, `textures/` and `LICENSE.txt`.
- **Notes:** all 1,422 markdown notes in Part 01 "Notes and Setup" are byte-for-byte (or line-ending-only) identical to the [free edition](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/INDEX.md) already in the vault, so none were added. 69 per-kit licence files differed only in line endings and were skipped too.
- **New data files** (Part 01, not in the free edition), saved under `Full Edition Parts/20 FBX Asset Library/`: [catalog_polyhaven.json](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/Full%20Edition%20Parts/20%20FBX%20Asset%20Library/catalog_polyhaven.json) (521 Poly Haven entries with triangle counts, sizes, authors and tags), [catalog_kenney.json](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/Full%20Edition%20Parts/20%20FBX%20Asset%20Library/catalog_kenney.json) (49 kits), and the 100STYLE [Dataset_List.csv](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/Full%20Edition%20Parts/20%20FBX%20Asset%20Library/100STYLE%20Mocap%20%28CC-BY%204.0%29/Dataset_List.csv) and [Frame_Cuts.csv](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/Full%20Edition%20Parts/20%20FBX%20Asset%20Library/100STYLE%20Mocap%20%28CC-BY%204.0%29/Frame_Cuts.csv).
- **Machine-readable catalog:** [asset_catalog.json](asset_catalog.json), one record per asset: name, source, variant (1k or 4K Pro), category, licence, polycount, dims_mm, authors, tags, resolution, file types, parts, folders, total bytes, file list (absolute path and size), a `text_label_check` flag, known issues and the catalog note.

## Totals

| | |
|---|--:|
| Parts present (SHA-256 verified) | 7 of 30: 01, 02, 03, 04, 06, 12, 13 |
| Files extracted to `C:/SmashAssets/TopG` | 13,633 |
| Size on disk | 13.15 GB |
| Catalogued assets | 756 unique (849 records: 93 are 4K Pro editions of a 1k asset), plus 92 loose files (catalog preview images and library-level docs, 0.7 MB) |
| Skipped (never written) | 31: 18 `.luau`, the `.obsidian` folder (13 files, including the `top-g-graph-music` plugin `main.js`) |

| Part | Files | Size |
|---|--:|--:|
| Part 01 - Notes and Setup + Asset Library + 4 more | 7,196 | 1.87 GB |
| Part 02 - More Free Sources | 3,233 | 1.90 GB |
| Part 03 - More Free Sources + Poly Haven | 2,002 | 1.83 GB |
| Part 04 - Poly Haven | 298 | 1.89 GB |
| Part 06 - Poly Haven + Poly Haven 4K Pro | 566 | 1.89 GB |
| Part 12 - Poly Haven 4K Pro | 135 | 1.90 GB |
| Part 13 - Poly Haven 4K Pro | 203 | 1.87 GB |

**Missing parts (not downloaded):** 05 (Poly Haven), 07–11 (Poly Haven 4K Pro), 14–25 (Poly Haven 4K Pro), 26 (4K Pro + Poly Haven Roblox-Ready), 27–28 (Roblox-Ready), 29 (Roblox-Ready + Top G Originals VFX Meshes + 1 more), 30 (Roblox Docs + Notes and Setup). Their checksums are already in `C:/Users/hayks/Downloads/SHA256SUMS.txt`. So there are **no Roblox-Ready assets, no VFX mesh pack, no HDRIs and no standalone PBR texture sets** in this library yet; textures exist only as the maps bundled with each model.

## Catalog notes

| Note | Assets | Files | Size | Licence |
|---|--:|--:|--:|---|
| [Models - Poly Haven Props A-M](Models%20-%20Poly%20Haven%20Props%20A-M.md) | 158 (41 also in 4K Pro) | 1,394 | 3.38 GB | CC0 1.0 |
| [Models - Poly Haven Props N-Z](Models%20-%20Poly%20Haven%20Props%20N-Z.md) | 131 (44 also in 4K Pro) | 1,109 | 2.71 GB | CC0 1.0 |
| [Models - Poly Haven Nature](Models%20-%20Poly%20Haven%20Nature.md) | 53 (8 also in 4K Pro) | 372 | 2.90 GB | CC0 1.0 |
| [Models - Kenney Kits](Models%20-%20Kenney%20Kits.md) | 49 kits | 4,896 | 0.21 GB | CC0 1.0 |
| [Models - KayKit Khronos ambientCG](Models%20-%20KayKit%20Khronos%20ambientCG.md) | 10 KayKit + 27 Khronos + 34 ambientCG | 1,616 | 0.71 GB | CC0 1.0; some Khronos models CC BY 4.0 (credit line per LICENSE.txt) |
| [Models - NASA](Models%20-%20NASA.md) | 74 | 468 | 0.58 GB | NASA media: no US copyright, credit "NASA", no insignia or endorsement |
| [Models - Smithsonian Scans](Models%20-%20Smithsonian%20Scans.md) | 62 | 448 | 0.94 GB | CC0 1.0 (Smithsonian Open Access) |
| [Models - OpenGameArt](Models%20-%20OpenGameArt.md) | 58 | 2,328 | 0.41 GB | CC0 1.0 |
| [Animation - 100STYLE Mocap](Animation%20-%20100STYLE%20Mocap.md) | 100 styles | 910 | 1.30 GB | CC BY 4.0, credit required |

Licences come from each asset's `LICENSE.txt` and the vault author's [licence table](../FBX%20Asset%20Library/Asset%20Licenses%20and%20Credits.md). Poly Haven, Kenney, KayKit, OpenGameArt, ambientCG and Smithsonian assets are CC0. 100STYLE needs the credit line from that table. For Khronos models marked CC BY 4.0, copy the exact credit line from the model's LICENSE.txt.

Known gaps: `Steel Frame Shelves 03` (1k) and `Modular Electricity Poles` (4K Pro) have no FBX in the present parts. `Pine Sapling Small` (1k), `Watering Can Metal 01` (4K Pro) and `Coast Line 02` (4K Pro) sit at a boundary with a missing part and may be incomplete. Each is flagged in its catalog row.

## How to use an asset in SMASH

1. Find it: search the catalog notes, or query `asset_catalog.json` (for example by `category`, `polycount` or `tags`). The rows give the folder path; `preview.png` in that folder shows the model.
2. Prefer the 1k edition for game use. The 4K Pro edition is for close-up reference or baking.
3. Open it in Blender (local skill `smash-blender-reference`, `Blender/SmashProductionToolkit/README.md`), apply real scale and check silhouette and smoothing.
4. **Optimise before Roblox:** a MeshPart is capped at 20,000 triangles, and 116 catalogued assets are over that (scanned cliffs and trees reach 1–10 million), so decimate, split or retopologise. Convert `.exr` maps to PNG, and keep textures at 1024 px or less, since Roblox downsizes larger images anyway. Set shade smooth on curved surfaces (owner rule 2026-10-11: no visible facets).
5. Import through Studio's 3D importer, then apply Blender's true sizes (`truth.json`), per the [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md). Back up anything you replace. No saving or publishing for the owner.
6. Record the use in the map, hero or system note and in the [Timeline](../../../99%20Vault%20Administration/History/Timeline.md).

## How this library fits SMASH rules

- **Moderation (texture text):** nothing with text, links, handles or logos goes into a Roblox texture. 53 assets are marked "check labels" because their names suggest printed labels (cans, tins, bottles, packs, boxes, signs, books, registers). Inspect every texture before upload. NASA insignia and logos must not be used as branding.
- **Non-mesh VFX:** every effect must be ParticleEmitters, Beams, Trails or flipbooks; only Green Lantern constructs may be mesh. The "Top G Originals - VFX Meshes" pack (Part 29, missing) is reference only, even once downloaded. Solid props, weapons and set pieces remain meshes and are a fair use of this library.
- **Animation:** SMASH heroes are rigid R6 with BZ1 Movement Pack 322 as default locomotion, authored in Eclipse Animator. 100STYLE is humanoid mocap for a full-body skeleton: use it only as timing and posture reference, not as clips to retarget onto heroes.
- **Model style:** the owner rejected low-poly faceted assets (2026-10-11). Kenney, KayKit and the stylised OpenGameArt kits are flat-shaded low-poly, so they suit blockouts and greybox only, not final SMASH maps. Poly Haven and the Smithsonian scans fit the high-detail rule once optimised.
- **Maps workflow:** maps still go through Blender for models and Figma for flat art ([Required tools per job](../../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md)), with reference-first visual acceptance ([workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)).

## Safety record (2026-10-25)

- All 7 parts matched `SHA256SUMS.txt` before extraction. Extraction used isolated Python (`-I`) and `zipfile`, with checks for absolute paths, `..`, drive letters, invalid Windows names, symlinks and case collisions: 0 entries rejected. Nothing from the archives was executed.
- Skipped, never written: 18 `.luau` files in `16 Fast Game Kit/Source/src/` (the same starter code as the free edition), and the whole `.obsidian/` folder: `plugins/top-g-graph-music/` (`main.js`, `manifest.json`, `styles.css`, `tdod-logo.webp`, `topg-chip.svg`), `snippets/top-g-vault.css` and 7 settings JSON files. See the free-edition [safety notes](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/INDEX.md) on that plugin.
- AI-addressed text: 228 matching lines in 81 notes, all in notes identical to the free edition (mostly `15 AI Tools and Workflow` prompt templates and the "AI READ THIS FIRST" note), already listed in the [Top G Vault index](../../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/INDEX.md). No AI-addressed text was found in any new file or in any asset LICENSE.txt.
- `stream-test.zip` (57,867 bytes, not in `SHA256SUMS.txt`, 20 small notes) was skipped and not extracted.
