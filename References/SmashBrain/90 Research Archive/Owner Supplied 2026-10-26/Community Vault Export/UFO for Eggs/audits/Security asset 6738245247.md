> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Security check: Requiring asset 6738245247 (2026-10-18)

Verdict: BENIGN in purpose, but a runtime-require risk. It is not in the UFO for Eggs place or code.

## Who requires it
- Studio log line: `Requiring asset 6738245247` from `cloud_2971874773.Atmos.PluginUpdates, line 36` (getLatestVersion, called from `cloud_2971874773.Atmos.Script, line 322`).
- Seen 121 times across the Studio logs in `%LOCALAPPDATA%\Roblox\logs` (2026-10-16 to 2026-10-18), each time when Studio opens or the plugin runs.
- The plugin is Atmos, installed in `%LOCALAPPDATA%\Roblox\3744109040\InstalledPlugins\2971874773\8268626068\Plugin.rbxm` (cloud asset 2971874773).
- Inside that file, read-only string extraction shows `VERSION_TABLE_ID = 6738245247`, a `getLatestVers...` function, `reviewer = require(...)`, and the message "update is available for Atmos".

## What the asset is
- Roblox economy API (`economy.roblox.com/v2/assets/6738245247/details`): Name "Elttob Suite Latest Versions", Description "Contains version tables for all current Elttob Suite plugins. Used for plugin update checking.", Creator Elttob (User, Id 1670764), AssetTypeId 10 (Model), IsPublicDomain true.
- Atmos (asset 2971874773): creator Elttob (User, Id 1670764), "Atmos - quality skies simplified."
- So the asset and the plugin are by the same creator. This is a known plugin's update checker.

## Where it is NOT
- `script_grep` for `6738245247` in the open place: no matches. Also searched `require(` with 6+ digit ids: no matches.
- Notes repo, including `.tools\UFOForEggs`: only hits are `UFO for Eggs\STATUS.md` (line 170, which logs this as UNVERIFIED) and the vault wiki notes on require-by-asset risk.
- `%LOCALAPPDATA%\Roblox\Plugins` is empty. `OTAPlugins` has no matches.

## Risk
- `require(assetId)` runs code that the asset owner can change at any time. This is the code-injection pattern the vault warns about (`Roblox Wiki/Networking and Security/require by Asset ID Risk.md`). It runs in the plugin context, which has Studio-level power.
- Mitigating: the owner is Elttob, a known plugin author; the asset is a Model of version tables, not gameplay code. Its contents were NOT downloaded or executed in this check, so the actual code is UNVERIFIED.

## Not done (read only)
- Nothing deleted, disabled or run. No studio.lock taken. Studio not minimized.
- Asset contents not downloaded. Verifying them means downloading an asset, which needs the owner's OK.

## Recommendations for the owner (no action taken)
1. Decide whether Atmos stays installed. If it is not wanted, uninstall it in Studio's Plugins tab (owner action).
2. If kept, the plugin's update check is low-risk, but do not let it install new code without review. Scan any Elttob Suite update the owner downloads.
3. The owner should confirm Atmos was installed on purpose.

Status: VERIFIED for identity, creator, log source and absence from the place and repo. UNVERIFIED for the content of asset 6738245247.
