---
title: 'MDN — Element: scroll event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/scroll_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 94104f5d0a338eaf0c1bcdbb0251140a9e58bc44f18bbcdc0d2df3d496820a5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — Element: scroll event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Throttle](../glossary/Glossary-Throttle--11f4ec9068.md) · [Document: scroll event](Web-API-Document-scroll_event--70a73e1bf2.md) · [Document: scrollend event](Web-API-Document-scrollend_event--95695a78cc.md) · [Element: scrollend event](Web-API-Element-scrollend_event--69da7c7414.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/scroll_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scroll_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scroll_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.scroll_event`

## Reference text

The **`scroll`** event fires when an element has been scrolled.
To detect when scrolling has completed, see the [scrollend](Web-API-Element-scrollend_event--69da7c7414.md) event of `Element`.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("scroll", (event) => { })

onscroll = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

The following examples show how to use the `scroll` event with an event listener and with the `onscroll` event handler property.
The [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) method is used to [throttle](../glossary/Glossary-Throttle--11f4ec9068.md) the event handler because `scroll` events can fire at a high rate.
For additional examples that use [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md), see the `Document` [scroll](Web-API-Document-scroll_event--70a73e1bf2.md) event page.

### Using `scroll` with an event listener

The following example shows how to use the `scroll` event to detect when the user is scrolling inside an element:

```html
<div id="scroll-box">
  <p>Scroll me!</p>
</div>
<p id="output">Waiting on scroll events...</p>
```

```css
#scroll-box {
  overflow: scroll;
  height: 100px;
  width: 100px;
  float: left;
}

#scroll-box p {
  height: 200px;
  width: 200px;
}

#output {
  text-align: center;
}
```

```js
const element = document.querySelector("div#scroll-box");
const output = document.querySelector("p#output");

element.addEventListener("scroll", (event) => {
  output.textContent = "Scroll event fired!";
  setTimeout(() => {
    output.textContent = "Waiting on scroll events...";
  }, 1000);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scroll_event)

### Using `onscroll` event handler property

The following example shows how to use the `onscroll` event handler property to detect when the user is scrolling:

```html
<div id="scroll-box">
  <p>Scroll me!</p>
</div>
<p id="output">Waiting on scroll events...</p>
```

```css
#scroll-box {
  overflow: scroll;
  height: 100px;
  width: 100px;
  float: left;
}

#scroll-box p {
  height: 200px;
  width: 200px;
}

#output {
  text-align: center;
}
```

```js
const element = document.querySelector("div#scroll-box");
const output = document.querySelector("p#output");

element.onscroll = (event) => {
  output.textContent = "Element scroll event fired!";
  setTimeout(() => {
    output.textContent = "Waiting on scroll events...";
  }, 1000);
};
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scroll_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scroll_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scroll_event)

## See also

- [Element `scrollend` event](Web-API-Element-scrollend_event--69da7c7414.md)
- [Document `scroll` event](Web-API-Document-scroll_event--70a73e1bf2.md)
- [Document `scrollend` event](Web-API-Document-scrollend_event--95695a78cc.md)
