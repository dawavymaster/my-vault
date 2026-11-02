---
title: MDN — `light-dark()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7db001d2d1b0de904fcdc5d4b5fe6c93ef6fea94b59ee9619989c0f4d1ce6153
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 573
---

# MDN — `light-dark()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`prefers-color-scheme` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/light-dark/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/light-dark/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.color.light-dark`

## Reference text

The **`light-dark()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) accepts two colors or two images and returns a color or an image based on the active color scheme, without needing a [`prefers-color-scheme`](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) [media feature](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md).

## Syntax

```css-nolint
/* Named color values */
light-dark(
  black,
  white
);

/* RGB color values */
light-dark(
  rgb(0 0 0),
  rgb(255 255 255)
);

/* image url values */
light-dark(
  url("light-icon.png"),
  url("dark-icon.png")
);

/* linear-gradient values */
light-dark(
  linear-gradient(135deg, ghostwhite 20%, tomato),
  linear-gradient(45deg, darkslategray 20%, gold)
);

/* Custom properties */
light-dark(
  var(--light),
  var(--dark)
);
```

### Values

The light-dark() function has two forms:

- Accepts two `<color>` values:
  - `<color>` (light)
    - : The [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value used when the [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) is `light` or no preference is set.
  - `<color>` (dark)
    - : The [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value used when the [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) is `dark`.
- Accepts two `<image>` values:
  - `<image>` (light)
    - : The [&lt;image&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value used when the [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) is `light` or no preference is set.
  - `<image>` (dark)
    - : The [&lt;image&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value used when the [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) is `dark`.
  - `none`
    - : The `none` keyword produces a fully transparent image with no natural size.

## Description

Users can indicate their color scheme preference through their operating system settings (e.g., light or dark mode) or their user agent settings. The `light-dark()` function enables providing either two color values where any `<color>` value is accepted or two image values where any `<image>` value is accepted. The `light-dark()` function returns the first value if the used color scheme is `light` or if no preference is set and the second value if the used color scheme is `dark`.

To enable support for the `light-dark()` color function, the [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) must have a value of `light dark`, usually set on the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md).

```css
:root {
  color-scheme: light dark;
}
body {
  color: light-dark(#333b3c, #efefec);
  background-color: light-dark(#efedea, #223a2c);
}
```

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark)

## Examples

### Setting colors based on a color scheme

By default, in supporting browsers, the color returned by the `light-dark()` color function depends on the user preference set through an operating system's settings (e.g., light or dark mode) or from a user agent setting. You can also change this setting in the browser's [developer tools](https://developer.mozilla.org/en-US/docs/Glossary/developer%20tools).

#### HTML

We include three sections to enable targeting light colors, dark colors, and the colors selected based on the user's preferred color scheme.

```html
<h1><code>light-dark()</code> CSS function</h1>
<section>
  <h2>Automatic</h2>
  <p>This section will react to the users system or user agent setting.</p>
</section>
<section class="light">
  <h2>Light</h2>
  <p>
    This section will be light due to the <code>color-scheme: light;</code>.
  </p>
</section>
<section class="dark">
  <h2>Dark</h2>
  <p>This section will be dark due to the <code>color-scheme: dark;</code>.</p>
</section>
```

#### CSS

We include colors for both light and dark themes. We also define `color-scheme` for the document on the `:root` to enable the `light-dark()` color function for the entire document.

```css-nolint
:root {
  /* this has to be set to switch between light or dark */
  color-scheme: light dark;

  --light-bg: ghostwhite;
  --light-color: darkslategray;
  --light-code: tomato;

  --dark-bg: darkslategray;
  --dark-color: ghostwhite;
  --dark-code: gold;
}
* {
  background-color: light-dark(var(--light-bg), var(--dark-bg));
  color: light-dark(var(--light-color), var(--dark-color));
}
code {
  color: light-dark(var(--light-code), var(--dark-code));
}
```

In addition to enabling the `light-dark()` function, the `color-scheme` property enables overriding a user's color scheme for document sections. Forcing a page section to only use a light or dark color scheme can be done by setting the `color-scheme` property to `light` or `dark`.

> [!NOTE]
> Generally this should not be done, we are using it here for demonstration purposes. If the user has made a preference, you generally should not override their preferences.

```css
.light {
  /* forces light color-scheme */
  color-scheme: light;
}
.dark {
  /* forces dark color-scheme */
  color-scheme: dark;
}
```

```css hidden
section {
  padding: 0.8rem;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark)

### Setting gradient background based on a color scheme

This example uses the same HTML code as the previous example but includes a `<div>` instead of a `<p>`.

```html hidden
<h1><code>light-dark()</code> CSS function with images</h1>
<p class="supports">
  Your browser does not support <code>light-dark()</code> with images.
</p>
<div class="wrapper">
  <section>
    <h2>Automatic</h2>
    <div></div>
  </section>
  <section class="light">
    <h2>Light</h2>
    <div></div>
  </section>
  <section class="dark">
    <h2>Dark</h2>
    <div></div>
  </section>
</div>
```

#### CSS

```css-nolint hidden
:root {
  /* this has to be set to switch between light or dark */
  color-scheme: light dark;

  --light-bg: ghostwhite;
  --light-color: darkslategray;
  --light-code: tomato;

  --dark-bg: darkslategray;
  --dark-color: ghostwhite;
  --dark-code: gold;
}
* {
  background-color: light-dark(var(--light-bg), var(--dark-bg));
  color: light-dark(var(--light-color), var(--dark-color));
}
.wrapper {
  display: flex;
  justify-content: space-around;
  padding: 0.8rem;
}
.light {
  /* forces light color-scheme */
  color-scheme: light;
}
.dark {
  /* forces dark color-scheme */
  color-scheme: dark;
}
section {
  width: 25%;
  padding: 5px;
  color: light-dark(
    var(--light-code),
    var(--dark-code)
  );
  border: 2px solid light-dark(var(--light-code), var(--dark-code));
}
@supports (background-image: light-dark(url("light.png"), url("dark.png"))) {
  .supports {display:none;}
}
```

Firstly, we define light and dark `linear-gradient()` values as custom properties.

```css
:root {
  /*  light dark gradients  */
  --light-grad: linear-gradient(135deg, var(--light-bg) 20%, var(--light-code));
  --dark-grad: linear-gradient(45deg, var(--dark-bg) 30%, var(--dark-code));
}
```

```css hidden
section div {
  width: 80%;
  aspect-ratio: 1/1;
  margin: auto;
  border: 1px solid light-dark(var(--light-code), var(--dark-code));
}
@supports not (
  background-image: light-dark(url("light.png"), url("dark.png"))
) {
  section div {
    width: 60%;
  }
}
```

Then we use the custom properties with `light-dark()` to set the `background-image` property based on the active color scheme.

```css-nolint
section div {
  background-image: light-dark(
    var(--light-grad),
    var(--dark-grad)
  );
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark)

## See also

- [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md)
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [&lt;image&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- [`prefers-contrast`](Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md) [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) feature
- [`contrast()`](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
- [WCAG: color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md)
- [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md) and [var](Web-CSS-Reference-Values-var--5d74ca948d.md)
