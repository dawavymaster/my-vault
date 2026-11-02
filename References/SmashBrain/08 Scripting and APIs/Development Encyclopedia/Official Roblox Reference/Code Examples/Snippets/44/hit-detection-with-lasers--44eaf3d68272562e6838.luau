   local LASER_DAMAGE = 10

   -- Find the handle of the tool the player is holding
   local function getPlayerToolHandle(player)
       local weapon = player.Character:FindFirstChildOfClass("Tool")
       if weapon then
           return weapon:FindFirstChild("Handle")
       end
   end

   -- Notify all clients that a laser has been fired so they can display the laser
   local function playerFiredLaser(playerFired, endPosition)
   