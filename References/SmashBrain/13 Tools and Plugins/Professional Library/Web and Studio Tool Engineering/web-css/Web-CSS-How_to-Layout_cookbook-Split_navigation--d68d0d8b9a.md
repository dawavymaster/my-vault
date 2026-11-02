---
title: MDN — Split navigation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Split_navigation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f342eb7bd5f78da13310c49d9c278f62872de87eeda2c5583e951088de305032
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — Split navigation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [`margin` CSS property](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Split_navigation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/split_navigation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/split_navigation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

The **split navigation** is a navigation pattern where one or more elements are separated from the rest of the navigation items.

[Source image: Items separated into two groups.](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Split_navigation/split-navigation.png)

## Requirements

A common navigation pattern is to have one element pushed away from the others. We can use flexbox to achieve this, without needing to make the two sets of items into two separate flex containers.

## Recipe

Click "Play" in the code blocks below to edit the example in the MDN Playground:

```html live-sample___split-navigation-example
<nav>
  <ul class="main-nav">
    <li><a href="">About</a></li>
    <li><a href="">Products</a></li>
    <li><a href="">Our Team</a></li>
    <li class="push"><a href="">Contact</a></li>
  </ul>
</nav>
```

```css live-sample___split-navigation-example
.main-nav {
  margin: 0;
  padding: 0;
  list-style: none;
  font: 1.2em sans-serif;

  display: flex;
}

.main-nav a {
  padding: 0.5em 1em;
  display: block;
}

.push {
  margin-left: auto;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Split_navigation)

## Choices made

This pattern combines auto margins with flexbox to split the items.

An auto margin absorbs all available space in the direction it is applied. This is how centering a block with auto margins works — you have a margin on each side of the block trying to take up all of the space, thus pushing the block into the middle.

In this case the left auto margin takes up any available space and pushes the item over to the right. You could apply the class `push` to any item in the list.

## See also

- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property
- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property
