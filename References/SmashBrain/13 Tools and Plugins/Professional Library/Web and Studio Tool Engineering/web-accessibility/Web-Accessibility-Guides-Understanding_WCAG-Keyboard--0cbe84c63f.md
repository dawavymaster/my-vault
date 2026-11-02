---
title: MDN — Keyboard accessible
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Keyboard
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0eaf9cc75abab1576ae209f8f2814ee7b4b9f959a5ca9d74a415e70f4edf5b7f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 821
---

# MDN — Keyboard accessible

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: keydown event](../web-api/Web-API-Element-keydown_event--7523c4fd47.md) · [Element: keyup event](../web-api/Web-API-Element-keyup_event--239c5a6572.md) · [`:focus` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) · [`:focus-visible` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md) · [`tabindex` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Keyboard) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/guides/understanding_wcag/keyboard/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/guides/understanding_wcag/keyboard/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

To be fully accessible, a web page must be operable by someone using only a keyboard to access and control it. This includes users of screen readers, but can also include users who have trouble operating a pointing device such as a mouse or trackball, or whose mouse is not working at the moment, or who prefer to use a keyboard for input whenever possible.

## Focusable elements should have interactive semantics

If an element can be focused using the keyboard, then it should be interactive; that is, the user should be able to do something to it and produce a change of some kind (for example, activating a link or changing an option).

> [!NOTE]
> One important exception to this rule is if the element has `role="document"` applied to it, **inside** an interactive context (such as `role="application"`). In such a case, focusing the nested document is the only way of returning assistive technology to a non-interactive state (often called "browse mode").

Most interactive elements are focusable by default; you can make an element focusable by adding a `tabindex=0` attribute value to it. However, you should only add `tabindex` if you have also made the element interactive, for example, by defining appropriate event handlers keyboard events.

### See also

- [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) global HTML attribute
- Element: [keydown event](../web-api/Web-API-Element-keydown_event--7523c4fd47.md)
- Element: [keyup event](../web-api/Web-API-Element-keyup_event--239c5a6572.md)

## Avoid using `tabindex` attribute greater than zero

The `tabindex` attribute indicates that an element is focusable using the keyboard. A value of zero indicates that the element is part of the default focus order, which is based on the ordering of elements in the HTML document. A positive value puts the element ahead of those in the default ordering; elements with positive values are focused in the order of their `tabindex` values (1, then 2, then 3, etc.).

This creates confusion for keyboard-only users when the focus order differs from the logical order of the page. A better strategy is to structure the HTML document so that focusable elements are in a logical order, without the need to re-order them with positive `tabindex` values.

### See also

- [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) global HTML attribute
- [Understanding focus order](https://www.w3.org/WAI/WCAG21/Understanding/focus-order.html)
- [Don't use tabindex greater than 0](https://adrianroselli.com/2014/11/dont-use-tabindex-greater-than-0.html)

## Clickable elements must be focusable and should have interactive semantics

If an element can be clicked with a pointing device, such as a mouse, then it should also be focusable using the keyboard, and the user should be able to do something by interacting with it.

An element is clickable if it has an `onclick` event handler defined. You can make it focusable by adding a `tabindex=0` attribute value to it. You can make it operable with the keyboard by defining an `onkeydown` event handler; in most cases, the action taken by event handler should be the same for both types of events.

### See also

- [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) global HTML attribute
- Element: [keydown event](../web-api/Web-API-Element-keydown_event--7523c4fd47.md)
- Element: [keyup event](../web-api/Web-API-Element-keyup_event--239c5a6572.md)

## Interactive elements must be able to be activated using a keyboard

If the user can interact with an element using touch or a pointing device, then the element should also support interacting using the keyboard. That is, if you have defined event handlers for touch or click events, you should also define them for keyboard events. The keyboard event handlers should enable effectively the same interaction as the touch or click handlers.

### See also

- Element: [keydown event](../web-api/Web-API-Element-keydown_event--7523c4fd47.md)
- Element: [keyup event](../web-api/Web-API-Element-keyup_event--239c5a6572.md)

## Interactive elements must be focusable

If the user can interact with an element (for example, using touch or a pointing device), then it should be focusable using the keyboard. You can make it focusable by adding a `tabindex=0` attribute value to it. That will add the element to the list of elements that can be focused by pressing the <kbd>Tab</kbd> key, in the sequence of such elements as defined in the HTML document.

### See also

- [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) global HTML attribute

## Focusable element must have focus styling

Any element that can receive keyboard focus should have visible styling that indicates when the element is focused. You can do this with the [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) and [:focus-visible](../web-css/Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md) CSS pseudo-classes.

Standard focusable elements such as links and input fields are given special styling by the browser by default, so you might not need to specify focus styling for such elements, unless you want the focus styling to be more distinctive.

If you create your own focusable components, be sure that you also define focus styling for them.

### See also

- [Using CSS to change the presentation of a UI component when it receives focus](https://www.w3.org/WAI/WCAG21/Techniques/css/C15.html)
