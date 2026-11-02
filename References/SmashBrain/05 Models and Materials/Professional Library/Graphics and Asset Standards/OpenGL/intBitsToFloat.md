---
title: "intBitsToFloat"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/intBitsToFloat.xml"
license: "OPUBL-1.0"
---

# intBitsToFloat

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/intBitsToFloat.xml). Copyright Copyright 2011-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

intBitsToFloat — 
 uintBitsToFloat — 
 produce a floating point using an encoding supplied as an integer

## Declaration

```c
genType intBitsToFloat(genIType x);
```

```c
genType uintBitsToFloat(genUType x);
```

## Parameters

**x**

Specifies the bit encoding to return as a floating point value.

## Description

`intBitsToFloat` and `uintBitsToFloat` return the encoding
 passed in parameter `x` as a highp floating-point value. If the encoding of
 a NaN is passed in `x`, it will not signal and the resulting value will
 be undefined. If the encoding of a floating point infinity is passed in parameter `x`,
 the resulting floating-point value is the corresponding (positive or negative) floating
 point infinity. For lowp and mediump, the value is first converted to the corresponding signed or
 unsigned highp integer and then reinterpreted as a highp floating point value as before.

## Version Support

```text
 | OpenGL ES Shading Language Version
Function Name | 1.00 | 3.00 | 3.10 | 3.20
intBitsToFloat | - | ✔ | ✔ | ✔
uintBitsToFloat | - | ✔ | ✔ | ✔
```

## See Also

floatBitsToInt,
 floatBitsToUint,
 isnan,
 isinf

## Copyright

Copyright 2011-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
