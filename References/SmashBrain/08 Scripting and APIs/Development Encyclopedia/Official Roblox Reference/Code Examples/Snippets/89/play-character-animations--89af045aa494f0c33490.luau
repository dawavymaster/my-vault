   local Players = game:GetService("Players")

   local function onCharacterAdded(character)
	   local humanoid = character:WaitForChild("Humanoid")
	   local animator = humanoid:WaitForChild("Animator")
	   print("Animator found!")
   end

   local function onPlayerAdded(player)
	   player.CharacterAdded:Connect(onCharacterAdded)
   end

   Players.PlayerAdded:Connect(onPlayerAdded)
   