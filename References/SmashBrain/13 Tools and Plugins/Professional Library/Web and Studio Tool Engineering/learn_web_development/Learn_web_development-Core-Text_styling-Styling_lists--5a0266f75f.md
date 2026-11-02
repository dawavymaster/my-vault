---
title: MDN — Styling lists
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82c5a4c6bcbb35fe7ee62c4ca8d83848d620a67f23968f30a029609793f67466
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1600
---

# MDN — Styling lists

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [Lists](Learn_web_development-Core-Structuring_content-Lists--a495ee5743.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Backgrounds and borders](Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [What are browser developer tools?](Learn_web_development-Howto-Tools_and_setup-What_are_browser_deve--e83213743c.md) · [`background` CSS property](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/text_styling/styling_lists/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/text_styling/styling_lists/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Text_styling/Fundamentals](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

[Lists](Learn_web_development-Core-Structuring_content-Lists--a495ee5743.md) behave like any other text for the most part, but there are some CSS properties specific to lists that you need to know about, as well as some best practices to consider. This article explains all.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md"
          >Structuring content with HTML</a
        > and
        <a href="Learn_web_development-Core-Styling_basics--fe237d2fbc.md">CSS Styling basics</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>Spacing list items, for example with margin or line height.</li>
          <li>Using <code>list-style</code> properties.</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## A basic list example

Let's look at a basic list example. Throughout this article, we'll look at unordered, ordered, and description lists — all have styling features that are similar, as well as some that are particular to themselves.

The HTML for our list example looks like so:

```html live-sample___unstyled live-sample___initial-style live-sample___finished-style
<h2>Shopping (unordered) list</h2>

<p>
  Paragraph for reference, paragraph for reference, paragraph for reference,
  paragraph for reference, paragraph for reference, paragraph for reference.
</p>

<ul>
  <li>Hummus</li>
  <li>Pita</li>
  <li>Green salad</li>
  <li>Halloumi</li>
</ul>

<h2>Recipe (ordered) list</h2>

<p>
  Paragraph for reference, paragraph for reference, paragraph for reference,
  paragraph for reference, paragraph for reference, paragraph for reference.
</p>

<ol>
  <li>Toast pita, leave to cool, then slice down the edge.</li>
  <li>
    Fry the halloumi in a shallow, non-stick pan, until browned on both sides.
  </li>
  <li>Wash and chop the salad.</li>
  <li>Fill pita with salad, hummus, and fried halloumi.</li>
</ol>

<h2>Ingredient description list</h2>

<p>
  Paragraph for reference, paragraph for reference, paragraph for reference,
  paragraph for reference, paragraph for reference, paragraph for reference.
</p>

<dl>
  <dt>Hummus</dt>
  <dd>
    A thick dip/sauce generally made from chick peas blended with tahini, lemon
    juice, salt, garlic, and other ingredients.
  </dd>
  <dt>Pita</dt>
  <dd>A soft, slightly leavened flatbread.</dd>
  <dt>Halloumi</dt>
  <dd>
    A semi-hard, unripened, brined cheese with a higher-than-usual melting
    point, usually made from goat/sheep milk.
  </dd>
  <dt>Green salad</dt>
  <dd>That green healthy stuff that many of us just use to garnish kebabs.</dd>
</dl>
```

Without any styling, this renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

Investigate these list elements using your [browser developer tools](Learn_web_development-Howto-Tools_and_setup-What_are_browser_deve--e83213743c.md); you'll notice a couple of styling defaults:

- The [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) and [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) elements have a top and bottom [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of `16px` (`1em`) and a [padding-left](../web-css/Web-CSS-Reference-Properties-padding-left--372154fb8f.md) of `40px` (`2.5em`). If the directionality attribute [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) is set to right-to-left (`rtl`) for `ul` and `ol` elements, in that case [padding-right](../web-css/Web-CSS-Reference-Properties-padding-right--b9df97082f.md) comes into effect and its default value is `40px` (`2.5em`).
- The list items ([li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements) have no set defaults for spacing.
- The [dl](../web-html/Web-HTML-Reference-Elements-dl--762f20a7df.md) element has a top and bottom [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of `16px` (`1em`), but no padding set.
- The [dd](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements have [margin-left](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) of `40px` (`2.5em`).
- The [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements we've included for reference have a top and bottom [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of `16px` (`1em`) — the same as the different list types.

## Handling list spacing

When styling lists, you need to adjust their styles so they keep the same vertical spacing as their surrounding elements (such as paragraphs and images; sometimes called vertical rhythm), and the same horizontal spacing as each other. Some typical CSS styling and spacing text might look like this:

```css live-sample___initial-style live-sample___list-style-type live-sample___list-style-position live-sample___custom-bullets live-sample___finished-style
/* General styles */

html {
  font-family: "Helvetica", "Arial", sans-serif;
  font-size: 10px;
}

h2 {
  font-size: 2rem;
}

ul,
ol,
dl,
p {
  font-size: 1.5rem;
}

li,
p {
  line-height: 1.5;
}

/* Description list styles */

dd,
dt {
  line-height: 1.5;
}

dt {
  font-weight: bold;
}
```

- The first rule sets a sitewide font and a baseline font size of 10px. These are inherited by everything on the page.
- Rules 2 and 3 set relative font sizes for the headings, different list types (the children of the list elements inherit these), and paragraphs. This means that each paragraph and list will have the same font size and top and bottom spacing, helping to keep the vertical rhythm consistent.
- Rule 4 sets the same [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) on the paragraphs and list items — so the paragraphs and each individual list item will have the same spacing between lines. This will also help to keep the vertical rhythm consistent.
- Rules 5 and 6 apply to the description list. We set the same `line-height` on the description list terms and descriptions as we did with the paragraphs and list items. Again, consistency is good! We also make the description terms have bold font, so they visually stand out easier.

When applied to our HTML shown earlier, out code renders like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

## List-specific styles

Now that we've looked at general spacing techniques for lists, let's explore some list-specific properties. There are three properties you should know about to start with, which can be set on [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) or [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) elements:

- [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md): Sets the type of bullets to use for the list, for example, square or circle bullets for an unordered list, or numbers, letters, or roman numerals for an ordered list.
- [list-style-position](../web-css/Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md): Sets whether the bullets, at the start of each item, appear inside or outside the lists.
- [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md): Allows you to use a custom image for the bullet, rather than a basic square or circle.

### Bullet styles

As mentioned above, the [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property allows you to set what type of bullet to use for the bullet points. In our example, we've set the ordered list to use uppercase roman numerals with:

```html hidden live-sample___list-style-type live-sample___list-style-position
<ol>
  <li>Toast pita, leave to cool, then slice down the edge.</li>
  <li>
    Fry the halloumi in a shallow, non-stick pan, until browned on both sides.
  </li>
  <li>Wash and chop the salad.</li>
  <li>Fill pita with salad, hummus, and fried halloumi.</li>
</ol>
```

```css live-sample___list-style-type
ol {
  list-style-type: upper-roman;
}
```

This gives us the following look:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

You can find a lot more options by checking out the [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) reference page.

### Bullet position

The [list-style-position](../web-css/Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md) property sets whether the bullets appear inside the list items, or outside them before the start of each item. The default value is `outside`, which causes the bullets to sit outside the list items, as seen above.

If you set the value to `inside`, the bullets will sit inside the lines:

```css live-sample___list-style-position live-sample___finished-style
ol {
  list-style-type: upper-roman;
  list-style-position: inside;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

### Using a custom bullet image

The [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md) property allows you to use a custom image for your bullet. The syntax looks like so:

```css
ul {
  list-style-image: url("https://mdn.github.io/shared-assets/images/examples/star-shape.png");
}
```

However, this property is a bit limited in terms of controlling the position, size, etc. of the bullets. You are better off using the [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) family of properties, which you learned about in our previous [Backgrounds and borders](Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) lesson.

In our finished example, we have styled the unordered list like so:

```html hidden live-sample___custom-bullets
<ul>
  <li>Hummus</li>
  <li>Pita</li>
  <li>Green salad</li>
  <li>Halloumi</li>
</ul>
```

```css live-sample___custom-bullets live-sample___finished-style
ul {
  padding-left: 2rem;
  list-style-type: none;
}

ul li {
  padding-left: 2rem;
  background-image: url("https://mdn.github.io/shared-assets/images/examples/star-shape.png");
  background-position: 0 0;
  background-size: 1.6rem 1.6rem;
  background-repeat: no-repeat;
}
```

Here we've done the following:

- Set the [padding-left](../web-css/Web-CSS-Reference-Properties-padding-left--372154fb8f.md) of the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) down from the default `40px` to `20px`, then set the same amount on the list items. This is so that, overall, the list items are still lined up with the ordered list items and the description list descriptions, but the list items have some padding for the background images to sit inside. If we didn't do this, the background images would overlap with the list item text, which would look messy.
- Set the [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) to `none`, so that no bullet appears by default. We're going to use [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) properties to handle the bullets instead.
- Inserted a bullet onto each unordered list item. The relevant properties are as follows:
  - [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md): This references the path to the image file you want to use as the bullet.
  - [background-position](../web-css/Web-CSS-Reference-Properties-background-position--996f99cb33.md): This defines where in the background of the selected element the image will appear — in this case we are saying `0 0`, which means the bullet will appear in the very top left of each list item.
  - [background-size](../web-css/Web-CSS-Reference-Properties-background-size--f011659a8f.md): This sets the size of the background image. We ideally want the bullets to be the same size as the list items (or very slightly smaller or larger). We are using a size of `1.6rem` (`16px`), which fits very nicely with the `20px` padding we've allowed for the bullet to sit inside — 16px plus 4px of space between the bullet and the list item text works well.
  - [background-repeat](../web-css/Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md): By default, background images repeat until they fill up the available background space. We only want one copy of the image inserted in each case, so we set this to a value of `no-repeat`.

This gives us the following result:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

### list-style shorthand

The three properties mentioned above can all be set using a single shorthand property, [list-style](../web-css/Web-CSS-Reference-Properties-list-style--6a9651798c.md). For example, the following CSS:

```css
ul {
  list-style-type: square;
  list-style-image: url("example.png");
  list-style-position: inside;
}
```

Could be replaced by this:

```css
ul {
  list-style: square url("example.png") inside;
}
```

The values can be listed in any order, and you can use one, two, or all three (the default values used for the properties that are not included are `disc`, `none`, and `outside`). If both a `type` and an `image` are specified, the type is used as a fallback if the image can't be loaded for some reason.

## Complete example

In the last few sections, we showed you the effects of some isolated list features. When we apply them all to our initial HTML listing, the result is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

## Controlling list counting

Sometimes you might want to count differently on an ordered list — e.g., starting from a number other than 1, or counting backwards, or counting in steps of more than 1. HTML and CSS have some tools to help you here.

### start

The [`start`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) attribute allows you to start the list counting from a number other than 1. The following example:

```html live-sample___counting-control
<ol start="4">
  <li>Toast pita, leave to cool, then slice down the edge.</li>
  <li>
    Fry the halloumi in a shallow, non-stick pan, until browned on both sides.
  </li>
  <li>Wash and chop the salad.</li>
  <li>Fill pita with salad, hummus, and fried halloumi.</li>
</ol>
```

Gives you this output:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

### reversed

The [`reversed`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) attribute will start the list counting down instead of up. The following example:

```html live-sample___counting-control-reversed
<ol start="4" reversed>
  <li>Toast pita, leave to cool, then slice down the edge.</li>
  <li>
    Fry the halloumi in a shallow, non-stick pan, until browned on both sides.
  </li>
  <li>Wash and chop the salad.</li>
  <li>Fill pita with salad, hummus, and fried halloumi.</li>
</ol>
```

Gives you this output:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

> [!NOTE]
> If there are more list items in a reversed list than the value of the `start` attribute, the count will continue to zero and then into negative values.

### value

The [`value`](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) attribute allows you to set your list items to specific numerical values. The following example:

```html counting-control-values
<ol>
  <li value="2">Toast pita, leave to cool, then slice down the edge.</li>
  <li value="4">
    Fry the halloumi in a shallow, non-stick pan, until browned on both sides.
  </li>
  <li value="6">Wash and chop the salad.</li>
  <li value="8">Fill pita with salad, hummus, and fried halloumi.</li>
</ol>
```

Gives you this output:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

> [!NOTE]
> Even if you are using a non-number [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md), you still need to use the equivalent numerical values in the `value` attribute.

## Your turn: Styling a nested list

It is time for you to complete another task. This time we want you to take what you've learned above and have a go at styling a nested list.

1. Click **"Play"** in the code block below to edit the example in the MDN Playground.
2. Style the unordered list with square bullets.
3. Give the unordered list items and the ordered list items a `line-height` of `1.5` of their `font-size`.
4. Set the ordered list to have lower alphabetical bullets.
5. Feel free to play with the list example as much as you like, experimenting with bullet types, spacing, or whatever else you fancy using.

If you make a mistake, you can clear your work using the _Reset_ button in the MDN Playground. If you get really stuck, you can view the solution below the example output.

```html live-sample___styling_lists
<ul>
  <li>First, light the candle.</li>
  <li>Next, open the box.</li>
  <li>
    Finally, place the three magic items in the box, in this exact order, to
    complete the spell:
    <ol>
      <li>The book of spells</li>
      <li>The shiny rod</li>
      <li>The goblin statue</li>
    </ol>
  </li>
</ul>
```

```css live-sample___styling_lists

```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)

<details>
<summary>Click here to show the solution</summary>

Your finished CSS should look something like this:

```css
ul {
  list-style-type: square;
}

li {
  line-height: 1.5;
}

ol {
  list-style-type: lower-alpha;
}
```

</details>

## Summary

Lists are relatively easy to get the hang of styling once you know a few associated basic principles and specific properties. In the next article, we'll move on to link styling techniques.

[MDN PreviousMenuNext — Learn_web_development/Core/Text_styling/Fundamentals](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists)
