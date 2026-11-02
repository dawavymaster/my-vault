---
title: MDN — CSS reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7c3f6560fc57670ddd8f23903199fe6ee8a35a5ca33d9088f631ff4d330f032
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1025
---

# MDN — CSS reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Layout mode](../glossary/Glossary-Layout_mode--5b131dc781.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md) · [CSSRuleList](../web-api/Web-API-CSSRuleList--57b9f27c03.md) · [CSSStyleDeclaration](../web-api/Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleSheet: insertRule() method](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Use this **CSS reference** to browse an [alphabetical index](#index) of all of the standard [CSS](Web-CSS--2f6ea8623d.md) [properties](Web-CSS-Reference-Properties--f760a64d3d.md), [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), [data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md), [functional notations](Web-CSS-Reference-Values-Functions--3a99218b28.md) and [at-rules](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules). You can also browse [key CSS concepts](#concepts) and a list of [selectors organized by type](#selectors). Also included is a brief [DOM-CSS / CSSOM reference](#dom-css_cssom).

## Basic rule syntax

### Style rule syntax

```plain
style-rule ::=
    selectors-list {
      properties-list
    }
```

Where:

```plain
selectors-list ::=
    selector[:pseudo-class] [::pseudo-element]
    [, selectors-list]

properties-list ::=
    [property : value] [; properties-list]
```

See the index of [_selectors_](#selectors), [_pseudo-classes_](#pseudo), and _[pseudo-elements](#pseudo)_ below. The syntax for each specified _value_ depends on the data type defined for each specified _property_.

#### Style rule examples

```css
strong {
  color: red;
}

div.menu-bar li:hover > ul {
  display: block;
}
```

For a beginner-level introduction to the syntax of selectors, see our [guide on CSS Selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md). Be aware that any [syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) error in a rule definition invalidates the entire rule. Invalid rules are ignored by the browser. Note that CSS rule definitions are entirely (Unicode) [text-based](https://drafts.csswg.org/css-syntax/#intro), whereas DOM-CSS / CSSOM (the rule management system) is [object-based](https://drafts.csswg.org/cssom/#introduction).

### At-rule syntax

As the structure of at-rules varies widely, please see [At-rule](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules) to find the syntax of the specific one you want.

## Index

> [!NOTE]
> This index does not include SVG-exclusive presentation attributes, which can be used as CSS properties on [SVG](../web-svg/Web-SVG--08f1599d21.md) elements.

> [!NOTE]
> The property names in this index do **not** include the JavaScript names which do differ from the CSS standard names.

[MDN CSS_Ref](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference)

## Selectors

The following are the various [selectors](Web-CSS-Reference-Selectors--59b772d61c.md), which allow styles to be conditional based on various features of elements within the DOM.

### Basic selectors

**Basic selectors** are fundamental selectors; these are the most basic selectors that are frequently combined to create other, more complex selectors.

- [Universal selector](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md) `*`
- [Type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) `elementname`
- [Class selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors) `.classname`
- [ID selector](Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md) `#idname`
- [Attribute selector](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) `[attr=value]`

### Grouping selectors

- [Selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) `A, B`
  - : Specifies that both `A` and `B` elements are selected. This is a grouping method to select several matching elements.

### Combinators

Combinators are selectors that establish a relationship between two or more simple selectors, such as "`A` is a child of `B`" or "`A` is adjacent to `B`", creating a complex selector.

- [Next-sibling combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Next-sibling_combinator) `A + B`
  - : Specifies that the elements selected by both `A` and `B` have the same parent and that the element selected by `B` immediately follows the element selected by `A` horizontally.
- [Subsequent-sibling combinator](Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md) `A ~ B`
  - : Specifies that the elements selected by both `A` and `B` share the same parent and that the element selected by `A` comes before—but not necessarily immediately before—the element selected by `B`.
- [Child combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Child_combinator) `A > B`
  - : Specifies that the element selected by `B` is the direct child of the element selected by `A`.
- [Descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator) `A B`
  - : Specifies that the element selected by `B` is a descendant of the element selected by `A`, but is not necessarily a direct child.
- [Column combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Column_combinator) `A || B` *[experimental]*
  - : Specifies that the element selected by `B` is located within the table column specified by `A`. Elements which span multiple columns are considered to be a member of all of those columns.

### Pseudo

- [Pseudo classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) `:`
  - : Specifies a special state of the selected element(s).
- [Pseudo elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) `::`
  - : Represents entities that are not included in HTML.

> [!CALLOUT]
>
> See also [selectors in the Selectors specification](https://drafts.csswg.org/selectors/) and the [pseudo-element specification](https://drafts.csswg.org/css-pseudo/).

## Concepts

### Syntax and semantics

- [CSS syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
- [At-rules](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules)
- [Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Comments](Web-CSS-Guides-Syntax-Comments--cdec8e075c.md)
- [Descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Descriptor)
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
- [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Values](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values)
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md)
- [CSS functional notations](Web-CSS-Reference-Values-Functions--3a99218b28.md)

### Values

- [Actual value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Resolved value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Specified value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

### Layout

- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)
- [Box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
- [Containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [Layout mode](../glossary/Glossary-Layout_mode--5b131dc781.md)
- [Margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)

## DOM-CSS / CSSOM

### Major object types

- [Document.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets)
- [HTMLElement.style](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md)
- [Element.className](../web-api/Web-API-Element-className--599118da3e.md)
- [Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList)
- [StyleSheetList](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheetList)
- [CSSRuleList](../web-api/Web-API-CSSRuleList--57b9f27c03.md)
- [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md)
- [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule)
- [CSSStyleDeclaration](../web-api/Web-API-CSSStyleDeclaration--15c4761d27.md)

### Important methods

- [CSSStyleSheet.insertRule()](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md)
- [CSSStyleSheet.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule)

## See also

- [Mozilla CSS extensions](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Mozilla_extensions) (prefixed with `-moz-`)
- [WebKit CSS extensions](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Webkit_extensions) (mostly prefixed with `-webkit-`)

## External Links

- [CSS Indices (w3.org)](https://www.w3.org/TR/css/#indices)
