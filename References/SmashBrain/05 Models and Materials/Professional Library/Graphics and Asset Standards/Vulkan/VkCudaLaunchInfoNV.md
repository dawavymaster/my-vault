---
title: "VkCudaLaunchInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc"
license: "CC-BY-4.0"
---

# VkCudaLaunchInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCudaLaunchInfoNV - Structure specifying the parameters to launch a CUDA kernel

## C Specification

The `VkCudaLaunchInfoNV` structure is very close to the parameters of
the CUDA-Driver function
link:++https://docs.nvidia.com/cuda/cuda-driver-api/group__CUDA__EXEC.html#group__CUDA__EXEC_1gb8f3dc3031b40da29d5f9a7139e52e15++[cuLaunchKernel]
documented in section
link:++https://docs.nvidia.com/cuda/cuda-driver-api/group__CUDA__EXEC.html#group__CUDA__EXEC++[6.19
Execution Control] of CUDA Driver API.

The structure is defined as:

```c
typedef struct VkCudaLaunchInfoNV {
    VkStructureType        sType;
    const void*            pNext;
    VkCudaFunctionNV       function;
    uint32_t               gridDimX;
    uint32_t               gridDimY;
    uint32_t               gridDimZ;
    uint32_t               blockDimX;
    uint32_t               blockDimY;
    uint32_t               blockDimZ;
    uint32_t               sharedMemBytes;
    size_t                 paramCount;
    const void* const *    pParams;
    size_t                 extraCount;
    const void* const *    pExtras;
} VkCudaLaunchInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `function` is the CUDA-Driver handle to the function being launched.
  * `gridDimX` is the number of local workgroups to dispatch in the X
    dimension.
    It must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[0]
  * `gridDimY` is the number of local workgroups to dispatch in the Y
    dimension.
    It must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[1]
  * `gridDimZ` is the number of local workgroups to dispatch in the Z
    dimension.
    It must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[2]
  * `blockDimX` is block size in the X dimension.
  * `blockDimY` is block size in the Y dimension.
  * `blockDimZ` is block size in the Z dimension.
  * `sharedMemBytes` is the dynamic shared-memory size per thread block
    in bytes.
  * `paramCount` is the length of the `pParams` table.
  * `pParams` is a pointer to an array of `paramCount` pointers,
    corresponding to the arguments of `function`.
  * `extraCount` is reserved for future use.
  * `pExtras` is reserved for future use.

## Description

Kernel parameters of `function` are specified via `pParams`, very
much the same way as described in
link:++https://docs.nvidia.com/cuda/cuda-driver-api/group__CUDA__EXEC.html#group__CUDA__EXEC_1gb8f3dc3031b40da29d5f9a7139e52e15++[cuLaunchKernel]

If `function` has N parameters, then `pParams` must be an array of
N pointers and `paramCount` must be N. Each of `kernelParams`[0]
through `kernelParams`[N-1] must point to a region of memory from which
the actual kernel parameter will be copied.
The number of kernel parameters and their offsets and sizes are not
specified here as that information is stored in the `VkCudaFunctionNV`
object.

The application-owned memory pointed to by `pParams` and
`kernelParams`[0] through `kernelParams`[N-1] is consumed
immediately, and may be altered or freed after
[vkCmdCudaLaunchKernelNV](vkCmdCudaLaunchKernelNV.md) has returned.

### Valid Usage
  * 
    `gridDimX` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[0]
  * 
    `gridDimY` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[1]
  * 
    `gridDimZ` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[2]
  * 
    `paramCount` must be the total amount of parameters listed in the
    `pParams` table
  * 
    `pParams` must be a pointer to a table of `paramCount`
    parameters, corresponding to the arguments of `function`
  * 
    `extraCount` must be 0
  * 
    `pExtras` must be NULL

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CUDA_LAUNCH_INFO_NV`
*  `pNext` must be `NULL`
*  `function` must be a valid `VkCudaFunctionNV` handle

## See Also

reflink:VK_NV_cuda_kernel_launch, `VkCudaFunctionNV`, [VkStructureType](VkStructureType.md), [vkCmdCudaLaunchKernelNV](vkCmdCudaLaunchKernelNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCudaLaunchInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkStructureType](VkStructureType.md), [vkCmdCudaLaunchKernelNV](vkCmdCudaLaunchKernelNV.md).
