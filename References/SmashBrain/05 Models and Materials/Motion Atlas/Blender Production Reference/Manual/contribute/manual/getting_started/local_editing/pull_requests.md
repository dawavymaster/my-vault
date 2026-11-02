---
title: "Pull Requests"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/getting_started/local_editing/pull_requests.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Pull Requests

Section anchor. ^rst-71191f5ec15d97fd

This page describes the tools used for code contribution and review.

Reviews are a key measure to assure changes are of a good quality.
They help preventing bugs, design inconsistencies, or potential maintenance problems.
And having your work reviewed also generally keeps you on your toes.

**Note**
Writers who have been given commit access can commit to the main repository without needing to fork the repository.

See [Commit Guidelines](../../guides/commit_guide.md) if this applies to you.

## One Time Setup

Section anchor. ^rst-9d476e4324ad90d2

This assumes you have the Blender manual repository already checked out on your computer, following the [install instructions](install/index.md).

### Fork

Section anchor. ^rst-08fcc96991227e1c

1. Go to Blender repository and click the Fork button.
1. Confirm the fork with the default settings.
1. Now you will have to add your personal fork as a remote in your local git repository.
    Click *SSH* to see the correct URL, and then add it like this:
    > **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst#L34).

**Note**
In order to push to the fork repository, you need an SSH key. If you don't already have the file
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst), there's a simple command to generate such keys which works on Linux, macOS, and in Git Bash
on Windows:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst#L42).

This command will generate a private key id_rsa and a public key id_rsa.pub in `~/.ssh`. The private key must
never be shown or sent to anyone else to avoid compromising your account, but the public key is safe to share.

The contents of [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst) can be copied and pasted into the [account settings on projects.blender.org ](https://projects.blender.org/user/settings/keys), after clicking "Add Key". Any name for the SSH key is ok.

## Workflow

Section anchor. ^rst-ad482f360d5cfd35

The workflow for working with pull requests can be found in the
[Blender Developer's Documentation ](https://developer.blender.org/docs/handbook/contributing/pull_requests/).

Note, some text in the above guideline is focused on the main Blender repository, however, the workflow is the same
for any Blender project.

## Guidelines for Reviewers

Section anchor. ^rst-09d96a94ebcc50a2

- The pull request text should be usable as the git commit message (see the [guidelines](../../guides/commit_guide.md#^rst-e202c0fcdbecf185) for details).
- Be explicit when some changes are to be addressed before committing, without the need for a review iteration.
- If the pull request is not approved the author is expected to make another iteration.
- If the change needs agreement on the design task first, put the pull request on hold by adding a `WIP:` prefix in
the title, indicating the author considers the pull request not ready to be merged. No review is expected unless the
author specifically asks for it.
- Writers are expected to reply to pull requests in 3 working days.
- Add relevant modules/projects to the labels.
- Encourage new writers to do review, it's a good way to learn and important to grow the project.

## Tips

Section anchor. ^rst-175239efcff20f55

- To get the patch file, add .patch to the end of the URL of the pull request. Example:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst#L81).

- Checkout a pull request into a detached head (not leaving behind a branch). Example:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst#L85).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/pull_requests.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/getting_started/local_editing/pull_requests.html)
