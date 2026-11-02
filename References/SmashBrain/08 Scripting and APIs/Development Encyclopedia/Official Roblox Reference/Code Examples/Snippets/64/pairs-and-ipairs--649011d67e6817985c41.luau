   -- Customer's soup
   local selectedIngredients = {}

   -- Adds customer's choices to their soup
   for menuChoice, value in pairs(menu) do
   	if value then
   		table.insert(selectedIngredients, menuChoice)
   	end
   end
   