---
title: "11 Feature negotiation and honest fallbacks"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 11 Feature negotiation and honest fallbacks

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [vkGetPhysicalDeviceFeatures2](../Vulkan/vkGetPhysicalDeviceFeatures2.md), [VkPhysicalDeviceFeatures](../Vulkan/VkPhysicalDeviceFeatures.md), [Asset](../glTF/Asset.md).

Native graphics APIs distinguish a feature described by a specification from a feature available on a particular device and enabled for an application. Asset formats likewise describe representations that a receiving tool may not implement. This is a useful discipline for AI-assisted production: documentation is not evidence of installed capability.

Before proposing a technical solution, identify the actual environment and the supported operation. For Roblox, use the current documented engine interface and inspect the relevant project implementation when authorized. Do not translate a Vulkan capability name into an invented Luau method. Do not claim that an Eclipse or Forge preset exists without inspecting the installed tool or reliable current documentation.

Define a fallback in terms of preserved player meaning. If an advanced visual treatment is unavailable, retain the action's origin, direction, phase and contact with a simpler supported presentation. A fallback should not imply a different reach or remove an essential warning. Artistic complexity can change while gameplay information remains consistent.

For a non-mesh energy effect, the preferred composition might involve several spatial layers. If one layer cannot be authored reliably in the available workflow, reduce or replace that decorative layer while preserving the core event. Do not switch to an unauthorized mesh effect merely because it is easier to generate. The Green Lantern construct exception remains specific, not a general escape hatch.

Record the unsupported requirement and the evidence for that conclusion. Distinguish an unavailable tool, an untested tool and a tool that failed one attempt. Each calls for a different next step. A failure message should not become a permanent claim that the platform cannot do the task.

Acceptance requires a demonstrated supported path or an explicitly bounded proposal awaiting a test. Claude should show the capability evidence, the preserved intent and the fallback tradeoff. This study does not establish hardware support or test any live game feature.

Related: [12 Reference retrieval without imaginary APIs](12%20Reference%20retrieval%20without%20imaginary%20APIs.md), [17 Effects concurrency admission and graceful degradation](17%20Effects%20concurrency%20admission%20and%20graceful%20degradation.md), [18 Genre visual clarity and accessibility transfer](18%20Genre%20visual%20clarity%20and%20accessibility%20transfer.md), [Study index](INDEX.md).
