---
title: "Editing the Manual"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/getting_started/local_editing/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Editing the Manual

Section anchor. ^rst-253c7372a0293884

You can modify the manual by editing local text files. These files are kept in sync with those online via a
repository, based on this the server will update the online manual.

The manual is written in the [reStructuredText ](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html) (RST) markup language and can be edited
using a plain text editor. For a local preview, you convert (build) the manual source files from RST into HTML web
pages.

## Update

Section anchor. ^rst-40adc416362abb62

Firstly, make sure that your local copy of the manual is up to date with the online repository using:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/editing.rst#L20).

## Writing

Section anchor. ^rst-1df8a1e81e7b8c78

You can now edit the documentation files, which are the `.rst` files inside the `manual` folder using a text
editor of your choice.

Be sure to check the [Writing Style Guide](../../guides/writing_guide.md) for conventions and
[Markup Style Guide](../../guides/markup_guide.md) to learn how to write in the reStructuredText markup language.

Happy writing!

### Bigger Changes

Section anchor. ^rst-5b892a32096295ed

If you are going to add or overhaul a section, be sure to check carefully that it does not already exist. In some
places, the docs are so disorganized that sections may be duplicated or in a strange location. In the case that you
find a duplicate or out of place section, [create an issue ](https://projects.blender.org/blender/documentation/issues/new) explaining the issue, and optionally include a
revision (actual changes).

Before you make any edits that are not simple and plainly justified (for example, moving folders around), you should
verify with a manual maintainer that your contribution is along the community's vision for the manual. This ensures
the best use of your time and good will as it is otherwise possible that, for some reason, your changes will conflict
and be rejected or need time-consuming review. For example, another person may be already working on the section you
wish to change, the section may be scheduled for deletion or to be updated according to a planned change to Blender.

[Communicating](../../index.md#^rst-eb36d295f00875ea) early and frequently is the key to have a productive environment, to not
waste people's effort and to attain a better Blender manual as a result.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/editing.rst#L54).

### Getting Help/Answers

Section anchor. ^rst-f761acd0a78c5a76

If you are in doubt about functionality that you wish to document, you should pose your questions to the Blender
developers responsible for that area or ask at the unofficial user support channel in the `#docs` or
`#blender-coders` channel in [blender-chat](../../../../getting_started/about/community.md#^rst-bcb5e83a5c49996c).

Blender itself has a system of module owners with developer and artist members who are responsible for the design and
maintenance of the assigned Blender areas. See the [module pages ](https://projects.blender.org/blender/blender/wiki) for more information.

## Preview

Section anchor. ^rst-122f9a91bc8d202f

To view your changes, build the manual [as instructed](build.md).
Open the generated `.html` files inside the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/editing.rst) folder using your web browser,
or refresh the page if you have it open already.

## Upload

Section anchor. ^rst-799e8f62a1887268

When you are happy with your changes, you can upload them, so that they will be in the online manual. At first, this
is done by submitting patches so that someone can review your changes and give you feedback. After, you can commit
your changes directly. This process is described in detail in the next section.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/getting_started/local_editing/editing.html)
