---
title: Graph Editor expressions — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: animation/expressions.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/expressions.md
license: CC-BY-4.0 prose; MIT code samples
---

# Graph Editor expressions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/expressions.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

An **expression** is a short Luau-like formula that reads graph parameters and returns a value, such as `math.clamp((MovementSpeed + 0.5) / MaxSpeed, 0, 1)`. Use expressions to drive a node property or a [state machine transition](graph-editor-state-machine.md). Expressions keep parameter transformations and animation decisions in your graph, close to the nodes they drive.

## Prerequisites

Before you create an expression, familiarize yourself with the [Animation Graph Editor](graph-editor.md), including how to [open it and create an animation graph](graph-editor.md#build-a-graph).

## Create an expression

This example uses an expression to drive the **Position** property of an [Blend1DNode](../reference/engine/enums/AnimationNodeType.md). Configure the node with an idle animation at position 0 and a run animation at position 1. The expression converts the character's movement speed into the 0-to-1 range that the node uses to blend between those animations.

1. Add `MovementSpeed` and `MaxSpeed` Number graph parameters.

   [Upstream media: Parameters pane showing MovementSpeed and MaxSpeed Number parameters.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor-expressions/Add-Parameters.png)

2. Drag a connection from the **Position** property pin of the [Blend1DNode](../reference/engine/enums/AnimationNodeType.md) and select **New Expression**.

   [Upstream media: Animated demonstration of creating an Expression node from the Blend1D Position property pin.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor-expressions/Add-Expression-Node.gif)

3. Enter the following expression:

   ```lua
   math.clamp(MovementSpeed / MaxSpeed, 0, 1)
   ```

   [Upstream media: Animated demonstration of entering an expression in an Expression node.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor-expressions/Edit-Expression.gif)

4. Click outside the expression box to refresh it. As `MovementSpeed` rises toward `MaxSpeed`, the [Blend1DNode](../reference/engine/enums/AnimationNodeType.md) receives a value from 0 to 1 and blends from the idle animation to the run animation.

After you load the graph onto an [AnimationTrack](../reference/engine/classes/AnimationTrack.md), update `MovementSpeed` and `MaxSpeed` from your gameplay script with [AnimationTrack:SetParameter](../reference/engine/classes/AnimationTrack.md). The following example uses the [MoveDirection](../reference/engine/classes/Humanoid.md) and [WalkSpeed](../reference/engine/classes/Humanoid.md) properties of a [Humanoid](../reference/engine/classes/Humanoid.md):

```lua title="Script - Drive expression parameters"
game:GetService("RunService").Stepped:Connect(function()
    animationTrack:SetParameter("MovementSpeed", humanoid.MoveDirection.Magnitude * humanoid.WalkSpeed)
    animationTrack:SetParameter("MaxSpeed", humanoid.WalkSpeed)
end)
```

The expression evaluates as the parameter values change. For the parameter workflow, see [API integration](graph-editor.md#api-integration).

## What is supported

Expression support includes arithmetic and comparison operations, logical and conditional expressions, calls to functions in the [math](../reference/engine/libraries/math.md) library, construction and member access for [CFrame](../reference/engine/datatypes/CFrame.md), [Vector2](../reference/engine/datatypes/Vector2.md), [Vector3](../reference/engine/datatypes/Vector3.md), and [Color3](../reference/engine/datatypes/Color3.md) values, and string concatenation. The following sections list the supported syntax and functions.

### Arithmetic and comparisons

Use standard arithmetic and comparison operations, with the usual order of operations. For example, `//` divides and rounds down.

```lua
Speed * 2.0 + Offset
(Health / MaxHealth) * 100
DamageMultiplier ^ 2
Count % 3
10 // 3
Speed < 1
Health >= MaxHealth
```

Comparison operators work with numbers. Use `==` and `~=` to compare numbers, booleans, or strings.

### Logic and short-circuiting

`and`, `or`, and `not` follow Luau truthiness and short-circuit evaluation. Only `false` and `nil` are considered false.

```lua
IsGrounded and GroundSpeed or AirSpeed
not IsDisabled
```

### If-then-else expressions

Use Luau's conditional expression form to branch within a single expression:

```lua
if Speed > 10 then "sprint" elseif Speed > 2 then "run" else "idle"
```

### Math library

Use the [math](../reference/engine/libraries/math.md) library. Graph expressions don't yet support [math.frexp()](../reference/engine/libraries/math.md), [math.noise()](../reference/engine/libraries/math.md), or [math.randomseed()](../reference/engine/libraries/math.md). [math.modf()](../reference/engine/libraries/math.md) currently returns only the integer portion.

```lua
math.clamp(Speed / MaxSpeed, 0, 1)
math.sin(Time * 2 * math.pi)
math.atan2(Direction.Y, Direction.X)
math.max(A, B, C)
```

### Vector construction and member access

Construct [Vector2](../reference/engine/datatypes/Vector2.md) and [Vector3](../reference/engine/datatypes/Vector3.md) values, perform vector arithmetic, and access vector members such as `Magnitude` and `Unit`.

```lua
Vector3.new(math.cos(Time), math.sin(Time), 0)
Vector2.new(InputX, InputY)
MoveDirection.Magnitude * 2.0
Position.X + Offset
Vector3.zero
```

### Color3 construction and member access

Construct [Color3](../reference/engine/datatypes/Color3.md) values and access their color channels.

```lua
Color3.fromRGB(255, 128, 0)
Color.R
```

### CFrame construction, member access, and operations

Construct [CFrame](../reference/engine/datatypes/CFrame.md) values, access CFrame members, and combine them with CFrames or [Vector3](../reference/engine/datatypes/Vector3.md) values.

```lua
CFrame.new(Position, LookAtPosition)
CFrame.Angles(RotationX, RotationY, RotationZ)
CFrame.identity
Transform.LookVector
Transform.Position + Vector3.new(0, 1, 0)
```

### String concatenation

Use `..` to concatenate two strings:

```lua
"state_" .. CurrentState
```

### Local variables and multi-line expressions

Use a multi-line expression to break a formula into named steps. A multi-line expression supports `local` declarations, `return`, `if`/`elseif`/`else`, and standalone expressions. Inside an `if` or `else` body, use only `return` or a standalone expression; nested `if` statements and local declarations aren't supported.

```lua
local normalizedSpeed = Speed / MaxSpeed
local eased = math.clamp(normalizedSpeed, 0, 1)
return eased
```

Related: [Subject index](../../Indexes/animation.md) · [Reference home](../../INDEX.md)
