   local ServerStorage = game:GetService("ServerStorage")
   -- Require the module script below ⯆
   local treasureManager = require(ServerStorage:WaitForChild("TreasureManager"))

   local keys = script.Parent
   local keysFolder = keys.Parts
   local keysArray = keysFolder:GetChildren()

   local function partTouched(otherPart, keyPart)
   	local whichCharacter = otherPart.Parent
   	local humanoid = whichCharacter:FindFirstChildWhichIsA("Humanoid")
   	if humanoid then
   		-- Give the player a key and destroy the key part
   		-- =============================================
   		treasureManager.getKey(keyPart, whichCharacter)
   		-- =============================================
   	end
   end
   