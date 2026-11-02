---
title: MDN — Filter effects
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34092cf735963b0b58c88ee82f97c7d1fa8f81136e80639bbd87d0fa4b26522c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 346
---

# MDN — Filter effects

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [filter](Web-SVG-Reference-Attribute-filter--60f9c522d5.md) · [<feComposite>](Web-SVG-Reference-Element-feComposite--dadac4b47f.md) · [<feGaussianBlur>](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) · [<feSpecularLighting>](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/filter_effects/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/filter_effects/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Other_content_in_SVG](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects)

There are situations where basic shapes do not provide the flexibility you need to achieve a certain effect. Drop shadows, to provide a popular example, cannot be created reasonably with a combination of gradients. Filters are SVG's mechanism to create sophisticated effects.

A basic example is to add a blur effect to SVG content. While basic blurs can be achieved with the help of gradients, the blur filter is needed to do anything beyond.

## Example

Filters are defined by the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, which should be put in the `<defs>` section of your SVG file. Between the filter tags goes a list of _primitives_: basic operations that build on top of the previous operations (like blurring, adding a lighting effect, etc.). To apply your created filter on a graphic element, you set the [filter](Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute.

```html
<svg width="250" viewBox="0 0 200 85" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Filter declaration -->
    <filter
      id="MyFilter"
      filterUnits="userSpaceOnUse"
      x="0"
      y="0"
      width="200"
      height="120">
      <!-- offsetBlur -->
      <feGaussianBlur in="SourceAlpha" stdDeviation="4" result="blur" />
      <feOffset in="blur" dx="4" dy="4" result="offsetBlur" />

      <!-- litPaint -->
      <feSpecularLighting
        in="blur"
        surfaceScale="5"
        specularConstant=".75"
        specularExponent="20"
        lighting-color="#bbbbbb"
        result="specOut">
        <fePointLight x="-5000" y="-10000" z="20000" />
      </feSpecularLighting>
      <feComposite
        in="specOut"
        in2="SourceAlpha"
        operator="in"
        result="specOut" />
      <feComposite
        in="SourceGraphic"
        in2="specOut"
        operator="arithmetic"
        k1="0"
        k2="1"
        k3="1"
        k4="0"
        result="litPaint" />

      <!-- merge offsetBlur + litPaint -->
      <feMerge>
        <feMergeNode in="offsetBlur" />
        <feMergeNode in="litPaint" />
      </feMerge>
    </filter>
  </defs>

  <!-- Graphic elements -->
  <g filter="url(#MyFilter)">
    <path
      fill="none"
      stroke="#D90000"
      stroke-width="10"
      d="M50,66 c-50,0 -50,-60 0,-60 h100 c50,0 50,60 0,60z" />
    <path
      fill="#D90000"
      d="M60,56 c-30,0 -30,-40 0,-40 h80 c30,0 30,40 0,40z" />
    <g fill="white" stroke="black" font-size="45" font-family="Verdana">
      <text x="52" y="52">SVG</text>
    </g>
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects)

### Step 1

```html
<feGaussianBlur in="SourceAlpha" stdDeviation="4" result="blur" />
```

[feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) takes `in` "SourceAlpha", which is the alpha channel of the source graphic; applies a blur of 4; and stores the `result` in a temporary buffer named "blur".

### Step 2

```html
<feOffset in="blur" dx="4" dy="4" result="offsetBlur" />
```

[feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset) takes `in` "blur", which we previously created; shifts the result "4" to the right and "4" to the bottom; and stores the `result` in the buffer "offsetBlur". The two first primitives just created a drop shadow.

### Step 3

```html
<feSpecularLighting
  in="blur"
  surfaceScale="5"
  specularConstant=".75"
  specularExponent="20"
  lighting-color="#bbbbbb"
  result="specOut">
  <fePointLight x="-5000" y="-10000" z="20000" />
</feSpecularLighting>
```

[feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md) takes `in` "blur", generates a lighting effect, and stores the `result` in the buffer "specOut".

### Step 4

```html
<feComposite in="specOut" in2="SourceAlpha" operator="in" result="specOut" />
```

The first [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md) takes `in` "specOut" and "SourceAlpha", masks out the result of "specOut" so that the result is not bigger than "SourceAlpha" (the original source graphic), and overrides the `result` "specOut".

### Step 5

```html
<feComposite
  in="SourceGraphic"
  in2="specOut"
  operator="arithmetic"
  k1="0"
  k2="1"
  k3="1"
  k4="0"
  result="litPaint" />
```

The second [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md) takes `in` "SourceGraphic" and "specOut", adds the result of "specOut" on top of "SourceGraphic", and stores the `result` in "litPaint".

### Step 6

```html
<feMerge>
  <feMergeNode in="offsetBlur" />
  <feMergeNode in="litPaint" />
</feMerge>
```

Finally, [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge) merges together "offsetBlur", which is the drop shadow, and "litPaint", which is the original source graphic with a lighting effect.

[Source image: Source graphic](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-0.png)

Source graphic

[Source image: Primitive 1](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-1.png)

Primitive 1

[Source image: Primitive 2](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-2.png)

Primitive 2

[Source image: Primitive 3](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-3.png)

Primitive 3

[Source image: Primitive 4](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-4.png)

Primitive 4

[Source image: Primitive 5](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-5.png)

Primitive 5

[Source image: Primitive 6](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects/filters01-6.png)

Primitive 6

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Other_content_in_SVG](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Filter_effects)
