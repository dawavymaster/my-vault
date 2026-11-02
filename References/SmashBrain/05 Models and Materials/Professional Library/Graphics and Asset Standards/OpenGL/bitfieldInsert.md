---
title: "bitfieldInsert"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/bitfieldInsert.xml"
license: "OPUBL-1.0"
---

# bitfieldInsert

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/bitfieldInsert.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

bitfieldInsert — 
 insert a range of bits into an integer

## Declaration

```c
genIType bitfieldInsert(genIType base, genIType insert, int offset, int bits);
```

```c
genUType bitfieldInsert(genUType base, genUType insert, int offset, int bits);
```

## Parameters

**base**

Specifies the integer into which to insert `insert`.

**insert**

Specifies the value of the bits to insert.

**offset**

Specifies the index of the first bit to insert.

**bits**

Specifies the number of bits to insert.

## Description

`bitfieldInsert` inserts the `bits` least significant bits of `insert`
 into `base` at offset `offset`. The returned value will have bits
 [`offset`, `offset` + `bits` + 1] taken from [0, `bits` - 1]
 of `insert` and all other bits taken directly from the corresponding bits of `base`. If
 `bits` is zero, the result will simply be the original value of `base`. The result will
 be undefined if `offset` or `bits` is negative, or if the sum of `offset`
 and `bits` is greater than the number of bits used to store the operand.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
bitfieldInsert | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

bitfieldExtract

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [bitfieldExtract](bitfieldExtract.md).
