   local function getWorldMousePosition()
       local mouseLocation = UserInputService:GetMouseLocation()

       -- Create a ray from the 2D mouseLocation
       local screenToWorldRay = workspace.CurrentCamera:ViewportPointToRay(mouseLocation.X, mouseLocation.Y)

       -- The unit direction vector of the ray multiplied by a maximum distance
       local directionVector = screenToWorldRay.Direction * MAX_MOUSE_DISTANCE

       -- Raycast from the ray's origin towards its direction
       local raycastResult = workspace:Raycast(screenToWorldRay.Origin, directionVector)
   