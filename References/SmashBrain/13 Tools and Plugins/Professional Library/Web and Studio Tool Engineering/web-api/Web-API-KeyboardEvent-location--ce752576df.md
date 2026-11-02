---
title: 'MDN — KeyboardEvent: location property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/location
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a5fae799a7537be715b07e82ae94d1a5d31da5334e9e8270ecf35393bdef18b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — KeyboardEvent: location property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/location) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/location/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/location/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.KeyboardEvent.location`

## Reference text

The **`KeyboardEvent.location`** read-only property returns an
`unsigned long` representing the location of the key on the keyboard or other
input device.

Possible values are:

<table class="standard-table">
  <thead>
    <tr>
      <th>Constant</th>
      <th>Value</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>DOM_KEY_LOCATION_STANDARD</code></td>
      <td>0</td>
      <td>
        The key has only one version, or can't be distinguished between the left
        and right versions of the key, and was not pressed on the numeric keypad
        or a key that is considered to be part of the keypad.
      </td>
    </tr>
    <tr>
      <td><code>DOM_KEY_LOCATION_LEFT</code></td>
      <td>1</td>
      <td>
        The key was the left-hand version of the key; for example, the left-hand
        <kbd>Control</kbd> key was pressed on a standard 101 key US keyboard.
        This value is only used for keys that have more than one possible
        location on the keyboard.
      </td>
    </tr>
    <tr>
      <td><code>DOM_KEY_LOCATION_RIGHT</code></td>
      <td>2</td>
      <td>
        The key was the right-hand version of the key; for example, the
        right-hand <kbd>Control</kbd> key is pressed on a standard 101 key US
        keyboard. This value is only used for keys that have more than one
        possible location on the keyboard.
      </td>
    </tr>
    <tr>
      <td><code>DOM_KEY_LOCATION_NUMPAD</code></td>
      <td>3</td>
      <td>
        <p>
          The key was on the numeric keypad, or has a virtual key code that
          corresponds to the numeric keypad.
        </p>
        <div class="note">
          <p>
            <strong>Note:</strong> When <kbd>NumLock</kbd> is locked, Firefox
            always returns <code>DOM_KEY_LOCATION_NUMPAD</code> for the keys on
            the numeric pad. Otherwise, when <kbd>NumLock</kbd> is unlocked and
            the keyboard actually has a numeric keypad, Firefox always returns
            <code>DOM_KEY_LOCATION_NUMPAD</code> too. On the other hand, if the
            keyboard doesn't have a keypad, such as on a notebook computer, some
            keys become Numpad only when NumLock is locked. When such keys fires
            key events, the location attribute value depends on the key. That
            is, it must not be <code>DOM_KEY_LOCATION_NUMPAD</code>.
          </p>
        </div>
        <div class="note">
          <p>
            <strong>Note:</strong> <kbd>NumLock</kbd> key's key events indicate
            <code>DOM_KEY_LOCATION_STANDARD</code> both on Firefox and Internet
            Explorer.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td>
        <code>DOM_KEY_LOCATION_MOBILE</code>
        [Upstream template: Non-standard_inline()] *[deprecated]*
      </td>
      <td>4</td>
      <td>
        <p>
          The key was on a mobile device; this can be on either a physical
          keypad or a virtual keyboard.
        </p>
      </td>
    </tr>
    <tr>
      <td>
        <code>DOM_KEY_LOCATION_JOYSTICK</code> [Upstream template: Non-standard_inline()]
        *[deprecated]*
      </td>
      <td>5</td>
      <td>
        <p>
          The key was a button on a game controller or a joystick on a mobile
          device.
        </p>
      </td>
    </tr>
  </tbody>
</table>

## Value

A number.

## Examples

```js
function keyEvent(event) {
  console.log(`Location of key pressed: ${event.location}`);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/location)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/location)

## See also

- [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md)
