---
title: Code a question — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-story-games/coding-a-question.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-story-games/coding-a-question.md
license: CC-BY-4.0 prose; MIT code samples
---

# Code a question

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-story-games/coding-a-question.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Remember how you wrote a sentence for your story, then swapped a word out for a placeholder? It's time to give players a chance to add something to your game.

In the script, the placeholder you made will be a **variable**. In coding, variables are placeholders for information, in this case a word.

You'll start by asking players a question. Then, they'll type in an answer that gets **stored** in the variable.

## Create a variable

Variables have names that tell programmers what they store. In this case, you'll create a variable called `name1` for the placeholder.

1. Click below the dashed lines and type `local name1`.

   ```lua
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
   ```

## Set a variable

Now players need to have a chance to put something inside the placeholder. To change a variable, it needs to be **set** to something using the **=** symbol.

1. After `name1`, make sure to add a space and then type `=`.

   ```lua
   while playing do
     storyMaker:Reset()

     -- Code story between the dashes
     -- =============================================
        local name1 =

     -- =============================================

     -- Add the story variable between the parenthesis below
     storyMaker:Write()
   end
   ```

2. After the equal sign, type `storyMaker:GetInput()`. The code must be typed exactly as is, and capital letters must match.

   ```lua
   while playing do
     storyMaker:Reset()

     -- Code story between the dashes
     -- =============================================
        local name1 = storyMaker:GetInput()

     -- =============================================

     -- Add the story variable between the parenthesis below
     storyMaker:Write()
   end
   ```

## Type a question

Variables can store different types of data including small numbers, true or false values, and strings. **String** type variables are special because they can store whole sentences. It's easy to spot string type variables because they're always in quotation marks "like this".

The question to ask players will be a string variable.

1. In `GetInput()`, click **between** the parentheses. Inside type a question enclosed by quotation marks.

   ```lua
     -- Code story between the dashes
     -- =============================================
        local name1 = storyMaker:GetInput("What is your favorite name?")

     -- =============================================
   end
   ```

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
