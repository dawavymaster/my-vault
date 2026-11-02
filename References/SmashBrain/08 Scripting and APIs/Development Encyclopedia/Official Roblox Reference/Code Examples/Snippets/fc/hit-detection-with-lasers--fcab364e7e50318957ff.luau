   -- Check if any objects were hit between the start and end position
   local hitPosition
   if weaponRaycastResult then
   	hitPosition = weaponRaycastResult.Position

   	-- The instance hit will be a child of a character model
   	-- If a humanoid is found in the model then it's likely a player's character
   	local characterModel = weaponRaycastResult.Instance:FindFirstAncestorOfClass("Model")
   	if characterModel then
   		local humanoid = characterModel:FindFirstChildWhichIsA("Humanoid")
   		if humanoid then
   			print("Player hit")
   		end
   	end
   else
   	-- Calculate the end position based on maximum laser distance
   	hitPosition = tool.Handle.Position + directionVector
   end
   