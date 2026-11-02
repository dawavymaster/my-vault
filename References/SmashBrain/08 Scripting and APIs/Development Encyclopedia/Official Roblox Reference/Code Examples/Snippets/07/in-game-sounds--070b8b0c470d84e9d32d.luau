   local pickupObjects = workspace.Collectables.Objects
   local objectsArray = pickupObjects:GetChildren()

   local SoundService = game:GetService("SoundService")
   local feedbackSound = SoundService:FindFirstChild("FeedbackSound")

   local function partTouched(otherPart, objectPart)
   