---
title: "packUnorm"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/packUnorm.xml"
license: "OPUBL-1.0"
---

# packUnorm

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/packUnorm.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

packUnorm — 
 pack floating-point values into an unsigned integer

## Declaration

```c
uint packUnorm2x16(vec2 v);
```

```c
uint packSnorm2x16(vec2 v);
```

```c
uint packUnorm4x8(vec4 v);
```

```c
uint packSnorm4x8(vec4 v);
```

## Parameters

**v**

Specifies a vector of values to be packed into an unsigned integer.

## Description

`packUnorm2x16`, `packSnorm2x16`, `packUnorm4x8` and `packSnorm4x8` convert
 each component of the normalized floating-point value `v` into 8- or 16-bit integer
 values and then packs the results into a 32-bit unsigned integer.

The conversion for component `c` of `v` to fixed-point is
 performed as follows:

`packUnorm2x16`: ``round`(`clamp`(`c`, 0.0, 1.0) * 65535.0)`

`packSnorm2x16`: ``round`(`clamp`(`c`, -1.0, 1.0) * 32767.0)`

`packUnorm4x8`: ``round`(`clamp`(`c`, 0.0, 1.0) * 255.0)`

`packSnorm4x8`: ``round`(`clamp`(`c`, -1.0, 1.0) * 127.0)`

The first component of the vector will be written to the least significant bits of the output;
 the last component will be written to the most significant bits.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
packUnorm2x16 | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
packSnorm2x16 | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔
packUnorm4x8 | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
packSnorm4x8 | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

`unpackUnorm2x16`,
 `unpackSnorm2x16`,
 `unpackUnorm4x8`,
 `unpackSnorm4x8`

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
