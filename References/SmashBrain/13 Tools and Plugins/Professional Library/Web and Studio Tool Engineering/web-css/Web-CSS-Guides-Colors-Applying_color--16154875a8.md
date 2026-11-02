---
title: MDN — Applying color to HTML elements using CSS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Applying_color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 470187a2535c845b05affeb08bd72af3a36379d67a1e5f25de2e585236199086
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1934
---

# MDN — Applying color to HTML elements using CSS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Caret](../glossary/Glossary-Caret--6a74df7213.md) · [Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Fundamental text and font styling](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) · [Drawing graphics](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs-Drawing_graphic--b28ecda5fe.md) · [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Applying_color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/colors/applying_color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/colors/applying_color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

With [CSS](Web-CSS--2f6ea8623d.md), there are lots of ways to add color to your [HTML](../web-html/Web-HTML--861c0fcac6.md) [elements](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) to create the look you want. This guide is a primer introducing how CSS can be used to apply colors to HTML elements. This guide includes [lists of the CSS properties that set color in their values](#properties_that_can_have_color) and how to use colors both [in stylesheets](#specifying_colors_as_values_in_stylesheets) and [in other ways](#other_ways_to_use_color).

> [!NOTE]
> It is important to [use colors wisely](Web-CSS-Guides-Colors-Using_color_wisely--cefbe30807.md). Always select appropriate colors, ensuring the contrast between text and the background is sufficient to ensure legibility, and always keep the needs of people with differing visual capabilities in mind.

To learn more about CSS colors as a data type, see the [CSS `<color>` data type](Web-CSS-Reference-Values-color_value--d48afe8bad.md) reference and the [CSS color values guide](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md).

## Properties that can have color

At the element level, everything in HTML can have color applied to it. Let's look at the different items rendered on the page — such as text, borders, etc. We'll provide lists of the CSS properties that apply color to each.

At a fundamental level, the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property defines the foreground color of an HTML element's content and the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property defines the element's background color. These can be used on just about any element.

### Text

Whenever an element is rendered, these properties are used to determine the color of the text, its background, and any decorations on the text.

- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : The color to use when drawing the text and any [text decorations](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) (such as the addition of under- or overlines, strike-through lines, and so forth).

- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
  - : The text's background color.

- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
  - : Configures a shadow effect to apply to text. Among the options for the shadow is the shadow's base color (which is then blurred and blended with the background based on the other parameters). See [Text drop shadows](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) to learn more.

- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
  - : The default text decorations (such as underlines, strikethroughs, etc.) color is [`currentColor`](Web-CSS-Reference-Values-color_value--d48afe8bad.md). This keyword represents the current value of the `color` property. However, you can override that value and use a different color for them with the `text-decoration-color` property.

- [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color)
  - : The color to use when rendering emphasis symbols adjacent to each character in the text. This is used primarily when drawing text for East Asian languages.

- [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md)
  - : The color to use when drawing the [caret](../glossary/Glossary-Caret--6a74df7213.md) (sometimes referred to as the text input cursor) within the element. This is only useful in elements that are editable, such as [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) or elements whose HTML [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute is set to `true`.

### Boxes

Every element is a box with some sort of content, and has a background and a border in addition to whatever contents the box may have.

- [Borders](#borders_2)
  - : See the [Borders](#borders_2) section for a list of the CSS properties you can use to set the colors of a box's borders.

- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
  - : The background color to use in areas of the element that have no foreground content.

- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
  - : Configures inset shadow and drop shadow effects on the box. Among the options for each shadow is the shadow's base color (which is then blurred and blended with any background based on the other parameters).

- [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
  - : The color to use when drawing the line separating columns of text when using [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md).

- [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
  - : The color to use when drawing an outline around the outside of the element. This outline is different from the border in that it doesn't get space set aside for it in the document. Outlines do not participate in the [box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md), overlapping other content. Outlines are generally used as focus indicators, indicating which element currently has focus and will receive keyboard input events.

### Borders

Any element can have a border drawn around it. A basic element border is a line drawn around the edges of the element's content. See [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) to learn about the relationship between elements and their borders, and the article [Styling borders using CSS](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) to learn more about applying styles to borders.

You can use the [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) shorthand property, which lets you configure everything about the border in one shot (including non-color features of borders, such as its [width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) (solid, dashed, etc.), and so forth.

- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) shorthand
  - : Specifies a single color to use for every side of the element's border.

- [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color), [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color), [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color), and [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color)
  - : Lets you set the color of the corresponding side of the element's border.

- [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color) and [border-block-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-color)
  - : With these, you can set the color used to draw the borders which are closest to the start and end of the block the border surrounds. In a left-to-right writing mode (such as the way English is written), the block start border is the top edge and the block end is the bottom. This differs from the inline start and end, which are the left and right edges (corresponding to where each line of text in the box begins and ends).

- [border-inline-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-color) and [border-inline-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-color)
  - : These let you color the edges of the border closest to the beginning and the end of the start of lines of text within the box. Which side this is will vary depending on the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md) properties, which are typically (but not always) used to adjust text directionality based on the language being displayed. For example, if the box's text is being rendered right-to-left, then the `border-inline-start-color` is applied to the right side of the border.

## Specifying colors as values in stylesheets

Now that you know which [CSS properties let you apply color to elements](#properties_that_can_have_color), you can start adding colors to your websites. Let's look at some examples of using color within a [style sheet](https://developer.mozilla.org/en-US/docs/Glossary/style%20sheet). In this example, we use several previously mentioned properties, with the concept of applying colors in CSS being the same no matter the property.

Let's look at the result first, before going on to look at the code we need to create it:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Applying_color)

### HTML

The HTML responsible for creating the above example is shown here:

```html
<div class="wrapper">
  <div class="boxLeft">
    <p>This is the first box.</p>
  </div>
  <div class="boxRight">
    <p>This is the second box.</p>
  </div>
</div>
```

Here we have a wrapper [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) containing two child `<div>`s, each with a single child paragraph ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)). Each content `<div>` is given a different look and feel.

### CSS

Let's look at the CSS that creates the above result a piece at a time.

> [!NOTE]
> We are using multiple [different CSS color value types](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md) in this example to demonstrate their use. This is not recommended for production code. When writing CSS, use the most intuitive value type for you and your team.

```css
.wrapper {
  height: 110px;
  padding: 10px;
  display: flex;
  gap: 10px;
  text-align: center;
  font:
    28px "Marker Felt",
    "Zapfino",
    cursive;
  border: 6px solid mediumturquoise;
}

div {
  flex: 1;
}
```

The `.wrapper` class is used to assign styles to the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) that encloses all of our other content. This establishes the height of the container using [height](Web-CSS-Reference-Properties-height--40f535d07f.md), allowing the width of this block-level element to default to 100% of its parent. Setting the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex` and adding a `10px` [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) creates a flex container to lay out the children side by side with a gap between all the container's children. We use [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) to let the flex children grow to fill the container; it doesn't affect the flex container itself.

Of more interest to our discussion here is the use of the [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) property to establish a border around the outside edge of the element. This border is a solid line, 6 pixels wide, in the [named color](Web-CSS-Reference-Values-named-color--b3c5a26326.md) `mediumturquoise`.

Within our wrapper, we have a left box and a right box.

```css
.boxLeft {
  background-color: rgb(245 130 130);
  outline: 2px solid darkred;
}
```

The `.boxLeft` class, used to style the box on the left, sets up the color of the background and the outline:

- The box's background color is set by changing the value of the CSS [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property to `rgb(245 130 130)`, using the [rgb()](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) functional notation.
- An outline is defined for the box. Unlike the more commonly used [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md) doesn't affect layout at all; it draws over the top of whatever may happen to be outside the element's box instead of making room as `border` does. This outline is a solid, dark red line that's two pixels thick. Note the use of the `darkred` keyword when specifying the color.
- Notice that we're not explicitly setting the text color. That means the value of [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) will be inherited from the nearest containing element that defines it. By default, that's black.

```css
.boxRight {
  background-color: hwb(270deg 63% 13%);
  outline: 4px dashed #6e1478;
  color: hsl(0deg 95% 95%);
  text-decoration-line: underline;
  text-decoration-style: wavy;
  text-decoration-color: #8f8;
  text-decoration: underline wavy #8f8;
  text-shadow: 2px 2px 3px black;
}
```

> [!NOTE]
> We included the `text-decoration-*` styles separately because Safari doesn't support [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) as a shorthand property.

Finally, the `.boxRight` class sets several styles on the box that's drawn to the right. Then the following colors are established (using five different ways of declaring [color values](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md)):

- The `background-color` is set using [hwb()](Web-CSS-Reference-Values-color_value-hwb--244577e662.md) functional notation — `hwb(270deg 63% 13%)`. This is a medium purple color.
- The box's `outline` is used to specify that the box should be enclosed in a four-pixel thick dashed line whose color is a somewhat deeper purple using the six-digit [hex-color](Web-CSS-Reference-Values-hex-color--920ca3fa55.md) `#6e1478`.
- The foreground (text) color is specified by setting the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property using [hsl()](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) functional notation — `hsl(0deg 95% 95%)`. This is a very light pinkish color.
- We add a green wavy line under the text with the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand, along with the longhand component for browser compatibility. We used the 3-digit [hex-color](Web-CSS-Reference-Values-hex-color--920ca3fa55.md) `#8f8`, which is the equivalent of `#88ff88`.
- Finally, a bit of a shadow is added to the text using [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md). Its `color` parameter is set to `black`, a [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md) value.

We used five different color syntaxes to demonstrate what is possible. In the real world, you and your team will preferably pick a preferred color notation, with everyone working on a code base using the same color syntax.

## Other ways to use color

CSS isn't the only web technology that supports color. Other examples include:

- The HTML [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md)
  - : Lets you draw 2D bitmapped graphics in a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element. See our [Canvas tutorial](../web-api/Web-API-Canvas_API-Tutorial--f44d1b2d4a.md) to learn more.
- [SVG](../web-svg/Web-SVG--08f1599d21.md) (Scalable Vector Graphics)
  - : Lets you create images using commands that draw specific shapes, patterns, and lines. SVG commands are formatted as XML, and can be embedded directly into a web page or placed in the page using the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, just like any other type of image.
- [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md)
  - : The Web Graphics Library is an OpenGL ES-based API for drawing high-performance 2D and 3D graphics on the Web. See our [WebGL tutorial](../web-api/Web-API-WebGL_API-Tutorial--ff47e13056.md) to find out more. Also see [WebGPU](../web-api/Web-API-WebGPU_API--c9eb713b36.md), a successor to WebGL for modern GPUs.

> [!NOTE]
> A few now obsolete HTML attributes accepted colors as values, such as `bgcolor` and `vlink`. These attributes only accepted [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md) and three- or six-digit [hex-color](Web-CSS-Reference-Values-hex-color--920ca3fa55.md) values.

## See also

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- [CSS color values](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md) guide
- [Using color wisely](Web-CSS-Guides-Colors-Using_color_wisely--cefbe30807.md)
- [CSS color module](Web-CSS-Guides-Colors--d0bd84cf09.md)
- [Drawing graphics](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs-Drawing_graphic--b28ecda5fe.md)
