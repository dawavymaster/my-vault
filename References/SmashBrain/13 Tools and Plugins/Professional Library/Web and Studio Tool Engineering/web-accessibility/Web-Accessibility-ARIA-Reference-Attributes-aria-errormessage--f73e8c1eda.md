---
title: 'MDN — ARIA: aria-errormessage attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-errormessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 956db3e3fbd5a81d76e48c63dd706deb061cae48afbd9095aff916433757619e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 763
---

# MDN — ARIA: aria-errormessage attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaErrorMessageElements property](../web-api/Web-API-Element-ariaErrorMessageElements--13b795ead9.md) · [ElementInternals: ariaErrorMessageElements property](../web-api/Web-API-ElementInternals-ariaErrorMessageElements--9c7ccb21f8.md) · [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-errormessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-errormessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-errormessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-errormessage`

## Reference text

The `aria-errormessage` attribute on an object identifies the element(s) that provides an error message for that object.

## Description

When there is a user-created error, you want to let the user know it exists and tell them how to fix it. There are two attributes you need to use: set [`aria-invalid="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) to define the object as being in an error state, then add the `aria-errormessage` attribute with the value being the `id` of the element (or elements) containing the error message text for that object.

The `aria-errormessage` attribute should only be used when the value of an object is not valid; when [`aria-invalid`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) is set to `true`. If the object is valid and you include the `aria-errormessage` attribute, make sure the element referenced is hidden, as the message it contains is not relevant.

When `aria-errormessage` is relevant, the element(s) it references must be visible so users can see or hear the error message.

Often times, you will want the element with the error message to be an [ARIA live region](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md), such as when an error message is displayed to users after they have provided an invalid value. The error message should describe what is wrong and inform the user what is required to make the object valid. Adding the error message as an ARIA live region informs assistive technologies that the user may benefit from the error message content even if the error message wouldn't otherwise be conveyed to the user.

Include a visible error message and link the invalid object with the `aria-errormessage` attribute if the failure is visually apparent and an explicit description of the error is necessary.

## Example

We create some styles to:

1. Hide all error messages,
2. Make invalid objects appear invalid, and
3. Show error messages that are siblings coming after an invalid object.

We use `aria-invalid="true"` to identify invalid objects:

```css
.errormessage {
  visibility: hidden;
}

[aria-invalid="true"] {
  outline: 2px solid red;
}

[aria-invalid="true"] ~ .errormessage {
  visibility: visible;
}
```

When an object is invalid, we use JavaScript to add `aria-invalid="true"`. The above CSS makes the `.errormessage` following an invalid object become visible.

```html
<p>
  <label for="email">Email address:</label>
  <input
    type="email"
    name="email"
    id="email"
    aria-invalid="true"
    aria-errormessage="err1" />
  <span id="err1" class="errormessage">Error: Enter a valid email address</span>
</p>
```

When we went from valid to invalid, the only JavaScript change for this example was an update to `aria-invalid` on the email input object. As the error message follows the input and becomes visible and available on the accessibility tree, we are able to keep our example simple. We could have also applied an [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) property or used a live region roles such as [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md).

## Values

- ID reference list
  - : The `id` or space-separated list of element `id`s that contain the error message for the current element.

## Associated interfaces

- [Element.ariaErrorMessageElements](../web-api/Web-API-Element-ariaErrorMessageElements--13b795ead9.md)
  - : The `ariaErrorMessageElements` property is part of each element's interface.
    Its value is an array of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-errormessage` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).
- [ElementInternals.ariaErrorMessageElements](../web-api/Web-API-ElementInternals-ariaErrorMessageElements--9c7ccb21f8.md)
  - : The `ariaErrorMessageElements` property is part of each custom element's interface.
    Its value is an array of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-errormessage` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).

## Associated roles

Used in roles:

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)

Inherits from roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-errormessage)

## See also

- CSS [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudoclass
- [`aria-invalid`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)
- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
