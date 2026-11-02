---
title: "VkRenderingAttachmentInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderingAttachmentInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderingAttachmentInfo - Structure specifying attachment information

## C Specification

The `VkRenderingAttachmentInfo` structure is defined as:

```c
typedef struct VkRenderingAttachmentInfo {
    VkStructureType          sType;
    const void*              pNext;
    VkImageView              imageView;
    VkImageLayout            imageLayout;
    VkResolveModeFlagBits    resolveMode;
    VkImageView              resolveImageView;
    VkImageLayout            resolveImageLayout;
    VkAttachmentLoadOp       loadOp;
    VkAttachmentStoreOp      storeOp;
    VkClearValue             clearValue;
} VkRenderingAttachmentInfo;
```

```c
typedef VkRenderingAttachmentInfo VkRenderingAttachmentInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `imageView` is the image view that will be used for rendering.
  * `imageLayout` is the layout that `imageView` will be in during
    rendering.
  * `resolveMode` is a [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value defining how
    data written to `imageView` will be resolved into
    `resolveImageView`.
  * `resolveImageView` is an image view used to write resolved data at
    the end of rendering.
  * `resolveImageLayout` is the layout that `resolveImageView` will
    be in during rendering.
  * `loadOp` is a [VkAttachmentLoadOp](VkAttachmentLoadOp.md) value defining the
    [load operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations) for the attachment.
  * `storeOp` is a [VkAttachmentStoreOp](VkAttachmentStoreOp.md) value defining the
    [store operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations) for the attachment.
  * `clearValue` is a `VkClearValue` structure defining values used
    to clear `imageView` when `loadOp` is
    `VK_ATTACHMENT_LOAD_OP_CLEAR`.

## Description

Values in `imageView` are loaded and stored according to the values of
`loadOp` and `storeOp`, within the render area
for each device
specified in [VkRenderingInfo](VkRenderingInfo.md).
If `imageView` is dlink:VK_NULL_HANDLE,
and `resolveMode` is not
`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
other members of this structure are ignored; writes to this attachment will
be discarded, and no [load](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations),
[store](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations), or [multisample resolve](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations) operations will be performed.

If `resolveMode` is `VK_RESOLVE_MODE_NONE`, then
`resolveImageView` is ignored.
If `resolveMode` is not `VK_RESOLVE_MODE_NONE`,
[multisampled rendering to
single-sampled attachments](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#multisampled-render-to-single-sampled) is enabled, and `imageView` has a sample
count of `VK_SAMPLE_COUNT_1_BIT`, `resolveImageView` must be
dlink:VK_NULL_HANDLE.
Otherwise,
`resolveImageView` must not be dlink:VK_NULL_HANDLE.

If `resolveMode` is not `VK_RESOLVE_MODE_NONE`, a
[render pass multisample resolve operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations)
is defined for the attachment subresource.
If `resolveMode` is
`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, and the
[`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) limit is `VK_TRUE`,
values are only undefined: once [load
operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations) have completed.

The contents of a resolve attachment within the render area become
undefined: at the time [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) is called if all of
the following conditions are true:

  * `VK_RENDERING_CUSTOM_RESOLVE_BIT_EXT` is set.
  * The attachment sets `resolveMode` to
    `VK_RESOLVE_MODE_CUSTOM_BIT_EXT`.

This affects color, depth, and stencil attachments.
In addition, there is an implicit [store
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations) of `VK_ATTACHMENT_STORE_OP_STORE` for these attachments.

**NOTE**
The resolve mode and store operation are independent; it is valid to write
both resolved and unresolved values, and equally valid to discard the
unresolved values while writing the resolved ones.

Store and resolve operations are only performed at the end of a render pass
instance that does not specify the `VK_RENDERING_SUSPENDING_BIT_KHR`
flag.
If the `VK_RENDERING_CUSTOM_RESOLVE_BIT_EXT` is specified and an
attachment uses the `VK_RESOLVE_MODE_CUSTOM_BIT_EXT` resolve mode, the
resolve attachment will only be written by draws recorded following a call
to [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md).

Load operations are only performed at the beginning of a render pass
instance that does not specify the `VK_RENDERING_RESUMING_BIT_KHR` flag.

Image contents at the end of a suspended render pass instance remain defined
for access by a resuming render pass instance.

If the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) limit is `VK_TRUE`,
and `resolveMode` is
`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, values in the
color attachment will be loaded from the resolve attachment at the start of
rendering, and may also be reloaded any time after a resolve occurs or the
resolve attachment is written to; if this occurs it must happen-before any
writes to the color attachment are performed which happen-after the resolve
that triggers this.
If any color component in the external format is subsampled, values will be
read from the nearest sample in the image when they are loaded.

### Valid Usage
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE and has a non-integer
    color format, `resolveMode` must be `VK_RESOLVE_MODE_NONE` or
`VK_RESOLVE_MODE_CUSTOM_BIT_EXT` or
`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` or
    `VK_RESOLVE_MODE_AVERAGE_BIT`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE and has an integer color
    format, `resolveMode` must be `VK_RESOLVE_MODE_NONE` or
`VK_RESOLVE_MODE_CUSTOM_BIT_EXT` or
`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` or
    `VK_RESOLVE_MODE_SAMPLE_ZERO_BIT`
  * 
    If all of the following are true:
    * `imageView` is not dlink:VK_NULL_HANDLE
    * `resolveMode` is not `VK_RESOLVE_MODE_NONE`
    * `resolveMode` is not
     `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`
    * the `pNext` chain of [VkRenderingInfo](VkRenderingInfo.md) does not include a
     [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with the
     `multisampledRenderToSingleSampledEnable` field equal to
     `VK_TRUE`

`imageView` must not have a sample count of `VK_SAMPLE_COUNT_1_BIT`
  * 
    If all of the following are true:
    * `imageView` is not dlink:VK_NULL_HANDLE
    * `resolveMode` is not `VK_RESOLVE_MODE_NONE`
    * the `pNext` chain of [VkRenderingInfo](VkRenderingInfo.md) does not include a
     [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with the
     `multisampledRenderToSingleSampledEnable` field equal to
     `VK_TRUE`

`resolveImageView` must not be dlink:VK_NULL_HANDLE
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `resolveMode` is not
    `VK_RESOLVE_MODE_NONE`, the `pNext` chain of
    [VkRenderingInfo](VkRenderingInfo.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with the
    `multisampledRenderToSingleSampledEnable` field equal to
    `VK_TRUE`, and `imageView` has a sample count of
    `VK_SAMPLE_COUNT_1_BIT`, `resolveImageView` must be
    dlink:VK_NULL_HANDLE
  * 
    If all of the following are true:
    * `imageView` is not dlink:VK_NULL_HANDLE
    * `imageView` has a sample count of `VK_SAMPLE_COUNT_1_BIT`
    * the `pNext` chain of [VkRenderingInfo](VkRenderingInfo.md) includes a
     [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with the
     `multisampledRenderToSingleSampledEnable` field equal to
     `VK_TRUE`
    * `storeOp` is `VK_ATTACHMENT_STORE_OP_STORE`

then `resolveMode` must not be `VK_RESOLVE_MODE_NONE`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `resolveImageView`
    is not dlink:VK_NULL_HANDLE, and `resolveMode` is not
    `VK_RESOLVE_MODE_NONE`, `resolveImageView` must have a sample
    count of `VK_SAMPLE_COUNT_1_BIT`
  * 
    If all of the following are true:
    * `imageView` is not dlink:VK_NULL_HANDLE
    * `resolveImageView` is not dlink:VK_NULL_HANDLE
    * `resolveMode` is not `VK_RESOLVE_MODE_NONE`
    * `resolveMode` is not `VK_RESOLVE_MODE_CUSTOM_BIT_EXT`
    * `resolveMode` is not
     `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`

`imageView` and `resolveImageView` must have the same
[VkFormat](VkFormat.md)
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    not be `VK_IMAGE_LAYOUT_UNDEFINED`,
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL`,
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`,
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_PREINITIALIZED`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be `VK_IMAGE_LAYOUT_UNDEFINED`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL`,
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`,
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_PREINITIALIZED`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    not be `VK_IMAGE_LAYOUT_SHADING_RATE_OPTIMAL_NV`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be
    `VK_IMAGE_LAYOUT_SHADING_RATE_OPTIMAL_NV`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    not be `VK_IMAGE_LAYOUT_FRAGMENT_DENSITY_MAP_OPTIMAL_EXT`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be
    `VK_IMAGE_LAYOUT_FRAGMENT_DENSITY_MAP_OPTIMAL_EXT`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    not be
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR`
  * 
    If [feedback loop is enabled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-feedbackloop) for the
    attachment identified by `imageView`, then `imageView` must
    have been created with a `usage` value including
    `VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT`, either
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, and either
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_SAMPLED_BIT`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    not be `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE,
    `resolveImageLayout` must not be
    `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is not enabled, `resolveMode` must not be
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`
  * 
    If `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    `resolveImageView` must be a valid image view
  * 
    If the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) property is
    `VK_TRUE` and `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    `resolveImageView` must have been created with an image with a
    `samples` value of `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    `resolveImageView` must have been created with an external format
    specified by [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
  * 
    If `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    `resolveImageView` must have been created with a
    `subresourceRange`.layerCount of `1`
  * 
    If `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` and
    [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) is `VK_TRUE`,
    `imageView` must be dlink:VK_NULL_HANDLE
  * 
    If `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` and
    [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) is `VK_FALSE`,
    `imageView` must be a valid `VkImageView`
  * 
    If `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` and
    [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) is `VK_FALSE`,
    `imageView` must have a format equal to the value of
    [VkAndroidHardwareBufferFormatResolvePropertiesANDROID](VkAndroidHardwareBufferFormatResolvePropertiesANDROID.md)::`colorAttachmentFormat`
    as returned by a call to
    `vkGetAndroidHardwareBufferPropertiesANDROID` for the Android
    hardware buffer that was used to create `resolveImageView`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE, the underlying
    resource must not be bound to a `VkDeviceMemory` object allocated
    from a `VkMemoryHeap` with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property
  * 
    If the `pNext` chain includes a
    `VkRenderingAttachmentFlagsInfoKHR` structure, and `flags`
    includes
    `VK_RENDERING_ATTACHMENT_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR` or
    `VK_RENDERING_ATTACHMENT_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `imageView` must have a format using sRGB encoding
  * 
    If the `pNext` chain includes a
    `VkRenderingAttachmentFlagsInfoKHR` structure, and `flags`
    includes
    `VK_RENDERING_ATTACHMENT_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR` or
    `VK_RENDERING_ATTACHMENT_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `resolveMode` must be equal to `VK_RESOLVE_MODE_AVERAGE_BIT`
  * 
    If the `pNext` chain includes a
    `VkRenderingAttachmentFlagsInfoKHR` structure, and `flags`
    includes
    `VK_RENDERING_ATTACHMENT_INPUT_ATTACHMENT_FEEDBACK_BIT_KHR`,
    `imageView` must have an image that was created with the
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flag set
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, it must have been
    created with a [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`viewType` not equal to
    `VK_IMAGE_VIEW_TYPE_3D`
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE, it must have
    been created with a [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`viewType` not
    equal to `VK_IMAGE_VIEW_TYPE_3D`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE it must only specify a
    single mip level
  * 
    If `resolveImageView` is not dlink:VK_NULL_HANDLE it must only
    specify a single mip level

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDERING_ATTACHMENT_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkAttachmentFeedbackLoopInfoEXT` or `VkRenderingAttachmentFlagsInfoKHR`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `imageView` is not dlink:VK_NULL_HANDLE, `imageView` must be a valid `VkImageView` handle
*  `imageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  If `resolveMode` is not `0`, `resolveMode` must be a valid [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value
*  If `resolveImageView` is not dlink:VK_NULL_HANDLE, `resolveImageView` must be a valid `VkImageView` handle
*  `resolveImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `loadOp` must be a valid [VkAttachmentLoadOp](VkAttachmentLoadOp.md) value
*  `storeOp` must be a valid [VkAttachmentStoreOp](VkAttachmentStoreOp.md) value
*  `clearValue` must be a valid `VkClearValue` union
*  Both of `imageView`, and `resolveImageView` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_VERSION_1_3, [VkAttachmentLoadOp](VkAttachmentLoadOp.md), [VkAttachmentStoreOp](VkAttachmentStoreOp.md), `VkClearValue`, [VkImageLayout](VkImageLayout.md), `VkImageView`, [VkRenderingInfo](VkRenderingInfo.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderingAttachmentInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatResolvePropertiesANDROID](VkAndroidHardwareBufferFormatResolvePropertiesANDROID.md), [VkAttachmentLoadOp](VkAttachmentLoadOp.md), [VkAttachmentStoreOp](VkAttachmentStoreOp.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkImageLayout](VkImageLayout.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkRenderingInfo](VkRenderingInfo.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md).
