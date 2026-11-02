---
title: 'MDN — Document: pointerLockElement property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerLockElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0592429e8f91b2a13bd84b2b20323c46896e43b5558968b440fb7286cfd13d74
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — Document: pointerLockElement property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: requestPointerLock() method](Web-API-Element-requestPointerLock--eb39ecafa2.md) · [Pointer Lock API](Web-API-Pointer_Lock_API--79ab3e5907.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerLockElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/pointerlockelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/pointerlockelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.pointerLockElement`

## Reference text

The **`pointerLockElement`** read-only property of the [Document](Web-API-Document--50ea3a2869.md) interface provides the element set as the target for mouse events while the pointer is locked.
It is `null` if lock is pending, pointer is unlocked, or the target is in another document.

## Value

An [Element](Web-API-Element--269bf6482f.md) or `null`.

## Examples

### Checking pointer lock status

This example contains a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element that in turn contains a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md). Clicking the button requests pointer lock for the `<div>`.

The example also listens for the [pointerlockchange](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockchange_event) event: when this event is fired, the event handler disables the "Lock" button if an element in the document has the pointer lock, and enables the button otherwise.

The effect of this is that if you click the "Lock" button, the pointer is locked and the button is disabled: if you then exit pointer lock (for example, by pressing the <kbd>Escape</kbd> key), the button is enabled again.

#### HTML

```html
<div id="container">
  <button id="lock">Lock</button>
</div>
```

#### CSS

```css
div {
  height: 100px;
  width: 200px;
  border: 2px solid blue;
}
```

#### JavaScript

```js
const lock = document.querySelector("#lock");
const container = document.querySelector("#container");

lock.addEventListener("click", () => {
  container.requestPointerLock();
});

document.addEventListener("pointerlockchange", () => {
  const locked = document.pointerLockElement;
  lock.disabled = Boolean(locked);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerLockElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerLockElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerLockElement)

## See also

- [Document.exitPointerLock()](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPointerLock)
- [Element.requestPointerLock()](Web-API-Element-requestPointerLock--eb39ecafa2.md)
- [Pointer Lock](Web-API-Pointer_Lock_API--79ab3e5907.md)
