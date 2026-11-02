---
title: 'MDN — Window: error event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ec10b5363e053eb06279572b4d3238a0f7dc1e91cbefa6ee9b533ee21f522f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 480
---

# MDN — Window: error event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Window](Web-API-Window--0813be973f.md) · [Window: unhandledrejection event](Web-API-Window-unhandledrejection_event--c6344442b7.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) · [HTML attribute reference](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/error_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/error_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Window.error_event`

## Reference text

The `error` event is fired on a [Window](Web-API-Window--0813be973f.md) object when a resource failed to load or couldn't be used — for example if a script has an execution error.

This event is only generated for script errors thrown synchronously, such as during initial loading or within event handlers. If a promise was rejected (including an uncaught `throw` within an `async function`) and no rejection handlers were attached, an [unhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md) event is fired instead.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("error", (event) => { })

onerror = (message, source, lineno, colno, error) => { }
```

> [!NOTE]
> For historical reasons, `onerror` on `Window` and [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) objects is the only event handler property that receives more than one argument.

## Event type

The event object is an [ErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/ErrorEvent) instance if it was generated from a user interface element, or an [Event](Web-API-Event--dafe6b375e.md) instance otherwise.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event)

## Description

### Event handler property

For historical reasons, the `onerror` event handler property, on `Window` and [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) objects only, has different behavior from other event handler properties.

Note that this only applies to handlers assigned to `onerror`, not to handlers added using `addEventListener()`.

#### Cancellation

Most event handlers assigned to event handler properties can cancel the event's default behavior by returning `false` from the handler:

```js
textarea.onkeydown = () => false;
```

However, for an event handler property to cancel the default behavior of the `error` event of `Window`, it must instead return `true`:

```js
window.onerror = () => true;
```

When canceled, the error won't appear in the console, but the current script will still stop executing.

#### Arguments

The event handler's signature is asymmetric between `addEventListener()` and `onerror`. The event handler passed to `Window.addEventListener()` receives a single [ErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/ErrorEvent) object, while the `onerror` handler receives five arguments, matching the [ErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/ErrorEvent) object's properties:

- `message`
  - : A string containing a human-readable error message describing the problem. Same as [ErrorEvent.message](https://developer.mozilla.org/en-US/docs/Web/API/ErrorEvent/message).

    > [!NOTE]
    > In HTML, the [content event handler attribute](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md) `onerror` on the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element attaches `error` event listeners to `window` (_not_ the `<body>` element). For this event handler, the first parameter is called `event`, not `message`, although it still contains a string; that is, you would use `<body onerror="console.error(event)">` to log the error message.

- `source`
  - : A string containing the URL of the script that generated the error.
- `lineno`
  - : An integer containing the line number of the script file on which the error occurred.
- `colno`
  - : An integer containing the column number of the script file on which the error occurred.
- `error`
  - : The error being thrown. Usually an [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) object.

```js
window.onerror = (a, b, c, d, e) => {
  console.log(`message: ${a}`);
  console.log(`source: ${b}`);
  console.log(`lineno: ${c}`);
  console.log(`colno: ${d}`);
  console.log(`error: ${e}`);

  return true;
};
```

> [!NOTE]
> These parameter names are observable with an [HTML event handler attribute](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md), where the first parameter is called `event` instead of `message`.

This special behavior only happens for the `onerror` event handler on `window`. The [`Element.onerror`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event) handler still receives a single [ErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/ErrorEvent) object.

## Examples

### Live example

#### HTML

```html
<div class="controls">
  <button id="script-error" type="button">Generate script error</button>
  <img src="bad-image.jpg" class="bad-img" alt="I don't exist" />
</div>

<div class="event-log">
  <label for="eventLog">Event log:</label>
  <textarea
    readonly
    class="event-log-contents"
    rows="8"
    cols="30"
    id="eventLog"></textarea>
</div>
```

```css hidden
body {
  display: grid;
  grid-template-areas: "control log";
}

.controls {
  grid-area: control;
  display: flex;
  align-items: center;
  justify-content: center;
}

.event-log {
  grid-area: log;
}

.event-log-contents {
  resize: none;
}

label,
button {
  display: block;
}

button {
  height: 2rem;
  margin: 0.5rem;
}

img {
  width: 0;
  height: 0;
}
```

#### JavaScript

```js
const log = document.querySelector(".event-log-contents");

window.addEventListener("error", (event) => {
  log.textContent = `${log.textContent}${event.type}: ${event.message}\n`;
  console.log(event);
});

const scriptError = document.querySelector("#script-error");
scriptError.addEventListener("click", () => {
  throw new Error("This is a script error");
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event)

## See also

- This event on `Element` targets: [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event) event
- [`Window`: `unhandledrejection` event](Web-API-Window-unhandledrejection_event--c6344442b7.md)
