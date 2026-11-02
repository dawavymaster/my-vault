---
title: Color3 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Color3.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Color3.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Color3

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Color3.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A color value comprised of red, green, and blue components.


The [Color3](Color3.md) data type describes a color using red, green, and blue
components in the range of 0 to 1. Unlike the [BrickColor](BrickColor.md) data type
which describes named colors, [Color3](Color3.md) is used for precise coloring
of objects on screen through properties like [BasePart.Color](../classes/BasePart.md) and
[GuiObject.BackgroundColor3](../classes/GuiObject.md).


## Constructors

### Color3.new

Returns a [Color3](Color3.md) with the given red, green, and blue values.


Returns a [Color3](Color3.md) with the given red, green, and blue values.
The parameters should be within the range of 0 to 1.

```lua
local red = Color3.new(1, 0, 0)
local green = Color3.new(0, 1, 0)
local blue = Color3.new(0, 0, 1)
```


**Parameters**

- red (`number`): The red component of the color, from 0 to 1.


- green (`number`): The green component of the color, from 0 to 1.


- blue (`number`): The blue component of the color, from 0 to 1.


### Color3.fromRGB

Returns a [Color3](Color3.md) from given components within the range of 0
to 255.


Creates a [Color3](Color3.md) with the given red, green, and blue
components. Unlike most other [Color3](Color3.md) functions, the parameters
for this function should be within the range of 0 to 255.

```lua
local red = Color3.fromRGB(255, 0, 0)
local green = Color3.fromRGB(0, 255, 0)
local blue = Color3.fromRGB(0, 0, 255)
```


**Parameters**

- red (`number`): The red component of the color, from 0 to 255.


- green (`number`): The green component of the color, from 0 to 255.


- blue (`number`): The blue component of the color, from 0 to 255.


### Color3.fromHSV

Returns a [Color3](Color3.md) from the given hue, saturation, and value
components.


Creates a [Color3](Color3.md) with the given hue, saturation, and value. The
parameters should be within the range of 0 to 1.

```lua
local red = Color3.fromHSV(1, 1, 1)
local green = Color3.fromHSV(0.3333333, 1, 1)
local white = Color3.fromHSV(0, 0, 1)
```


**Parameters**

- hue (`number`): The hue of the color, from 0 to 1.


- saturation (`number`): The saturation of the color, from 0 to 1.


- value (`number`): The value (brightness) of the color, from 0 to 1.


### Color3.fromHex

Returns a [Color3](Color3.md) from a given hex value.


Returns a new [Color3](Color3.md) from a six- or three-character hexadecimal
format, case insensitive. A preceding hashtag (`#`) is ignored, if
present. This function interprets the given string as a typical web hex
color in the format `RRGGBB` or `RGB` (shorthand for `RRGGBB`). For
example, `#FFAA00` produces an orange color and is the same as `#FA0`.

```lua
local red = Color3.fromHex("FF0000")
local magenta = Color3.fromHex("ec008c")
local black = Color3.fromHex("000")
local white = Color3.fromHex("#FFF")
```


**Parameters**

- hex (`string`): A three- or six-character hexadecimal color string, optionally
prefixed with `#`.


## Properties

### Color3.R

The red value of the color.


The red value of the color.


**Type:** number

### Color3.G

The green value of the color.


The green value of the color.


**Type:** number

### Color3.B

The blue value of the color.


The blue value of the color.


**Type:** number

## Methods

### Color3:Lerp

Returns a [Color3](Color3.md) interpolated between two colors.


Returns a [Color3](Color3.md) interpolated between two colors. The `alpha`
value should be within the range of 0 to 1.

```lua
local white = Color3.new(1, 1, 1)
local black = Color3.new(0, 0, 0)

local gray10 = white:Lerp(black, 0.1)
print(gray10)  --> 0.9, 0.9, 0.9

local gray50 = white:Lerp(black, 0.5)
print(gray50)  --> 0.5, 0.5, 0.5

local gray85 = white:Lerp(black, 0.85)
print(gray85)  --> 0.15, 0.15, 0.15
```


**Parameters**

- color (`Color3`): The color to interpolate toward.


- alpha (`number`): An interpolation value between 0 and 1, where 0 returns this color and
1 returns the target color.


**Returns**

- result (`Color3`): 

### Color3:ToHSV

Returns the hue, saturation, and value of a [Color3](Color3.md).


Returns the hue, saturation, and value of a [Color3](Color3.md). This
function is the inverse operation of the [Color3.fromHSV()](Color3.md)
constructor.

```lua
local red = Color3.fromRGB(255, 0, 0)
local green = Color3.fromRGB(0, 255, 0)

local redH, redS, redV = red:ToHSV()
print(redH, redS, redV)  --> 1 1 1

local greenH, greenS, greenV = green:ToHSV()
print(greenH, greenS, greenV)  --> 0.3333333 1 1
```


**Returns**

- result (`number`): 

- result (`number`): 

- result (`number`): 

### Color3:ToHex

Returns the hex code of a [Color3](Color3.md).


Converts the color to a six-character hexadecimal string representing the
color in the format `RRGGBB`. It is not prefixed with an octothorpe (`#`).

The returned string can be provided to [Color3.fromHex()](Color3.md) to
produce the original color.

```lua
local red = Color3.fromRGB(255, 0, 0)
local magenta = Color3.fromRGB(236, 0, 140)

local redHex = red:ToHex()
print(redHex)  --> ff0000

local magentaHex = magenta:ToHex()
print(magentaHex)  --> ec008c
```


**Returns**

- result (`string`): 

## Functions

### Color3.toHSV

Returns the hue, saturation, and value of a [Color3](Color3.md).


Returns the hue, saturation, and value of a [Color3](Color3.md). This
function is the inverse operation of the [Color3.fromHSV()](Color3.md)
constructor.


**Parameters**

- color (`Color3`): The Color3 to convert to HSV.


**Returns**

- result (`number`): 

- result (`number`): 

- result (`number`): 

**Deprecation Message:** This function is functionally equivalent to `Datatype.Color3:ToHSV()`.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#color3) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
