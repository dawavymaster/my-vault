---
title: MDN — Source map
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Source_map
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bee015487e3c69c944be11c895e77ccda9deaea76fe57ca3223ea72f19755a0d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 321
---

# MDN — Source map

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TypeScript](Glossary-TypeScript--d6c6c8c736.md) · [SourceMap header](../web-http/Web-HTTP-Reference-Headers-SourceMap--221d51cddf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Source_map) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/source_map/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/source_map/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **source map** is a [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) file format that maps between minified or transformed code received by the browser and its original unmodified form, allowing the original code to be reconstructed and used when debugging.

Code executed by the browser is often transformed in some way from the original source created by a developer. There are several reasons for this:

- To make delivering code from the server more efficient by combining and minifying source files.
- To support older browsers by transforming modern features into older equivalents.
- To use languages that browsers don't support, like [TypeScript](Glossary-TypeScript--d6c6c8c736.md) or [Sass](https://sass-lang.com/).

In these situations, debugging the original source is more intuitive than the source in the transformed state that the browser has downloaded.
Browsers detect a source map via the [SourceMap](../web-http/Web-HTTP-Reference-Headers-SourceMap--221d51cddf.md) HTTP header for a resource, or a `sourceMappingURL` annotation in the generated code.

## Example

For example, consider this SCSS syntax of Sass:

```scss
ul {
  list-style: none;
  li {
    display: inline;
  }
}
```

During the build process, the SCSS is transformed into CSS.
A source map file `index.css.map` is generated and linked to from the CSS in a comment at the end:

```css
ul {
  list-style: none;
}
ul li {
  display: inline;
}

/*# sourceMappingURL=index.css.map */
```

This map file contains not only mappings between the original SCSS and the generated CSS but also the original SCSS source code in encoded form. It's ignored by the browser's CSS parser but used by browser's DevTools:

```json
{
  "version": 3,
  "sourceRoot": "",
  "sources": ["index.scss"],
  "names": [],
  "mappings": "AAAA;EACC;;AACA;EACC",
  "file": "index.css"
}
```

The source map allows the browser's DevTools to link to specific lines in the original SCSS file and display the source code:

[Source image: Firefox DevTools focused on the li element in the DOM inspector. The style panel shows transformed CSS without nesting and a link to the third line of the index.scss file.](https://developer.mozilla.org/en-US/docs/Glossary/Source_map/inspector.png)

[Source image: Firefox DevTools with the index.scss file opened in the style editor. The editor is focused on the source code's third line in SCSS format with nesting.](https://developer.mozilla.org/en-US/docs/Glossary/Source_map/style-editor.png)

## See also

- [Source map format specification](https://tc39.es/ecma426/2024/)
- HTTP [SourceMap](../web-http/Web-HTTP-Reference-Headers-SourceMap--221d51cddf.md) response header
- [Firefox Developer Tools: using a source map](https://firefox-source-docs.mozilla.org/devtools-user/debugger/how_to/use_a_source_map/index.html)
