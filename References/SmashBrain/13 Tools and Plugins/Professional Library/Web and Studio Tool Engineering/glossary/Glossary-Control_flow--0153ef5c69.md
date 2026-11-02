---
title: MDN — Control flow
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Control_flow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0aa45dcd5951a09f40150cef2b7e27a545983ba2cb96d47adcfee0957db21c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — Control flow

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Control flow and error handling](../web-javascript/Web-JavaScript-Guide-Control_flow_and_error_handling--5f7406beaf.md) · [JavaScript reference](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Control_flow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/control_flow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/control_flow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Control flow** is the order in which the computer executes statements in a script.

Code is run in order from the first line in the file to the last line, unless the computer runs across the (extremely frequent) structures that change the control flow, such as conditionals and loops.

For example, imagine a script used to validate user data from a webpage form. The script submits validated data, but if the user, say, leaves a required field empty, the script prompts them to fill it in. To do this, the script uses a [conditional](https://developer.mozilla.org/en-US/docs/Glossary/Conditional) structure or `if...else`, so that different code executes depending on whether the form is complete or not:

```js
if (isEmpty(field)) {
  promptUser();
} else {
  submitForm();
}
```

A typical script in [JavaScript](Glossary-JavaScript--f7bd363848.md) or [PHP](https://developer.mozilla.org/en-US/docs/Glossary/PHP) (and the like) includes many control structures, including conditionals, [loops](https://developer.mozilla.org/en-US/docs/Glossary/Loop) and [functions](Glossary-Function--85371a7081.md). Parts of a script may also be set to execute when [events](https://developer.mozilla.org/en-US/docs/Glossary/Event) occur.

For example, the above excerpt might be inside a function that runs when the user clicks the **Submit** button for the form. The function could also include a loop, which iterates through all of the fields in the form, checking each one in turn. Looking back at the code in the `if` and `else` sections, the lines `promptUser` and `submitForm` could also be calls to other functions in the script. As you can see, control structures can dictate complex flows of processing even with only a few lines of code.

Control flow means that when you read a script, you must not only read from start to finish but also look at program structure and how it affects order of execution.

## See also

- [JavaScript Reference - Control flow](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md)
- [Control flow and error handling](../web-javascript/Web-JavaScript-Guide-Control_flow_and_error_handling--5f7406beaf.md)
- [Control flow](https://en.wikipedia.org/wiki/Control_flow) on Wikipedia
