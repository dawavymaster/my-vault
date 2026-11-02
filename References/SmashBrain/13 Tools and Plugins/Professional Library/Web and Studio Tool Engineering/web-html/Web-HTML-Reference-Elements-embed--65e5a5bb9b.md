---
title: MDN — `<embed>` HTML embed external content element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/embed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e19fa1c7e6d7178b36ee8e94d52cf3bff79034c93d1c7ea5c0621d5c9bcdc3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 530
---

# MDN — `<embed>` HTML embed external content element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLEmbedElement](../web-api/Web-API-HTMLEmbedElement--60a12cd774.md) · [ARIA: application role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) · [ARIA: document role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md) · [ARIA: img role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [`object-fit` CSS property](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/embed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/embed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/embed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.embed`

## Reference text

The **`<embed>`** [HTML](Web-HTML--861c0fcac6.md) element embeds external content at the specified point in the document. This content is handled by the browser or an external application.

[MDN InteractiveExample — HTML Demo: &lt;embed&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/embed)

```html interactive-example
<embed
  type="image/jpeg"
  src="/shared-assets/images/examples/flowers.jpg"
  width="250"
  height="200" />
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `height`
  - : The displayed height of the resource, in [CSS pixels](https://drafts.csswg.org/css-values/#px). This must be an absolute value; percentages are _not_ allowed.
- `src`
  - : The URL of the resource being embedded.
- `type`
  - : The [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the embedded resource.
- `width`
  - : The displayed width of the resource, in [CSS pixels](https://drafts.csswg.org/css-values/#px). This must be an absolute value; percentages are _not_ allowed.

## Usage notes

Modern browsers no longer support browser plug-ins such as Flash, but `<embed>` can still display content handled by the browser itself, such as PDFs in a built-in PDF viewer.

For PDF previews, consider [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md) or [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md). Unlike `<object>`, `<embed>` cannot contain fallback content. Unlike `<iframe>`, it has no attributes that control loading.

You can use the [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) property to adjust the positioning of the embedded object within the element's frame.

> [!NOTE]
> The [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property has no effect on `<embed>` elements.

## Accessibility

Use the [`title` attribute](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) on an `embed` element to label its content so that people navigating with assistive technology such as a screen reader can understand what it contains. The title's value should concisely describe the embedded content. Without a title, they may not be able to determine what its embedded content is. This context shift can be confusing and time-consuming, especially if the `embed` element contains interactive content like video or audio.

## Examples

```html
<embed
  type="video/quicktime"
  src="movie.mov"
  width="640"
  height="480"
  title="Title of my video" />
```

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
        >, embedded content, interactive content,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >palpable content</a
        >.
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
      <td>Any element that accepts embedded content.</td>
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
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md"><code>application</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md"><code>document</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md"><code>img</code></a>, <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLEmbedElement](../web-api/Web-API-HTMLEmbedElement--60a12cd774.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/embed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/embed)

## See also

- Other elements that are used for embedding content of various types include [audio](Web-HTML-Reference-Elements-audio--6720109902.md), [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md), [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md), and [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).
- Positioning and sizing the embedded content within its frame: [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) and [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
