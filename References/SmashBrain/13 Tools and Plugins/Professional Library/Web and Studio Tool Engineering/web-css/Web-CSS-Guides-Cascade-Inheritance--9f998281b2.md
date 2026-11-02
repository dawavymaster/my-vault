---
title: MDN — Inheritance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f4b634cd40c93415589946863551973c983fe0190e7a4347860349dc368c4a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
---

# MDN — Inheritance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cascade layers](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md) · [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascade/inheritance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascade/inheritance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/css-cascade-5/#css-inheritance`

## Reference text

In CSS, **inheritance** controls what happens when no value is specified for a property on an element.

CSS properties can be categorized in two types:

- **inherited properties**, which by default are set to the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the parent element
- **non-inherited properties**, which by default are set to [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the property

Refer to [any CSS property](Web-CSS-Reference--80e800cf7b.md) definition to see whether a specific property inherits by default ("Inherited: yes") or not ("Inherited: no").

## Inherited properties

When no value for an **inherited property** has been specified on an element, the element gets the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of that property on its parent element. Only the root element of the document gets the [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) given in the property's summary.

A typical example of an inherited property is the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property. Consider the following style rules and the markup:

```css
p {
  color: green;
}
```

```html
<p>This paragraph has <em>emphasized text</em> in it.</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance)

The words "emphasized text" will appear green, since the `em` element has inherited the value of the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property from the `p` element. It does _not_ get the initial value of the property (which is the color that is used for the root element when the page specifies no color).

## Non-inherited properties

When no value for a **non-inherited property** has been specified on an element, the element gets the [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of that property (as specified in the property's summary).

A typical example of a non-inherited property is the [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) property. Consider the following style rules and the markup:

```css
p {
  border: medium solid;
}
```

```html
<p>This paragraph has <em>emphasized text</em> in it.</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance)

The words "emphasized text" will not have another border (since the initial value of [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) is `none`).

## Notes

The [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md) keyword allows authors to explicitly specify inheritance. It works on both inherited and non-inherited properties.

You can control inheritance for all properties at once using the [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) shorthand property, which applies its value to all properties. For example:

```css
p {
  all: revert;
  font-size: 200%;
  font-weight: bold;
}
```

This reverts the style of the paragraphs' [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) property to the user agent's default unless a user stylesheet exists, in which case that is used instead. Then it doubles the font size and applies a [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) of `"bold"`.

### Overriding inheritance, an example

Using our previous example with [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), if we explicitly set the inheritance with `inherit`, we get the following:

```css
p {
  border: medium solid;
}

em {
  border: inherit;
}
```

```html
<p>This paragraph has <em>emphasized text</em> in it.</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance)

We can see here another border around the word "emphasized text".

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance)

## See also

- CSS values for controlling inheritance: [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), [initial](Web-CSS-Reference-Values-initial--d348bd4396.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md), and [unset](Web-CSS-Reference-Values-unset--e193069961.md)
- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
- [CSS error handling](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)
- [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Learn: Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)
- [Learn: Cascade layers](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md)
- [Introduction to CSS syntax: declarations, rulesets, and statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
- [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
- Values: [initial](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [computed](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), [used](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), and [actual](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
