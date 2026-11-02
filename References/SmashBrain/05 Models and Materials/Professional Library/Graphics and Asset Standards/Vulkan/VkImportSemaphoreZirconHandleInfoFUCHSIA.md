---
title: "VkImportSemaphoreZirconHandleInfoFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkImportSemaphoreZirconHandleInfoFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportSemaphoreZirconHandleInfoFUCHSIA - Structure specifying Zircon event handle to import to a semaphore

## C Specification

The `VkImportSemaphoreZirconHandleInfoFUCHSIA` structure is defined as:

```c
typedef struct VkImportSemaphoreZirconHandleInfoFUCHSIA {
    VkStructureType                          sType;
    const void*                              pNext;
    VkSemaphore                              semaphore;
    VkSemaphoreImportFlags                   flags;
    VkExternalSemaphoreHandleTypeFlagBits    handleType;
    zx_handle_t                              zirconHandle;
} VkImportSemaphoreZirconHandleInfoFUCHSIA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `semaphore` is the semaphore into which the payload will be
    imported.
  * `flags` is a bitmask of `VkSemaphoreImportFlagBits` specifying
    additional parameters for the semaphore payload import operation.
  * `handleType` is a [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) value
    specifying the type of `zirconHandle`.
  * `zirconHandle` is the external handle to import.

## Description

The handle types supported by `handleType` are:

### Handle Types Supported by `VkImportSemaphoreZirconHandleInfoFUCHSIA`
```text
| Handle Type                                               | Transference | Permanence Supported
| `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_ZIRCON_EVENT_BIT_FUCHSIA`   | Reference         | Temporary,Permanent
```

### Valid Usage
  * 
    `handleType` must be a value included in the
    [Handle Types Supported
    by `VkImportSemaphoreZirconHandleInfoFUCHSIA`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphore-handletypes-fuchsia) table
  * 
    `zirconHandle` must obey any requirements listed for
    `handleType` in [external semaphore handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-semaphore-handle-types-compatibility)
  * 
    `zirconHandle` must have `ZX_RIGHTS_BASIC` and
    `ZX_RIGHTS_SIGNAL` rights
  * 
    The [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md)::`semaphoreType` field must not
    be `VK_SEMAPHORE_TYPE_TIMELINE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_SEMAPHORE_ZIRCON_HANDLE_INFO_FUCHSIA`
*  `pNext` must be `NULL`
*  `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSemaphoreImportFlagBits` values
*  `handleType` must be a valid [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) value

### {externsynctitle}
* {externsyncprefix} `semaphore` must be externally synchronized

## See Also

reflink:VK_FUCHSIA_external_semaphore, [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), tlink:VkSemaphoreImportFlags, [VkStructureType](VkStructureType.md), [vkImportSemaphoreZirconHandleFUCHSIA](vkImportSemaphoreZirconHandleFUCHSIA.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportSemaphoreZirconHandleInfoFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md), [VkStructureType](VkStructureType.md), [vkImportSemaphoreZirconHandleFUCHSIA](vkImportSemaphoreZirconHandleFUCHSIA.md).
