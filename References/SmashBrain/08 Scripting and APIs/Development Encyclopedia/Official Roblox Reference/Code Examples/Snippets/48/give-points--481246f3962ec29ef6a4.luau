   local particle = Instance.new("ParticleEmitter")
   particle.Color = ColorSequence.new(currentColor)

   local playerCharacter = player.Character
   particle.Parent = playerCharacter:WaitForChild("Head")
   