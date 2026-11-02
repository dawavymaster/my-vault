---
title: MDN — `path-length` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63f9de0573f8d72de9c1cfb716e6ff66d09a0e1452a283ae55465c9ace387501
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 493
upstream_status:
- experimental
---

# MDN — `path-length` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [Custom properties (--*): CSS variables](Web-CSS-Reference-Properties--bc5a3da729.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/path-length/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/path-length/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.path-length`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

The **`path-length`** [CSS](Web-CSS--2f6ea8623d.md) property specifies a total path length, in user units. All path computations are then scaled using the ratio `path-length` / _(computed value of path length)_ — this includes text paths, animation paths, and various stroke operations.

The `path-length` property only applies to [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [line](../web-svg/Web-SVG-Reference-Element-line--47945d4044.md), [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), and [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md).

> [!NOTE]
> If present, the `path-length` CSS property overrides an SVG element's [pathLength](../web-svg/Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) attribute.
> This property doesn't apply to SVG, HTML, or pseudo-elements other than those listed above.

## Syntax

```css
/* Keyword value */
path-length: none;

/* <length> values */
path-length: 0;
path-length: 70px;
path-length: 500px;

/* Global values */
path-length: inherit;
path-length: initial;
path-length: revert;
path-length: revert-layer;
path-length: unset;
```

### Values

- `none`
  - : No author path length is specified and the user agent's own computed path length is used for all path-related calculations.

- `<length>`
  - : A non-negative [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) representing an author-defined total path length.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

## Examples

### Basic usage

This example defines a path and shows how to apply a path length to it using the `path-length` CSS property.

#### SVG

Our SVG defines a single curved [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element with a colored [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md). It includes a [stroke-dasharray](../web-svg/Web-SVG-Reference-Attribute-stroke-dasharray--a127c2df55.md) attribute that defines a regular dashed pattern for the stroke.

```html live-sample___basic-path-length live-sample___path-length-animation
<svg viewBox="0 0 600 200">
  <path
    d="M 30 100 C 150 20, 250 180, 380 100 S 520 20, 570 100"
    fill="none"
    stroke="#D85A30"
    stroke-width="4"
    stroke-dasharray="24 24"></path>
</svg>
```

#### CSS

We set a `path-length` value on the `<path>`:

```css live-sample___basic-path-length
path {
  path-length: 500px;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

Setting a large `path-length` value results in the dashes becoming smaller and more frequent.

### Animating `path-length`

One major advantage of making `path-length` available as a CSS property is that you can apply standard CSS functionality such as [animations](Web-CSS-Guides-Animations--e40e6db0ad.md) and [transitions](Web-CSS-Guides-Transitions--20447be368.md) to it. This example builds on the previous one, showing how to animate a `path-length` with a CSS animation.

#### HTML and SVG

This example includes the same SVG `<path>` as the previous one. In addition, it includes an [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) element that can be used to change the value of `path-length` applied to the `<path>` at runtime. We also include an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element to display the current slider value.

```html live-sample___path-length-animation
<div>
  <label for="path-slider">Adjust path-length</label>
  <input type="range" id="path-slider" min="0" max="800" value="200" />
  <output>200</output>
</div>
```

#### CSS

On the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) element, we define a [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md) called `--path-length` and give it an initial value of `200px`. We then set the `<path>` element's `path-length` value to the `--path-length` property, and set an [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) on it that runs an infinite number of times and alternates between forwards and backwards.

```css live-sample___path-length-animation
:root {
  --path-length: 200px;
}

path {
  path-length: var(--path-length);
  animation: path-length-anim 2s alternate infinite ease-in-out;
}
```

```css hidden live-sample___path-length-animation
div {
  position: fixed;
  bottom: 0;
  left: 0;
  display: flex;
  align-items: center;
}
```

Next, we define the [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) block for the animation — it animates the `path-length` property between the `--path-length` value and the `--path-length` value multiplied by `1.5`.

```css live-sample___path-length-animation
@keyframes path-length-anim {
  from {
    path-length: var(--path-length);
  }

  to {
    path-length: calc(var(--path-length) * 1.5);
  }
}
```

#### JavaScript

We start our script by grabbing references to the `<input type="range">`, `<output>`, and `:root` elements.

```js live-sample___path-length-animation
const slider = document.querySelector("input");
const output = document.querySelector("output");
const rootElem = document.querySelector(":root");
```

Next, we add an `input` event handler to the range slider so that, when its value is changed, the `<output>` element's `textContent` and the value of the `--path-length` custom property are set to equal the slider's new value.

```js live-sample___path-length-animation
slider.addEventListener("input", () => {
  output.textContent = `${slider.value}px`;
  rootElem.style.setProperty("--path-length", `${slider.value}px`);
});
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

Adjust the slider, and note how larger values result in a smaller dash size.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/path-length)

## See also

- SVG [pathLength](../web-svg/Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) attribute
