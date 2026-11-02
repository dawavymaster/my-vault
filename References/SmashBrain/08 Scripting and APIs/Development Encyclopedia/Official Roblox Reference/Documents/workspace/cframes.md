---
title: CFrames — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/cframes.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/cframes.md
license: CC-BY-4.0 prose; MIT code samples
---

# CFrames

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/cframes.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A [CFrame](../reference/engine/datatypes/CFrame.md), short for **Coordinate Frame**, is a data type used to rotate and position 3D objects. As either an object property or a standalone unit, a [CFrame](../reference/engine/datatypes/CFrame.md) contains global **X**, **Y**, and **Z** coordinates as well as rotation data for each axis. In addition, [CFrames](../reference/engine/datatypes/CFrame.md) contain helpful functions for working with objects in the 3D space.

## Position a CFrame

You can create an empty [CFrame](../reference/engine/datatypes/CFrame.md) at the default position of 
`(0, 0, 0)`
 by using [CFrame.new()](../reference/engine/datatypes/CFrame.md). To position a [CFrame](../reference/engine/datatypes/CFrame.md) at a specific point, provide **X**, **Y**, and **Z** coordinates as arguments to [CFrame.new()](../reference/engine/datatypes/CFrame.md). In the following example, the `redBlock` part's [CFrame](../reference/engine/datatypes/CFrame.md) property changes to `newCFrame`, repositioning it to 
`(-2, 2, 4)`
.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock

-- Create new CFrame
local newCFrame = CFrame.new(-2, 2, 4)

-- Overwrite the red block's current CFrame with the new CFrame
redBlock.CFrame = newCFrame
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Strict-Position-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Strict-Position-B.png)
    
After

  

</GridContainer>

Alternatively, you can provide a new [Vector3](../reference/engine/datatypes/Vector3.md) position to [CFrame.new()](../reference/engine/datatypes/CFrame.md) and achieve the same result:

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock

-- Create new CFrame
local newVector3 = Vector3.new(-2, 2, 4)
local newCFrame = CFrame.new(newVector3)

-- Overwrite the red block's current CFrame with the new CFrame
redBlock.CFrame = newCFrame
```

## Rotate a CFrame

To create a rotated [CFrame](../reference/engine/datatypes/CFrame.md), use the [CFrame.fromEulerAnglesXYZ()](../reference/engine/datatypes/CFrame.md) constructor, providing a rotation angle in radians for the desired axes. The parameters to [CFrame.fromEulerAnglesXYZ()](../reference/engine/datatypes/CFrame.md) are in radians, not degrees; if you prefer degrees, use [math.rad()](../reference/engine/libraries/math.md) to convert degrees to radians. In the following example, the `redBlock` part rotates 45 degrees counterclockwise on its **Y** axis.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock

-- Create new rotated CFrame
local newCFrame = CFrame.fromEulerAnglesXYZ(0, math.rad(45), 0)

-- Overwrite the red block's current CFrame with the new CFrame
redBlock.CFrame = newCFrame
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Strict-Rotation-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Strict-Rotation-B.png)
    
After

  

</GridContainer>

## Face a CFrame toward a point

You can use [CFrame.lookAt()](../reference/engine/datatypes/CFrame.md) to point the front surface of a [CFrame](../reference/engine/datatypes/CFrame.md) at a specific point in the world. The following example positions `redBlock` at 
`(0, 3, 0)`
 and points its front surface, marked by the white circle, at the `blueCube` part.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock
local blueCube = Workspace.BlueCube

redBlock.Position = Vector3.new(0, 3, 0)

-- Point the front surface of the red block at the blue cube
redBlock.CFrame = CFrame.lookAt(redBlock.Position, blueCube.Position)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Front-Face-Pointing-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Front-Face-Pointing-B.png)
    
After

  

</GridContainer>

## Offset a CFrame

To offset an object by a specific number of studs from its current position, add or subtract a [Vector3](../reference/engine/datatypes/Vector3.md) to or from a new [CFrame](../reference/engine/datatypes/CFrame.md) at the object's position. To get a properly-formatted [Vector3](../reference/engine/datatypes/Vector3.md) position of an object to use with [CFrame.new()](../reference/engine/datatypes/CFrame.md), as seen here, its [Position](../reference/engine/classes/BasePart.md) property (`redBlock.Position`) is a convenient shortcut.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock

redBlock.CFrame = CFrame.new(redBlock.Position) + Vector3.new(0, 1.25, 0)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Self-Offset-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Self-Offset-B.png)
    
After

  

</GridContainer>

You can use the same technique to offset an object from the position of another object. In the following example, a [Vector3](../reference/engine/datatypes/Vector3.md) adds to a new [CFrame](../reference/engine/datatypes/CFrame.md) created at the blue cube's position instead of the block's position.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock
local blueCube = Workspace.BlueCube

redBlock.CFrame = CFrame.new(blueCube.Position) + Vector3.new(0, 2, 0)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Other-Part-Offset-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Other-Part-Offset-B.png)
    
After

  

</GridContainer>

## Dynamic CFrame orientation

The [CFrame.new()](../reference/engine/datatypes/CFrame.md) and [CFrame.fromEulerAnglesXYZ()](../reference/engine/datatypes/CFrame.md) constructors reposition or rotate an object at a specific orientation within the world, but you sometimes can't rely on a fixed world position and rotation angle. For example:

- Placing a floating treasure directly in front of a player who may be standing anywhere in the world, facing any direction.
- Making a magical genie appear directly above a player's right shoulder.

In these cases, use [CFrame](../reference/engine/datatypes/CFrame.md) methods instead of their constructors.

### Relative position

The [CFrame:ToWorldSpace()](../reference/engine/datatypes/CFrame.md) function transforms an object's [CFrame](../reference/engine/datatypes/CFrame.md)&nbsp;&mdash; respecting its own local orientation&nbsp;&mdash; to a new **world** orientation. This makes it ideal for offsetting a part relative to itself or another object, regardless of how it's currently positioned/rotated.

In the following example, the `redBlock` part offsets 2 studs relative to the **Y** axis of the blue cube (the green arrow pointing through it) and **not** relative to the global **Y** axis pointing straight up.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock
local blueCube = Workspace.BlueCube

local offsetCFrame = CFrame.new(0, 2, 0)
redBlock.CFrame = blueCube.CFrame:ToWorldSpace(offsetCFrame)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Other-Part-Relative-Position-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Other-Part-Relative-Position-B.png)
    
After

  

</GridContainer>

### Relative rotation

You can also use [CFrame:ToWorldSpace()](../reference/engine/datatypes/CFrame.md) to rotate an object relative to itself. In the following example, the `redBlock` part rotates 70 degrees counterclockwise on its **Y** axis and 20 degrees clockwise on its **Z** axis.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock

local rotatedCFrame = CFrame.fromEulerAnglesXYZ(0, math.rad(70), math.rad(20))
redBlock.CFrame = redBlock.CFrame:ToWorldSpace(rotatedCFrame)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Self-Rotate-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Self-Rotate-B.png)
    
After

  

</GridContainer>

### Face a specific surface toward a point

You can make the front of an object face another object by supplying a [Vector3](../reference/engine/datatypes/Vector3.md) point as the second parameter of [CFrame.new()](../reference/engine/datatypes/CFrame.md). You can also use relative rotation to make any face of the object point toward a [Vector3](../reference/engine/datatypes/Vector3.md) point. The following example performs two consecutive [CFrame](../reference/engine/datatypes/CFrame.md) operations:

1. Point the **front** surface, marked by the white circle, at the target.
2. Rotate the [CFrame](../reference/engine/datatypes/CFrame.md) to make the **top** surface, marked by the black circle, point toward the target.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock
local blueCube = Workspace.BlueCube

-- Point the red block's front surface at the blue cube
redBlock.CFrame = CFrame.lookAt(redBlock.Position, blueCube.Position)

-- Rotate CFrame relative to itself so that top surface (not front) points toward blue cube
local rotatedCFrame = CFrame.fromEulerAnglesXYZ(math.rad(-90), 0, 0)
redBlock.CFrame = redBlock.CFrame:ToWorldSpace(rotatedCFrame)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Top-Face-Pointing-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Top-Face-Pointing-B.png)
    
After

  

</GridContainer>

### Find a point between points

You can use **linear interpolation**, or **lerp**, to position a [CFrame](../reference/engine/datatypes/CFrame.md) between two points. In the following example, the `redBlock` part repositions between the `greenCube` and `cyanCube` parts. The value of `0.7` places it 70% of the distance away from the green cube.

```lua
local Workspace = game:GetService("Workspace")

local redBlock = Workspace.RedBlock
local greenCube = Workspace.GreenCube
local cyanCube = Workspace.CyanCube

redBlock.CFrame = greenCube.CFrame:Lerp(cyanCube.CFrame, 0.7)
```

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Lerp-A.png)
    
Before

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cframes/CFrame-Lerp-B.png)
    
After

  

</GridContainer>

Related: [Subject index](../../Indexes/workspace.md) · [Reference home](../../INDEX.md)
