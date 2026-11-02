   function damageCharacter(playerFired, characterToDamage, hitPosition)
   	local humanoid = characterToDamage:FindFirstChildWhichIsA("Humanoid")
   	if humanoid then
   		-- Remove health from character
   		humanoid.Health -= LASER_DAMAGE
   	end
   end
   