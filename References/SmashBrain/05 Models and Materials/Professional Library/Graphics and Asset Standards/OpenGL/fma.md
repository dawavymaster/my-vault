---
title: "fma"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/fma.xml"
license: "OPUBL-1.0"
---

# fma

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/fma.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

fma — 
 perform a fused multiply-add operation

## Declaration

```c
genType fma(genType a, genType b, genType c);
```

```c
genDType fma(genDType a, genDType b, genDType c);
```

## Parameters

**a**

Specifies the first multiplicand.

**b**

Specifies the second multiplicand.

**c**

Specifies the value to be added to the result.

## Description

`fma` performs, where possible, a fused multiply-add operation,
 returning `a * b + c`.
 In use cases where the return value is eventually consumed by a variable declared as
 `precise`:

`fma`() is considered a single operation, whereas the
 expression `a * b + c` consumed by a variable declared as `precise`
 is considered two operations.

The precision of `fma`() can differ from the precision
 of the expression `a * b + c`.

`fma`() will be computed with the same precision as any
 other `fma`() consumed by a `precise` variable,
 giving invariant results for the same input values of `a`,
 `b` and `c`.

 Otherwise, in the absence of `precise` consumption, there are no
 special constraints on the number of operations or difference in precision between
 `fma`() and the expression `a * b + c`.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
fma (genType) | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
fma (genDType) | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
