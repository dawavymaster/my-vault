---
title: MDN — Styling columns
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Styling_columns
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de14765fb959383e53f6fe9466845e9ad79fbdf49950d29f167ccbfe3be0542f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — Styling columns

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Mastering wrapping of flex items](Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md) · [Aligning items in CSS grid layout](Web-CSS-Guides-Grid_layout-Box_alignment--e046ba9b0f.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [Spanning and balancing columns](Web-CSS-Guides-Multicol_layout-Spanning_balancing_columns--6b79d4808f.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Styling_columns) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/multicol_layout/styling_columns/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/multicol_layout/styling_columns/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

As column boxes created inside multi-column (_multicol_) containers are anonymous boxes, styling individual columns is not possible, but we can style the gaps between the columns and the container in general. This guide explains how to change the gap and style rules between columns.

## Column gaps

The gap between columns is controlled using the [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) or [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) property. The `column-gap` property is defined in the [multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module. The `gap` property is defined in the [box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module. This is a unified property to define gaps between boxes in all layouts that support gaps, including [CSS grid layout](Web-CSS-Guides-Grid_layout-Box_alignment--e046ba9b0f.md) and [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md).

The initial value of `column-gap` is `1em`, which prevents columns from running into each other. In other layout methods, `column-gap` is supported as a synonym for `gap`, but with an initial value of `0`. The keyword value `normal` sets `column-gap` to the initial value.

You can change the gap by using any [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value. In the example below, the `column-gap` is set to `40px`.

```html live-sample___column-gap
<div class="container">
  <p>
    Veggies es bonus vobis, proinde vos postulo essum magis kohlrabi welsh onion
    daikon amaranth tatsoi tomatillo melon azuki bean garlic.
  </p>
  <p>
    Gumbo beet greens corn soko endive gumbo gourd. Parsley shallot courgette
    tatsoi pea sprouts fava bean collard greens dandelion okra wakame tomato.
    Dandelion cucumber earthnut pea peanut soko zucchini.
  </p>
  <p>
    Turnip greens yarrow ricebean rutabaga endive cauliflower sea lettuce
    kohlrabi amaranth water spinach avocado daikon napa cabbage asparagus winter
    purslane kale. Celery potato scallion desert raisin horseradish spinach
    carrot soko.
  </p>
</div>
```

```css live-sample___column-gap
body {
  font: 1.2em / 1.5 sans-serif;
}

.container {
  column-count: 3;
  column-gap: 40px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Styling_columns)

The allowed value for `column-gap` is a [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage), meaning percentages are allowed. Percentage values for `column-gap` are calculated as a percentage of the width of the multicol container.

## Column rules

The specification defines [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md), [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md) and [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md), providing a shorthand [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md). These properties work in exactly the same way as the [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) properties: any [line-style](Web-CSS-Reference-Values-line-style--96012eb5b5.md) can be used as a `column-rule-style`, just as for valid [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md).

These properties are applied to the element, which is the multicol container, and therefore, all columns will have the same rule. Rules are only drawn between columns and not on the outer edges. Rules are also only drawn between columns that have content.

In this next example, a 5px-dotted rule with a color of `rebeccapurple` has been created using the longhand values.

```html hidden live-sample___column-rule
<div class="container">
  <p>
    Veggies es bonus vobis, proinde vos postulo essum magis kohlrabi welsh onion
    daikon amaranth tatsoi tomatillo melon azuki bean garlic.
  </p>
  <p>
    Gumbo beet greens corn soko endive gumbo gourd. Parsley shallot courgette
    tatsoi pea sprouts fava bean collard greens dandelion okra wakame tomato.
    Dandelion cucumber earthnut pea peanut soko zucchini.
  </p>
  <p>
    Turnip greens yarrow ricebean rutabaga endive cauliflower sea lettuce
    kohlrabi amaranth water spinach avocado daikon napa cabbage asparagus winter
    purslane kale. Celery potato scallion desert raisin horseradish spinach
    carrot soko.
  </p>
</div>
```

```css live-sample___column-rule
body {
  font: 1.2em / 1.5 sans-serif;
}

.container {
  column-count: 3;
  column-rule-width: 5px;
  column-rule-style: dotted;
  column-rule-color: rebeccapurple;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Styling_columns)

Note that the rule itself does not take up any space: a wide rule will not push the columns apart to make space for the rule. Instead, the rule overlays the gap.

The example below uses a very wide rule of `40px` and a `10px` gap. The rule displays under the column content. To make space on both sides of the rule, the gap would need to be increased to be larger than `40px`.

```html hidden live-sample___column-rule-wide
<div class="container">
  <p>
    Veggies es bonus vobis, proinde vos postulo essum magis kohlrabi welsh onion
    daikon amaranth tatsoi tomatillo melon azuki bean garlic.
  </p>
  <p>
    Gumbo beet greens corn soko endive gumbo gourd. Parsley shallot courgette
    tatsoi pea sprouts fava bean collard greens dandelion okra wakame tomato.
    Dandelion cucumber earthnut pea peanut soko zucchini.
  </p>
  <p>
    Turnip greens yarrow ricebean rutabaga endive cauliflower sea lettuce
    kohlrabi amaranth water spinach avocado daikon napa cabbage asparagus winter
    purslane kale. Celery potato scallion desert raisin horseradish spinach
    carrot soko.
  </p>
</div>
```

```css live-sample___column-rule-wide
body {
  font: 1.2em / 1.5 sans-serif;
}

.container {
  column-count: 3;
  column-gap: 10px;
  column-rule: 40px solid rebeccapurple;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Styling_columns)

## Next steps

This article details all the current ways in which column boxes can be styled. In the next guide, we will take a look at making elements inside a container [span across all columns](Web-CSS-Guides-Multicol_layout-Spanning_balancing_columns--6b79d4808f.md).
