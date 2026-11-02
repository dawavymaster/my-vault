---
title: MDN — `@font-face` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad67c8023bdccd89867cc050e942a24bf6e2b1ba418fd6490da1415956e6fff9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 835
---

# MDN — `@font-face` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) · [Web Open Font Format (WOFF)](Web-CSS-Guides-Fonts-WOFF--283331399f.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`font-display` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-feature-settings` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-feature-settings--a0c4710707.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.font-face`

## Reference text

The **`@font-face`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) specifies a custom font with which to display text; the font can be loaded from either a remote server or a locally-installed font on the user's own computer.

## Syntax

```css
@font-face {
  font-family: "Trickster";
  src:
    local("Trickster"),
    url("trickster-COLRv1.woff2") format("woff2") tech(color-COLRv1),
    url("trickster-outline.woff2") format("woff2");
}
```

### Descriptors

- [ascent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override)
  - : Defines the ascent metric for the font.
- [descent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override)
  - : Defines the descent metric for the font.
- [font-display](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md)
  - : Determines how a font face is displayed based on whether and when it is downloaded and ready to use.
- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family)
  - : Specifies a name that will be used as the font face value for font properties. A `font-family` name is required for the `@font-face` rule to be valid.
- [font-stretch](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md)
  - : A [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch) value. Accepts two values to specify a range that is supported by a font face, for example `font-stretch: 50% 200%;`
- [font-style](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md)
  - : A [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style) value. Accepts two values to specify a range that is supported by a font face, for example `font-style: oblique 20deg 50deg;`
- [font-weight](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)
  - : A [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) value. Accepts two values to specify a range that is supported by a font face, for example `font-weight: 100 400;`
- [font-feature-settings](Web-CSS-Reference-At-rules--font-face-font-feature-settings--a0c4710707.md)
  - : Allows control over advanced typographic features in OpenType fonts.
- [font-variation-settings](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md)
  - : Allows low-level control over OpenType or TrueType font variations, by specifying the four-letter axis names of the features to vary, along with their variation values.
- [font-width](Web-CSS-Reference-At-rules--font-face-font-width--5dbac628c9.md)
  - : Allows authors to specify a normal, condensed, or expanded face for the specified fonts.
- [line-gap-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/line-gap-override)
  - : Defines the line gap metric for the font.
- [size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust)
  - : Defines a multiplier for glyph outlines and metrics associated with this font. This makes it easier to harmonize the designs of various fonts when rendered at the same font size.
- [src](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md)
  - : Specifies references to font resources including hints about the font format and technology. A `src` is required for the `@font-face` rule to be valid.
- [unicode-range](Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md)
  - : The range of Unicode code points to be used from the font.

## Description

It's common to use both `url()` and `local()` together, so that the user's installed copy of the font is used if available, falling back to downloading a copy of the font if it's not found on the user's device.

If the `local()` function is provided, specifying a font name to look for on the user's device, and if the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) finds a match, that local font is used. Otherwise, the font resource specified using the `url()` function is downloaded and used.

Browsers attempt to load resources in their list declaration order, so usually `local()` should be written before `url()`. Both functions are optional, so a rule block containing only one or more `local()` without `url()` is possible.
If more specific fonts with `format()` or `tech()` values are desired, these should be listed _before_ versions that don't have these values, as the less specific variant would otherwise be tried and used first.

For web delivery, it's generally best to serve fonts in WOFF2 format, because it compresses fonts more efficiently than older formats like WOFF or OpenType, reducing file size and improving load times. WOFF2 is also well supported in modern browsers, making it a safe default choice for most websites.

By allowing authors to provide their own fonts, `@font-face` makes it possible to design content without being limited to the so-called "web-safe" fonts (that is, the fonts that are so common that they're considered to be universally available). The ability to specify the name of a locally-installed font to look for and use makes it possible to customize the font beyond the basics while making it possible to do so without relying on an internet connection.

> [!NOTE]
> Fallback strategies for loading fonts on older browsers are described in the [`src` descriptor page](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md).

The `@font-face` at-rule may be used not only at the top level of a CSS, but also inside any [CSS conditional-group at-rule](Web-CSS-Guides-Conditional_rules--99d1fddca4.md).

### Font MIME Types

| Format                 | MIME type    |
| ---------------------- | ------------ |
| TrueType               | `font/ttf`   |
| OpenType               | `font/otf`   |
| Web Open Font Format   | `font/woff`  |
| Web Open Font Format 2 | `font/woff2` |

### Notes

- Web fonts are subject to the same domain restriction (font files must be on the same domain as the page using them), unless [HTTP access controls](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) are used to relax this restriction.
- `@font-face` cannot be declared within a CSS selector. For example, the following will not work:

  ```css example-bad
  .className {
    @font-face {
      font-family: "MyHelvetica";
      src:
        local("Helvetica Neue Bold"), local("HelveticaNeue-Bold"),
        url("MgOpenModernaBold.woff2");
      font-weight: bold;
    }
  }
  ```

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face)

## Examples

### Specifying a downloadable font

This example specifies a downloadable font to use, applying it to the entire body of the document:

```html live-sample___web-font-example
<body>
  This is Bitstream Vera Serif Bold.
</body>
```

```css live-sample___web-font-example
@font-face {
  font-family: "Bitstream Vera Serif Bold";
  src: url("https://mdn.github.io/shared-assets/fonts/FiraSans-Regular.woff2");
}

body {
  font-family: "Bitstream Vera Serif Bold", serif;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face)

### Specifying local font alternatives

In this example, the user's local copy of "Helvetica Neue Bold" is used; if the user does not have that font installed (both the full font name and the Postscript name are tried), then the downloadable font named "MgOpenModernaBold.woff2" is used instead:

```css
@font-face {
  font-family: "MyHelvetica";
  src:
    local("Helvetica Neue Bold"), local("HelveticaNeue-Bold"),
    url("MgOpenModernaBold.woff2");
  font-weight: bold;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face)

## See also

- [About WOFF](Web-CSS-Guides-Fonts-WOFF--283331399f.md)
- [Transfonter webfont generator](https://transfonter.org/)
- [Beautiful fonts with @font-face](https://hacks.mozilla.org/2009/06/beautiful-fonts-with-font-face/)
- [Font Library](https://fontlibrary.org/)
