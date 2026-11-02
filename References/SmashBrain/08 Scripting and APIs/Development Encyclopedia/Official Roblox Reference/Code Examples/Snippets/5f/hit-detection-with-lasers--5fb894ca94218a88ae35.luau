   local tool = script.Parent

   local MAX_MOUSE_DISTANCE = 1000

   local function getWorldMousePosition()

   end

   local function toolEquipped()
   	tool.Handle.Equip:Play()
   end

   local function toolActivated()
   	tool.Handle.Activate:Play()
   end

   -- Connect events to appropriate functions
   tool.Equipped:Connect(toolEquipped)
   tool.Activated:Connect(toolActivated)
   