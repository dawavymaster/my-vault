> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Join Group Rewards

Giving a small in-game bonus to players who join your Roblox group grows the group (your free update channel) and boosts early progress.

- **Check membership on the server**:

```lua
local GROUP_ID = 0000000 -- your group id
game.Players.PlayerAdded:Connect(function(player)
	local ok, inGroup = pcall(player.IsInGroup, player, GROUP_ID)
	if ok and inGroup then
		-- grant once, store flag in saved data
	end
end)
```

- **Prompt**: `GroupService:PromptJoinAsync(groupId)` shows an in-game join prompt (client side), so players don't have to leave.
- **Reward ideas**: +10% coins, a chat tag, a free starter pet; keep it nice but not mandatory.
- **Gotchas**: `IsInGroup` can error, so wrap in pcall; save the "claimed" flag (DataStoreService) so leaving and rejoining the group doesn't farm it. Don't make the reward so strong it feels forced.

## Links
[[Analytics and Growth]] | [[Roblox Group Features for Growth]] | [[Social Invites and Friend Bonuses]] | [[Daily Login Rewards]] | [[Retention Levers Checklist]] | [[Roblox Wiki]]
