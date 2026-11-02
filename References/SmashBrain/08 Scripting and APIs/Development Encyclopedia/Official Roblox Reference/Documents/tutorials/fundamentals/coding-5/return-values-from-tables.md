---
title: Return values from tables — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/fundamentals/coding-5/return-values-from-tables.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/fundamentals/coding-5/return-values-from-tables.md
license: CC-BY-4.0 prose; MIT code samples
---

# Return values from tables

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/fundamentals/coding-5/return-values-from-tables.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A common need in many data structures is to return values. This article will cover searching a table using `pairs()` or `ipairs()` for half of any table element, such as the key or value, to find and return the other half.

The example uses an array listing ships waiting to be repaired. `ipairs()` is used to return a ship's place in line.

```lua
local shipToFind = "Void Racer"

-- Ships waiting for repair
local waitingShips = {"Battle Sun", "Void Racer", "The Big Slow"}

-- Get place in line
local function getPlaceInLine(shipName)
	for placeInLine, ship in ipairs(waitingShips) do
		if ship == shipName then
			return placeInLine
		end
	end
end

--Print place in line
local placeInLine = getPlaceInLine(shipToFind)
print("Your place in line is " .. placeInLine)
```

## Dictionary search example

Have you ever searched for a lost pet in house going room by room? On your own code a function to search through a dictionary named house to see which room holds a lost puppy.

1. Copy the dictionary below to act as the house.

   ```lua
   local house = {
   	kitchen = "pile of Junk",
   	livingRoom = "kitten",
   	bedroom1 = "nobody there",
   	bedroom2 = "puppy",
   }
   ```

2. Create a new function called `findPet()` to search the dictionary. Include parameters for what dictionary to search, and what value to search for.
3. Use `pairs()` to iterate through the dictionary. Try coding your own before checking your work in the solution below.

   ```lua
   local function findPet(whereToSearch, searchFor)
   	for place, value in pairs(whereToSearch) do

   	end
   end
   ```

4. As the for loop iterates through the dictionary, use `return` to pass back the room where the pet was found.

   ```lua
   local function findPet(whereToSearch, searchFor)
   	for place, value in pairs(whereToSearch) do
   		if value == searchFor then
   			return place
   		end
   	end
   end
   ```

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
