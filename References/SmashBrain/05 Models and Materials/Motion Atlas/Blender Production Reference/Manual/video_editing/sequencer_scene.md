---
title: "Sequencer Scene"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/sequencer_scene.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/sequencer_scene.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/sequencer_scene.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Sequencer Scene

Section anchor. ^rst-94c9c5e4baed5c48

The video sequencer uses a separate scene data-block that contains the edit. This is the *Sequencer Scene*.

Having a separated scene for the video sequencer has multiple benefits, like managing different
versions of an edit within the same file. Another important use-case is working with
different scenes in the file and scene strips. See the section below about working with multiple scenes
and scene strips.

## Usage

Section anchor. ^rst-d71dca37f3213340

### Creating a Sequencer Scene

Section anchor. ^rst-38d56b254fcfde62

To start using the Sequencer, you first need to create or use an existing Scene.

1. Open a workspace that contains a [Video Sequence Editor](../editors/video_sequencer/index.md).
1. Press the "New" button in the [Sequencer header region](../editors/video_sequencer/sequencer/navigating.md) to
    create a new Sequencer Scene, or select an existing Scene.

### Working with Multiple Scenes

Section anchor. ^rst-fedadc956cf3c777

Since the sequencer scene is separate from the active scene in the window
it is possible to work with scene strips in the sequencer while also viewing
and editing the referenced scenes within the same workspace.

A common setup includes:

* Workspace with a Video Sequence Editor and a 3D Viewport.
* In the VSE, a Sequencer Scene (e.g. called "Edit").
* Multiple other scenes in the same file e.g. for different locations or shots.

Now add a few scene strips in the sequencer using the existing scenes (or new scenes).
Then enable the Sync Scene Time option in the Sequencer Playback Controls region.
This will update the active scene (and therefore what is visible in the 3D Viewport)
with whatever scene the current scene strip in the Sequencer references.

This setup allows for quick switching between different scenes just by scrubbing/playing
the Sequencer timeline.

## Playback Context

Section anchor. ^rst-94de38f9e95b989e

Since the Sequencer Scene can be different from the active scene, playback is contextual,
meaning that depending on where playback is started, a different scene might be playing.

Playing back the scene from the Sequencer plays the Sequencer Scene.
All other editors play back the active scene in the window.

## Rendering

Section anchor. ^rst-4851432086462273

The render and output settings of the Sequencer Scene are the same as for regular scenes.
They can be found in the Output tab in the Properties editor. Note that these settings
follow the active scene in the window by default (unless there is a Scene pinned to the
properties editor).

When the active scene is different from the Sequencer Scene in the current workspace,
the "Render" menu will include separate options to render the Sequencer Scene (and not the active Scene).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/sequencer_scene.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/sequencer_scene.html)
