---
title: 'MDN — Document: scrollsnapchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollsnapchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6189bdbd872107b35fcbb9136bced875ce4e7e370f3865230f093addcc9d3eb0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
upstream_status:
- experimental
---

# MDN — Document: scrollsnapchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: scrollend event](Web-API-Document-scrollend_event--95695a78cc.md) · [Document: scrollsnapchanging event](Web-API-Document-scrollsnapchanging_event--07bda2ac77.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: scrollsnapchange event](Web-API-Element-scrollsnapchange_event--fe58395eb1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollsnapchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/scrollsnapchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/scrollsnapchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Document.scrollsnapchange_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollsnapchange_event)

The **`scrollsnapchange`** event of the [Document](Web-API-Document--50ea3a2869.md) interface is fired on the document [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) at the end of a scrolling operation when a new scroll snap target is selected.

This event works in much the same way as the [Element](Web-API-Element--269bf6482f.md) interface's [`scrollsnapchange`](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) event, except that the overall HTML document has to be set as the scroll snap container (i.e., [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) is set on the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("scrollsnapchange", (event) => { })

onscrollsnapchange = (event) => { }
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

The `<main>` element can be turned into a scroll container using a combination of CSS properties, for example:

```css
main {
  width: 250px;
  height: 450px;
  overflow: scroll;
}
```

We can then implement scroll snapping behavior on the scrolling content by specifying the [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) property on the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element:

```css
html {
  scroll-snap-type: block mandatory;
}
```

The following JavaScript snippet would cause the `scrollsnapchange` event to fire on the HTML document when a child of the `<main>` element becomes a newly-selected snap target. In the handler function, we set a `selected` class on the child referenced by the [SnapEvent.snapTargetBlock](Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md), which could be used to style it to look like it has been selected (for example, with an animation) when the event fires.

```js
document.addEventListener("scrollsnapchange", (event) => {
  event.snapTargetBlock.classList.add("selected");
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollsnapchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollsnapchange_event)

## See also

- [scrollsnapchanging](Web-API-Document-scrollsnapchanging_event--07bda2ac77.md) event
- [scrollend](Web-API-Document-scrollend_event--95695a78cc.md) event
- [SnapEvent](Web-API-SnapEvent--7a93be6b50.md)
- CSS [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) property
- [CSS scroll snap module](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)
- [Using scroll snap events](../web-css/Web-CSS-Guides-Scroll_snap-Using_scroll_snap_events--b5dc4c6e07.md)
- [Scroll Snap Events](https://developer.chrome.com/blog/scroll-snap-events) on developer.chrome.com (2024)
