---
title: 'MDN — Element: contextmenu event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/contextmenu_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d890827f6150874749df567366166f8b01b45c947edcedaabf96c79f89dd057
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — Element: contextmenu event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Element: auxclick event](Web-API-Element-auxclick_event--7020df6a04.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/contextmenu_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/contextmenu_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/contextmenu_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.contextmenu_event`

## Reference text

The **`contextmenu`** event fires when the user attempts to open a context menu. This event is typically triggered by clicking the right mouse button, or by pressing the context menu key.

In the latter case, the context menu is displayed at the bottom left of the focused element, unless the element is a tree, in which case the context menu is displayed at the bottom left of the current row.

Any right-click event that is not disabled (by calling the click event's [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) method) will result in a `contextmenu` event being fired at the targeted element.

> [!NOTE]
> An exception to this in Firefox: if the user holds down the <kbd>Shift</kbd> key while right-clicking, then the context menu will be shown without a `contextmenu` event being fired.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("contextmenu", (event) => { })

oncontextmenu = (event) => { }
```

## Event type

A [PointerEvent](Web-API-PointerEvent--df12ce172a.md). Inherits from [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/contextmenu_event)

> [!NOTE]
> In earlier versions of the specification, the event type for this event was a [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md). Check [browser compatibility](#browser_compatibility) for more information.

## Examples

### Canceling the `contextmenu` event

In this example, the default action of the `contextmenu` event is canceled using `preventDefault()` when the `contextmenu` event is fired at the first paragraph. As a result, the first paragraph will do nothing when right-clicked, while the second paragraph will show the standard context menu offered by your browser.

> [!NOTE]
> In Firefox, if you hold down the <kbd>Shift</kbd> key while right-clicking, then the context menu is shown without the `contextmenu` event being fired. Therefore, canceling the event does not stop the context menu from being shown.

#### HTML

```html
<p id="noContextMenu">The context menu has been disabled on this paragraph.</p>
<p>But it has not been disabled on this one.</p>
```

#### JavaScript

```js
const noContext = document.getElementById("noContextMenu");

noContext.addEventListener("contextmenu", (e) => {
  e.preventDefault();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/contextmenu_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/contextmenu_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/contextmenu_event)

## See also

- [Learn: Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [auxclick](Web-API-Element-auxclick_event--7020df6a04.md)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)
- [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
