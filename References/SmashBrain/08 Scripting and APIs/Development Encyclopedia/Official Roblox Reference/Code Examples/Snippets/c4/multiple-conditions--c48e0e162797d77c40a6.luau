   local function finish()
      print("touched the finish line")
   end

   local function partTouched(otherPart)
      local character = otherPart.Parent
      local humanoid = character:FindFirstChildWhichIsA("Humanoid")
      if humanoid then
         finish()
      end

   end

   finishLine.Touched:Connect(partTouched)
   