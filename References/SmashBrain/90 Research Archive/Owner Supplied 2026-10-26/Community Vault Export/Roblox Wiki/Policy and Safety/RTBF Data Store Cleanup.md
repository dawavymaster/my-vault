> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RTBF Data Store Cleanup

How to actually wipe a user's data after a [[Right to Be Forgotten]] request. Plan key names so one user ID finds everything.

- **Key design:** use `"Player_" .. userId` style keys so a lookup by ID is easy.
- **Ordered data stores:** remove the user's entry too (`OrderedDataStore:RemoveAsync(key)`).
- **Backups and versions:** data store versions may linger; Roblox handles version expiry, but delete your own backup keys.
- **Run it from:** a Studio command bar script, a server admin command, or Open Cloud (no game server needed).
- **Log what you deleted** (only the ID and date, no personal info).

```lua
local DSS = game:GetService("DataStoreService")
local function forget(userId)
	local key = "Player_" .. userId
	pcall(function() DSS:GetDataStore("PlayerData"):RemoveAsync(key) end)
	pcall(function() DSS:GetOrderedDataStore("Coins"):RemoveAsync(key) end)
end
```

## Links
[[Policy and Safety]] · [[Right to Be Forgotten]] · [[GDPR Basics for Roblox Devs]] · DataStoreService · [[Roblox Studio]] · [[Roblox Wiki]]
