---
title: MDN — Shorthand properties
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71c6ec1322a2ffa30431333946c63949b27190562f40e2cb217d9c24b437232f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1244
---

# MDN — Shorthand properties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cascade layers](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md) · [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascade/shorthand_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascade/shorthand_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**_Shorthand properties_** are CSS properties that let you set the values of multiple other CSS properties in one declaration. Using a shorthand property, you can write more concise (and often more readable) style sheets, saving time and energy.

The CSS specification defines shorthand properties to group the definition of common properties acting on the same theme. For example, the CSS [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) property is a shorthand property that's able to define the values of [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md), and [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md).

## Tricky edge cases

There are a few edge cases to keep in mind when using shorthand properties.

### Omitting properties

A value which is not specified is set to a default value defined by the shorthand,
which may differ from the property's initial value.

That means that it **overrides** previously set values.
For example:

```css
p {
  background-color: red;
  background: url("images/bg.gif") no-repeat left top;
}
```

This will not set the color of the background to `red` but to the default value for [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), which is `transparent`.

Only the individual properties values can inherit. As missing values are replaced by their initial value, it is impossible to allow inheritance of individual properties by omitting them. The keyword `inherit` can be applied to a property, but only as a whole, not as a keyword for one value or another. That means that the only way to make some specific value to be inherited is to use the longhand property with the keyword `inherit`.

### Ordering properties

Shorthand properties try not to force a specific order for the values of the properties they replace. This works well when these properties use values of different types, as the order has no importance, but this does not work as easily when several properties can have identical values.

Two important cases here are:

- Properties related to the sides of the box, like [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md), [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) or [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md)
- Properties related to the corners of the box, like [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)

#### Sides of the box

Shorthands handling properties related to the sides of the box, like [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md), [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) or [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), always use a consistent 1-to-4-value syntax representing those sides:

- **1-value syntax:** `border-width: 1em` — A single value represents all sides: [Source image: Box edges with one-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/border1.png)

- **2-value syntax:** `border-width: 1em 2em` — The first value represents the top and bottom sides, and the second value represents the left and right sides: [Source image: Box edges with two-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/border2.png)

- **3-value syntax:** `border-width: 1em 2em 3em` — The first value represents the top side, the second value represents the left and right sides, and the third value represents the bottom side: [Source image: Box edges with three-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/border3.png)

- **4-value syntax:** `border-width: 1em 2em 3em 4em` — The four values represent the top, the right, the bottom, and the left sides, respectively, always in that order; that is, clock-wise starting at the top: [Source image: Box edges with four-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/border4.png) The initial letter of Top-Right-Bottom-Left matches the order of the consonant of the word _trouble_: TRBL. You can also remember it as the order that the hands would rotate on a clock: `1em` starts in the 12 o'clock position, then `2em` in the 3 o'clock position, then `3em` in the 6 o'clock position, and `4em` in the 9 o'clock position.

#### Corners of the box

Similarly, shorthands handling properties related to the corners of the box, like [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md), always use a consistent 1-to-4-value syntax representing those corners:

- **1-value syntax:** `border-radius: 1em` — A single value represents all corners: [Source image: Box corners with one-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/corner1.png)

- **2-value syntax:** `border-radius: 1em 2em` — The first value represents the top-left and bottom-right corners, and the second value represents the top-right and bottom-left corners: [Source image: Box corners with two-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/corner2.png)

- **3-value syntax:** `border-radius: 1em 2em 3em` — The first value represents the top-left corner, the second value represents the top-right and bottom-left corners, and the third value represents the bottom-right corner: [Source image: Box corners with three-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/corner3.png)

- **4-value syntax:** `border-radius: 1em 2em 3em 4em` — The four values represent the top-left, top-right, bottom-right, and bottom-left corners respectively, always in that order; that is, clock-wise starting at the top-left: [Source image: Box corners with four-value syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Shorthand_properties/corner4.png)

## Background properties

Consider a background with the following properties

```css
background-color: black;
background-image: url("images/bg.gif");
background-repeat: no-repeat;
background-position: left top;
```

These four declarations can be shortened to just one:

```css
background: black url("images/bg.gif") no-repeat left top;
```

(The shorthand form is actually the equivalent of the longhand properties above plus `background-attachment: scroll` and, in CSS3, some additional properties.)

See [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) for more detailed information, including CSS3 properties.

## Font properties

Consider the following declarations:

```css
font-style: italic;
font-weight: bold;
font-size: 0.8em;
line-height: 1.2;
font-family: "Arial", sans-serif;
```

These 5 statements can be shortened to the following:

```css
font:
  italic bold 0.8em/1.2 "Arial",
  sans-serif;
```

This shorthand declaration is actually equivalent to the longhand declarations above plus `font-variant: normal`, `font-size-adjust: none`, and `font-stretch: normal`.

## Border properties

With borders, the width, color, and style can be simplified into one declaration. For example, consider the following CSS:

```css
border-width: 1px;
border-style: solid;
border-color: black;
```

It can be simplified as:

```css
border: 1px solid black;
```

## Margin and padding properties

Shorthand versions of margin and padding values work similarly; the margin property allows for shorthand values to be specified using one, two, three, or four values. Consider the following CSS declarations:

```css
margin-top: 10px;
margin-right: 5px;
margin-bottom: 10px;
margin-left: 5px;
```

They are the same as the following declaration using the four value shorthand. Note that the values are in clockwise order, beginning at the top: top, right, bottom, then left (TRBL, the consonants in "trouble").

```css
margin: 10px 5px 10px 5px;
```

Margin shorthand rules for one, two, three and four value declarations are:

- When **one** value is specified, it applies the same margin to **all four sides**.
- When **two** values are specified, the first margin applies to the **top and bottom**, the second to the **left and right**.
- When **three** values are specified, the first margin applies to the **top**, the second to the **left and right**, the third to the **bottom**.
- When **four** values are specified, the margins apply to the **top**, **right**, **bottom**, and **left** in that order (clockwise).

## Position properties

With position, the shorthand versions of top, right, bottom and left can be simplified into one declaration. For example, consider the following CSS:

```css
top: 0;
right: 20px;
bottom: 0;
left: 20px;
```

It can be simplified as:

```css
inset: 0 20px 0 20px;
```

Just like margins and paddings, the inset values are ordered clockwise - top, right, bottom, then left (TRBL).

## The universal shorthand property

CSS provides a universal shorthand property, [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md), which applies its value to every property in the document. Its purpose is to change the properties' inheritance model.

See [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) or [Introducing the CSS Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) for more information about how inheritance works in CSS.

## Shorthand properties

- [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md)
- [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)
- [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md)
- [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md)
- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)
- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
- [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md)
- [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)
- [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md)
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)
- [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md)
- [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md)
- [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md)
- [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md)
- [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)
- [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md)
- [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
- [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md)
- [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md)
- [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md)
- [contain-intrinsic-size](Web-CSS-Reference-Properties-contain-intrinsic-size--9d91c5e652.md)
- [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md)
- [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
- [flex-flow](Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md)
- [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md)
- [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md)
- [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)
- [grid](Web-CSS-Reference-Properties-grid--92e48df561.md)
- [grid-area](Web-CSS-Reference-Properties-grid-area--189e2de461.md)
- [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md)
- [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md)
- [grid-template](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)
- [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline)
- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md)
- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)
- [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)
- [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)
- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md)
- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [offset](Web-CSS-Reference-Properties-offset--10af38a227.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)
- [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md)
- [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md)
- [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md)
- [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md)
- [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)
- [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)
- [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md)
- [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md)
- [scroll-margin-block](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-block)
- [scroll-margin-inline](Web-CSS-Reference-Properties-scroll-margin-inline--e4c98888f6.md)
- [scroll-padding](Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md)
- [scroll-padding-block](Web-CSS-Reference-Properties-scroll-padding-block--a215780aa5.md)
- [scroll-padding-inline](Web-CSS-Reference-Properties-scroll-padding-inline--a24ed8044a.md)
- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md)
- [text-box](Web-CSS-Reference-Properties-text-box--d5b41919c1.md)
- [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md)
- [text-emphasis](Web-CSS-Reference-Properties-text-emphasis--bc3ba8132d.md)
- [text-wrap](Web-CSS-Reference-Properties-text-wrap--90eeea27c1.md)
- [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md)
- [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md)
- [-webkit-text-stroke](https://developer.mozilla.org/en-US/docs/Web/CSS/-webkit-text-stroke)
- [-webkit-border-before](https://developer.mozilla.org/en-US/docs/Web/CSS/-webkit-border-before)
- [-webkit-mask-box-image](https://developer.mozilla.org/en-US/docs/Web/CSS/-webkit-mask-box-image)

## See also

- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
- [Introduction to CSS syntax: declarations, rulesets, and statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
- [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
- [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Learn: Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)
- [Learn: Cascade layers](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md)
- [Visual formatting models](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
- Values: [initial](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [computed](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [used](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), and [actual](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
