---
title: MDN — EditContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EditContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8f82ff552e2da2074af8271ea0e481522d5d0d6dcbdcd24888278f83b199f91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
upstream_status:
- experimental
---

# MDN — EditContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EditContext: characterBounds() method](Web-API-EditContext-characterBounds--fe3791ab7e.md) · [EditContext: characterboundsupdate event](Web-API-EditContext-characterboundsupdate_event--2c4405704f.md) · [EditContext: text property](Web-API-EditContext-text--0edc91b4e9.md) · [EditContext: textformatupdate event](Web-API-EditContext-textformatupdate_event--a971ae10da.md) · [EditContext: updateCharacterBounds() method](Web-API-EditContext-updateCharacterBounds--0fa6944c91.md) · [EditContext: updateControlBounds() method](Web-API-EditContext-updateControlBounds--a9bf859cc7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EditContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.EditContext`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EditContext)

The **`EditContext`** interface represents the text edit context of an element that was made editable by using the [EditContext API](https://developer.mozilla.org/en-US/docs/Web/API/EditContext%20API).

The [EditContext API](https://developer.mozilla.org/en-US/docs/Web/API/EditContext%20API) can be used to build rich text editors on the web that support advanced text input experiences, such as [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) composition, emoji picker, or any other platform-specific editing-related UI surfaces.

## Constructor

- [EditContext()](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/EditContext) *[experimental]*
  - : Returns a new `EditContext` instance.

## Instance properties

- [EditContext.text](Web-API-EditContext-text--0edc91b4e9.md) *[read-only]* *[experimental]*
  - : The editable content of the element.
- [EditContext.selectionStart](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/selectionStart) *[read-only]* *[experimental]*
  - : The offset, within the editable text content, of the start of the current selection.
- [EditContext.selectionEnd](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/selectionEnd) *[read-only]* *[experimental]*
  - : The offset, within the editable text content, of the end of the current selection.
- [EditContext.characterBoundsRangeStart](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/characterBoundsRangeStart) *[read-only]* *[experimental]*
  - : The offset, within the editable text content, where the last IME composition started.

## Instance methods

_`EditContext` is based on the [EventTarget](Web-API-EventTarget--2559768534.md) interface, and includes its methods._

- [EditContext.attachedElements()](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/attachedElements) *[experimental]*
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) containing one [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object which is the element that's associated with the `EditContext` object.
- [EditContext.characterBounds()](Web-API-EditContext-characterBounds--fe3791ab7e.md) *[experimental]*
  - : The list of bounding rectangles for the characters in the `EditContext` object.
- [EditContext.updateText()](Web-API-EditContext-updateText--f89716aa1d.md) *[experimental]*
  - : Updates the internal text content of the `EditContext` object.
- [EditContext.updateSelection()](Web-API-EditContext-updateSelection--47ac2ca01a.md) *[experimental]*
  - : Updates the internal state of the selection within the editable text context.
- [EditContext.updateControlBounds()](Web-API-EditContext-updateControlBounds--a9bf859cc7.md) *[experimental]*
  - : Informs the operating system about the position and size of the editable text region.
- [EditContext.updateSelectionBounds()](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateSelectionBounds) *[experimental]*
  - : Informs the operating system about the position and size of the selection within the editable text region.
- [EditContext.updateCharacterBounds()](Web-API-EditContext-updateCharacterBounds--0fa6944c91.md) *[experimental]*
  - : Informs the operating system about the position and size of the characters in the `EditContext` object.

## Events

- [textupdate](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/textupdate_event) *[experimental]*
  - : Fired when the user has made changes to the text or selection.
- [textformatupdate](Web-API-EditContext-textformatupdate_event--a971ae10da.md) *[experimental]*
  - : Fired when composition using an [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) window is happening and the IME decides that certain parts of the text being composed should be formatted differently to indicate the composition state.
- [characterboundsupdate](Web-API-EditContext-characterboundsupdate_event--2c4405704f.md) *[experimental]*
  - : Fired when the operating system needs to know the size and position of certain characters within the editable text region of the `EditContext` object, in order to display an IME window.
- [compositionstart](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/compositionstart_event) *[experimental]*
  - : Fired when composition using an IME window is starting.
- [compositionend](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/compositionend_event) *[experimental]*
  - : Fired when composition using an IME window is ending.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext)
