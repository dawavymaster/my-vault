---
title: MDN — `shape-outside` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b4b7dbab03cfd5904e11f222dbb5f099b74dc7a6a87b7f5a6477749391dcaa3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 438
---

# MDN — `shape-outside` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [Overview of shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/shape-outside/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/shape-outside/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.shape-outside`

## Reference text

The **`shape-outside`** [CSS](Web-CSS--2f6ea8623d.md) property defines a shape—which may be non-rectangular—around which adjacent inline content should wrap. By default, inline content wraps around its margin box; `shape-outside` provides a way to customize this wrapping, making it possible to wrap text around complex objects rather than rectangular boxes.

[MDN InteractiveExample — CSS Demo: shape-outside](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)

```css interactive-example-choice
shape-outside: circle(50%);
```

```css interactive-example-choice
shape-outside: ellipse(130px 140px at 20% 20%);
```

```css interactive-example-choice
shape-outside: url("/shared-assets/images/examples/round-balloon.png");
```

```css interactive-example-choice
shape-outside: polygon(50% 0, 100% 50%, 50% 100%, 0 50%);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <img
      class="transition-all"
      id="example-element"
      src="/shared-assets/images/examples/round-balloon.png"
      width="150" />
    We had agreed, my companion and I, that I should call for him at his house,
    after dinner, not later than eleven o'clock. This athletic young Frenchman
    belongs to a small set of Parisian sportsmen, who have taken up "ballooning"
    as a pastime. After having exhausted all the sensations that are to be found
    in ordinary sports, even those of "automobiling" at a breakneck speed, the
    members of the "Aéro Club" now seek in the air, where they indulge in all
    kinds of daring feats, the nerve-racking excitement that they have ceased to
    find on earth.
  </div>
</section>
```

```css interactive-example
.example-container {
  text-align: left;
  padding: 20px;
}

#example-element {
  float: left;
  width: 150px;
  margin: 20px;
}
```

## Syntax

```css
/* Keyword values */
shape-outside: none;
shape-outside: margin-box;
shape-outside: content-box;
shape-outside: border-box;
shape-outside: padding-box;

/* Function values */
shape-outside: circle();
shape-outside: ellipse();
shape-outside: inset(10px 10px 10px 10px);
shape-outside: polygon(10px 10px, 20px 20px, 30px 30px);

/* Shape box with basic shape */
shape-outside: circle() border-box;
shape-outside: margin-box ellipse();

/* <url> value */
shape-outside: url("image.png");

/* <gradient> value */
shape-outside: linear-gradient(45deg, white 150px, red 150px);

/* Global values */
shape-outside: inherit;
shape-outside: initial;
shape-outside: revert;
shape-outside: revert-layer;
shape-outside: unset;
```

The `shape-outside` property is specified using the values from the list below, which define the _float area_ for _float elements_. The float area determines the shape around which inline content (float elements) wrap.

### Values

- `none`
  - : The float area is unaffected. Inline content wraps around the element's margin box, like usual.
- `<shape-box>`
  - : The float area is computed according to the shape of a float element's edges (as defined by the [CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)). This can be `margin-box`, `border-box`, `padding-box`, or `content-box`. The shape includes any curvature created by the [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) property (behavior which is similar to [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)).
    - `margin-box`
      - : Defines the shape enclosed by the outside margin edge. The corner radii of this shape are determined by the corresponding [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) and [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) values. If the `border-radius / margin` ratio is `1` or more, then the margin box corner radius is `border-radius + margin`. If the ratio is less than `1`, then the margin box corner radius is `border-radius + (margin * (1 + (ratio - 1) ^ 3))`.
    - `border-box`
      - : Defines the shape enclosed by the outside border edge. The shape follows the normal border radius shaping rules for the outside of the border.
    - `padding-box`
      - : Defines the shape enclosed by the outside padding edge. The shape follows the normal border radius shaping rules for the inside of the border.
    - `content-box`
      - : Defines the shape enclosed by the outside content edge. Each corner radius of this box is the larger of `0` or `border-radius - border-width - padding`.

- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)
  - : The float area is computed based on the shape created by an [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md), [circle()](Web-CSS-Reference-Values-basic-shape-circle--18f67faa54.md), [ellipse()](Web-CSS-Reference-Values-basic-shape-ellipse--e27fb6878a.md), or [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md) function; other `<basic-shape>` functions are invalid. If a `<shape-box>` is also supplied, it defines the reference box for the `<basic-shape>` function. Otherwise, the reference box defaults to `margin-box`.
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - : The float area is extracted and computed based on the alpha channel of the specified [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) as defined by [shape-image-threshold](Web-CSS-Reference-Properties-shape-image-threshold--26bec7f7a2.md).

> [!NOTE]
> If the image is invalid, the effect is as if the keyword `none` had been specified. Additionally, the image must be served with [CORS](../glossary/Glossary-CORS--da176def7b.md) headers allowing its use.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)

## Examples

### Funneling text

#### HTML

```html
<div class="main">
  <div class="left"></div>
  <div class="right"></div>
  <p>
    Sometimes a web page's text content appears to be funneling your attention
    towards a spot on the page to drive you to follow a particular link.
    Sometimes you don't notice.
  </p>
</div>
```

#### CSS

```css
.main {
  width: 530px;
}

.left,
.right {
  background-color: lightgray;
  height: 12ex;
  width: 40%;
}

.left {
  clip-path: polygon(0 0, 100% 100%, 0 100%);
  float: left;
  shape-outside: polygon(0 0, 100% 100%, 0 100%);
}

.right {
  clip-path: polygon(100% 0, 100% 100%, 0 100%);
  float: right;
  shape-outside: polygon(100% 0, 100% 100%, 0 100%);
}

p {
  text-align: center;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)

## See also

- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md)
- [Overview of shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)
- [shape-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/shape-margin)
- [shape-image-threshold](Web-CSS-Reference-Properties-shape-image-threshold--26bec7f7a2.md)
