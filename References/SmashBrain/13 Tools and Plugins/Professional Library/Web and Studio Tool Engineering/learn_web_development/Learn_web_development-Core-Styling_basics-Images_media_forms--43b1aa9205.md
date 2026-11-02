---
title: MDN — Images, media, and form elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 431d8ba9bf16a0388bbaba5b5fa8d9eb00e3be4363a7a0f3058ba886d525c2cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1853
---

# MDN — Images, media, and form elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grid areas](../glossary/Glossary-Grid_Areas--d4559b8c97.md) · [Forms and buttons in HTML](Learn_web_development-Core-Structuring_content-HTML_forms--440e9c1a5c.md) · [HTML images](Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md) · [HTML video and audio](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [The box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Sizing items in CSS](Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/images_media_forms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/images_media_forms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Size_decorate_content_panel](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)

In this lesson we will take a look at how certain special elements are treated in CSS. Images, other media, and form elements behave a little differently from regular boxes in terms of your ability to style them with CSS. Understanding what is and isn't possible can save some frustration, and this lesson will highlight some of the main things that you need to know.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        HTML <a href="Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md"
          >images</a
        >, <a href="Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md"
          >video</a
        >, and <a href="Learn_web_development-Core-Structuring_content-HTML_forms--440e9c1a5c.md"
          >forms</a
        >. CSS <a href="Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md">Values and units</a> and <a href="Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md">Sizing</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>Understand how replaced elements are sized and laid out.</li>
          <li>Basic styling of easy-to-style form elements, like text inputs.</li>
          <li>Using a CSS reset as base on which to style tricky elements like forms.</li>
          <li>Understand that not all form elements are easy to style, and why.</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## Replaced elements

Images and video are described as **[replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements)**. This means that CSS cannot affect the internal layout of these elements — only their position on the page among other elements. As we will see however, there are various things that CSS can do with an image.

Certain replaced elements, such as images and video, are also described as having an **[aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio)**. This means that it has a size in both the horizontal (x) and vertical (y) dimensions, and will be displayed using the intrinsic dimensions of the file by default.

## Sizing images

As you already know from following these lessons, everything in CSS generates a box. If you place an image inside a box that is smaller or larger than the intrinsic dimensions of the image file in either direction, it will either appear smaller than the box, or overflow the box. You need to make a decision about what happens with the overflow.

In the example below we have two boxes, both 200 pixels in size:

- One contains an image that is smaller than 200 pixels — it is smaller than the box and doesn't stretch to fill it.
- The other is larger than 200 pixels and overflows the box.

```html live-sample___size
<div class="wrapper">
  <div class="box">
    <img
      alt="star"
      src="https://mdn.github.io/shared-assets/images/examples/big-star.png" />
  </div>
  <div class="box">
    <img
      alt="balloons"
      src="https://mdn.github.io/shared-assets/images/examples/balloons.jpg" />
  </div>
</div>
```

```css live-sample___size
.wrapper {
  display: flex;
  align-items: flex-start;
}

.wrapper > * {
  margin: 20px;
}

.box {
  border: 5px solid darkblue;
  width: 200px;
}

img {
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)

What can we do about the overflow issue?

As we learned in [Sizing items in CSS](Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md), a common technique is to set the [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md) of the image to `100%`. This will enable the image to become smaller in size than the box but not larger. This technique will also work with other replaced elements such as [`<video>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)s, or [`<iframe>`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s.

Try adding `max-width: 100%` to the `<img>` element rule in the example above. You will see that the smaller image remains unchanged, but the larger one becomes smaller to fit into the box.

### Handling image display issues with `object-fit`

The above example uncovers another set of issues with displaying images inside containers. You'll notice that, after you set `max-width: 100%` on the images, the second image doesn't quite fill its container; there's a gap left at the bottom. This is because giving an image a specific width causes its height to be set so that its [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) is preserved.

How can we size the image so it completely covers its container? We could set the container to have a fixed `width` _and_ `height`, and then give the image a `width` and `height` of `100%`, as shown in the next example:

```html live-sample___object-fit1
<div class="box">
  <img
    alt="balloons"
    src="https://mdn.github.io/shared-assets/images/examples/balloons.jpg" />
</div>
```

```css live-sample___object-fit1
.box {
  border: 5px solid darkblue;
  width: 200px;
  height: 200px;
  margin: 20px;
}

img {
  width: 100%;
  height: 100%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)

However, the image is distorted as its aspect ratio has been changed — it looks _stretched_. To fix this, you can use the [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property, which sets how the image is resized to fit its container (the `<img>` element). The `object-fit` property can take a few different values, the most useful of which are as follows:

- `cover`: The image completely fills the `<img>` element while maintaining its aspect ratio, therefore some parts of the image are not displayed.
- `contain`: The image completely fits inside the `<img>` element while maintaining its aspect ratio, therefore some parts of the `<img>` element are not filled. This results in "letterboxing" or "pillarboxing".

The next example shows the `cover` and `contain` values set on two copies of the image shown in the previous example, so you can see what their effects are:

```html live-sample___object-fit
<div class="wrapper">
  <div class="box">
    <img
      alt="balloons"
      class="cover"
      src="https://mdn.github.io/shared-assets/images/examples/balloons.jpg" />
  </div>
  <div class="box">
    <img
      alt="balloons"
      class="contain"
      src="https://mdn.github.io/shared-assets/images/examples/balloons.jpg" />
  </div>
</div>
```

```css live-sample___object-fit
.wrapper {
  display: flex;
  align-items: flex-start;
}

.wrapper > * {
  margin: 20px;
}

.box {
  border: 5px solid darkblue;
  width: 200px;
  height: 200px;
}

img {
  height: 100%;
  width: 100%;
}

.cover {
  object-fit: cover;
}

.contain {
  object-fit: contain;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)

> [!NOTE]
> Key takeaway points here are:
>
> 1. The `object-fit` property resizes the image itself to fit inside the `<img>` element that is embedding it onto the page
> 2. The `<img>` needs to be resized for `object-fit` to have any effect.
>
> If the `<img>` element is not resized, the image will be shown at its original (or _intrinsic_) size and aspect ratio, therefore `object-fit` will have no effect.

## Replaced elements in layout

When using various CSS layout techniques on replaced elements, you may well find that they behave slightly differently from other elements. For example, in a grid layout, elements are stretched by default to fill their entire [grid areas](../glossary/Glossary-Grid_Areas--d4559b8c97.md). Images do not stretch; instead, they are aligned to the start of their grid areas.

You can see this happening in the example below where we have a two column, two row grid container, which has four items in it. All of the `<div>` elements have a background color and stretch to fill the row and column. The image, however, does not stretch.

```html live-sample___layout
<div class="wrapper">
  <img
    alt="star"
    src="https://mdn.github.io/shared-assets/images/examples/big-star.png" />
  <div></div>
  <div></div>
  <div></div>
</div>
```

```css live-sample___layout
.wrapper {
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 100px 100px;
  gap: 20px;
}

.wrapper > div {
  background-color: rebeccapurple;
  border-radius: 0.5em;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)

You won't study layout until a later module. For now, just keep in mind that replaced elements, when they become part of a specific layout system such as grid or flexbox, have different default behaviors, essentially to avoid them being stretched strangely by the layout.

## Form elements

Form elements have issues when it comes to styling with CSS. The [Web Forms extensions module](Learn_web_development-Extensions-Forms--a92a91dd49.md) covers the trickier aspects of styling certain form input types, which we will not go into here. There are, however, a few key basics worth highlighting in this section.

Many form controls are added to your page by way of the [`<input>`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element — this defines simple form fields such as text inputs, through to more complex fields such as color and date pickers. There are some additional elements, such as [`<textarea>`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) for multiline text input, and also elements used to contain and label parts of forms such as [`<fieldset>`](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) and [`<legend>`](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md).

HTML also contains attributes that enable web developers to indicate which fields are required, and even the type of content that needs to be entered. If the user enters something unexpected, or leaves a required field blank, the browser can show an error message. Different browsers vary with one another in how much styling and customization they allow for such items.

## Styling text input elements

Elements that allow for text input such as `<input type="text">`, the more specific `<input type="email">`, and the `<textarea>` element, are quite easy to style and tend to behave just like other boxes on your page. The default styling of these elements will differ, however, based on the operating system and browser that your user visits the site with.

In the example below, we have styled some text inputs using CSS. You can see that things such as borders, margins and padding all apply as you would expect. We are using attribute selectors to target the different input types.

Try editing the example to change how the controls look by adjusting the borders, adding background colors to the fields, and changing fonts and padding.

```html live-sample___form
<div class="controls">
  <div><label for="name">Name</label> <input id="name" type="text" /></div>
  <div><label for="email">Email</label> <input id="email" type="email" /></div>

  <div class="buttons"><input type="button" value="Submit" /></div>
</div>
```

```css hidden live-sample___form
body {
  font-family: sans-serif;
}
.controls > div {
  display: flex;
}

label {
  width: 10em;
}

.buttons {
  justify-content: center;
}
```

```css live-sample___form
input[type="text"],
input[type="email"] {
  border: 2px solid black;
  margin-bottom: 1em;
  padding: 10px;
  width: 80%;
}

input[type="button"] {
  border: 3px solid #333333;
  background-color: #999999;
  border-radius: 5px;
  padding: 10px 2em;
  font-weight: bold;
  color: white;
}

input[type="button"]:hover,
input[type="button"]:focus {
  background-color: #333333;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)

> [!WARNING]
> You should take care when changing the styling of form elements to make sure it is still obvious to the user they are form elements. You could create a form input with no borders and background that is almost indistinguishable from the content around it, but this would make it very hard to recognize and interact with.

Many of the more complex input types are rendered by the operating system and are inaccessible to styling. You should, therefore, always assume that forms are going to look quite different for different visitors and test complex forms in a number of browsers.

## Normalizing form behavior

Form elements behave differently across different browsers and operating systems. This section looks at a few of the most common issues and provides strategies for dealing with them.

### Inheritance and form elements

In some browsers, form elements do not inherit font styling by default. Therefore, if you want to be sure that your form fields use the font defined on the body, or on a parent element, you should add this rule to your CSS.

```css
button,
input,
select,
textarea {
  font-family: inherit;
  font-size: 100%;
}
```

### Form elements and box-sizing

Across browsers, form elements use different box sizing rules for different widgets. You learned about the `box-sizing` property in [our box model lesson](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) and you can use this knowledge when styling forms to ensure a consistent experience when setting widths and heights on form elements.

For consistency, it is a good idea to set margins and padding to `0` on all elements, then add these back in when styling particular controls:

```css
button,
input,
select,
textarea {
  box-sizing: border-box;
  padding: 0;
  margin: 0;
}
```

### Other useful settings

In addition to the rules mentioned above, you should also set `overflow: auto` on `<textarea>` elements to stop some older browsers from showing a scrollbar when there is no need for one:

```css
textarea {
  overflow: auto;
}
```

### Putting it all together into a "reset"

As a final step, we can wrap up the various properties discussed above into the following "form reset" to provide a consistent base to work from. This includes all the items mentioned in the last three sections:

```css
button,
input,
select,
textarea {
  font-family: inherit;
  font-size: 100%;
  box-sizing: border-box;
  padding: 0;
  margin: 0;
}

textarea {
  overflow: auto;
}
```

> [!NOTE]
> Normalizing stylesheets are used by many developers to create a set of baseline styles to use on all projects. Typically these do similar things to those described above, making sure that anything different across browsers is set to a consistent default before you do your own work on the CSS. They are not as important as they once were, as browsers are typically more consistent than in the past. However, if you want to take a look at an example, check out [Normalize.css](https://necolas.github.io/normalize.css/), which is a very popular stylesheet used as a base by many projects.

## Summary

This lesson has highlighted some of the differences you will encounter when working with images, media, and other unusual elements in CSS.

In the next article, we'll give you some tests that you can use to check how well you've understood and retained the information we've provided on handling images and form elements in CSS.

## See also

- [Styling web forms](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)
- [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md)

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Size_decorate_content_panel](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Images_media_forms)
