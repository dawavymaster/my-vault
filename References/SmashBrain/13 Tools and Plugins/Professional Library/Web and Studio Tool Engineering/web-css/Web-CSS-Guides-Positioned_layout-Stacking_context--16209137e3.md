---
title: MDN — Stacking context
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 526026cc1f6d31a6ae354dc2977987deceea004a94b32e48de63148c62401bc9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1262
---

# MDN — Stacking context

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Top layer](../glossary/Glossary-Top_layer--ad70cac781.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) · [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/stacking_context/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/stacking_context/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Stacking context** is a three-dimensional conceptualization of HTML elements along an imaginary z-axis relative to the user, who is assumed to be facing the viewport or the webpage. The stacking context determines how elements are layered on top of one another along the z-axis (think of it as the "depth" dimension on your screen). Stacking context determines the visual order of how overlapping content is rendered.

Elements within a stacking context are stacked independently from elements outside of that stacking context, ensuring elements in one stacking context don't interfere with the stacking order of elements in another. Each stacking context is completely independent of its siblings: only descendant elements are considered when stacking is processed.

Each stacking context is self-contained. After an element's contents are stacked, the entire element is considered as a single unit in the stacking order of its parent stacking context.

Within a stacking context, child elements are stacked according to the `z-index` values of all the siblings. The stacking contexts of these nested elements only have meaning in this parent. Stacking contexts are treated atomically as a single unit in the parent stacking context. Stacking contexts can be contained in other stacking contexts, and together create a hierarchy of stacking contexts.

The hierarchy of stacking contexts is a subset of the hierarchy of HTML elements because only certain elements create stacking contexts. Elements that don't create their own stacking contexts are _assimilated_ by the parent stacking context.

## Features creating stacking contexts

A stacking context is formed, anywhere in the document, by any element in the following scenarios:

- Root element of the document (`<html>`).
- Element with a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value `absolute` or `relative` and [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) value other than `auto`.
- Element with a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value `fixed` or `sticky`.
- Element with a [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) value `size` or `inline-size` set (See [container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)).
- Element that is a [flex item](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) with a [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) value other than `auto`.
- Element that is a [grid item](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) with [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) value other than `auto`.
- Element with an [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) value less than `1`.
- Element with a [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) value other than `normal`.
- Element with any of the following properties with a value other than `none`:
  - [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
  - [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
  - [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
  - [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate)
  - [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md)
  - [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md)
  - [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective)
  - [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
  - [mask](Web-CSS-Reference-Properties-mask--77707bece2.md) / [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md) / [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)

- Element with the [isolation](https://developer.mozilla.org/en-US/docs/Web/CSS/isolation) value `isolate`.
- Element with a [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) value specifying any property that would create a stacking context on non-initial value.
- Element with a [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md) value of `layout` or `paint`, or a composite value that includes either of these values (i.e., `contain: strict`, `contain: content`).
- Element placed into the [top layer](../glossary/Glossary-Top_layer--ad70cac781.md) and its corresponding [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md). Examples include [fullscreen](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) and [popover](../web-api/Web-API-Popover_API--416c138a35.md) elements.
- Element that has had stacking context-creating properties (such as `opacity`) animated using [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md), with [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) set to [`forwards`](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md).

## Nested stacking contexts

Stacking contexts can be contained in other stacking contexts, and they can together create a hierarchy of stacking contexts.

The root element of a document is a stacking context which, in most cases, contains nested stacking contexts, many of which will contain additional stacking contexts. Within each stacking context, child elements are stacked according to the same rules explained in [Using `z-index`](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md). Importantly, the `z-index` values of its child stacking contexts only have meaning within its parent's stacking context. Stacking contexts are treated atomically as a single unit in the parent stacking context.

To figure out the _rendering order_ of stacked elements along the z-axis, think of each index value as a "version number" of sorts, where child elements represent minor version numbers underneath their parent's major version number.

To demonstrate how the stacking order of each element participates in the stacking order of their ancestor stacking contexts, let's look at an example page with six container elements. There are three sibling [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) elements. The last `<article>` contains three sibling [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) elements, with the [&lt;h1&gt;](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) and [code](../web-html/Web-HTML-Reference-Elements-code--e62b37f4b3.md) of that third article appearing between the first and second sibling `<section>` elements.

```html
<article id="container1">
  <h1>Article element #1</h1>
  <code>
    position: relative;<br />
    z-index: 5;
  </code>
</article>

<article id="container2">
  <h1>Article Element #2</h1>
  <code>
    position: relative;<br />
    z-index: 2;
  </code>
</article>

<article id="container3">
  <section id="container4">
    <h1>Section Element #4</h1>
    <code>
      position: relative;<br />
      z-index: 6;
    </code>
  </section>

  <h1>Article Element #3</h1>
  <code>
    position: absolute;<br />
    z-index: 4;
  </code>

  <section id="container5">
    <h1>Section Element #5</h1>
    <code>
      position: relative;<br />
      z-index: 1;
    </code>
  </section>

  <section id="container6">
    <h1>Section Element #6</h1>
    <code>
      position: absolute;<br />
      z-index: 3;
    </code>
  </section>
</article>
```

Every container element has an [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) of less than `1` (which creates a stacking context), and a [position](Web-CSS-Reference-Properties-position--eb23718820.md) of either `relative` or `absolute` (which creates a stacking context when the element also has a `z-index` value other than `auto`).

```css hidden
* {
  margin: 0;
}
html {
  padding: 20px;
  font:
    12px/20px "Arial",
    sans-serif;
}
h1 {
  font-size: 1.25em;
}
#container1,
#container2 {
  border: 1px dashed #669966;
  padding: 10px;
  background-color: #ccffcc;
}
#container1 {
  margin-bottom: 190px;
}
#container3 {
  border: 1px dashed #990000;
  background-color: #ffdddd;
  padding: 40px 20px 20px;
  width: 330px;
}
#container4 {
  border: 1px dashed #999966;
  background-color: #ffffcc;
  padding: 25px 10px 5px;
  margin-bottom: 15px;
}
#container5 {
  border: 1px dashed #999966;
  background-color: #ffffcc;
  margin-top: 15px;
  padding: 5px 10px;
}
#container6 {
  background-color: #ddddff;
  border: 1px dashed #000099;
  padding-left: 20px;
  padding-top: 125px;
  width: 150px;
  height: 125px;
}
```

```css
section,
article {
  opacity: 0.85;
  position: relative;
}
#container1 {
  z-index: 5;
}
#container2 {
  z-index: 2;
}
#container3 {
  z-index: 4;
  position: absolute;
  top: 40px;
  left: 180px;
}
#container4 {
  z-index: 6;
}
#container5 {
  z-index: 1;
}
#container6 {
  z-index: 3;
  position: absolute;
  top: 20px;
  left: 180px;
}
```

The CSS properties for colors, fonts, alignment, and [box-model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) have been hidden for brevity.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context)

The hierarchy of stacking contexts in the above example is as follows:

```plain no-lint
Root
│
├── ARTICLE #1
├── ARTICLE #2
└── ARTICLE #3
  │
  ├── SECTION #4
  ├── SECTION #5
  └── SECTION #6
```

The three `<section>` elements are children of ARTICLE #3. Therefore, the stacking of the section elements is completely resolved within ARTICLE #3. Once stacking and rendering within ARTICLE #3 is completed, the whole ARTICLE #3 element is passed for stacking in the root element with respect to its sibling `<article>` elements.

By comparing the `z-index` as "version numbers", we can see how an element with a `z-index` of `1` (SECTION #5) is stacked above an element with a `z-index` of `2` (ARTICLE #2), and how an element with a `z-index` of `6` (SECTION #4) is stacked below an element with a `z-index` of `5` (ARTICLE #1).
SECTION #4 is rendered under ARTICLE #1 because ARTICLE #1's z-index (`5`) is valid within the stacking context of the root element, while SECTION #4's z-index (`6`) is valid within the stacking context of ARTICLE #3 (`z-index: 4`). So SECTION #4 is under ARTICLE #1 because SECTION #4 belongs to ARTICLE #3, which has a lower z-index value (`4-6` is less than `5-0`).

For the same reason, ARTICLE #2 (`z-index: 2`) is rendered under SECTION #5 (`z-index`: 1) because SECTION #5 belongs to ARTICLE #3 (`z-index: 4`), which has a higher z-index value (`2-0` is less than `4-1`).

ARTICLE #3's z-index is `4`, but this value is independent of the `z-index` of three sections nested inside it because they belong to a different stacking context.

In our example (sorted according to the final rendering order):

- Root
  - ARTICLE #2: (`z-index`: 2), which results in a rendering order of `2-0`
  - ARTICLE #3: (`z-index`: 4), which results in a rendering order of `4-0`
    - SECTION #5: (`z-index`: 1), stacked under an element (`z-index`: 4), which results in a rendering order of `4-1`
    - SECTION #6: (`z-index`: 3), stacked under an element (`z-index`: 4), which results in a rendering order of `4-3`
    - SECTION #4: (`z-index`: 6), stacked under an element (`z-index`: 4), which results in a rendering order of `4-6`

  - ARTICLE #1: (`z-index`: 5), which results in a rendering order of `5-0`

## Additional examples

Additional examples include a [2-level hierarchy with `z-index` on the last level](Web-CSS-Guides-Positioned_layout-Stacking_context-Example_1--721d4a9703.md), a [2-level HTML hierarchy, `z-index` on all levels](Web-CSS-Guides-Positioned_layout-Stacking_context-Example_2--7edea2e9c1.md), and a [3-level HTML hierarchy, `z-index` on the second level](Web-CSS-Guides-Positioned_layout-Stacking_context-Example_3--3b3794cd12.md).

## See also

- [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md)
- [Stacking without the `z-index` property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md)
- [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md)
- [Using z-index](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md)
- [Top layer](https://developer.mozilla.org/en-US/docs/Glossary/Top%20layer)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
