---
title: MDN — Sizing items in CSS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d320a55ac247ca3c0ce69149fe3b35e23765d4fdb7e21ff48603ccd03d5512e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1697
---

# MDN — Sizing items in CSS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS layout](Learn_web_development-Core-CSS_layout--03388f77d9.md) · [Basic HTML syntax](Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md) · [Basic CSS selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [Getting started with CSS](Learn_web_development-Core-Styling_basics-Getting_started--175a533665.md) · [Overflowing content](Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [CSS values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/sizing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/sizing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Test_your_skills/Values](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

In the various lessons so far, you have come across several ways to size items on a web page using CSS. Understanding how big the different features in your design will be is important. So, in this lesson, we will summarize the various ways elements get a size via CSS and define a few terms about sizing that will help you in the future.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        HTML basics (study
        <a href="Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md"
          >Basic HTML syntax</a
        >), <a href="Learn_web_development-Core-Styling_basics-Getting_started--175a533665.md">CSS basic syntax</a>, <a href="Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md">CSS selectors</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>Understand the concept of intrinsic size.</li>
          <li>Setting absolute and percentage sizes.</li>
          <li>Setting maximum and minimum width and height.</li>
          <li>Understand viewport units, and why they are useful.</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## The natural or intrinsic size of things

HTML Elements have a natural size, set before they are affected by any CSS. A straightforward example is an image. An image file contains sizing information, described as its **intrinsic size**. This size is determined by the image _itself_, not by any formatting we happen to apply.

If you place an image on a page and do not change its height or width, either by using `<img>` attributes or CSS, it will be displayed using that intrinsic size. We have given the image in the example below a border so that you can see the extent of its size as defined in its file.

```html live-sample___intrinsic-image
<img
  alt="star"
  src="https://mdn.github.io/shared-assets/images/examples/big-star.png" />
```

```css live-sample___intrinsic-image
img {
  border: 5px solid darkblue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

An empty [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), on the other hand, has no size of its own. If you add a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) to your HTML with no content, then give it a border as we did with the image, you will see a line on the page. This is the `<div>`'s collapsed border — there is no content to hold it open.

In our example below, that border covers the entire width of the container, because it is a block-level element, a behavior that should be starting to become familiar to you. It has no height (or size in the block dimension) because it has no content.

```html live-sample___intrinsic-text
<div class="box"></div>
```

```css live-sample___intrinsic-text
.box {
  border: 5px solid darkblue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

In the example above, try adding some text inside the empty element. You'll see the border open up because the height of the element is defined by the content. Again, this is the intrinsic size of the element — its size is defined by its content.

## Setting a specific size

We can, of course, give elements in our design a specific size. When a size is given to an element (the content of which then needs to fit into that size) we refer to it as an **extrinsic size**.

In the next example, we give two `<div>`s specific [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) values, and they will now have that size no matter what content is placed inside them. As the right-hand `<div>` demonstrates, a set height can cause content to overflow if there is more content than will fit inside its containing element (you'll learn more about [overflow](Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) in a subsequent lesson).

```html live-sample___height
<div class="wrapper">
  <div class="box"></div>
  <div class="box">
    These boxes both have a height set, this box has content in it which will
    need more space than the assigned height, and so we get overflow.
  </div>
</div>
```

```css live-sample___height
body {
  font: 1.2em sans-serif;
}
.wrapper {
  display: flex;
}

.wrapper > * {
  margin: 20px;
}

.box {
  border: 5px solid darkblue;
  height: 100px;
  width: 200px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

Due to this problem of overflow, fixing the height of elements with lengths or percentages is something we need to do very carefully on the web.

### Using percentages

In many ways, percentages act like length units, and as we [discussed in the lesson on values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md), they can often be used interchangeably with lengths. When using a percentage, you need to be aware of what it is a percentage _of_. In the case of a box inside another container, if you give the child box a percentage width, it will be a percentage of the width of the parent container.

```html live-sample___percent-width
<div class="container">
  <div class="box">I have a percentage width.</div>
</div>
```

```css live-sample___percent-width
body {
  font: 1.2em sans-serif;
}

.box {
  border: 5px solid darkblue;
  width: 50%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

This is because percentages resolve against the size of the containing block. With no percentage applied, our `box` `<div>` takes up `100%` of the available space, as it is a block-level element. If we give it a percentage width, this becomes a percentage of the space it would normally fill.

Try editing the above example:

1. Remove the `box` `<div>`'s `width` declaration to verify that it takes up `100%` of the available `width` by default.
2. Revert your previous change — give the `box` `<div>` a `width` of `50%` again.
3. Now give the `container` `<div>` a `width` of `50%`. You'll see that the `box` `<div>`'s `width` gets smaller, because it is relative to the `width` of its container.

### Percentage margins and padding

If you set `margins` and `padding` as a percentage, you may notice some strange behavior.

In the below example, we have a box, on which we've set a [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of 10% and a [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md) of `10%`. The padding and margin on the top and bottom of the box are the same size as the padding and margin on the left and right.

```html live-sample___percent-mp
<div class="box">I have margin and padding set to 10% on all sides.</div>
```

```css live-sample___percent-mp
body {
  font: 1.2em sans-serif;
}
.box {
  border: 5px solid darkblue;
  width: 200px;
  margin: 10%;
  padding: 10%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

You might expect the percentage top and bottom margins to be a percentage of the element's height, and the percentage left and right margins to be a percentage of the element's width. However, this is not the case!

When you use margin and padding set in percentages, the value is calculated from the **inline size** of the containing block — therefore, the width when working in a horizontal language. In our example, all of the margins and padding are `10%` of the width. This means you can have equal-sized margins and padding all around the box. This is a fact worth remembering if you use percentages in this way.

## min- and max- sizes

In addition to giving things a fixed size, we can ask CSS to give an element a minimum or a maximum size. If you have a box that might contain a variable amount of content, and you always want it to be _at least_ a certain height, you could set the [min-height](../web-css/Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) property on it. The box will always be at least this height, but will then grow taller if there is more content than the box has space for at its minimum height.

In the next example, you can see two boxes, both with a defined `min-height` of 100 pixels. The box on the left is 100 pixels tall; the box on the right has content that needs more room, and so it has grown taller than 100 pixels.

```html live-sample___min-height
<div class="wrapper">
  <div class="box"></div>
  <div class="box">
    These boxes both have a min-height set. This box has content in it, which
    will need more space than the assigned height, and so it grows from the
    minimum.
  </div>
</div>
```

```css live-sample___min-height
body {
  font: 1.2em sans-serif;
}
.wrapper {
  display: flex;
  align-items: flex-start;
}

.wrapper > * {
  margin: 20px;
}

.box {
  border: 5px solid darkblue;
  min-height: 100px;
  width: 200px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

This is very useful for avoiding overflow when dealing with variable amounts of content.

### `max-width` on images

A common use of [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md) is to cause images to scale down if there is not enough space to display them at their intrinsic width, while making sure they don't become larger than that width.

As an example, if you were to set `width: 100%` on an image, and its intrinsic width was smaller than its container, the image would be forced to stretch and become larger, causing it to look pixelated.

If you instead use `max-width: 100%`, and its intrinsic width is smaller than its container, the image will not be forced to stretch and become larger, thus preventing pixelation.

In the example below, we have embedded the same image three times:

- The first image has been given `width: 100%` and is in a container which is larger than it, therefore it stretches to the container width.
- The second image has `max-width: 100%` set on it and therefore does not stretch to fill the container.
- The third box contains the same image again, also with `max-width: 100%` set; in this case you can see how it has scaled down to fit into the box.

```html live-sample___max-width
<div class="wrapper">
  <div class="box">
    <img
      alt="star"
      class="width"
      src="https://mdn.github.io/shared-assets/images/examples/big-star.png" />
  </div>
  <div class="box">
    <img
      alt="star"
      class="max"
      src="https://mdn.github.io/shared-assets/images/examples/big-star.png" />
  </div>
  <div class="mini-box">
    <img
      alt="star"
      class="max"
      src="https://mdn.github.io/shared-assets/images/examples/big-star.png" />
  </div>
</div>
```

```css hidden live-sample___max-width
.wrapper {
  display: flex;
  align-items: flex-start;
}

.wrapper > * {
  margin: 20px;
}

.box,
.mini-box {
  border: 5px solid darkblue;
}
```

```css live-sample___max-width
.box {
  width: 200px;
}
.mini-box {
  width: 30px;
}
.width {
  width: 100%;
}
.max {
  max-width: 100%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

This technique is used to make images _responsive_, so that when viewed on a smaller device they scale down appropriately. You should, however, not use this technique to load really large images and then scale them down in the browser. Images should be appropriately sized to be no larger than they need to be for the largest size they are displayed in the design. Downloading overly large images will cause your site to become slow, and it can cost users more money if they pay for data by the megabyte.

## Viewport units

The viewport — which is the visible area of your page in the browser you are using to view a site — also has a size. In CSS, we have units that relate to the size of the viewport — the `vw` unit for viewport width, and `vh` for viewport height. Using these units, you can size something relative to the viewport of the user.

`1vh` is equal to `1%` of the viewport height, and `1vw` is equal to `1%` of the viewport width. You can use these units to size boxes, but also text. In the example below we have a box which is sized as `20vh` and `20vw`. The box contains a letter `A`, which has been given a [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of `10vh`.

```html live-sample___vw-vh
<div class="box">A</div>
```

```css live-sample___vw-vh
body {
  font-family: sans-serif;
}

.box {
  border: 5px solid darkblue;
  width: 20vw;
  height: 20vh;
  font-size: 10vh;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)

Changing the `vh` and `vw` values will change the size of the box and font, respectively; changing the viewport size will also change the box and font sizes because they are sized relative to the viewport. To see the box and text size change when you adjust the viewport size, [MDN LiveSampleLink — vw-vh](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing) and resize the browser window.

Sizing things according to the viewport can be useful in your designs. For example, if you want a full-page banner to show before the rest of your content, making that part of your page `100vh` high will push the rest of the content below the viewport, meaning that it will only appear once the document is scrolled.

## Summary

This lesson has given you a rundown of some key issues that you might run into when sizing things on the web. When you move on to [CSS Layout](Learn_web_development-Core-CSS_layout--03388f77d9.md), sizing will become very important in mastering the different layout methods, so it is worth understanding the concepts here before moving on.

In the next article, we'll give you some tests that you can use to check how well you've understood and retained the information we've provided on CSS sizing.

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Test_your_skills/Values](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Sizing)
