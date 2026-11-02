> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UITableLayout

UITableLayout lays out a table: each direct child frame is a row (or column), and that row's children become cells aligned into columns.

- **Key properties:** `MajorAxis` (RowMajor or ColumnMajor), `FillEmptySpaceColumns`, `FillEmptySpaceRows`, `Padding` (Vector2-style UDim2), `HorizontalAlignment`, `VerticalAlignment`, `SortOrder`.
- **Typical uses:** stat sheets (name | value), leaderboards with rank, name and score columns, settings rows.
- **How to use:** container -> UITableLayout + several row Frames; each row Frame holds the same number of TextLabels in order.
- **Gotchas:**
  - It is the least used layout and can be fiddly; many devs instead use a vertical UIListLayout of rows, each with a horizontal UIListLayout and fixed-width cells.
  - Column widths come from the widest cell unless you set FillEmptySpaceColumns.
  - Rows still respect `LayoutOrder`, so set it when sorting a leaderboard.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[UI Layouts]] · UIListLayout · UIGridLayout · [[TextLabel and TextButton]]
