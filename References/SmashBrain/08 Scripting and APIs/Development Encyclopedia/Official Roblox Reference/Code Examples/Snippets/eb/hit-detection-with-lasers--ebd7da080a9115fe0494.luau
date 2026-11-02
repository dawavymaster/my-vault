   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local eventsFolder = ReplicatedStorage.Events
   local LASER_DAMAGE = 10

   function damageCharacter(playerFired, characterToDamage)
   	local humanoid = characterToDamage:FindFirstChildWhichIsA("Humanoid")
   	if humanoid then
   		-- Remove health from character
   		humanoid.Health -= LASER_DAMAGE
   	end
   end

   -- Connect events to appropriate functions
   eventsFolder.DamageCharacter.OnServerEvent:Connect(damageCharacter)
   