---
title: "Style Guide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/translate_manual/style_guide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/style_guide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/style_guide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Style Guide

Section anchor. ^rst-c46a7e48113f84a8

This page covers conventions concerning the translations.

**Note**
- We expect our readers to use the English version of Blender, not a translated one.
- The translations are licensed under the same [License](../../copyright.md) as the original.

## Should I Translate\.\.\. ?

Section anchor. ^rst-e48396d66268f59d

### Maybe

Section anchor. ^rst-4fdbee34215f1013

**Hyperlinks**
May be translated, but only as an addition, not as a replacement.
Keep the original link text and add the translation alongside.
See also [Adding Text](style_guide.md#^rst-bd721c20b7c3f377).

**Technical Terms**
Translate only if the localized expression is commonly used and well understood.
Otherwise, keep the English term.
See also [Technical Terms](style_guide.md#^rst-eef43e322f803310).

**Unclear Text**
If you are not sure you understood the meaning, mark the text as *fuzzy* and/or add a translator comment.
Another translator may be able to clarify it.

**UI Elements**
UI elements should use the same translation as in Blender's user interface.
If the UI element has not yet been translated, keep the English term
and add the translation in parentheses.

### Never

Section anchor. ^rst-3a6c691f1d03e528

**Images**
You probably will not find the original scene if it is a screenshot of a file and it is too much load on the server
(and too much work for you).

## Technical Terms

Section anchor. ^rst-eef43e322f803310

In general, the technical terms used in computer graphics are quite new or even downright neologisms invented for the
needs, so they do not always have a translation in your language. Moreover, a large part of Blender users use its
English interface.

As a result, unless a term has an evident translation, you should preferably use the English one, *putting it in
italic*. You can then find a translation for it, which you will use from times to times (e.g. to avoid
repetitions...). This is also valid in the other way: even when a term has a straightforward translation, do not
hesitate to use its English version from times to times, to get the reader used with it...

If a term is definitively not translatable, simply use the English one, but make sure its glossary entry is
translated.

In the glossary, the English term is written first (to maintain alphabetic order) with the translated entry following
in parenthesis, when appropriate.

## Adding Text

Section anchor. ^rst-bd721c20b7c3f377

Generally, **you should always translate exactly what is in the text**, and avoid providing updates or extra
information.

But sometimes that is necessary, for example when talking about the manual itself: To a foreign reader it is not
clear, that they can contribute English text only, whereas this is obvious to an English reader.

In these (rare) cases you can and should provide extra information.

## Keeping Pages Up To Date

Section anchor. ^rst-84b1d14a1aee03b0

When the manual is updated, those translations which are outdated will be marked as fuzzy. To keep track with that,
you can use a tool we created for that task, see [How to install it](contribute.md#^rst-dc28ea6cc780650a).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/style_guide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/translate_manual/style_guide.html)
