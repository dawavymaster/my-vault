   local function givePoints(player)
   	local currentColor = pointPart.Color

   	local playerStats = player:WaitForChild("leaderstats")
   	local playerPoints = playerStats:WaitForChild("Points")

   	if currentColor == blue then
   		playerPoints.Value += smallPoints
   	end
   end
   