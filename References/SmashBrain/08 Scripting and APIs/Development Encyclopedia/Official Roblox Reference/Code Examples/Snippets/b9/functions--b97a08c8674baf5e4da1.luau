local Players = game:GetService("Players")
local sortedPlayers = Players:GetPlayers()

table.sort(sortedPlayers, function(a, b)
	-- Use an anonymous callback to sort players by name
	return a.Name < b.Name
end)
