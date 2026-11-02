---
title: MDN — Layout and the containing block
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4867da2998c1e1822e05a30eb24785e9339f4ef7dbcd5cd0e56f5c1920cf323
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 952
---

# MDN — Layout and the containing block

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Block-level content](../glossary/Glossary-Block-level_content--87c8df3077.md) · [Layout mode](../glossary/Glossary-Layout_mode--5b131dc781.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Sizing items in CSS](../learn_web_development/Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/containing_block/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/containing_block/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The size and position of an element are often impacted by its **containing block**. Most often, the containing block is the [content area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) of an element's nearest [block-level](../glossary/Glossary-Block-level_content--87c8df3077.md) ancestor, but this is not always the case. In this article, we examine the factors that determine an element's containing block.

When a user agent (such as your browser) lays out a document, it generates a box for every element. Each box is divided into four areas:

1. Content area
2. Padding area
3. Border area
4. Margin area

[Source image: Diagram of the box model](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block/box-model.png)

Many developers believe that the containing block of an element is always the content area of its parent, but that isn't necessarily true. Let's investigate the factors that determine what an element's containing block is.

## Effects of the containing block

Before learning what determines the containing block of an element, it's useful to know why it matters in the first place.

The size and position of an element are often impacted by its containing block. Percentage values that are applied to the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md), and offset properties of an absolutely positioned element (i.e., which has its [position](Web-CSS-Reference-Properties-position--eb23718820.md) set to `absolute` or `fixed`) are computed from the element's containing block.

## Identifying the containing block

The process for identifying the containing block depends entirely on the value of the element's [position](Web-CSS-Reference-Properties-position--eb23718820.md) property:

1. If the `position` property is **`static`**, **`relative`**, or **`sticky`**, the containing block is formed by the edge of the _content box_ of the nearest ancestor element that is either **a block container** (such as an inline-block, block, or list-item element) or **establishes a formatting context** (such as a table container, flex container, grid container, or the block container itself).
2. If the `position` property is **`absolute`**, the containing block is formed by the edge of the _padding box_ of the nearest ancestor element that has a `position` value other than `static` (`fixed`, `absolute`, `relative`, or `sticky`).
3. If the `position` property is **`fixed`**, the containing block is established by the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) (in the case of continuous media) or the page area (in the case of paged media).
4. If the `position` property is **`absolute`** or **`fixed`**, the containing block may also be formed by the edge of the _padding box_ of the nearest ancestor element that has any of the following:
   - A [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md), [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md), [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md), [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective), [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate), [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale), or [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate) value other than `none`.
   - A [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md) value of `layout`, `paint`, `strict` or `content` (e.g., `contain: paint;`).
   - A [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) value containing a property for which a non-initial value would form a containing block (e.g., `filter` or `transform`).
   - A [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) value of `auto`.

> [!NOTE]
> The containing block in which the root element ([html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)) resides is a rectangle called the **initial containing block**. It has the dimensions of the viewport (for continuous media) or the page area (for paged media).

> [!NOTE]
> There are browser inconsistencies with `perspective` and `filter` contributing to containing block formation.

## Calculating percentage values from the containing block

As noted above, when certain properties are given a percentage value, the computed value depends on the element's containing block. The properties that work this way are **box model properties** and **offset properties**:

1. The [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), and [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) properties compute percentage values from the `height` of the containing block.
2. The [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [left](Web-CSS-Reference-Properties-left--07d3f9e195.md), [right](Web-CSS-Reference-Properties-right--3a0610df33.md), [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), and [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) properties compute percentage values from the `width` of the containing block.

> [!NOTE]
> A **block container** (such as an inline-block, block, or list-item element) either contains only inline-level boxes participating in an inline formatting context, or only block-level boxes participating in a block formatting context. An element is a block container only if it contains block-level or inline-level boxes.

## Some examples

The HTML code for all our examples is:

```html
<body>
  <section>
    <p>This is a paragraph!</p>
  </section>
</body>
```

Only the CSS is altered in each instance below.

### Example 1

In this example, the paragraph is statically positioned, so its containing block is [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) because it's the nearest ancestor that is a block container (because of `display: block`).

```html hidden
<body>
  <section>
    <p>This is a paragraph!</p>
  </section>
</body>
```

```css
body {
  background: beige;
}

section {
  display: block;
  width: 400px;
  height: 160px;
  background: lightgray;
}

p {
  width: 50%; /* == 400px * .5 = 200px */
  height: 25%; /* == 160px * .25 = 40px */
  margin: 5%; /* == 400px * .05 = 20px */
  padding: 5%; /* == 400px * .05 = 20px */
  background: cyan;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block)

### Example 2

In this example, the paragraph's containing block is the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element, because `<section>` is not a block container (because of `display: inline`) and doesn't establish a formatting context.

```html hidden
<body>
  <section>
    <p>This is a paragraph!</p>
  </section>
</body>
```

```css
body {
  background: beige;
}

section {
  display: inline;
  background: lightgray;
}

p {
  width: 50%; /* == half the body's width */
  height: 200px; /* Note: a percentage would be 0 */
  background: cyan;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block)

### Example 3

In this example, the paragraph's containing block is `<section>` because the latter's `position` is `absolute`. The paragraph's percentage values are affected by the `padding` of its containing block, though if the containing block's [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) value were `border-box` this would not be the case.

```html hidden
<body>
  <section>
    <p>This is a paragraph!</p>
  </section>
</body>
```

```css
body {
  background: beige;
}

section {
  position: absolute;
  left: 30px;
  top: 30px;
  width: 400px;
  height: 160px;
  padding: 30px 20px;
  background: lightgray;
}

p {
  position: absolute;
  width: 50%; /* == (400px + 20px + 20px) * .5 = 220px */
  height: 25%; /* == (160px + 30px + 30px) * .25 = 55px */
  margin: 5%; /* == (400px + 20px + 20px) * .05 = 22px */
  padding: 5%; /* == (400px + 20px + 20px) * .05 = 22px */
  background: cyan;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block)

### Example 4

In this example, the paragraph's `position` is `fixed`, so its containing block is the initial containing block (on screens, the viewport). Thus, the paragraph's dimensions change based on the size of the browser window.

```html hidden
<body>
  <section>
    <p>This is a paragraph!</p>
  </section>
</body>
```

```css
body {
  background: beige;
}

section {
  width: 400px;
  height: 480px;
  margin: 30px;
  padding: 15px;
  background: lightgray;
}

p {
  position: fixed;
  width: 50%; /* == (50vw - (width of vertical scrollbar)) */
  height: 50%; /* == (50vh - (height of horizontal scrollbar)) */
  margin: 5%; /* == (5vw - (width of vertical scrollbar)) */
  padding: 5%; /* == (5vw - (width of vertical scrollbar)) */
  background: cyan;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block)

### Example 5

In this example, the paragraph's `position` is `absolute`, so its containing block is `<section>`, which is the nearest ancestor with a [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property that isn't `none`.

```html hidden
<body>
  <section>
    <p>This is a paragraph!</p>
  </section>
</body>
```

```css
body {
  background: beige;
}

section {
  transform: rotate(0deg);
  width: 400px;
  height: 160px;
  background: lightgray;
}

p {
  position: absolute;
  left: 80px;
  top: 30px;
  width: 50%; /* == 200px */
  height: 25%; /* == 40px */
  margin: 5%; /* == 20px */
  padding: 5%; /* == 20px */
  background: cyan;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block)

## See also

- [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) property
- [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md) property
- [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) property
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) property
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) and [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) size values
- [Learn: sizing items in CSS](../learn_web_development/Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md)
- [Box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
- [Layout modes](../glossary/Glossary-Layout_mode--5b131dc781.md)
- [Visual formatting models](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [Margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
- [Initial](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [computed](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [used](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), and [actual](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) values
- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
- [Intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic%20size)
