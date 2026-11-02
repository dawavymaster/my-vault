   local function onStepped()

      debug.profilebegin("Raycast Spam")

      for _ = 1, RAYS_PER_SECOND do
         local startPosition = getRandomPosition()
         local endPosition = getRandomPosition()
         local direction = endPosition - startPosition

         Workspace:Raycast(
            startPosition,
            endPosition
         )
      end

      debug.profileend()

   end
   