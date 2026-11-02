---
title: 'MDN — EventTarget: removeEventListener() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/removeEventListener
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec703ada0fddc68b1a131198bbde52a63c3ad778e4f0fca0216eef0db606b3fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 570
---

# MDN — EventTarget: removeEventListener() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/removeEventListener) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/removeeventlistener/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/removeeventlistener/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EventTarget.removeEventListener`

## Reference text

*[worker availability: see upstream page]*

The **`removeEventListener()`** method of the [EventTarget](Web-API-EventTarget--2559768534.md) interface
removes an event listener previously registered with [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) from the target.
The event listener to be removed is identified using a combination of the event type,
the event listener function itself, and various optional options that may affect the matching process;
see [Matching event listeners for removal](#matching_event_listeners_for_removal).

Calling `removeEventListener()` with arguments that do not identify any
currently registered [event listener](Web-API-EventTarget-addEventListener--62919e8c7d.md) on the `EventTarget` has no
effect.

If an [event listener](Web-API-EventTarget-addEventListener--62919e8c7d.md) is removed from an [EventTarget](Web-API-EventTarget--2559768534.md) while another listener of the target is processing an event, it will not be triggered by the event. However, it can be reattached.

> [!WARNING]
> If a listener is registered twice, one with the _capture_ flag set and one without, you must remove each one separately. Removal of a capturing listener does not affect a non-capturing version of the same listener, and vice versa.

Event listeners can also be removed by passing an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) to an [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) and then later calling [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) on the controller owning the signal.

## Syntax

```js-nolint
removeEventListener(type, listener)
removeEventListener(type, listener, options)
removeEventListener(type, listener, useCapture)
```

### Parameters

- `type`
  - : A string which specifies the type of event for which to remove an event listener.
- `listener`
  - : The [event listener](Web-API-EventTarget-addEventListener--62919e8c7d.md) function of the event handler to remove from the
    event target.
- `options` *[optional]*
  - : An options object that specifies characteristics about the event listener.

    The available options are:
    - `capture`: A boolean value that specifies whether the [event listener](Web-API-EventTarget-addEventListener--62919e8c7d.md) to be removed is registered as a capturing listener or not. If this parameter is absent, the default value `false` is assumed.

- `useCapture` *[optional]*
  - : A boolean value that specifies whether the [event listener](Web-API-EventTarget-addEventListener--62919e8c7d.md) to be removed is registered as a
    capturing listener or not. If this parameter is absent, the default value `false` is assumed.

### Return value

None.

### Matching event listeners for removal

Given an event listener previously added by calling
[addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), you may eventually
come to a point at which you need to remove it. Obviously, you need to specify the same
`type` and `listener` parameters to
`removeEventListener()`. But what about the `options`
or `useCapture` parameters?

While `addEventListener()` will let you add the same listener more than once
for the same type if the options are different, the only option
`removeEventListener()` checks is the
`capture`/`useCapture` flag. Its value must
match for `removeEventListener()` to match, but the other values don't.

For example, consider this call to `addEventListener()`:

```js
element.addEventListener("mousedown", handleMouseDown, true);
```

Now consider each of these two calls to `removeEventListener()`:

```js
element.removeEventListener("mousedown", handleMouseDown, false); // Fails
element.removeEventListener("mousedown", handleMouseDown, true); // Succeeds
```

The first call fails because the value of `useCapture` doesn't match. The
second succeeds, since `useCapture` matches up.

Now consider this:

```js
element.addEventListener("mousedown", handleMouseDown, { passive: true });
```

Here, we specify an `options` object in which
`passive` is set to `true`, while the other options are left to
the default value of `false`.

Now look at each of these calls to `removeEventListener()` in turn. Any of
them in which `capture` or `useCapture` is
`true` fail; all others succeed.

Only the `capture` setting matters to `removeEventListener()`.

```js
element.removeEventListener("mousedown", handleMouseDown, { passive: true }); // Succeeds
element.removeEventListener("mousedown", handleMouseDown, { capture: false }); // Succeeds
element.removeEventListener("mousedown", handleMouseDown, { capture: true }); // Fails
element.removeEventListener("mousedown", handleMouseDown, { passive: false }); // Succeeds
element.removeEventListener("mousedown", handleMouseDown, false); // Succeeds
element.removeEventListener("mousedown", handleMouseDown, true); // Fails
```

It's worth noting that some browser releases have been inconsistent on this, and unless
you have specific reasons otherwise, it's probably wise to use the same values used for
the call to `addEventListener()` when calling
`removeEventListener()`.

## Example

This example shows how to add a `mouseover`-based event listener that
removes a `click`-based event listener.

```js
const body = document.querySelector("body");
const clickTarget = document.getElementById("click-target");
const mouseOverTarget = document.getElementById("mouse-over-target");

let toggle = false;
function makeBackgroundYellow() {
  body.style.backgroundColor = toggle ? "white" : "yellow";

  toggle = !toggle;
}

clickTarget.addEventListener("click", makeBackgroundYellow);

mouseOverTarget.addEventListener("mouseover", () => {
  clickTarget.removeEventListener("click", makeBackgroundYellow);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/removeEventListener)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/removeEventListener)

## See also

- [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md)
