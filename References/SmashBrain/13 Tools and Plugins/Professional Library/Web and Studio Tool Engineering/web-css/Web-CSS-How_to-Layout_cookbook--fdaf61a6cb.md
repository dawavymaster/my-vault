---
title: MDN — CSS layout cookbook
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5595178bd5ee29d2d37ef7835b4b22d6aac57ed97264785c9d8b828b6d2ff7a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 509
---

# MDN — CSS layout cookbook

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS layout](../learn_web_development/Learn_web_development-Core-CSS_layout--03388f77d9.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [Breadcrumb navigation](Web-CSS-How_to-Layout_cookbook-Breadcrumb_navigation--bc83b3a0d7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

The CSS layout cookbook aims to bring together recipes for common layout patterns, things you might need to implement in your own sites. In addition to providing code you can use as a starting point in your projects, these recipes highlight the different ways layout specifications can be used, and the choices you can make as a developer.

> [!NOTE]
> If you are new to CSS layout then you might first like to take a look at our [CSS layout learning module](../learn_web_development/Learn_web_development-Core-CSS_layout--03388f77d9.md), as this will give you the basic grounding you need to make use of the recipes here.

## The Recipes

| Recipe                                | Description                                                                                              | Layout Methods                                                                         |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| [Media objects][media-objects]        | A two-column box with an image on one side and descriptive text on the other, e.g., a social media post. | [CSS grid][css-grid], [float](Web-CSS-Reference-Properties-float--aff2662e61.md) fallback, [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) sizing |
| [Columns][columns]                    | When to choose multi-column layout, flexbox or grid for your columns.                                    | [CSS grid][css-grid], [Multicol][multicol], [Flexbox][flexbox]                         |
| [Center an element][center]           | How to center an item horizontally and vertically.                                                       | [Flexbox][flexbox], [Box Alignment][box-alignment]                                     |
| [Sticky footers][sticky-footers]      | Creating a footer which sits at the bottom of the container or viewport when the content is shorter.     | [CSS grid][css-grid], [Flexbox][flexbox]                                               |
| [Split navigation][split-navigation]  | A navigation pattern where some links are visually separated from the others.                            | [Flexbox][flexbox], [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)                                              |
| [Breadcrumb navigation][breadcrumb]   | Creating a list of links to allow the visitor to navigate back up through the page hierarchy.            | [Flexbox][flexbox]                                                                     |
| [List group with badges][list-badges] | A list of items with a badge to display a count.                                                         | [Flexbox][flexbox], [Box Alignment][box-alignment]                                     |
| [Pagination][pagination]              | Links to pages of content (such as search results).                                                      | [Flexbox][flexbox], [Box Alignment][box-alignment]                                     |
| [Card][card]                          | A card component, which displays in a grid of cards.                                                     | [Grid Layout][css-grid]                                                                |
| [Grid wrapper][grid-wrapper]          | For aligning grid content within a central wrapper, while also allowing items to break out.              | [CSS grid][css-grid]                                                                   |

[media-objects]: Web-CSS-How_to-Layout_cookbook-Media_objects--f8b3f1afb7.md
[columns]: Web-CSS-How_to-Layout_cookbook-Column_layouts--b93aabf083.md
[center]: Web-CSS-How_to-Layout_cookbook-Center_an_element--89c7a0cec5.md
[sticky-footers]: Web-CSS-How_to-Layout_cookbook-Sticky_footers--f4af811b85.md
[split-navigation]: Web-CSS-How_to-Layout_cookbook-Split_navigation--d68d0d8b9a.md
[breadcrumb]: Web-CSS-How_to-Layout_cookbook-Breadcrumb_navigation--bc83b3a0d7.md
[list-badges]: Web-CSS-How_to-Layout_cookbook-List_group_with_badges--a446ddf783.md
[pagination]: Web-CSS-How_to-Layout_cookbook-Pagination--0ef043cc13.md
[card]: Web-CSS-How_to-Layout_cookbook-Card--cadbb2bdf4.md
[grid-wrapper]: Web-CSS-How_to-Layout_cookbook-Grid_wrapper--e3e6d1d615.md
[css-grid]: Web-CSS-Guides-Grid_layout--4bc4fb2e41.md
[multicol]: Web-CSS-Guides-Multicol_layout--8f627d03da.md
[flexbox]: Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md
[box-alignment]: Web-CSS-Guides-Box_alignment--002ccb327f.md

## Contribute a Recipe

As with all of MDN we would love you to contribute a recipe in the same format as the ones shown above. See the [guide for adding Layout Cookbook recipes](Web-CSS-How_to-Layout_cookbook-Contribute_a_recipe--bef650295d.md) for a template and guidelines for writing your own example.
