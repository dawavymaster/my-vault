   local function onPlayerAdded(player)
      local userId = player.UserId

      player.CharacterAdded:Connect(function(character)
         loadPosition(player, character)
      end)

      player.CharacterRemoving:Connect(function(character)
         local pos = character:GetPivot().Position
         savePosition(player, pos)
      end)
   end

   Player.PlayerAdded:Connect(onPlayerAdded)
	