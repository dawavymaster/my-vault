   local function partTouched(otherPart, objectPart)
   	local whichCharacter = otherPart.Parent
   	local humanoid = whichCharacter:FindFirstChildWhichIsA("Humanoid")

   	-- Play the sound, once finished, destroy the object
   	if humanoid and objectPart.CanCollide == true then
   		feedbackSound:Play()
   	end
   end
   