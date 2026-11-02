---
title: "VkGpaSessionCreateInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc"
license: "CC-BY-4.0"
---

# VkGpaSessionCreateInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGpaSessionCreateInfoAMD - Structure specifying parameters of a newly created GPA session

## C Specification

The `VkGpaSessionCreateInfoAMD` structure is defined as:

```c
typedef struct VkGpaSessionCreateInfoAMD {
    VkStructureType    sType;
    const void*        pNext;
    VkGpaSessionAMD    secondaryCopySource;
} VkGpaSessionCreateInfoAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `secondaryCopySource` is a `VkGpaSessionAMD` handle whose
    results can be copied into this session.

## Description

When sampling counters inside secondary command buffers, repeated
invocations of the same secondary command buffer cause the previous results
to be overwritten.
To avoid this a GPA session object's memory layout can be cloned for use
with multiple secondary invocations by specifying its handle in
`secondaryCopySource`, allowing the new GPA session object to be the
target of a copy using `vkCmdCopyGpaSessionResultsAMD`.

### Valid Usage
  * 
    `secondaryCopySource` must have been used previously to begin and
    end a session, and it must not have been reset since then

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GPA_SESSION_CREATE_INFO_AMD`
*  `pNext` must be `NULL`
*  If `secondaryCopySource` is not dlink:VK_NULL_HANDLE, `secondaryCopySource` must be a valid `VkGpaSessionAMD` handle

## See Also

reflink:VK_AMD_gpa_interface, `VkGpaSessionAMD`, [VkStructureType](VkStructureType.md), [vkCreateGpaSessionAMD](vkCreateGpaSessionAMD.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGpaSessionCreateInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkCreateGpaSessionAMD](vkCreateGpaSessionAMD.md).
