---
title: 'MDN — Element: requestPointerLock() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/requestPointerLock
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 41fe71d76e66e8c3d69438a452a2292491de7a4b45f8a28851590302a736e235
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 484
---

# MDN — Element: requestPointerLock() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: pointerLockElement property](Web-API-Document-pointerLockElement--9683cefd80.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: requestFullscreen() method](Web-API-Element-requestFullscreen--3504e4d927.md) · [Pointer Lock API](Web-API-Pointer_Lock_API--79ab3e5907.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestPointerLock) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/requestpointerlock/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/requestpointerlock/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.requestPointerLock`

## Reference text

The **`requestPointerLock()`** method of the [Element](Web-API-Element--269bf6482f.md) interface lets you asynchronously ask for the pointer to be locked on the given element.

To track the success or failure of the request, it is necessary to listen for the [pointerlockchange](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockchange_event) and [pointerlockerror](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockerror_event) events at the [Document](Web-API-Document--50ea3a2869.md) level.

> [!NOTE]
> In the current specification, `requestPointerLock()` only communicates the success or failure of the request by firing [pointerlockchange](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockchange_event) or [pointerlockerror](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockerror_event) events. [A proposed update to the specification](https://github.com/w3c/pointerlock/pull/49) updates `requestPointerLock()` to return a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which communicates success or failure. This page documents the version that returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). However, note that this version is not yet a standard and is not implemented by all browsers. See [Browser compatibility](#browser_compatibility) for more information.

## Syntax

```js-nolint
requestPointerLock()
requestPointerLock(options)
```

### Parameters

- `options` *[optional]*
  - : An options object that can contain the following properties:
    - `unadjustedMovement` *[optional]*
      - : Disables OS-level adjustment for mouse acceleration, and accesses raw mouse input instead. The default value is `false`; setting it to `true` will disable mouse acceleration.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

## Security

[Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation) is required when calling `requestPointerLock()`. The user has to interact with the page or a UI element in order for this feature to work. Also, the target element's associated document must be in the active state.

If calling `requestPointerLock()` immediately after releasing the pointer lock via the default unlock gesture (instead of through an `exitPointerLock()` call), the call will fail, even if a [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation) is available.

If calling `requestPointerLock()` with [requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md), the `requestPointerLock()` must be called first, because the [requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md) will consume the state of [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation).

The `allow-pointer-lock` [sandbox token](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) must be added when calling `requestPointerLock()` in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element. Also, no other elements in other [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements may be in pointer lock mode.

## Examples

Pointer lock is often used in online games, when you want your mouse movement to be focused on controlling the game, without the distraction of the mouse pointer moving around, going outside the game area, or reaching the edge of the window.

To enable pointer lock, you would get the user to interact with the UI in some way, perhaps by pressing a button, or the game canvas itself.

```js
canvas.addEventListener("click", async () => {
  await canvas.requestPointerLock();
});
```

Operating systems enable mouse acceleration by default, which is useful when you sometimes want slow precise movement (think about you might use a graphics package), but also want to move great distances with a faster mouse movement (think about scrolling, and selecting several files). For some first-person perspective games however, raw mouse input data is preferred for controlling camera rotation — where the same distance movement, fast or slow, results in the same rotation. This results in a better gaming experience and higher accuracy, according to professional gamers.

To disable OS-level mouse acceleration and access raw mouse input, you can set the `unadjustedMovement` to `true`:

```js
canvas.addEventListener("click", async () => {
  await canvas.requestPointerLock({
    unadjustedMovement: true,
  });
});
```

For more example code, see:

- [pointer lock demo](https://mdn.github.io/dom-examples/pointer-lock/) ([see source code](https://github.com/mdn/dom-examples/tree/main/pointer-lock))
- [Pointer Lock API](https://developer.mozilla.org/en-US/docs/Web/API/Pointer%20Lock%20API)
- [Disable mouse acceleration to provide a better FPS gaming experience](https://web.dev/articles/disable-mouse-acceleration)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestPointerLock)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestPointerLock)

## See also

- [Document.pointerLockElement](Web-API-Document-pointerLockElement--9683cefd80.md)
- [Document.exitPointerLock()](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPointerLock)
- [Pointer Lock](Web-API-Pointer_Lock_API--79ab3e5907.md)
