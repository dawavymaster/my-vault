---
title: MDN — Textual data types
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Textual_data_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64bead2f9cc62e4dfe1656df5ca7f0023d33be4ec965b441f5527dab5f5d3cf4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 647
---

# MDN — Textual data types

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) · [Numeric data types](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) · [`@layer` CSS at-rule](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Textual_data_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/textual_data_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/textual_data_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Every CSS declaration consists of a property/value pair. The value can include various data types depending on the property, such as a single keyword, integer, function, or a combination of different types; some values have units, while others do not. This guide provides an overview of the textual data types. Refer to the page for each value type for more detailed information.

Text data types are either [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md), a quoted series of characters, an [&lt;ident&gt;](Web-CSS-Reference-Values-ident--c6a2a30b4d.md), a "CSS Identifier" which is an unquoted string, or an optionally quoted [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md). A `<string>` is quoted with either single or double quotes. CSS identifiers, listed in the specifications as `<ident>` or [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), must be unquoted.

In CSS specifications, values that can be defined by the web developer — such as keyframe animation names, font-family names, or grid areas — are listed as a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md), or both.

When both quoted and unquoted user-defined text values are permitted, the specification will list `<custom-ident> | <string>`, meaning quotes are optional, such as is the case with [keyframe animation names]:

```css
@keyframes validIdent {
  /* keyframes go here */
}
@keyframes 'validString' {
  /* keyframes go here */
}
```

Some text values are not valid if encompassed in quotes. For example, the value of [grid-area](Web-CSS-Reference-Properties-grid-area--189e2de461.md) can be a `<custom-ident>`, so if we had a grid area named `content` we would use it without quotes:

```css
.item {
  grid-area: content;
}
```

In comparison, a data type that is a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md), such as a string value of the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property, must be quoted:

```css
.item::after {
  content: "This is my content.";
}
```

While you can generally create any name you want, including using emojis, the identifier can't be `none`, `unset`, `initial`, or `inherit`, start with a digit or two dashes, and generally you don't want it to be any other pre-defined CSS keyword. See the [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) and [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) reference pages for more details.

## Pre-defined keyword values

Pre-defined keywords are text values defined by the specification for that property. These keywords are also CSS identifiers, and are therefore used without quotes.

When viewing CSS property value syntax in a CSS specification or the MDN property page, allowable keywords will be listed in the following form. The following [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are the pre-defined keyword values allowed for [float](Web-CSS-Reference-Properties-float--aff2662e61.md).

```plain
left | right | none | inline-start | inline-end
```

Such values are used without quotes:

```css
.box {
  float: left;
}
```

## CSS-wide keywords

In addition to the pre-defined keywords that are part of the specification for a property, all CSS properties accept the CSS-wide, or "global", property values [initial](Web-CSS-Reference-Values-initial--d348bd4396.md), [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), [unset](Web-CSS-Reference-Values-unset--e193069961.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), and [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md), which explicitly specify defaulting behaviors.

- [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
  - : Represents the value specified as the property's initial value.
- [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
  - : Represents the computed value of the property on the element's parent, provided it is inherited.
- [unset](Web-CSS-Reference-Values-unset--e193069961.md)
  - : Acts as either `inherit` or `initial`, depending on whether the property is inherited or not.
- [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
  - : Resets the property to its inherited value if it inherits from its parent or to the default value established by the user agent's stylesheet (or by user styles if any exist).
- [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
  - : Rolls back the value of a property in a [cascade layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md) to the value of the property in a CSS rule matching the element in a previous cascade layer. The value of the property with this keyword is recalculated as if no rules were specified on the target element in the current cascade layer.

## URLs

A [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) type uses functional notation, which accepts a `<string>` that is a URL. This may be an absolute URL or a relative URL. For example, if you wanted to include a background image, you might use either of the following:

```css
.box {
  background-image: url("images/my-background.png");
}

.box {
  background-image: url("https://www.exammple.com/images/my-background.png");
}
```

The parameter for `url()` can be either quoted or unquoted. If unquoted, it is parsed as a `<url-token>`, which has extra requirements including escaping certain characters. See [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) for more information.

## See also

- [Numeric data types](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)
- [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- [Learn: Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
- [CSS cascade and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
