---
title: MDN — <script>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/script
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e3eacb84c2f62b765118e69152417af0ec29eb222c29f2848ed2851c3890d1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
---

# MDN — <script>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: DOMContentLoaded event](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [`<string>` CSS type](../web-css/Web-CSS-Reference-Values-string--e0166458c2.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/script) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/script/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/script/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.script`

## Reference text

The **`<script>`** [SVG](Web-SVG--08f1599d21.md) element allows you to add scripts to an SVG document.

> [!NOTE]
> While SVG's `script` element is equivalent to the HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element, it has some discrepancies, like it uses the [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) attribute instead of [`src`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and it doesn't support ECMAScript modules so far (See browser compatibility below for details)

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/script)

## Attributes

- `async` *[experimental]*
  - : If the `async` attribute is present, then the external script will be fetched in parallel to parsing and evaluated as soon as it is available. Equivalent to the [`async`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute on the HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
    _Value type_: **boolean**; _Default value_: _none_; _Animatable_: **no**
- [`crossorigin`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)
  - : This attribute defines [CORS settings](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) as defined for the HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
    _Value type_: [**[ anonymous | use-credentials ]?**](../web-css/Web-CSS-Reference-Values-string--e0166458c2.md); _Default value_: `?`; _Animatable_: **yes**
- `defer` *[experimental]*
  - : If the `defer` attribute is present, then the external script will be executed after the document has been parsed, but before firing [DOMContentLoaded](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md). Equivalent to the [`defer`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute on the HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
    _Value type_: **boolean**; _Default value_: _none_; _Animatable_: **no**
- [fetchpriority](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fetchpriority) *[experimental]* [Upstream template: non-standard_inline]
  - : Provides a hint of the relative priority to use when fetching an external script.
    Allowed values:
    - `high`
      - : Fetches the external script at a high priority relative to other external scripts.
    - `low`
      - : Fetches the external script at a low priority relative to other external scripts.
    - `auto`
      - : Doesn't set a preference for the fetch priority.
        It is used if no value or an invalid value is set.
        This is the default.
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : The [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) to the script to load.
    _Value type_: **[\<URL>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **no**
- [type](Web-SVG-Reference-Attribute-type--363e247f95.md)
  - : This attribute defines type of the script language to use.
    _Value type_: [**`<media-type>`**](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type); _Default value_: `application/ecmascript`; _Animatable_: **no**
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : The [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) to the script to load.
    _Value type_: **[\<URL>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **no**

## DOM Interface

This element implements the [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement) interface.

## Example

```html
Click the circle to change colors.
<svg
  viewBox="0 0 10 10"
  height="120px"
  width="120px"
  xmlns="http://www.w3.org/2000/svg">
  <circle cx="5" cy="5" r="4" />

  <script>
    // <![CDATA[
    function getColor() {
      const R = Math.round(Math.random() * 255)
        .toString(16)
        .padStart(2, "0");

      const G = Math.round(Math.random() * 255)
        .toString(16)
        .padStart(2, "0");

      const B = Math.round(Math.random() * 255)
        .toString(16)
        .padStart(2, "0");

      return `#${R}${G}${B}`;
    }

    document.querySelector("circle").addEventListener("click", (e) => {
      e.target.style.fill = getColor();
    });
    // ]]>
  </script>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/script)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/script)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/script)

## See also

- [fetchpriority](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fetchpriority) attribute
- [`script` element in HTML](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)
