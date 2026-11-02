---
title: "Storyboarding App Template"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/storyboarding/app_template.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/storyboarding/app_template.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/storyboarding/app_template.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Storyboarding App Template

Section anchor. ^rst-6ee95b9a5671607a

The *Storyboarding* app template provides a ready-to-use setup for creating storyboards
in Blender, combining 2D drawing and scene management tools in one workspace.

It is based on the *2D Animation* template, but adds a configured Video Sequence Editor (VSE)
for organizing shots using the *Sync Scene* feature.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video_editing-storyboarding-app_template.webp).
The default Storyboarding App template.

## Overview

Section anchor. ^rst-c3a5d67e6a5a5bd5

This template streamlines the process of planning and sketching shots for animation or film
projects. Each shot is represented as its own scene, allowing independent Grease Pencil drawings,
camera settings, and timing, while the Sequencer serves as a master timeline to organize shots.

## Features

Section anchor. ^rst-475ae459f2591015

- **Based on the 2D Animation Template:**
Includes the familiar 2D drawing workspace with a *Grease Pencil* object for sketching.

- **Sequencer with Sync Scene Enabled:**
The Sequencer editor is set to *Sync Scene*, allowing each strip in the timeline to automatically
switch and display its corresponding scene when selected. This makes it easy to jump between
shots during editing.

- **Preconfigured Scenes:**

- **Edit Scene:** A master scene used in the Sequencer to assemble all shots.
- **Shot.000 (Asset):** A pre-made *Scene Asset* that serves as a blueprint for new shots.
Users can duplicate this asset in the Sequencer to create new shots quickly.
- **Shot.001 and Shot.002:** Example shot scenes created from the *Shot.000* asset.

## Default Settings

Section anchor. ^rst-1d7ae8cad6a0fd06

- The **Edit** scene has a default length of **10 seconds**, providing a concise overview of
the full storyboard sequence.
- Each **shot scene** is set to **2 seconds** by default, offering a shorter duration that makes
it easier to visualize pacing in the Sequencer.
- Frame ranges are shortened compared to typical defaults (e.g., 250 frames) to make timeline
navigation more practical for storyboard editing.

## Usage

Section anchor. ^rst-7c4740bcbe5605d2

1. Open the *Storyboarding* template from the **File → New → Storyboarding** menu.
1. Use the **Edit** scene's Sequencer to organize shots.
1. Duplicate the **Shot.000** asset in the Sequencer to create new shots.
1. Draw storyboards in each shot's 2D workspace using *Grease Pencil*.
1. Adjust timing or order of scenes directly in the Sequencer to refine the flow.

This setup allows artists and directors to plan visual storytelling sequences efficiently,
with a clean link between individual drawings and the master storyboard timeline.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/storyboarding/app_template.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/storyboarding/app_template.html)
