---
title: 'MDN — ARIA: aria-pressed attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-pressed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 887c8d73b4dc4eede774a909b97388acf005d1dd9ded51e0a8655c3df3ddc66e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 444
---

# MDN — ARIA: aria-pressed attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaPressed property](../web-api/Web-API-Element-ariaPressed--7737b325d5.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaPressed property](../web-api/Web-API-ElementInternals-ariaPressed--6e0a3dd454.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: aria-selected attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-pressed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-pressed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-pressed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-pressed`

## Reference text

The `aria-pressed` attribute indicates the current "pressed" state of a toggle button.

## Description

Adding `aria-pressed` to an element with a role of [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) turns the button into a toggle button. The `aria-pressed` attribute is only relevant for toggle buttons. It represents the button's current "pressed" state.

The value is "tri-state", meaning the value can be set to `true`, `false`, `mixed`, or `undefined` values. In the case of `aria-pressed`, like most tri-state value types, the default value is `undefined`.

Toggle buttons require a full press-and-release cycle to change their value. Pressing and releasing it once changes the value to `true`. If it's pressed and released again, the value changes back to `false`.

A value of `mixed` means that the values of more than one item controlled by the button do not all share the same value.

Do not change the contents of the label on a toggle when the state changes. If a button label says "pause", do not change it to "play" when pressed. In this example, when the pressed state is true, the label remains "Pause" so a screen reader would say something like "Pause toggle button pressed".

```html
<button aria-pressed="false">Pause</button>
```

If you want the label to toggle between "Paused" and "Play", don't use `aria-pressed`.

The first rule of ARIA use is "if you can use a native feature with the semantics and behavior you require already built in, instead of repurposing an element and adding an ARIA role, state or property to make it accessible, then do so." If we employ native HTML semantics with [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), we can toggle the label instead of toggling the pressed state, removing the need for the `aria-pressed` attribute.

## Values

- `false`
  - : The button supports being pressed but is not currently pressed.
- `mixed`
  - : Indicates a mixed mode value for a tri-state toggle button.
- `true`
  - : The button is pressed.
- `undefined` (default)
  - : The element does not support being pressed.

## Associated interfaces

- [Element.ariaPressed](../web-api/Web-API-Element-ariaPressed--7737b325d5.md)
  - : The [`ariaPressed`](../web-api/Web-API-Element-ariaPressed--7737b325d5.md) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-pressed` attribute.
- [ElementInternals.ariaPressed](../web-api/Web-API-ElementInternals-ariaPressed--6e0a3dd454.md)
  - : The [`ariaPressed`](../web-api/Web-API-ElementInternals-ariaPressed--6e0a3dd454.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-pressed` attribute.

## Associated roles

Used in roles:

- [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-pressed)

## See also

- [`<input type="button">`](../web-html/Web-HTML-Reference-Elements-input-button--2ecae0da2a.md)
- [`<input type="submit">`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md)
- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)
- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
