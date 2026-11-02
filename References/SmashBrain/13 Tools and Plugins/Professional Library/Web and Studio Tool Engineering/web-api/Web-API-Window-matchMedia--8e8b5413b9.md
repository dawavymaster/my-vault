---
title: 'MDN — Window: matchMedia() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c4a992416701a5c37369ff75bad6f2959f46fa484702f973d83856de474c65d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 426
---

# MDN — Window: matchMedia() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md) · [Window](Web-API-Window--0813be973f.md) · [Window: devicePixelRatio property](Web-API-Window-devicePixelRatio--1abff58403.md) · [Testing media queries programmatically](../web-css/Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/matchmedia/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/matchmedia/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.matchMedia`

## Reference text

The [Window](Web-API-Window--0813be973f.md) interface's **`matchMedia()`** method
returns a new [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md) object that can then be used to determine if
the [document](Web-API-Document--50ea3a2869.md) matches the [media query](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) string,
as well as to monitor the document to detect when it matches (or stops matching) that
media query.

## Syntax

```js-nolint
matchMedia(mediaQueryString)
```

### Parameters

- `mediaQueryString`
  - : A string specifying the media query to parse into a [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md).

    Just like in CSS, any [media feature](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) must be wrapped in parentheses inside the expression. For example: `matchMedia("(width <= 600px)")` or `matchMedia("(orientation: landscape)")` work, whereas `matchMedia("width < 600px")` or `matchMedia("orientation: landscape")` do not. Keywords for media types (`all`, `print`, `screen`) and logical operators (`and`, `or`, `not`, `only`) do not need to be wrapped in parentheses.

### Return value

A new [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md) object for the media query. Use this object's
properties and events to detect matches and to monitor for changes to those matches over
time.

## Usage notes

You can use the returned media query to perform both instantaneous and event-driven
checks to see if the document matches the media query.

To perform a one-time, instantaneous check to see if the document matches the media
query, look at the value of the [matches](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/matches)
property, which will be `true` if the document meets the media query's
requirements.

If you need to be kept aware of whether or not the document matches the media query at
all times, you can instead watch for the [change](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event) event to be delivered to the object.
There's [a good example of this](Web-API-Window-devicePixelRatio--1abff58403.md)
in the article on [Window.devicePixelRatio](Web-API-Window-devicePixelRatio--1abff58403.md).

## Examples

This example runs the media query `(width <= 600px)` and displays the
value of the resulting `MediaQueryList`'s `matches` property in a
[span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md); as a result, the output will say "true" if the viewport is less
than or equal to 600 pixels wide, and will say "false" if the window is wider than that.

### JavaScript

```js
let mql = window.matchMedia("(width <= 600px)");

document.querySelector(".mq-value").innerText = mql.matches;
```

The JavaScript code passes the media query to match into `matchMedia()` to compile it, then sets the `<span>`'s [innerText](Web-API-HTMLElement-innerText--7175173c90.md) to the value of the results' [matches](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/matches) property, so that it indicates whether or not the document matches the media query at the moment the page was loaded.

### HTML

```html
<span class="mq-value"></span>
```

A simple `<span>` to receive the output.

```css hidden
.mq-value {
  font:
    18px "Arial",
    sans-serif;
  font-weight: bold;
  color: #8888ff;
  padding: 0.4em;
  border: 1px solid #ddddee;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia)

See [Testing media queries programmatically](../web-css/Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md) for additional code examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia)

## See also

- [Media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [Using media queries from code](../web-css/Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md)
- [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md)
