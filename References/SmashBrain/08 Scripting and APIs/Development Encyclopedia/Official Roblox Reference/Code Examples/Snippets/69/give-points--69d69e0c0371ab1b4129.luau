   -- Destroy part
   pointPart:Destroy()

   -- Create particles
   local particle = Instance.new("ParticleEmitter")
   particle.Color = ColorSequence.new(currentColor)
   