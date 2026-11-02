---
title: MDN — MathML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13107db6144feb330034544844c0d734e8ae5cf7485f158d3d0c432a2350766e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 791
---

# MDN — MathML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web fonts](../learn_web_development/Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [WebGL: 2D and 3D graphics for the web](../web-api/Web-API-WebGL_API--9deccaa3de.md) · [Using custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `mathml.elements.math`
- spec-urls: `https://w3c.github.io/mathml/`

## Reference text

**Mathematical Markup Language (MathML)** is an [XML](https://developer.mozilla.org/en-US/docs/Web/XML)-based language for describing mathematical notation.

[MathML](https://w3c.github.io/mathml/) was originally designed as a general-purpose specification for browsers, office suites, [computer algebra systems](https://en.wikipedia.org/wiki/Computer_algebra_system), [EPUB](https://www.w3.org/publishing/epub33/) readers, [LaTeX](https://en.wikipedia.org/wiki/LaTeX)-based generators. However, this approach was not very adapted to the Web: the [subset focusing on semantics](https://w3c.github.io/mathml/#contm) has never been implemented in browsers while the [subset focusing on math layout](https://w3c.github.io/mathml/#presm) led to incomplete and inconsistent browser implementations.

[MathML Core](https://w3c.github.io/mathml-core/) is a subset with increased implementation details based on rules from [LaTeX](https://en.wikipedia.org/wiki/LaTeX) and the [Open Font Format](https://learn.microsoft.com/en-us/typography/opentype/spec/math). It is tailored for browsers and designed specifically to work well with other web standards including [HTML](../web-html/Web-HTML--861c0fcac6.md), [CSS](../web-css/Web-CSS--2f6ea8623d.md), [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md), [JavaScript](../web-javascript/Web-JavaScript--814772e047.md).

Below you will find links to documentation, examples, and tools to work with MathML. MDN uses [MathML Core](https://w3c.github.io/mathml-core/) as a reference specification but, due to an erratic standardization history, legacy MathML features may still show up in existing implementations and web content.

> [!NOTE]
> It is highly recommended that developers and authors switch to MathML Core, perhaps relying on other web technologies to cover missing use cases. The Math WG is maintaining a set of [MathML polyfills](https://github.com/w3c/mathml-polyfills) to facilitate that transition.

## Tutorials

The [MathML tutorials](https://developer.mozilla.org/en-US/docs/Web/MathML/Tutorials) are designed to walk you through topics assuming that you have no prior experience, starting from the basics and progressing to more advanced techniques.

- [MathML for beginners](Web-MathML-Tutorials-For_beginners--c5876a32cc.md)
  - : This tutorial will guide you through creating math formulas using structured markup. It starts with an introduction to adding MathML to an HTML document, followed by a deep dive into key components: fractions and roots, scripted elements, and text containers. The tutorial then covers tabular layouts for matrices and advanced math formatting. Finally, a challenge tests your understanding by having you recreate three famous mathematical formulas using the learned concepts.

## Guides

The [MathML guides](Web-MathML-Guides--548cafdfbd.md) are resources that help you author MathML on your web pages, including guidance on writing, editors, fonts and more.

- [Authoring MathML](Web-MathML-Guides-Authoring--a67a5fbc94.md)
  - : Suggestions and tips for writing MathML, including suggested MathML editors and how to integrate their output into Web content.
- [Fonts for MathML](Web-MathML-Guides-Fonts--80cbd9da1a.md)
  - : How users can install such math fonts to properly display MathML in browsers.

## Reference

The [MathML reference](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference) is a comprehensive list of MathML elements and attributes that are documented on MDN.

- [MathML element reference](Web-MathML-Reference-Element--5883207740.md)
  - : Details about each MathML element and compatibility information for desktop and mobile browsers.
- [MathML global attribute reference](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md)
  - : Information about global MathML attributes applicable to all elements.
- [MathML attribute reference](Web-MathML-Reference-Attribute--91cffdf126.md)
  - : Information about MathML attributes that modify the appearance or behavior of elements.
- [MathML attribute values](Web-MathML-Reference-Values--a85f3c707a.md)
  - : Further information about MathML attribute values.

## Examples

Below you'll find some examples you can look at to help you to understand how to use MathML.

### MathML formulas

The following demos display increasingly complex mathematical concepts in Web content.

- [Proving the Pythagorean theorem](Web-MathML-Guides-Proving_the_Pythagorean_theorem--b9be2fa8ca.md)
  - : Small example showing a proof of the Pythagorean Theorem.
- [Deriving the quadratic formula](https://developer.mozilla.org/en-US/docs/Web/MathML/Guides/Deriving_the_quadratic_formula)
  - : Outlines the derivation of the Quadratic Formula.
- [Mozilla MathML test](https://fred-wang.github.io/MathFonts/mozilla_mathml_test/)
  - : Original test from the Mozilla MathML project. It contains examples from the [TeXbook](https://en.wikipedia.org/wiki/Computers_and_Typesetting) with image references generated by TeX.

### Other Web technologies

The following demos mix MathML with other Web technologies to produce advanced content.

- [`<la-tex>` custom element](https://fred-wang.github.io/TeXZilla/examples/customElement.html)
  - : A [custom element](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) that accepts [LaTeX](https://en.wikipedia.org/wiki/LaTeX) content.
- [Magnetic field demo](https://fred-wang.github.io/TeXZilla/examples/toImageWebGL.html)
  - : A 3D representation of a magnetic field, using [SVG](../web-svg/Web-SVG--08f1599d21.md) and [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md).
- [Συνάρτηση ζήτα Ρήμαν (el)](https://fred-wang.github.io/MathFonts/%CE%A3%CF%85%CE%BD%CE%AC%CF%81%CF%84%CE%B7%CF%83%CE%B7_%CE%B6%CE%AE%CF%84%CE%B1_%CE%A1%CE%AE%CE%BC%CE%B1%CE%BD.html)
  - : A greek article about the Riemann zeta function, with [Web fonts](../learn_web_development/Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) from the [Greek Font Society](https://greekfontsociety-gfs.gr/).
- [Pell's equation](https://people.igalia.com/fwang/pell-bigint-mathml/)
  - : A JavaScript program to solve Pell's equation using [`BigInt`](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md).
- [Lovelace's program for Bernoulli numbers](https://people.igalia.com/fwang/lovelace-jsclass-mathml/)
  - : An emulator for Ada Lovelace's program to calculate Bernoulli numbers, using [Private elements](../web-javascript/Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md).

## Getting help from the community

- [W3C Math Home](https://www.w3.org/Math/)
- [Raise issues on GitHub w3c/mathml repository](https://github.com/w3c/mathml/issues)
- [www-math w3.org mail archive](https://lists.w3.org/Archives/Public/www-math/)

## Tools

- [W3C Validator](https://validator.w3.org/)
- [W3C's wiki page](https://www.w3.org/wiki/Math_Tools)

## Related topics

- [CSS](../web-css/Web-CSS--2f6ea8623d.md)
- [HTML](../web-html/Web-HTML--861c0fcac6.md)
- [SVG](../web-svg/Web-SVG--08f1599d21.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML)
