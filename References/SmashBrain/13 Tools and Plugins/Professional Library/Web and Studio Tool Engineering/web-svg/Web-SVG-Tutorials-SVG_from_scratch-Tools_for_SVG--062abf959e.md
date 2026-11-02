---
title: MDN — Tools for SVG
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Tools_for_SVG
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e2cd54a5d936fdc36178d97d7f076ab8187b46028d9c95cc5e38e8cdaf3be79
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 380
---

# MDN — Tools for SVG

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Tools_for_SVG) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/tools_for_svg/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/tools_for_svg/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Image_element](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Tools_for_SVG)

Now that we covered the basics of the SVG internals, we will take a look at some tools to work with SVG files.

## Inkscape

URL: [www.inkscape.org](https://inkscape.org/)

One of the most important tools for a graphics format is a decent drawing program. Inkscape offers state-of-the-art vector drawing, and it's open source.

Moreover, it uses SVG as its native file format. To store Inkscape specific data, it extends the SVG file with elements and attributes in a custom namespace, but you can also choose to export as plain SVG.

## Adobe Illustrator

URL: [www.adobe.com/products/illustrator/](https://www.adobe.com/products/illustrator.html)

Before Adobe acquired Macromedia, it was the most prominent promoter of SVG. From this time stems the good support of SVG in Illustrator. However, the resulting SVG often shows some quirks that make it necessary to post-process it for general applicability.

## Apache Batik

URL: [xmlgraphics.apache.org/batik/](https://xmlgraphics.apache.org/batik/)

Batik is a set of open-source tools under the roof of the Apache Software Foundation. The toolkit is written in Java and offers almost complete SVG 1.1 support, as well as some features that were originally planned for SVG 1.2.

Batik offers a viewer (Squiggle), a rasterizer for PNG output, and an SVG pretty printer to format SVG files.

Together with [Apache FOP](https://xmlgraphics.apache.org/fop/) Batik can transform SVG to PDF.

### Other renderers

Several projects exist that can create a raster image from an SVG source. [ImageMagick](https://imagemagick.org/) is one of the most famous command-line image processing tools. The GNOME library [librsvg](https://gitlab.gnome.org/GNOME/librsvg) is used by Wikipedia to rasterize their SVG graphics, and [resvg](https://github.com/linebender/resvg) is a fast standalone renderer. Headless browsers driven by [Puppeteer](https://pptr.dev/) or [Playwright](https://playwright.dev/) are also popular for this purpose, as the image produced is closer to what the SVG will look like in the browser.

## Google Docs

URL: [www.google.com/google-d-s/drawings/](https://docs.google.com/drawings)

Drawings from Google Docs can be exported as SVG.

## Science

The well-known plotting tools, xfig and gnuplot, both support exporting as SVG. To render graphs on the web, [JSXGraph](https://jsxgraph.uni-bayreuth.de/home/) supports SVG and canvas, automatically deciding which technology to use based on browser capabilities.

In Geographic Information System (GIS) applications, SVG is often used as both storage and rendering format.

## More tools!

The W3C offers a [list of programs](https://www.w3.org/Graphics/SVG/WG/wiki/Implementations) that support SVG.

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Image_element](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Tools_for_SVG)
