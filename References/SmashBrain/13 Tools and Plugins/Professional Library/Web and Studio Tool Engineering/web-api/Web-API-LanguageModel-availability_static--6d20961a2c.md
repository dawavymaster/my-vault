---
title: 'MDN — LanguageModel: availability() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/availability_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d4039072cd42c77c82745cde9843d57c9ab2a21f58fd0a2dadd6b0e5daacf6d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 683
---

# MDN — LanguageModel: availability() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: create() static method](Web-API-LanguageModel-create_static--bb7f346fde.md) · [Prompt API](Web-API-Prompt_API--7c595ca0cc.md) · [Multimodal prompts](Web-API-Prompt_API-Multimodal--163d188b5f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/availability_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/availability_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/availability_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.LanguageModel.availability_static`

## Reference text

*[secure context required]*

The **`availability()`** static method of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface returns a status identifier indicating whether the browser's language model supports a given set of configuration options, without creating a session or triggering a download.

Use `availability()` before calling [LanguageModel.create()](Web-API-LanguageModel-create_static--bb7f346fde.md) to determine whether the desired configuration is supported. This avoids initiating a session only to have it fail, and lets you provide a meaningful fallback to users when the configuration is not supported.

## Syntax

```js-nolint
LanguageModel.availability()
LanguageModel.availability(options)
```

### Parameters

- `options` *[optional]*
  - : An object that represents the base set of options used when checking language model support.
    Properties include:
    - `expectedInputs` *[optional]*
      - : An array of objects representing the required input modalities and languages.
        Each object can include the following properties:
        - `type`
          - : An enumerated value indicating the content type. Must be one of:
            - `text`
              - : Plain text content.
            - `image`
              - : Image content.
            - `audio`
              - : Audio content.
            - `tool-call`
              - : A tool invocation issued by the model.
            - `tool-response`
              - : The result of a tool invocation.
        - `languages` *[optional]*
          - : An array of strings containing [BCP 47](https://www.rfc-editor.org/info/rfc5646/) language tags (for example, `en`, `fr`, `ja`) representing languages that the session is expected to handle. The user agent uses this list to determine whether the model supports the specified languages.
    - `expectedOutputs`
      - : An array of objects representing the required output modalities and languages.
        Each object can include the following properties:
        - `type`
          - : An enumerated value indicating the content type. Must be one of:
            - `text`
              - : Textual content.
            - `image`
              - : Image content.
            - `audio`
              - : Audio content.
            - `tool-call`
              - : A tool invocation issued by the model.
            - `tool-response`
              - : The result of a tool invocation.
        - `languages` *[optional]*
          - : An array of strings containing [BCP 47](https://www.rfc-editor.org/info/rfc5646/) language tags (for example, `en`, `fr`, `ja`) that the session is expected to output.
    - `tools`
      - : An array of objects representing tools available to the AI.
        Each object can include the following properties:
        - `name`
          - : A string giving the tool a unique name the model uses to refer to it when issuing a tool call.
        - `description`
          - : A string describing what the tool does.
            The model uses this description to decide when and whether to invoke the tool.
        - `inputSchema`
          - : An object containing a [JSON Schema](https://json-schema.org/) that describes the tool's input parameters.
            The model uses this schema to construct the arguments it passes to the tool's `execute` function.
        - `execute`
          - : A callback function that the user agent invokes when the model calls this tool.
            It can receive any arguments provided by the model as appropriate and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) representing the tool's result.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with one of the values listed below.

- `available`
  - : The model is ready to use with the given options.
- `downloadable`
  - : The model can support the given options but needs to download additional data to do so. The download has not yet started.
- `downloading`
  - : The model can support the given options with an additional data download. The download is currently in progress.
- `unavailable`
  - : The model cannot support the given options, or the user agent cannot determine availability, for example, due to a [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) error. In that case, the caller should retry or fall back to an alternative implementation.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the calling document is not fully active.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if usage of the method is blocked by a [language-model](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-language-model--8ea82ab97b.md) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).

## Examples

See also [Using the Prompt API > Checking configuration support](Web-API-Prompt_API-Using--cffba91e7a.md) and the [Complete example](Web-API-Prompt_API-Using--cffba91e7a.md) on the same page.

### Requesting input support

This example shows how to determine whether text and image inputs are supported by the model.

```js
const status = await LanguageModel.availability({
  expectedInputs: [{ type: "text" }, { type: "image" }],
});
```

### Checking availability for a specific language

This example tests whether the model supports English before asking it to translate Japanese text to English.

```js
const status = await LanguageModel.availability({
  expectedInputs: [{ type: "text", languages: ["ja"] }],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
});

if (status === "available") {
  const session = await LanguageModel.create({
    expectedInputs: [{ type: "text", languages: ["ja"] }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
  });

  const translation = await session.prompt([
    {
      role: "user",
      content: "Translate the following text into English",
    },
    {
      role: "user",
      content: "桜はきれいです",
    },
  ]);

  console.log(translation);
}
```

### Checking availability for multimodal input

[Multimodal input](Web-API-Prompt_API-Multimodal--163d188b5f.md) describes sessions that can use more than one type of input, such as text and images.
Since the availability of input types varies by language model, your code should check the availability of desired modes before creating a session.
An example is shown here.

```js
const availability = await LanguageModel.availability({
  expectedInputs: [{ type: "text" }, { type: "image" }],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
});

if (availability === "unavailable") {
  console.warn("This configuration is not supported.");
} else {
  const session = await LanguageModel.create({
    expectedInputs: [{ type: "text" }, { type: "image" }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/availability_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/availability_static)

## See also

- [LanguageModel.create()](Web-API-LanguageModel-create_static--bb7f346fde.md)
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
