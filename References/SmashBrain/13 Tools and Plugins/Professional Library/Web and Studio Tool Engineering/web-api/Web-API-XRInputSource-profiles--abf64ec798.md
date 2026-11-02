---
title: 'MDN — XRInputSource: profiles property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/profiles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82cd3173bad053ba5ab12a91ee193384cbfca1ed7be4195a70f78864a3111d6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 418
---

# MDN — XRInputSource: profiles property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/profiles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/profiles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/profiles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRInputSource.profiles`

## Reference text

*[secure context required]*

The read-only [XRInputSource](Web-API-XRInputSource--1995d92932.md) property **`profiles`** returns an array of strings, each describing a configuration profile for the input source. The profile strings are listed in order of specificity, with the most specific profile listed first.

> [!NOTE]
> The `profiles` list is always empty when the WebXR
> session is in inline mode.

## Value

An array of strings, each describing one configuration profile
for the input device represented by the `XRInputSource` object. Each input
profile specifies the preferred visual representation and behavior of the input source.

### Input profile names

An input profile name is a string describing a visual representation and behavior the
input source may be configured to use. Each string:

- Has no spaces; instead, words are separated by hyphen ("-") characters
- If the platform makes it available, the USB vendor and product ID may be provided
  but cannot be relied upon
- Does not uniquely identify a specific device; rather, it identifies a configuration
  that the product is capable of using
- Does not provide information about handedness of the device, if applicable

The [WebXR Input Profiles Registry](https://github.com/immersive-web/webxr-input-profiles/tree/main/packages/registry) is used by device developers and browser developers to
attempt to ensure that a given device will report the same profile strings regardless of
which browser or other [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) you use.

### Generic input profile names

The following input profile names are generic and can serve as fallbacks that describe the devices in the roughest sense.

- generic-button
- generic-hand-select-grasp
- generic-hand-select
- generic-hand
- generic-touchpad
- generic-touchscreen
- generic-trigger-squeeze-thumbstick
- generic-trigger-squeeze-touchpad-thumbstick
- generic-trigger-squeeze-touchpad
- generic-trigger-squeeze
- generic-trigger-thumbstick
- generic-trigger-touchpad-thumbstick
- generic-trigger-touchpad
- generic-trigger

## Examples

The list in `profiles` is in order of reverse specificity; that is, the most precise description is first, and the least precise description is last. The first entry in the list is typically indicative of the precise model of the controller, or of a model with which the controller is compatible.

For example, entry 0 in `profiles` for an Oculus Touch controller is `oculus-touch`. The next entry is `generic-trigger-squeeze-thumbstick`, indicating a generic device with a trigger, a squeeze control, and a thumbstick. While the Oculus Touch controller actually has a thumbpad rather than a thumbstick, the overall description is "close enough" that the details within the profile matching the name will let the controller be interpreted usefully.

```js
inputSource.profiles;
// ['oculus-touch', 'generic-trigger-squeeze-thumbstick']
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/profiles)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/profiles)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
