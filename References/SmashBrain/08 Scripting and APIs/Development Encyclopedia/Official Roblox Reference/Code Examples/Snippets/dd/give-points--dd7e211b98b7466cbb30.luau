   -- Checks if player touched the part
   local function partTouched(otherPart)
   	-- Gets the player if one touched the part
   	local player = Players:GetPlayerFromCharacter(otherPart.Parent)
   	if player then
   		givePoints(player)
   	end
   end

   pointPart.Touched:Connect(partTouched)

   -- Loops through colors
   while true do

   end
   