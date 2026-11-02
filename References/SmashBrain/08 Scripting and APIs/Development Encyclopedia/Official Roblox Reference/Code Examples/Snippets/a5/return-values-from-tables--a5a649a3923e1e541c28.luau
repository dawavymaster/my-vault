   local function findPet(whereToSearch, searchFor)
   	for place, value in pairs(whereToSearch) do
   		if value == searchFor then
   			return place
   		end
   	end
   end
   