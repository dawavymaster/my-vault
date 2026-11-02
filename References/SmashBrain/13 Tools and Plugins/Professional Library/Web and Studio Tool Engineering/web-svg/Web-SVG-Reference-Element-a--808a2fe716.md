---
title: MDN — <a>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/a
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72881fb28e117fcd5574cd5de63ddcd4358ee7736f860efef9e62a183014312d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 490
---

# MDN — <a>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [Navigator: sendBeacon() method](../web-api/Web-API-Navigator-sendBeacon--f0f9338245.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [SVGAElement](../web-api/Web-API-SVGAElement--9570012226.md) · [`@namespace` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) · [`rel` HTML attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/a) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/a/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/a/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.a`

## Reference text

The **`<a>`** [SVG](Web-SVG--08f1599d21.md) element creates a hyperlink to other web pages, files, locations in the same page, email addresses, or any other URL. It is very similar to HTML's [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element.

SVG's `<a>` element is a container, which means you can create a link around text (like in HTML) but also around any shape.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/a)

## Attributes

- [download](Web-SVG-Reference-Attribute-download--aca20862fc.md)
  - : Instructs browsers to download a [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) instead of navigating to it, so the user will be prompted to save it as a local file.
    _Value type_: **\<string>**; _Default value_: _none_; _Animatable_: **no**
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : The [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) or URL fragment the hyperlink points to.
    _Value type_: **[\<URL>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **yes**
- [hreflang](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/hreflang)
  - : The human language of the URL or URL fragment that the hyperlink points to.
    _Value type_: **\<string>**; _Default value_: _none_; _Animatable_: **no**
- [`interestfor`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) *[experimental]* [Upstream template: non-standard_inline]
  - : Defines the `<a>` element as an **interest invoker**. Its value is the `id` of a target element that will be affected in some way (normally shown or hidden) when interest is shown or lost on the invoker element (for example, by hovering/unhovering or focusing/blurring it). See [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) for more details and examples.
    _Value type_: **\<string>**; _Default value_: _none_; _Animatable_: **no**
- [ping](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/ping) *[experimental]*
  - : A space-separated list of URLs to which, when the hyperlink is followed, [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body `PING` will be sent by the browser (in the background). Typically used for tracking. For a more widely-supported feature addressing the same use cases, see [Navigator.sendBeacon()](../web-api/Web-API-Navigator-sendBeacon--f0f9338245.md).
    _Value type_: **[\<list-of-URLs>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **no**
- [referrerpolicy](Web-SVG-Reference-Attribute-referrerpolicy--a5ae9d088e.md)
  - : Which [referrer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) to send when fetching the [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL).
    _Value type_: `no-referrer` | `no-referrer-when-downgrade` | `same-origin` | `origin` | `strict-origin` | `origin-when-cross-origin` | `strict-origin-when-cross-origin` | `unsafe-url`; _Default value_: _none_; _Animatable_: **no**
- [rel](Web-SVG-Reference-Attribute-rel--702aa882a5.md)
  - : The relationship of the target object to the link object.
    _Value type_: **[\<list-of-Link-Types>](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md)**; _Default value_: _none_; _Animatable_: **no**
- [target](Web-SVG-Reference-Attribute-target--5f8dfd85b0.md)
  - : Where to display the linked [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL).
    _Value type_: `_self` | `_parent` | `_top` | `_blank` | **\<XML-Name>**; _Default value_: `_self`; _Animatable_: **yes**
- [`type`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)
  - : A [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) for the linked URL.
    _Value type_: **\<string>**; _Default value_: _none_; _Animatable_: **no**
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : The URL or URL fragment that the hyperlink points to. May be required for backwards compatibility for older browsers.
    _Value type_: **[\<URL>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGAElement](../web-api/Web-API-SVGAElement--9570012226.md) interface.

## Example

```css hidden
@namespace svg url("http://www.w3.org/2000/svg");
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <!-- A link around a shape -->
  <a href="/docs/Web/SVG/Reference/Element/circle">
    <circle cx="50" cy="40" r="35" />
  </a>

  <!-- A link around a text -->
  <a href="/docs/Web/SVG/Reference/Element/text">
    <text x="50" y="90" text-anchor="middle">&lt;circle&gt;</text>
  </a>
</svg>
```

```css
/* As SVG does not provide a default visual style for links,
   it's considered best practice to add some */

@namespace svg url("http://www.w3.org/2000/svg");
/* Necessary to select only SVG <a> elements, and not also HTML's.
   See warning below */

svg|a:link,
svg|a:visited {
  cursor: pointer;
}

svg|a text,
text svg|a {
  fill: blue; /* Even for text, SVG uses fill over color */
  text-decoration: underline;
}

svg|a:hover,
svg|a:active {
  outline: dotted 1px blue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/a)

> [!WARNING]
> Since this element shares its tag name with [HTML's `<a>` element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), selecting `a` with CSS or [querySelector](../web-api/Web-API-Document-querySelector--9e4e04059a.md) may apply to the wrong kind of element. Try the [@namespace](../web-css/Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) rule to distinguish the two.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/a)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/a)

## See also

- [xlink:title](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:title) attribute
- HTML [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element
