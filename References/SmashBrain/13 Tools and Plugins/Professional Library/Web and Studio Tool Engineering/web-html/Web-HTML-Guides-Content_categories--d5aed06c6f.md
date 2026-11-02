---
title: MDN — Content categories
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Content_categories
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 351a46c96f96a651b09488c4e8974f4baf441be8b84a553a7fcd5962b1448c1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1432
---

# MDN — Content categories

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFormElement: elements property](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) · [Using custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md) · [`<abbr>` HTML abbreviation element](Web-HTML-Reference-Elements-abbr--863df59912.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Content_categories) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/content_categories/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/content_categories/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Most [HTML](Web-HTML--861c0fcac6.md) elements are a member of one or more **content categories** — these categories group elements that share common characteristics. This is a loose grouping (it doesn't actually create a relationship among elements of these categories), but they help define and describe the categories' shared behavior and their associated rules. It's possible for [elements to not be a member of _any_ of these categories](#elements_without_a_category).

The content categories are used to define the _content model_ of elements, in other words, what each element can take as descendants. For example, the `<p>` element can only contain _phrasing content_, while the `<div>` element can contain _flow content_. Some elements, like `<ins>`, have a [_transparent_ content model](#transparent_content_model).

There are seven main content categories, which can be summarized with the Venn diagram below:

[Source image: A Venn diagram showing how the various content categories interrelate. The following sections explain these relationships in text.](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Content_categories/content_categories_venn.png)

> [!NOTE]
> A more detailed discussion of these content categories and their comparative functionalities is beyond the scope of this article; for that, you may wish to read the [relevant portions of the HTML specification](https://html.spec.whatwg.org/multipage/dom.html#kinds-of-content).

## Metadata content

Elements belonging to the _metadata content_ category modify the presentation or the behavior of the rest of the document, set up links to other documents, or convey other _out-of-band_ information. Everything in the [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md), including the `<title>`, `<link>`, `<script>`, `<style>`, and the lesser used `<base>`, is metadata content. There is a `<meta>` element for metadata that cannot be represented by these other elements.

The metadata elements are:

- [base](Web-HTML-Reference-Elements-base--1ad2123a63.md)
- [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
- [meta](Web-HTML-Reference-Elements-meta--bd56857722.md)
- [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md)
- [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
- [style](Web-HTML-Reference-Elements-style--95c6887f65.md)
- [template](Web-HTML-Reference-Elements-template--d459404402.md)
- [title](Web-HTML-Reference-Elements-title--b784dd339b.md)

Some of these elements belong to more than one content category. For example, `<script>` is a member of the metadata, flow, and phrasing content categories, and is a script-supporting element; `<script>` can be used where metadata content, phrasing content, or script-supporting elements are expected.

## Flow content

Flow content is a broad category that encompasses most elements that can go inside the [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md) element, including heading elements, sectioning elements, phrasing elements, embedding elements, interactive elements, and form-related elements. It also includes text nodes (but not those that only consist of white space characters).

The flow elements are:

- [a](Web-HTML-Reference-Elements-a--07936cb586.md)
- [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md)
- [address](Web-HTML-Reference-Elements-address--cc58e83935.md)
- [article](Web-HTML-Reference-Elements-article--4ec738c942.md)
- [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md)
- [audio](Web-HTML-Reference-Elements-audio--6720109902.md)
- [b](Web-HTML-Reference-Elements-b--2011e44237.md)
- [bdi](Web-HTML-Reference-Elements-bdi--33b5fd337d.md)
- [bdo](Web-HTML-Reference-Elements-bdo--84262a9664.md)
- [blockquote](Web-HTML-Reference-Elements-blockquote--506412081b.md)
- [br](Web-HTML-Reference-Elements-br--35cca3ccf8.md)
- [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
- [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
- [cite](Web-HTML-Reference-Elements-cite--0d62321336.md)
- [code](Web-HTML-Reference-Elements-code--e62b37f4b3.md)
- [data](Web-HTML-Reference-Elements-data--0f3c523159.md)
- [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md)
- [del](Web-HTML-Reference-Elements-del--17efd5484a.md)
- [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md)
- [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md)
- [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md)
- [div](Web-HTML-Reference-Elements-div--54711d13fa.md)
- [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md)
- [em](Web-HTML-Reference-Elements-em--dea393b1c3.md)
- [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
- [figure](Web-HTML-Reference-Elements-figure--c1406edaad.md)
- [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md)
- [form](Web-HTML-Reference-Elements-form--e617bd7006.md)
- [geolocation](Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)
- [&lt;code&gt;&lt;h1&gt;&lt;/code&gt;-&lt;code&gt;&lt;h6&gt;&lt;/code&gt;](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
- [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md)
- [hgroup](Web-HTML-Reference-Elements-hgroup--b7fcd9310d.md)
- [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md)
- [i](Web-HTML-Reference-Elements-i--9ee99add9f.md)
- [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md)
- [kbd](Web-HTML-Reference-Elements-kbd--5da5043e48.md)
- [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)
- [main](Web-HTML-Reference-Elements-main--406ead69db.md)
- [map](Web-HTML-Reference-Elements-map--a82af7414c.md)
- [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md)
- [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md)
- [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md)
- [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)
- [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md)
- [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md)
- [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md)
- [output](Web-HTML-Reference-Elements-output--98bf6df187.md)
- [p](Web-HTML-Reference-Elements-p--efd25df974.md)
- [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md)
- [pre](Web-HTML-Reference-Elements-pre--104b655c5c.md)
- [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)
- [q](Web-HTML-Reference-Elements-q--7e021ee412.md)
- [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)
- [s](Web-HTML-Reference-Elements-s--4b1b2d64f0.md)
- [samp](Web-HTML-Reference-Elements-samp--b95e04856a.md)
- [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
- [search](Web-HTML-Reference-Elements-search--efb38fa8a6.md)
- [section](Web-HTML-Reference-Elements-section--172d75b2e5.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)
- [slot](Web-HTML-Reference-Elements-slot--1bd9bf8307.md)
- [small](Web-HTML-Reference-Elements-small--afd7a1e5d5.md)
- [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md)
- [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md)
- [sub](Web-HTML-Reference-Elements-sub--107e6b3ef8.md)
- [sup](Web-HTML-Reference-Elements-sup--00a10e9fd8.md)
- [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [table](Web-HTML-Reference-Elements-table--70dc05a810.md)
- [template](Web-HTML-Reference-Elements-template--d459404402.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [time](Web-HTML-Reference-Elements-time--7f69c771f9.md)
- [u](Web-HTML-Reference-Elements-u--6762a6c094.md)
- [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md)
- [var](Web-HTML-Reference-Elements-var--3d613c94d5.md)
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [wbr](Web-HTML-Reference-Elements-wbr--1562e44e71.md)
- [Autonomous custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- Plain text

A few other elements belong to this category, but only if a specific condition is fulfilled:

- [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), if it is a descendant of a [map](Web-HTML-Reference-Elements-map--a82af7414c.md) element
- [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), if the [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) attribute is present
- [meta](Web-HTML-Reference-Elements-meta--bd56857722.md), if the [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) attribute is present

## Sectioning content

Sectioning content, a subset of flow content, creates a [section in the current outline](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) defining the scope of [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md) and [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md) elements.

The sectioning elements are:

- [article](Web-HTML-Reference-Elements-article--4ec738c942.md)
- [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md)
- [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md)
- [section](Web-HTML-Reference-Elements-section--172d75b2e5.md)

## Heading content

Heading content, a subset of flow content, defines the title of a section. This definition applies both to sections marked by an explicit [sectioning content](#sectioning_content) elements and to those implicitly defined by the heading content itself.

The heading elements are:

- [&lt;code&gt;&lt;h1&gt;&lt;/code&gt;-&lt;code&gt;&lt;h6&gt;&lt;/code&gt;](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
- [hgroup](Web-HTML-Reference-Elements-hgroup--b7fcd9310d.md)

> [!NOTE]
> Though likely to contain heading content, the [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md) is not heading content itself.

## Phrasing content

Phrasing content, a subset of flow content, refers to the text and the markup within a document. Sequences of phrasing content make up paragraphs.

The phrasing elements are:

- [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md)
- [audio](Web-HTML-Reference-Elements-audio--6720109902.md)
- [b](Web-HTML-Reference-Elements-b--2011e44237.md)
- [bdi](Web-HTML-Reference-Elements-bdi--33b5fd337d.md)
- [bdo](Web-HTML-Reference-Elements-bdo--84262a9664.md)
- [br](Web-HTML-Reference-Elements-br--35cca3ccf8.md)
- [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
- [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
- [cite](Web-HTML-Reference-Elements-cite--0d62321336.md)
- [code](Web-HTML-Reference-Elements-code--e62b37f4b3.md)
- [data](Web-HTML-Reference-Elements-data--0f3c523159.md)
- [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md)
- [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md)
- [em](Web-HTML-Reference-Elements-em--dea393b1c3.md)
- [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [i](Web-HTML-Reference-Elements-i--9ee99add9f.md)
- [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [kbd](Web-HTML-Reference-Elements-kbd--5da5043e48.md)
- [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)
- [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md)
- [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md)
- [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)
- [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md)
- [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [output](Web-HTML-Reference-Elements-output--98bf6df187.md)
- [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md)
- [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)
- [q](Web-HTML-Reference-Elements-q--7e021ee412.md)
- [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)
- [s](Web-HTML-Reference-Elements-s--4b1b2d64f0.md)
- [samp](Web-HTML-Reference-Elements-samp--b95e04856a.md)
- [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)
- [slot](Web-HTML-Reference-Elements-slot--1bd9bf8307.md)
- [small](Web-HTML-Reference-Elements-small--afd7a1e5d5.md)
- [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md)
- [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md)
- [sub](Web-HTML-Reference-Elements-sub--107e6b3ef8.md)
- [sup](Web-HTML-Reference-Elements-sup--00a10e9fd8.md)
- [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [template](Web-HTML-Reference-Elements-template--d459404402.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [time](Web-HTML-Reference-Elements-time--7f69c771f9.md)
- [u](Web-HTML-Reference-Elements-u--6762a6c094.md)
- [var](Web-HTML-Reference-Elements-var--3d613c94d5.md)
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [wbr](Web-HTML-Reference-Elements-wbr--1562e44e71.md)
- [Autonomous custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- Plain text

A few other elements belong to this category, but only if a specific condition is fulfilled:

- [a](Web-HTML-Reference-Elements-a--07936cb586.md), if it contains only phrasing content
- [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), if it is a descendant of a [map](Web-HTML-Reference-Elements-map--a82af7414c.md) element
- [del](Web-HTML-Reference-Elements-del--17efd5484a.md), if it contains only phrasing content
- [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md), if it contains only phrasing content
- [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), if the [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) attribute is present
- [map](Web-HTML-Reference-Elements-map--a82af7414c.md), if it contains only phrasing content
- [meta](Web-HTML-Reference-Elements-meta--bd56857722.md), if the [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) attribute is present

## Embedded content

Embedded content, a subset of flow content, imports another resource or inserts content from another markup language or namespace into the document.

The embedded content elements are:

- [audio](Web-HTML-Reference-Elements-audio--6720109902.md)
- [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
- [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md)
- [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md)
- [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md)
- [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)

## Interactive content

Interactive content, a subset of flow content, includes elements that are specifically designed for user interaction.

The interactive content elements are:

- [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
- [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md)
- [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

Some elements belong to this category only under specific conditions:

- [a](Web-HTML-Reference-Elements-a--07936cb586.md), if the [`href`](Web-HTML-Reference-Elements-a--07936cb586.md) attribute is present
- [audio](Web-HTML-Reference-Elements-audio--6720109902.md), if the [`controls`](Web-HTML-Reference-Elements-audio--6720109902.md) attribute is present
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md), if the [`usemap`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute is present
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md), if the [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is not in the hidden state
- [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), if the [`usemap`](Web-HTML-Reference-Elements-object--5b33bf4c84.md) attribute is present
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md), if the [`controls`](Web-HTML-Reference-Elements-video--d2898f71cf.md) attribute is present

## Palpable content

**Palpable content** is content that is neither empty nor hidden; it is content that is rendered and substantive. Palpable content is not used to define content models but is used to define a general rule: Elements whose content model allows any flow content or phrasing content should have at least one node in its contents that is palpable content and that does not have the `hidden` attribute specified.

The palpable elements are:

- [a](Web-HTML-Reference-Elements-a--07936cb586.md)
- [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md)
- [address](Web-HTML-Reference-Elements-address--cc58e83935.md)
- [article](Web-HTML-Reference-Elements-article--4ec738c942.md)
- [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md)
- [b](Web-HTML-Reference-Elements-b--2011e44237.md)
- [bdi](Web-HTML-Reference-Elements-bdi--33b5fd337d.md)
- [bdo](Web-HTML-Reference-Elements-bdo--84262a9664.md)
- [blockquote](Web-HTML-Reference-Elements-blockquote--506412081b.md)
- [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
- [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
- [cite](Web-HTML-Reference-Elements-cite--0d62321336.md)
- [code](Web-HTML-Reference-Elements-code--e62b37f4b3.md)
- [data](Web-HTML-Reference-Elements-data--0f3c523159.md)
- [del](Web-HTML-Reference-Elements-del--17efd5484a.md)
- [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md)
- [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md)
- [div](Web-HTML-Reference-Elements-div--54711d13fa.md)
- [em](Web-HTML-Reference-Elements-em--dea393b1c3.md)
- [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
- [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md)
- [figure](Web-HTML-Reference-Elements-figure--c1406edaad.md)
- [form](Web-HTML-Reference-Elements-form--e617bd7006.md)
- [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md)
- [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md)
- [kbd](Web-HTML-Reference-Elements-kbd--5da5043e48.md)
- [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)
- [main](Web-HTML-Reference-Elements-main--406ead69db.md)
- [map](Web-HTML-Reference-Elements-map--a82af7414c.md)
- [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md)
- [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md)
- [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)
- [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md)
- [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [p](Web-HTML-Reference-Elements-p--efd25df974.md)
- [picture](Web-HTML-Reference-Elements-picture--c421fc8c64.md)
- [pre](Web-HTML-Reference-Elements-pre--104b655c5c.md)
- [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)
- [q](Web-HTML-Reference-Elements-q--7e021ee412.md)
- [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)
- [s](Web-HTML-Reference-Elements-s--4b1b2d64f0.md)
- [samp](Web-HTML-Reference-Elements-samp--b95e04856a.md)
- [search](Web-HTML-Reference-Elements-search--efb38fa8a6.md)
- [section](Web-HTML-Reference-Elements-section--172d75b2e5.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)
- [small](Web-HTML-Reference-Elements-small--afd7a1e5d5.md)
- [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md)
- [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md)
- [sub](Web-HTML-Reference-Elements-sub--107e6b3ef8.md)
- [sup](Web-HTML-Reference-Elements-sup--00a10e9fd8.md)
- [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [table](Web-HTML-Reference-Elements-table--70dc05a810.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [time](Web-HTML-Reference-Elements-time--7f69c771f9.md)
- [u](Web-HTML-Reference-Elements-u--6762a6c094.md)
- [var](Web-HTML-Reference-Elements-var--3d613c94d5.md)
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [Autonomous custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- Plain text that is not inter-element [whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace)

Some elements belong to this category only under specific conditions:

- [audio](Web-HTML-Reference-Elements-audio--6720109902.md), if the [`controls`](Web-HTML-Reference-Elements-audio--6720109902.md) attribute is present
- [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md), if the element's children include at least one name-value group
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md), if the [type](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is not in the hidden state
- [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), if its children include at least one [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element
- [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), if its children include at least one [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element

## Elements without a category

Several elements are not a member of _any_ content category. These include:

- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md)
- [col](Web-HTML-Reference-Elements-col--19342324c8.md)
- [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md)
- [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md)
- [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md)
- [figcaption](Web-HTML-Reference-Elements-figcaption--21bee4bf12.md)
- [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md)
- [html](Web-HTML-Reference-Elements-html--8e0215d858.md)
- [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md)
- [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md)
- [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md)
- [option](Web-HTML-Reference-Elements-option--fc17878b99.md)
- [param](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/param)
- [rb](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rb)
- [rp](Web-HTML-Reference-Elements-rp--c26e34b05a.md)
- [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md)
- [rtc](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rtc)
- [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
- [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md)
- [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)
- [th](Web-HTML-Reference-Elements-th--70adc90eee.md)
- [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md)
- [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
- [track](Web-HTML-Reference-Elements-track--87c55428c6.md)

## Script-supporting elements

**Script-supporting elements** are elements that don't directly contribute to a document's rendered output. Instead, they serve to support scripts, either by containing or specifying script code directly or by specifying data that will be used by scripts. Nearly all elements, including those that only take specific elements (such as [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), which takes [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements), can contain script-supporting elements.

The script-supporting elements are:

- [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
- [template](Web-HTML-Reference-Elements-template--d459404402.md)

## Form-associated content

Form-associated content is a subset of flow content comprising elements that have a form owner and can be used everywhere flow content is expected. A form owner is either the containing [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element or the `<form>` whose `id` is specified in the element's `form` attribute.

The form-associated elements are:

- [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
- [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [output](Web-HTML-Reference-Elements-output--98bf6df187.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [img](Web-HTML-Reference-Elements-img--54b84efd38.md)

This category contains several sub-categories:

- listed
  - : Elements that are listed in the [HTMLFormElement.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) and [HTMLFieldSetElement.elements](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/elements) collections. Includes [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
- submittable
  - : Elements that can be used for constructing the form data set when the form is submitted. Includes [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
- resettable
  - : Elements that can be affected when a form is reset. Includes [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
- autocapitalize-and-autocorrect-inheriting
  - : Elements that inherit the [`autocapitalize`](Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md) and [`autocorrect`](Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md) attributes from their form owner. Includes [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
- labelable
  - : Elements that can be associated with [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements. Includes [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md) (all types other than `hidden`), [meter](Web-HTML-Reference-Elements-meter--b17168a103.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).

## Transparent content model

In addition to the listed content categories, an element's content model may also be defined as "transparent". If an element X's permitted content is "transparent", then we look at the parent of X. We intersect the permitted content of X's parent with the content categories of X, and the result is what "transparent" means in this context. If the parent of X also has a transparent content model, then we continue up the tree until we find a non-transparent content model. When there's no such parent, "transparent" means "flow content".

For example, a [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md) element accepts phrasing content. The [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md) element is of category phrasing content when it contains only phrasing content. Therefore, an [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md) element can be placed inside a [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md) element. The `<ins>` element's permitted content is "transparent", which when nested in `<ruby>` means "phrasing content". However, [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md) elements are not phrasing content. Therefore, an [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md) element cannot be nested inside this `<ins>` element, even though both `<rt>` and `<ins>` can be inside `<ruby>`, and `<ins>` is "transparent".

```html example-bad
<ruby>
  Text before
  <ins>
    <!-- Invalid: rt cannot be placed inside ins here -->
    <rt>Pronunciation</rt>
  </ins>
</ruby>
```

```html example-good
<ruby>
  Text before
  <!-- Valid: ins can be inside ruby, and rt can be inside ruby -->
  <ins>Inserted text</ins>
  <rt>Pronunciation</rt>
</ruby>
```

```html example-good
<ruby>
  Text before
  <!-- Valid: rt can be inside ruby, and ins can be inside rt -->
  <rt><ins>Pronunciation</ins></rt>
</ruby>
```

Transparent is a _content model_, not a _content category_, so it only defines what an element can contain, not where the element can be placed. That is, when determining an element's children's licitness, you cannot "see through" transparent children. For example, a [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) element accepts only [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements and script-supporting elements, and does not allow `<del>` or `<ins>`, even if the `<del>` only contains `<li>` elements.

```html example-bad
<ul>
  <del>
    <li>Oranges</li>
    <li>Toilet paper</li>
  </del>
  <li>Toothpaste</li>
</ul>
```

```html example-good
<ul>
  <li><del>Oranges</del></li>
  <li><del>Toilet paper</del></li>
  <li>Toothpaste</li>
</ul>
```
