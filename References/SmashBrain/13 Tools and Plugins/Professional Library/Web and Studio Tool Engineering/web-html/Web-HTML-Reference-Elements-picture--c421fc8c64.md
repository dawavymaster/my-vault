---
title: MDN — `<picture>` HTML picture element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3cac1f94c6ae4ff7457e812b69e73cb54b6bde4eec94fc65fe9e67a08b18f108
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1148
---

# MDN — `<picture>` HTML picture element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intrinsic size](../glossary/Glossary-Intrinsic_Size--27e9e83334.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`object-fit` CSS property](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) · [`object-position` CSS property](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/picture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/picture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.picture`

## Reference text

The **`<picture>`** [HTML](Web-HTML--861c0fcac6.md) element contains zero or more [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements and one [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element to offer alternative versions of an image for different display/device scenarios.

The browser will consider each child `<source>` element and choose the best match among them. If no matches are found—or the browser doesn't support the `<picture>` element—the URL of the `<img>` element's [`src`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute is selected. The selected image is then presented in the space occupied by the `<img>` element.

[MDN InteractiveExample — HTML Demo: &lt;picture&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture)

```html interactive-example
<!--Change the browser window width to see the image change.-->

<picture>
  <source
    srcset="/shared-assets/images/examples/surfer.jpg"
    media="(orientation: portrait)" />
  <img src="/shared-assets/images/examples/painted-hand.jpg" alt="" />
</picture>
```

## Attributes

This element includes only [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

To decide which URL to load, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) examines each `<source>`'s [`srcset`](Web-HTML-Reference-Elements-source--7bd7eb7f37.md), [`media`](Web-HTML-Reference-Elements-source--7bd7eb7f37.md), and [`type`](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) attributes to select a compatible image that best matches the current layout and capabilities of the display device.

The `<img>` element serves two purposes:

1. It describes the size and other attributes of the image and its presentation.
2. It provides a fallback in case none of the offered `<source>` elements are able to provide a usable image.

Common use cases for `<picture>`:

- **Art direction.** Cropping or modifying images for different `media` conditions (for example, loading a simpler version of an image which has too many details, on smaller displays).
- **Offering alternative image formats**, for cases where certain formats are not supported.

  > [!NOTE]
  > For example, newer formats like [AVIF](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md) or [WEBP](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md) have many advantages, but might not be supported by the browser. A list of supported image formats can be found in: [Image file type and format guide](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md).

- **Saving bandwidth and speeding page load times** by loading the most appropriate image for the viewer's display.

If providing higher-density versions of an image for high-DPI (Retina) display, use [`srcset`](Web-HTML-Reference-Elements-img--54b84efd38.md) on the `<img>` element instead. This lets browsers opt for lower-density versions in data-saving modes, and you don't have to write explicit `media` conditions.

You can use the [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) property to adjust the positioning of the image within the element's frame, and the [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property to control how the image is resized to fit within the frame.

> [!NOTE]
> Use these properties on the child `<img>` element, **not** the `<picture>` element.

## Examples

These examples demonstrate how different attributes of the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element change the selection of the image inside `<picture>`.

### The media attribute

The `media` attribute specifies a media condition (similar to a media query) that the user agent will evaluate for each [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element.

If the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md)'s media condition evaluates to `false`, the browser skips it and evaluates the next element inside `<picture>`.

```html
<picture>
  <source srcset="mdn-logo-wide.png" media="(width >= 600px)" />
  <img src="mdn-logo-narrow.png" alt="MDN" />
</picture>
```

You can swap image assets for light and dark themes using the [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media feature:

```html
<picture>
  <source srcset="logo-dark.png" media="(prefers-color-scheme: dark)" />
  <source srcset="logo-light.png" media="(prefers-color-scheme: light)" />
  <img src="logo-light.png" alt="Product logo" />
</picture>
```

### The srcset attribute

The [srcset](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) attribute is used to offer a list of possible images based on size or the display's pixel density.

It is composed of a comma-separated list of image descriptors. Each image descriptor is composed of a URL of the image, and _either_:

- a _width descriptor_, followed by a `w` (such as `300w`);
  _OR_
- a _pixel density descriptor_, followed by an `x` (such as `2x`) to serve a high-res image for high-DPI screens.

Make sure to note that:

- width and pixel density descriptors should not be used together
- a missing pixel density descriptor implies 1x
- duplicate descriptor values are not allowed (2x & 2x, 100w & 100w)

The following example illustrates the usage of `srcset` attribute with the `<source>` element to specify a high-density and standard-resolution image:

```html
<picture>
  <source srcset="logo.png, logo-1.5x.png 1.5x" />
  <img src="logo.png" alt="MDN Web Docs logo" height="320" width="320" />
</picture>
```

The `srcset` attribute can also be used on the `<img>` element without needing the `<picture>` element. The following example demonstrates how to use the `srcset` attribute to specify standard-resolution and high-density images, respectively:

```html
<img
  srcset="logo.png, logo-2x.png 2x"
  src="logo.png"
  height="320"
  width="320"
  alt="MDN Web Docs logo" />
```

### The sizes attribute

The [`sizes`](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) attribute of the `<source>` element allows you to specify a set of media condition-length pairs and indicate the image display size for each condition. This helps the browser select the most appropriate image from the `srcset` attribute, which lists images with their [intrinsic](../glossary/Glossary-Intrinsic_Size--27e9e83334.md) widths.

The browser evaluates the media conditions in the sizes attribute before it downloads any images. See the sizes attribute of the [`<img>`](Web-HTML-Reference-Elements-img--54b84efd38.md) and [`<source>`](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements for more information.

For example:

```html
<picture>
  <source
    srcset="small.jpg 480w, medium.jpg 800w, large.jpg 1200w"
    sizes="(max-width: 600px) 400px, 800px"
    type="image/jpeg" />
  <img src="fallback.jpg" alt="Example image" />
</picture>
```

In this example:

- If the viewport is 600px wide or less, the slot size is 400px; otherwise, it is 800px.
- The browser multiplies the slot size by the device pixel ratio to determine the ideal image width, then picks the closest available image from `srcset`.

Without sizes, the browser will use the default size of the image as specified by its dimensions in pixels. This may not be the best fit for all devices, especially if the image is displayed on different screen sizes or in different contexts.

Please note that sizes will have its effect only if width dimension descriptors are provided with srcset instead of pixel ratio values (200w instead of 2x for example).
For more information on using `srcset`, see the [Responsive images](Web-HTML-Guides-Responsive_images--7a568dc8f4.md) documentation.

### The type attribute

The `type` attribute specifies a [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) for the resource URL(s) in the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element's `srcset` attribute. If the user agent does not support the given type, the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element is skipped.

```html
<picture>
  <source srcset="photo.avif" type="image/avif" />
  <source srcset="photo.webp" type="image/webp" />
  <img src="photo.jpg" alt="photo" />
</picture>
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
        >, phrasing content, embedded content
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Zero or more [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements, followed by one
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element, optionally intermixed with
        script-supporting elements.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>Any element that allows embedded content.</td>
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
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLPictureElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLPictureElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture)

## See also

- [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element
- [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element
- Positioning and sizing the picture within its frame: [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) and [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
- [Image file type and format guide](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md)
- [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media feature
