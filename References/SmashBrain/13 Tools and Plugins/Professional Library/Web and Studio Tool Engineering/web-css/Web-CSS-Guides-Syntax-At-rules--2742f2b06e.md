---
title: MDN — At-rules
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/At-rules
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c4a1e8df151fa1646f3af46147023c6dca54afc9d4351bab68ca1b67da6f10c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 889
---

# MDN — At-rules

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/At-rules) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/at-rules/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/at-rules/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/css-syntax/`

## Reference text

**At-rules** are [CSS statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) that instruct CSS how to behave. They begin with an at-sign, `@` (U+0040 COMMERCIAL AT), followed by an identifier. They include everything from the at-keyword up to the next semicolon, `;` (U+003B SEMICOLON), or the next [CSS block](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md), whichever comes first.

At-rules are used to group and structure style rules and other at-rules, declare style information not directly associated with selected content, and manage syntactic constructs such as imports and namespaces keyword mappings.

## Syntax

The at-rule is defined in the [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module, with different at-rules being defined in their respective modules. They generally take one of two forms depending on the specific rule and its purpose: statement at-rules and block at-rules, which can contain nested qualified rules, at-rules, or declarations.

### Statement at-rules

```css
/* General structure */
@identifier (RULE);

/* Example: tells browser to use UTF-8 character set */
@charset "utf-8";
```

Statement at-rules end in a semicolon. There are several statement at-rules, designated by their identifiers, each with a different syntax:

- [@charset](Web-CSS-Reference-At-rules--charset--0f36d83046.md)
  - : An algorithm (has the syntactic form of an at-rule, but isn't a definition) that determines the fallback character set used by the style sheet ([CSS Syntax](Web-CSS-Guides-Syntax--364bd38e93.md)).
- [@import](Web-CSS-Reference-At-rules--import--95293e565f.md)
  - : Tells the CSS engine to include an external style sheet ([CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md)).
- [@layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)
  - : Defines the order of precedence in case of multiple cascade layers ([CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md)). Also used as a [block at-rule](#layer_2) to define a layer's styles.
- [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md)
  - : Defines a default namespace for a style sheet or a namespace prefix that a selector only matches if the namespace and other selector components match ([CSS namespaces](Web-CSS-Guides-Namespaces--e14b4fa6cf.md)).

### Block at-rules

```css
@identifier (RULE) {
}
```

Block at-rules end in a `{}`-block that contain nested rules, other at-rules, or property or descriptor declarations.

- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
  - : Define custom counter styles and extend predefined list styles ([CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md)).
- [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - : A conditional group rule that applies its content if the container meets the [`<container-condition>`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)s ([CSS containment](Web-CSS-Guides-Containment--7e7f415270.md)).
- [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)
  - : Defines font resource locations, both local and external, along with the style characteristics for when those resources are used with a declared [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) ([CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md)).
- [@font-feature-values](Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) (plus `@swash`, `@ornaments`, `@annotation`, `@stylistic`, `@styleset` and `@character-variant`)
  - : Controls font display per font-family by defining font-specific alternates, or custom names, to feature indexes in [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) in OpenType ([CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md)).
- [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) (and the `@-webkit-keyframes` alias)
  - : Define a named animation by describing defining CSS styles for intermediate steps (or keyframes) in the animation sequence ([CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md)).
- [@layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)
  - : Creates a named cascade layer with the CSS rules for that layer inside ([CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md)). Also used as a [statement at-rule](#layer) to define the order of precedence in case of multiple cascade layers
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
  - : A conditional group rule that applies its content if the device meets the criteria of the condition defined using a _media query_ ([CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md)).
- [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md)
  - : Specifies aspects of a page to be printed, such as its dimensions, orientation, and margins ([CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md)).
- [@position-try](Web-CSS-Reference-At-rules--position-try--4aac1a3468.md)
  - : Defines custom position options which can be used to define fallback positioning and alignment options for anchor-positioned elements ([CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md)).
- [@property](Web-CSS-Reference-At-rules--property--403931287f.md)
  - : Defines a [CSS custom property](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md), allowing for property type checking and constraining, setting default values, and defining whether a custom property can inherit values or not ([CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md)).
- [@scope](Web-CSS-Reference-At-rules--scope--b8766e1f98.md)
  - : Defines a scope in which to apply them to selected elements and the styles to apply to the elements in that scope ([CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md)).
- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)
  - : Define the starting property values for an element to transition from when the element receives its first style update, such as when transitioning from `display: none` ([CSS transitions](Web-CSS-Guides-Transitions--20447be368.md)).
- [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
  - : A conditional group rule applies its content if the browser supports the CSS features of the given condition ([CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md)).
- [@view-transition](Web-CSS-Reference-At-rules--view-transition--1102a144e3.md)
  - : Opts the current document into a [view transition](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md), and the destination document as well in the case of cross-document navigation transitions.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/At-rules)

## See also

- [CSS at-rules](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules)
- [CSS at-rule functions](Web-CSS-Reference-At-rules-At-rule_functions--d007570d32.md)
- [Nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md)
- [CSS statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
- [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md) interface
- [CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) module
- [CSS syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) module
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
