---
title: MDN — Selector (CSS)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/CSS_Selector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab40356c348410d81fe3babd05f95bc920be680e348ab31c399131c506455cb0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 305
---

# MDN — Selector (CSS)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) · [ID selectors](../web-css/Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md) · [Pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [Pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) · [Selector list](../web-css/Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Selector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/css_selector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/css_selector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **CSS selector** is the part of a CSS rule that describes what elements in a document the rule will match. The matching elements will have the rule's specified style applied to them.

## Example

Consider this CSS:

```css
p {
  color: green;
}

div.warning {
  width: 100%;
  border: 2px solid yellow;
  color: white;
  background-color: darkred;
  padding: 0.8em 0.8em 0.6em;
}

#customized {
  font:
    16px "Lucida Grande",
    "Helvetica",
    "Arial",
    sans-serif;
}
```

The selectors here are `"p"` (which applies the color green to the text inside any [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element), `"div.warning"` (which makes any [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with the [class](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) `"warning"` look like a warning box), and `"#customized"`, which sets the base font of the element with the ID `"customized"` to 16-pixel tall Lucida Grande or one of a few fallback fonts.

We can then apply this CSS to some HTML, such as:

```html
<p>This is happy text.</p>

<div class="warning">
  Be careful! There are wizards present, and they are quick to anger!
</div>

<div id="customized">
  <p>This is happy text.</p>

  <div class="warning">
    Be careful! There are wizards present, and they are quick to anger!
  </div>
</div>
```

The resulting page content is styled like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Selector)

## See also

- [Learn more about CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) in our introduction to CSS.
- Basic selectors
  - [Type selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) `elementname`
  - [Class selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors) `.classname`
  - [ID selectors](../web-css/Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md) `#idname`
  - [Universal selectors](../web-css/Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md) `* ns|* *|*`
  - [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) `[attr=value]`
  - [State selectors](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) `a:active, a:visited`

- Grouping selectors
  - [Selector list](../web-css/Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) `A, B`

- Combinators
  - [Next-sibling selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Next-sibling_combinator) `A + B`
  - [Subsequent-sibling selectors](../web-css/Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md) `A ~ B`
  - [Child selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Child_combinator) `A > B`
  - [Descendant selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator) `A B`

- Pseudo
  - [Pseudo classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) `:`
  - [Pseudo elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) `::`
