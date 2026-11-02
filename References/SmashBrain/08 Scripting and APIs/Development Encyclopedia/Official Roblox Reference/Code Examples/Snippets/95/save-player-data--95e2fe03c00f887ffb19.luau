   local function loadPosition(userId, character)
      local userId = player.UserId

      local success, savedCoords = pcall(function()
         return positionStore:GetAsync(userId)
      end)

      if success and savedCoords then
         local pos = Vector3.new(savedCoords[1], savedCoords[2], savedCoords[3])
         print("Restored position for", player.Name)
         character:PivotTo(CFrame.new(pos))
      elseif not success then
         warn("Could not load position for", player.Name)
      end
   end
	