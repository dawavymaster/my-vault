   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")
      local food1 = storyMaker:GetInput("What do you like to eat?")

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! \n\n\n" .. "Every morning, the wizard loves eating a giant bowl of honey roasted " .. food1 .. ". ") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   