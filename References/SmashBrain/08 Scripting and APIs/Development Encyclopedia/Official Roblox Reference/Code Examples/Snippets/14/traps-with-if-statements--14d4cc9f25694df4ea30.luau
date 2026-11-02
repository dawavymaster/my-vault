   local trapPart = script.Parent

   local function onTouch(otherPart)
      -- Finds otherPart's parent object
     local character = otherPart.Parent

   end

   trapPart.Touched:Connect(onTouch)

   