---
title: MDN — UI Events
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/UI_Events
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13af42bca11437ecf235f83d0fc7313d079f3350173b40581e85c2894ca0c4f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 773
---

# MDN — UI Events

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: auxclick event](Web-API-Element-auxclick_event--7020df6a04.md) · [Element: beforeinput event](Web-API-Element-beforeinput_event--12027d4ebf.md) · [Element: blur event](Web-API-Element-blur_event--6ff9d8d26b.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/UI_Events) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ui_events/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ui_events/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://w3c.github.io/uievents/`

## Reference text

[MDN DefaultAPISidebar — UI Events](https://developer.mozilla.org/en-US/docs/Web/API/UI_Events)

## Concepts and Usage

The UI Events API defines a system for handling user interactions such as mouse and keyboard input. This includes:

- events that are fired on specific user actions such key presses or mouse clicks. Most of these events fire on the [Element](Web-API-Element--269bf6482f.md) interface, but the events relating to loading and unloading resources fire on the [Window](Web-API-Window--0813be973f.md) interface.
- event interfaces, which are passed into handlers for these events. These interfaces inherit from [Event](Web-API-Event--dafe6b375e.md) and provide extra information specific to the type of user interaction: for example, the [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md) is passed into a [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event handler and provides information about the key that was pressed.

## Interfaces

- [CompositionEvent](https://developer.mozilla.org/en-US/docs/Web/API/CompositionEvent)
  - : Passed into handlers for composition events. Composition events enable a user to enter characters that might not be available on the physical keyboard.
- [FocusEvent](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent)
  - : Passed into handlers for focus events, which are associated with elements receiving or losing focus.
- [InputEvent](Web-API-InputEvent--bf02e803f9.md)
  - : Passed into handlers for input events, which are associated with the user entering some input; for example, using an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.
- [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md)
  - : Passed into handlers for keyboard up/down events.
- [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)
  - : Passed into event handlers for mouse events, including mouse move, mousing over and out, and mouse button up or down. Note that [auxclick](Web-API-Element-auxclick_event--7020df6a04.md), [click](Web-API-Element-click_event--d744aafd10.md), and [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event) events are passed [PointerEvent](Web-API-PointerEvent--df12ce172a.md) objects.
- [MouseScrollEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseScrollEvent) *[deprecated]*
  - : Deprecated, Firefox-only, non-standard interface for scroll events. Use [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md) instead.
- [MutationEvent](https://developer.mozilla.org/en-US/docs/Web/API/MutationEvent) *[deprecated]*
  - : Passed into mutation event handlers, which were designed to allow notifications of changes to the DOM. Now deprecated: use [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) instead.
- [UIEvent](Web-API-UIEvent--e4c2b9104f.md)
  - : A base from which other UI events inherit, and also the event interface passed into some events such as [load](Web-API-Window-load_event--2e859ee927.md) and [unload](Web-API-Window-unload_event--c3a1465529.md).
- [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md)
  - : Passed into the handler for the [wheel](Web-API-Element-wheel_event--4e1097ed75.md) event, which fires when the user rotates a mouse wheel or similar user interface component such as a touchpad.

## Events

- [abort](https://developer.mozilla.org/en-US/docs/Web/API/Window/abort_event)
  - : Fired when loading a resource has been aborted (for example, because the user canceled it).
- [auxclick](Web-API-Element-auxclick_event--7020df6a04.md)
  - : Fired when the user clicks the non-primary pointer button.
- [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md)
  - : Fired just before the DOM is about to be updated with some user input.
- [blur](Web-API-Element-blur_event--6ff9d8d26b.md)
  - : Fired when an element has lost focus.
- [click](Web-API-Element-click_event--d744aafd10.md)
  - : Fired when the user clicks the primary pointer button.
- [compositionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event)
  - : Fired when a text composition system (such as a speech-to-text processor) has finished its session; for example, because the user has closed it.
- [compositionstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionstart_event)
  - : Fired when the user has started a new session with a text composition system.
- [compositionupdate](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionupdate_event)
  - : Fired when a text composition system updates its text with a new character, reflected in an update to the `data` property of the [CompositionEvent](https://developer.mozilla.org/en-US/docs/Web/API/CompositionEvent).
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
  - : Fired just before a context menu is invoked.
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
  - : Fired when the user double-clicks the primary pointer button.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event)
  - : Fired when a resource fails to load or can't be processed (for example, if an image is invalid or a script has an error).
- [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)
  - : Fired when an element has received focus.
- [focusin](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusin_event)
  - : Fired when an element is just about to receive focus.
- [focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event)
  - : Fired when an element is just about to lose focus.
- [input](Web-API-Element-input_event--250b05ab6d.md)
  - : Fired just after the DOM has been updated with some user input (for example, some text input).
- [keydown](Web-API-Element-keydown_event--7523c4fd47.md)
  - : Fired when the user has pressed a key.
- [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event) *[deprecated]*
  - : Fired when the user has pressed a key, only if the key produces a character value. Use [keydown](Web-API-Element-keydown_event--7523c4fd47.md) instead.
- [keyup](Web-API-Element-keyup_event--239c5a6572.md)
  - : Fired when the user has released a key.
- [load](Web-API-Window-load_event--2e859ee927.md)
  - : Fired when the whole page has loaded, including all dependent resources such as stylesheets and images.
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
  - : Fired when the user presses a button on a mouse or other pointing device, while the pointer is over the element.
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
  - : Fired when a mouse or other pointing device is moved inside the boundary of the element or one of its descendants.
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
  - : Fired when a mouse or other pointing device is moved outside the boundary of the element and all of its descendants.
- [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
  - : Fired when a mouse or other pointing device is moved while over an element.
- [mouseout](Web-API-Element-mouseout_event--32527dfa98.md)
  - : Fired when a mouse or other pointing device is moved outside the boundary of the element.
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
  - : Fired when a mouse or other pointing device is moved over an element.
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
  - : Fired when the user releases a button on a mouse or other pointing device, while the pointer is over the element.
- [unload](Web-API-Window-unload_event--c3a1465529.md)
  - : Fired when the document or a child resource are being unloaded.
- [wheel](Web-API-Element-wheel_event--4e1097ed75.md)
  - : Fired when the user rotates a mouse wheel or similar user interface component such as a touchpad.

## Examples

### Mouse events

This example logs mouse events along with the X and Y coordinates at which the event was generated. Try moving the mouse into the yellow and red squares, and clicking or double-clicking.

#### HTML

```html
<div id="outer">
  <div id="inner"></div>
</div>

<div id="log">
  <pre id="contents"></pre>
  <button id="clear">Clear log</button>
</div>
```

#### CSS

```css
body {
  display: flex;
  gap: 1rem;
}

#outer {
  height: 200px;
  width: 200px;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: yellow;
}

#inner {
  height: 100px;
  width: 100px;
  background-color: red;
}

#contents {
  height: 150px;
  width: 250px;
  border: 1px solid black;
  padding: 0.5rem;
  overflow: scroll;
}
```

#### JavaScript

```js
const outer = document.querySelector("#outer");
const inner = document.querySelector("#inner");
const contents = document.querySelector("#contents");
const clear = document.querySelector("#clear");
let lines = 0;

outer.addEventListener("click", (event) => {
  log(event);
});

outer.addEventListener("dblclick", (event) => {
  log(event);
});

outer.addEventListener("mouseover", (event) => {
  log(event);
});

outer.addEventListener("mouseout", (event) => {
  log(event);
});

outer.addEventListener("mouseenter", (event) => {
  log(event);
});

outer.addEventListener("mouseleave", (event) => {
  log(event);
});

function log(event) {
  const prefix = `${String(lines++).padStart(3, "0")}: `;
  const line = `${event.type}(${event.clientX}, ${event.clientY})`;
  contents.textContent = `${contents.textContent}${prefix}${line}\n`;
  contents.scrollTop = contents.scrollHeight;
}

clear.addEventListener("click", () => {
  contents.textContent = "";
  lines = 0;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UI_Events)

### Keyboard and input events

This example logs [keydown](Web-API-Element-keydown_event--7523c4fd47.md), [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and, [input](Web-API-Element-input_event--250b05ab6d.md) events. Try typing into the text area. Note that keys like <kbd>Shift</kbd> produce `keydown` events but not `input` events.

#### HTML

```html
<textarea id="story" rows="5" cols="33"></textarea>

<div id="log">
  <pre id="contents"></pre>
  <button id="clear">Clear log</button>
</div>
```

#### CSS

```css
body {
  display: flex;
  gap: 1rem;
}

#story {
  padding: 0.5rem;
}

#contents {
  height: 150px;
  width: 250px;
  border: 1px solid black;
  padding: 0.5rem;
  overflow: scroll;
}
```

#### JavaScript

```js
const story = document.querySelector("#story");
const contents = document.querySelector("#contents");
const clear = document.querySelector("#clear");
let lines = 0;

story.addEventListener("keydown", (event) => {
  log(`${event.type}(${event.key})`);
});

story.addEventListener("beforeinput", (event) => {
  log(`${event.type}(${event.data})`);
});

story.addEventListener("input", (event) => {
  log(`${event.type}(${event.data})`);
});

function log(line) {
  const prefix = `${String(lines++).padStart(3, "0")}: `;
  contents.textContent = `${contents.textContent}${prefix}${line}\n`;
  contents.scrollTop = contents.scrollHeight;
}

clear.addEventListener("click", () => {
  contents.textContent = "";
  lines = 0;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UI_Events)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UI_Events)

## See also

- [Pointer Events API](Web-API-Pointer_events--0fa76f2be1.md)
- [Touch Events](Web-API-Touch_events--71ec322369.md)
