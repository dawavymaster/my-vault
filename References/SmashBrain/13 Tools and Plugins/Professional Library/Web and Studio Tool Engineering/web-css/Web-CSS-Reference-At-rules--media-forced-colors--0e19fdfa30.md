---
title: MDN — `forced-colors` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bb764541b072e34a2c346b5cdbca01e64d407f064727e40770b15c2a9c8cec2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 850
---

# MDN — `forced-colors` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`prefers-color-scheme` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`border-color` CSS property](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/forced-colors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/forced-colors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.forced-colors`

## Reference text

The **`forced-colors`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) is used to detect if the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) has enabled a forced colors mode where it enforces a user-chosen limited color palette on the page. An example of a forced colors mode is Windows High Contrast mode.

## Syntax

The `forced-colors` media feature indicates whether or not the browser is currently in forced-colors mode.

### Values

- `none`
  - : Forced colors mode is not active; the page's colors are not being forced into a limited palette.
- `active`
  - : Indicates that forced colors mode is active. The browser provides the color palette to authors through the [CSS system color](Web-CSS-Reference-Values-system-color--bfd4e54605.md) keywords and, if appropriate, triggers the appropriate value of [`prefers-color-scheme`](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) so that authors can adapt the page. The browser selects the value for `prefers-color-scheme` based on the lightness of the `Canvas` system color (see the [color adjust spec](https://drafts.csswg.org/css-color-adjust-1/#forced) for more details).

## Usage notes

### Properties affected by forced-color mode

In forced colors mode, the values of the following properties are treated as if they have no author-level values specified. That is, browser-specified values are used instead. The browser-specified values do not affect the style cascade; the values are instead forced by the browser at paint time.

These browser-specified values are selected from the set of system colors — this ensures a consistent contrast for common UI elements for users that have forced colors enabled.

- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
- [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color)
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)
- [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
- [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
- [-webkit-tap-highlight-color](https://developer.mozilla.org/en-US/docs/Web/CSS/-webkit-tap-highlight-color)
- [SVG fill attribute](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md)
- [SVG stroke attribute](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md)

Additionally the following properties have special behavior in forced colors mode:

- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) is forced to 'none'
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) is forced to 'none'
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) is forced to 'none' for values that are not url-based
- [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) is forced to 'light dark'
- [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md) is forced to 'auto'

The system colors that are forced for the above properties depend on the context of the element. For example the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property on button element will be forced to `ButtonText`. On normal text it will be forced to `CanvasText`. See the [list of system colors](Web-CSS-Reference-Values-system-color--bfd4e54605.md) for additional details of when each might be appropriate in various UI contexts.

> [!NOTE]
> User agents choose system colors based on native element semantics, _not_ on added ARIA roles.
> As an example, adding `role="button"` to a `div` will **not** cause an element's color to be forced to `ButtonText`

In addition to these adjustments, browsers will help ensure text legibility by drawing "backplates" behind text. This is particularly important for preserving contrast when text is placed on top of images.

There are some cases where the user agent does not force the values for the above properties:

When [forced-color-adjust](Web-CSS-Reference-Properties-forced-color-adjust--33cbdf1f52.md) is set to `none` on an element, none of the forced color values will apply, and author styles will be applied as normal. Additionally, the backplate for text will be disabled.

When [forced-color-adjust](Web-CSS-Reference-Properties-forced-color-adjust--33cbdf1f52.md) is set to `preserve-parent-color` on an element, and the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value on the element does not inherit from its parent, then the element will behave the same as setting `preserve-parent-color` to `none`.

When a [system color](Web-CSS-Reference-Values-system-color--bfd4e54605.md) is specified, it will be used instead of the value that would otherwise have been forced.

You can also use system colors with any property _other_ than those listed above, to ensure that the rest of the page integrates with the restricted color palette available in forced colors mode.

### Accessibility concerns

In general, web authors should **not** be using the `forced-colors` media feature to create a separate design for users with this feature enabled. Instead, its intended usage is to make small tweaks to improve usability or legibility when the default application of forced colors does not work well for a given portion of a page.

The high contrast provided by forced colors mode's reduced palette and text backplates is often essential for some users to be able to read or use a given website, so adjustments that affect content should be chosen carefully and targeted to content that is otherwise not legible.

### User preferences

This media feature is active only if the user has enabled color scheme preferences in their operating system. One example of such a feature is High Contrast mode on Windows.

## Examples

> [!NOTE]
> The below example will only work when using a browser that supports this media feature, and with a preference such as High Contrast mode enabled in your OS.

This example is a button that normally gets its contrast via [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md). Under forced colors mode, box-shadow is forced to none, so the example uses the forced-colors media feature to ensure there is a border of the appropriate color (ButtonText in this case)

### HTML

```html
<button class="button">Press me!</button>
```

### CSS

```css
.button {
  border: 0;
  padding: 10px;
  box-shadow:
    -2px -2px 5px gray,
    2px 2px 5px gray;
}

@media (forced-colors: active) {
  .button {
    /* Use a border instead, since box-shadow is forced to 'none' in forced-colors mode */
    border: 2px ButtonText solid;
  }
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors)

## See also

- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [Styling for Windows high contrast with standards for forced colors.](https://blogs.windows.com/msedgedev/2020/09/17/styling-for-windows-high-contrast-with-new-standards-for-forced-colors/)
- [forced-color-adjust](Web-CSS-Reference-Properties-forced-color-adjust--33cbdf1f52.md)
