   local function getWorldMousePosition()
   	local mouseLocation = UserInputService:GetMouseLocation()

   	-- Create a ray from the 2D mouse location
   	local screenToWorldRay = workspace.CurrentCamera:ViewportPointToRay(mouseLocation.X, mouseLocation.Y)
   end
   