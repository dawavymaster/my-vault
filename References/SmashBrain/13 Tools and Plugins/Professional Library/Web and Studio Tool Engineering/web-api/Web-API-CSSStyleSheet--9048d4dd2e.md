---
title: MDN — CSSStyleSheet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5532bd6078b3d4f7bb144a21a9f9c3e83c6b1c25fbbe7ae4501076c601d59e57
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 755
---

# MDN — CSSStyleSheet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) · [CSSStyleSheet: CSSStyleSheet() constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) · [CSSStyleSheet: insertRule() method](Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [CSSStyleSheet: replace() method](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [CSSStyleSheet: replaceSync() method](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSStyleSheet`

## Reference text

The **`CSSStyleSheet`** interface represents a single [CSS](../web-css/Web-CSS--2f6ea8623d.md) stylesheet, and lets you inspect and modify the list of rules contained in the stylesheet. It inherits properties and methods from its parent, [StyleSheet](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet)

A stylesheet consists of a collection of [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) objects representing each of the rules in the stylesheet. The rules are contained in a [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md), which can be obtained from the stylesheet's [cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/cssRules) property.

For example, one rule might be a [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule) object containing a style such as:

```css
h1,
h2 {
  font-size: 16pt;
}
```

Another rule might be an _at-rule_ such as [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) or [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md), and so forth.

See the [Obtaining a StyleSheet](#obtaining_a_stylesheet) section for the various ways a `CSSStyleSheet` object can be obtained. A `CSSStyleSheet` object can also be directly constructed. The constructor, and the [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md), and [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) methods are newer additions to the specification, enabling _Constructable Stylesheets_.

To apply a `CSSStyleSheet` to a document or shadow root, assign it to the [Document.adoptedStyleSheets](Web-API-Document-adoptedStyleSheets--5d47095134.md) or [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md) property, respectively.

## Constructor

- [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md)
  - : Creates a new `CSSStyleSheet` object.

## Instance properties

_Inherits properties from its parent, [StyleSheet](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet)._

- [CSSStyleSheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/cssRules) *[read-only]*
  - : Returns a live [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) which maintains an up-to-date list of the [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) objects that comprise the stylesheet.

    > [!NOTE]
    > In some browsers, if a stylesheet is loaded from a different domain, accessing `cssRules` results in a `SecurityError`.

- [CSSStyleSheet.ownerRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/ownerRule) *[read-only]*
  - : If this stylesheet is imported into the document using an [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) rule, the `ownerRule` property returns the corresponding [CSSImportRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSImportRule); otherwise, this property's value is `null`.

## Instance methods

_Inherits methods from its parent, [StyleSheet](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet)._

- [CSSStyleSheet.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule)
  - : Deletes the rule at the specified index into the stylesheet's rule list.
- [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md)
  - : Inserts a new rule at the specified position in the stylesheet, given the textual representation of the rule.
- [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md)
  - : Asynchronously replaces the content of the stylesheet and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the updated `CSSStyleSheet`.
- [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md)
  - : Synchronously replaces the content of the stylesheet.

## Legacy properties

_These properties are legacy properties as introduced by Microsoft; these are maintained for compatibility with existing sites._

- [rules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/rules) *[read-only]* *[deprecated]*
  - : The `rules` property is functionally identical to the standard [cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/cssRules) property; it returns a live [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) which maintains an up-to-date list of all of the rules in the style sheet.

## Legacy methods

_These methods are legacy methods as introduced by Microsoft; these are maintained for compatibility with existing sites._

- [addRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/addRule) *[deprecated]*
  - : Adds a new rule to the stylesheet given the selector to which the style applies and the style block to apply to the matching elements.

    This differs from [insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md), which takes the textual representation of the entire rule as a single string.

- [removeRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/removeRule) *[deprecated]*
  - : Functionally identical to [deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule); removes the rule at the specified index from the stylesheet's rule list.

## Obtaining a StyleSheet

A stylesheet is associated with at most one [Document](Web-API-Document--50ea3a2869.md), which it applies to (unless [disabled](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet/disabled)). A list of `CSSStyleSheet` objects for a given document can be obtained using the [Document.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets) property. A specific style sheet can also be accessed from its _owner_ object (`Node` or `CSSImportRule`), if any.

A `CSSStyleSheet` object is created and inserted into the document's [Document.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets) list automatically by the browser, when a stylesheet is loaded for a document.

A (possibly incomplete) list of ways a stylesheet can be associated with a document follows:

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">
        Reason for the style sheet to be associated with the document
      </th>
      <th scope="col">
        Appears in <code>document.<br />styleSheets</code> list
      </th>
      <th scope="col">
        Getting the owner element/rule given the style sheet object
      </th>
      <th scope="col">The interface for the owner object</th>
      <th scope="col">Getting the CSSStyleSheet object from the owner</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) and [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)
        elements in the document
      </td>
      <td>Yes</td>
      <td>[.ownerNode](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet/ownerNode)</td>
      <td>
        [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md),<br />[HTMLStyleElement](Web-API-HTMLStyleElement--5cb618ea4a.md),<br />or
        [SVGStyleElement](Web-API-SVGStyleElement--b82728e613.md)
      </td>
      <td>
        [HTMLLinkElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/sheet),<br />[HTMLStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet),<br />or
        [SVGStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/sheet)
      </td>
    </tr>
    <tr>
      <td>
        CSS [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) rule in other style sheets applied to
        the document
      </td>
      <td>Yes</td>
      <td>
        [.ownerRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/ownerRule)
      </td>
      <td>[CSSImportRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSImportRule)</td>
      <td>
        [.styleSheet](https://developer.mozilla.org/en-US/docs/Web/API/CSSImportRule/styleSheet)
      </td>
    </tr>
    <tr>
      <td>
        <code>&#x3C;?xml-stylesheet ?></code> processing instruction in the
        (non-HTML) document
      </td>
      <td>Yes</td>
      <td>[.ownerNode](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet/ownerNode)</td>
      <td>[ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md)</td>
      <td>
        [.sheet](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/sheet)
      </td>
    </tr>
    <tr>
      <td>
        JavaScript <a href="../web-javascript/Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md"><code>import ... with { type: "css" }</code></a>
      </td>
      <td>No</td>
      <td>N/A</td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
    <tr>
      <td>HTTP Link Header</td>
      <td>Yes</td>
      <td><em>N/A</em></td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
    <tr>
      <td>User agent (default) style sheets</td>
      <td>No</td>
      <td>N/A</td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet)

## See also

- [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md)
- [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md)
