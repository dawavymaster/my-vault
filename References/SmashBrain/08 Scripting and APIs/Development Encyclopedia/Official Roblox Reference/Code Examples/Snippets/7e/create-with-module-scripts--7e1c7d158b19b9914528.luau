   local ServerStorage = game:GetService("ServerStorage")
   -- Require the module script below ⯆
   local treasureManager = require(ServerStorage:WaitForChild("TreasureManager"))

   local keys = script.Parent
   local keysFolder = keys.Parts
   local keysArray = keysFolder:GetChildren()
   