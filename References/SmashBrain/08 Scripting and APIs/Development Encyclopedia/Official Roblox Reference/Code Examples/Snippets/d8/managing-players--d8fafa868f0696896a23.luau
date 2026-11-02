   local function preparePlayer(player, whichSpawn)
   	player.RespawnLocation = whichSpawn
   	player:LoadCharacter()

   	local character = player.Character or player.CharacterAdded:Wait()
   end
   