   local function sortGarbage(trash,recyclable)
       local sparkle = Instance.new("ParticleEmitter")

       -- Destroy the trash and make recyclables shiny
       trash:Destroy()
       sparkle.Parent = recyclable
   end

   sortGarbage()
   