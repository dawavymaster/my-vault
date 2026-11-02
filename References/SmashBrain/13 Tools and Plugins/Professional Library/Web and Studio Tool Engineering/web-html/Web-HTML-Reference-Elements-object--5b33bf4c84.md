---
title: MDN — `<object>` HTML external object element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1628fd8d45d944e00134551f42969dedd9de7962a0d3291c1ff3157efe09df81
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 806
---

# MDN — `<object>` HTML external object element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [HTMLObjectElement](../web-api/Web-API-HTMLObjectElement--79f7c249b3.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [ARIA: application role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) · [ARIA: document role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md) · [ARIA: img role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/object/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/object/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.object`

## Reference text

The **`<object>`** [HTML](Web-HTML--861c0fcac6.md) element represents an external resource, which can be treated as an image, a nested browsing context, or a resource to be handled by a plugin.

[MDN InteractiveExample — HTML Demo: &lt;object&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object)

```html interactive-example
<object
  type="video/mp4"
  data="/shared-assets/videos/flower.mp4"
  width="250"
  height="200"></object>
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `archive` *[deprecated]*
  - : A space-separated list of URIs for archives of resources for the object.
- `border` *[deprecated]*
  - : The width of a border around the control, in pixels.
- `classid` *[deprecated]*
  - : The URI of the object's implementation. It can be used together with, or in place of, the **data** attribute.
- `codebase` *[deprecated]*
  - : The base path used to resolve relative URIs specified by **classid**, **data**, or **archive**. If not specified, the default is the base URI of the current document.
- `codetype` *[deprecated]*
  - : The content type of the data specified by **classid**.
- `data`
  - : The address of the resource as a valid URL. At least one of **data** and **type** must be defined.
- `declare` *[deprecated]*
  - : The presence of this Boolean attribute makes this element a declaration only. The object must be instantiated by a subsequent `<object>` element. Repeat the `<object>` element completely each time the resource is reused.
- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : The form element, if any, that the object element is associated with (its _form owner_). The value of the attribute must be an ID of a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element in the same document.
- `height`
  - : The height of the displayed resource, as in [&lt;integer&gt;](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md) in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
- `name`
  - : The name of valid browsing context (HTML5), or the name of the control (HTML 4). The name becomes a property of the [Window](../web-api/Web-API-Window--0813be973f.md) and [Document](../web-api/Web-API-Document--50ea3a2869.md) objects, containing a reference to the embedded window or the element itself.
- `standby` *[deprecated]*
  - : A message that the browser can show while loading the object's implementation and data.
- `type`
  - : The [content type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) of the resource specified by **data**. At least one of **data** and **type** must be defined.
- `usemap` *[deprecated]*
  - : A hash-name reference to a [map](Web-HTML-Reference-Elements-map--a82af7414c.md) element; that is a '#' followed by the value of a [`name`](Web-HTML-Reference-Elements-map--a82af7414c.md) of a map element.
- `width`
  - : The width of the display resource, as in [&lt;integer&gt;](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md) in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).

## Usage notes

The `<object>` element can display PDFs using the browser's built-in PDF viewer. Its children provide fallback content when the resource cannot be displayed. You can use this to provide a link to the PDF, but also provide a link outside the element so it remains available if the viewer loads but fails to display the PDF.

Unlike [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), `<object>` has no attributes that control loading. The embedding page's Content Security Policy controls its sources through [MDN CSP — object-src](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object).

## Examples

### Embed a video

#### HTML

```html
<object
  type="video/webm"
  data="/shared-assets/videos/flower.webm"
  width="600"
  height="140">
  <img
    src="/shared-assets/images/examples/flowers.jpg"
    alt="Some beautiful flowers" />
</object>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object)

If the video in the example fails to load, the user will be provided with an image as fallback content. The [img](Web-HTML-Reference-Elements-img--54b84efd38.md) tag is used to display an image. We include the `src` attribute set to the path to the image we want to embed. We also include the `alt` attribute, which provides the image with an accessible name. If the image also fails to load, the content of the `alt` attribute will be displayed.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>;
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>;
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">embedded content</a>, palpable content; if the element has a
        <a href="#usemap"><code>usemap</code></a> attribute, <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">interactive content</a>;
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">listed</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">submittable</a>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">form-associated</a> element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        zero or more [param](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/param) elements, then
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">transparent</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">embedded content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">No corresponding role</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md"><code>application</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md"><code>document</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md"><code>img</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLObjectElement](../web-api/Web-API-HTMLObjectElement--79f7c249b3.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/object)

## See also

- [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [param](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/param)
