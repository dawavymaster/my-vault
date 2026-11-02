---
title: MDN — Grid wrapper
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Grid_wrapper
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 506f9720812ecf0252749c51be318756e8d3388f9f3ae0d920332ac585454a9d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 308
---

# MDN — Grid wrapper

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Grid layout and accessibility](Web-CSS-Guides-Grid_layout-Accessibility--0d19cf0837.md) · [`grid-template-columns` CSS property](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) · [`margin` CSS property](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md) · [`minmax()` CSS function](Web-CSS-Reference-Values-minmax--532afaf700.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Grid_wrapper) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/grid_wrapper/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/grid_wrapper/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

The grid wrapper pattern is useful for aligning grid content within a central wrapper while also allowing items to break out and align to the edge of the containing element or page.

## Requirements

Items placed on the grid should be able to align to a horizontally-centered max-width wrapper or the outer edges of the grid, or both.

## Recipe

Click "Play" in the code blocks below to edit the example in the MDN Playground:

```html live-sample___grid-wrapper-example
<div class="grid">
  <div class="wrapper">
    <p>
      This item aligns to a central "wrapper" – columns that have a maximum
      width.
    </p>
  </div>
  <div class="full-width">
    <p>This item aligns to the edge of the grid container.</p>
  </div>
  <div class="left-edge">
    <p>
      This item aligns to the left edge of the grid container and the right edge
      of the wrapper.
    </p>
  </div>
  <div class="right-wrapper">
    <p>This item aligns to the right edge of the "wrapper" columns.</p>
  </div>
</div>
```

```css live-sample___grid-wrapper-example
body {
  font: 1.2em sans-serif;
}
.grid {
  display: grid;
  grid-template-columns: minmax(20px, 1fr) repeat(6, minmax(0, 60px)) minmax(
      20px,
      1fr
    );
  grid-auto-rows: minmax(100px, auto);
  grid-gap: 10px;
}

.grid > * {
  border: 2px solid rgb(95 97 110);
  border-radius: 0.5em;
  padding: 20px;
}

.full-width {
  grid-column: 1 / -1;
}

.wrapper {
  grid-column: 2 / -2;
}

.left-edge {
  grid-column: 1 / -2;
}

.right-wrapper {
  grid-column: 4 / -2;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Grid_wrapper)

## Choices made

This recipe uses the CSS grid [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md) function to define the grid track sizes in the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property. For the central columns with a maximum width, we can set a minimum value of `0` or greater and a maximum value that specifies the maximum size the column tracks will grow to. Using [relative](Web-CSS-Reference-Values-length--3aea6e399e.md) or [absolute](Web-CSS-Reference-Values-length--3aea6e399e.md) [length](Web-CSS-Reference-Values-length--3aea6e399e.md) units (pixels, ems, rems) will create a fixed maximum size for the central wrapper, whereas using [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values or [viewport units](Web-CSS-Reference-Values-length--3aea6e399e.md) will cause the wrapper to grow or shrink in response to its context.

The outer two columns have a maximum size of `1fr`, meaning that they will each expand to fill the remaining available space in the grid container.

## Useful fallbacks or alternative methods

To center the grid horizontally on the page you can set a `max-width` along with left and right `auto` [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)s:

```css
.grid {
  max-width: 96vw; /* Limits the width to 96% of the width of the viewport */
  margin: 0 auto; /* horizontally centers the container */
}
```

## Accessibility concerns

Although CSS grid enables positioning items anywhere (within reason), ensuring that your underlying markup follows a logical order is important (see [CSS grid layout and accessibility](Web-CSS-Guides-Grid_layout-Accessibility--0d19cf0837.md) for more details).

## See also

- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
- [CSS grid: More flexibility with `minmax()`](https://css-irl.info/more-flexibility-with-minmax/) (2018)
- [Breaking out with CSS grid](https://rachelandrew.co.uk/archives/2017/06/01/breaking-out-with-css-grid-explained/) (2017)
