> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-analytics
---
# Extras - Analytics

Added on top of the Drive notes in [[skill_analytics]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "events are server-only and only count in published games" matches the AnalyticsService docs.
- **Gap filled:** you have to log the *ending balance* yourself, so keep currency in one server module. That way every Source/Sink call can pass the true balance.
- **Gap filled:** log a funnel step at each first-time-user moment (spawned, first coin, first purchase) to see where new players quit.

## Original Luau example
```lua
-- ServerScriptService/Economy.lua (ModuleScript)
local AnalyticsService = game:GetService("AnalyticsService")
local Economy = {}
local balances = {} -- [player] = coins

function Economy.add(player, amount, transactionType, sku)
	balances[player] = (balances[player] or 0) + amount
	AnalyticsService:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Source,
		"Coins", amount, balances[player], transactionType or Enum.AnalyticsEconomyTransactionType.Gameplay.Name, sku)
end

function Economy.spend(player, amount, sku)
	if (balances[player] or 0) < amount then return false end
	balances[player] -= amount
	AnalyticsService:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Sink,
		"Coins", amount, balances[player], Enum.AnalyticsEconomyTransactionType.Shop.Name, sku)
	return true
end
return Economy
```

## Links
Drive hub: [[skill_analytics]] · Second Brain: Skill - Game Design · Skill - Performance · Second Brain Home · Index: [[Drive Import Home]]
