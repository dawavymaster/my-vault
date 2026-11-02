   local function isHitValid(playerFired, characterToDamage, hitPosition)
   	-- Validate distance between the character hit and the hit position
   	local characterHitProximity = (characterToDamage.HumanoidRootPart.Position - hitPosition).Magnitude
   	if characterHitProximity > MAX_HIT_PROXIMITY then
   		return false
   	end
   end
   