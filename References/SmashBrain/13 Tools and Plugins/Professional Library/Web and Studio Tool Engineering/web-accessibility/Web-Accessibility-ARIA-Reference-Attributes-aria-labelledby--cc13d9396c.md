---
title: 'MDN — ARIA: aria-labelledby attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-labelledby
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f50035fead4988bdc0db09d2f7923a919e864f862534d9bff55ae3828e1e72a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1230
---

# MDN — ARIA: aria-labelledby attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaLabelledByElements property](../web-api/Web-API-Element-ariaLabelledByElements--d826a0aa97.md) · [ElementInternals: ariaLabelledByElements property](../web-api/Web-API-ElementInternals-ariaLabelledByElements--3e8ffa6817.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-labelledby) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-labelledby/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-labelledby/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-labelledby`

## Reference text

The `aria-labelledby` attribute identifies the element (or elements) that labels the element it is applied to.

## Description

The `aria-labelledby` property enables authors to reference other elements on the page to define an accessible name. This is useful when using elements that don't have native support for associating elements to provide an accessible name.

Some elements get their [accessible name](https://w3c.github.io/accname/#dfn-accessible-name) from their inner content. For example, the accessible name for a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), or [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) comes from the text between the opening and closing tags. Other elements, such as form [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), and [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) get their accessible name from the content of associated elements; for these elements, the accessible name comes from the [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) with a `for` attribute, [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md), and [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) respectively.

All interactive elements must have an accessible name. `aria-labelledby` can be used to reference another element to define its accessible name, when an element's accessible name needs to use content from elsewhere in the DOM.

If there is no content that can be referenced to create an accessible name, the [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute should be used instead.

The purpose of `aria-labelledby` is the same as that of `aria-label`. It provides the user with a recognizable, accessible name for an interactive element. If an element has both attributes set, `aria-labelledby` will be used. `aria-labelledby` also takes precedence over most other methods of providing an accessible name, such as [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md), and the element's inner text. Note that [Element.ariaLabelledByElements](../web-api/Web-API-Element-ariaLabelledByElements--d826a0aa97.md) has the highest precedence for setting the ARIA label.

The `aria-labelledby` and [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attributes both reference other elements to calculate text alternatives. `aria-labelledby` should reference brief text that provides the element with an accessible name. `aria-describedby` is used to reference longer content that provides a description. If there is no element in the DOM that provides a brief label appropriate for an accessible name for an interactive element, use `aria-label` to define the accessible name for an interactive element.

> [!NOTE]
> While in American English, "labeled" is spelled with one "l", the "labelledby" spelling has been established and is the spelling used in accessibility APIs.

The following example uses `aria-labelledby` to provide an accessible name for a checkbox input by using the text content of a sibling element:

```html
<span
  role="checkbox"
  aria-checked="false"
  tabindex="0"
  aria-labelledby="tac"></span>
<span id="tac">I agree to the Terms and Conditions.</span>
```

> [!NOTE]
> [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements have the [`generic` role](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) by default, and can't use `aria-labelledby` unless they also specify a role that can provide an accessible name.
> Here we do that with `role="checkbox"`.

While using `aria-labelledby` is similar in this situation to using an HTML [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element with the `for` attribute, there are some very important differences. The `aria-labelledby` attribute only defines the accessible name. It doesn't provide any of `<label>`'s other functionality, such as making clicking on the labeling element activate the input it is associated with. That has to be added back in with JavaScript.

Fortunately, the HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) with `type="checkbox"` works with native `<label>`. When feasible, use the following:

```html
<label for="tac">
  <input id="tac" type="checkbox" name="terms-and-conditions" />
  I agree to the Terms and Conditions.
</label>
<p><a href="tac.html">Read our Terms and Conditions</a>.</p>
```

### Benefits (and drawbacks)

1. The `aria-labelledby` property has the highest precedence when browsers calculate accessible names. Be aware that it overrides other methods of naming the element, including `aria-label`, other naming attributes, and even the element's contents.

   ```html
   <button aria-label="Blue" aria-labelledby="color">Red</button>
   <span id="color">Yellow</span>
   ```

   In this example, that accessible name is "Yellow".

2. The `aria-labelledby` property takes as value a space-separated id reference list, which means you can combine more than one element into a single accessible name. You can include the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of the element itself to reference its own content.

   ```html
   <h2 id="attr" class="article-title">13 ARIA attributes you need to know</h2>
   <p>
     There are over 50 ARIA states and properties, but 13 of them stand out…
     <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-labelledby/13.html" id="rm13" aria-labelledby="rm13 attr">read more</a>
   </p>
   ```

   In this example, the accessible name is "read more 13 ARIA attributes you need to know".

3. The `aria-labelledby` property value order matters. When more than one element is referenced by `aria-labelledby`, the content from each referenced element is combined in the order that they are referenced in the `aria-labelledby` value. Had we written `aria-labelledby="attr rm13">`, the accessible name would have been "13 ARIA attributes you need to know read more".

4. The `aria-labelledby` property ignores repeated `id`s in its value. If an element is referenced more than one time, only the first reference is processed. `aria-labelledby="attr attr rm13 rm13">` is treated as `aria-labelledby="attr rm13">`

5. The `aria-labelledby` property value can include content from elements that aren't even visible. While you should provide assistive technology users with the same content as all other users, you can include content from elements with the HTML [`hidden`](../web-html/Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) attribute, CSS [`display: none`](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md), and CSS [`visibility: hidden`](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) in the calculated name string.

6. The `aria-labelledby` property incorporates the value of input elements. If the value references an `<input>`, the current value of the form control is included in the calculated name string, changing if the value is updated.

7. The `aria-labelledby` property cannot be chained. If an element with `aria-labelledby` references another element that also has `aria-labelledby`, the `aria-labelledby` attribute on the referenced element is ignored.

> [!WARNING]
> Because calculating the name of an element with `aria-labelledby` can be complex and reference hidden content, testing with assistive technologies to ensure the expected name is presented to users is very important.

## Values

- ID reference list
  - : Space separated list of one or more ID values referencing the elements that label the current element.

## Associated interfaces

- [Element.ariaLabelledByElements](../web-api/Web-API-Element-ariaLabelledByElements--d826a0aa97.md)
  - : The `ariaLabelledByElements` property is part of each element's interface.
    Its value is an array of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-labelledby` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).
- [ElementInternals.ariaLabelledByElements](../web-api/Web-API-ElementInternals-ariaLabelledByElements--3e8ffa6817.md)
  - : The `ariaLabelledByElements` property is part of each custom element's interface.
    Its value is an array of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-labelledby` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).

## Associated roles

Used in almost all roles **except** roles that cannot be provided an accessible name by the author.

The `aria-labelledby` attribute is **NOT** supported in:

- [`caption`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`code`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`deletion`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`emphasis`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`generic`](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md)
- [`insertion`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`mark`](Web-Accessibility-ARIA-Reference-Roles-mark_role--2d9c5b1571.md)
- [`paragraph`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) / [`none`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role)
- [`strong`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`subscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`suggestion`](Web-Accessibility-ARIA-Reference-Roles-suggestion_role--da9b974454.md)
- [`superscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`term`](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md)
- [`time`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-labelledby)

## See also

- HTML [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element
- HTML [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element
- HTML [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
