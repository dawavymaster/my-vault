---
title: MDN — Using media queries
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb215fd1d5633d5cf4d5b8a4554770f470bafa30f15d52a8d97a10b235fc7bc2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1686
---

# MDN — Using media queries

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Window: matchMedia() method](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/using/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/using/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Media queries** allow you to apply CSS styles depending on a device's media type (such as print vs. screen) or other features or characteristics such as screen resolution or orientation, [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio), browser [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) width or height, user preferences such as preferring reduced motion, data usage, or transparency.

Media queries are used for the following:

- To conditionally apply styles with the [CSS](Web-CSS--2f6ea8623d.md) [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md), [@custom-media](Web-CSS-Reference-At-rules--custom-media--0113dc7e25.md) and [@import](Web-CSS-Reference-At-rules--import--95293e565f.md) [at-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).
- To target specific media for the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md), [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md), and other [HTML](../web-html/Web-HTML--861c0fcac6.md) elements with the `media=` or `sizes="` attributes.
- To [test and monitor media states](Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md) using the [Window.matchMedia()](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) and [EventTarget.addEventListener()](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) methods.

> [!NOTE]
> The examples on this page use CSS's `@media` for illustrative purposes, but the basic syntax remains the same for all types of media queries.

## Syntax

A media query is composed of an optional _media type_ and any number of _media feature_ expressions, which may optionally be combined in various ways using _logical operators_.
Media queries are case-insensitive.

- [Media types](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) define the broad category of device for which the media query applies: `all`, `print`, `screen`.

  The type is optional (assumed to be `all`) except when using the `only` logical operator.

- [Media features](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) describe a specific characteristic of the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), output device, or environment:
  - [any-hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/any-hover)
  - [any-pointer](Web-CSS-Reference-At-rules--media-any-pointer--9499db09d9.md)
  - [aspect-ratio](Web-CSS-Reference-At-rules--media-aspect-ratio--606cf88f3f.md)
  - [color](Web-CSS-Reference-At-rules--media-color--9cadd6e8bb.md)
  - [color-gamut](Web-CSS-Reference-At-rules--media-color-gamut--972912bf42.md)
  - [color-index](Web-CSS-Reference-At-rules--media-color-index--61e95faf56.md)
  - [device-aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-aspect-ratio) *[deprecated]*
  - [device-height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-height) *[deprecated]*
  - [device-posture](Web-CSS-Reference-At-rules--media-device-posture--1f66c924ed.md)
  - [device-width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-width) *[deprecated]*
  - [display-mode](Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md)
  - [dynamic-range](Web-CSS-Reference-At-rules--media-dynamic-range--8f0d35e0d8.md)
  - [forced-colors](Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md)
  - [grid](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/grid)
  - [height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/height)
  - [hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover)
  - [inverted-colors](Web-CSS-Reference-At-rules--media-inverted-colors--6dd40ac834.md)
  - [monochrome](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/monochrome)
  - [orientation](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md)
  - [overflow-block](Web-CSS-Reference-At-rules--media-overflow-block--9ce29573f7.md)
  - [overflow-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/overflow-inline)
  - [pointer](Web-CSS-Reference-At-rules--media-pointer--99f0be2da5.md)
  - [prefers-color-scheme](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md)
  - [prefers-contrast](Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md)
  - [prefers-reduced-motion](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md)
  - [prefers-reduced-transparency](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md)
  - [resolution](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/resolution)
  - [scripting](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/scripting)
  - [update](Web-CSS-Reference-At-rules--media-update--05457716f2.md)
  - [video-dynamic-range](Web-CSS-Reference-At-rules--media-video-dynamic-range--e5b8f5f5e1.md)
  - [width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/width)

  For example, the [hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover) feature allows a query to check whether the device supports hovering over elements.
  Media feature expressions test for their presence or value, and are entirely optional.
  Each media feature expression must be surrounded by parentheses.

- [Logical operators](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) can be used to compose a complex media query: `not`, `and`, and `only`.
  You can also combine multiple media queries into a single rule by separating them with commas.

A media query computes to `true` when the media type (if specified) matches the device on which a document is being displayed _and_ all media feature expressions compute as true.
Queries involving unknown media types are always false.

> [!NOTE]
> A style sheet with a media query attached to its [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) tag [will still download](https://scottjehl.github.io/CSS-Download-Tests/) even if the query returns `false`, the download will happen but the priority of downloading will be much lower.
> Nevertheless, its contents will not apply unless and until the result of the query changes to `true`.
> You can read why this happens in Tomayac's blog [Why Browsers Download Stylesheets With Non-Matching Media Queries](https://medium.com/@tomayac/why-browsers-download-stylesheets-with-non-matching-media-queries-eb61b91b85a2).

## Targeting media types

Media types describe the general category of a given device.
Although websites are commonly designed with screens in mind, you may want to create styles that target special devices such as printers or audio-based screen readers.
For example, this CSS targets printers:

```css
@media print {
  /* … */
}
```

You can also target multiple devices.
For instance, this `@media` rule uses two media queries to target both screen and print devices:

```css
@media screen, print {
  /* … */
}
```

See [media types](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) for the list of available media types.
Because media types describe devices in very broad terms, most of the originally-defined media types were deprecated, with just `screen`, `print`, and `all` remaining. To target more specific attributes, use _media features_ instead.

## Targeting media features

Media features describe the specific characteristics of a given [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), output device, or environment.
For instance, you can apply specific styles to widescreen monitors, computers that use mice, or devices that are being used in low-light conditions.
This example applies styles when the user's _primary_ input mechanism (such as a mouse) can hover over elements:

```css
@media (hover: hover) {
  /* … */
}
```

Media features are either range or discrete.

_Discrete features_ take their value from an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) set of possible keyword values. For example, the discrete `orientation` feature accepts either `landscape` or `portrait`.

```css
@media print and (orientation: portrait) {
  /* … */
}
```

Many _range features_ can be prefixed with "min-" or "max-" to express "minimum condition" or "maximum condition" constraints.
For example, this CSS will apply styles only if your browser's [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) width is equal to or narrower than 1250px:

```css
@media (max-width: 1250px) {
  /* … */
}
```

The following media queries are equivalent to the above example:

```css
@media (width <= 1250px) {
  /* … */
}

@media (1250px >= width) {
  /* … */
}
```

With media query range features, you can either use the inclusive `min-` and `max-` prefixes or the more concise range syntax operators `<=` and `>=`.

The following media queries are equivalent:

```css
@media (min-width: 30em) and (max-width: 50em) {
  /* … */
}

@media (30em <= width <= 50em) {
  /* … */
}

@media (50em >= width >= 30em) {
  /* … */
}
```

The range comparisons above are inclusive. To exclude the comparison value, use `<` and/or `>`.

```css
@media (30em < width < 50em) {
  /* … */
}

@media (50em > width > 30em) {
  /* … */
}
```

If you create a media feature query without specifying a value, the nested styles will be used as long as the feature's value is not `0` or `none`.
For example, this CSS will apply to any device with a color screen:

```css
@media (color) {
  /* … */
}
```

If a feature doesn't apply to the device on which the browser is running, expressions involving that media feature are always false.

For more [Media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) examples, please see the reference page for each specific feature.

## Creating complex media queries

Sometimes you may want to create a media query that depends on multiple conditions. This is where the _logical operators_ come in: `not`, `and`, and `only`.
Furthermore, you can combine multiple media queries into a comma-separated list; this allows you to apply the same styles in different situations, with the contained media queries evaluated as a logical `or` composition: interpreted as if each media query were within parentheses with an `or` between them.

In the previous example, we saw the `and` operator used to group a media _type_ with a media _feature_.
The `and` operator can also combine multiple media features within a single media query.
The `not` operator negates a media query, or a media feature when used with brackets, basically reversing their normal meanings.
The `or` operator can, under certain conditions, be used to combine multiple media features within a single media query.
Lastly, the `only` operator was used to prevent older browsers from applying the styles without evaluating the media feature expressions but it has no effect in modern browsers.

> [!NOTE]
> In most cases, the `all` media type is used by default when no other type is specified.
> However, if you use the `only` operator, you must explicitly specify a media type. You can see `only screen` or `only print` as a whole.

### Combining multiple types or features

The `and` keyword combines a media feature with a media type _or_ other media features.
This example combines two media features to restrict styles to landscape-oriented devices with a width of at least 30 ems:

```css
@media (width >= 30em) and (orientation: landscape) {
  /* … */
}
```

To limit the styles to devices with a screen, you can chain the media features to the `screen` media type:

```css
@media screen and (width >= 30em) and (orientation: landscape) {
  /* … */
}
```

### Testing for multiple queries

You can use a comma-separated list of media queries to apply styles when the user's device matches any one of various media types, features, or states.

The following rule contains two media queries. The block's styles will apply if either the user's device has a height of 680px or more _or_ if the browser viewport is in portrait mode (the viewport height is greater than the viewport width):

```css
@media (height >= 680px), screen and (orientation: portrait) {
  /* … */
}
```

In this example, if the user is printing to a PDF and the page height is 800px, the media query returns true because the first query component — which tests whether the viewport has a height of `680px` or more — is true.
Likewise, if a user is on a smartphone in portrait mode with a viewport height of 480px, the media query returns true because the second query component is true.

In a comma-separated list of media queries, the individual media queries end at the comma or, in the case of the last media query in the list, at the opening bracket (`{`).

### Inverting a query's meaning

The `not` keyword inverts the meaning of a single media query. For example, the CSS styles in this media query will apply to everything _except_ printed media:

```css
@media not print {
  /* … */
}
```

The `not` negates only the media query it is applied to. The `not`, without parenthesis, negates all the features within the media query in which it is contained. This means, in a comma-separated list of media queries, each `not` applies to the single query it is contained within, applying to _all_ the features within that single query. In this example, the `not` applies to the first media query `screen and (color)`, which concludes at the first comma:

```css
@media not screen and (color), print and (color) {
  /* … */
}
```

Because the query starts with a media type `screen`, you _cannot_ wrap `screen and (color)` with parentheses. On the other hand, if your media query consists of features only, then you _must_ parenthesize the query:

```css
@media not ((width > 1000px) and (color)), print and (color) {
  /* … */
}
```

Parentheses limit the components of the query that get negated. For example, to negate the `(width > 1000px)` query only:

```css
@media (not (width > 1000px)) and (color), print and (color) {
  /* … */
}
```

`not` only negates the query to its right. In this example, we negate the `hover` media feature but not the `screen` media type:

```css
@media screen and not (hover) {
  /* … */
}
```

The `not (hover)` matches if the device has no hover capability. In this case, because of its ordering, the `not` applies to `hover` but not to `screen`.

### Improving compatibility with older browsers

The `only` keyword prevents older browsers that do not support media queries with media features from applying the given styles.
_It has no effect on modern browsers._

```css
@media only screen and (color) {
  /* … */
}
```

### Testing for multiple features with `or`

You can use `or` to test for a match among more than one feature, resolving to `true` if any of the features are true.
For example, the following query tests for devices that have a monochrome display or hover capability:

```css
@media (not (color)) or (hover) {
  /* … */
}
```

Note that you cannot use the `or` operator on the same level as the `and` and `not` operators. You can either separate the media features with a comma or use parenthesis to group sub-expressions of media features to clarify the order of evaluation.

For example, the following queries are both valid:

```css
@media ((color) and (hover)) or (monochrome) {
  /* … */
}

/* or */
@media (color) and (hover), (monochrome) {
  /* … */
}
```

## See also

- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [Container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Testing media queries programmatically](Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md)
- [CSS Animations Between Media Queries](https://davidwalsh.name/animate-media-queries)
- [Extended Mozilla media features](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Mozilla_extensions#media_features)
- [Extended WebKit media features](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Webkit_extensions#media_features)
