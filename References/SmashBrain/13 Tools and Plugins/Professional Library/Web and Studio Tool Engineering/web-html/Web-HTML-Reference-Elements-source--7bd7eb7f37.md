---
title: MDN — `<source>` HTML media or image source element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 230997b8cd30e165e037e7f1017d2fb4ec3f160bda37d2df724e092681086d9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1394
---

# MDN — `<source>` HTML media or image source element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) · [HTMLSourceElement](../web-api/Web-API-HTMLSourceElement--5a9cd9fa8c.md) · [CSS media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.source`

## Reference text

The **`<source>`** [HTML](Web-HTML--861c0fcac6.md) element specifies one or more media resources for the [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md), [audio](Web-HTML-Reference-Elements-audio--6720109902.md), and [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) elements. It is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element), which means that it has no content and does not require a closing tag. This element is commonly used to offer the same media content in multiple file formats in order to provide compatibility with a broad range of browsers given their differing support for [image file formats](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md) and [media file formats](../web-media/Web-Media-Guides-Formats--8b53da79ac.md).

[MDN InteractiveExample — HTML Demo: &lt;source&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/source)

```html interactive-example
<video controls width="250" height="200" muted>
  <source src="/shared-assets/videos/flower.webm" type="video/webm" />
  <source src="/shared-assets/videos/flower.mp4" type="video/mp4" />
  Download the
  <a href="/shared-assets/videos/flower.webm">WEBM</a>
  or
  <a href="/shared-assets/videos/flower.mp4">MP4</a>
  video.
</video>
```

## Attributes

This element supports all [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md). In addition, the following attributes can be used with it:

- `type`
  - : Specifies the [MIME media type of the image](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md) or [other media type](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md), optionally including a [`codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md).

- `src`
  - : Specifies the URL of the media resource. Required if the parent of `<source>` is [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md). Not allowed if the parent is [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md).

- `srcset`
  - : Specifies a comma-separated list of one or more image URLs and their descriptors. Required if the parent of `<source>` is [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md). Not allowed if the parent is [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).

    The list consists of strings separated by commas, indicating a set of possible images for the browser to use. Each string is composed of:
    - A URL specifying an image location.
    - An optional width descriptor—a positive integer directly followed by `"w"`, such as `300w`.
    - An optional pixel density descriptor—a positive floating number directly followed by `"x"`, such as `2x`.

    Each string in the list must have either a width descriptor or a pixel density descriptor to be valid. These two descriptors should not be used together; only one should be used consistently throughout the list. The value of each descriptor in the list must be unique. The browser chooses the most adequate image to display at a given point of time based on these descriptors. If the descriptors are not specified, the default value used is `1x`. If the `sizes` attribute is also present, then each string must include a width descriptor. If the browser does not support `srcset`, then `src` will be used for the default image source.

- `sizes`
  - : Specifies a list of source sizes that describe the final rendered width of the image. Allowed if the parent of `<source>` is [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md). Not allowed if the parent is [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).

    The list consists of source sizes separated by commas. Each source size is media condition-length pair. Before laying the page out, the browser uses this information to determine which image defined in [`srcset`](#srcset) to display. Note that `sizes` will take effect only if width descriptors are provided with `srcset`, not pixel density descriptors (i.e., `200w` should be used instead of `2x`).

- `media`
  - : Specifies the [media query](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) for the resource's intended media.

- `height`
  - : Specifies the intrinsic height of the image in pixels. Allowed if the parent of `<source>` is a [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md). Not allowed if the parent is [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).

    The height value must be an integer without any units.

- `width`
  - : Specifies the intrinsic width of the image in pixels. Allowed if the parent of `<source>` is a [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md). Not allowed if the parent is [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).

    The width value must be an integer without any units.

## Usage notes

The `<source>` element is a **[void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element)**, which means that it not only has no content but also has no closing tag. That is, you _never_ use `</source>` in your HTML.

The browser goes through a list of `<source>` elements to find a format it supports. It uses the first one it can display. For each `<source>` element:

- If the `type` attribute isn't specified, the browser retrieves the media's type from the server and determines if it can be displayed. If the media can't be rendered, the browser checks the next `<source>` in the list.
- If the `type` attribute is specified, the browser immediately compares it with the media types it can display. If the type is not supported, the browser skips querying the server and directly checks the next `<source>` element.

If none of the `<source>` elements provide a usable source:

- In the case of a `<picture>` element, the browser will fall back to using the image specified in the `<picture>` element's [img](Web-HTML-Reference-Elements-img--54b84efd38.md) child.
- In the case of an `<audio>` or `<video>` element, the browser will fall back to displaying the content included between the element's opening and closing tags.

For information about image formats supported by web browsers and guidance on selecting appropriate formats to use, see our [Image file type and format guide](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md). For details on the video and audio media types you can use, see the [Media type and format guide](../web-media/Web-Media-Guides-Formats--8b53da79ac.md).

## Examples

### Using the `type` attribute with `<video>`

This example demonstrates how to offer a video in different formats: WebM for browsers that support it, Ogg for those that support Ogg, and QuickTime for browsers that support QuickTime. If the `<audio>` or `<video>` element is not supported by the browser, a notice is displayed instead. If the browser supports the element but does not support any of the specified formats, an `error` event is raised on the `<audio>` or `<video>` element and the default media controls (if enabled) will indicate an error. For more details on which media file formats to use and their browser support, refer to our [Media type and format guide](../web-media/Web-Media-Guides-Formats--8b53da79ac.md).

```html
<video controls>
  <source src="foo.webm" type="video/webm" />
  <source src="foo.ogg" type="video/ogg" />
  <source src="foo.mov" type="video/quicktime" />
  I'm sorry; your browser doesn't support HTML video.
</video>
```

### Using the `media` attribute with `<video>`

This example demonstrates how to offer an alternate source file for viewports above a certain width. When a user's browsing environment meets the specified `media` condition, the associated `<source>` element is chosen. The contents of its `src` attribute are then requested and rendered. If the `media` condition does not match, the browser will move on to the next `<source>` in the list. The second `<source>` option in the code below has no `media` condition, so it will be selected for all other browsing contexts.

```html
<video controls>
  <source src="foo-large.webm" media="(width >= 800px)" />
  <source src="foo.webm" />
  I'm sorry; your browser doesn't support HTML video.
</video>
```

For more examples, the [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) article in the Learn area is a great resource.

### Using the `media` attribute with `<picture>`

In this example, two `<source>` elements are included within [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md), providing versions of an image to use when the available space exceeds certain widths. If the available width is less than the smallest of these widths, the browser will fall back to the image specified in the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element.

```html
<picture>
  <source srcset="mdn-logo-wide.png" media="(width >= 800px)" />
  <source srcset="mdn-logo-medium.png" media="(width >= 600px)" />
  <img src="mdn-logo-narrow.png" alt="MDN Web Docs" />
</picture>
```

With the `<picture>` element, you must always include an `<img>` with a fallback image. Also, make sure to add an `alt` attribute for accessibility, unless the image is purely decorative and irrelevant to the content.

### Using `height` and `width` attributes with `<picture>`

In this example, three `<source>` elements with `height` and `width` attributes are included in a [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md) element.
A [media query](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) allows the browser to select an image to display with the `height` and `width` attributes based on the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) size.

```html
<picture>
  <source
    srcset="landscape.png"
    media="(width >= 1000px)"
    width="1000"
    height="400" />
  <source
    srcset="square.png"
    media="(width >= 800px)"
    width="800"
    height="800" />
  <source
    srcset="portrait.png"
    media="(width >= 600px)"
    width="600"
    height="800" />
  <img
    src="fallback.png"
    alt="Image used when the browser does not support the sources"
    width="500"
    height="400" />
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
      <td>None.</td>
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
        <div>
          A media element—[audio](Web-HTML-Reference-Elements-audio--6720109902.md) or
          [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)—and it must be placed before any
          <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
            >flow content</a
          >
          or [track](Web-HTML-Reference-Elements-track--87c55428c6.md) element.
        </div>
        <div>
          A [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md) element, and it must be placed
          before the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element.
        </div>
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
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLSourceElement](../web-api/Web-API-HTMLSourceElement--5a9cd9fa8c.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/source)

## See also

- [audio](Web-HTML-Reference-Elements-audio--6720109902.md) element
- [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md) element
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) element
- [Image file type and format guide](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md)
- [Media type and format guide](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
- [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md)
