---
title: MDN — Media types (MIME types)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17118da181bce0993ab09406f2f73229d9e90c57d9a790d8c95fb75dd7dba6af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2665
---

# MDN — Media types (MIME types)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Properly configuring server MIME types](../learn_web_development/Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md) · [FormData](../web-api/Web-API-FormData--8065b9d797.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/mime_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/mime_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

A **media type** (formerly known as a **Multipurpose Internet Mail Extensions or MIME type**) indicates the nature and format of a document, file, or assortment of bytes.
MIME types are defined and standardized in IETF's [RFC 6838](https://www.rfc-editor.org/rfc/rfc6838.html).

The [Internet Assigned Numbers Authority (IANA)](https://www.iana.org/) is responsible for all official MIME types, and you can find the most up-to-date and complete list at their [Media Types](https://www.iana.org/assignments/media-types) page.

> [!WARNING]
> Browsers use the MIME type, _not the file extension_, to determine how to process a URL,
> so it's important that web servers send the correct MIME type in the response's [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header.
> If this is not correctly configured, browsers are likely to misinterpret the contents of files, sites will not work correctly, and downloaded files may be mishandled.

## Structure of a MIME type

A MIME type most commonly consists of just two parts: a _type_ and a _subtype_, separated by a slash (`/`) — with no whitespace between:

```plain
type/subtype
```

The **_type_** represents the general category into which the data type falls, such as `video` or `text`.

The **_subtype_** identifies the exact kind of data of the specified type the MIME type represents.
For example, for the MIME type `text`, the subtype might be `plain` (plain text), `html` ([HTML](../glossary/Glossary-HTML--e5274ed210.md) source code), or `calendar` (for iCalendar/`.ics`) files.

Each type has its own set of possible subtypes. A MIME type always has both a type and a subtype, never just one or the other.

An optional **parameter** can be added to provide additional details:

```plain
type/subtype;parameter=value
```

For example, for any MIME type whose main type is `text`, you can add the optional `charset` parameter to specify the character set used for the
characters in the data.
If no `charset` is specified, the default is [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) (`US-ASCII`) unless overridden by the [user agent's](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) settings.
To specify a UTF-8 text file, the MIME type `text/plain;charset=UTF-8` is used.

MIME types are case-insensitive but are traditionally written in lowercase. The parameter values can be case-sensitive.

### Types

There are two classes of type: **discrete** and **multipart**.
Discrete types are types which represent a single file or medium, such as a single text or music file, or a single video.
A multipart type represents a document that's comprised of multiple component parts, each of which may have its own individual MIME type; or, a multipart type may encapsulate multiple files being sent together in one transaction.
For example, multipart MIME types are used when attaching multiple files to an email.

#### Discrete types

The discrete types currently registered with the IANA are:

- `application`
  - : Any kind of binary data that doesn't fall explicitly into one of the other types;
    either data that will be executed or interpreted in some way or binary data that requires a specific application or category of application to use.
    Generic binary data (or binary data whose true type is unknown) is `application/octet-stream`.
    Other common examples include `application/pdf`, `application/pkcs8`, `application/wasm`, and `application/zip`.
    [(See application type registry at IANA)](https://www.iana.org/assignments/media-types#application)
- `audio`
  - : Audio or music data. Examples include `audio/mpeg`,
    `audio/vorbis`.
    [(See audio type registry at IANA)](https://www.iana.org/assignments/media-types#audio)
- `example`
  - : Reserved for use as a placeholder in examples showing how to use MIME types.
    These should never be used outside of sample code listings and documentation.
    `example` can also be used as a subtype;
    for instance, in an example related to working with audio on the web, the MIME type `audio/example` can be used to indicate that the type is a placeholder and should be replaced with an appropriate one when using the code in the real world.
- `font`
  - : Font/typeface data. Common examples include `font/woff`, `font/ttf`, and `font/otf`.
    [(See font type registry at IANA)](https://www.iana.org/assignments/media-types#font)
- `image`
  - : Image or graphical data including both bitmap and vector still images as well as
    animated versions of still image formats such as animated [GIF](https://developer.mozilla.org/en-US/docs/Glossary/GIF) or APNG.
    Common examples are `image/jpeg`, `image/png`, and `image/svg+xml`.
    [(See image type registry at IANA)](https://www.iana.org/assignments/media-types#image)
- `model`
  - : Model data for a 3D object or scene. Examples include `model/3mf` and `model/vrml`.
    [(See model type registry at IANA)](https://www.iana.org/assignments/media-types#model)
- `text`
  - : Text-only data including any human-readable content, source code, or textual data such as comma-separated value (CSV) formatted data.
    Examples include: `text/plain`, `text/csv`, and `text/html`.
    [(See text type registry at IANA)](https://www.iana.org/assignments/media-types#text)
- `video`
  - : Video data or files, such as MP4 movies (`video/mp4`).
    [(See video type registry at IANA)](https://www.iana.org/assignments/media-types#video)

For text documents without a specific subtype, `text/plain` should be used.
Similarly, for binary documents without a specific or known subtype, `application/octet-stream` should be used.

#### Multipart types

**Multipart** types indicate a category of document broken into
pieces, often with different MIME types; they can also be used — especially in email
scenarios — to represent multiple, separate files which are all part of the same
transaction. They represent a **composite document**.

Except for `multipart/form-data`, used in the [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) method of [HTML Forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md), and `multipart/byteranges`, used with [206](Web-HTTP-Reference-Status-206--32d1cc2235.md) `Partial Content` to send part of a document, HTTP doesn't handle multipart documents in a special way: the message is transmitted to the browser (which will likely
show a "Save As" window if it doesn't know how to display the document).

There are two multipart types:

- `message`
  - : A message that encapsulates other messages. This can be used, for instance, to represent an email that includes a forwarded message as part of its data,
    or to allow sending very large messages in chunks as if it were multiple messages.
    Examples include `message/rfc822` (for forwarded or replied-to message quoting) and `message/partial` to allow breaking a large message into smaller ones automatically to be reassembled by the recipient.
    [(See message type registry at IANA)](https://www.iana.org/assignments/media-types#message)
- `multipart`
  - : Data that consists of multiple components which may individually have different MIME types.
    Examples include `multipart/form-data` (for data produced using the [FormData](../web-api/Web-API-FormData--8065b9d797.md) API) and `multipart/byteranges` (defined in [RFC 7233](https://www.rfc-editor.org/rfc/rfc7233.html) and used with [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md)'s [206](Web-HTTP-Reference-Status-206--32d1cc2235.md)
    "Partial Content" response returned when the fetched data is only part of the content, such as is delivered using the [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header).
    [(See multipart type registry at IANA)](https://www.iana.org/assignments/media-types#multipart)

## Important MIME types for Web developers

### application/octet-stream

This is the default for binary files. As it means _unknown binary_ file, browsers usually don't execute it, or even ask if it should be executed. They treat it as if the [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) header was set to `attachment`, and propose a "Save As" dialog.

### text/plain

This is the default for textual files. Even if it really means "unknown textual file," browsers assume they can display it.

> [!NOTE]
> `text/plain` does not mean "any kind of textual data."
> If they expect a specific kind of textual data, they will likely not consider it a match.
> Specifically if they download a `text/plain` file from a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element declaring a CSS file, they will not recognize it as a valid CSS file if presented with `text/plain`.
> The CSS mime type `text/css` must be used.

### text/css

CSS files used to style a Web page **must** be sent with `text/css`.
If a server doesn't recognize the `.css` suffix for CSS files, it may send them with `text/plain` or `application/octet-stream` MIME types.
If so, they won't be recognized as CSS by most browsers and will be ignored.

### text/html

All HTML content should be served with this type. Alternative MIME types for XHTML (like `application/xhtml+xml`) are mostly useless nowadays.

> [!NOTE]
> Use `application/xml` or `application/xhtml+xml` if you want XML's strict parsing rules, [`<![CDATA[…]]>`](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection) sections, or elements that aren't from HTML/SVG/MathML namespaces.

### text/javascript

JavaScript content should always be served with the MIME type `text/javascript`.
For historic reasons, browsers may support some [legacy JavaScript types](#legacy_javascript_mime_types) listed below, but you should not assume scripts served with any MIME type other than `text/javascript` will always load or run.

Note that in HTML the [`type`](../web-html/Web-HTML-Reference-Elements-script-type--df7a3b8fa4.md) attribute for [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements may only contain the **JavaScript MIME type essence**: `text/javascript` or one of the keywords `module` (for ES modules) or `importmap`.
Including any parameter in the `type` attribute, such as `charset=utf-8`, is the same as setting the `type` to [an unrecognized value](../web-html/Web-HTML-Reference-Elements-script-type--df7a3b8fa4.md): the script content is treated as a data block and is not executed as JavaScript.
Note that setting `type="text/javascript"` is no longer necessary; this is the default for `<script>` elements, so you may omit the `type` attribute entirely in this case.
In contrast, when using the HTTP [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header you may optionally specify the `charset` parameter as usual.

For more information see: [IANA Media Types registry](https://www.iana.org/assignments/media-types#text), [RFC 9239](https://www.rfc-editor.org/info/rfc9239/), and the [HTML specification](https://html.spec.whatwg.org/multipage/scripting.html#scriptingLanguages:text/javascript).

#### Legacy JavaScript MIME types

In addition to the `text/javascript` MIME type, for historical reasons, the [MIME Sniffing Standard](https://mimesniff.spec.whatwg.org/)
(the definition of how browsers should interpret MIME types and figure
out what to do with content that doesn't have a valid one) also allows JavaScript to be served using any of the following legacy JavaScript MIME types:

- `application/javascript` *[deprecated]*
- `application/ecmascript` *[deprecated]*
- `application/x-ecmascript` [Upstream template: Non-standard_Inline]
- `application/x-javascript` [Upstream template: Non-standard_Inline]
- `text/ecmascript` *[deprecated]*
- `text/javascript1.0` [Upstream template: Non-standard_Inline]
- `text/javascript1.1` [Upstream template: Non-standard_Inline]
- `text/javascript1.2` [Upstream template: Non-standard_Inline]
- `text/javascript1.3` [Upstream template: Non-standard_Inline]
- `text/javascript1.4` [Upstream template: Non-standard_Inline]
- `text/javascript1.5` [Upstream template: Non-standard_Inline]
- `text/jscript` [Upstream template: Non-standard_Inline]
- `text/livescript` [Upstream template: Non-standard_Inline]
- `text/x-ecmascript` [Upstream template: Non-standard_Inline]
- `text/x-javascript` [Upstream template: Non-standard_Inline]

> [!NOTE]
> Even though any given [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) may support any or all of these, you should only use `text/javascript`.
> It's the only MIME type guaranteed to work now and into the future.

### application/json

[JavaScript Object Notation (JSON)](https://developer.mozilla.org/en-US/docs/Glossary/JSON) is a standard text-based format for representing structured data based on JavaScript object syntax.
It is commonly used for transmitting data in web applications.

### Image types

Files whose MIME type is `image` contain image data.
The subtype specifies which specific image file format the data represents.

The following image types are used commonly enough to be considered _safe_ for use on web pages:

- [`image/apng`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md): Animated Portable Network Graphics (APNG)
- [`image/avif`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md) : AV1 Image File Format (AVIF)
- [`image/gif`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md): Graphics Interchange Format (GIF)
- [`image/jpeg`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md): Joint Photographic Expert Group image (JPEG)
- [`image/png`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md): Portable Network Graphics (PNG)
- [`image/svg+xml`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md): Scalable Vector Graphics (SVG)
- [`image/webp`](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md): Web Picture format (WEBP)

The [Image file type and format guide](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md) provides information and recommendations about when to use the different image formats.

### Audio and video types

As is the case for images, HTML doesn't mandate that web browsers support any specific file and codec types for the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements, so it's important to consider your target audience and the range of browsers (and versions of those browsers) they may be using when choosing the file type and codecs to use for media.

Our [media container formats guide](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md) provides a list of the file types that are commonly supported by web browsers,
including information about what their special use cases may be, any drawbacks they have, and compatibility information, along with other details.

The [audio codec](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md) and [video codec](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md) guides list the various codecs that web browsers often support, providing compatibility details along with technical information such as how many audio channels they support, what sort of compression is used, and what bit rates and so forth they're useful at.
The [codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) guide expands upon this by specifically covering the codecs supported by the major web browsers, so you can choose the codecs that best cover the range of browsers you wish to support.

As for MIME types of audio or video files, they typically specify the container format (file type).
The optional [codecs parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) can be added to the MIME type to further specify which codecs to use and what options were used to encode the media, such as codec profile, level, or other such information.

For more information on common media types, see the [Common MIME types](Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md) page.

### multipart/form-data

The `multipart/form-data` type can be used when sending the values of a completed [HTML Form](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) from browser to server.

As a multipart document format, it consists of different parts, delimited by a boundary (a string starting with a double dash `--`).
Each part is its own entity with its own HTTP headers, [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md), and [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) for file uploading fields.

```http
Content-Type: multipart/form-data; boundary=boundaryString
(other headers associated with the multipart document as a whole)

--boundaryString
Content-Disposition: form-data; name="myFile"; filename="img.jpg"
Content-Type: image/jpeg

(data)
--boundaryString
Content-Disposition: form-data; name="myField"

(data)
--boundaryString
(more subparts)
--boundaryString--
```

The following `<form>`:

```html
<form
  action="http://localhost:8000/"
  method="post"
  enctype="multipart/form-data">
  <label>Name: <input name="myTextField" value="Test" /></label>
  <label><input type="checkbox" name="myCheckBox" /> Check</label>
  <label> Upload file: <input type="file" name="myFile" /> </label>
  <button>Send the file</button>
</form>
```

will send this message:

```http
POST / HTTP/1.1
Host: localhost:8000
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.9; rv:50.0) Gecko/20100101 Firefox/50.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
Connection: keep-alive
Upgrade-Insecure-Requests: 1
Content-Type: multipart/form-data; boundary=---------------------------8721656041911415653955004498
Content-Length: 465

-----------------------------8721656041911415653955004498
Content-Disposition: form-data; name="myTextField"

Test
-----------------------------8721656041911415653955004498
Content-Disposition: form-data; name="myCheckBox"

on
-----------------------------8721656041911415653955004498
Content-Disposition: form-data; name="myFile"; filename="test.txt"
Content-Type: text/plain

Simple file.
-----------------------------8721656041911415653955004498--
```

### multipart/byteranges

The `multipart/byteranges` MIME type is used to send partial responses to the browser.

When the [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) status code is sent, this MIME type indicates that the document is composed of several parts, one for each of the
requested ranges. Like other multipart types, the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) uses a `boundary` to separate the pieces.
Each piece has a [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header with its actual type and a [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) of the range it represents.

```http
HTTP/1.1 206 Partial Content
Accept-Ranges: bytes
Content-Type: multipart/byteranges; boundary=3d6b6a416f9b5
Content-Length: 385

--3d6b6a416f9b5
Content-Type: text/html
Content-Range: bytes 100-200/1270

eta http-equiv="Content-type" content="text/html; charset=utf-8" />
    <meta name="viewport" content
--3d6b6a416f9b5
Content-Type: text/html
Content-Range: bytes 300-400/1270

-color: #f0f0f2;
        margin: 0;
        padding: 0;
        font-family: "Open Sans", "Helvetica
--3d6b6a416f9b5--
```

## Importance of setting the correct MIME type

Some server configurations may use the associated MIME type to perform optimizations, such as file concatenation, compression, or caching. See [h5bp/server-configs-apache](https://github.com/h5bp/server-configs-apache/blob/main/h5bp/web_performance/compression.conf) for an example of an Apache configuration that compresses files of certain MIME types.

Most web servers send unrecognized resources as the `application/octet-stream` MIME type.
For security reasons, most browsers do not allow setting a custom default action (like "Open in Word") for such resources, forcing the user to save it to disk to use it.

Some common incorrect server configurations:

- RAR-compressed files.
  In this case, the ideal would be the true type of the original files; this is often impossible as .RAR files can hold several resources of different types.
  In this case, configure the server to send `application/x-rar-compressed`.
- Audio and video.
  Only resources with the correct MIME Type will be played in [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) or [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements.
  Be sure to specify the correct [media type for audio and video](../web-media/Web-Media-Guides-Formats--8b53da79ac.md).
- Proprietary file types.
  A specific type like `application/vnd.mspowerpoint` lets users open such files automatically in the presentation software of their choice.

## MIME sniffing

In the absence of a MIME type, or in certain cases where browsers believe they are incorrect, browsers may perform _MIME sniffing_ — guessing the correct MIME type by looking at the bytes of the resource.

Each browser performs MIME sniffing differently and under different circumstances.
(For example, Safari will look at the file extension in the URL if the sent MIME type is unsuitable.)
There are security concerns as some MIME types represent executable content.
Servers can prevent MIME sniffing by sending the [X-Content-Type-Options](Web-HTTP-Reference-Headers-X-Content-Type-Options--dc4c6eb0e8.md) header.

## Other methods of conveying document type

MIME types are not the only way to convey document type information:

- Filename suffixes are sometimes used, especially on Microsoft Windows.
  Not all operating systems consider these suffixes meaningful (such as Linux and macOS), and there is no guarantee they are correct.
- Magic numbers. The syntax of different formats allows file-type inference by looking at their byte structure.
  For example, GIF files start with the `47 49 46 38 39` hexadecimal value (`GIF89`), and PNG files with `89 50 4E 47` (`.PNG`).
  Not all file types have magic numbers, so this is not 100% reliable either.

## See also

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- [Guide to media types used on the web](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
- [Properly configuring server MIME types](../learn_web_development/Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md)
