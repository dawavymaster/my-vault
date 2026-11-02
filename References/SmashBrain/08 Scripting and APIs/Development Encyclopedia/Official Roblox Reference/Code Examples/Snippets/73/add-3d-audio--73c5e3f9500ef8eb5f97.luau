   local Workspace = game:GetService("Workspace")
   local Players = game:GetService("Players")

   local humanoid = script.Parent:WaitForChild("Humanoid")
   local volumeDetector = Workspace.DialogueVolume
   local trigger = humanoid:WaitForChild("Animator")
   local debounce = false
   local localPlayer = Players.LocalPlayer

   volumeDetector.Touched:Connect(function(hit)
      if debounce then 
         return
      end

      local hitCharacter = hit:FindFirstAncestorWhichIsA("Model")
      local hitPlayer = Players:GetPlayerFromCharacter(hitCharacter)
	
      if hitPlayer ~= localPlayer then
         return
      end

      debounce = true
	
      local audioPlayer = Workspace.DialogueVolume.AudioPlayer
      audioPlayer:Play()
      audioPlayer.Ended:Wait()

      debounce = false
   end)
   