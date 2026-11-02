---
title: 'MDN — Element: scrollsnapchanging event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollsnapchanging_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fce0264e4d14c3645db812ffff5e5bacb2d147360ea8775ebe534a684025f450
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 327
upstream_status:
- experimental
---

# MDN — Element: scrollsnapchanging event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [Document: scrollend event](Web-API-Document-scrollend_event--95695a78cc.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: scrollsnapchange event](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollsnapchanging_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrollsnapchanging_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrollsnapchanging_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.scrollsnapchanging_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollsnapchanging_event)

The **`scrollsnapchanging`** event of the [Element](Web-API-Element--269bf6482f.md) interface is fired on the [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) when the browser determines a new scroll snap target is pending, i.e., it will be selected when the current scroll gesture ends.

Specifically, this event fires during a scrolling gesture, each time the user moves over potential new snap targets. For example, the user could scroll slowly by dragging their finger on a touch screen device, or hold down the mouse button on a scroll bar and move the mouse. `scrollsnapchanging` can therefore fire multiple times for each scrolling gesture.

However, it does not fire on all potential snap targets for a scrolling gesture that moves over multiple snap targets. Rather, it fires just for the last target that the snapping will potentially rest on.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("scrollsnapchanging", (event) => { })

onscrollsnapchanging = (event) => { }
```

## Event type

A [SnapEvent](Web-API-SnapEvent--7a93be6b50.md), which inherits from the generic [Event](Web-API-Event--dafe6b375e.md) type.

## Examples

### Basic usage

Let's say we have a [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md) element containing significant content that causes it to scroll:

```html
<main>
  <!-- Significant content -->
</main>
```

The `<main>` element can be turned into a scroll container that snaps to its children when scrolled using a combination of the CSS [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) property and other properties. For example:

```css
main {
  width: 250px;
  height: 450px;
  overflow: scroll;
  scroll-snap-type: block mandatory;
}
```

The following JavaScript snippet would cause the `scrollsnapchanging` event to fire on the `<main>` element when one of its children becomes a pending snap target. In the handler function, we set a `pending` class on the child referenced by the [snapTargetBlock](Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md) property, which could be used to style it differently when the event fires.

```js
scrollingElem.addEventListener("scrollsnapchanging", (event) => {
  // remove previously-set "pending" classes
  const pendingElems = document.querySelectorAll(".pending");
  pendingElems.forEach((elem) => {
    elem.classList.remove("pending");
  });

  // Set current pending snap target class to "pending"
  event.snapTargetBlock.classList.add("pending");
});
```

At the start of the function, we select all elements that previously had the `pending` class applied and remove it, so that only the most recent pending snap target is styled.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollsnapchanging_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollsnapchanging_event)

## See also

- [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) event
- [scrollend](Web-API-Document-scrollend_event--95695a78cc.md) event
- [SnapEvent](Web-API-SnapEvent--7a93be6b50.md)
- CSS [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) property
- [CSS scroll snap module](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)
- [Using scroll snap events](../web-css/Web-CSS-Guides-Scroll_snap-Using_scroll_snap_events--b5dc4c6e07.md)
- [Scroll Snap Events](https://developer.chrome.com/blog/scroll-snap-events) on developer.chrome.com (2024)
