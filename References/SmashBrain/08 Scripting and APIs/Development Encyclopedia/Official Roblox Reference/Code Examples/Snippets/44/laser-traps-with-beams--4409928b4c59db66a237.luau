   local laserTrap = script.Parent
   local collisionBox = laserTrap.CollisionBox

   local function onTouch(otherPart)
   	local character = otherPart.Parent
   	local humanoid = character:FindFirstChildWhichIsA("Humanoid")

   	if humanoid then
   		humanoid.Health = 0
   	end
   end

   collisionBox.Touched:Connect(onTouch)
   