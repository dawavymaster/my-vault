---
title: MDN — Introduction to formatting contexts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Formatting_contexts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: adb72be3637becc9d48dce03bf2b88504d1b32b58f5f10c558b818115b07ef75
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1027
---

# MDN — Introduction to formatting contexts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) · [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md) · [In flow and out of flow](Web-CSS-Guides-Display-In_flow_and_out_of_flow--bab8e9663a.md) · [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) · [Basic concepts of multi-column layouts](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Formatting_contexts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/formatting_contexts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/formatting_contexts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This article introduces the concept of formatting contexts, of which there are several types, including block formatting contexts, inline formatting contexts, and flex formatting contexts. The basics of how they behave and how you can make use of these behaviors are also introduced.

Everything on a page is part of a **formatting context**, or an area which has been defined to lay out content in a particular way. A **block formatting context** (BFC) will lay child elements out according to block layout rules, a **flex formatting context** will lay its children out as [flex items](https://developer.mozilla.org/en-US/docs/Glossary/flex%20item), etc. Each formatting context has specific rules about how layout behaves when in that context.

## Block formatting contexts

The outermost element in a document that uses block layout rules establishes the first, or **initial block formatting context**. This means that every element inside the `<html>` element's block is laid out according to normal flow following the rules for block and inline layout. Elements participating in a BFC use the rules outlined by the CSS Box Model, which defines how an element's margins, borders, and padding interact with other blocks in the same context.

### Creating a new block formatting context

The [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element is not the only element capable of creating a block formatting context. Any block-level element can be made to create a BFC by the application of certain CSS properties.

A new BFC is created in the following situations:

- elements made to float using [float](Web-CSS-Reference-Properties-float--aff2662e61.md)
- [absolutely positioned](Web-CSS-Reference-Properties-position--eb23718820.md) elements
- elements with [display: inline-block](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- table cells or elements with `display: table-cell`, including anonymous table cells created when using the `display: table-*` properties
- table captions or elements with `display: table-caption`
- block elements where `overflow` has a value other than `visible`
- elements with `display: flow-root` or `display: flow-root list-item`
- elements with [contain: layout](Web-CSS-Reference-Properties-contain--d523e131ee.md), `content`, or `strict`
- query containers (elements where [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) isn't `normal`)
- [flex items](https://developer.mozilla.org/en-US/docs/Glossary/flex%20item)
- grid items
- [multicol containers](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md)
- elements with [column-span](Web-CSS-Reference-Properties-column-span--8c128a76b8.md) set to `all`

This is useful because a new BFC will behave much like the outermost document in that it becomes a mini-layout inside the main layout. A BFC contains everything inside it, [float](Web-CSS-Reference-Properties-float--aff2662e61.md) and [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md) only apply to items inside the same formatting context, and margins only collapse between elements in the same formatting context.

### BFC creation examples

Let's have a look at a couple of these in order to see the effect creating a new BFC.

In the example below, we have a floated element inside a `<div>` with a border applied. The content of that `<div>` has floated alongside the floated element. As the content of the float is taller than the content alongside it, the border of the `<div>` now runs through the float. As explained in the [guide to in-flow and out of flow elements](Web-CSS-Guides-Display-In_flow_and_out_of_flow--bab8e9663a.md), the float has been taken out of flow so the background and border of the div only contain the content and not the float.

```html live-sample___float
<div class="box">
  <div class="float">I am a floated box!</div>
  <p>I am content inside the container.</p>
</div>
```

```css live-sample___float
body {
  font: 1.2em sans-serif;
}

.box {
  background-color: rgb(224 206 247);
  border: 5px solid rebeccapurple;
}

.float {
  float: left;
  width: 200px;
  height: 100px;
  background-color: white;
  border: 1px solid black;
  padding: 10px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Formatting_contexts)

Creating a new BFC would contain the float. A typical way to do this in the past has been to set `overflow: auto` or set other values than the initial value of `overflow: visible`.

```html hidden live-sample___bfc-overflow
<div class="box">
  <div class="float">I am a floated box!</div>
  <p>I am content inside the container.</p>
</div>
```

```css live-sample___bfc-overflow
body {
  font: 1.2em sans-serif;
}
.box {
  background-color: rgb(224 206 247);
  border: 5px solid rebeccapurple;
  overflow: auto;
}

.float {
  float: left;
  width: 200px;
  height: 150px;
  background-color: white;
  border: 1px solid black;
  padding: 10px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Formatting_contexts)

Setting `overflow: auto` created a new BFC containing the float. Our `<div>` now becomes a mini-layout inside our layout. Any child element will be contained inside it.

The problem with using `overflow` to create a new BFC is that the `overflow` property is meant for telling the browser how you wish to deal with overflowing content. There are some occasions in which you will find you get unwanted scrollbars or clipped shadows when you use this property purely to create a BFC. In addition, it is potentially not very readable for a future developer, as it may not be obvious why you used `overflow` for this purpose. If you do this, it would be a good idea to comment the code to explain.

### Explicitly creating a BFC using display: flow-root

Using `display: flow-root` (or `display: flow-root list-item`) on the containing block will create a new BFC without any other potentially problematic side-effects.

```html hidden live-sample___bfc-flow-root
<div class="box">
  <div class="float">I am a floated box!</div>
  <p>I am content inside the container.</p>
</div>
```

```css live-sample___bfc-flow-root
body {
  font: 1.2em sans-serif;
}
.box {
  background-color: rgb(224 206 247);
  border: 5px solid rebeccapurple;
  display: flow-root;
}
```

```css hidden live-sample___bfc-flow-root
.float {
  float: left;
  width: 200px;
  height: 100px;
  background-color: white;
  border: 1px solid black;
  padding: 10px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Formatting_contexts)

With `display: flow-root` on the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), everything inside that container participates in the block formatting context of that container, and floats will not poke out of the bottom of the element.

The name of the `flow-root` keyword refers to the fact that you're creating something that serves, in essence, like a new root element (like [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) does), given how the new context is created and its flow layout functions.

## Inline formatting contexts

Inline formatting contexts exist inside other formatting contexts and can be thought of as the context of a paragraph. The paragraph creates an inline formatting context inside which such things as [strong](../web-html/Web-HTML-Reference-Elements-strong--5d2550fe8b.md), [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), or [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements are used on text.

The box model does not fully apply to items participating in an inline formatting context. In a horizontal writing mode line, horizontal padding, borders and margin will be applied to the element and push the text away left and right. However, margins above and below the element will not be applied. Vertical padding and borders will be applied but may overlap content above and below as, in the inline formatting context, the line boxes will not be pushed apart by padding and borders.

```html live-sample___inline
<p>
  Before that night—<strong>a memorable night</strong>, as it was to
  prove—hundreds of millions of people had watched the rising smoke-wreaths of
  their fires without drawing any special inspiration from the fact.
</p>
```

```css live-sample___inline
body {
  font: 1.2em sans-serif;
}
p {
  margin-top: 2em;
}
strong {
  margin: 20px;
  padding: 20px;
  border: 5px solid rebeccapurple;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Formatting_contexts)

## Other formatting contexts

This guide covers flow layout and is therefore not referring to other possible formatting contexts. As such, it is useful to understand that creating any kind of formatting context will change the way elements inside that formatting context behave. This behavior is always described in the specification and also here on MDN.

## Summary

In this guide, we have looked in more detail at the block and Inline formatting contexts and the important subject of creating a block formatting context (BFC). In the next guide, we will find out [how normal flow interacts with different writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md).

## See also

- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)
- [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
- [CSS Box Model](Web-CSS-Guides-Box_model--e33c7bade5.md)
