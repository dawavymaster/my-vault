---
title: MDN — `forced-color-adjust` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49d908e60a66dd490a3419de94b1c3796dd7a078e7fab31d8275fc763e9c2461
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 362
---

# MDN — `forced-color-adjust` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [`forced-colors` CSS media feature](Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md) · [`print-color-adjust` CSS property](Web-CSS-Reference-Properties-print-color-adjust--7dc0702a06.md) · [`inherit` CSS keyword](Web-CSS-Reference-Values-inherit--3446314b8e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/forced-color-adjust/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/forced-color-adjust/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.forced-color-adjust`

## Reference text

The **`forced-color-adjust`** [CSS](Web-CSS--2f6ea8623d.md) property allows authors to opt certain elements out of forced colors mode. This then restores the control of those values to CSS.

## Syntax

```css
forced-color-adjust: auto;
forced-color-adjust: none;
forced-color-adjust: preserve-parent-color;

/* Global values */
forced-color-adjust: inherit;
forced-color-adjust: initial;
forced-color-adjust: revert;
forced-color-adjust: revert-layer;
forced-color-adjust: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : The element's colors are adjusted by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) in forced colors mode. This is the default value.
- `none`
  - : The element's colors are not automatically adjusted by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) in forced colors mode.
- `preserve-parent-color`
  - : In forced colors mode, if the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property inherits from its parent (i.e., there is no [cascaded value](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) or the cascaded value is `currentColor`, [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), or another keyword that inherits from the parent), then it computes to the [used color](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of its parent's `color` property. In all other cases, it behaves the same as `none`.

## Usage notes

This property should only be used to makes changes that will support a user's color and contrast requirements. For example, if you become aware that the color optimizations made by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) result in a poor experience when in a high contrast or dark mode. Using this property would enable tweaking of the result in that mode to provide a better experience. **It should not be used to prevent user choices being respected**.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust)

## Examples

### Preserving colors

In the example below the first box will use the color scheme that the user has set. For example in Windows High Contrast mode black scheme it will have a black background and white text. The second box will preserve the site colors set on the `.box` class.

By using the [forced-colors](Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md) media feature, you could add any other optimizations for forced color mode alongside the `forced-color-adjust` property.

#### CSS

```css
.box {
  border: 5px solid grey;
  background-color: #cccccc;
  width: 300px;
  margin: 20px;
  padding: 10px;
}

@media (forced-colors: active) {
  .forced {
    forced-color-adjust: none;
  }
}
```

#### HTML

```html
<div class="box">
  <p>This is a box which should use your color preferences.</p>
</div>

<div class="box forced">
  <p>This is a box which should stay the colors set by the site.</p>
</div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust)

The following screenshot shows the image above in Windows High Contrast Mode:

[Source image: The example above in high contrast mode shows the first box with a black background the second with the gray background of the CSS.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust/windows-high-contrast.jpg)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/forced-color-adjust)

## See also

- [Styling for Windows high contrast with standards for forced colors.](https://blogs.windows.com/msedgedev/2020/09/17/styling-for-windows-high-contrast-with-new-standards-for-forced-colors/)
- [print-color-adjust](Web-CSS-Reference-Properties-print-color-adjust--7dc0702a06.md)
