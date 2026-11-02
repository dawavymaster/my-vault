---
title: MDN — `<display-internal>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-internal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 887d748d1f8429207c161d4a3f190f7ce39b6f3b9fe950496e2539a9ed4c19f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — `<display-internal>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<display-box>` CSS type](Web-CSS-Reference-Values-display-box--2e587b0fe3.md) · [`<display-inside>` CSS type](Web-CSS-Reference-Values-display-inside--6487ff3002.md) · [`<display-legacy>` CSS type](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md) · [`<display-outside>` CSS type](Web-CSS-Reference-Values-display-outside--f15554de45.md) · [`<caption>` HTML table caption element](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) · [`<col>` HTML table column element](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-internal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-internal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-internal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `['css.properties.display.table-row-group', 'css.properties.display.table-header-group', 'css.properties.display.table-footer-group', 'css.properties.display.table-row', 'css.properties.display.table-cell', 'css.properties.display.table-column-group', 'css.properties.display.table-column', 'css.properties.display.table-caption', 'css.properties.display.ruby-base', 'css.properties.display.ruby-text', 'css.properties.display.ruby-base-container', 'css.properties.display.ruby-text-container']`

## Reference text

Some layout models such as `table` and `ruby` have a complex internal structure, with several different roles that their children and descendants can fill. This page defines those "internal" display values, which only have meaning within that particular layout mode.

## Syntax

Valid `<display-internal>` values:

- `table-row-group`
  - : These elements behave like [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) HTML elements.
- `table-header-group`
  - : These elements behave like [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md) HTML elements.
- `table-footer-group`
  - : These elements behave like [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) HTML elements.
- `table-row`
  - : These elements behave like [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) HTML elements.
- `table-cell`
  - : These elements behave like [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) HTML elements.
- `table-column-group`
  - : These elements behave like [colgroup](../web-html/Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) HTML elements.
- `table-column`
  - : These elements behave like [col](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md) HTML elements.
- `table-caption`
  - : These elements behave like [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) HTML elements.
- `ruby-base`
  - : These elements behave like [rb](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rb) HTML elements.
- `ruby-text`
  - : These elements behave like [rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md) HTML elements.
- `ruby-base-container`
  - : These elements are generated as anonymous boxes.
- `ruby-text-container`
  - : These elements behave like [rtc](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rtc) HTML elements.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-internal)

## Examples

### CSS tables example

The following example demonstrates laying out a form using CSS table layout.

#### HTML

```html
<main>
  <div>
    <label for="name">Name</label>
    <input type="text" id="name" name="name" />
  </div>
  <div>
    <label for="age">Age</label>
    <input type="text" id="age" name="age" />
  </div>
</main>
```

#### CSS

```css
main {
  display: table;
}

div {
  display: table-row;
}

label,
input {
  display: table-cell;
  margin: 5px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-internal)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-internal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-internal)

## See also

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
  - [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md)
  - [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
  - [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
  - [&lt;display-box&gt;](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
  - [&lt;display-legacy&gt;](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)
