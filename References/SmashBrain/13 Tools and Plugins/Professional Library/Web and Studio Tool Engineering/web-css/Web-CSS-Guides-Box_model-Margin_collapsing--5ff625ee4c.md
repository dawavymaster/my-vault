---
title: MDN — Mastering margin collapsing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Margin_collapsing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db427533d8e2dea6b131b7e70b85e859203244d5eef23970a928671001613053
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 567
---

# MDN — Mastering margin collapsing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Layout mode](../glossary/Glossary-Layout_mode--5b131dc781.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Margin_collapsing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_model/margin_collapsing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_model/margin_collapsing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) and [bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md) margins of blocks are sometimes combined (collapsed) into a single margin whose size is the largest of the individual margins (or just one of them, if they are equal), a behavior known as **margin collapsing**. Note that the margins of [floating](Web-CSS-Reference-Properties-float--aff2662e61.md) and [absolutely positioned](Web-CSS-Reference-Properties-position--eb23718820.md) elements never collapse.

Margin collapsing occurs in three basic cases:

- Adjacent siblings
  - : The margins of adjacent siblings are collapsed (except when the latter sibling needs to be [cleared](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md) past floats).
- No content separating parent and descendants
  - : The vertical margins between a parent block and its descendants can collapse. This happens when there is no separating content between them. Specifically, this occurs in two main cases:
    - The [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) of a parent collapses with the [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) of its first in-flow descendant unless the parent has a [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md) , [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md) , contains any inline content (such as text), or has _[clearance](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md)_ applied.
    - The [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md) of a parent collapses with the [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md) of its last in-flow descendant unless the parent has a defined [height](Web-CSS-Reference-Properties-height--40f535d07f.md) or [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md), a [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md), or [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md).

    In both cases, creating a new [block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) on the parent will also prevent its margins from collapsing with its children.

- Empty blocks
  - : If there is no border, padding, inline content, [height](Web-CSS-Reference-Properties-height--40f535d07f.md), or [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) to separate a block's [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) from its [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md), then its top and bottom margins collapse.

Some things to note:

- More complex margin collapsing (of more than two margins) occurs when the above cases are combined.
- These rules apply even to margins that are zero, so the margin of a descendant ends up outside its parent (according to the rules above) whether or not the parent's margin is zero.
- When negative margins are involved, the size of the collapsed margin is the sum of the largest positive margin and the smallest (most negative) negative margin.
- When all margins are negative, the size of the collapsed margin is the smallest (most negative) margin. This applies to both adjacent elements and nested elements.
- Collapsing margins is only relevant in the vertical direction.
- Margins don't collapse in a container with `display` set to `flex` or `grid`.

## Examples

### HTML

```html
<p>The bottom margin of this paragraph is collapsed …</p>
<p>
  … with the top margin of this paragraph, yielding a margin of
  <code>1.2rem</code> in between.
</p>

<div>
  This parent element contains two paragraphs!
  <p>
    This paragraph has a <code>.4rem</code> margin between it and the text
    above.
  </p>
  <p>
    My bottom margin collapses with my parent, yielding a bottom margin of
    <code>2rem</code>.
  </p>
</div>

<p>I am <code>2rem</code> below the element above.</p>
```

### CSS

```css
div {
  margin: 2rem 0;
  background: lavender;
}

p {
  margin: 0.4rem 0 1.2rem 0;
  background: yellow;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Margin_collapsing)

## See also

- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
- CSS key concepts:
  - [CSS syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
  - [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
  - [Comments](Web-CSS-Guides-Syntax-Comments--cdec8e075c.md)
  - [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
  - [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
  - [Layout modes](../glossary/Glossary-Layout_mode--5b131dc781.md)
  - [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
  - Values:
    - [Initial values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
    - [Computed values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
    - [Used values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
    - [Actual values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
  - [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
  - [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
  - [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
