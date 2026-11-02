---
title: MDN — `revert` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a12a814b4c626fb72aed205252c89e033e81282939cb13a15ca0ab3b0043ab31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 809
---

# MDN — `revert` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [`display` CSS property](Web-CSS-Reference-Properties-display--50b77cc262.md) · [`font-weight` CSS property](Web-CSS-Reference-Properties-font-weight--d4108eda1d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/revert/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/revert/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.types.global_keywords.revert`

## Reference text

The **`revert`** [CSS](Web-CSS--2f6ea8623d.md) keyword reverts the cascaded value of the property from its current value to the value the property would have had if no changes had been made by the current **[style origin](https://developer.mozilla.org/en-US/docs/Glossary/style%20origin)** to the current element. Thus, it resets the property either to user agent set value, to user set value, to its inherited value (if it is inheritable), or to initial value. It can be applied to any CSS property, including the CSS shorthand property [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md).

This keyword removes from the cascade all of the styles that have been overridden until the style being rolled back to is reached.

- If used by a site's own styles (the author origin), `revert` rolls back the property's cascaded value to the user's custom style, if one exists; otherwise, it rolls the style back to the user agent's default style.
- If used in a user's custom stylesheet, or if the style was applied by the user (the user origin), `revert` rolls back the cascaded value to the user agent's default style.
- If used within the user agent's default styles, this keyword is functionally equivalent to [unset](Web-CSS-Reference-Values-unset--e193069961.md).

The `revert` keyword works exactly the same as [unset](Web-CSS-Reference-Values-unset--e193069961.md) in many cases. The only difference is for properties that have values set by the browser or by custom stylesheets created by users (set on the browser side).

Revert will not affect rules applied to children of an element you reset (but will remove effects of a parent rule on a child). So if you have a `color: green` for all sections and `all: revert` on a specific section, the color of the section will be black. But if you have a rule to make all paragraphs red, then all paragraphs will still be red in all sections.

> [!NOTE]
> Revert is just a value. It is still possible to override the `revert` value using [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md).

> [!NOTE]
> The `revert` keyword is different from and should not be confused with the [initial](Web-CSS-Reference-Values-initial--d348bd4396.md) keyword, which uses the [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) defined on a per-property basis by the CSS specifications. In contrast, user-agent stylesheets set default values on the basis of CSS selectors.
>
> For example, the [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) for the [`display`](Web-CSS-Reference-Properties-display--50b77cc262.md) property is `inline`, whereas a normal user-agent stylesheet sets the default [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)s to `block`, of [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)s to `table`, etc.

## Examples

### Revert vs. unset

Although `revert` and `unset` are similar, they differ for some properties for some elements.

So in the below example, we set custom [`font-weight`](Web-CSS-Reference-Properties-font-weight--d4108eda1d.md), but then try to `revert` and `unset` it inline in the HTML document. The `revert` keyword will revert the text to bold because that is the default value for headers in most browsers. The `unset` keyword will keep the text normal because, as an inherited property, the `font-weight` would then inherit its value from the body.

#### HTML

```html
<h3 style="font-weight: revert; color: revert;">
  This should have its original font-weight (bold) and color: black
</h3>
<p>Just some text</p>
<h3 style="font-weight: unset; color: unset;">
  This will still have font-weight: normal, but color: black
</h3>
<p>Just some text</p>
```

#### CSS

```css
h3 {
  font-weight: normal;
  color: blue;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert)

### Revert all

Reverting all values is useful in a situation where you've made several style changes and then you want to revert to the browser default values. So in the above example, instead of reverting `font-weight` and `color` separately, you could just revert all of them at once - by applying the `revert` keyword on `all`.

#### HTML

```html
<h3>This will have custom styles</h3>
<p>Just some text</p>
<h3 style="all: revert">This should be reverted to browser/user defaults.</h3>
<p>Just some text</p>
```

#### CSS

```css
h3 {
  font-weight: normal;
  color: blue;
  border-bottom: 1px solid grey;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert)

### Revert on a parent

Reverting effectively removes the value for the element you select with some rule and this happens only for that element. To illustrate this, we will set a green color on a section and red color on a paragraph.

#### HTML

```html
<main>
  <section>
    <h3>This h3 will be dark green</h3>
    <p>Text in paragraph will be red.</p>
    This stray text will also be dark green.
  </section>
  <section class="with-revert">
    <h3>This h3 will be steelblue</h3>
    <p>Text in paragraph will be red.</p>
    This stray text will also be steelblue.
  </section>
</main>
```

#### CSS

```css hidden
main {
  border: 3px solid steelblue;
}

section {
  margin: 0.5rem;
  border: 2px dashed darkgreen;
}
```

```css
main {
  color: steelblue;
}
section {
  color: darkgreen;
}
p {
  color: red;
}
section.with-revert {
  color: revert;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert)

Notice how the paragraph is still red even though a `color` property for the section was reverted. Also, note that both the header and plain text node are `steelblue`. The result of reverting makes it as if `section { color: darkgreen; }` did not exist for the section with `color: revert` applied.

Also, if neither the user agent nor the user override the `<h3>` or `<section>` color values, then the `steelblue` color is inherited from `<main>`, as the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property is an inherited property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert)

## See also

- Use the [initial](Web-CSS-Reference-Values-initial--d348bd4396.md) keyword to set a property to its initial value.
- Use the [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md) keyword to make an element's property the same as its parent.
- Use the [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md) keyword to reset a property to the value established in a previous cascade layer.
- Use the [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md) keyword to reset a property to the value of an earlier matching style rule.
- Use the [unset](Web-CSS-Reference-Values-unset--e193069961.md) keyword to set a property to its inherited value if it inherits or to its initial value if not.
- The [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) property lets you reset all properties to their initial, inherited, reverted, or unset state at once.
