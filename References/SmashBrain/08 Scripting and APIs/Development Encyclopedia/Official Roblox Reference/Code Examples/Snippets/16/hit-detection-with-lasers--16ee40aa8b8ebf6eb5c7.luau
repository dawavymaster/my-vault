   local function fireWeapon()
   	local mouseLocation = getWorldMousePosition()

   	-- Calculate a normalized direction vector and multiply by laser distance
   	local targetDirection = (mouseLocation - tool.Handle.Position).Unit
   end
   