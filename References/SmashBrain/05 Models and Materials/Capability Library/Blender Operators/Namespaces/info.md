---
title: "Blender operators — info"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# info operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.info.report_copy](../Operators/info/report_copy.md) | Copy selected reports to clipboard |
| [bpy.ops.info.reports_display_update](../Operators/info/reports_display_update.md) | Update the display of reports in Blender UI (internal use) |
| [bpy.ops.info.select_all](../Operators/info/select_all.md) | Change selection of all visible reports |
| [bpy.ops.info.select_pick](../Operators/info/select_pick.md) | Select reports by index |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.info.report_delete` | Delete selected reports | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.info.report_replay` | Replay selected reports | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.info.select_box` | Toggle box selection | Sparse description below four words and no parameter description at least four words; namespace row only. |
