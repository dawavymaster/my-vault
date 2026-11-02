---
title: "mix"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/mix.xml"
license: "OPUBL-1.0"
---

# mix

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/mix.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

mix — 
 linearly interpolate between two values

## Declaration

```c
genType mix(genType x, genType y, genType a);
```

```c
genType mix(genType x, genType y, float a);
```

```c
genDType mix(genDType x, genDType y, genDType a);
```

```c
genDType mix(genDType x, genDType y, double a);
```

```c
genType mix(genType x, genType y, genBType a);
```

```c
genDType mix(genDType x, genDType y, genBType a);
```

```c
genIType mix(genIType x, genIType y, genBType a);
```

```c
genUType mix(genUType x, genUType y, genBType a);
```

```c
genBType mix(genBType x, genBType y, genBType a);
```

## Parameters

**x**

Specify the start of the range in which to interpolate.

**y**

Specify the end of the range in which to interpolate.

**a**

Specify the value to use to interpolate between `x` and `y`.

## Description

`mix` performs a linear interpolation between
 `x` and `y` using
 `a` to weight between them. The return
 value is computed as $x \times (1 - a) + y \times a$.

The variants of `mix` where
 `a` is `genBType` select
 which vector each returned component comes from. For a component
 of `a` that is false, the corresponding
 component of `x` is returned. For a
 component of `a` that is true, the
 corresponding component of `y` is returned.
 Components of `x` and
 `y` that are not selected are allowed to be
 invalid floating-point values and will have no effect on the
 results.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
mix(genType) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
mix(genDType) | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
mix(genIType), mix(genUType), mix(genBType) | - | - | - | - | - | - | - | - | - | - | - | ✔ | ✔
```

## See Also

min,
 max

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
