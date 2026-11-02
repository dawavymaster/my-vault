---
title: MDN — <meta name="text-scale">
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ad8d45f676ed35b7bfef641dc9862240586a60698432a4cb0b71b5909f3419e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1200
upstream_status:
- experimental
---

# MDN — <meta name="text-scale">

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Numeric data types](../web-css/Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) · [`@media` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`env()` CSS function](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md) · [`initial` CSS keyword](../web-css/Web-CSS-Reference-Values-initial--d348bd4396.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/text-scale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/text-scale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.meta.name.text-scale`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

The **`text-scale`** value for the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of a [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element enables opting the page in to having the [html](Web-HTML-Reference-Elements-html--8e0215d858.md) root element's initial [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) scale in proportion to OS and browser-level text scale settings.

> [!WARNING]
> If you include `<meta name="text-scale" content="scale" />` on your website to opt in to this text scaling behavior, you must test that it supports text sizes up to the maximum text-scaling factor for your target platforms. This typically ranges from 200% to over 300% on mobile platforms, with some accessibility features enabling even larger text scaling. Make sure your website does not look broken for users setting larger or smaller operating system font-size preferences.

## Usage notes

A `<meta name="text-scale">` element has the following additional attributes:

- [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md)
  - : Specifies the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) scale opt-in behavior.
    Its value is a keyword, which can be one of the following:
    - `scale`
      - : Opts the page in to having the [html](Web-HTML-Reference-Elements-html--8e0215d858.md) root element's initial [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) scale in proportion to OS and browser-level text scale settings. It also causes the browser to disable existing browser-based mechanisms and heuristics (for example, text auto-sizing on mobile).
    - `legacy`
      - : The default value. The page is not opted in to the root element's `font-size` scaling in proportion to OS and browser-level text scale settings. This has the same effect as not including the `<meta>` element at all (OS-level font preferences are ignored.)

## Description

The `<meta name="text-scale" content="scale" />` element can be included in a document's [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) to signal to the browser that the page is sized in a way that will scale well across various user-selected font size preferences; it also disables existing browser-based mechanisms and heuristics.

Specifically, it defines the value of the [html](Web-HTML-Reference-Elements-html--8e0215d858.md) root element's initial `font-size` to scale in proportion to user-defined OS and browser-level font size settings. The [initial](../web-css/Web-CSS-Reference-Values-initial--d348bd4396.md) value of the root [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) is `medium`, which defines the [`rem`](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) unit's value. Provided you set or allow the root `font-size` to default to a [local or root font-relative `<length>`](../web-css/Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) unit, any subsequent keyword (like `medium`) or font-relative length (such as `em` and `rem`) will be scaled in proportion to OS or browser font size settings.

For example, with `<meta name="text-scale" content="scale">` included on the page, the following rule:

```css
p {
  font-size: medium;
}
```

would result in all [p](Web-HTML-Reference-Elements-p--efd25df974.md) elements receiving a scaled font size. You could also set `font-size` to `initial` to get the same effect.

On mobile platforms, this is not the case by default. `<meta name="text-scale" content="scale" />` enables this scaling. On desktop platforms, the effect is that the [`env(preferred-text-scale)`](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md) environment variable is made to reflect the multiplier that corresponds to browser font size settings, but other than that, it has no discernable advantage.

### Usage summary

To summarize, set `scale` only if your app is designed to support font scaling. Recommended usage is to:

1. Include `<meta name="text-scale" content="scale" />` in the `<head>` of your page.
2. Don't override the initial [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) `font-size` with an [absolute length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) value (like `16px`).
3. Use only [font-relative units](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) such as `em`/`rem` or keywords such as `small`, `x-large`, etc. to size content.

### `<meta name="text-scale">` versus `env(preferred-text-scale)`

Using `<meta name="text-scale" />` to size dimensions relative to OS text scale settings is recommended over the [`env(preferred-text-scale)`](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md) environment variable. They have similar effects on mobile, but `<meta>` also provides improvements for desktop browsers (and is easier to use).

Avoid using both features together, as text scaling may be applied twice, making small font-relative dimensions smaller and large font-relative dimensions larger.

## Examples

### Meta viewport text-scale demonstration

This example demonstrates the effect of `<meta name="text-scale" content="scale">`.

#### HTML

We include the `<meta name="text-scale" content="scale">` element in the document `<head>`, plus a [`<meta name="viewport">`](Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md) element to ensure correct display on mobile devices. We also include some text content inside [p](Web-HTML-Reference-Elements-p--efd25df974.md) elements with different `class` attributes set on them to allow us to target them with different styles.

```html live-sample___text-scale
<!doctype html>
<html lang="en-US">
  <head>
    <meta name="text-scale" content="scale" />
    <meta name="viewport" content="width=device-width" />
  </head>
  <body>
    <p class="text-scale">
      This font size obeys the user's font preferences, whether those
      preferences are specified at the operating system level or the user agent
      level.
    </p>
    <p class="fixed">
      This font size does NOT respect the user's font preferences, even with
      text-scale set.
      <span class="text-scale">But this font size does!</span>
    </p>
  </body>
</html>
```

```html hidden live-sample___no-text-scale
<!doctype html>
<html lang="en-US">
  <head>
    <meta name="viewport" content="width=device-width" />
  </head>
  <body>
    <p class="text-scale">
      This font size does not obey the user's font preferences, whether those
      preferences are specified at the operating system level or the user agent
      level.
    </p>
    <p class="fixed">
      This font size does NOT respect the user's font preferences.
      <span class="text-scale">Neither does this!</span>
    </p>
  </body>
</html>
```

#### CSS

Text containers with a `class` of `text-scale` are given a [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of `1rem`, which means that in browsers that support `<meta name="text-scale" content="scale">`, that text will scale as the OS/browser font settings are changed. Text containers with a `class` of `fixed` are given a `font-size` of `20px`, which means that this text will remain at a fixed size as the OS/browser font settings are changed.

```css live-sample___text-scale live-sample___no-text-scale
.text-scale {
  font-size: 1rem;
}

.fixed {
  font-size: 20px;
}
```

#### Result

This version has the `<meta name="text-scale">` element included:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

This version does NOT have the `<meta name="text-scale">` element included:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

Test these examples in a mobile browser. Change the preferred font size in the mobile device's display or accessibility settings. Note how, in the first example, when `<meta name="text-scale">` is included, the top and bottom lines of text scale in proportion to the OS settings, whereas the middle line, with the `font-size` set using absolute units, doesn't change size. Without the `<meta name="text-scale">` element, text does not scale proportionally with OS settings.

To make testing easier, you can open both versions full screen in a separate tab using the links below:

- [MDN LiveSampleLink — text-scale](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)
- [MDN LiveSampleLink — no-text-scale](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

### A text-scale-responsive layout

This example demonstrates that with `<meta name="text-scale">` applied to a page, font-relative sizes can be used inside [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) queries to cause mobile browsers to automatically adjust breakpoints as the OS text size is changed.

#### HTML

Like the previous example, our markup again includes the `<meta name="text-scale">` and `<meta name="viewport">` elements in the `<head>`. In this demo, the body content contains two elements — [main](Web-HTML-Reference-Elements-main--406ead69db.md) and [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md) — to represent a main content column and a sidebar.

```html live-sample___text-scale-layout
<!doctype html>
<html lang="en-US">
  <head>
    <meta name="text-scale" content="scale" />
    <meta name="viewport" content="width=device-width" />
  </head>
  <body>
    <main>Main content</main>
    <aside>Aside content</aside>
  </body>
</html>
```

#### CSS

By default, the main content and sidebar are laid out one below the other. We include a [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) query that lays the elements out side-by-side using [CSS Grid](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) when the viewport becomes wider than `35rem`.

```css hidden live-sample___text-scale-layout
body {
  margin: 0;
}

main,
aside {
  background-color: silver;
  padding: 24px;
  font-size: 1.5rem;
}
```

```css live-sample___text-scale-layout
@media (width > 35rem) {
  body {
    display: grid;
    gap: 24px;
    grid-template-columns: 1fr 18.75rem;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

Test this in a mobile browser. You'll see that, as the OS font size is increased, the breakpoint size increases in proportion to it. At larger OS font sizes, the main and aside will start to appear on top of each other whereas previously they appeared side-by-side. You may have to look at it in landscape orientation to see the effect.

You can open the demo in a separate tab using the link below to make testing easier:

[MDN LiveSampleLink — text-scale-layout](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)

## See also

- [`env(preferred-text-scale)`](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md)
- [[meta text-scale] Support for WebView](https://chromium.googlesource.com/chromium/src/+/b29d63222d10f4c7e620d057578d737969eb7ae3) on chromium.googlesource.com (2026)
