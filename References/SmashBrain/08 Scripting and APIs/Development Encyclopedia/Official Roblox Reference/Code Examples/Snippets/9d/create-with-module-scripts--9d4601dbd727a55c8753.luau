   local ServerStorage = game:GetService("ServerStorage")
   -- Require the module script below
   local treasureManager = require(ServerStorage:WaitForChild("TreasureManager"))

   local chests = script.Parent
   local chestsFolder = chests.Parts
   local chestsArray = chestsFolder:GetChildren()
   