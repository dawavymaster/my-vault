           -- No object was hit so calculate the position at the end of the ray
           return screenToWorldRay.Origin + directionVector
       end
   end

   local function fireWeapon()
       local mouseLocation = getWorldMousePosition()
   end

   local function toolEquipped()
       tool.Handle.Equip:Play()
   end
   