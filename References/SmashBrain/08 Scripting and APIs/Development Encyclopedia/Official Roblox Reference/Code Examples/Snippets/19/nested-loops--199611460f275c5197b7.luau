   local numberOfBatches = 7
   local partsPerBatch = 5
   local partsMade = 0

   -- Makes a single cube
   local function createPart()
     local part = Instance.new("Part")
     part.Size = Vector3.new(2, 2, 2)
     part.CFrame = CFrame.new(20, 0, 20)
     part.Color = currentColor
     part.Parent = workspace
   end

   -- Outer loop
   for partBatch = 1, numberOfBatches do
     print("Top outer loop: part batch " .. partBatch)
     currentColor = Color3.fromRGB(math.random(0, 255), math.random(0, 255), math.random(0, 255))

     -- Inner loop
     for partNumber = 1, partsPerBatch do
       createPart()
       print("Inner loop: part " .. partNumber)
       partsMade += 1
       task.wait(0.5)
     end

     print("Bottom outer loop: " .. partsMade .. " parts made so far.")

     task.wait(2)
   end
   