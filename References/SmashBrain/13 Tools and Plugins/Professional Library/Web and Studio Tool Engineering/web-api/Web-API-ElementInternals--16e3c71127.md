---
title: MDN — ElementInternals
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 52231d0b9629c9bf9e07dcba9393db410675db0748492f466f460dc41147cc60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2173
---

# MDN — ElementInternals

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomStateSet](Web-API-CustomStateSet--c131601623.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element: ariaActiveDescendantElement property](Web-API-ElementInternals-ariaActiveDescendantElement--bd3fdaad0d.md) · [ElementInternals: ariaAtomic property](Web-API-ElementInternals-ariaAtomic--0840b3fae4.md) · [ElementInternals: ariaAutoComplete property](Web-API-ElementInternals-ariaAutoComplete--a94ef1574d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ElementInternals`

## Reference text

The **`ElementInternals`** interface of the [Document Object Model](Web-API-Document_Object_Model--aeb1a18583.md) gives web developers a way to allow custom elements to fully participate in HTML forms. It provides utilities for working with these elements in the same way you would work with any standard HTML form element, and also exposes the [Accessibility Object Model](https://wicg.github.io/aom/explainer.html) to the element.

## Constructor

This interface has no constructor. An `ElementInternals` object is returned when calling [HTMLElement.attachInternals()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attachInternals).

## Instance properties

- [ElementInternals.shadowRoot](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/shadowRoot) *[read-only]*
  - : Returns the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) object associated with this element.
- [ElementInternals.form](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/form) *[read-only]*
  - : Returns the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) associated with this element.
- [ElementInternals.states](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/states) *[read-only]*
  - : Returns the [CustomStateSet](Web-API-CustomStateSet--c131601623.md) associated with this element.
- [ElementInternals.willValidate](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/willValidate) *[read-only]*
  - : A boolean value which returns true if the element is a submittable element that is a candidate for
    [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md).
- [ElementInternals.validity](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/validity) *[read-only]*
  - : Returns a [ValidityState](Web-API-ValidityState--8e18cc259e.md) object which represents the different validity states the element can be in, with respect to constraint validation.
- [ElementInternals.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/validationMessage) *[read-only]*
  - : A string containing the validation message of this element.
- [ElementInternals.labels](Web-API-ElementInternals-labels--cdeb8f8e6b.md) *[read-only]*
  - : Returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of all of the label elements associated with this element.

### Instance properties included from ARIA

The `ElementInternals` interface also includes the following properties.

> [!NOTE]
> These are included in order that default accessibility semantics can be defined on a custom element. These may be overwritten by author-defined attributes, but ensure that default semantics are retained should the author delete those attributes, or fail to add them at all. For more information see the [Accessibility Object Model explainer](https://wicg.github.io/aom/explainer.html#default-semantics-for-custom-elements-via-the-elementinternals-object).

- [ElementInternals.ariaAtomic](Web-API-ElementInternals-ariaAtomic--0840b3fae4.md)
  - : A string reflecting the [`aria-atomic`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) attribute, which indicates whether assistive technologies will present all, or only parts of, the changed region based on the change notifications defined by the [`aria-relevant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md) attribute.
- [ElementInternals.ariaAutoComplete](Web-API-ElementInternals-ariaAutoComplete--a94ef1574d.md)
  - : A string reflecting the [`aria-autocomplete`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) attribute, which indicates whether inputting text could trigger display of one or more predictions of the user's intended value for a combobox, searchbox, or textbox and specifies how predictions would be presented if they were made.
- [ElementInternals.ariaBrailleLabel](Web-API-ElementInternals-ariaBrailleLabel--1e6fc54e44.md)
  - : A string reflecting the [`aria-braillelabel`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md) attribute, which defines the braille label of the element.
- [ElementInternals.ariaBrailleRoleDescription](Web-API-ElementInternals-ariaBrailleRoleDescription--e797e1a047.md)
  - : A string reflecting the [`aria-brailleroledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) attribute, which defines the ARIA braille role description of the element.
- [ElementInternals.ariaBusy](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBusy)
  - : A string reflecting the [`aria-busy`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) attribute, which indicates whether an element is being modified, as assistive technologies may want to wait until the modifications are complete before exposing them to the user.
- [ElementInternals.ariaChecked](Web-API-ElementInternals-ariaChecked--782d7b05d0.md)
  - : A string reflecting the [`aria-checked`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute, which indicates the current "checked" state of checkboxes, radio buttons, and other widgets that have a checked state.
- [ElementInternals.ariaColCount](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColCount)
  - : A string reflecting the [`aria-colcount`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) attribute, which defines the number of columns in a table, grid, or treegrid.
- [ElementInternals.ariaColIndex](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColIndex)
  - : A string reflecting the [`aria-colindex`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) attribute, which defines an element's column index or position with respect to the total number of columns within a table, grid, or treegrid.
- [ElementInternals.ariaColIndexText](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColIndexText)
  - : A string reflecting the [`aria-colindextext`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colindextext--9992781240.md) attribute, which defines a human-readable text alternative of aria-colindex.
- [ElementInternals.ariaColSpan](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColSpan)
  - : A string reflecting the [`aria-colspan`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) attribute, which defines the number of columns spanned by a cell or gridcell within a table, grid, or treegrid.
- [ElementInternals.ariaCurrent](Web-API-ElementInternals-ariaCurrent--02352af672.md)
  - : A string reflecting the [`aria-current`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md) attribute, which indicates the element that represents the current item within a container or set of related elements.
- [ElementInternals.ariaDescription](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDescription)
  - : A string reflecting the [`aria-description`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md) attribute, which defines a string value that describes or annotates the current ElementInternals.
- [ElementInternals.ariaDisabled](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDisabled)
  - : A string reflecting the [`aria-disabled`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) attribute, which indicates that the element is perceivable but disabled, so it is not editable or otherwise operable.
- [ElementInternals.ariaExpanded](Web-API-ElementInternals-ariaExpanded--0f4716ec61.md)
  - : A string reflecting the [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute, which indicates whether a grouping element owned or controlled by this element is expanded or collapsed.
- [ElementInternals.ariaHasPopup](Web-API-ElementInternals-ariaHasPopup--ea4cd2df2d.md)
  - : A string reflecting the [`aria-haspopup`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) attribute, which indicates the availability and type of interactive popup element, such as menu or dialog, that can be triggered by an ElementInternals.
- [ElementInternals.ariaHidden](Web-API-ElementInternals-ariaHidden--11f6afcdc0.md)
  - : A string reflecting the [`aria-hidden`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) attribute, which indicates whether the element is exposed to an accessibility API.
- [ElementInternals.ariaInvalid](Web-API-ElementInternals-ariaInvalid--1f9f5dd10c.md)
  - : A string reflecting the [`aria-invalid`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) attribute, which indicates the entered value does not conform to the format expected by the application.
- [ElementInternals.ariaKeyShortcuts](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaKeyShortcuts)
  - : A string reflecting the [`aria-keyshortcuts`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-keyshortcuts--2bed7b3600.md) attribute, which indicates keyboard shortcuts that an author has implemented to activate or give focus to an object.
- [ElementInternals.ariaLabel](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLabel)
  - : A string reflecting the [`aria-label`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute, which defines a string value that labels the current object.
- [ElementInternals.ariaLevel](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLevel)
  - : A string reflecting the [`aria-level`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) attribute, which defines the hierarchical level of an element within a structure.
- [ElementInternals.ariaLive](Web-API-ElementInternals-ariaLive--89c490749d.md)
  - : A string reflecting the [`aria-live`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attribute, which indicates that an element will be updated, and describes the types of updates the user agents, assistive technologies, and user can expect from the live region.
- [ElementInternals.ariaModal](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaModal)
  - : A string reflecting the [`aria-modal`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md) attribute, which indicates whether an element is modal when displayed.
- [ElementInternals.ariaMultiLine](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaMultiLine)
  - : A string reflecting the [`aria-multiline`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-multiline--deeed92077.md) attribute, which indicates whether a text box accepts multiple lines of input or only a single line.
- [ElementInternals.ariaMultiSelectable](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaMultiSelectable)
  - : A string reflecting the [`aria-multiselectable`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md) attribute, which indicates that the user may select more than one item from the current selectable descendants.
- [ElementInternals.ariaOrientation](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOrientation)
  - : A string reflecting the [`aria-orientation`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) attribute, which indicates whether the element's orientation is horizontal, vertical, or unknown/ambiguous.
- [ElementInternals.ariaPlaceholder](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaPlaceholder)
  - : A string reflecting the [`aria-placeholder`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-placeholder--899f76582d.md) attribute, which defines a short hint intended to aid the user with data entry when the control has no value.
- [ElementInternals.ariaPosInSet](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaPosInSet)
  - : A string reflecting the [`aria-posinset`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) attribute, which defines an element's number or position in the current set of listitems or treeitems.
- [ElementInternals.ariaPressed](Web-API-ElementInternals-ariaPressed--6e0a3dd454.md)
  - : A string reflecting the [`aria-pressed`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) attribute, which indicates the current "pressed" state of toggle buttons.
- [ElementInternals.ariaReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaReadOnly)
  - : A string reflecting the [`aria-readonly`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md) attribute, which indicates that the element is not editable, but is otherwise operable.
- [ElementInternals.ariaRelevant](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRelevant) [Upstream template: Non-standard_Inline]
  - : A string reflecting the [`aria-relevant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md) attribute, which indicates what notifications the user agent will trigger when the accessibility tree within a live region is modified. This is used to describe what changes in an `aria-live` region are relevant and should be announced.
- [ElementInternals.ariaRequired](Web-API-ElementInternals-ariaRequired--4743c8376d.md)
  - : A string reflecting the [`aria-required`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md) attribute, which indicates that user input is required on the element before a form may be submitted.
- [ElementInternals.role](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/role)
  - : A string which contains an ARIA role. A full list of ARIA roles can be found on the [ARIA techniques page](../web-accessibility/Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md).
- [ElementInternals.ariaRoleDescription](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRoleDescription)
  - : A string reflecting the [`aria-roledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) attribute, which defines a human-readable, author-localized description for the role of an Element.
- [ElementInternals.ariaRowCount](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowCount)
  - : A string reflecting the [`aria-rowcount`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) attribute, which defines the total number of rows in a table, grid, or treegrid.
- [ElementInternals.ariaRowIndex](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowIndex)
  - : A string reflecting the [`aria-rowindex`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) attribute, which defines an element's row index or position with respect to the total number of rows within a table, grid, or treegrid.
- [ElementInternals.ariaRowIndexText](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowIndexText)
  - : A string reflecting the [`aria-rowindextext`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowindextext--bf600e4412.md) attribute, which defines a human-readable text alternative of aria-rowindex.
- [ElementInternals.ariaRowSpan](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowSpan)
  - : A string reflecting the [`aria-rowspan`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md) attribute, which defines the number of rows spanned by a cell or gridcell within a table, grid, or treegrid.
- [ElementInternals.ariaSelected](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSelected)
  - : A string reflecting the [`aria-selected`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) attribute, which indicates the current "selected" state of elements that have a selected state.
- [ElementInternals.ariaSetSize](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSetSize)
  - : A string reflecting the [`aria-setsize`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) attribute, which defines the number of items in the current set of listitems or treeitems.
- [ElementInternals.ariaSort](Web-API-ElementInternals-ariaSort--75eed7775a.md)
  - : A string reflecting the [`aria-sort`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) attribute, which indicates if items in a table or grid are sorted in ascending or descending order.
- [ElementInternals.ariaValueMax](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueMax)
  - : A string reflecting the [`aria-valueMax`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) attribute, which defines the maximum allowed value for a range widget.
- [ElementInternals.ariaValueMin](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueMin)
  - : A string reflecting the [`aria-valueMin`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) attribute, which defines the minimum allowed value for a range widget.
- [ElementInternals.ariaValueNow](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueNow)
  - : A string reflecting the [`aria-valueNow`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) attribute, which defines the current value for a range widget.
- [ElementInternals.ariaValueText](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueText)
  - : A string reflecting the [`aria-valuetext`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md) attribute, which defines the human-readable text alternative of aria-valuenow for a range widget.

#### Instance properties reflected from ARIA element references

The properties reflect the elements specified by `id` reference in the corresponding attributes, but with some caveats. See [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide for more information.

- [ElementInternals.ariaActiveDescendantElement](Web-API-ElementInternals-ariaActiveDescendantElement--bd3fdaad0d.md)
  - : An element that represents the current active element when focus is on a [`composite`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md) widget, [`combobox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`textbox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), [`group`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md), or [`application`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md).
    Reflects the [`aria-activedescendant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) attribute.
- [ElementInternals.ariaControlsElements](Web-API-ElementInternals-ariaControlsElements--2909cf6f7d.md)
  - : An array of elements whose contents or presence are controlled by the element it is applied to.
    Reflects the [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute.
- [ElementInternals.ariaDescribedByElements](Web-API-ElementInternals-ariaDescribedByElements--8ed319e5c9.md)
  - : An array of elements that contain the accessible description for the element it is applied to.
    Reflects the [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute.
- [ElementInternals.ariaDetailsElements](Web-API-ElementInternals-ariaDetailsElements--e5bb73f7b3.md)
  - : An array of elements that provide accessible details for the element it is applied to.
    Reflects the [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute.
- [ElementInternals.ariaErrorMessageElements](Web-API-ElementInternals-ariaErrorMessageElements--9c7ccb21f8.md)
  - : An array of elements that provide an error message for the element it is applied to.
    Reflects the [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute.
- [ElementInternals.ariaFlowToElements](Web-API-ElementInternals-ariaFlowToElements--8fd367d19a.md)
  - : An array of elements that identify the next element (or elements) in an alternate reading order of content, overriding the general default reading order at the user's discretion.
    Reflects the [`aria-flowto`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) attribute.
- [ElementInternals.ariaLabelledByElements](Web-API-ElementInternals-ariaLabelledByElements--3e8ffa6817.md)
  - : An array of elements that provide the accessible name for the element it is applied to.
    Reflects the [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute.
- [ElementInternals.ariaOwnsElements](Web-API-ElementInternals-ariaOwnsElements--9907d1eb85.md)
  - : An array of elements owned by the element this is applied to.
    This is used to define a visual, functional, or contextual relationship between a parent and its child elements when the DOM hierarchy cannot be used to represent the relationship.
    Reflects the [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute.

## Instance methods

- [ElementInternals.setFormValue()](Web-API-ElementInternals-setFormValue--cc853fc13c.md)
  - : Sets the element's submission value and state, communicating these to the user agent.
- [ElementInternals.setValidity()](Web-API-ElementInternals-setValidity--c57ecdc227.md)
  - : Sets the validity of the element.
- [ElementInternals.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/checkValidity)
  - : Checks if an element meets any [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) rules applied to it.
- [ElementInternals.reportValidity()](Web-API-ElementInternals-reportValidity--f02449ee2b.md)
  - : Checks if an element meets any [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) rules applied to it, and also sends a validation message to the user agent.

## Examples

The following example demonstrates how to create a custom form-associated element with [HTMLElement.attachInternals](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attachInternals).

```js
class CustomCheckbox extends HTMLElement {
  static formAssociated = true;

  constructor() {
    super();
    this.internals_ = this.attachInternals();
  }

  // …
}

window.customElements.define("custom-checkbox", CustomCheckbox);

let element = document.createElement("custom-checkbox");
let form = document.createElement("form");

// Append element to form to associate it
form.appendChild(element);

console.log(element.internals_.form);
// expected output: <form><custom-checkbox></custom-checkbox></form>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals)

## See also

- [More capable form controls](https://web.dev/articles/more-capable-form-controls) via web.dev (2019)
- [Creating custom form controls with ElementInternals](https://css-tricks.com/creating-custom-form-controls-with-elementinternals/) via CSS-tricks (2021)
