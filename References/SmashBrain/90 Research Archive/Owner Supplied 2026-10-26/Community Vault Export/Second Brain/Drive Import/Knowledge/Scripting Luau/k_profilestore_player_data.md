> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# ProfileStore Player Data
Skills: [[skill_scripting_luau]] (+ [[skill_progression_economy]])
Source: `MadStudioRoblox/ProfileStore/docs/tutorial, api.md, datause, troubleshooting`
- Server only, module in ServerScriptService. `local Store = ProfileStore.New("PlayerStore", TEMPLATE)`.
- On join: `profile = Store:StartSessionAsync(tostring(userId), {Cancel = function() return player.Parent ~= Players end})`.
- Then: `profile:AddUserId(userId)` (GDPR), `profile:Reconcile()` (fill missing template keys), connect `OnSessionEnd` -> clear cache + kick "rejoin".
- If player left while loading: `profile:EndSession()` right away. On leave: `EndSession()` immediately, or the next server waits (slow loads on server hop).
- Session lock: another server holding the profile gets asked via MessagingService; after ~40s the lock is stolen. Autosave every 300s; `profile:Save()` resets that timer.
- Loop existing `Players:GetPlayers()` after connecting PlayerAdded (players may join before the script runs).
- Data must be DataStore-safe: no NaN (0/0), no Instance/Vector3/CFrame/Color3, no mixed string+number keys, no sparse arrays, no cycles. Store Vector3 as {x,y,z}.
- Studio: with API access on, you write LIVE keys. Use `Store.Mock:StartSessionAsync` for tests.
- Loads slower than 5s = bug (usually missing EndSession).
- HSP: TEMPLATE = {Coins=0, Unlocks={}, Settings={}, Version=1}; migrate by Version.
Related: [[k_dev_product_receipts]] · [[k_library_picker_map]] · [[h_virtual_economy_balancing]] · [[f_core_scripting_patterns]]
