   local Workspace = game:GetService("Workspace")

   local animation = script:WaitForChild("Animation")
   local humanoid = script.Parent:WaitForChild("Humanoid")
   local animator = humanoid:WaitForChild("Animator")
   local animationTrack = animator:LoadAnimation(animation)
   local animationDetector = Workspace:WaitForChild("AnimationDetector")

   local debounce = false

   animationDetector.Touched:Connect(function(hit)
	   if debounce then 
		   return
	   end
	
	   local hitCharacter = hit:FindFirstAncestorWhichIsA("Model")
	   if hitCharacter ~= localCharacter then
		   return
	   end

	   debounce = true
	   animationTrack:Play()
	   animationTrack.Ended:Wait()
	   debounce = false
   end)
   