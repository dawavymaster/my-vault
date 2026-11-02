---
title: "dFdx"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/dFdx.xml"
license: "OPUBL-1.0"
---

# dFdx

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/dFdx.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

dFdx, dFdy — 
 return the partial derivative of an argument with respect to x or y

## Declaration

```c
genType dFdx(genType p);
```

```c
genType dFdy(genType p);
```

```c
genType dFdxCoarse(genType p);
```

```c
genType dFdyCoarse(genType p);
```

```c
genType dFdxFine(genType p);
```

```c
genType dFdyFine(genType p);
```

## Parameters

**p**

Specifies the expression of which to take the partial
 derivative.

## Description

Available only in the fragment shader,
 these functions return the partial derivative of expression
 `p` with respect to the window $x$
 coordinate (for `dFdx*`) and $y$ coordinate
 (for `dFdy*`).

`dFdxFine` and `dFdyFine`
 calculate derivatives using local differencing based on the
 value of `p` for the current fragment and
 its immediate neighbor(s).

`dFdxCoarse` and
 `dFdyCoarse` calculate derivatives using
 local differencing based on the value of
 `p` for the current fragment's neighbors,
 and will possibly, but not necessarily, include the value for
 the current fragment. That is, over a given area, the
 implementation can compute derivatives in fewer unique locations
 than would be allowed for the corresponding
 `dFdxFine` and `dFdyFine`
 functions.

`dFdx` returns either
 `dFdxCoarse` or
 `dFdxFine`. `dFdy` returns
 either `dFdyCoarse` or
 `dFdyFine`. The implementation may choose
 which calculation to perform based upon factors such as
 performance or the value of the API
 `GL_FRAGMENT_SHADER_DERIVATIVE_HINT` hint.

Expressions that imply higher order
 derivatives such as `dFdx(dFdx(n))` have undefined
 results, as do mixed-order derivatives such as
 `dFdx(dFdy(n))`. It is assumed that the expression
 `p` is continuous and therefore,
 expressions evaluated via non-uniform control flow may be
 undefined.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
dFdx | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
dFdy | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
dFdxCoarse, dFdxFine, dFdyCoarse, dFdyFine | - | - | - | - | - | - | - | - | - | - | - | ✔ | ✔
```

## See Also

fwidth,
 glHint

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glHint](glHint.md).
