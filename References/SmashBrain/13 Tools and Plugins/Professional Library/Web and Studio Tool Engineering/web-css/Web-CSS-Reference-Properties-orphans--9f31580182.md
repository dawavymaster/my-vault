---
title: MDN — `orphans` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06f42e1d5990b1c4581e7384ca4b63942b2e67f61e9d6a9314606c71e65143bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
---

# MDN — `orphans` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) · [`widows` CSS property](Web-CSS-Reference-Properties-widows--fb778c46f1.md) · [`<integer>` CSS type](Web-CSS-Reference-Values-integer--909c18c811.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/orphans/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/orphans/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.orphans`

## Reference text

The **`orphans`** [CSS](Web-CSS--2f6ea8623d.md) property sets the minimum number of lines in a block container that must be shown at the _bottom_ of a [page](Web-CSS-Guides-Paged_media--7933629505.md), region, or [column](Web-CSS-Guides-Multicol_layout--8f627d03da.md).

In typography, an _orphan_ is the first line of a paragraph that appears alone at the bottom of a page. (The paragraph continues on a following page.)

## Syntax

```css
/* <integer> values */
orphans: 2;
orphans: 3;

/* Global values */
orphans: inherit;
orphans: initial;
orphans: revert;
orphans: revert-layer;
orphans: unset;
```

### Values

- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : The minimum number of lines that can stay by themselves at the bottom of a fragment before a fragmentation break. The value must be positive.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans)

## Examples

### Controlling column orphans

This example uses a checkbox to switch `orphans` between `2` and `1`. With `orphans: 2`, at least two lines of a paragraph must appear at the bottom of a column. With `orphans: 1`, the paragraph can be broken anywhere.

#### HTML

```html
<div>
  <p>This is the first paragraph containing some text.</p>
  <p>
    This is the second paragraph containing some more text than the first one.
    It is used to demonstrate how orphans work.
  </p>
  <p>
    This is the third paragraph. It has a little bit more text than the first
    one.
  </p>
</div>
<form>
  <input type="checkbox" id="orphans" checked />
  <label for="orphans">Apply orphans: 2</label>
</form>
```

#### CSS

```css
div {
  background-color: #8cffa0;
  width: 420px;
  height: 120px;
  columns: 3;
  column-fill: auto;
  orphans: 1;
  widows: 1;
}

div:has(~ form input:checked) {
  orphans: 2;
}

p {
  background-color: #8ca0ff;
}

p:first-child {
  margin-top: 0;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans)

In Firefox, which does not support `orphans`, the behavior in this example is essentially equivalent to `orphans: 1`, regardless of the checkbox state. The following screenshot shows the result with `orphans: 2` in a supporting browser:

[Source image: Three paragraphs in three columns. The first paragraph occupies the first column. The second paragraph starts in the second column, leaving space below the first paragraph, and continues in the third column. The third paragraph occupies the rest of the third column.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans/with-orphans.png)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/orphans)

## See also

- [widows](Web-CSS-Reference-Properties-widows--fb778c46f1.md)
- [Paged media](Web-CSS-Guides-Paged_media--7933629505.md)
