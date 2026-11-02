   local function removePlayerWeapon(whichPlayer)
     -- Check to see if a player exist in case they disconnected or left.
     if whichPlayer then
       local character = whichPlayer.Character

       -- If the player has it currently on their character
       local weapon = character:FindFirstChild("Weapon")

       if weapon then
         weapon:Destroy()
       end

       -- If the player has the weapon in their backpack
       local backpackWeapon = whichPlayer.Backpack:FindFirstChild("Weapon")

       if backpackWeapon then
         backpackWeapon:Destroy()
       end
     else
       print("No player to remove weapon")
     end
   end
   