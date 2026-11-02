---
title: MDN — `<area>` HTML image map area element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b626cef18ec0182f903b0e6630f4df9a6589edcf047dbc4eb7b51662dab6bbe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1211
---

# MDN — `<area>` HTML image map area element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [HTMLAreaElement](../web-api/Web-API-HTMLAreaElement--85e0a80794.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/area/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/area/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.area`

## Reference text

The **`<area>`** [HTML](Web-HTML--861c0fcac6.md) element defines an area inside an image map that has predefined clickable areas. An _image map_ allows geometric areas on an image to be associated with [hypertext links](https://developer.mozilla.org/en-US/docs/Glossary/Hyperlink).

This element is used only within a [map](Web-HTML-Reference-Elements-map--a82af7414c.md) element.

[MDN InteractiveExample — HTML Demo: &lt;area&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area)

```html interactive-example
<map name="infographic">
  <area
    shape="poly"
    coords="129,0,260,95,129,138"
    href="https://developer.mozilla.org/docs/Web/HTTP"
    alt="HTTP" />
  <area
    shape="poly"
    coords="260,96,209,249,130,138"
    href="https://developer.mozilla.org/docs/Web/HTML"
    alt="HTML" />
  <area
    shape="poly"
    coords="209,249,49,249,130,139"
    href="https://developer.mozilla.org/docs/Web/JavaScript"
    alt="JavaScript" />
  <area
    shape="poly"
    coords="48,249,0,96,129,138"
    href="https://developer.mozilla.org/docs/Web/API"
    alt="Web APIs" />
  <area
    shape="poly"
    coords="0,95,128,0,128,137"
    href="https://developer.mozilla.org/docs/Web/CSS"
    alt="CSS" />
</map>
<img
  usemap="#infographic"
  src="/shared-assets/images/examples/mdn-info.png"
  alt="MDN infographic" />
```

```css interactive-example
img {
  display: block;
  margin: 0 auto;
  width: 260px;
  height: 260px;
}
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `alt`
  - : A text string alternative to display on browsers that do not display images.
    The text should be phrased so that it presents the user with the same kind of choice as the image would offer when displayed without the alternative text.
    This attribute is required only if the [`href`](#href) attribute is used.
- `coords`
  - : The `coords` attribute details the coordinates of the [`shape`](#shape) attribute in size, shape, and placement of an `<area>`.
    This attribute must not be used if `shape` is set to `default`.
    - `rect`: the value is `x1,y1,x2,y2`.
      The value specifies the coordinates of the top-left and bottom-right corner of the rectangle.
      For example, in `<area shape="rect" coords="0,0,253,27" href="#" target="_blank" alt="Mozilla">` the coordinates are `0,0` and `253,27`, indicating the top-left and bottom-right corners of the rectangle, respectively.
    - `circle`: the value is `x,y,radius`. Value specifies the coordinates of the circle center and the radius.
      For example: `<area shape="circle" coords="130,136,60" href="#" target="_blank" alt="MDN">`
    - `poly`: the value is `x1,y1,x2,y2,..,xn,yn`. Value specifies the coordinates of the edges of the polygon.
      If the first and last coordinate pairs are not the same, the browser will add the last coordinate pair to close the polygon

    The values are numbers of CSS pixels. Our [shape generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes/Shape_generator) can help you generate the `coords` syntax by selecting points on an image you upload.

- `download`
  - : This attribute, if present, indicates that the linked resource is intended to be downloaded rather than displayed in the browser.
    See [a](Web-HTML-Reference-Elements-a--07936cb586.md) for a full description of the [`download`](Web-HTML-Reference-Elements-a--07936cb586.md) attribute.
- `href`
  - : The hyperlink target for the area.
    Its value is a valid URL.
    This attribute may be omitted; if so, the `<area>` element does not represent a hyperlink.
- `interestfor` *[experimental]* [Upstream template: non-standard_inline]
  - : Defines the `<area>` element as an **interest invoker**. Its value is the `id` of the target element, which will be affected in some way (normally shown or hidden) when interest is shown or lost on the invoker element (for example, by hovering/unhovering or focusing/blurring it). See [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) for more details and examples.
- `ping`
  - : Contains a space-separated list of URLs to which, when the hyperlink is followed, [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body `PING` will be sent by the browser (in the background).
    Typically used for tracking.
- `referrerpolicy`
  - : A string indicating which referrer to use when fetching the resource:
    - `no-referrer`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
    - `no-referrer-when-downgrade`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent to [origin](../glossary/Glossary-Origin--63ebd9f4a6.md)s without [TLS](../glossary/Glossary-TLS--e0a20952b0.md) ([HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)).
    - `origin`: The sent referrer will be limited to the origin of the referring page: its [scheme](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), [host](https://developer.mozilla.org/en-US/docs/Glossary/host), and [port](https://developer.mozilla.org/en-US/docs/Glossary/port).
    - `origin-when-cross-origin`: The referrer sent to other origins will be limited to the scheme, the host, and the port. Navigations on the same origin will still include the path.
    - `same-origin`: A referrer will be sent for [same origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin%20policy), but cross-origin requests will contain no referrer information.
    - `strict-origin`: Only send the origin of the document as the referrer when the protocol security level stays the same (HTTPS→HTTPS), but don't send it to a less secure destination (HTTPS→HTTP).
    - `strict-origin-when-cross-origin` (default): Send a full URL when performing a same-origin request, only send the origin when the protocol security level stays the same (HTTPS→HTTPS), and send no header to a less secure destination (HTTPS→HTTP).
    - `unsafe-url`: The referrer will include the origin _and_ the path (but not the [fragment](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hash), [password](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/password), or [username](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/username)).
      **This value is unsafe**, because it leaks origins and paths from TLS-protected resources to insecure origins.

- [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
  - : For anchors containing the [`href`](#href) attribute, this attribute specifies the relationship of the target object to the link object.
    The value is a space-separated list of link types.
    The values and their semantics will be registered by some authority that might have meaning to the document author.
    The default relationship, if no other is given, is void. Use this attribute only if the [`href`](#href) attribute is present.
- `shape`
  - : The shape of the associated hot spot. The specifications for HTML defines the values `rect`, which defines a rectangular region; `circle`, which defines a circular region; `poly`, which defines a polygon; and `default`, which indicates the entire region beyond any defined shapes.
- `target`
  - : A keyword or author-defined name of the [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) to display the linked resource.
    The following keywords have special meanings:
    - `_self` (default): Show the resource in the current browsing context.
    - `_blank`: Show the resource in a new, unnamed browsing context.
    - `_parent`: Show the resource in the parent browsing context of the current one, if the current page is inside a frame.
      If there is no parent, acts the same as `_self`.
    - `_top`: Show the resource in the topmost browsing context (the browsing context that is an ancestor of the current one and has no parent).
      If there is no parent, acts the same as `_self`.

    Use this attribute only if the [`href`](#href) attribute is present.

    > [!NOTE]
    > Setting `target="_blank"` on `<area>` elements implicitly provides the same `rel` behavior as setting [`rel="noopener"`](Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md) which does not set `window.opener`. See [browser compatibility](#browser_compatibility) for support status.

## Examples

### Image with clickable areas

```html
<map name="primary">
  <area
    shape="circle"
    coords="75,75,75"
    href="left.html"
    alt="Click to go Left" />
  <area
    shape="circle"
    coords="275,75,75"
    href="right.html"
    alt="Click to go Right" />
</map>
<img
  usemap="#primary"
  src="https://dummyimage.com/350x150"
  alt="350 x 150 pic" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>. The <code>&#x3C;area></code> element must have an ancestor [map](Web-HTML-Reference-Elements-map--a82af7414c.md), but it need not be a direct parent.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md"><code>link</code></a> when <a href="#href"><code>href</code></a> attribute is present, otherwise
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"><code>generic</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLAreaElement](../web-api/Web-API-HTMLAreaElement--85e0a80794.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area)
