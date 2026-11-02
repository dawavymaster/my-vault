   local Workspace = game:GetService("Workspace")

   -- Objects to use as arguments
   local cementBlock = Workspace.CementBlock
   local glassBottle = Workspace.GlassBottle

   --Destroys trash and cleans up recyclables
   local function sortGarbage(trash,recyclable)
       local sparkle = Instance.new("ParticleEmitter")

       trash:Destroy()
       sparkle.Parent = recyclable
   end

   -- Pass in the arguments
   sortGarbage(cementBlock, glassBottle)

   