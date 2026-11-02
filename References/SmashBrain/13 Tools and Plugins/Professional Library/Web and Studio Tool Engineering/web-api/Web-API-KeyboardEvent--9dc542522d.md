---
title: MDN — KeyboardEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c86a1254129d8de6cb42373dfa9866f8ac8058f106ada77747f02d71c261ff2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1539
---

# MDN — KeyboardEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [Element: keydown event](Web-API-Element-keydown_event--7523c4fd47.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [Event](Web-API-Event--dafe6b375e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.KeyboardEvent`

## Reference text

**`KeyboardEvent`** objects describe a user interaction with the keyboard; each event describes a single interaction between the user and a key (or combination of a key with modifier keys) on the keyboard. The event type ([keydown](Web-API-Element-keydown_event--7523c4fd47.md), [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event), or [keyup](Web-API-Element-keyup_event--239c5a6572.md)) identifies what kind of keyboard activity occurred.

> [!NOTE]
> `KeyboardEvent` events just indicate what interaction the user had with a key on the keyboard at a low level, providing no contextual meaning to that interaction. When you need to handle text input, use the [input](Web-API-Element-input_event--250b05ab6d.md) event instead. Keyboard events may not be fired if the user is using an alternate means of entering text, such as a handwriting system on a tablet or graphics tablet.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent)

## Constructor

- [KeyboardEvent()](Web-API-KeyboardEvent-KeyboardEvent--8388646708.md)
  - : Creates a new `KeyboardEvent` object.

## Constants

The `KeyboardEvent` interface defines the following constants.

### Keyboard locations

The following constants identify which part of the keyboard the key event originates from. They are accessed as `KeyboardEvent.DOM_KEY_LOCATION_STANDARD` and so forth.

<table class="standard-table">
  <caption>
    Keyboard location identifiers
  </caption>
  <thead>
    <tr>
      <th scope="col">Constant</th>
      <th scope="col">Value</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>DOM_KEY_LOCATION_STANDARD</code></td>
      <td>0x00</td>
      <td>
        <p>
          The key described by the event is not identified as being located in a
          particular area of the keyboard; it is not located on the numeric
          keypad (unless it's the NumLock key), and for keys that are duplicated
          on the left and right sides of the keyboard, the key is, for whatever
          reason, not to be associated with that location.
        </p>
        <p>
          Examples include alphanumeric keys on the standard PC 101 US keyboard,
          the NumLock key, and the space bar.
        </p>
      </td>
    </tr>
    <tr>
      <td><code>DOM_KEY_LOCATION_LEFT</code></td>
      <td>0x01</td>
      <td>
        <p>
          The key is one which may exist in multiple locations on the keyboard
          and, in this instance, is on the left side of the keyboard.
        </p>
        <p>
          Examples include the left Control key, the left Command key on a
          Macintosh keyboard, or the left Shift key.
        </p>
      </td>
    </tr>
    <tr>
      <td><code>DOM_KEY_LOCATION_RIGHT</code></td>
      <td>0x02</td>
      <td>
        <p>
          The key is one which may exist in multiple positions on the keyboard
          and, in this case, is located on the right side of the keyboard.
        </p>
        <p>
          Examples include the right Shift key and the right Alt key (Option on
          a Mac keyboard).
        </p>
      </td>
    </tr>
    <tr>
      <td><code>DOM_KEY_LOCATION_NUMPAD</code></td>
      <td>0x03</td>
      <td>
        <p>
          The key is located on the numeric keypad, or is a virtual key
          associated with the numeric keypad if there's more than one place the
          key could originate from. The NumLock key does not fall into this
          group and is always encoded with the location
          <code>DOM_KEY_LOCATION_STANDARD</code>.
        </p>
        <p>
          Examples include the digits on the numeric keypad, the keypad's Enter
          key, and the decimal point on the keypad.
        </p>
      </td>
    </tr>
  </tbody>
</table>

## Instance properties

_This interface also inherits properties of its parents, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [KeyboardEvent.altKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/altKey) *[read-only]*
  - : Returns a boolean value that is `true` if the <kbd>Alt</kbd> (<kbd>Option</kbd> or <kbd>⌥</kbd> on macOS) key was active when the key event was generated.

- [KeyboardEvent.code](Web-API-KeyboardEvent-code--efc9a0a09c.md) *[read-only]*
  - : Returns a string with the code value of the physical key represented by the event.

    > [!WARNING]
    > This ignores the user's keyboard layout, so that if the user presses the key at the "Y" position in a QWERTY keyboard layout (near the middle of the row above the home row), this will always return "KeyY", even if the user has a QWERTZ keyboard (which would mean the user expects a "Z" and all the other properties would indicate a "Z") or a Dvorak keyboard layout (where the user would expect an "F"). If you want to display the correct keystrokes to the user, you can use [Keyboard.getLayoutMap()](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard/getLayoutMap).

- [KeyboardEvent.ctrlKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/ctrlKey) *[read-only]*
  - : Returns a boolean value that is `true` if the <kbd>Ctrl</kbd> key was active when the key event was generated.

- [KeyboardEvent.isComposing](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/isComposing) *[read-only]*
  - : Returns a boolean value that is `true` if the event is fired between after `compositionstart` and before `compositionend`.
- [KeyboardEvent.key](Web-API-KeyboardEvent-key--1d6348361e.md) *[read-only]*
  - : Returns a string representing the key value of the key represented by the event.
- [KeyboardEvent.location](Web-API-KeyboardEvent-location--ce752576df.md) *[read-only]*
  - : Returns a number representing the location of the key on the keyboard or other input device. A list of the constants identifying the locations is shown above in [Keyboard locations](#keyboard_locations).
- [KeyboardEvent.metaKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/metaKey) *[read-only]*
  - : Returns a boolean value that is `true` if the <kbd>Meta</kbd> key (on Mac keyboards, the <kbd>⌘ Command</kbd> key; on Windows keyboards, the Windows key (<kbd>⊞</kbd>)) was active when the key event was generated.

- [KeyboardEvent.repeat](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat) *[read-only]*
  - : Returns a boolean value that is `true` if the key is being held down such that it is automatically repeating.
- [KeyboardEvent.shiftKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/shiftKey) *[read-only]*
  - : Returns a boolean value that is `true` if the <kbd>Shift</kbd> key was active when the key event was generated.

### Obsolete properties

- [KeyboardEvent.charCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/charCode) *[deprecated]* *[read-only]*
  - : Returns a number representing the Unicode reference number of the key; this property is used only by the `keypress` event. For keys whose `char` property contains multiple characters, this is the Unicode value of the first character in that property. In Firefox 26 this returns codes for printable characters.

- [KeyboardEvent.keyCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode) *[deprecated]* *[read-only]*
  - : Returns a number representing a system and implementation dependent numerical code identifying the unmodified value of the pressed key.

- [KeyboardEvent.keyIdentifier](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyIdentifier) [Upstream template: Non-standard_inline] *[deprecated]* *[read-only]*
  - : This property is non-standard and has been deprecated in favor of [KeyboardEvent.key](Web-API-KeyboardEvent-key--1d6348361e.md). It was part of an old version of DOM Level 3 Events.

## Instance methods

_This interface also inherits methods of its parents, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [KeyboardEvent.getModifierState()](Web-API-KeyboardEvent-getModifierState--2272adee15.md)
  - : Returns a boolean value indicating if a modifier key such as <kbd>Alt</kbd>, <kbd>Shift</kbd>, <kbd>Ctrl</kbd>, or <kbd>Meta</kbd>, was pressed when the event was created.

### Obsolete methods

- [KeyboardEvent.initKeyboardEvent()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/initKeyboardEvent) *[deprecated]*
  - : Initializes a `KeyboardEvent` object. This is now deprecated. You should instead use the [KeyboardEvent()](Web-API-KeyboardEvent-KeyboardEvent--8388646708.md) constructor.

## Events

The following events are based on the `KeyboardEvent` type. In the list below, each event links to the documentation for the `Element` handler for the event, which applies generally to all of the recipients, including [Element](Web-API-Element--269bf6482f.md), [Document](Web-API-Document--50ea3a2869.md), and [Window](Web-API-Window--0813be973f.md).

- [keydown](Web-API-Element-keydown_event--7523c4fd47.md)
  - : A key has been pressed.
- [keyup](Web-API-Element-keyup_event--239c5a6572.md)
  - : A key has been released.

### Obsolete events

- [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event) *[deprecated]*
  - : A key that normally produces a character value has been pressed. This event was highly device-dependent and is obsolete. You should not use it.

## Usage notes

There are three types of keyboard events: [keydown](Web-API-Element-keydown_event--7523c4fd47.md), [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event), and [keyup](Web-API-Element-keyup_event--239c5a6572.md). For most keys, Gecko dispatches a sequence of key events like this:

1. When the key is first pressed, the `keydown` event is sent.
2. If the key is not a modifier key, the `keypress` event is sent.
3. When the user releases the key, the `keyup` event is sent.

### Special cases

Some keys toggle the state of an indicator light; these include keys such as Caps Lock, Num Lock, and Scroll Lock. On Windows and Linux, these keys dispatch only the `keydown` and `keyup` events.

> [!NOTE]
> On Linux, Firefox 12 and earlier also dispatched the `keypress` event for these keys.

However, a limitation of the macOS event model causes Caps Lock to dispatch only the `keydown` event. Num Lock was supported on some older laptop models (2007 models and older), but since then, macOS hasn't supported Num Lock even on external keyboards. On older MacBooks with a Num Lock key, that key doesn't generate any key events. Gecko does support the Scroll Lock key if an external keyboard which has an F14 key is connected. In certain older versions of Firefox, this key generated a `keypress` event; this inconsistent behavior was [Firefox bug 602812](https://bugzil.la/602812).

### Auto-repeat handling

When a key is pressed and held down, it begins to auto-repeat. This results in a sequence of events similar to the following being dispatched:

1. `keydown`
2. `keypress`
3. `keydown`
4. `keypress`
5. <\<repeating until the user releases the key>>
6. `keyup`

This is what the DOM Level 3 specification says should happen. There are some caveats, however, as described below.

#### Auto-repeat on some GTK environments such as Ubuntu 9.4

In some GTK-based environments, auto-repeat dispatches a native key-up event automatically during auto-repeat, and there's no way for Gecko to know the difference between a repeated series of key presses and an auto-repeat. On those platforms, then, an auto-repeat key will generate the following sequence of events:

1. `keydown`
2. `keypress`
3. `keyup`
4. `keydown`
5. `keypress`
6. `keyup`
7. <\<repeating until the user releases the key>>
8. `keyup`

In these environments, unfortunately, there's no way for web content to tell the difference between auto-repeating keys and keys that are just being pressed repeatedly.

## Example

```js
document.addEventListener("keydown", (event) => {
  const keyName = event.key;

  if (keyName === "Control") {
    // do not alert when only Control key is pressed.
    return;
  }

  if (event.ctrlKey) {
    // Even though event.key is not 'Control' (e.g., 'a' is pressed),
    // event.ctrlKey may be true if Ctrl key is pressed at the same time.
    alert(`Combination of ctrlKey + ${keyName}`);
  } else {
    alert(`Key pressed ${keyName}`);
  }
});

document.addEventListener("keyup", (event) => {
  const keyName = event.key;

  // As the user releases the Ctrl key, the key is no longer active,
  // so event.ctrlKey is false.
  if (keyName === "Control") {
    alert("Control key was released");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent)

The `KeyboardEvent` interface specification went through numerous draft versions, first under DOM Events Level 2 where it was dropped as no consensus arose, then under DOM Events Level 3. This led to the implementation of non-standard initialization methods, the early DOM Events Level 2 version, `KeyboardEvent.initKeyEvent()` by Gecko browsers and the early DOM Events Level 3 version, [KeyboardEvent.initKeyboardEvent()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/initKeyboardEvent) by others. Both have been superseded by the modern usage of a constructor: [KeyboardEvent()](Web-API-KeyboardEvent-KeyboardEvent--8388646708.md).

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent)

### Compatibility notes

- As of Firefox 65, the `keypress` event is no longer fired for [non-printable keys](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode#non-printable_keys_function_keys) ([Firefox bug 968056](https://bugzil.la/968056)), except for the <kbd>Enter</kbd> key, and the <kbd>Shift</kbd> + <kbd>Enter</kbd> and <kbd>Ctrl</kbd> + <kbd>Enter</kbd> key combinations (these were kept for cross-browser compatibility purposes).

## See also

- [KeyboardEvent.code](Web-API-KeyboardEvent-code--efc9a0a09c.md).
- [KeyboardEvent.key](Web-API-KeyboardEvent-key--1d6348361e.md).
- [KeyboardEvent.getModifierState()](Web-API-KeyboardEvent-getModifierState--2272adee15.md)
