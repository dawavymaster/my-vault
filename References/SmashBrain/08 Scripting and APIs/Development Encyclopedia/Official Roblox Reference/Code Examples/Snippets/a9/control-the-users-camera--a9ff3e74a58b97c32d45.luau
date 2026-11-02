   local Players = game:GetService("Players")

   local player = Players.LocalPlayer

   local HEIGHT_OFFSET = 2

   local function updateCamera()
       local character = player.Character
       if character then
           local root = character:FindFirstChild("HumanoidRootPart")
           if root then
               local rootPosition = root.Position + Vector3.new(0, HEIGHT_OFFSET, 0)
           end
       end
   end
   