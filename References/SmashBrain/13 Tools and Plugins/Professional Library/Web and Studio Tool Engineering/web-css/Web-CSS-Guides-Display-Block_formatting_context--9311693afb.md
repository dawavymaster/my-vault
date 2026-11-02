---
title: MDN — Block formatting context
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3fe26379ca2b40faf254435b081cfeef8b6ee038340fbf6a9d1a76a157f783db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1033
---

# MDN — Block formatting context

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Layout mode](../glossary/Glossary-Layout_mode--5b131dc781.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/block_formatting_context/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/block_formatting_context/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/css-display/#block-formatting-context`

## Reference text

A **block formatting context** (BFC) is a part of a visual CSS rendering of a web page. It's the region in which the layout of block boxes occurs and in which floats interact with other elements.

A block formatting context is created by at least one of the following:

- The root element of the document (`<html>`).
- Floats (elements where [float](Web-CSS-Reference-Properties-float--aff2662e61.md) isn't `none`).
- Absolutely positioned elements (elements where [position](Web-CSS-Reference-Properties-position--eb23718820.md) is `absolute` or `fixed`).
- Inline-blocks (elements with [display: inline-block](https://developer.mozilla.org/en-US/docs/Web/CSS/display)). This is the default display type for [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) and button [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements.
- Table cells (elements with [display: table-cell](https://developer.mozilla.org/en-US/docs/Web/CSS/display), which is the default for HTML table cells).
- Table captions (elements with [display: table-caption](https://developer.mozilla.org/en-US/docs/Web/CSS/display), which is the default for HTML table captions).
- Anonymous table cells implicitly created by the elements with [display: table](https://developer.mozilla.org/en-US/docs/Web/CSS/display), `table-row`, `table-row-group`, `table-header-group`, `table-footer-group` (which is the default for HTML tables, table rows, table bodies, table headers, and table footers, respectively), or `inline-table`.
- Elements with [display: flow-root](https://developer.mozilla.org/en-US/docs/Web/CSS/display).
- Flex items (direct children of the element with [display: flex](https://developer.mozilla.org/en-US/docs/Web/CSS/display) or `inline-flex`) if they are neither [flex](https://developer.mozilla.org/en-US/docs/Glossary/Flex_Container) nor [grid](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Container) nor [table](Web-CSS-Guides-Table--48ceb75079.md) containers themselves.
- Grid items (direct children of the element with [display: grid](https://developer.mozilla.org/en-US/docs/Web/CSS/display) or `inline-grid`) if they are neither [flex](https://developer.mozilla.org/en-US/docs/Glossary/Flex_Container) nor [grid](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Container) nor [table](Web-CSS-Guides-Table--48ceb75079.md) containers themselves.
- Block elements where [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) has a value other than `visible` and `clip`.
- Elements with [contain: layout](Web-CSS-Reference-Properties-contain--d523e131ee.md), `content`, or `paint`.
- Query containers (elements where [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) isn't `normal`).
- Multicol containers (elements where [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) or [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md) isn't `auto`, including elements with `column-count: 1`).
- [column-span: all](Web-CSS-Reference-Properties-column-span--8c128a76b8.md), even when the `column-span: all` element isn't contained by a multicol container.

Formatting contexts affect layout because an element that establishes a new block formatting context will:

- contain internal floats.
- exclude external floats.
- suppress [margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md).

Flex and grid containers, defined by setting an element's [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex`, `grid`, `inline-flex`, or `inline-grid`, establishes a new flex or grid formatting context. These are similar to block formatting context except there are no floating children available inside a flex or grid container, but these formatting contexts do exclude external floats and suppress margin collapsing.

## Examples

Let's have a look at a couple of these in order to see the effect creating a new BFC.

### Contain internal floats

In the following example, we have float content that is the same height as the content alongside it. We have a floated element inside a `<div>` with a `border` applied. The content of that `<div>` has floated alongside the floated element. As the content of the float is taller than the content alongside it, the border of the `<div>` now runs through the float. As explained in the [guide to in flow and out of flow elements](Web-CSS-Guides-Display-In_flow_and_out_of_flow--bab8e9663a.md), the float has been taken out of flow so the `background` and `border` of the `<div>` only contain the content and not the float.

**using `overflow: auto`**

Setting `overflow: auto` or set other values than the initial value of `overflow: visible` created a new BFC containing the float. Our `<div>` now becomes a mini-layout inside our layout. Any child element will be contained inside it.

The problem with using `overflow` to create a new BFC is that the `overflow` property is meant for telling the browser how you want to deal with overflowing content. There are some occasions in which you will find you get unwanted scrollbars or clipped shadows when you use this property purely to create a BFC. In addition, it is potentially not readable for a future developer, as it might not be obvious why you used `overflow` for this purpose. If you use `overflow`, it is a good idea to comment the code to explain.

**using `display: flow-root`**

The `display: flow-root` value lets us create a new BFC without any other potentially problematic side-effects. Using `display: flow-root` on the containing block creates a new BFC.

With `display: flow-root;` on the `<div>`, everything inside that container participates in the block formatting context of that container, and floats will not poke out of the bottom of the element.

The value name of `flow-root` makes sense when you understand you are creating something that acts like the `root` element (`<html>` element in browser) in terms of how it creates a new context for the flow layout inside it.

#### HTML

```html
<section>
  <div class="box1">
    <div class="float">I am a floated box!</div>
    <p>I am content inside the container.</p>
  </div>
</section>
<section>
  <div class="box2">
    <div class="float">I am a floated box!</div>
    <p>I am content inside the <code>overflow:auto</code> container.</p>
  </div>
</section>
<section>
  <div class="box3">
    <div class="float">I am a floated box!</div>
    <p>I am content inside the <code>display:flow-root</code> container.</p>
  </div>
</section>
```

#### CSS

```css
section {
  height: 150px;
}
.box1 {
  background-color: rgb(224 206 247);
  border: 5px solid rebeccapurple;
}
.box2,
.box3 {
  background-color: aliceblue;
  border: 5px solid steelblue;
}
.box2 {
  overflow: auto;
}
.box3 {
  display: flow-root;
}
.float {
  float: left;
  width: 200px;
  height: 100px;
  background-color: rgb(255 255 255 / 50%);
  border: 1px solid black;
  padding: 10px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context)

### Exclude external floats

In the following example, we are using `display: flow-root` and floats, creating two side-by-side boxes demonstrating that an element in the normal flow establishes a new BFC and does not overlap the margin box of any floats in the same block formatting context as the element itself.

#### HTML

```html
<section>
  <div class="float">Try to resize this outer float</div>
  <div class="box"><p>Normal</p></div>
</section>
<section>
  <div class="float">Try to resize this outer float</div>
  <div class="box2">
    <p><code>display:flow-root</code></p>
  </div>
</section>
```

#### CSS

```css
section {
  height: 150px;
}
.box {
  background-color: rgb(224 206 247);
  border: 5px solid rebeccapurple;
}
.box2 {
  background-color: aliceblue;
  border: 5px solid steelblue;
  display: flow-root;
}
.float {
  float: left;
  overflow: hidden; /* required by resize:both */
  resize: both;
  margin-right: 25px;
  width: 200px;
  height: 100px;
  background-color: rgb(255 255 255 / 75%);
  border: 1px solid black;
  padding: 10px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context)

### Prevent margin collapsing

You can create a new BFC to avoid [margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) between two neighbor elements.

#### Margin collapsing example

In this example we have two adjacent [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, which each have a vertical margin of `10px`. Because of margin collapsing, the vertical gap between them is `10px`, not the `20px` we might expect.

```html
<div class="blue"></div>
<div class="red"></div>
```

```css
.blue,
.red {
  height: 50px;
  margin: 10px 0;
}

.blue {
  background: blue;
}

.red {
  background: red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context)

#### Preventing margin collapsing

In this example, we wrap the second `<div>` in an outer `<div>`, and create a new BFC by using `overflow: hidden` on the outer `<div>`. This new BFC prevents the margins of the nested `<div>` from collapsing with those of the outer `<div>`.

```html
<div class="blue"></div>
<div class="outer">
  <div class="red"></div>
</div>
```

```css
.blue,
.red {
  height: 50px;
  margin: 10px 0;
}

.blue {
  background: blue;
}

.red {
  background: red;
}

.outer {
  overflow: hidden;
  background: transparent;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context)

## See also

- [CSS syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
- [Box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
- [Layout modes](../glossary/Glossary-Layout_mode--5b131dc781.md)
- [Visual formatting models](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
- [Margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
- [Initial](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [computed](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [used values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), and [actual](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) values
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
