---
title: MDN — CSS filter effects
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b1d8f11cb6e2ed80e7e05fae9c327ba4716efb2f7c9fd7efe9edcd44e10f599
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — CSS filter effects

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS compositing and blending](Web-CSS-Guides-Compositing_and_blending--2215d667ae.md) · [Using filter effects](Web-CSS-Guides-Filter_effects-Using--c40164a445.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/filter_effects/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/filter_effects/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/filter-effects-2/', 'https://drafts.csswg.org/filter-effects-1/']`

## Reference text

The properties in the **CSS filter effects** module let you define a way of processing an element's rendering before the element is displayed in the document. Examples of such effects include blurring and changing the intensity of the color of an element.

## Filter effects in action

Play with the various sliders to apply filter effects to the image below.

```html hidden live-sample___filters
<article>
  <img
    src="https://mdn.github.io/shared-assets/images/examples/george_floyd_memorial_sm.jpg"
    width="600"
    height="400"
    alt="A colorful memorial honoring George Floyd and the Black Lives Matter movement" />
  <form>
    <fieldset>
      <legend>Select your filters</legend>
      <label>
        <input type="range" name="blur" value="0" min="0" max="1" step="0.1" />
        blur()
      </label>
      <label>
        <input
          type="range"
          name="brightness"
          value="1"
          min="0"
          max="2"
          step="0.1" />
        brightness()
      </label>
      <label>
        <input
          type="range"
          name="contrast"
          value="1"
          min="0"
          max="2"
          step="0.1" />
        contrast()
      </label>
      <label>
        <input
          type="range"
          name="dropShadow"
          value="0"
          min="-1"
          max="1"
          step="0.1" />
        drop-shadow()
      </label>
      <label>
        <input
          type="range"
          name="grayscale"
          value="0"
          min="0"
          max="1"
          step="0.1" />
        grayscale()
      </label>
      <label>
        <input
          type="range"
          name="hueRotate"
          value="0"
          min="-1"
          max="1"
          step="0.1" />
        hue-rotate()
      </label>
      <label>
        <input
          type="range"
          name="invert"
          value="0"
          min="0"
          max="1"
          step="0.1" />
        invert()
      </label>
      <label>
        <input
          type="range"
          name="opacity"
          value="1"
          min="0"
          max="1"
          step="0.1" />
        opacity()
      </label>
      <label>
        <input
          type="range"
          name="saturate"
          value="1"
          min="0"
          max="2"
          step="0.1" />
        saturate()
      </label>
      <label>
        <input type="range" name="sepia" value="0" min="0" max="1" step="0.1" />
        sepia()
      </label>
      <button type="reset">Reset</button>
    </fieldset>
  </form>
</article>

<pre><output></output></pre>

<p>Image by <cite>DigitalNomad</cite></p>
```

```css hidden live-sample___filters
article {
  display: grid;
  grid-template-columns: minmax(200px, 800px) 15em;
  gap: 1rem;
  max-width: 100%;
}
label {
  display: block;
  font-family: sans-serif;
}
input {
  vertical-align: middle;
  margin-right: 0.25em;
  max-width: 50%;
}
output {
  white-space: normal;
  overflow-wrap: break-word;
  display: block;
  width: 100%;
}

img {
  margin: 1rem;
  width: 100%;
  object-fit: cover;
  overflow: hidden;
}
```

```js hidden live-sample___filters
const image = document.querySelector("img");
const controls = document.querySelectorAll("input");
const output = document.querySelector("output");

for (control of controls) {
  control.addEventListener("change", () => {
    /* do function */
    changeCSS();
  });
}
document.querySelector("button").addEventListener("click", () => {
  setTimeout(() => {
    changeCSS();
  }, 50);
});

function changeCSS() {
  let currentFilter = "filter: ";
  for (const filter of [
    blur(),
    brightness(),
    contrast(),
    dropShadow(),
    grayscale(),
    hueRotate(),
    invert(),
    opacity(),
    saturate(),
    sepia(),
  ]) {
    currentFilter += filter;
  }
  currentFilter += ";";
  image.setAttribute("style", currentFilter);
  output.innerText = currentFilter;
}
function blur() {
  let blurValue = document.getElementsByName("blur")[0].value;
  return blurValue === "0" ? "" : `blur(${blurValue}rem) `;
}
function brightness() {
  let brightnessValue = document.getElementsByName("brightness")[0].value;
  return brightnessValue.toString() === "1"
    ? ""
    : `brightness(${brightnessValue}) `;
}
function contrast() {
  let contrastValue = document.getElementsByName("contrast")[0].value;
  return contrastValue === 1 ? "" : `contrast(${contrastValue}) `;
}
function dropShadow() {
  let dropShadowValue = document.getElementsByName("dropShadow")[0].value;
  return dropShadowValue === 0
    ? ""
    : `drop-shadow(${dropShadowValue}rem ${dropShadowValue}rem 0rem orange) `;
}
function grayscale() {
  let grayscaleValue = document.getElementsByName("grayscale")[0].value;
  return grayscaleValue === 0 ? "" : `grayscale(${grayscaleValue}) `;
}
function hueRotate() {
  let hueRotateValue = document.getElementsByName("hueRotate")[0].value;
  return hueRotateValue === 0 ? "" : `hue-rotate(${hueRotateValue}turn) `;
}
function invert() {
  let invertValue = document.getElementsByName("invert")[0].value;
  return invertValue === 0 ? "" : `invert(${invertValue}) `;
}
function opacity() {
  let opacityValue = document.getElementsByName("opacity")[0].value;
  return opacityValue === 1 ? "" : `opacity(${opacityValue}) `;
}
function saturate() {
  let saturateValue = document.getElementsByName("saturate")[0].value;
  return saturateValue === 1 ? "" : `saturate(${saturateValue}) `;
}
function sepia() {
  let sepiaValue = document.getElementsByName("sepia")[0].value;
  return sepiaValue === 0 ? "" : `sepia(${sepiaValue})`;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects)

## Reference

### Properties

- [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md)
- [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md)

### Functions

- [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
- [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
- [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
- [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
- [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
- [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
- [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
- [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
- [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
- [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)

## Guides

- [Using CSS filter effects](Web-CSS-Guides-Filter_effects-Using--c40164a445.md)
  - : Overview of the concepts surrounding CSS filter effects, including properties, filter functions, and SVG filters, with an explanation of filter values, source order, and value interactions.

## Related concepts

- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) data type
- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) data type

- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) CSS property
- [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode) CSS property
- [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) CSS property

- [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) glossary term

- [`color-interpolation-filters`](../web-svg/Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) SVG property

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects)

## See also

- Properties in the [CSS compositing and blending](Web-CSS-Guides-Compositing_and_blending--2215d667ae.md) module enable blending an element's background layers together and blending an element with its container
- The SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element and the SVG filter primitives: [feSpotLight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feSpotLight), [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend), [feColorMatrix](../web-svg/Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md), [feComponentTransfer](../web-svg/Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md), [feComposite](../web-svg/Web-SVG-Reference-Element-feComposite--dadac4b47f.md), [feConvolveMatrix](../web-svg/Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md), [feDiffuseLighting](../web-svg/Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md), [feDisplacementMap](../web-svg/Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md), [feDropShadow](../web-svg/Web-SVG-Reference-Element-feDropShadow--2723564776.md), [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood), [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md), [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage), [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge), [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology), [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset), [feSpecularLighting](../web-svg/Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md), [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile), [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)
