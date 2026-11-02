---
title: MDN — Element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 81df4ec0554c374544a7341f559cbe86bfe63c98a7b96c859faf4354550adc00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 4548
---

# MDN — Element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [DOMQuad](Web-API-DOMQuad--348fa29369.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Element`

## Reference text

**`Element`** is the most general base class from which all element objects (i.e., objects that represent elements) in a [Document](Web-API-Document--50ea3a2869.md) inherit. It only has methods and properties common to all kinds of elements. More specific classes inherit from `Element`.

For example, the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface is the base interface for HTML elements. Similarly, the [SVGElement](Web-API-SVGElement--3f498e5b8b.md) interface is the basis for all SVG elements, and the [MathMLElement](Web-API-MathMLElement--ec053b97fe.md) interface is the base interface for MathML elements. Most functionality is specified further down the class hierarchy.

Languages outside the realm of the Web platform, like XUL through the `XULElement` interface, also implement `Element`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element)

## Instance properties

_`Element` inherits properties from its parent interface, [Node](Web-API-Node--b814dc1657.md), and by extension that interface's parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Element.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Element/activeViewTransition) *[read-only]* *[experimental]*
  - : Returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) instance representing the [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) currently active on an element.
- [Element.assignedSlot](Web-API-Element-assignedSlot--d8dc5e4e7c.md) *[read-only]*
  - : Returns a [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) representing the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) the node is inserted in.
- [Element.attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes) *[read-only]*
  - : Returns a [NamedNodeMap](Web-API-NamedNodeMap--5017339028.md) object containing the assigned attributes of the corresponding HTML element.
- [Element.childElementCount](https://developer.mozilla.org/en-US/docs/Web/API/Element/childElementCount) *[read-only]*
  - : Returns the number of child elements of this element.
- [Element.children](https://developer.mozilla.org/en-US/docs/Web/API/Element/children) *[read-only]*
  - : Returns the child elements of this element.
- [Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList) *[read-only]*
  - : Returns a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) containing the list of class attributes.
- [Element.className](Web-API-Element-className--599118da3e.md)
  - : A string representing the class of the element.
- [Element.clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight) *[read-only]*
  - : Returns a number representing the inner height of the element.
- [Element.clientLeft](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientLeft) *[read-only]*
  - : Returns a number representing the width of the left border of the element.
- [Element.clientTop](Web-API-Element-clientTop--cb6fb8fa83.md) *[read-only]*
  - : Returns a number representing the width of the top border of the element.
- [Element.clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth) *[read-only]*
  - : Returns a number representing the inner width of the element.
- [Element.currentCSSZoom](Web-API-Element-currentCSSZoom--64b8a00da1.md) *[read-only]*
  - : A number indicating the effective zoom size of the element, or 1.0 if the element is not rendered.
- [Element.customElementRegistry](Web-API-Element-customElementRegistry--0eb5229d6e.md) *[read-only]*
  - : The [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object associated with this element, or `null` if one has not been set.
- [Element.elementTiming](https://developer.mozilla.org/en-US/docs/Web/API/Element/elementTiming) *[experimental]*
  - : A string reflecting the [`elementtiming`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/elementtiming) attribute which marks an element for observation in the [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) API.
- [Element.firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/firstElementChild) *[read-only]*
  - : Returns the first child element of this element.
- [Element.id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id)
  - : A string representing the id of the element.
- [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md)
  - : A string representing the markup of the element's content.
- [Element.lastElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/lastElementChild) *[read-only]*
  - : Returns the last child element of this element.
- [Element.localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName) *[read-only]*
  - : A string representing the local part of the qualified name of the element.
- [Element.namespaceURI](Web-API-Element-namespaceURI--f5974ad9cb.md) *[read-only]*
  - : The namespace URI of the element, or `null` if it is no namespace.
- [Element.nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/nextElementSibling) *[read-only]*
  - : An `Element`, the element immediately following the given one in the tree, or `null` if there's no sibling node.
- [Element.outerHTML](Web-API-Element-outerHTML--634aa33351.md)
  - : A string representing the markup of the element including its content. When used as a setter, replaces the element with nodes parsed from the given string.
- [Element.part](Web-API-Element-part--05bdf80c59.md) *[read-only]*
  - : Represents the part identifier(s) of the element (i.e., set using the `part` attribute), returned as a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md).
- [Element.prefix](https://developer.mozilla.org/en-US/docs/Web/API/Element/prefix) *[read-only]*
  - : A string representing the namespace prefix of the element, or `null` if no prefix is specified.
- [Element.previousElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/previousElementSibling) *[read-only]*
  - : An `Element`, the element immediately preceding the given one in the tree, or `null` if there is no sibling element.
- [Element.scrollHeight](Web-API-Element-scrollHeight--b28b5ce8db.md) *[read-only]*
  - : Returns a number representing the scroll view height of an element.
- [Element.scrollLeft](Web-API-Element-scrollLeft--90816433f1.md)
  - : A number representing the left scroll offset of the element.
- [Element.scrollLeftMax](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollLeftMax) [Upstream template: Non-standard_Inline] *[read-only]*
  - : Returns a number representing the maximum left scroll offset possible for the element.
- [Element.scrollTop](Web-API-Element-scrollTop--36fc8b47d3.md)
  - : A number representing number of pixels the top of the element is scrolled vertically.
- [Element.scrollTopMax](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollTopMax) [Upstream template: Non-standard_Inline] *[read-only]*
  - : Returns a number representing the maximum top scroll offset possible for the element.
- [Element.scrollWidth](Web-API-Element-scrollWidth--f423a006c0.md) *[read-only]*
  - : Returns a number representing the scroll view width of the element.
- [Element.shadowRoot](Web-API-Element-shadowRoot--b736c65181.md) *[read-only]*
  - : Returns the open shadow root that is hosted by the element, or null if no open shadow root is present.
- [Element.slot](Web-API-Element-slot--1ead5e3c51.md)
  - : Returns the name of the shadow DOM slot the element is inserted in.
- [Element.tagName](Web-API-Element-tagName--6262c95438.md) *[read-only]*
  - : Returns a string with the name of the tag for the given element.

### Instance properties included from ARIA

_The `Element` interface also includes the following properties._

- [Element.ariaAtomic](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaAtomic)
  - : A string reflecting the [`aria-atomic`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) attribute, which indicates whether assistive technologies will present all, or only parts of, the changed region based on the change notifications defined by the [`aria-relevant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md) attribute.
- [Element.ariaAutoComplete](Web-API-Element-ariaAutoComplete--941f45fcaa.md)
  - : A string reflecting the [`aria-autocomplete`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) attribute, which indicates whether inputting text could trigger display of one or more predictions of the user's intended value for a combobox, searchbox, or textbox and specifies how predictions would be presented if they were made.
- [Element.ariaBrailleLabel](Web-API-Element-ariaBrailleLabel--0f8a95a6e2.md)
  - : A string reflecting the [`aria-braillelabel`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md) attribute, which defines the braille label of the element.
- [Element.ariaBrailleRoleDescription](Web-API-Element-ariaBrailleRoleDescription--ebea230626.md)
  - : A string reflecting the [`aria-brailleroledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) attribute, which defines the ARIA braille role description of the element.
- [Element.ariaBusy](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaBusy)
  - : A string reflecting the [`aria-busy`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) attribute, which indicates whether an element is being modified, as assistive technologies may want to wait until the modifications are complete before exposing them to the user.
- [Element.ariaChecked](Web-API-Element-ariaChecked--24b866a9e2.md)
  - : A string reflecting the [`aria-checked`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute, which indicates the current "checked" state of checkboxes, radio buttons, and other widgets that have a checked state.
- [Element.ariaColCount](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColCount)
  - : A string reflecting the [`aria-colcount`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) attribute, which defines the number of columns in a table, grid, or treegrid.
- [Element.ariaColIndex](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndex)
  - : A string reflecting the [`aria-colindex`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) attribute, which defines an element's column index or position with respect to the total number of columns within a table, grid, or treegrid.
- [Element.ariaColIndexText](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndexText)
  - : A string reflecting the [`aria-colindextext`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colindextext--9992781240.md) attribute, which defines a human-readable text alternative of aria-colindex.
- [Element.ariaColSpan](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColSpan)
  - : A string reflecting the [`aria-colspan`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) attribute, which defines the number of columns spanned by a cell or gridcell within a table, grid, or treegrid.
- [Element.ariaCurrent](Web-API-Element-ariaCurrent--c66653edf2.md)
  - : A string reflecting the [`aria-current`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md) attribute, which indicates the element that represents the current item within a container or set of related elements.
- [Element.ariaDescription](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDescription)
  - : A string reflecting the [`aria-description`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md) attribute, which defines a string value that describes or annotates the current element.
- [Element.ariaDisabled](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDisabled)
  - : A string reflecting the [`aria-disabled`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) attribute, which indicates that the element is perceivable but disabled, so it is not editable or otherwise operable.
- [Element.ariaExpanded](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaExpanded)
  - : A string reflecting the [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute, which indicates whether a grouping element owned or controlled by this element is expanded or collapsed.
- [Element.ariaHasPopup](Web-API-Element-ariaHasPopup--60108cde70.md)
  - : A string reflecting the [`aria-haspopup`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) attribute, which indicates the availability and type of interactive popup element, such as menu or dialog, that can be triggered by an element.
- [Element.ariaHidden](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaHidden)
  - : A string reflecting the [`aria-hidden`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) attribute, which indicates whether the element is exposed to an accessibility API.
- [Element.ariaInvalid](Web-API-Element-ariaInvalid--92b56da042.md)
  - : A string reflecting the [`aria-invalid`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) attribute, which indicates the entered value does not conform to the format expected by the application.
- [Element.ariaKeyShortcuts](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaKeyShortcuts)
  - : A string reflecting the [`aria-keyshortcuts`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-keyshortcuts--2bed7b3600.md) attribute, which indicates keyboard shortcuts that an author has implemented to activate or give focus to an element.
- [Element.ariaLabel](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabel)
  - : A string reflecting the [`aria-label`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute, which defines a string value that labels the current element.
- [Element.ariaLevel](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLevel)
  - : A string reflecting the [`aria-level`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) attribute, which defines the hierarchical level of an element within a structure.
- [Element.ariaLive](Web-API-Element-ariaLive--6d51a6c501.md)
  - : A string reflecting the [`aria-live`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attribute, which indicates that an element will be updated, and describes the types of updates the user agents, assistive technologies, and user can expect from the live region.
- [Element.ariaModal](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaModal)
  - : A string reflecting the [`aria-modal`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md) attribute, which indicates whether an element is modal when displayed.
- [Element.ariaMultiLine](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaMultiLine)
  - : A string reflecting the [`aria-multiline`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-multiline--deeed92077.md) attribute, which indicates whether a text box accepts multiple lines of input or only a single line.
- [Element.ariaMultiSelectable](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaMultiSelectable)
  - : A string reflecting the [`aria-multiselectable`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md) attribute, which indicates that the user may select more than one item from the current selectable descendants.
- [Element.ariaOrientation](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOrientation)
  - : A string reflecting the [`aria-orientation`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) attribute, which indicates whether the element's orientation is horizontal, vertical, or unknown/ambiguous.
- [Element.ariaPlaceholder](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPlaceholder)
  - : A string reflecting the [`aria-placeholder`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-placeholder--899f76582d.md) attribute, which defines a short hint intended to aid the user with data entry when the control has no value.
- [Element.ariaPosInSet](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPosInSet)
  - : A string reflecting the [`aria-posinset`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) attribute, which defines an element's number or position in the current set of listitems or treeitems.
- [Element.ariaPressed](Web-API-Element-ariaPressed--7737b325d5.md)
  - : A string reflecting the [`aria-pressed`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) attribute, which indicates the current "pressed" state of toggle buttons.
- [Element.ariaReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaReadOnly)
  - : A string reflecting the [`aria-readonly`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md) attribute, which indicates that the element is not editable, but is otherwise operable.
- [Element.ariaRelevant](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRelevant) [Upstream template: Non-standard_Inline]
  - : A string reflecting the [`aria-relevant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md) attribute, which indicates what notifications the user agent will trigger when the accessibility tree within a live region is modified. This is used to describe what changes in an `aria-live` region are relevant and should be announced.
- [Element.ariaRequired](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRequired)
  - : A string reflecting the [`aria-required`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md) attribute, which indicates that user input is required on the element before a form may be submitted.
- [Element.ariaRoleDescription](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRoleDescription)
  - : A string reflecting the [`aria-roledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) attribute, which defines a human-readable, author-localized description for the role of an element.
- [Element.ariaRowCount](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowCount)
  - : A string reflecting the [`aria-rowcount`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) attribute, which defines the total number of rows in a table, grid, or treegrid.
- [Element.ariaRowIndex](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowIndex)
  - : A string reflecting the [`aria-rowindex`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) attribute, which defines an element's row index or position with respect to the total number of rows within a table, grid, or treegrid.
- [Element.ariaRowIndexText](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowIndexText)
  - : A string reflecting the [`aria-rowindextext`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowindextext--bf600e4412.md) attribute, which defines a human-readable text alternative of aria-rowindex.
- [Element.ariaRowSpan](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowSpan)
  - : A string reflecting the [`aria-rowspan`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md) attribute, which defines the number of rows spanned by a cell or gridcell within a table, grid, or treegrid.
- [Element.ariaSelected](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSelected)
  - : A string reflecting the [`aria-selected`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) attribute, which indicates the current "selected" state of elements that have a selected state.
- [Element.ariaSetSize](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSetSize)
  - : A string reflecting the [`aria-setsize`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) attribute, which defines the number of items in the current set of listitems or treeitems.
- [Element.ariaSort](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSort)
  - : A string reflecting the [`aria-sort`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) attribute, which indicates if items in a table or grid are sorted in ascending or descending order.
- [Element.ariaValueMax](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueMax)
  - : A string reflecting the [`aria-valueMax`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) attribute, which defines the maximum allowed value for a range widget.
- [Element.ariaValueMin](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueMin)
  - : A string reflecting the [`aria-valueMin`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) attribute, which defines the minimum allowed value for a range widget.
- [Element.ariaValueNow](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueNow)
  - : A string reflecting the [`aria-valueNow`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) attribute, which defines the current value for a range widget.
- [Element.ariaValueText](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueText)
  - : A string reflecting the [`aria-valuetext`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md) attribute, which defines the human-readable text alternative of `aria-valuenow` for a range widget.
- [Element.role](Web-API-Element-role--8326bf91d2.md)
  - : A string reflecting the explicitly set [`role`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) attribute, which provides the semantic role of the element.

#### Instance properties reflected from ARIA element references

The properties reflect the elements specified by `id` reference in the corresponding attributes, but with some caveats. See [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide for more information.

- [Element.ariaActiveDescendantElement](Web-API-Element-ariaActiveDescendantElement--b6debe5324.md)
  - : An element that represents the current active element when focus is on a [`composite`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md) widget, [`combobox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`textbox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), [`group`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md), or [`application`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md).
    Reflects the [`aria-activedescendant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) attribute.
- [Element.ariaControlsElements](Web-API-Element-ariaControlsElements--080d43359d.md)
  - : An array of elements whose contents or presence are controlled by the element it is applied to.
    Reflects the [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute.
- [Element.ariaDescribedByElements](Web-API-Element-ariaDescribedByElements--57840b56b6.md)
  - : An array of elements that contain the accessible description for the element it is applied to.
    Reflects the [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute.
- [Element.ariaDetailsElements](Web-API-Element-ariaDetailsElements--cca143aa51.md)
  - : An array of elements that provide accessible details for the element it is applied to.
    Reflects the [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute.
- [Element.ariaErrorMessageElements](Web-API-Element-ariaErrorMessageElements--13b795ead9.md)
  - : An array of elements that provide an error message for the element it is applied to.
    Reflects the [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute.
- [Element.ariaFlowToElements](Web-API-Element-ariaFlowToElements--e09c7e9e12.md)
  - : An array of elements that identify the next element (or elements) in an alternate reading order of content, overriding the general default reading order at the user's discretion.
    Reflects the [`aria-flowto`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) attribute.
- [Element.ariaLabelledByElements](Web-API-Element-ariaLabelledByElements--d826a0aa97.md)
  - : An array of elements that provide the accessible name for the element it is applied to.
    Reflects the [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute.
- [Element.ariaOwnsElements](Web-API-Element-ariaOwnsElements--ca57c353e1.md)
  - : An array of elements owned by the element this is applied to.
    This is used to define a visual, functional, or contextual relationship between a parent and its child elements when the DOM hierarchy cannot be used to represent the relationship.
    Reflects the [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute.

## Instance methods

_`Element` inherits methods from its parents [Node](Web-API-Node--b814dc1657.md), and its own parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Element.after()](https://developer.mozilla.org/en-US/docs/Web/API/Element/after)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the `Element`'s parent, just after the `Element`.
- [Element.animate()](Web-API-Element-animate--327b01fe89.md)
  - : A shortcut method to create and run an animation on an element. Returns the created Animation object instance.
- [Element.ariaNotify()](Web-API-Element-ariaNotify--4c0d40e7ff.md)
  - : Specifies that a given string of text should be announced by a screen reader.
- [Element.append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings after the last child of the element.
- [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md)
  - : Attaches a shadow DOM tree to the specified element and returns a reference to its [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md).
- [Element.before()](https://developer.mozilla.org/en-US/docs/Web/API/Element/before)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the `Element`'s parent, just before the `Element`.
- [Element.checkVisibility()](Web-API-Element-checkVisibility--1c22de7f2a.md)
  - : Returns whether an element is expected to be visible or not based on configurable checks.
- [Element.closest()](Web-API-Element-closest--1bcde5569c.md)
  - : Returns the `Element` which is the closest ancestor of the current element (or the current element itself) which matches the selectors given in parameter.
- [Element.computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md)
  - : Returns a [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md) interface which provides a read-only representation of a CSS declaration block that is an alternative to [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md).
- [Element.getAnimations()](Web-API-Element-getAnimations--d93d2be750.md)
  - : Returns an array of Animation objects currently active on the element.
- [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md)
  - : Retrieves the value of the named attribute from the current node and returns it as a string.
- [Element.getAttributeNames()](Web-API-Element-getAttributeNames--0fa7b0e232.md)
  - : Returns an array of attribute names from the current element.
- [Element.getAttributeNode()](Web-API-Element-getAttributeNode--0acca8810c.md)
  - : Retrieves the node representation of the named attribute from the current node and returns it as an [Attr](Web-API-Attr--cccf5b5864.md).
- [Element.getAttributeNodeNS()](Web-API-Element-getAttributeNodeNS--dd178cac50.md)
  - : Retrieves the node representation of the attribute with the specified name and namespace, from the current node and returns it as an [Attr](Web-API-Attr--cccf5b5864.md).
- [Element.getAttributeNS()](Web-API-Element-getAttributeNS--a7e44bd6f7.md)
  - : Retrieves the value of the attribute with the specified namespace and name from the current node and returns it as a string.
- [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md)
  - : Returns the size of an element and its position relative to the viewport.
- [Element.getBoxQuads()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoxQuads) *[experimental]*
  - : Returns a list of [DOMQuad](Web-API-DOMQuad--348fa29369.md) objects representing the CSS fragments of the node.
- [Element.getClientRects()](Web-API-Element-getClientRects--359330b661.md)
  - : Returns a collection of rectangles that indicate the bounding rectangles for each line of text in a client.
- [Element.getElementsByClassName()](Web-API-Element-getElementsByClassName--e9c2e547a7.md)
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) that contains all descendants of the current element that possess the list of classes given in the parameter.
- [Element.getElementsByTagName()](Web-API-Element-getElementsByTagName--0b6b9cb013.md)
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) containing all descendant elements, of a particular tag name, from the current element.
- [Element.getElementsByTagNameNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagNameNS)
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) containing all descendant elements, of a particular tag name and namespace, from the current element.
- [Element.getHTML()](Web-API-Element-getHTML--e715cb0078.md)
  - : Returns the DOM content of the element as an HTML string, optionally including any shadow DOM.
- [Element.hasAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttribute)
  - : Returns a boolean value indicating if the element has the specified attribute or not.
- [Element.hasAttributeNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttributeNS)
  - : Returns a boolean value indicating if the element has the specified attribute, in the specified namespace, or not.
- [Element.hasAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttributes)
  - : Returns a boolean value indicating if the element has one or more HTML attributes present.
- [Element.hasPointerCapture()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasPointerCapture)
  - : Indicates whether the element on which it is invoked has pointer capture for the pointer identified by the given pointer ID.
- [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md)
  - : Inserts a given element node at a given position relative to the element it is invoked upon.
- [Element.insertAdjacentHTML()](Web-API-Element-insertAdjacentHTML--f4d504e532.md)
  - : Parses the text as HTML or XML and inserts the resulting nodes into the tree in the position given.
- [Element.insertAdjacentText()](Web-API-Element-insertAdjacentText--500732497b.md)
  - : Inserts a given text node at a given position relative to the element it is invoked upon.
- [Element.matches()](https://developer.mozilla.org/en-US/docs/Web/API/Element/matches)
  - : Returns a boolean value indicating whether or not the element would be selected by the specified selector string.
- [Element.moveBefore()](Web-API-Element-moveBefore--baa9b3194a.md)
  - : Moves a given [Node](Web-API-Node--b814dc1657.md) inside the invoking node as a direct child, before a given reference node, without removing and then inserting the node.
- [Element.prepend()](https://developer.mozilla.org/en-US/docs/Web/API/Element/prepend)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings before the first child of the element.
- [Element.pseudo()](Web-API-Element-pseudo--a2a59ffdc7.md) *[experimental]*
  - : Returns a [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) object representing the [CSS](../web-css/Web-CSS--2f6ea8623d.md) [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) of the specified type associated with the element.
- [Element.querySelector()](Web-API-Element-querySelector--c6f3d1849d.md)
  - : Returns the first [Node](Web-API-Node--b814dc1657.md) which matches the specified selector string relative to the element.
- [Element.querySelectorAll()](Web-API-Element-querySelectorAll--5eda510524.md)
  - : Returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of nodes which match the specified selector string relative to the element.
- [Element.releasePointerCapture()](https://developer.mozilla.org/en-US/docs/Web/API/Element/releasePointerCapture)
  - : Releases (stops) pointer capture that was previously set for a specific [PointerEvent](Web-API-PointerEvent--df12ce172a.md).
- [Element.remove()](https://developer.mozilla.org/en-US/docs/Web/API/Element/remove)
  - : Removes the element from the children list of its parent.
- [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute)
  - : Removes the named attribute from the current node.
- [Element.removeAttributeNode()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttributeNode)
  - : Removes the node representation of the named attribute from the current node.
- [Element.removeAttributeNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttributeNS)
  - : Removes the attribute with the specified name and namespace, from the current node.
- [Element.replaceChildren()](Web-API-Element-replaceChildren--ccf9ec3603.md)
  - : Replaces the existing children of a [Node](Web-API-Node--b814dc1657.md) with a specified new set of children.
- [Element.replaceWith()](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceWith)
  - : Replaces the element in the children list of its parent with a set of [Node](Web-API-Node--b814dc1657.md) objects or strings.
- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
  - : Asynchronously asks the browser to make the element fullscreen.
- [Element.requestPointerLock()](Web-API-Element-requestPointerLock--eb39ecafa2.md)
  - : Allows you to asynchronously ask for the pointer to be locked on the given element.
- [Element.scroll()](Web-API-Element-scroll--f9f1a15513.md)
  - : Scrolls to a particular set of coordinates inside a given element.
- [Element.scrollBy()](Web-API-Element-scrollBy--a966e2487c.md)
  - : Scrolls an element by the given amount.
- [Element.scrollIntoView()](Web-API-Element-scrollIntoView--cbe524ef0a.md)
  - : Scrolls the page until the element gets into the view.
- [Element.scrollIntoViewIfNeeded()](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollIntoViewIfNeeded) [Upstream template: Non-standard_Inline]
  - : Scrolls the current element into the visible area of the browser window if it's not already within the visible area of the browser window. **Use the standard [Element.scrollIntoView()](Web-API-Element-scrollIntoView--cbe524ef0a.md) instead.**
- [Element.scrollTo()](Web-API-Element-scrollTo--1ed48dd90c.md)
  - : Scrolls to a particular set of coordinates inside a given element.
- [Element.setAttribute()](Web-API-Element-setAttribute--94bc409c95.md)
  - : Sets the value of a named attribute of the current node.
- [Element.setAttributeNode()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNode)
  - : Sets the node representation of the named attribute from the current node.
- [Element.setAttributeNodeNS()](Web-API-Element-setAttributeNodeNS--447d531156.md)
  - : Sets the node representation of the attribute with the specified name and namespace, from the current node.
- [Element.setAttributeNS()](Web-API-Element-setAttributeNS--e37f453f4a.md)
  - : Sets the value of the attribute with the specified name and namespace, from the current node.
- [Element.setCapture()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setCapture) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Sets up mouse event capture, redirecting all mouse events to this element.
- [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) *[secure context required]*
  - : Parses and [sanitizes](Web-API-HTML_Sanitizer_API--2edf651734.md) a string of HTML into a document fragment, which then replaces the element's original subtree in the DOM.
- [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
  - : Parses a string of HTML into a document fragment, without sanitization, which then replaces the element's original subtree in the DOM. The HTML string may include declarative shadow roots, which would be parsed as template elements if the HTML was set using [`Element.innerHTML`](Web-API-Element-innerHTML--b180a10802.md).
- [Element.setPointerCapture()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture)
  - : Designates a specific element as the capture target of future [pointer events](Web-API-Pointer_events--0fa76f2be1.md).
- [Element.startViewTransition()](Web-API-Element-startViewTransition--b51cd64b9a.md) *[experimental]*
  - : Starts a new same-document (SPA) [element-scoped](Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md) [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) and returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object to represent it.
- [Element.toggleAttribute()](Web-API-Element-toggleAttribute--94266d15b0.md)
  - : Toggles a boolean attribute, removing it if it is present and adding it if it is not present, on the specified element.

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [afterscriptexecute](https://developer.mozilla.org/en-US/docs/Web/API/Element/afterscriptexecute_event) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Fired when a script has been executed.
- [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md)
  - : Fired when the value of an input element is about to be modified.
- [beforematch](Web-API-Element-beforematch_event--46add40223.md)
  - : Fires on an element that is in the [_hidden until found_](../web-html/Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) state, when the browser is about to reveal its content because the user has found the content through the "find in page" feature or through fragment navigation.
- [beforescriptexecute](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforescriptexecute_event) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Fired when a script is about to be executed.
- [beforexrselect](Web-API-Element-beforexrselect_event--9651f67f9e.md) *[experimental]*
  - : Fired before WebXR select events ([select](Web-API-XRSession-select_event--601893eda2.md), [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md), [selectend](Web-API-XRSession-selectend_event--c77c22d051.md)) are dispatched.
- [contentvisibilityautostatechange](Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md)
  - : Fires on any element with [content-visibility: auto](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) set on it when it starts or stops being [relevant to the user](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) and [skipping its contents](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md).
- [input](Web-API-Element-input_event--250b05ab6d.md)
  - : Fires when an element's value is changed as a direct result of a user action.
- [securitypolicyviolation](Web-API-Element-securitypolicyviolation_event--03997ae713.md)
  - : Fired when a [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) is violated.
- [wheel](Web-API-Element-wheel_event--4e1097ed75.md)
  - : Fired when the user rotates a wheel button on a pointing device (typically a mouse).

### Animation events

- [animationcancel](Web-API-Element-animationcancel_event--0fea83ee35.md)
  - : Fired when an animation unexpectedly aborts.
- [animationend](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event)
  - : Fired when an animation has completed normally.
- [animationiteration](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationiteration_event)
  - : Fired when an animation iteration has completed.
- [animationstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event)
  - : Fired when an animation starts.

### Clipboard events

- [copy](Web-API-Element-copy_event--b579bdcbbe.md)
  - : Fired when the user initiates a copy action through the browser's user interface.
- [cut](Web-API-Element-cut_event--3d7cac706c.md)
  - : Fired when the user initiates a cut action through the browser's user interface.
- [paste](Web-API-Element-paste_event--3cf3d98454.md)
  - : Fired when the user initiates a paste action through the browser's user interface.

### Composition events

- [compositionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event)
  - : Fired when a text composition system such as an [input method editor](https://developer.mozilla.org/en-US/docs/Glossary/input%20method%20editor) completes or cancels the current composition session.
- [compositionstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionstart_event)
  - : Fired when a text composition system such as an [input method editor](https://developer.mozilla.org/en-US/docs/Glossary/input%20method%20editor) starts a new composition session.
- [compositionupdate](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionupdate_event)
  - : Fired when a new character is received in the context of a text composition session controlled by a text composition system such as an [input method editor](https://developer.mozilla.org/en-US/docs/Glossary/input%20method%20editor).

### Focus events

- [blur](Web-API-Element-blur_event--6ff9d8d26b.md)
  - : Fired when an element has lost focus.
- [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)
  - : Fired when an element has gained focus.
- [focusin](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusin_event)
  - : Fired when an element has gained focus, after [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event).
- [focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event)
  - : Fired when an element has lost focus, after [blur](Web-API-Element-blur_event--6ff9d8d26b.md).

### Fullscreen events

- [fullscreenchange](Web-API-Element-fullscreenchange_event--126e930cea.md)
  - : Sent to an `Element` when it transitions into or out of [fullscreen](Web-API-Fullscreen_API-Guide--435a2c4677.md) mode.
- [fullscreenerror](https://developer.mozilla.org/en-US/docs/Web/API/Element/fullscreenerror_event)
  - : Sent to an `Element` if an error occurs while attempting to switch it into or out of [fullscreen](Web-API-Fullscreen_API-Guide--435a2c4677.md) mode.

### Keyboard events

- [keydown](Web-API-Element-keydown_event--7523c4fd47.md)
  - : Fired when a key is pressed.
- [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event) *[deprecated]*
  - : Fired when a key that produces a character value is pressed down.
- [keyup](Web-API-Element-keyup_event--239c5a6572.md)
  - : Fired when a key is released.

### Mouse events

- [auxclick](Web-API-Element-auxclick_event--7020df6a04.md)
  - : Fired when a non-primary pointing device button (e.g., any mouse button other than the left button) has been pressed and released on an element.
- [click](Web-API-Element-click_event--d744aafd10.md)
  - : Fired when a pointing device button (e.g., a mouse's primary button) is pressed and released on a single element.
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
  - : Fired when the user attempts to open a context menu.
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
  - : Fired when a pointing device button (e.g., a mouse's primary button) is clicked twice on a single element.
- [DOMActivate](https://developer.mozilla.org/en-US/docs/Web/API/Element/DOMActivate_event) *[deprecated]*
  - : Occurs when an element is activated, for instance, through a mouse click or a keypress.
- [DOMMouseScroll](https://developer.mozilla.org/en-US/docs/Web/API/Element/DOMMouseScroll_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Occurs when mouse wheel or similar device is operated and the accumulated scroll amount is over 1 line or 1 page since last event.
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
  - : Fired when a pointing device button is pressed on an element.
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
  - : Fired when a pointing device (usually a mouse) is moved over the element that has the listener attached.
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
  - : Fired when the pointer of a pointing device (usually a mouse) is moved out of an element that has the listener attached to it.
- [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
  - : Fired when a pointing device (usually a mouse) is moved while over an element.
- [mouseout](Web-API-Element-mouseout_event--32527dfa98.md)
  - : Fired when a pointing device (usually a mouse) is moved off the element to which the listener is attached or off one of its children.
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
  - : Fired when a pointing device is moved onto the element to which the listener is attached or onto one of its children.
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
  - : Fired when a pointing device button is released on an element.
- [mousewheel](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousewheel_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when a mouse wheel or similar device is operated.
- [MozMousePixelScroll](https://developer.mozilla.org/en-US/docs/Web/API/Element/MozMousePixelScroll_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when a mouse wheel or similar device is operated.
- [webkitmouseforcechanged](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcechanged_event) [Upstream template: Non-standard_Inline]
  - : Fired each time the amount of pressure changes on the trackpad touch screen.
- [webkitmouseforcedown](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcedown_event) [Upstream template: Non-standard_Inline]
  - : Fired after the mousedown event as soon as sufficient pressure has been applied to qualify as a "force click".
- [webkitmouseforcewillbegin](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcewillbegin_event) [Upstream template: Non-standard_Inline]
  - : Fired before the [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md) event.
- [webkitmouseforceup](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforceup_event) [Upstream template: Non-standard_Inline]
  - : Fired after the [webkitmouseforcedown](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcedown_event) event as soon as the pressure has been reduced sufficiently to end the "force click".

### Pointer events

- [gotpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event)
  - : Fired when an element captures a pointer using [setPointerCapture()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture).
- [lostpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
  - : Fired when a [captured pointer](Web-API-Pointer_events--0fa76f2be1.md) is released.
- [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md)
  - : Fired when a pointer event is canceled.
- [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)
  - : Fired when a pointer becomes active.
- [pointerenter](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event)
  - : Fired when a pointer is moved into the hit test boundaries of an element or one of its descendants.
- [pointerleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event)
  - : Fired when a pointer is moved out of the hit test boundaries of an element.
- [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md)
  - : Fired when a pointer changes coordinates.
- [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
  - : Fired when a pointer is moved out of the _hit test_ boundaries of an element (among other reasons).
- [pointerover](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event)
  - : Fired when a pointer is moved into an element's hit test boundaries.
- [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md)
  - : Fired when a pointer changes any properties that don't fire [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) or [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event) events.
- [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
  - : Fired when a pointer is no longer active.

### Scroll events

- [scroll](Web-API-Element-scroll_event--e0fdf572f6.md)
  - : Fired when the document view or an element has been scrolled.
- [scrollend](Web-API-Element-scrollend_event--69da7c7414.md)
  - : Fires when the document view has completed scrolling.
- [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) *[experimental]*
  - : Fired on the scroll container at the end of a scrolling operation when a new scroll snap target has been selected.
- [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) *[experimental]*
  - : Fired on the scroll container when the browser determines a new scroll snap target is pending, i.e., it will be selected when the current scroll gesture ends.

### Touch events

- [gesturechange](https://developer.mozilla.org/en-US/docs/Web/API/Element/gesturechange_event) [Upstream template: Non-standard_Inline]
  - : Fired when digits move during a touch gesture.
- [gestureend](https://developer.mozilla.org/en-US/docs/Web/API/Element/gestureend_event) [Upstream template: Non-standard_Inline]
  - : Fired when there are no longer multiple fingers contacting the touch surface, thus ending the gesture.
- [gesturestart](https://developer.mozilla.org/en-US/docs/Web/API/Element/gesturestart_event) [Upstream template: Non-standard_Inline]
  - : Fired when multiple fingers contact the touch surface, thus starting a new gesture.
- [touchcancel](Web-API-Element-touchcancel_event--bff648eaa3.md)
  - : Fired when one or more touch points have been disrupted in an implementation-specific manner (for example, too many touch points are created).
- [touchend](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event)
  - : Fired when one or more touch points are removed from the touch surface.
- [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event)
  - : Fired when one or more touch points are moved along the touch surface.
- [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event)
  - : Fired when one or more touch points are placed on the touch surface.

### Transition events

- [transitioncancel](Web-API-Element-transitioncancel_event--34eb82872c.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) has been canceled.
- [transitionend](Web-API-Element-transitionend_event--0c6ee4534b.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) has finished playing.
- [transitionrun](Web-API-Element-transitionrun_event--222124034d.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) is created (i.e., when it is added to a set of running transitions), though not necessarily started.
- [transitionstart](Web-API-Element-transitionstart_event--f1940a427d.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) has started transitioning.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element)
