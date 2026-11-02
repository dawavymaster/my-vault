---
title: MDN — `<canvas>` HTML graphics canvas element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d887379d0d7af1732b44f2311c5522e520b0143fcab4b699731807893e59ae77
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 800
---

# MDN — `<canvas>` HTML graphics canvas element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) · [Canvas tutorial](../web-api/Web-API-Canvas_API-Tutorial--f44d1b2d4a.md) · [HTMLCanvasElement](../web-api/Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLCanvasElement: getContext() method](../web-api/Web-API-HTMLCanvasElement-getContext--58ccb31395.md) · [OffscreenCanvas](../web-api/Web-API-OffscreenCanvas--892de2c177.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/canvas/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/canvas/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.canvas`

## Reference text

Use the **HTML `<canvas>` element** with either the [canvas scripting API](../web-api/Web-API-Canvas_API--69725bfffc.md) or the [WebGL API](../web-api/Web-API-WebGL_API--9deccaa3de.md) to draw graphics and animations.

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `height`
  - : The height of the coordinate space in CSS pixels. Defaults to 150.
- `moz-opaque` [Upstream template: non-standard_inline] *[deprecated]*
  - : Lets the canvas know whether translucency will be a factor. If the canvas knows there's no translucency, painting performance can be optimized. This is only supported by Mozilla-based browsers; use the standardized [canvas.getContext('2d', { alpha: false })](../web-api/Web-API-HTMLCanvasElement-getContext--58ccb31395.md) instead.
- `width`
  - : The width of the coordinate space in CSS pixels. Defaults to 300.

## Usage notes

### Alternative content

You should provide alternate content inside the `<canvas>` block. That content will be rendered both on older browsers that don't support canvas and in browsers with JavaScript disabled.

### Closing `</canvas>` tag

Unlike the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element, the `<canvas>` element **requires** the closing tag (`</canvas>`).

### Sizing the canvas using CSS versus HTML

The displayed size of the canvas can be changed using CSS, but if you do this the image is scaled during rendering to fit the styled size, which can make the final graphics rendering end up being distorted.

It is better to specify your canvas dimensions by setting the `width` and `height` attributes directly on the `<canvas>` elements, either directly in the HTML or by using JavaScript.

### Maximum canvas size

The exact maximum size of a `<canvas>` element depends on the browser and environment. While in most cases the maximum dimensions exceed 10,000 x 10,000 pixels, notably iOS devices limit the canvas size to only 4,096 x 4,096 pixels. See [canvas size limits in different browsers and devices](https://jhildenbiddle.github.io/canvas-size/#/?id=test-results).

> [!NOTE]
> Exceeding the maximum dimensions or area renders the canvas unusable — drawing commands will not work.

### Using an offscreen canvas

A canvas can be rendered using the [OffscreenCanvas](../web-api/Web-API-OffscreenCanvas--892de2c177.md) API where the document and canvas are decoupled.
The benefit is that a [worker thread](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) can handle canvas rendering and the main thread of your web application is not blocked by canvas operations.
By parallelizing work, other UI elements of your web application will remain responsive even if you are running complex graphics on an offscreen canvas.
For more information, see the [OffscreenCanvas](../web-api/Web-API-OffscreenCanvas--892de2c177.md) API documentation.

## Accessibility

### Alternative content

The `<canvas>` element on its own is just a bitmap and does not provide information about any drawn objects. Canvas content is not exposed to accessibility tools as semantic HTML is. In general, you should avoid using canvas in an accessible website or app. The following guides can help to make it more accessible.

- [Canvas accessibility use cases](https://www.w3.org/WAI/PF/HTML/wiki/Canvas_Accessibility_Use_Cases)
- [Canvas element accessibility issues](https://www.w3.org/html/wg/wiki/AddedElementCanvas)
- [Best practices for interactive canvas elements](https://html.spec.whatwg.org/multipage/scripting.html#best-practices)

## Examples

### HTML

This code snippet adds a canvas element to your HTML document. A fallback text is provided if a browser is unable to read or render the canvas.

```html
<canvas width="120" height="120">
  An alternative text describing what your canvas displays.
</canvas>
```

### JavaScript

Then in the JavaScript code, call [HTMLCanvasElement.getContext()](../web-api/Web-API-HTMLCanvasElement-getContext--58ccb31395.md) to get a drawing context and start drawing onto the canvas:

```js
const canvas = document.querySelector("canvas");
const ctx = canvas.getContext("2d");
ctx.fillStyle = "green";
// Add a rectangle at (10, 10) with size 100x100 pixels
ctx.fillRect(10, 10, 100, 100);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >embedded content</a
        >, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Transparent but with no
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >interactive content</a
        >
        descendants except for [a](Web-HTML-Reference-Elements-a--07936cb586.md) elements,
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements,
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements whose
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>type</code></a> attribute is
        <code>checkbox</code>, <code>radio</code>, or <code>button</code>.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLCanvasElement](../web-api/Web-API-HTMLCanvasElement--11b3b2db7c.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)

## See also

- [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md)
- [Canvas tutorial](../web-api/Web-API-Canvas_API-Tutorial--f44d1b2d4a.md)
- [OffscreenCanvas](../web-api/Web-API-OffscreenCanvas--892de2c177.md)
- [Canvas cheat sheet](https://simon.html5.org/dump/html5-canvas-cheat-sheet.html) (2009)
- [Canvas cheat sheet](https://websitesetup.org/wp-content/uploads/2015/11/Infopgraphic-CanvasCheatSheet-Final2.pdf) (pdf) (2015)
- [Safari HTML canvas guide](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/HTML-canvas-guide/Introduction/Introduction.html) via Apple (2013)
- [`CanvasRenderingContext2D` 2D drawing context for a canvas element](https://developer.apple.com/documentation/webkitjs/canvasrenderingcontext2d) via Apple.com
- [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md) API
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md)
- [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)
