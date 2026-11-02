---
title: "Commit Guidelines"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/guides/commit_guide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/commit_guide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/commit_guide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Commit Guidelines

Section anchor. ^rst-da10e245b9c03c12

Access to directly submit changes is limited to people with commit access to the repository. Once you are provided
with commit access you can start committing directly instead of creating a patch file.

You can make commits from your Git client or using the Git command line tool. The following command will create a
commit and send it to the central repository:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/commit_guide.rst#L12).

If you leave out `-m "message"`, you will be prompted to type the message in a text editor.

**Tip**
You should make sure you are always on the latest revision before committing. You may not be able to commit
directly if there are conflicting changes in the latest revision.

To avoid this update your local repository before committing (run [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/commit_guide.rst)).

**See also**
[Blender's Git usage guide ](https://developer.blender.org/docs/handbook/contributing/using_git/)

**See also**
See [release branch ](https://developer.blender.org/docs/handbook/release_process/release_branch/) for
documentation on how to make commits to a specific release branch and how to create merge commits.

Reference anchor: `contribute-commit-good-message`. ^rst-e202c0fcdbecf185

## Writing a Good Commit Message

Section anchor. ^rst-50e62a8815b6779b

When making changes to the manual that directly relate to a specific commit (change) in Blender, it is helpful to make
the title of the commit the same as the commit made to Blender. It is requested that you include the commit hash of
the commit made to the Blender source code.

For example, the commit [rBM8473 ](https://developer.blender.org/rBM8473) includes a descriptive indicative of the
changes made along with the hash `rBa71d2b260170`. The hash can be extracted from the URL provided in the
Documentation task for a specific upcoming release.

----

Other more general changes do not have to follow the above policy however, it is still important to make the
description clear about what changes you made and why. It can be helpful to prefix the commit title with a prefix word
such as `Cleanup:` or `Fix:` when you are making general cleanups or fixes respectively.

Writing good commit messages helps administrators keep track of changes made and ensures all new features are properly
documented.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/commit_guide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/guides/commit_guide.html)
