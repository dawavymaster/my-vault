---
title: 'MDN — Element: ariaPressed property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPressed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: acc30915022635a60dc94cff76c5b0e77e389f16cb375a41855e541c7d950321
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — Element: ariaPressed property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [ARIA: aria-pressed attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) · [ARIA: button role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPressed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariapressed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariapressed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaPressed`

## Reference text

The **`ariaPressed`** property of the [Element](Web-API-Element--269bf6482f.md) interface reflects the value of the [`aria-pressed`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) attribute, which indicates the current "pressed" state of toggle buttons.

> [!NOTE]
> Where possible use an HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with `type="button"` or the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element as these have built-in semantics and do not require ARIA attributes.

## Value

A string with one of the following values:

- `"true"`
  - : The element is pressed.
- `"false"`
  - : The element supports being pressed but is not currently pressed.
- `"mixed"`
  - : Indicates a mixed mode value for a tri-state toggle button.
- `"undefined"`
  - : The element does not support being pressed.

## Examples

In this example the `aria-pressed` attribute on the element with an ID of `saveChanges` is set to "false" indicating that this input is currently not pressed. Using `ariaPressed` we update the value to "true".

```html
<div id="saveChanges" tabindex="0" role="button" aria-pressed="false">Save</div>
```

```js
let el = document.getElementById("saveChanges");
console.log(el.ariaPressed); // "false"
el.ariaPressed = "true";
console.log(el.ariaPressed); // "true"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPressed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPressed)

## See also

- [ARIA: button role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md)
