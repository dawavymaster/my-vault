---
title: "Track"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/nla/editing/track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/editing/track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/editing/track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Track

Section anchor. ^rst-effd5282b9760ba7

Reference anchor: `bpy.ops.nla.tracks_add`. ^rst-63b23acb2d3ade25

## Add

Section anchor. ^rst-1acae894b31655c1

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Track → Add**
Adds a new track below the Action Track.

## Add Above Selected

Section anchor. ^rst-e2e072b83a9081fd

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Track → Add Above Selected**
Adds a new track above each selected one.

Reference anchor: `bpy.ops.nla.tracks_delete`. ^rst-7ae0e899eb52e7e4

## Delete Tracks

Section anchor. ^rst-3939a251e4a9afff

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Track → Delete**
:Shortcut:  **Delete**, **X**
Deletes the selected tracks and the strips they contain.

When using the keyboard shortcuts, make sure the mouse cursor is hovering over the track region,
as otherwise, Blender will only delete the selected strips.

## Move

Section anchor. ^rst-67c371166ab430df

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Track → Move**
**To Top **Shift-PageUp****
Moves the selected tracks to the top.
**Up **PageUp****
Moves the selected tracks up by one.
**Down **PageDown****
Moves the selected tracks down by one.
**To Bottom **Shift-PageDown****
Moves the selected tracks to the bottom.

When using the keyboard shortcuts, make sure the mouse cursor is hovering over the track region,
as otherwise, Blender will move the selected strips to different tracks (rather than moving the tracks).

Reference anchor: `bpy.ops.anim.channels_clean_empty`. ^rst-05098d63b49bc962

## Remove Empty Animation Data

Section anchor. ^rst-536bcd9bdd80e341

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Track → Remove Empty Animation Data**
Removes objects that don't have drivers, NLA tracks, or an active action
from the NLA editor to reduce clutter.
This essentially does the opposite of **Add → Selected Objects**.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/editing/track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/nla/editing/track.html)
