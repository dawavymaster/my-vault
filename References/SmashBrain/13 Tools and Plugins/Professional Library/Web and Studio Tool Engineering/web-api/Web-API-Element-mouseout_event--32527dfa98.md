---
title: 'MDN — Element: mouseout event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseout_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fee968c86c87bae81a0df5f72460e79e2463ba311a3c1f2772d6c995be7ebabc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
---

# MDN — Element: mouseout event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseout_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/mouseout_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/mouseout_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.mouseout_event`

## Reference text

The **`mouseout`** event is fired at an [Element](Web-API-Element--269bf6482f.md) when a pointing device (usually a mouse) is used to move the cursor so that it is no longer contained within the element or one of its children.

`mouseout` is also delivered to an element if the cursor enters a child element, because the child element obscures the visible area of the element.

If the target element has child elements, `mouseout` and `mouseover` events fire as the mouse moves over the boundaries of these elements too, not just the target element itself. Usually, [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md) and [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) events' behavior is more sensible, because they are not affected by moving into child elements.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("mouseout", (event) => { })

onmouseout = (event) => { }
```

## Event type

A [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseout_event)

## Examples

The following examples show the use of the `mouseout` event.

### mouseout and mouseleave

The following example illustrates the difference between `mouseout` and [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) events. The `mouseleave` event is added to the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) to color the list purple whenever the mouse exits the `<ul>`. `mouseout` is added to the list to color the targeted element orange when the mouse exits it.

When you try this out, you'll find that `mouseout` is delivered to the individual list items, while `mouseleave` goes to the overall list, courtesy of the hierarchy of the items and the fact that list items obscure the underlying `<ul>`.

#### HTML

```html
<ul id="test">
  <li>item 1</li>
  <li>item 2</li>
  <li>item 3</li>
</ul>
```

#### JavaScript

```js
const test = document.getElementById("test");

// Briefly make the list purple when the mouse moves off the
// <ul> element
test.addEventListener("mouseleave", (event) => {
  // highlight the mouseleave target
  event.target.style.color = "purple";

  // reset the color after a short delay
  setTimeout(() => {
    event.target.style.color = "";
  }, 1000);
});

// Briefly make an <li> orange when the mouse moves off of it
test.addEventListener("mouseout", (event) => {
  // highlight the mouseout target
  event.target.style.color = "orange";

  // reset the color after a short delay
  setTimeout(() => {
    event.target.style.color = "";
  }, 500);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseout_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseout_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseout_event)

## See also

- [Learn: Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
- [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
