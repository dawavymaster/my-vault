---
title: Finish the project — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/adventure-game-series/finishing-the-project.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/adventure-game-series/finishing-the-project.md
license: CC-BY-4.0 prose; MIT code samples
---

# Finish the project

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/adventure-game-series/finishing-the-project.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Your game is almost ready for others to play! Before sharing, you'll make some small changes to scripts, build out your world a bit more, and then playtest your game.

## Start player variables

While making the game, many variables were set to small values, like the player's starting spaces was 2. While this made it easy to test, this might not be the right number for players in their final game.

Before sharing your game with others, it's important that the variables feel **challenging**, but **fair**. Getting the right numbers for a game will give players a more fun experience.

1. In ServerScriptService > PlayerSetup change the value of `Spaces`. Remember this is how many spaces a player has to hold items before they must sell them. A number between 6-10 is a good starting point, but play-testing for the right amount is best.

   ```lua
   local maxSpaces = Instance.new("IntValue")
   maxSpaces.Name = "Spaces"
   -- 6 as a possible value for a player's bag
   maxSpaces.Value = 6
   ```

2. In SellPart > SellScript, change the value of how much players get for each item. This is the number multiplied by `playerItems.Value`. Try a number between 50 and 200.

   ```lua
   local totalSell = playerItems.Value * 200
   ```

3. In Shop > BuyButton > BuyScript, change the starting values in the variables for `newMaxItems` (recommended 10-15) and `upgradeCost` (recommended 500-1000).

   ```lua
   -- Possible values for a game
   local newMaxItems = 15
   local upgradeCost = 500
   ```

## Add more items

Where you place your items will affect how much fun a player has getting them. Different placements and obstacles to getting items are two ways of making item collection more fun.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/map-crystals.jpg)

## Playtesting and feedback

Each number that a game designer uses for something in their game is an educated guess based on what might be fun. Each part of your game should be challenging, but fair.

Giving a player 10 spaces to start with might sound fun, but you don't really know until you test out the project. Always test to see if it feels fun, and ask friends to play-test it as well. As you play-test, think about these questions.

- Does the player have to walk a lot to find an item or are they too easy to find?
- Does the cost of upgrading feel too easy or too hard?
- Are there any bugs that you didn't notice?

## Expand the game

Although you've finished the course, there are many ways you can continue adding to your game using the skills you've learned:

- Make more than one item for players to collect
- Create different types of upgrades

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
