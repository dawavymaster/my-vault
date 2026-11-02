---
title: 'MDN — EditContext: characterBounds() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBounds
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1973ec57fcd0581dd9184f40a616da88034e28a517cef525c1cb86d9d10e079d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
upstream_status:
- experimental
---

# MDN — EditContext: characterBounds() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [EditContext: characterboundsupdate event](Web-API-EditContext-characterboundsupdate_event--2c4405704f.md) · [EditContext: updateCharacterBounds() method](Web-API-EditContext-updateCharacterBounds--0fa6944c91.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBounds) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/characterbounds/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/characterbounds/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EditContext.characterBounds`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBounds)

The **`characterBounds()`** method of the [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) containing the list of bounding rectangles for the characters in the `EditContext` object.

The position and size of the characters in an `EditContext` object is used by the operating system to correctly position platform-specific editing-related UI surfaces such as an [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) window when needed. This is especially important in situations where the operating system can't automatically detect the position and size of the characters, such as when rendering text in a `<canvas>` element.

Web developers will most likely be interested in using the [characterboundsupdate](Web-API-EditContext-characterboundsupdate_event--2c4405704f.md) event together with the [EditContext.updateCharacterBounds()](Web-API-EditContext-updateCharacterBounds--0fa6944c91.md) method to update the character bounds when the operating system indicates that it requires information about the position and size of the characters.

The `characterBounds()` method returns the list of character bounds that were last updated with `updateCharacterBounds()`. The list doesn't contain an item for every character in the `EditContext` object, only for the characters that were updated with `updateCharacterBounds()`. To know where the characters are located in the `EditContext` object, use the [EditContext.characterBoundsRangeStart](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBoundsRangeStart) property.

## Syntax

```js-nolint
characterBounds()
```

### Parameters

None.

### Return value

An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) containing [DOMRect](Web-API-DOMRect--644afed58e.md) objects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBounds)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBounds)

## See also

- The [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface it belongs to.
