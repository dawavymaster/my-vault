---
title: MDN — `@media` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18d4e1672a60b70d6ed71e2327504146d6dc4a01025ac6219aba79da9a5879d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1701
---

# MDN — `@media` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.media`

## Reference text

The **`@media`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) can be used to apply part of a style sheet based on the result of one or more [media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md). With it, you specify a media query and a block of CSS to apply to the document if and only if the media query matches the device on which the content is being used.

> [!NOTE]
> In JavaScript, the rules created using `@media` can be accessed with the [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule) CSS object model interface.

[MDN InteractiveExample — CSS Demo: @media](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media)

```css interactive-example
abbr {
  color: #860304;
  font-weight: bold;
  transition: color 0.5s ease;
}

@media (hover: hover) {
  abbr:hover {
    color: #001ca8;
    transition-duration: 0.5s;
  }
}

@media not all and (hover: hover) {
  abbr::after {
    content: " (" attr(title) ")";
  }
}
```

```html interactive-example
<p>
  <abbr title="National Aeronautics and Space Administration">NASA</abbr> is a
  U.S. government agency that is responsible for science and technology related
  to air and space.
</p>
```

## Syntax

```css
/* At the top level of your code */
@media screen and (width >= 900px) {
  article {
    padding: 1rem 3rem;
  }
}

/* Nested within another conditional at-rule */
@supports (display: flex) {
  @media screen and (width >= 900px) {
    article {
      display: flex;
    }
  }
}
```

The `@media` at-rule may be placed at the top level of your code or nested inside any other conditional group at-rule.

For a discussion of media query syntax, please see [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md).

## Description

A media query's `<media-query-list>` includes [`<media-type>`s](#media_types), [`<media-feature>s`](#media_features), and [logical operators](#logical_operators).

### Media types

A _`<media-type>`_ describes the general category of a device.
Except when using the `only` logical operator, the media type is optional and the `all` type is implied.

- `all`
  - : Suitable for all devices.
- `print`
  - : Intended for paged material and documents viewed on a screen in print preview mode. (Please see [paged media](Web-CSS-Guides-Paged_media--7933629505.md) for information about formatting issues that are specific to these formats.)
- `screen`
  - : Intended primarily for screens.

> [!NOTE]
> CSS2.1 and [Media Queries 3](https://drafts.csswg.org/mediaqueries-3/#background) defined several additional media types (`tty`, `tv`, `projection`, `handheld`, `braille`, `embossed`, and `aural`, but they were deprecated in [Media Queries 4](https://drafts.csswg.org/mediaqueries/#media-types) and shouldn't be used.

### Media features

A _`<media feature>`_ describes specific characteristics of the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), output device, or environment.
Media feature expressions test for their presence, value, or range of values, and are entirely optional. Each media feature expression must be surrounded by parentheses.

- [any-hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/any-hover)
  - : Does any available input mechanism allow the user to hover over elements?
- [any-pointer](Web-CSS-Reference-At-rules--media-any-pointer--9499db09d9.md)
  - : Is any available input mechanism a pointing device, and if so, how accurate is it?
- [aspect-ratio](Web-CSS-Reference-At-rules--media-aspect-ratio--606cf88f3f.md)
  - : Width-to-height [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) of the viewport.
- [color](Web-CSS-Reference-At-rules--media-color--9cadd6e8bb.md)
  - : Number of bits per color component of the output device, or zero if the device isn't color.
- [color-gamut](Web-CSS-Reference-At-rules--media-color-gamut--972912bf42.md)
  - : Approximate range of colors that are supported by the user agent and output device.
- [color-index](Web-CSS-Reference-At-rules--media-color-index--61e95faf56.md)
  - : Number of entries in the output device's color lookup table, or zero if the device does not use such a table.
- [device-aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-aspect-ratio)
  - : Width-to-height aspect ratio of the output device. Deprecated in Media Queries Level 4.
- [device-height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-height)
  - : Height of the rendering surface of the output device. Deprecated in Media Queries Level 4.
- [device-posture](Web-CSS-Reference-At-rules--media-device-posture--1f66c924ed.md)
  - : Detects the device's current posture, that is, whether the viewport is in a flat or folded state. Defined in the [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md).
- [device-width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-width)
  - : Width of the rendering surface of the output device. Deprecated in Media Queries Level 4.
- [display-mode](Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md)
  - : The mode in which an application is being displayed: for example, [fullscreen](Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md) or [picture-in-picture](Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md) mode.
    Added in Media Queries Level 5.
- [dynamic-range](Web-CSS-Reference-At-rules--media-dynamic-range--8f0d35e0d8.md)
  - : Combination of brightness, contrast ratio, and color depth that are supported by the user agent and the output device. Added in Media Queries Level 5.
- [forced-colors](Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md)
  - : Detect whether user agent restricts color palette.
    Added in Media Queries Level 5.
- [grid](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/grid)
  - : Does the device use a grid or bitmap screen?
- [height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/height)
  - : Height of the viewport.
- [horizontal-viewport-segments](Web-CSS-Reference-At-rules--media-horizontal-viewport-segments--75d36d9dbf.md)
  - : Detects whether the device has a specified number of viewport segments laid out horizontally.
- [hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover)
  - : Does the primary input mechanism allow the user to hover over elements?
- [inverted-colors](Web-CSS-Reference-At-rules--media-inverted-colors--6dd40ac834.md)
  - : Is the user agent or underlying OS inverting colors?
    Added in Media Queries Level 5.
- [monochrome](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/monochrome)
  - : Bits per pixel in the output device's monochrome frame buffer, or zero if the device isn't monochrome.
- [orientation](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md)
  - : Orientation of the viewport.
- [overflow-block](Web-CSS-Reference-At-rules--media-overflow-block--9ce29573f7.md)
  - : How does the output device handle content that overflows the viewport along the block axis?
- [overflow-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/overflow-inline)
  - : Can content that overflows the viewport along the inline axis be scrolled?
- [pointer](Web-CSS-Reference-At-rules--media-pointer--99f0be2da5.md)
  - : Is the primary input mechanism a pointing device, and if so, how accurate is it?
- [prefers-color-scheme](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md)
  - : Detect if the user prefers a light or dark color scheme.
    Added in Media Queries Level 5.
- [prefers-contrast](Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md)
  - : Detects if the user has requested the system increase or decrease the amount of contrast between adjacent colors.
    Added in Media Queries Level 5.
- [prefers-reduced-data](Web-CSS-Reference-At-rules--media-prefers-reduced-data--7c45c2b70e.md)
  - : Detects if the user has requested the web content that consumes less internet traffic.
- [prefers-reduced-motion](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md)
  - : The user prefers less motion on the page.
    Added in Media Queries Level 5.
- [prefers-reduced-transparency](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md)
  - : Detects if a user has enabled a setting on their device to reduce the transparent or translucent layer effects used on the device.
- [resolution](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/resolution)
  - : Pixel density of the output device.
- [scan](Web-CSS-Reference-At-rules--media-scan--8dc4531d13.md)
  - : Whether display output is progressive or interlaced.
- [scripting](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/scripting)
  - : Detects whether scripting (i.e., JavaScript) is available.
    Added in Media Queries Level 5.
- [shape](Web-CSS-Reference-At-rules--media-shape--34a98d6085.md)
  - : Detects the shape of the device to distinguish rectangular and round displays.
- [update](Web-CSS-Reference-At-rules--media-update--05457716f2.md)
  - : How frequently the output device can modify the appearance of content.
- [vertical-viewport-segments](Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md)
  - : Detects whether the device has a specified number of viewport segments laid out vertically. Added in Media Queries Level 5.
- [video-dynamic-range](Web-CSS-Reference-At-rules--media-video-dynamic-range--e5b8f5f5e1.md)
  - : Combination of brightness, contrast ratio, and color depth that are supported by the video plane of user agent and the output device. Added in Media Queries Level 5.
- [width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/width)
  - : Width of the viewport including width of scrollbar.
- [-moz-device-pixel-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-moz-device-pixel-ratio)
  - : The number of device pixels per CSS pixel. Use the [`resolution`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/resolution) feature with the `dppx` unit instead.
- [-webkit-animation](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-webkit-animation)
  - : The browser supports `-webkit` prefixed CSS [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md). Use the [`@supports (animation)`](Web-CSS-Reference-At-rules--supports--839e2c398e.md) feature query instead.
- [-webkit-device-pixel-ratio](Web-CSS-Reference-At-rules--media--webkit-device-pixel-ratio--fd2c2e5766.md)
  - : The number of device pixels per CSS pixel. Use the [`resolution`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/resolution) feature with the `dppx` unit instead.
- [-webkit-transform-2d](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-webkit-transform-2d)
  - : The browser supports `-webkit` prefixed 2D CSS [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md). Use the [`@supports (transform)`](Web-CSS-Reference-At-rules--supports--839e2c398e.md) feature query instead.
- [-webkit-transform-3d](Web-CSS-Reference-At-rules--media--webkit-transform-3d--fdee52207f.md)
  - : The browser supports `-webkit` prefixed 3D CSS [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md). Use the [`@supports (transform)`](Web-CSS-Reference-At-rules--supports--839e2c398e.md) feature query instead.
- [-webkit-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-webkit-transition)
  - : The browser supports `-webkit` prefixed CSS [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md). Use the [`@supports (transition)`](Web-CSS-Reference-At-rules--supports--839e2c398e.md) feature query instead.

### Logical operators

The _logical operators_ `not`, `and`, `only`, and `or` can be used to compose a complex media query.
You can also combine multiple media queries into a single rule by separating them with commas.

- `and`
  - : Used for combining multiple media features together into a single media query, requiring each chained feature to return `true` for the query to be `true`.
    It is also used for joining media features with media types.
- `not`
  - : Used to negate a media query, returning `true` if the query would otherwise return `false`.
    If present in a comma-separated list of queries, it will only negate the specific query to which it is applied.

    > [!NOTE]
    > In Level 3, the `not` keyword can't be used to negate an individual media feature expression, only an entire media query.

- `only`
  - : Applies a style only if an entire query matches.
    It is useful for preventing older browsers from applying selected styles.
    When not using `only`, older browsers would interpret the query `screen and (width <= 500px)` as `screen`, ignoring the remainder of the query, and applying its styles on all screens.
    If you use the `only` operator, you _must also_ specify a media type.
- `,` (comma)
  - : Commas are used to combine multiple media queries into a single rule.
    Each query in a comma-separated list is treated separately from the others.
    Thus, if any of the queries in a list is `true`, the entire media statement returns `true`.
    In other words, lists behave like a logical `or` operator.
- `or`
  - : Equivalent to the `,` operator. Added in Media Queries Level 4.

### User agent client hints

Some media queries have corresponding [user agent client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).
These are HTTP headers that request content that is pre-optimized for the particular media requirement.
They include [Sec-CH-Prefers-Color-Scheme](../web-http/Web-HTTP-Reference-Headers-Sec-CH-Prefers-Color-Scheme--8bee1ce82d.md) and [Sec-CH-Prefers-Reduced-Motion](../web-http/Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md).

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media)

## Accessibility

To best accommodate people who adjust a site's text size, use [`em`](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)s when you need a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) for your [media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md).

Both [`em`](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) and [`px`](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) are valid units, but [`em`](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) works better if the user changes the browser text size.

Also consider media queries or [HTTP user agent client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) to improve the user's experience.
For example, the media query [`prefers-reduced-motion`](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) or the equivalent HTTP header [Sec-CH-Prefers-Reduced-Motion](../web-http/Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md) can be used to minimize the amount of animation or motion used based on user preferences.

## Security

Because media queries provide insights into the capabilities—and by extension, the features and design—of the device the user is working with, there is the potential that they could be abused to construct a ["fingerprint"](../glossary/Glossary-Fingerprinting--9231530397.md) which identifies the device, or at least categorizes it to some degree of detail that may be undesirable to users.

Because of this potential, a browser may opt to fudge the returned values in some manner in order to prevent them from being used to precisely identify a computer. A browser might also offer additional measures in this area; for example, if Firefox's "Resist Fingerprinting" setting is enabled, many media queries report default values rather than values representing the actual device state.

## Examples

### Testing for print and screen media types

```css
@media print {
  body {
    font-size: 10pt;
  }
}

@media screen {
  body {
    font-size: 13px;
  }
}

@media screen, print {
  body {
    line-height: 1.2;
  }
}
```

The range syntax allows for less verbose media queries when testing for any feature accepting a range, as shown in the below examples:

```css
@media (height > 600px) {
  body {
    line-height: 1.4;
  }
}

@media (400px <= width <= 700px) {
  body {
    line-height: 1.4;
  }
}
```

For more examples, please see [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media)

## See also

- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
- [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule) interface
- CSS [@custom-media](Web-CSS-Reference-At-rules--custom-media--0113dc7e25.md) at-rule
- [Extended Mozilla media features](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Mozilla_extensions#media_features)
- [Extended WebKit media features](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Webkit_extensions#media_features)
