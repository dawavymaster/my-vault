   local RAYS_PER_SECOND = 1500

   local function onStepped()

   	for _ = 1, RAYS_PER_SECOND do
   		local startPosition = getRandomPosition()
   		local endPosition = getRandomPosition()
   		local direction = endPosition - startPosition

   		Workspace:Raycast(
            startPosition,
            endPosition
         )
   	end

   end

   RunService.Stepped:Connect(onStepped)
   