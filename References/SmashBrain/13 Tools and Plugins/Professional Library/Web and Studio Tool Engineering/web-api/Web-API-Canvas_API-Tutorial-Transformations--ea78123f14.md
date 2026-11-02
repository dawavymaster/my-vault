---
title: MDN — Transformations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2dd7be3033d96b09d07ddf30dffac5720dc1b791e77d968d8f57fd09f4e4f522
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1293
---

# MDN — Transformations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [CanvasRenderingContext2D: globalAlpha property](Web-API-CanvasRenderingContext2D-globalAlpha--a383c48f43.md) · [CanvasRenderingContext2D: globalCompositeOperation property](Web-API-CanvasRenderingContext2D-globalCompositeOperation--7d2ce41594.md) · [CanvasRenderingContext2D: imageSmoothingEnabled property](Web-API-CanvasRenderingContext2D-imageSmoothingEnabled--bbc23120d7.md) · [CanvasRenderingContext2D: lineCap property](Web-API-CanvasRenderingContext2D-lineCap--ddc20280bd.md) · [CanvasRenderingContext2D: lineJoin property](Web-API-CanvasRenderingContext2D-lineJoin--b068e82587.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/transformations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/transformations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations) [MDN PreviousNext — Web/API/Canvas_API/Tutorial/Using_images](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)

Earlier in this tutorial we've learned about the [canvas grid](Web-API-Canvas_API-Tutorial-Drawing_shapes--2eecaa9fd7.md) and the **coordinate space**. Until now, we only used the default grid and changed the size of the overall canvas for our needs. With transformations there are more powerful ways to translate the origin to a different position, rotate the grid and even scale it.

## Saving and restoring state

Before we look at the transformation methods, let's look at two other methods which are indispensable once you start generating ever more complex drawings.

- [save()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/save)
  - : Saves the entire state of the canvas.
- [restore()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/restore)
  - : Restores the most recently saved canvas state.

Canvas states are stored on a stack. Every time the `save()` method is called, the current drawing state is pushed onto the stack. A drawing state consists of

- The transformations that have been applied (i.e., `translate`, `rotate` and `scale` – see below).
- The current values of the following attributes:
  - [strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md)
  - [fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md)
  - [globalAlpha](Web-API-CanvasRenderingContext2D-globalAlpha--a383c48f43.md)
  - [lineWidth](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineWidth)
  - [lineCap](Web-API-CanvasRenderingContext2D-lineCap--ddc20280bd.md)
  - [lineJoin](Web-API-CanvasRenderingContext2D-lineJoin--b068e82587.md)
  - [miterLimit](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/miterLimit)
  - [lineDashOffset](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineDashOffset)
  - [shadowOffsetX](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/shadowOffsetX)
  - [shadowOffsetY](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/shadowOffsetY)
  - [shadowBlur](Web-API-CanvasRenderingContext2D-shadowBlur--b772634d32.md)
  - [shadowColor](Web-API-CanvasRenderingContext2D-shadowColor--6f7f93c44a.md)
  - [globalCompositeOperation](Web-API-CanvasRenderingContext2D-globalCompositeOperation--7d2ce41594.md)
  - [font](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font)
  - [textAlign](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md)
  - [textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md)
  - [direction](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/direction)
  - [imageSmoothingEnabled](Web-API-CanvasRenderingContext2D-imageSmoothingEnabled--bbc23120d7.md).
- The current [clipping path](Web-API-Canvas_API-Tutorial-Compositing--5a983c2bfd.md), which we'll see in the next section.

You can call the `save()` method as many times as you like. Each time the `restore()` method is called, the last saved state is popped off the stack and all saved settings are restored.

### A `save` and `restore` canvas state example

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");

  ctx.fillRect(0, 0, 150, 150); // Draw a Black rectangle with default settings
  ctx.save(); // Save the original default state

  ctx.fillStyle = "#0099ff"; // Make changes to saved settings
  ctx.fillRect(15, 15, 120, 120); // Draw a Blue rectangle with new settings
  ctx.save(); // Save the current state

  ctx.fillStyle = "white"; // Make changes to saved settings
  ctx.globalAlpha = 0.5;
  ctx.fillRect(30, 30, 90, 90); // Draw a 50%-White rectangle with newest settings

  ctx.restore(); // Restore to previous state
  ctx.fillRect(45, 45, 60, 60); // Draw a rectangle with restored Blue setting

  ctx.restore(); // Restore to original state
  ctx.fillRect(60, 60, 30, 30); // Draw a rectangle with restored Black setting
}
```

```html hidden
<canvas id="my-canvas" width="150" height="150"></canvas>
```

```js hidden
draw();
```

The first step is to draw a large rectangle with the default settings. Next we save this state and make changes to the fill color. We then draw the second and smaller blue rectangle and save the state. Again we change some drawing settings and draw the third semi-transparent white rectangle.

So far this is pretty similar to what we've done in previous sections. However once we call the first `restore()` statement, the top drawing state is removed from the stack, and settings are restored. If we hadn't saved the state using `save()`, we would need to change the fill color and transparency manually in order to return to the previous state. This would be easy for two properties, but if we have more than that, our code would become very long, very fast.

When the second `restore()` statement is called, the original state (the one we set up before the first call to `save`) is restored and the last rectangle is once again drawn in black.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)

## Translating

The first of the transformation methods we'll look at is `translate()`. This method is used to move the canvas and its origin to a different point in the grid.

- [translate(x, y)](Web-API-CanvasRenderingContext2D-translate--ed2cadd7a3.md)
  - : Moves the canvas and its origin on the grid. `x` indicates the horizontal distance to move, and `y` indicates how far to move the grid vertically.

[Source image: The canvas is pushed down and to the right, or translated, from its origin point on the grid by 'x' units horizontally and 'y' units vertically.](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations/canvas_grid_translate.png)

It's a good idea to save the canvas state before doing any transformations. In most cases, it is just easier to call the `restore` method than having to do a reverse translation to return to the original state. Also if you're translating inside a loop and don't save and restore the canvas state, you might end up missing part of your drawing, because it was drawn outside the canvas edge.

### A `translate` example

This example demonstrates some of the benefits of translating the canvas origin. Without the `translate()` method, all of the rectangles would be drawn at the same position (0,0). The `translate()` method also gives us the freedom to place the rectangle anywhere on the canvas without having to manually adjust coordinates in the `fillRect()` function. This makes it a little easier to understand and use.

In the `draw()` function, we call the `fillRect()` function nine times using two `for` loops. In each loop, the canvas is translated, the rectangle is drawn, and the canvas is returned to its original state. Note how the call to `fillRect()` uses the same coordinates each time, relying on `translate()` to adjust the drawing position.

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");
  for (let i = 0; i < 3; i++) {
    for (let j = 0; j < 3; j++) {
      ctx.save();
      ctx.fillStyle = `rgb(${51 * i} ${255 - 51 * i} 255)`;
      ctx.translate(10 + j * 50, 10 + i * 50);
      ctx.fillRect(0, 0, 25, 25);
      ctx.restore();
    }
  }
}
```

```html hidden
<canvas id="my-canvas" width="150" height="150"></canvas>
```

```js hidden
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)

## Rotating

The second transformation method is `rotate()`. We use it to rotate the canvas around the current origin.

- [rotate(angle)](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md)
  - : Rotates the canvas clockwise around the current origin by the `angle` number of radians.

[Source image: The default origin point is at the top left, 0 degrees is horizontal and to the right. The rotation point starts from the origin point and goes clockwise.](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations/canvas_grid_rotate.png)

The rotation center point is always the canvas origin. To change the center point, we will need to move the canvas by using the `translate()` method.

### A `rotate` example

In this example, we'll use the `rotate()` method to first rotate a rectangle from the canvas origin and then from the center of the rectangle itself with the help of `translate()`.

> [!NOTE]
> Angles are in radians, not degrees. To convert, we are using: `radians = (Math.PI/180)*degrees`.

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");

  // left rectangles, rotate from canvas origin
  ctx.save();
  // blue rect
  ctx.fillStyle = "#0095DD";
  ctx.fillRect(30, 30, 100, 100);
  ctx.rotate((Math.PI / 180) * 25);
  // grey rect
  ctx.fillStyle = "#4D4E53";
  ctx.fillRect(30, 30, 100, 100);
  ctx.restore();

  // right rectangles, rotate from rectangle center
  // draw blue rect
  ctx.fillStyle = "#0095DD";
  ctx.fillRect(150, 30, 100, 100);

  ctx.translate(200, 80); // translate to rectangle center
  // x = x + 0.5 * width
  // y = y + 0.5 * height
  ctx.rotate((Math.PI / 180) * 25); // rotate
  ctx.translate(-200, -80); // translate back

  // draw grey rect
  ctx.fillStyle = "#4D4E53";
  ctx.fillRect(150, 30, 100, 100);
}
```

To rotate the rectangle around its own center, we translate the canvas to the center of the rectangle, then rotate the canvas, then translate the canvas back to 0,0, and then draw the rectangle.

```html hidden
<canvas id="my-canvas" width="300" height="200"></canvas>
```

```js hidden
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)

## Scaling

The next transformation method is scaling. We use it to increase or decrease the units in our canvas grid. This can be used to draw scaled down or enlarged shapes and bitmaps.

- [scale(x, y)](Web-API-CanvasRenderingContext2D-scale--a84722a47d.md)
  - : Scales the canvas units by x horizontally and by y vertically. Both parameters are real numbers. Values that are smaller than 1.0 reduce the unit size and values above 1.0 increase the unit size. Values of 1.0 leave the units the same size.

Using negative numbers you can do axis mirroring (for example using `translate(0,canvas.height); scale(1,-1);` you will have the well-known Cartesian coordinate system, with the origin in the bottom left corner).

By default, one unit on the canvas is exactly one pixel. If we apply, for instance, a scaling factor of 0.5, the resulting unit would become 0.5 pixels and so shapes would be drawn at half size. In a similar way setting the scaling factor to 2.0 would increase the unit size and one unit now becomes two pixels. This results in shapes being drawn twice as large.

### A `scale` example

In this last example, we'll draw shapes with different scaling factors.

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");

  // draw a simple rectangle, but scale it.
  ctx.save();
  ctx.scale(10, 3);
  ctx.fillRect(1, 10, 10, 10);
  ctx.restore();

  // mirror horizontally
  ctx.scale(-1, 1);
  ctx.font = "48px serif";
  ctx.fillText("MDN", -135, 120);
}
```

```html hidden
<canvas id="my-canvas" width="150" height="150"></canvas>
```

```js hidden
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)

## Transforms

Finally, the following transformation methods allow modifications directly to the transformation matrix.

- [transform(a, b, c, d, e, f)](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md)
  - : Multiplies the current transformation matrix with the matrix described by its arguments. The transformation matrix is described by:

    <!-- prettier-ignore-start -->

    <math display="block">
      <semantics><mrow><mo>[</mo><mtable columnalign="center center center" rowspacing="0.5ex"><mtr><mtd><mi>a</mi></mtd><mtd><mi>c</mi></mtd><mtd><mi>e</mi></mtd></mtr><mtr><mtd><mi>b</mi></mtd><mtd><mi>d</mi></mtd><mtd><mi>f</mi></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>1</mn></mtd></mtr></mtable><mo>]</mo></mrow><annotation encoding="TeX">\left[ \begin{array}{ccc} a & c & e \\ b & d & f \\ 0 & 0 & 1 \end{array} \right]</annotation></semantics>
    </math>
    <!-- prettier-ignore-end -->

    If any of the arguments are [`Infinity`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) the transformation matrix must be marked as infinite instead of the method throwing an exception.

The parameters of this function are:

- `a` (`m11`)
  - : Horizontal scaling.
- `b` (`m12`)
  - : Horizontal skewing.
- `c` (`m21`)
  - : Vertical skewing.
- `d` (`m22`)
  - : Vertical scaling.
- `e` (`dx`)
  - : Horizontal moving.
- `f` (`dy`)
  - : Vertical moving.
- [setTransform(a, b, c, d, e, f)](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md)
  - : Resets the current transform to the identity matrix, and then invokes the `transform()` method with the same arguments. This basically undoes the current transformation, then sets the specified transform, all in one step.
- [resetTransform()](Web-API-CanvasRenderingContext2D-resetTransform--4f03a2ac7f.md)
  - : Resets the current transform to the identity matrix. This is the same as calling: `ctx.setTransform(1, 0, 0, 1, 0, 0);`

### Example for `transform` and `setTransform`

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");

  const sin = Math.sin(Math.PI / 6);
  const cos = Math.cos(Math.PI / 6);
  ctx.translate(100, 100);
  let c = 0;
  for (let i = 0; i <= 12; i++) {
    c = Math.floor((255 / 12) * i);
    ctx.fillStyle = `rgb(${c} ${c} ${c})`;
    ctx.fillRect(0, 0, 100, 10);
    ctx.transform(cos, sin, -sin, cos, 0, 0);
  }

  ctx.setTransform(-1, 0, 0, 1, 100, 100);
  ctx.fillStyle = "rgb(255 128 255 / 50%)";
  ctx.fillRect(0, 50, 100, 100);
}
```

```html hidden
<canvas id="my-canvas" width="200" height="250"></canvas>
```

```js hidden
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)

[MDN PreviousNext — Web/API/Canvas_API/Tutorial/Using_images](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations)
