---
title: MDN — CSS selectors and combinators
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selectors_and_combinators
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 565085eeed58ba59c733e8b3ad21559ae2fbfec5cacfd6b1b96fba4e88f8dafb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1564
---

# MDN — CSS selectors and combinators

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) · [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selectors_and_combinators) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/selectors_and_combinators/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/selectors_and_combinators/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `['https://drafts.csswg.org/selectors/', 'https://drafts.csswg.org/css-pseudo/']`

## Reference text

CSS selectors are used to define a pattern of the elements that you want to select for applying a set of CSS rules on the selected elements. Combinators define the relationship between the selectors. Using various selectors and combinators, you can precisely select and style the desired elements based on their type, attributes, state, or relationship to other elements.

## Types of selectors

There are over 80 selectors and combinators. CSS selectors can be grouped into the following categories based on the type of elements they can select.

### Basic selectors

The [type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) selects all elements that have the given node name. For example, `div` will select all [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements and `input` will match any [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element. The [universal selector](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md), denoted with an asterisk (`*`), is a special type selector that selects all elements.

The [class selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors) selects all elements that have the given `class` attribute denoted by the class name prefixed with a period (`.`). For example, `.index` will match any element that has `class="index"`. The [ID selector](Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md) selects an element based on the value of its `id` attribute. The selector is the `id` prefixed with a "number sign" (U+0023, `#`). For example, `#toc` will match the element that has `id="toc"`. Both [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) and [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) are global attributes. There should be only one element with a given `id` in a document; but if there is more than one, the ID selector will match all the elements with that `id`.

When combining a type or universal selector with a class or id selector to create a [compound selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md), the type or universal selector must precede the class or id.

#### CSS

In this example, we declare four [simple selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) and one [compound selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) using the four basic selector types, as described above.

```css
* {
  font-style: italic;
}
p {
  color: red;
}
.myClass {
  text-decoration: underline;
}
#myId {
  font-family: monospace;
}
p.myClass#myId {
  font-size: 1.5rem;
}
```

#### HTML

```html
<p class="myClass" id="myId">I match everything.</p>
<p>I match the universal and type selectors only.</p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selectors_and_combinators)

## Combinators

Using CSS combinators, we can combine selectors to select DOM nodes based on their relationship to other elements within the document node tree. This combining of selectors with combinators creates [complex selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md).

### Descendant combinator

The [descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator), denoted with one or more spaces, selects nodes that are descendants of the first element. For example, `div span` will match all [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements that are inside a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

### Child combinator

The [child combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Child_combinator) is more specific than the descendant combinator. Denoted with the greater than character (`>`), the child combinator selects nodes that are direct children of the first element. Comparing with our previous example, `div > span` will match only the [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements that are direct children of a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

### Subsequent-sibling combinator

In addition to descendant selectors, CSS also enables selecting elements based on their siblings. The [subsequent-sibling combinator](Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md), denoted with a tilde (`~`), selects siblings. Given `A ~ B`, all elements matching `B` will be selected if they are preceded by `A`, provided both `A` and `B` share the same parent. For example, `h2 ~ p` will match all [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements that follow an [h2](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), immediately or not.

### Next-sibling combinator

The [next-sibling combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Next-sibling_combinator), denoted by the plus symbol (`+`), is similar to the subsequent-sibling. However, given `A + B`, it only matches `B` if `B` is immediately preceded by `A`, with both sharing the same parent. Amending our previous example, `h2 + p` will match only the single `<p>` element that _immediately_ follows an `<h2>` element.

### Column combinator

There is also a [column combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Column_combinator), denoted by two pipe characters (`||`), which, when supported, selects nodes that belong to a column. For example, `col || td` will match all [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements that belong to the scope of the [col](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md).

### Namespace separator

The [namespace separator](Web-CSS-Reference-Selectors-Namespace_separator--b415ade90d.md) is another combinator that is generally used in conjunction with the [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) at-rule. This combinator is denoted by a single pipe character (`|`). It enables limiting [type selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) and the [universal selector](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md) to a specific namespace. For example, by defining a namespace such as `@namespace SVG url('http://www.w3.org/2000/svg');`, you can include selectors that target elements nested in an SVG namespace only. Declaring `SVG|a` would match links within SVGs and not those in the rest of the document. Namespacing can be useful to target MathML, SVG, or other XML-based content within your HTML.

#### CSS

In this example, we declare five [relative selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) using [simple selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) combined with combinators.

```css
h2 + p ~ p {
  font-style: italic;
}
h2 + p + p {
  color: red;
}
.myClass + p {
  text-decoration: underline;
}
#myId > .myClass {
  outline: 3px dashed red;
}
* > p {
  font-size: 1.1rem;
}
```

#### HTML

```html
<h2 class="myClass" id="myId">
  No selectors match. <span class="myClass">This span has an outline</span> as
  it is both myClass and a child of #myId.
</h2>
<p>The first paragraph is underlined. All the paragraphs are 1.1rem.</p>
<p>
  The second paragraph is red. This and the following paragraphs are italic.
</p>
<p>The third paragraph is NOT red. It is italic and 1.1rem.</p>
<p class="myClass">
  Does not have an outline; this is a sibling of H2, not a child. It is italic
  and 1.1rem.
</p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selectors_and_combinators)

### Creating complex selectors with CSS nesting

The above complex selectors can also be defined using simple selectors, combinators, and [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md), with or without the [`&` nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md).

#### CSS

In this example, we replicate the same five relative selectors using simple selectors combined with combinators, but this time with CSS nesting.

```css
h2 {
  & + p {
    & ~ p {
      font-style: italic;
    }
    & + p {
      color: red;
    }
  }
}
.myClass {
  & + p {
    text-decoration: underline;
  }
}
#myId {
  & > .myClass {
    outline: 3px dashed red;
  }
}
* {
  & > p {
    font-size: 1.1rem;
  }
}
```

#### HTML

```html
<h2 class="myClass" id="myId">
  No selectors match. <span class="myClass">This span has an outline</span> as
  it is both myClass and a child of #myId.
</h2>
<p>The first paragraph is underlined. All the paragraphs are 1.1rem.</p>
<p>
  The second paragraph is red. This and the following paragraphs are italic.
</p>
<p>The third paragraph is NOT red. It is italic and 1.1rem.</p>
<p class="myClass">
  Does not have an outline; this is a sibling of H2, not a child. It is italic
  and 1.1rem.
</p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selectors_and_combinators)

## Attribute selectors

[Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) select all elements that, depending on how the selector is written, either have the given attribute or have the given attribute with a substring value match.
For example, `[type]` will match all elements that have the `type` attribute set (to any value), and `[type="submit"]` will match `<input type="submit">` and `<button type="submit">`, or any element with `type="submit"` set, even though this attribute-value pair is only supported on [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements. The match is case-insensitive.

The case sensitivity of the attribute depends on the language. Generally, in HTML, if an attribute is [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md), the value in the selector is case-insensitive, even if the value is not one of the enumerated values or if the attribute is not a valid value for the element on which it is set. For non-enumerated attributes, like `class`, `id`, or any `data-*` attribute, or for non-HTML attributes, like `role` or `aria-*` attributes, the value match is case-sensitive; the match can be made case-insensitive with a case-insensitive modifier (`i`).

## Pseudo-class selectors

The [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module defines over 60 [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md). Pseudo-classes are [simple selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md), prefixed with a colon (`:`), that allow the selection of elements based on state information that is not contained in the document tree. [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) can be used to style an element based on its _state_.
For example, the [:target](Web-CSS-Reference-Selectors--target--9ceee0e87b.md) simple selector targets element of a URL containing a fragment identifier, and the [`a:visited`](Web-CSS-Reference-Selectors--visited--df4170ec5a.md) [compound selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) matches all [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements that have been visited by a user.

The pseudo-classes can be categorized as [element display state](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [input](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [linguistic](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [location](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [resource state](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [time-dimensional](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [tree-structural](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [user action](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), and [functional](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md).

Multiple pseudo-classes can be combined to create [compound selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md). When combining a pseudo-class into a compound selector with a type or universal selector, the pseudo-class must follow the type selector or universal selector, if present.

## Pseudo-element selectors

Not all CSS selectors are defined in the [CSS selectors module](Web-CSS--2f6ea8623d.md). CSS pseudo-element selectors are defined in the [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module.

CSS [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), prefixed with two colons (`::`), represent entities that are not included in HTML. For example, the simple [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) selector selects list item bullets, and the compound selector [`p::first-line`](Web-CSS-Reference-Selectors--first-line--ac44483be4.md) matches the first line of all [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selectors_and_combinators)

See the [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) and [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) specification tables for details on those.

## See also

- [Selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md)
- [CSS selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [CSS nesting module](Web-CSS-Guides-Nesting--06bde183d7.md)
