---
title: MDN — ARIA states and properties (attributes)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f71842b7742b25f6bb89108b282a4cda40516882412f3d37098fc6be6179337
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1086
---

# MDN — ARIA states and properties (attributes)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using ARIA: Roles, states, and properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-atomic attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) · [ARIA: aria-autocomplete attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) · [ARIA: aria-busy attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This page lists reference pages covering all the <abbr>WAI-ARIA</abbr> attributes discussed on MDN.

<abbr>ARIA</abbr> attributes enable modifying an element's states and properties as defined in the accessibility tree.

> [!NOTE]
> ARIA only modifies the accessibility tree, modifying how assistive technology presents the content to your users. ARIA doesn't change anything about an element's function or behavior. When not using semantic HTML elements for their intended purpose and default functionality, you must use JavaScript to manage behavior, focus, and ARIA states.

## ARIA attribute types

There are 4 categories of ARIA states and properties:

### Widget attributes

- [`aria-autocomplete`](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md)
- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)
- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
- [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md)
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)
- [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md)
- [`aria-invalid`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
- [`aria-level`](Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md)
- [`aria-modal`](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md)
- [`aria-multiline`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiline--deeed92077.md)
- [`aria-multiselectable`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md)
- [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md)
- [`aria-placeholder`](Web-Accessibility-ARIA-Reference-Attributes-aria-placeholder--899f76582d.md)
- [`aria-pressed`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md)
- [`aria-readonly`](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md)
- [`aria-required`](Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md)
- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
- [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md)
- [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md)
- [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md)
- [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)
- [`aria-valuetext`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md)

### Live region attributes

- [`aria-busy`](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md)
- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
- [`aria-relevant`](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md)
- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)

### Drag-and-Drop attributes

- [`aria-dropeffect`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-dropeffect)
- [`aria-grabbed`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-grabbed)

### Relationship attributes

- [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md)
- [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md)
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md)
- [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md)
- [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md)
- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
- [`aria-description`](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md)
- [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md)
- [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- [`aria-flowto`](Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md)
- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
- [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)
- [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md)
- [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md)
- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)
- [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md)
- [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md)

## Global ARIA attributes

Some states and properties apply to all HTML elements regardless of whether an ARIA role is applied. These are defined as "Global" attributes. Global states and properties are supported by all roles and base markup elements.

Many of the above attributes are global, meaning they can be included on any element unless specifically disallowed:

- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)
- [`aria-busy`](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md)
- [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md)
- [`aria-current`](Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md)
- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
- [`aria-description`](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md)
- [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md)
- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
- [`aria-dropeffect`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-dropeffect)
- [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- [`aria-flowto`](Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md)
- [`aria-grabbed`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-grabbed)
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)
- [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md)
- [`aria-invalid`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)
- [`aria-keyshortcuts`](Web-Accessibility-ARIA-Reference-Attributes-aria-keyshortcuts--2bed7b3600.md)
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
- [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)
- [`aria-relevant`](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md)
- [`aria-roledescription`](Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md)

By "specifically disallowed," all the above attributes are global except for the `aria-label` and `aria-labelledby` properties, which are not allowed on elements with role [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) nor its synonym [`none`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role) role.

## Index of states and properties

The following are the reference pages covering the <abbr>WAI-ARIA</abbr> states and properties described on <abbr>MDN</abbr>.

[MDN SubpagesWithSummaries](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes)

## See also

- [Using ARIA: roles, states, and properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md)
