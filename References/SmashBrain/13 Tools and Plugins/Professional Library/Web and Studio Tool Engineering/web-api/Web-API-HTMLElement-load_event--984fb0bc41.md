---
title: 'MDN — HTMLElement: load event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/load_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09f1b63088fa4b6ec26beb7dc4b7f5f5e30b078d18beebf853e69afee45d3829
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 420
---

# MDN — HTMLElement: load event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md) · [HTMLImageElement: complete property](Web-API-HTMLImageElement-complete--0df61d776f.md) · [HTMLImageElement: naturalWidth property](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/load_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/load_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/load_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLElement.load_event`

## Reference text

The **`load`** event fires for elements containing a resource when the resource has successfully loaded. Currently, the list of supported HTML elements are: [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md), and [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md).

> [!NOTE]
> The `load` event on [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md) is actually an alias for the [window.onload](Web-API-Window-load_event--2e859ee927.md) event. Therefore, the `load` event will only fire on the `<body>` element once all of the document's resources have loaded or errored. However, for the sake of clarity, it is recommended that the event handler is attached to the `window` object directly rather than on `HTMLBodyElement`.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("load", (event) => { })

onload = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Usage notes

### Handling resources that have already loaded

A resource may finish loading before your script registers a `load` event listener. In that case, the listener will not receive the event that has already fired.

For example, an image in the HTML may load while the browser is still receiving and parsing the rest of the document, before it reaches a subsequent script that registers the listener. The listener can also be registered too late if the script is loaded asynchronously or deferred, or if it waits for [DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) before registering the listener. Server-rendered HTML using frameworks such as React or Vue can have the same issue because event handlers written in JSX or templates are compiled into JavaScript calls, not HTML event handler attributes.

There are some ways to ensure that the event handler is registered as soon as possible, before the resource loads. For example, you can use an [HTML event handler attribute](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md) if you don't mind its undesirable aspects, or you can dynamically create the whole element in JavaScript and make sure the event listener is attached before starting the load (such as by assigning to `src` for images).

Alternatively, when registering the event handler, you can check if the resource has already loaded—and if so, immediately trigger the handler. For an image, you can check its [complete](Web-API-HTMLImageElement-complete--0df61d776f.md) and [naturalWidth](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md) properties after registering the listener. `complete` checks that the request completed; `naturalWidth > 0` ensures that an actual image was loaded.

```js
const image = document.getElementById("image");
let handled = false;

function handleLoaded() {
  if (handled) return;
  handled = true;
  // Use the loaded image here.
}

image.addEventListener("load", handleLoaded, { once: true });

if (image.complete && image.naturalWidth > 0) {
  handleLoaded();
}
```

## Examples

This example prints to the screen whenever the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element successfully loads its resource.

### HTML

```html
<img
  id="image"
  src="/shared-assets/images/examples/favicon144.png"
  alt="MDN logo"
  width="72" />
<div><button>Reload</button></div>
```

### JavaScript

```js
const image = document.getElementById("image");
image.onload = () => {
  document.body.appendChild(document.createElement("div")).textContent =
    "loaded!";
};

document.querySelector("button").addEventListener("click", reload);

function reload() {
  image.src = "/shared-assets/images/examples/favicon144.png";
}
```

### Result

The example's `<img>` element contains an `src` attribute in the markup, so the image may load before the `load` event listener attaches. Clicking "reload" is guaranteed to trigger the event listener.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/load_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/load_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/load_event)

## See also

- Related events
  - Window: [load](Web-API-Window-load_event--2e859ee927.md) event
  - Window: [error](Web-API-Window-error_event--178b7d1c10.md) event
