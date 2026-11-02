   local humanoid = character:WaitForChild("Humanoid")

   humanoid.Died:Connect(function()
   	respawnPlayerInLobby(player)
   end)
   