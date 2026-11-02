---
title: MDN — TextFormat
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextFormat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a6150b2ece41ed08ab0a19c66065d28a6e24e38a786d198a992a141ac11b59fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 374
upstream_status:
- experimental
---

# MDN — TextFormat

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [EditContext: textformatupdate event](Web-API-EditContext-textformatupdate_event--a971ae10da.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textformat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textformat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextFormat`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat)

The **`TextFormat`** interface represents specific formatting that should be applied to a range of text in an editable text region that's attached to an [EditContext](Web-API-EditContext--f8c8ebdf32.md) instance. The text formatting is requested by the [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) window that the user is composing text with.

When using one of the default editable regions of the web, such as a [`<textarea>`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, IME composition is handled by the browser and operating system for you. For example, when using Japanese IME in a textarea, on Windows, the following text formats can be applied:

- When text is being composed with the keyboard, the typed characters have a thin wavy underline:

  [Source image: A textarea in Microsoft Edge on Windows with some Japanese text being composed from the IME window](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/ime-squiggle-underline.png)

- When the user selects a suggestion from the list of candidates in the IME window, the text is replaced and is underlined with a thick solid line:

  [Source image: A textarea in Microsoft Edge on Windows with some Japanese text being selected from the IME window](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/ime-solid-underline.png)

When creating your own custom editable region by using the [EditContext API](https://developer.mozilla.org/en-US/docs/Web/API/EditContext%20API), you need to handle IME composition yourself. You should listen for the [textformatupdate](Web-API-EditContext-textformatupdate_event--a971ae10da.md) event, which gives you the list of text formats that the IME window wants to apply to the text being composed. You should then update the formatting of the text displayed in your editable region accordingly.

## Constructor

- [TextFormat()](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/TextFormat) *[experimental]*
  - : Returns a new `TextFormat` instance.

## Instance properties

- [TextFormat.rangeStart](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/rangeStart) *[read-only]* *[experimental]*
  - : The start position of the text range that needs to be formatted with the given text format.
- [TextFormat.rangeEnd](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/rangeEnd) *[read-only]* *[experimental]*
  - : The end position of the text range that needs to be formatted with the given text format.
- [TextFormat.underlineStyle](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/underlineStyle) *[read-only]* *[experimental]*
  - : The style of the underline that needs to be applied to the text range that is being formatted.
- [TextFormat.underlineThickness](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat/underlineThickness) *[read-only]* *[experimental]*
  - : The thickness of the underline that needs to be applied to the text range that is being formatted.

## Examples

### Using the `textformatupdate` event

In the following example, the `textformatupdate` event is used to log the various formats that the IME composition window wants to apply to text ranges in the editable element. Note that the event listener callback in this example is only called when using an IME window to compose text.

```html
<div id="editor"></div>
```

```css hidden
#editor {
  height: 200px;
  background: #eeeeee;
}
```

```js
const editorEl = document.getElementById("editor");
const editContext = new EditContext(editorEl);
editorEl.editContext = editContext;

editContext.addEventListener("textformatupdate", (e) => {
  // Get the TextFormat instances.
  const formats = e.getTextFormats();

  // Iterate over the TextFormat instances.
  for (const format of formats) {
    console.log(
      `Applying a ${format.underlineThickness} ${format.underlineStyle} underline between ${format.rangeStart} and ${format.rangeEnd}.`,
    );
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextFormat)
