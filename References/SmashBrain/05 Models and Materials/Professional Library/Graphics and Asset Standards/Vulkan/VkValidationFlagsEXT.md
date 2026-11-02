---
title: "VkValidationFlagsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkValidationFlagsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkValidationFlagsEXT - Specify validation checks to disable for a Vulkan instance

## C Specification

When creating a Vulkan instance for which you wish to disable validation
checks, add a `VkValidationFlagsEXT` structure to the `pNext` chain
of the [VkInstanceCreateInfo](VkInstanceCreateInfo.md) structure, specifying the checks to be
disabled.

```c
typedef struct VkValidationFlagsEXT {
    VkStructureType                sType;
    const void*                    pNext;
    uint32_t                       disabledValidationCheckCount;
    const VkValidationCheckEXT*    pDisabledValidationChecks;
} VkValidationFlagsEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `disabledValidationCheckCount` is the number of checks to disable.
  * `pDisabledValidationChecks` is a pointer to an array of
    `VkValidationCheckEXT` values specifying the validation checks to be
    disabled.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VALIDATION_FLAGS_EXT`
*  `pDisabledValidationChecks` must be a valid pointer to an array of `disabledValidationCheckCount` valid `VkValidationCheckEXT` values
*  `disabledValidationCheckCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)

## See Also

reflink:VK_EXT_validation_flags, [VkStructureType](VkStructureType.md), `VkValidationCheckEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkValidationFlagsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkStructureType](VkStructureType.md).
