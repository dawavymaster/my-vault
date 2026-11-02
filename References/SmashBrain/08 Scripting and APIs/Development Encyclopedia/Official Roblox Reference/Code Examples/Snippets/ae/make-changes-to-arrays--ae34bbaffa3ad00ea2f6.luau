   local function findValue(whichArray, itemName)
   	for currentIndex = 1, #whichArray do
   		if whichArray[currentIndex] == itemName then
   			--Sends the value of currentIndex back
   			return currentIndex
   		end
   	end
   end

   local valueFound = findValue(playerItems, "Bread")

   print("The value is at index " .. valueFound)
   