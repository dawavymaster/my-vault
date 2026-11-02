---
title: MDN — Create fancy boxes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7be47ad14a54a3d597f487acfa9749f2c5f2fa31d267dddfe87bbeb1e2c6aa39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 764
---

# MDN — Create fancy boxes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to CSS layout](Learn_web_development-Core-CSS_layout-Introduction--b3b3c7facd.md) · [The box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [CSS backgrounds and borders](../web-css/Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Using multiple backgrounds](../web-css/Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md) · [Using CSS gradients](../web-css/Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background` CSS property](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/create_fancy_boxes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/create_fancy_boxes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

CSS boxes are the building blocks of any web page styled with CSS. Making them nice looking is both fun and challenging. It's fun because it's all about turning a design idea into working code; it's challenging because of the constraints of CSS. Let's do some fancy boxes.

Before we start getting into the practical side of it, make sure you are familiar with [the CSS box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md). It's also a good idea, but not a prerequisite, to be familiar with some [CSS layout basics](Learn_web_development-Core-CSS_layout-Introduction--b3b3c7facd.md).

On the technical side, Creating fancy boxes are all about mastering CSS border and background properties and how to apply them to a given box. But beyond the techniques it's also all about unleashing your creativity. It will not be done in one day, and some web developers spend their whole life having fun with it.

We are about to see many examples, but we will always work on the most simple piece of HTML possible, a simple element:

```html
<div class="fancy">Hi! I want to be fancy.</div>
```

Ok, that's a very small bit of HTML, what can we tweak on that element? All the following:

- Its box model properties: [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md), [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md), etc.
- Its background properties: [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md), [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-position](../web-css/Web-CSS-Reference-Properties-background-position--996f99cb33.md), [background-size](../web-css/Web-CSS-Reference-Properties-background-size--f011659a8f.md), etc.
- Its pseudo-element: [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md)
- and some aside properties like: [box-shadow](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate), [outline](../web-css/Web-CSS-Reference-Properties-outline--293c0829fe.md), etc.

So we have a very large playground. Let the fun begin.

## Box model tweak

The box model alone allows us to do some basic stuff, like adding simple borders, making squares, etc. It starts to get interesting when you push the properties to the limit by having negative `padding` and/or- `margin` by having `border-radius` larger than the actual size of the box.

### Making circles

```html hidden
<div class="fancy">Hi! I want to be fancy.</div>
```

This is something that is both very simple and very fun. The [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) property is made to create a rounded corner applied to boxes, but what happens if the radius size is equal or larger than the actual width of the box?

```css
.fancy {
  /* Within a circle, centered text looks prettier. */
  text-align: center;

  /* Let's avoid our text touching the border. As
     our text will still flow in a square, it looks
     nicer that way, giving the feeling that it's a "real"
     circle. */
  padding: 1em;

  /* The border will make the circle visible.
     You could also use a background, as
     backgrounds are clipped by border radius */
  border: 0.5em solid black;

  /* Let's make sure we have a square.
     If it's not a square, we'll get an
     ellipsis rather than a circle */
  width: 4em;
  height: 4em;

  /* and let's turn the square into a circle */
  border-radius: 100%;
}
```

Yes, we get a circle:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes)

## Backgrounds

When we talk about a fancy box, the core properties to handle that are [background-\* properties](../web-css/Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md). When you start fiddling with backgrounds it's like your CSS box is turned into a blank canvas you'll fill.

Before we jump to some practical examples, let's step back a bit as there are two things you should know about backgrounds.

- It's possible to set [several backgrounds](../web-css/Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md) on a single box. They are stacked on top of each other like layers.
- Backgrounds can be either solid colors or images: solid color always fills the whole surface but images can be scaled and positioned.

```html hidden
<div class="fancy">Hi! I want to be fancy.</div>
```

Okay, let's have fun with backgrounds:

```css
.fancy {
  padding: 1em;
  width: 100%;
  height: 200px;
  box-sizing: border-box;

  /* At the bottom of our background stack,
     let's have a misty grey solid color */
  background-color: #e4e4d9;

  /* We stack linear gradients on top of each
     other to create our color strip effect.
     As you will notice, color gradients are
     considered to be images and can be
     manipulated as such */
  background-image:
    linear-gradient(175deg, transparent 95%, #8da389 95%),
    linear-gradient(85deg, transparent 95%, #8da389 95%),
    linear-gradient(175deg, transparent 90%, #b4b07f 90%),
    linear-gradient(85deg, transparent 92%, #b4b07f 92%),
    linear-gradient(175deg, transparent 85%, #c5a68e 85%),
    linear-gradient(85deg, transparent 89%, #c5a68e 89%),
    linear-gradient(175deg, transparent 80%, #ba9499 80%),
    linear-gradient(85deg, transparent 86%, #ba9499 86%),
    linear-gradient(175deg, transparent 75%, #9f8fa4 75%),
    linear-gradient(85deg, transparent 83%, #9f8fa4 83%),
    linear-gradient(175deg, transparent 70%, #74a6ae 70%),
    linear-gradient(85deg, transparent 80%, #74a6ae 80%);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes)

> [!NOTE]
> Gradients can be used in some very creative ways. If you want to see some creative examples, take a look at [Lea Verou's CSS patterns](https://projects.verou.me/css3patterns/). If you want to learn more about gradients, feel free to get into [our dedicated article](../web-css/Web-CSS-Guides-Images-Using_gradients--8aabec735f.md).

## Pseudo-elements

When styling a single box, you could find yourself limited and could wish to have more boxes to create even more amazing styles. Most of the time, that leads to polluting the DOM by adding extra HTML element for the unique purpose of style. Even if it is necessary, it's somewhat considered bad practice. One solution to avoid such pitfalls is to use [CSS pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md).

### A cloud

```html hidden
<div class="fancy">Hi! I want to be fancy.</div>
```

Let's have an example by turning our box into a cloud:

```css
.fancy {
  text-align: center;

  /* Same trick as previously used to make circles */
  box-sizing: border-box;
  width: 150px;
  height: 150px;
  padding: 80px 1em 0 1em;

  /* We make room for the "ears" of our cloud */
  margin: 0 100px;

  position: relative;

  background-color: #a4c9cf;

  /* Well, actually we are not making a full circle
     as we want the bottom of our cloud to be flat.
     Feel free to tweak this example to make a cloud
     that isn't flat at the bottom ;) */
  border-radius: 100% 100% 0 0;
}

/* Those are common style that apply to both our ::before
   and ::after pseudo elements. */
.fancy::before,
.fancy::after {
  /* This is required to be allowed to display the
     pseudo-elements, event if the value is an empty
     string */
  content: "";

  /* We position our pseudo-elements on the left and
     right sides of the box, but always at the bottom */
  position: absolute;
  bottom: 0;

  /* This makes sure our pseudo-elements will be below
     the box content whatever happens. */
  z-index: -1;

  background-color: #a4c9cf;
  border-radius: 100%;
}

.fancy::before {
  /* This is the size of the clouds left ear */
  width: 125px;
  height: 125px;

  /* We slightly move it to the left */
  left: -80px;

  /* To make sure that the bottom of the cloud
     remains flat, we must make the bottom right
     corner of the left ear square. */
  border-bottom-right-radius: 0;
}

.fancy::after {
  /* This is the size of the clouds left ear */
  width: 100px;
  height: 100px;

  /* We slightly move it to the right */
  right: -60px;

  /* To make sure that the bottom of the cloud
     remains flat, we must make the bottom left
     corner of the right ear square. */
  border-bottom-left-radius: 0;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes)

### Blockquote

A more practical example of using pseudo-elements is to build a nice formatting for HTML [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md) elements. So let's see an example with a slightly different HTML snippet (which provide us an opportunity to see how to also handle design localization):

```html
<blockquote>
  People who think they know everything are a great annoyance to those of us who
  do. <i>Isaac Asimov</i>
</blockquote>
<blockquote lang="fr">
  L'intelligence, c'est comme les parachutes, quand on n'en a pas, on s'écrase.
  <i>Pierre Desproges</i>
</blockquote>
```

So here comes our style:

```css
blockquote {
  min-height: 5em;
  padding: 1em 4em;
  font: 1em/150% sans-serif;
  position: relative;
  background-color: lightgoldenrodyellow;
}

blockquote::before,
blockquote::after {
  position: absolute;
  height: 3rem;
  font:
    6rem/100% "Georgia",
    serif;
}

blockquote::before {
  content: "“";
  top: 0.3rem;
  left: 0.9rem;
}

blockquote::after {
  content: "”";
  bottom: 0.3rem;
  right: 0.8rem;
}

blockquote:lang(fr)::before {
  content: "«";
  top: -1.5rem;
  left: 0.5rem;
}

blockquote:lang(fr)::after {
  content: "»";
  bottom: 2.6rem;
  right: 0.5rem;
}

blockquote i {
  display: block;
  font-size: 0.8em;
  margin-top: 1rem;
  text-align: right;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes)

## All together and more

So it's possible to create a wonderful effect when we mix all of this together. At some point, to accomplish such box embellishment is a matter of creativity, both in design and technical use of CSS properties. By doing such it's possible to create optical illusions that can bring your boxes alive like in this example:

```html hidden
<div class="fancy">Hi! I want to be fancy.</div>
```

Let's create some partial drop-shadow effects. The [box-shadow](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property allows us to create inner light and a flat drop shadow effect, but with some little extra work it becomes possible to create a more natural geometry by using a pseudo-element and the [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property, one of the three individual [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) properties.

```css
.fancy {
  position: relative;
  background-color: #ffffcc;
  padding: 2rem;
  text-align: center;
  max-width: 200px;
}

.fancy::before {
  content: "";

  position: absolute;
  z-index: -1;
  bottom: 15px;
  right: 5px;
  width: 50%;
  top: 80%;
  max-width: 200px;

  box-shadow: 0px 13px 10px black;
  rotate: 4deg;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Create_fancy_boxes)
