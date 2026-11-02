---
title: MDN — CSS selectors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20e97c430344ed62dae3531ea356154d9ac301f8ac84ac3818fc517af6efc496
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 946
---

# MDN — CSS selectors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [Combinators](../learn_web_development/Learn_web_development-Core-Styling_basics-Combinators--559ec5cac0.md) · [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [UI pseudo-classes](../learn_web_development/Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/selectors/`

## Reference text

The **CSS selectors** module defines the patterns to select elements to which a set of CSS rules are then applied along with their [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md). The CSS selectors module provides us with more than 60 selectors and five combinators. [Other modules](#related_concepts) provide additional pseudo-class selectors and pseudo-elements.

> [!NOTE]
> This page introduces a CSS module. To find an exhaustive list of all selectors defined by CSS specifications, see the [selectors](Web-CSS-Reference-Selectors--59b772d61c.md) reference page.

In CSS, selectors are patterns used to match, or select, the elements you want to style. Selectors are also used in JavaScript to enable selecting the DOM nodes to return as a [`NodeList`](../web-api/Web-API-NodeList--2c2c092e66.md).

Selectors, whether used in CSS or JavaScript, enable targeting HTML elements based on their type, attributes, current states, and even position in the DOM. Combinators allow you to be more precise when selecting elements by enabling selecting elements based on their relationship to other elements.

## Reference

### Combinators and separators

- `+` ([Next-sibling combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Next-sibling_combinator))
- `>` ([Child combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Child_combinator))
- `~` ([Subsequent sibling combinator](Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md))
- " " ([Descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator))
- `|` ([Namespace separator](Web-CSS-Reference-Selectors-Namespace_separator--b415ade90d.md))
- `,` ([Selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md))

The CSS selectors module also introduces the [column combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Column_combinator) (`||`). Currently, no browsers support this feature.

### Selectors

- [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md)
- [:any-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:any-link)
- [:autofill](Web-CSS-Reference-Selectors--autofill--77a001183c.md)
- [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering)
- [:checked](Web-CSS-Reference-Selectors--checked--8db3775ace.md)
- [:default](Web-CSS-Reference-Selectors--default--5ee23548c1.md)
- [:defined](Web-CSS-Reference-Selectors--defined--f1e6003e52.md)
- [:dir()](Web-CSS-Reference-Selectors--dir--09037649a1.md)
- [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled)
- [:empty](Web-CSS-Reference-Selectors--empty--dbcf41dc2f.md)
- [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled)
- [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child)
- [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type)
- [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md)
- [:focus-visible](Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md)
- [:focus-within](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-within)
- [:fullscreen](Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
- [:future](https://developer.mozilla.org/en-US/docs/Web/CSS/:future)
- [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md)
- [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md)
- [:in-range](Web-CSS-Reference-Selectors--in-range--a130b18a9d.md)
- [:indeterminate](Web-CSS-Reference-Selectors--indeterminate--1a79eeb29a.md)
- [:interest-source](Web-CSS-Reference-Selectors--interest-source--5696e30f41.md)
- [:interest-target](Web-CSS-Reference-Selectors--interest-target--fb3a52daab.md)
- [:invalid](Web-CSS-Reference-Selectors--invalid--297d200ea7.md)
- [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md)
- [:lang()](Web-CSS-Reference-Selectors--lang--c810de4967.md)
- [:last-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-child)
- [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type)
- [:link](Web-CSS-Reference-Selectors--link--3a3d0d6009.md)
- `:matches()` (obsolete legacy selector alias for [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md))
- [:modal](Web-CSS-Reference-Selectors--modal--6e58cb8d67.md)
- [:muted](Web-CSS-Reference-Selectors--muted--e3b6bdd09b.md)
- [:not()](Web-CSS-Reference-Selectors--not--ec30b6377e.md)
- [:nth-child()](Web-CSS-Reference-Selectors--nth-child--a0883583ca.md)
- [:nth-of-type()](Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md)
- [:nth-last-child()](Web-CSS-Reference-Selectors--nth-last-child--2bc7811175.md)
- [:nth-last-of-type()](https://developer.mozilla.org/en-US/docs/Web/CSS/:nth-last-of-type)
- [:only-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:only-child)
- [:only-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:only-of-type)
- [:open](Web-CSS-Reference-Selectors--open--2f985f79c4.md)
- [:optional](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)
- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)
- [:past](https://developer.mozilla.org/en-US/docs/Web/CSS/:past)
- [:paused](https://developer.mozilla.org/en-US/docs/Web/CSS/:paused)
- [:picture-in-picture](Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
- [:placeholder-shown](https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown)
- [:playing](https://developer.mozilla.org/en-US/docs/Web/CSS/:playing)
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open)
- [:read-only](Web-CSS-Reference-Selectors--read-only--5adfe63738.md)
- [:read-write](Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md)
- [:required](Web-CSS-Reference-Selectors--required--e7e4df0149.md)
- [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root)
- [:scope](Web-CSS-Reference-Selectors--scope--3142de7e72.md)
- [:seeking](https://developer.mozilla.org/en-US/docs/Web/CSS/:seeking)
- [:stalled](Web-CSS-Reference-Selectors--stalled--b3d27382f5.md)
- [:target](Web-CSS-Reference-Selectors--target--9ceee0e87b.md)
- [:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
- [:user-valid](Web-CSS-Reference-Selectors--user-valid--b6ac0d3551.md)
- [:valid](Web-CSS-Reference-Selectors--valid--fad9a971d3.md)
- [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md)
- [:volume-locked](https://developer.mozilla.org/en-US/docs/Web/CSS/:volume-locked)
- [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md)
- [`:-webkit-` pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Webkit_extensions#pseudo-classes)
- [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md)
- [Class selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors)
- [ID selectors](Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md)
- [Type selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors)
- [Universal selectors](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md)

The CSS selectors module also introduces the [:blank](https://developer.mozilla.org/en-US/docs/Web/CSS/:blank), [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md), and [:local-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:local-link) pseudo-classes. Currently, no browsers support these features.

## Terms

- [Pseudo-class](https://developer.mozilla.org/en-US/docs/Glossary/Pseudo-class) glossary term
- [Functional pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [Combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
- [Simple selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [Compound selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [Complex selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [Relative selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)

## Guides

- [CSS selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
  - : Overview of the different types of simple selectors and various combinators defined in the CSS selectors and the CSS pseudo modules.

- [CSS selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
  - : Explanation of the structure of CSS selectors and the terminologies introduced in the CSS selectors module, ranging from "simple selector" to "forgiving relative selector list".

- [Pseudo classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
  - : Lists the pseudo-classes, selectors that allow the selection of elements based on state information that is not contained in the document tree, defined in the various CSS modules and HTML.

- [Using the `:target` pseudo-class in selectors](Web-CSS-Guides-Selectors-Using_-target--2dea7ea95f.md)
  - : Learn how to use the [:target](Web-CSS-Reference-Selectors--target--9ceee0e87b.md) pseudo-class to style the target element a URL's fragment identifier.

- [Privacy and the `:visited` selector](Web-CSS-Guides-Selectors-Privacy_and_-visited--16adf5276f.md)
  - : Explores the style limitations set on the `:visited` class for user privacy.

- [CSS building blocks: CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md)
  - : Introduction to basic CSS selectors, including tutorials on [Type, class, and ID selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md), [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md), [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md), and [Combinators](../learn_web_development/Learn_web_development-Core-Styling_basics-Combinators--559ec5cac0.md).

- [Learn: UI pseudo-classes](../learn_web_development/Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md)
  - : Learn the different UI pseudo-classes available for styling forms in different states.

- [Selection and traversal on the DOM tree](../web-api/Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)
  - : The selectors API enables using selectors in JavaScript to retrieve element nodes from the DOM.

## Related concepts

- [state()](Web-CSS-Reference-Selectors--state--442a3a76b5.md) pseudo-class
- [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md) pseudo-class
- [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
  - [`&` nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md)
- [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md) module
  - [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md) pseudo-class
  - [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md) pseudo-class
  - [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context) pseudo-class
  - [:has-slotted](https://developer.mozilla.org/en-US/docs/Web/CSS/:has-slotted) pseudo-class
  - [::slotted](Web-CSS-Reference-Selectors--slotted--f44f75f69b.md) pseudo-element

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
  - [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
  - [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
  - [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
  - [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)

- [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module
  - [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)

- [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) module
  - [:left](Web-CSS-Reference-Selectors--left--b7f6ae1771.md) pseudo-class
  - [:right](Web-CSS-Reference-Selectors--right--458d7427e7.md) pseudo-class
  - [:first](https://developer.mozilla.org/en-US/docs/Web/CSS/:first) pseudo-class
  - `:blank` pseudo-class

- [CSS pseudo-element module](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) (representing entities not included in HTML)
  - [::after](Web-CSS-Reference-Selectors--after--632edf527e.md)
  - [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)
  - [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button)
  - [::first-letter](Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md)
  - [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md)
  - [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)
  - [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md)
  - [::placeholder](Web-CSS-Reference-Selectors--placeholder--604f737db2.md)
  - [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md)
  - [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)
  - [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text)

- [CSS shadow parts module](Web-CSS-Guides-Shadow_parts--d695c26759.md)
  - [::part](Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element

- [CSS positioned layout module](Web-CSS-Guides-Positioned_layout--463ace1036.md)
  - [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)

- Other [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
  - [::cue](Web-CSS-Reference-Selectors--cue--e711c48982.md)

- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md)
  - [`<keyframe-selector>`](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md)

- [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) at-rule

- [!important](Web-CSS-Reference-Values-important--6b6df3ee0b.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)

- [Document.querySelector](../web-api/Web-API-Document-querySelector--9e4e04059a.md) method
- [Document.querySelectorAll](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) method
- [NodeList.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/forEach) method

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors)

## See also

- [CSS pseudo-element module](Web-CSS-Guides-Pseudo-elements--65c0340b34.md)
- [CSS cascading and inheritance module](Web-CSS-Guides-Cascade--6872787679.md)
- [CSS nesting module](Web-CSS-Guides-Nesting--06bde183d7.md)
- [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
