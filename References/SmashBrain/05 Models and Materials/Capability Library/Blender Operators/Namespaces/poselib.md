---
title: "Blender operators — poselib"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# poselib operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.poselib.apply_pose_asset](../Operators/poselib/apply_pose_asset.md) | Apply the given Pose Action to the rig |
| [bpy.ops.poselib.asset_delete](../Operators/poselib/asset_delete.md) | Delete the selected Pose Asset |
| [bpy.ops.poselib.asset_modify](../Operators/poselib/asset_modify.md) | Update the selected pose asset in the asset library from the currently selected bones. The mode defines how the asset is updated |
| [bpy.ops.poselib.blend_pose_asset](../Operators/poselib/blend_pose_asset.md) | Blend the given Pose Action to the rig |
| [bpy.ops.poselib.convert_old_object_poselib](../Operators/poselib/convert_old_object_poselib.md) | Create a pose asset for each pose marker in this legacy pose library data-block |
| [bpy.ops.poselib.convert_old_poselib](../Operators/poselib/convert_old_poselib.md) | Create a pose asset for each pose marker in the current action |
| [bpy.ops.poselib.copy_as_asset](../Operators/poselib/copy_as_asset.md) | Create a new pose asset on the clipboard, to be pasted into an Asset Browser |
| [bpy.ops.poselib.create_pose_asset](../Operators/poselib/create_pose_asset.md) | Create a new asset from the selected bones in the scene |
| [bpy.ops.poselib.paste_asset](../Operators/poselib/paste_asset.md) | Paste the Asset that was previously copied using Copy As Asset |
| [bpy.ops.poselib.pose_asset_select_bones](../Operators/poselib/pose_asset_select_bones.md) | Select those bones that are used in this pose |
| [bpy.ops.poselib.restore_previous_action](../Operators/poselib/restore_previous_action.md) | Switch back to the previous Action, after creating a pose asset |
