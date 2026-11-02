   ------------------ Module Functions
   function TreasureManager.canOpenChest(whichCharacter)

   end

   function TreasureManager.getKey(keyPart, whichCharacter)
   	local playerKeys = getPlayerKeys(whichCharacter)
   	playerKeys.Value = playerKeys.Value + keyDrop
   	keyPart:Destroy()
   end
   