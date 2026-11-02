---
title: MDN — TextMetrics
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 12ddb3f1ed4c9ec3876ce5d63db743e23b8cf54865c549dd6ec6753a76362253
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 452
---

# MDN — TextMetrics

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Baseline (typography)](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: textAlign property](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md) · [CanvasRenderingContext2D: textBaseline property](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textmetrics/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textmetrics/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextMetrics`

## Reference text

*[worker availability: see upstream page]*

The **`TextMetrics`** interface represents the dimensions of a piece of text in the canvas; a `TextMetrics` instance can be retrieved using the [CanvasRenderingContext2D.measureText()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/measureText) method.

## Instance properties

- [TextMetrics.width](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/width) *[read-only]*
  - : Returns the width of a segment of inline text in CSS pixels. It takes into account the current font of the context.
- [TextMetrics.actualBoundingBoxLeft](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/actualBoundingBoxLeft) *[read-only]*
  - : Distance parallel to the baseline from the alignment point given by the [CanvasRenderingContext2D.textAlign](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md) property to the left side of the bounding rectangle of the given text, in CSS pixels; positive numbers indicating a distance going left from the given alignment point.
- [TextMetrics.actualBoundingBoxRight](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/actualBoundingBoxRight) *[read-only]*
  - : Returns the distance from the alignment point given by the [CanvasRenderingContext2D.textAlign](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md) property to the right side of the bounding rectangle of the given text, in CSS pixels. The distance is measured parallel to the baseline.
- [TextMetrics.fontBoundingBoxAscent](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/fontBoundingBoxAscent) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) attribute to the top of the highest bounding rectangle of all the fonts used to render the text, in CSS pixels.
- [TextMetrics.fontBoundingBoxDescent](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/fontBoundingBoxDescent) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) attribute to the bottom of the bounding rectangle of all the fonts used to render the text, in CSS pixels.
- [TextMetrics.actualBoundingBoxAscent](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/actualBoundingBoxAscent) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) attribute to the top of the bounding rectangle used to render the text, in CSS pixels.
- [TextMetrics.actualBoundingBoxDescent](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/actualBoundingBoxDescent) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) attribute to the bottom of the bounding rectangle used to render the text, in CSS pixels.
- [TextMetrics.emHeightAscent](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/emHeightAscent) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) property to the top of the _em_ square in the line box, in CSS pixels.
- [TextMetrics.emHeightDescent](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/emHeightDescent) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) property to the bottom of the _em_ square in the line box, in CSS pixels.
- [TextMetrics.hangingBaseline](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/hangingBaseline) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) property to the hanging baseline of the line box, in CSS pixels.
- [TextMetrics.alphabeticBaseline](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/alphabeticBaseline) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) property to the [alphabetic baseline](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) of the line box, in CSS pixels.
- [TextMetrics.ideographicBaseline](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics/ideographicBaseline) *[read-only]*
  - : Returns the distance from the horizontal line indicated by the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) property to the ideographic baseline of the line box, in CSS pixels.

## Examples

### Baselines illustrated

This example demonstrates the baselines the `TextMetrics` object holds. The default baseline is the `alphabeticBaseline`. See also the [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) property.

#### HTML

```html
<canvas id="canvas" width="550" height="500"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const baselinesAboveAlphabetic = [
  "fontBoundingBoxAscent",
  "actualBoundingBoxAscent",
  "emHeightAscent",
  "hangingBaseline",
];
const baselinesBelowAlphabetic = [
  "ideographicBaseline",
  "emHeightDescent",
  "actualBoundingBoxDescent",
  "fontBoundingBoxDescent",
];
const baselines = [...baselinesAboveAlphabetic, ...baselinesBelowAlphabetic];
ctx.font = "25px serif";
ctx.strokeStyle = "red";

baselines.forEach((baseline, index) => {
  const text = `Abcdefghijklmnop (${baseline})`;
  const textMetrics = ctx.measureText(text);
  const y = 50 + index * 50;
  ctx.beginPath();
  ctx.fillText(text, 0, y);

  const baselineMetricValue = textMetrics[baseline];
  if (baselineMetricValue === undefined) {
    return;
  }

  const lineY = baselinesBelowAlphabetic.includes(baseline)
    ? y + Math.abs(baselineMetricValue)
    : y - Math.abs(baselineMetricValue);
  ctx.moveTo(0, lineY);
  ctx.lineTo(550, lineY);
  ctx.stroke();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics)

### Measuring text width

When measuring the x-direction of a piece of text, the sum of `actualBoundingBoxLeft` and `actualBoundingBoxRight` can be wider than the width of the inline box (`width`), due to slanted/italic fonts where characters overhang their advance width.

It can therefore be useful to use the sum of `actualBoundingBoxLeft` and `actualBoundingBoxRight` as a more accurate way to get the absolute text width:

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const text = "Abcdefghijklmnop";
ctx.font = "italic 50px serif";
const textMetrics = ctx.measureText(text);

console.log(textMetrics.width);
// 459.8833312988281

console.log(
  textMetrics.actualBoundingBoxRight + textMetrics.actualBoundingBoxLeft,
);
// 462.8833333333333
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics)

## See also

- Creator method in [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element and its associated interface, [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
