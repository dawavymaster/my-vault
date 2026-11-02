---
title: "vkResetQueryPool"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkResetQueryPool

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkResetQueryPool - Reset queries in a query pool

## C Specification

To reset a range of queries in a query pool on the host, call:

```c
void vkResetQueryPool(
    VkDevice                                    device,
    VkQueryPool                                 queryPool,
    uint32_t                                    firstQuery,
    uint32_t                                    queryCount);
```

```c
void vkResetQueryPoolEXT(
    VkDevice                                    device,
    VkQueryPool                                 queryPool,
    uint32_t                                    firstQuery,
    uint32_t                                    queryCount);
```

## Parameters

  * `device` is the logical device that owns the query pool.
  * `queryPool` is the handle of the query pool managing the queries
    being reset.
  * `firstQuery` is the initial query index to reset.
  * `queryCount` is the number of queries to reset.

## Description

This command sets the status of query indices $[`firstQuery`,
`firstQuery` {plus} `queryCount` - 1]$ to unavailable.

If `queryPool` is `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` this command
sets the status of query indices $[`firstQuery`, `firstQuery`
{plus} `queryCount` - 1]$ to unavailable for each pass.

### Valid Usage

  * 
    `firstQuery` must be less than the number of queries in
    `queryPool`
  * 
    The sum of `firstQuery` and `queryCount` must be less than or
    equal to the number of queries in `queryPool`

  * 
    The [`hostQueryReset`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-hostQueryReset) feature must be
    enabled
  * 
    Submitted commands that refer to the range specified by `firstQuery`
    and `queryCount` in `queryPool` must have completed execution
  * 
    The range of queries specified by `firstQuery` and `queryCount`
    in `queryPool` must not be in use by calls to
    [vkGetQueryPoolResults](vkGetQueryPoolResults.md) or `vkResetQueryPool` in other threads

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `queryPool` must be a valid `VkQueryPool` handle
*  `queryPool` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_EXT_host_query_reset, reflink:VK_VERSION_1_2, `VkDevice`, `VkQueryPool`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkResetQueryPool).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkGetQueryPoolResults](vkGetQueryPoolResults.md).
