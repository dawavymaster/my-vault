---
title: MDN — Getting started with MathML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3168da80d38b2b1ff68ca83fdadfb14fc5637920111bb7fe43ee3b5ead0e7ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 576
---

# MDN — Getting started with MathML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`math-depth` CSS property](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md) · [Authoring MathML](Web-MathML-Guides-Authoring--a67a5fbc94.md) · [<math>](Web-MathML-Reference-Element-math--38be113c29.md) · [<mfrac>](Web-MathML-Reference-Element-mfrac--baa249641d.md) · [<mrow>](Web-MathML-Reference-Element-mrow--4190c8b6e9.md) · [MathML text containers](Web-MathML-Tutorials-For_beginners-Text_containers--3beef75445.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/tutorials/for_beginners/getting_started/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/tutorials/for_beginners/getting_started/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN NextMenu — Web/MathML/Tutorials/For_beginners/Text_containers](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started)

In this article, we will take a simple HTML document and see how to add MathML formulas into it, introducing a few elements along the way.

## Inserting formulas in HTML via the \<math> element

MathML uses the same syntax as HTML to represent a tree of elements and attributes. In particular, each mathematical formula is represented by an element `<math>` which can be placed inside an HTML page. In the following document, it is inside a paragraph of text:

```html live-sample___inserting_formulas_in_HTML
<p>
  The fraction
  <math>
    <mfrac>
      <mn>1</mn>
      <mn>3</mn>
    </mfrac>
  </math>
  is not a decimal number.
</p>
```

The `<mfrac>` element specifies a fraction with a numerator (its first child) and a denominator (its second child). This is how it renders in your browser:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started)

> [!WARNING]
> If you just see "1 3" instead of a fraction, then your browser may not support MathML. Check out the [browser compatibility table](Web-MathML-Reference-Element-math--38be113c29.md) for further details.

### The display attribute

Note that in the previous example, the formula is on the same line as the text of the paragraph. However, it is quite common to instead render large mathematical formulas centered on their own line as shown below. To achieve that, you need to attach a `display="block"` attribute on the `<math>` element.

```html hidden live-sample___the_display_attribute
<p>
  The fraction
  <math display="block">
    <mfrac>
      <mn>1</mn>
      <mn>3</mn>
    </mfrac>
  </math>
  is not a decimal number.
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started)

You may also notice some subtle change in the appearance: the text and vertical spacing of the fraction becomes a bit bigger. Without the `display="block"` attribute, the height is minimized to avoid disturbing the flow of the surrounding text. With the `display="block"` attribute, priority is instead put on legibility of the mathematical formula.

> [!NOTE]
> This corresponds to the LaTeX's concept of _inline_ formulas (delimited by dollar signs `$...$`) and _display_ formulas (delimited by `\[...\]`).

> [!NOTE]
> The appearance change mentioned above is actually controlled by the [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) property which is initially `normal` for `<math display="block">` and `compact` otherwise. In some MathML subtrees, this property can then automatically become `compact` but we will ignore this subtlety for this introductory tutorial. Again, this is similar to LaTeX.

## Grouping with the \<mrow> element

The `<math>` element can actually contain an arbitrary number of children and will essentially render them in a row. For instance, the simple formula "1 + 2 + 3" would be encoded like this in MathML:

```html
<math>
  <mn>1</mn>
  <mo>+</mo>
  <mn>2</mn>
  <mo>+</mo>
  <mn>3</mn>
</math>
```

The `<mrow>` element is a generic container that performs similar layout but can be placed anywhere in the MathML subtree. It is helpful to group several elements together. For instance, the numerator of the following fraction (its first child) is "one plus two".

```html
<math>
  <mfrac>
    <mrow>
      <mn>1</mn>
      <mo>+</mo>
      <mn>2</mn>
    </mrow>
    <mn>3</mn>
  </mfrac>
</math>
```

### Your turn: Writing nested expressions

As an exercise, figure out how to write the following expressions using only the MathML elements we've seen so far. If you are stuck or want to verify the solution, check the source code of the example.

```html hidden live-sample___nested-expressions
<ol>
  <li>
    "one half" plus "two third":
    <!-- It's correct but unnecessary to group the children of the math element with an mrow element. -->
    <math>
      <mfrac>
        <mn>1</mn>
        <mn>2</mn>
      </mfrac>
      <mo>+</mo>
      <mfrac>
        <mn>2</mn>
        <mn>3</mn>
      </mfrac>
    </math>
  </li>
  <li>
    "one plus two plus three" over "four plus five":
    <math>
      <mfrac>
        <mrow>
          <mn>1</mn>
          <mo>+</mo>
          <mn>2</mn>
          <mo>+</mo>
          <mn>3</mn>
        </mrow>
        <mrow>
          <mn>4</mn>
          <mo>+</mo>
          <mn>5</mn>
        </mrow>
      </mfrac>
    </math>
  </li>
  <li>
    "one quarter" over "two plus three":
    <math>
      <mfrac>
        <mfrac>
          <mn>1</mn>
          <mn>4</mn>
        </mfrac>
        <mrow>
          <mn>2</mn>
          <mo>+</mo>
          <mn>3</mn>
        </mrow>
      </mfrac>
    </math>
  </li>
</ol>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started)

## Summary

In this article, we have taken a look at how to use the `<math>` element to insert a mathematical formula inside an HTML document. We have learned about rendering differences between `<math>` elements that use `display="block"` or not. In addition, we stumbled upon a couple of other MathML elements: `<mfrac>` for fractions, `<mrow>` for grouping and finally a few text elements. We will analyze these [text containers](Web-MathML-Tutorials-For_beginners-Text_containers--3beef75445.md) further in the next article.

## See also

- [Using MathML](Web-MathML-Guides-Authoring--a67a5fbc94.md)
- [The `<math>` element](Web-MathML-Reference-Element-math--38be113c29.md)
- [The `<mfrac>` element](Web-MathML-Reference-Element-mfrac--baa249641d.md)
- [The `<mrow>` element](Web-MathML-Reference-Element-mrow--4190c8b6e9.md)
- [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) property
- [math-depth](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md) property

[MDN NextMenu — Web/MathML/Tutorials/For_beginners/Text_containers](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials/For_beginners/Getting_started)
