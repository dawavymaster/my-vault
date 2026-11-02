---
title: 'MDN — KeyboardEvent: key property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 419963af952aede0f80a5d4b9a544d398a06e18cdec6a0ee8a675a5a0cb143ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 990
---

# MDN — KeyboardEvent: key property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: beforeinput event](Web-API-Element-beforeinput_event--12027d4ebf.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [Element: keydown event](Web-API-Element-keydown_event--7523c4fd47.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/key/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/key/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.KeyboardEvent.key`

## Reference text

The [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md) interface's **`key`** read-only property returns the value of the key pressed by the user, taking into consideration the state of modifier keys such as <kbd>Shift</kbd> as well as the keyboard locale and layout.

## Value

A string.

Its value is determined as follows:

- If the pressed key has a printed representation, the returned value is a non-empty Unicode character string containing the printable representation of the key. For example: if the pressed key is the <kbd>Space</kbd> key, the returned value is a single space (`" "`). If the pressed key is the <kbd>B</kbd> key, the returned value is the string `"b"`. However, if the <kbd>Shift</kbd> key is pressed at the same time (so [shiftKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/shiftKey) is `true`), the returned value is the string `"B"`.
- If the pressed key is a control or special character, the returned value is one of the [pre-defined key values](Web-API-UI_Events-Keyboard_event_key_values--f808a45050.md).
- If the `KeyboardEvent` represents the press of a [dead key](https://en.wikipedia.org/wiki/Dead_key), the key value must be `"Dead"`.
- Some specialty keyboard keys (such as the extended keys for controlling media on multimedia keyboards) don't generate key codes on Windows; instead, they trigger `WM_APPCOMMAND` events. These events get mapped to DOM keyboard events, and are listed among the "Virtual key codes" for Windows, even though they aren't actually key codes.
- If the key cannot be identified, the returned value is `Unidentified`.

> [!CALLOUT]
>
> [See a full list of key values](Web-API-UI_Events-Keyboard_event_key_values--f808a45050.md).

## KeyboardEvent sequence

Every `KeyboardEvent` is fired in a pre-determined sequence. For a given key press, the sequence of `KeyboardEvent`s fired is as follows assuming that [Event.preventDefault](Web-API-Event-preventDefault--09dc14c50e.md) is not called:

1. A [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event is first fired. If the key is held down further and the key produces a character key, then the event continues to be emitted in a platform implementation dependent interval and the [KeyboardEvent.repeat](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat) read-only property is set to `true`.
2. If the key produces a character key that would result in a character being inserted into possibly an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) or an element with [HTMLElement.contentEditable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/contentEditable) set to true, the [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and [input](Web-API-Element-input_event--250b05ab6d.md) event types are fired in that order. Note that some other implementations may fire [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event) event if supported. The events will be fired repeatedly while the key is held down.
3. A [keyup](Web-API-Element-keyup_event--239c5a6572.md) event is fired once the key is released. This completes the process.

In sequence 1 & 3, the `KeyboardEvent.key` attribute is defined and is set appropriately to a value according to the rules defined earlier.

## KeyboardEvent sequence example

Consider the event sequence generated when we interact with the <kbd>Shift</kbd> and the <kbd>2</kbd> key using a U.S keyboard layout as compared to when we do so using a UK keyboard layout.

Try experimenting using the following two test cases:

1. Press and hold the <kbd>Shift</kbd> key, then press <kbd>2</kbd> and release it. Next, release the <kbd>Shift</kbd> key.
2. Press and hold the <kbd>Shift</kbd> key, then press and hold <kbd>2</kbd>. Release the <kbd>Shift</kbd> key. Finally, release <kbd>2</kbd>.

### HTML

```html
<div class="fx">
  <div>
    <textarea rows="5" name="test-target" id="test-target"></textarea>
    <button type="button" name="btn-reset" id="btn-reset">Reset</button>
  </div>
  <div class="flex">
    <pre id="console-log"></pre>
  </div>
</div>
```

### CSS

```css
.fx {
  -webkit-display: flex;
  display: flex;
  margin-left: -20px;
  margin-right: -20px;
}

.fx > div {
  padding-left: 20px;
  padding-right: 20px;
}

.fx > div:first-child {
  width: 30%;
}

.flex {
  -webkit-flex: 1;
  flex: 1;
}

#test-target {
  display: block;
  width: 100%;
  margin-bottom: 10px;
}
```

### JavaScript

```js
const textarea = document.getElementById("test-target");
const consoleLog = document.getElementById("console-log");
const btnReset = document.getElementById("btn-reset");

function logMessage(message) {
  consoleLog.innerText += `${message}\n`;
}

textarea.addEventListener("keydown", (e) => {
  if (!e.repeat) {
    logMessage(`Key "${e.key}" pressed [event: keydown]`);
  } else {
    logMessage(`Key "${e.key}" repeating [event: keydown]`);
  }
});

textarea.addEventListener("beforeinput", (e) => {
  logMessage(`Key "${e.data}" about to be input [event: beforeinput]`);
});

textarea.addEventListener("input", (e) => {
  logMessage(`Key "${e.data}" input [event: input]`);
});

textarea.addEventListener("keyup", (e) => {
  logMessage(`Key "${e.key}" released [event: keyup]`);
});

btnReset.addEventListener("click", (e) => {
  let child = consoleLog.firstChild;
  while (child) {
    consoleLog.removeChild(child);
    child = consoleLog.firstChild;
  }
  textarea.value = "";
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key)

> [!NOTE]
> On browsers that don't fully implement the [InputEvent](Web-API-InputEvent--bf02e803f9.md) interface which is used for the [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and [input](Web-API-Element-input_event--250b05ab6d.md) events, you may get incorrect output on those lines of the log output.

### Case 1

When the shift key is pressed, a [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event is first fired, and the `key` property value is set to the string `Shift`. As we keep holding this key, the [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event does not continue to fire repeatedly because it does not produce a character key.

When `key 2` is pressed, another [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event is fired for this new key press, and the `key` property value for the event is set to the string `@` for the U.S keyboard type and `"` for the UK keyboard type, because of the active modifier `shift` key. The [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and [input](Web-API-Element-input_event--250b05ab6d.md) events are fired next because a character key has been produced.

As we release the `key 2`, a [keyup](Web-API-Element-keyup_event--239c5a6572.md) event is fired and the `key` property will maintain the string values `@` and `"` for the different keyboard layouts respectively.

As we finally release the `shift` key, another [keyup](Web-API-Element-keyup_event--239c5a6572.md) event is fired for it, and the key attribute value remains `Shift`.

### Case 2

When the shift key is pressed, a [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event is first fired, and the `key` property value is set to be the string `Shift`. As we keep holding this key, the [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event does not continue to fire repeatedly because it produced no character key.

When `key 2` is pressed, another [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event is fired for this new key press, and the `key` property value for the event is set to be the string `@` for the U.S keyboard type and `"` for the UK keyboard type, because of the active modifier `shift` key. The [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and [input](Web-API-Element-input_event--250b05ab6d.md) events are fired next because a character key has been produced. As we keep holding the key, the [keydown](Web-API-Element-keydown_event--7523c4fd47.md) event continues to fire repeatedly and the [KeyboardEvent.repeat](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat) property is set to `true`. The [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and [input](Web-API-Element-input_event--250b05ab6d.md) events are fired repeatedly as well.

As we release the `shift` key, a [keyup](Web-API-Element-keyup_event--239c5a6572.md) event is fired for it, and the key attribute value remains `Shift`. At this point, notice that the `key` property value for the repeating keydown event of the `key 2` key press is now "2" because the modifier `shift` key is no longer active. The same goes for the [InputEvent.data](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/data) property of the [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md) and [input](Web-API-Element-input_event--250b05ab6d.md) events.

As we finally release the `key 2`, a [keyup](Web-API-Element-keyup_event--239c5a6572.md) event is fired but the `key` property will be set to the string value `2` for both keyboard layouts because the modifier `shift` key is no longer active.

## Examples

This example uses [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for [keydown](Web-API-Element-keydown_event--7523c4fd47.md) events. When they occur, the key's value is checked to see if it's one of the keys the code is interested in, and if it is, it gets processed in some way (possibly by steering a spacecraft, perhaps by changing the selected cell in a spreadsheet).

```js
window.addEventListener("keydown", (event) => {
  if (event.defaultPrevented) {
    return; // Do nothing if the event was already processed
  }

  switch (event.key) {
    case "ArrowDown":
      // Do something for "down arrow" key press.
      break;
    case "ArrowUp":
      // Do something for "up arrow" key press.
      break;
    case "ArrowLeft":
      // Do something for "left arrow" key press.
      break;
    case "ArrowRight":
      // Do something for "right arrow" key press.
      break;
    case "Enter":
      // Do something for "enter" or "return" key press.
      break;
    case " ":
      // Do something for "space" key press.
      break;
    case "Escape":
      // Do something for "esc" key press.
      break;
    default:
      return; // Quit when this doesn't handle the key event.
  }

  // Cancel the default action to avoid it being handled twice
  event.preventDefault();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key)
