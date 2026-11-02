   local function setPoints(newPlayer)
   	local name = newPlayer.Name
   	print("hello " .. name)
   	playerPoints[name] = 0
   	print(name .. " has " .. playerPoints[name] .. " points.")
   end
   