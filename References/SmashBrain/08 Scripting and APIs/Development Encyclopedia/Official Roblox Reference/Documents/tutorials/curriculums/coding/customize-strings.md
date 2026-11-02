---
title: Customize strings — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/coding/customize-strings.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/coding/customize-strings.md
license: CC-BY-4.0 prose; MIT code samples
---

# Customize strings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/coding/customize-strings.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

With the first sentence of your story done and working in Studio, it's time to customize your string with punctuation and line breaks. Once you are happy with how it looks and reads to players, you can add more sentences and finish the rest of your story.

## Add punctuation

When you playtest your game, your first sentence doesn't include any punctuation to let players know the sentence is complete. To fix this, you can add another string using the same process of concatenation to connect your words with your punctuation.

To add punctuation:

1. On the same line as the **story** variable, type two periods.
1. Add another string with a punctuation mark, such as a period or exclamation point, then an extra space so your next sentence doesn't start immediately after the punctuation mark.

   ```lua
   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! ") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   ```

## Add line breaks

A line break moves the cursor to the next line of text. This is helpful when you want every sentence to start from the left-side of the page, and enhance your story's readability in the giant book.

To add a line break:

1. On the same line as the **story** variable, type `\n`.

   ```lua
   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! \n") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   ```

1. <Chip label="OPTIONAL" size="small" variant="outlined" /> You can add more than one line break by adding as many `\n` as you need. For example, the following code sample adds in three line breaks.

   ```lua
   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! \n\n\n") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   ```

## Add more sentences

Now that your first sentence includes punctation and any applicable line breaks, you can add more sentences to your story and ask players more questions for your placeholder words.

To add more sentences:

1. Under your first variable, create a new variable for your second placeholder and ask a question related to what type of placeholder word it is. For example:

   ```lua
   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")
      local food1

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! \n\n\n") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   ```

1. Using the same process as your first variable, set the variable and use the provided `storyMaker:GetInput()` method that displays your questions in the giant book. For example:

   ```lua
   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")
      local food1 = storyMaker:GetInput("What do you like to eat?")

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! \n\n\n") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   ```

1. Combine the first string of the story with the player's answer using `..`.
   1. On the same line as the **story** variable, add two periods.
   1. Add a space, then type the name of the variable that stores the player's second answer.
   1. Add two more periods, then finish the sentence with a punctuation mark.

   ```lua
   -- =============================================
      local name1 = storyMaker:GetInput("What is your favorite name?")
      local food1 = storyMaker:GetInput("What do you like to eat?")

      local story = ("In a tree on a hill lives the great wizard " .. name1 .. "! \n\n\n" .. "Every morning, the wizard loves eating a giant bowl of honey roasted " .. food1 .. ". ") 
   -- =============================================

   -- =============================================
   storyMaker:Write(story)
   ```

1. Repeat this process for your entire story, then playtest your game using the steps from the previous chapter to make sure your code works properly.

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
