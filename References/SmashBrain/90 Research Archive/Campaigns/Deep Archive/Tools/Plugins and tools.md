---
title: Plugins and tools — downloaded packages and availability
tags: [research, tools, downloads, blender, roblox, archive]
date: 2026-10-14
---

# Plugins and tools

Related: [Quality Expansion tooling guide](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/Tooling%20and%20plugins.md) · [Package manifest](plugin_download_manifest.json)

This pass downloaded **seven publisher-distributed package files totaling 12,217,320 bytes**, about 11.65 MiB, and archived **one existing local Moon Animator package of 436,978 bytes**. The combined eight package files total **12,654,298 bytes**. There are nine tool records, including an already bundled dependency and unavailable or conditional items. Files are stored in `Packages`; source metadata and license evidence are in `Records`. Nothing was installed, enabled, inserted into Studio, executed, or purchased. Figma, the existing Blender integration, GitHub integration, VFX Forge, and Rojo were excluded from changes.

The project uses Blender 4.4. A publisher's declared minimum version is a compatibility claim, not proof that a particular SMASH rig, camera export, or animation action works. The two Blender extension ZIPs declare a minimum of 4.2.0 and no maximum; their contents and hashes were verified without running them. Current game behavior and the reverted animation work are untouched.

## Downloaded packages

| Tool | Version and publisher | Local package | Status and license |
|---|---|---|---|
| Add Camera Rigs | 1.9.1; Wayne Dixon and Dalai Felinto, with additional contributors credited in its manifest | [Extension ZIP](Packages/add-on-add-camera-rigs-v1.9.1.zip) | Downloaded; Blender 4.2+ declared, Blender 4.4 untested. GPL-3.0-or-later. |
| Rigi-All | 1.6.0; hisanimations / hisprofile | [Extension ZIP](Packages/add-on-rigi-all-v1.6.0.zip) | Downloaded; Blender 4.2+ declared, Blender 4.4 untested. Requires Rigify for rigging tools. GPL-3.0-or-later. |
| Luau Language Server | 1.70.1; JohnnyMorganz | [Windows x64 ZIP](Packages/luau-lsp-1.70.1-win64.zip), [optional Studio bridge](Packages/luau-lsp-1.70.1-Studio-bridge.rbxm) | Both official release assets downloaded. MIT. Neither executable nor Studio bridge was run. |
| Wally | v0.3.2; Uplift Games | [Windows x64 ZIP](Packages/wally-v0.3.2-win64.zip) | Latest stable release returned by the publisher's release API at retrieval. MPL-2.0. No project dependencies installed. |
| Building Tools by F3X | v2.2.0; F3X Team / GigsD4X | [Studio plugin](Packages/BT-Plugin-2.2.0.rbxmx), [import plugin](Packages/BT-Import-Plugin-2.2.0.rbxmx) | Legacy official release only. Not the current Creator Store build. Repository-wide software license was not established; preserve any bundled notices. |

**Add Camera Rigs:** the extension supplies camera control rigs, useful for a later isolated camera-motion trial. Preserve the existing camera/export workflow until a test demonstrates consistent transforms, lens behavior, and frame sampling. The official download hash matches the local ZIP. [Publisher extension page](https://extensions.blender.org/add-ons/add-camera-rigs/).

**Rigi-All:** this adds tools around Rigify; it does not make any generated rig a Roblox export skeleton. A future trial should preserve the original deform hierarchy, then check one contact pose and one short motion through the intended export path. Rigify's local presence below resolves the dependency's availability, not its enabled state. [Publisher extension page](https://extensions.blender.org/add-ons/rigi-all/).

**Luau Language Server:** the archive targets Windows x64. Its separately published `Luau.rbxm` companion was renamed locally to include the release number, preserving its bytes. The extra file is a Studio integration option, not evidence that source maps or Studio connectivity have been configured. [Official 1.70.1 release](https://github.com/JohnnyMorganz/luau-lsp/releases/tag/1.70.1), [release-tag license](https://github.com/JohnnyMorganz/luau-lsp/blob/1.70.1/LICENSE.md).

**Wally:** keep this as an available package manager until the project deliberately adopts a dependency. Downloading the executable does not alter package manifests, lockfiles, or the game's source. The official release did not supply a SHA256 digest through the inspected release API; the archive records a locally calculated digest and validates the advertised byte count. [Official v0.3.2 release](https://github.com/UpliftGames/wally/releases/tag/v0.3.2), [release-tag license](https://github.com/UpliftGames/wally/blob/v0.3.2/LICENSE.txt).

**F3X:** its publisher repository offers a real v2.2.0 release, so those two files were preserved rather than substituting a third-party reupload. The current Store asset was updated on June 9, 2026; the archive does not claim that this old release contains those changes. The creator repository explicitly distinguishes unreleased development builds, which were not downloaded as stable packages. The current Store asset delivery requires authentication. [Official repository](https://github.com/F3XTeam/RBX-Building-Tools), [official v2.2.0 release](https://github.com/F3XTeam/RBX-Building-Tools/releases/tag/v2.2.0), [current Store plugin](https://create.roblox.com/store/asset/144950355/Building-Tools-by-F3X-Plugin).

## Already available dependency

**Rigify 0.6.10 is physically present** under `C:/Program Files/Blender Foundation/Blender 4.4/4.4/scripts/addons_core/rigify`. Its entry-point metadata and SPDX header were read without importing Python modules. The header identifies GPL-2.0-or-later. A [file inventory with individual hashes](Records/rigify_existing_dependency.json) records the existing dependency, excluding bytecode caches. This is not a new download, and it was not enabled, replaced, or repackaged. Its suitability for the specific project rig still requires a separate authoring/export test. [Official Blender 4.4 Rigify documentation](https://docs.blender.org/manual/en/4.4/addons/rigging/rigify/index.html).

## Items that could not be downloaded or were conditional

**Archimedes 3.1.9 — authentication required.** Scriptos's official creator post points to Store asset `144938633`; the current asset metadata identifies the name and creator. An ordinary unauthenticated request to Roblox's official asset-delivery endpoint returned `Authentication required to access Asset`. No authenticated browser surface was available in this research lane. No separate creator-published release archive was verified. The manifest therefore records zero downloaded bytes and no hash, rather than treating the documentation page as the plugin. The API's `IsPublicDomain` flag is not used as a substitute for a software license. [Creator documentation](https://devforum.roblox.com/t/introducing-archimedes-3-a-building-plugin/1610366), [official Store listing](https://create.roblox.com/store/asset/144938633/Archimedes-v319).

**Moon Animator 2 — existing local installed cache found and archived.** A focused follow-up found four `Plugin.rbxm` files under the already verified official asset ID `4725618216` in Roblox's `InstalledPlugins` folder. Adjacent settings contain Moon-specific keys and an activation flag. Only the copy with the newest source LastWriteTime, **2026-10-04 00:33:33 UTC**, was retained as a binary: [existing cached Moon package](Packages/Moon-Animator-2-existing-cache-30135687872035.rbxm). Its source path, 436,978-byte size, and SHA256 are in the manifest. The [four-copy metadata inventory](Records/moon_local_cache_inventory.json) preserves identity and selection evidence without retaining duplicate binaries. Opaque cache directory numbers are not interpreted as semantic versions. This is evidence of a locally installed Moon package, not cryptographic publisher attestation or proof of current paid entitlement. No user settings were copied.

Fresh Store download and current entitlement remain unverified. The official creator community advertises a 33%-off sale; the current USD price was not verified. The legacy economy API's null Robux price and `IsForSale: false` do not establish that a modern USD Store plugin is free or unavailable. No purchase, unauthorized reupload, or access bypass was attempted. [Official Store listing](https://create.roblox.com/store/asset/4725618216/Moon-Animator-2-sale), [creator's community announcement](https://www.roblox.com/communities/5677095/Moon-Animator).

**Den_S bridge — conditional need not established.** This tool was authorized only if necessary as an animation bridge. The existing pipeline does not establish that a replacement is necessary, so no additional bridge was downloaded speculatively. Den_S's creator post links an older Blender add-on and explicitly excludes skinned meshes/bones, pointing those users toward the built-in FBX route. Its older version list does not verify Blender 4.4 compatibility. The official Store and creator-linked add-on URLs remain in the manifest for a future targeted evaluation. [Creator's documentation and download links](https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729).

## Integrity and review limits

Every downloaded file has its exact source URL, byte count, and SHA256 recorded in the [machine-readable manifest](plugin_download_manifest.json). Both Blender ZIP hashes match the publisher URLs. Both Luau assets match the release API's SHA256 digests. All five GitHub release assets match their advertised sizes. The ZIP archives pass CRC checks; the two F3X files parse as Roblox XML; the Luau companion has a recognized Roblox binary header. These checks establish file integrity and expected format, not software safety, compatibility, or correct behavior.

License copies for Luau and Wally were fetched from their exact release tags and preserved in `Records`. The F3X root and package metadata did not establish a repository-wide license; no broader reuse permission is invented. Source metadata is evidence for this download pass, not instructions to execute or install anything.

The remaining steps are narrowly defined: authenticate through an ordinary supported Store workflow for Archimedes and the current F3X build, verify existing Moon ownership or obtain separate purchase authorization if needed, and run any later Blender/Studio compatibility trial in a separate test file. Those actions were not performed as part of this download-only task.
