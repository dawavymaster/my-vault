---
title: 'MDN — FocusEvent: relatedTarget property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent/relatedTarget
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61d757cafb76a47f873c917849a3ec9a00c82c4c6f93cc313500a129b110e206
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — FocusEvent: relatedTarget property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: blur event](Web-API-Element-blur_event--6ff9d8d26b.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [MouseEvent: relatedTarget property](Web-API-MouseEvent-relatedTarget--c5edce2a27.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent/relatedTarget) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/focusevent/relatedtarget/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/focusevent/relatedtarget/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.FocusEvent.relatedTarget`

## Reference text

The **`relatedTarget`** read-only property of the [FocusEvent](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent) interface is the secondary target, depending on the type of event:

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Event name</th>
      <th scope="col"><code>target</code></th>
      <th scope="col"><code>relatedTarget</code></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[blur](Web-API-Element-blur_event--6ff9d8d26b.md)</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) losing focus</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) receiving focus (if any).</td>
    </tr>
    <tr>
      <td>[focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) receiving focus</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) losing focus (if any)</td>
    </tr>
    <tr>
      <td>[focusin](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusin_event)</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) receiving focus</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) losing focus (if any)</td>
    </tr>
    <tr>
      <td>[focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event)</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) losing focus</td>
      <td>The [EventTarget](Web-API-EventTarget--2559768534.md) receiving focus (if any)</td>
    </tr>
  </tbody>
</table>

Note that [many elements can't have focus](https://stackoverflow.com/questions/42764494/blur-event-relatedtarget-returns-null/42764495), which is a common reason for `relatedTarget` to be `null`. `relatedTarget` may also be set to `null` for security reasons, like when tabbing in or out of a page.

[MouseEvent.relatedTarget](Web-API-MouseEvent-relatedTarget--c5edce2a27.md) is a similar property for mouse events.

## Value

An instance of [EventTarget](Web-API-EventTarget--2559768534.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent/relatedTarget)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent/relatedTarget)

## See also

- [FocusEvent](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent)
