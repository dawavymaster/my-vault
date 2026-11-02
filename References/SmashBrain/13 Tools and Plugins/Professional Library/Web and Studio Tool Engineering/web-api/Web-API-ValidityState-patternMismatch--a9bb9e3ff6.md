---
title: 'MDN — ValidityState: patternMismatch property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/patternMismatch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b02dd65d94facb5d4c8ac7ef411c555c5102acd518adfbc15ca9d03f392f485d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — ValidityState: patternMismatch property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: tooLong property](Web-API-ValidityState-tooLong--0a966e0bda.md) · [ValidityState: tooShort property](Web-API-ValidityState-tooShort--e32da61840.md) · [ValidityState: typeMismatch property](Web-API-ValidityState-typeMismatch--837df3063e.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/patternMismatch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/patternmismatch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/patternmismatch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.patternMismatch`

## Reference text

The read-only **`patternMismatch`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), after having been edited by the user, does not conform to the constraints set by the element's [`pattern`](../web-html/Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) attribute.

The `patternMismatch` property will be true if and only if the following conditions are all true:

- the field supports the [`pattern`](../web-html/Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) attribute — which means the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is of `type` [text](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [tel](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [email](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), [url](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md), [password](../web-html/Web-HTML-Reference-Elements-input-password--27217395f4.md), or [search](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)
- the [`pattern`](../web-html/Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) attribute contains a valid regular expression
- the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) value doesn't conform to the constraints set by the [`pattern`](../web-html/Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) value.

## Value

A boolean that is `true` if the `ValidityState` object does not conform to the constraints.

## Examples

Given the following:

```html
<p>
  <label
    >Enter your phone number in the format (123)456-7890 (<input
      name="tel1"
      type="tel"
      pattern="[0-9]{3}"
      placeholder="###"
      aria-label="3-digit area code"
      size="2" />)-
    <input
      name="tel2"
      type="tel"
      pattern="[0-9]{3}"
      placeholder="###"
      aria-label="3-digit prefix"
      size="2" />
    -
    <input
      name="tel3"
      type="tel"
      pattern="[0-9]{4}"
      placeholder="####"
      aria-label="4-digit number"
      size="3" />
  </label>
</p>
```

Here we have 3 sections for a North American phone number with an implicit label encompassing all three components of the phone number, expecting 3-digits, 3-digits and 4-digits respectively, as defined by the [`pattern`](../web-html/Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) attribute set on each.

If the values are too long or too short, or contain characters that aren't digits, `patternMismatch` will be true. When `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-classes.

```css
input:invalid {
  border: red solid 3px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/patternMismatch)

Note, in this case, we get a `patternMismatch` not a [validityState.tooLong](Web-API-ValidityState-tooLong--0a966e0bda.md) or [validityState.tooShort](Web-API-ValidityState-tooShort--e32da61840.md) if the values are too long or too short because it is the pattern that is dictating the length of the value. Had we used [`minlength`](../web-html/Web-HTML-Reference-Attributes-minlength--2526621378.md) and [`maxlength`](../web-html/Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md) attributes instead, we may have seen [validityState.tooLong](Web-API-ValidityState-tooLong--0a966e0bda.md) or [validityState.tooShort](Web-API-ValidityState-tooShort--e32da61840.md) being true.

> [!NOTE]
> The `{{HTMLElement("input/email", "email")}}` input type requires, at minimum, a match of `x@y` and the `{{HTMLElement("input/url", "url")}}` type requires, at minimum, a match to x:, with no pattern attribute present. When invalid, the [validityState.typeMismatch](Web-API-ValidityState-typeMismatch--837df3063e.md) will be true, if there is no pattern attribute (or if the pattern attribute is not valid for that input type).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/patternMismatch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/patternMismatch)

## See also

- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Regular Expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md)
