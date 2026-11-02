---
title: MDN — Local Font Access API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Local_Font_Access_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3f3e7f62fa05c22a0c4d22a438d97234cf12664ab767e500f7f7486de89bd61
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 514
upstream_status:
- experimental
---

# MDN — Local Font Access API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web fonts](../learn_web_development/Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Window: queryLocalFonts() method](Web-API-Window-queryLocalFonts--87f939c3d2.md) · [`@font-face` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Local_Font_Access_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/local_font_access_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/local_font_access_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Window.queryLocalFonts`
- spec-urls: `https://wicg.github.io/local-font-access/`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Local_Font_Access_API)[MDN DefaultAPISidebar — Local Font Access API](https://developer.mozilla.org/en-US/docs/Web/API/Local_Font_Access_API)

The **Local Font Access API** provides a mechanism to access the user's locally installed font data — this includes higher-level details such as names, styles, and families, as well as the raw bytes of the underlying font files.

## Concepts and usage

[Web fonts](../learn_web_development/Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) were revolutionary in enabling typography on the web by allowing web designers to provide custom fonts to use on a web document. Specified via the [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule, a web font can be loaded from a URL provided in the `url()` function.

`@font-face` has several other useful features available. In particular, you can also specify the font's full or Postscript name inside the `local()` function to tell the browser to use a local copy if the user has the font installed on their computer. This is not without its problems — `local()` has become notorious as a [fingerprinting vector](https://developer.chrome.com/docs/capabilities/web-apis/local-fonts#local_fonts_as_fingerprint_vector).

In addition, high-end design tools have historically been difficult to deliver on the web, due to challenges in accurate font enumeration and accessing low-level font data (for example, to apply filters and transformations). Current apps often rely on workarounds such as asking users to upload their fonts to a server where they are processed to get raw byte data, or installing a separate local program to provide additional capabilities.

The Local Font Access API has been created to address these problems.

The [Window.queryLocalFonts()](Web-API-Window-queryLocalFonts--87f939c3d2.md) method provides access to an array of locally-installed fonts, each represented by a [FontData](https://developer.mozilla.org/en-US/docs/Web/API/FontData) object instance. [FontData](https://developer.mozilla.org/en-US/docs/Web/API/FontData) has several properties providing access to names, styles, and families, and it also has a [blob()](https://developer.mozilla.org/en-US/docs/Web/API/FontData/blob) method providing access to a [Blob](Web-API-Blob--ebae84163e.md) containing the raw bytes of the underlying font file.

In terms of privacy and security:

- The Local Font Access API is designed to only provide access to the data required to solve the above problems. There is also no requirement for browsers to provide the full list of available local fonts, nor to provide the data in the same order as it appears on disk.
- When [Window.queryLocalFonts()](Web-API-Window-queryLocalFonts--87f939c3d2.md) is invoked, the user is asked for permission to access their local fonts. The status of this permission can be queried via the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) (the `local-fonts` permission).
- You can control access to this feature using a [local-fonts](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-fonts) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

## Interfaces

- [FontData](https://developer.mozilla.org/en-US/docs/Web/API/FontData)
  - : Represents a single local font face.

## Extensions to other interfaces

- [Window.queryLocalFonts()](Web-API-Window-queryLocalFonts--87f939c3d2.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an array of [FontData](https://developer.mozilla.org/en-US/docs/Web/API/FontData) objects representing the font faces available locally.

## Examples

For a working live demo, see our [Local Font Access API demo](https://mdn.github.io/dom-examples/local-font-access/).

### Feature detection

```js
if ("queryLocalFonts" in window) {
  // The Local Font Access API is supported
}
```

### Font enumeration

The following snippet will query for all available fonts, and log metadata. This could be used, for example, to populate a font-picker control.

```js
async function logFontData() {
  try {
    const availableFonts = await window.queryLocalFonts();
    for (const fontData of availableFonts) {
      console.log(fontData.postscriptName);
      console.log(fontData.fullName);
      console.log(fontData.family);
      console.log(fontData.style);
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

### Accessing low-level data

The [blob()](https://developer.mozilla.org/en-US/docs/Web/API/FontData/blob) method provides access to low-level [SFNT](https://en.wikipedia.org/wiki/SFNT) data — this is a font file format that can contain other font formats, such as PostScript, TrueType, OpenType, or Web Open Font Format (WOFF).

```js
async function computeOutlineFormat() {
  try {
    const availableFonts = await window.queryLocalFonts({
      postscriptNames: ["ComicSansMS"],
    });
    for (const fontData of availableFonts) {
      // `blob()` returns a Blob containing valid and complete
      // SFNT-wrapped font data.
      const sfnt = await fontData.blob();
      // Slice out only the bytes we need: the first 4 bytes are the SFNT
      // version info.
      // Spec: https://learn.microsoft.com/en-us/typography/opentype/spec/otff#organization-of-an-opentype-font
      const sfntVersion = await sfnt.slice(0, 4).text();

      let outlineFormat = "UNKNOWN";
      switch (sfntVersion) {
        case "\x00\x01\x00\x00":
        case "true":
        case "typ1":
          outlineFormat = "truetype";
          break;
        case "OTTO":
          outlineFormat = "cff";
          break;
      }
      console.log("Outline format:", outlineFormat);
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Local_Font_Access_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Local_Font_Access_API)

## See also

- [Use advanced typography with local fonts](https://developer.chrome.com/docs/capabilities/web-apis/local-fonts)
- [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)
- The [local-fonts](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-fonts) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) directive
