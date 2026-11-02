---
title: MDN — `color-scheme` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ad24b32d862a4b2e979836afc978760f650820704a2374b212d02618f0d36f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 578
---

# MDN — `color-scheme` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) · [`prefers-color-scheme` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`accent-color` CSS property](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/color-scheme/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/color-scheme/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.color-scheme`

## Reference text

The **`color-scheme`** [CSS](Web-CSS--2f6ea8623d.md) property allows an element to indicate which color schemes it can comfortably be rendered in. User agents change the following aspects of the UI chrome to match the used color scheme:

- The color of the canvas surface.
- The default colors of scrollbars and other interaction UI.
- The default colors of form controls.
- The default colors of other browser-provided UI, such as "spellcheck" underlines.

Component authors must use the [`prefers-color-scheme`](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media feature to support the color schemes on the rest of the elements.

Common choices for operating system color schemes are "light" and "dark", or "day mode" and "night mode". When a user selects one of these color schemes, the operating system makes adjustments to the user interface. This includes [form controls](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md), [scrollbars](Web-CSS-Guides-Scrollbars_styling--60180768a3.md), and the used values of [CSS system colors](Web-CSS-Reference-Values-system-color--bfd4e54605.md).

[MDN InteractiveExample — CSS Demo: color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme)

```css interactive-example-choice
color-scheme: normal;
```

```css interactive-example-choice
color-scheme: dark;
```

```css interactive-example-choice
color-scheme: light;
```

```html interactive-example
<section class="default-example container" id="default-example">
  <textarea id="example-element">Text Area</textarea>
</section>
```

```css interactive-example
#example-element {
  width: 80%;
  height: 50%;
}
```

## Syntax

```css
color-scheme: normal;
color-scheme: light;
color-scheme: dark;
color-scheme: light dark;
color-scheme: only light;

/* Global values */
color-scheme: inherit;
color-scheme: initial;
color-scheme: revert;
color-scheme: revert-layer;
color-scheme: unset;
```

### Values

This property is specified as one of the following keyword values:

- `normal`
  - : Indicates that the element can be rendered using the page's [color scheme](../web-html/Web-HTML-Reference-Elements-meta-name-color-scheme--e4288c83ea.md) settings. If the page does not have a color scheme set, the element is rendered using the page's default color settings.
- `light`
  - : Indicates that the element can be rendered using the operating system _light_ color scheme.
- `dark`
  - : Indicates that the element can be rendered using the operating system _dark_ color scheme.
- `only`
  - : Forbids the user agent from overriding the color scheme for the element.

    Can be used to turn off color overrides caused by Chrome's [Auto Dark Theme](https://developer.chrome.com/blog/auto-dark-theme/#per-element-opt-out), by applying `color-scheme: only light;` on a specific element or `:root`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme)

## Examples

### Declaring color scheme preferences

To opt the entire page into the user's color scheme preferences, declare `color-scheme` on the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) element.

```css
:root {
  color-scheme: light dark;
}
```

To opt in specific elements to the user's color scheme preferences, declare `color-scheme` on those elements.

```css
header {
  color-scheme: only light;
}
main {
  color-scheme: light dark;
}
footer {
  color-scheme: only dark;
}
```

Along with the above CSS, also include the [`<meta name="color-scheme">`](../web-html/Web-HTML-Reference-Elements-meta-name-color-scheme--e4288c83ea.md) HTML [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) tag in the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md), before any CSS style information, to inform user agents about the preferred color scheme, helping prevent unwanted screen flashes during the page load.

### Styling based on color schemes

To style elements based on color scheme preferences, use the [`prefers-color-scheme`](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query. The example below opts in the entire page to using both light and dark operating system color schemes via the `color-scheme` property, and then uses `prefers-color-scheme` to specify the desired foreground and background colors for individual elements in those color schemes.

```css
:root {
  color-scheme: light dark;
}

@media (prefers-color-scheme: light) {
  .element {
    color: black;
    background-color: white;
  }
}

@media (prefers-color-scheme: dark) {
  .element {
    color: white;
    background-color: black;
  }
}
```

Alternatively, use the [`light-dark()`](Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md) [`<color>` function](Web-CSS-Reference-Values-Functions--3a99218b28.md) to set the foreground and background colors for the different color schemes using a more compact code structure:

```css
:root {
  color-scheme: light dark;
}

.element {
  color: light-dark(black, white);
  background-color: light-dark(white, black);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme)

## See also

- [`prefers-color-scheme`](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query to detect user preferences for color schemes.
- [light-dark()](Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md) color function to set colors for both light and dark color schemes.
- Other color-related properties: [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [accent-color](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color), [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md), [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md), and [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [print-color-adjust](Web-CSS-Reference-Properties-print-color-adjust--7dc0702a06.md)
- [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)
