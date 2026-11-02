   -- GLOBAL VARIABLES
   local storyMaker = require(script:WaitForChild("StoryMaker"))

   -- Code controlling the game
   local playing = true

   while playing do
     storyMaker:Reset()

     -- Code story between the dashes
     -- =============================================
        local name1

     -- =============================================

     -- Add the story variable between the parenthesis below
     storyMaker:Write()

     -- Play again?
     playing = storyMaker:PlayAgain()
   end
   