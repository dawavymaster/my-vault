---
title: MDN — Robust
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Robust
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb2615b73561a5ab8beb810f62480d56752efed0fc048a99c5365269f4ed2d97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 504
---

# MDN — Robust

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML: A good basis for accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) · [WAI-ARIA basics](../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md) · [Debugging HTML](../learn_web_development/Learn_web_development-Core-Structuring_content-Debugging_HTML--d1705e5750.md) · [Testing](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md) · [Understanding the Web Content Accessibility Guidelines (WCAG)](Web-Accessibility-Guides-Understanding_WCAG--ff643a10b3.md) · [Operable](Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Robust) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/guides/understanding_wcag/robust/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/guides/understanding_wcag/robust/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This article provides practical advice on how to write your web content so that it conforms to the success criteria outlined in the **Robust** principle of the Web Content Accessibility Guidelines (WCAG) 2.0 and 2.1. Robust states that content must be robust enough that it can be interpreted reliably by a wide variety of user agents, including assistive technologies. This can generally be achieved by following web standards and [testing rigorously](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md).

> [!NOTE]
> To read the W3C definitions for Robust and its guidelines and success criteria, see [Principle 4: Robust — Content must be robust enough that it can be interpreted reliably by a wide variety of user agents, including assistive technologies.](https://w3c.github.io/wcag/guidelines/22/#robust)

## Guideline 4.1 — Compatible: Maximize compatibility with current and future user agents, including assistive technologies

This guideline focuses on making content as compatible as possible, not only with current user agents (e.g., browsers), but also with future ones too.

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Success criteria</th>
      <th scope="col">How to conform to the criteria</th>
      <th scope="col">Practical resource</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>4.1.1 Parsing (A)</td>
      <td>
        <p>
          Content should be well-formed so it can be parsed successfully by
          browsers and other user agents such as screen readers.
        </p>
        <p>
          To pass this criterion, make sure that your HTML is as valid as
          possible. Use the
          <a href="https://validator.w3.org/">W3C validator</a> to validate your
          markup.
        </p>
      </td>
      <td>
        See
        <a href="../learn_web_development/Learn_web_development-Core-Structuring_content-Debugging_HTML--d1705e5750.md"
          >Debugging HTML</a
        >
        for a practical guide.
      </td>
    </tr>
    <tr>
      <td>4.1.2 Name, Role, Value (A)</td>
      <td>
        <p>
          The name and role of user interface components (e.g., form inputs,
          buttons, links, etc.) should be programmatically determinable.
        </p>
        <p>
          When using semantic elements correctly for their intended purpose,
          this criterion should be passed automatically. When scripting custom
          components, you will need to use WAI-ARIA roles and other features to
          make sure your controls will be interpreted and are able to be used as
          intended, e.g., not only by sighted mouse users, but also by
          screen reader users, keyboard-only users, etc.
        </p>
      </td>
      <td>
        See
        <a href="../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md"
          >HTML: A good basis for accessibility</a
        >
        and
        <a href="../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md"
          >WAI-ARIA basics</a
        >.
      </td>
    </tr>
    <tr>
      <td>
        4.1.3 Status Messages (AA)
      </td>
      <td>
        <p>
          Assistive technology users are made aware of new status messages added
          to the page.
        </p>
      </td>
      <td>
        <a
          href="https://www.w3.org/WAI/WCAG21/Understanding/status-messages.html"
          >Understanding Status Messages</a
        >
      </td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> Also see the WCAG description for [Guideline 4.1: Compatible: Maximize compatibility with current and future user agents, including assistive technologies.](https://w3c.github.io/wcag/guidelines/22/#compatible)

## See also

- [WCAG](Web-Accessibility-Guides-Understanding_WCAG--ff643a10b3.md)
  1. [Perceivable](Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
  2. [Operable](Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
  3. [Understandable](Web-Accessibility-Guides-Understanding_WCAG-Understandable--a99c2fe71c.md)
  4. Robust
