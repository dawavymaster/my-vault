---
title: Grid and table layouts — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/grid-table-layouts.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/grid-table-layouts.md
license: CC-BY-4.0 prose; MIT code samples
---

# Grid and table layouts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/grid-table-layouts.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

In comparison to [UIListLayout](../reference/engine/classes/UIListLayout.md), [UIGridLayout](../reference/engine/classes/UIGridLayout.md) and [UITableLayout](../reference/engine/classes/UITableLayout.md) allow for more structured and organized layouts. These are most appropriate for interfaces like a shop inventory where each item can be presented in a grid of equally‑sized tiles, or items can be sorted into related rows/columns.

<GridContainer numColumns="2">
	

  	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGridLayout-Example.jpg)
		
[UIGridLayout](../reference/engine/classes/UIGridLayout.md)

	

	

  	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UITableLayout-Example.jpg)
		
[UITableLayout](../reference/engine/classes/UITableLayout.md)

	

</GridContainer>

## Grid layout

[UIGridLayout](../reference/engine/classes/UIGridLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) in a grid of uniform cells of the same size within their parent container. Cells are added by row or column based on the layout's [FillDirection](../reference/engine/classes/UIGridLayout.md) until the next cell doesn't fit, then a new row or column begins. For further control, you can use the [FillDirectionMaxCells](../reference/engine/classes/UIGridLayout.md) property to set the maximum number of cells per row or column.



  

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGridLayout-Example.jpg)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/UIGridLayout.png)
	




By default, [UIGridLayout](../reference/engine/classes/UIGridLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) in order of their [LayoutOrder](../reference/engine/classes/GuiObject.md) where lower values go before higher values, and equal values sort depending on the order in which you added them. If you change the layout's [SortOrder](../reference/engine/classes/UIGridStyleLayout.md) to [SortOrder.Name](../reference/engine/enums/SortOrder.md), siblings sort in alphabetical order.



Once you insert a [UIGridLayout](../reference/engine/classes/UIGridLayout.md), it either overrides or influences the [Position](../reference/engine/classes/GuiObject.md) and/or [Size](../reference/engine/classes/GuiObject.md) of all sibling UI objects, so changes to those properties within the [Properties](../studio/properties.md) window or within a script will not have the normal effect.





[UIGridLayout](../reference/engine/classes/UIGridLayout.md) respects any [constraints](size-modifiers.md) you place on objects within the grid. For example, if an object has a [UISizeConstraint](../reference/engine/classes/UISizeConstraint.md) with a [MinSize](../reference/engine/classes/UISizeConstraint.md) property that is higher than the grid's [CellSize](../reference/engine/classes/UIGridLayout.md) property, the object will span multiple cells.



## Table layout

[UITableLayout](../reference/engine/classes/UITableLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) and their children into table format. The default [FillDirection](../reference/engine/classes/UITableLayout.md) of [Vertical](../reference/engine/enums/FillDirection.md) means that siblings are first positioned into rows, and children of those siblings are positioned horizontally to form columns, such that each cell within a row has the same height and each cell within a column has the same width.



  

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UITableLayout-Example.jpg)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/UITableLayout.png)
	




This pattern mimics the standard HTML row/column structure:

```html
<table>
	<tbody>
		<tr> <!-- Row1 -->
			<td>Label 1</td> <!-- TextLabel1 -->
			<td>Label 2</td> <!-- TextLabel2 -->
			<td>Label 3</td> <!-- TextLabel3 -->
		</tr>
		<tr> <!-- Row2 -->
			<td>Label 4</td> <!-- TextLabel4 -->
			<td>Label 5</td> <!-- TextLabel5 -->
			<td>Label 6</td> <!-- TextLabel6 -->
		</tr>
		<tr> <!-- Row3 -->
			<td>Label 7</td> <!-- TextLabel7 -->
			<td>Label 8</td> <!-- TextLabel8 -->
			<td>Label 9</td> <!-- TextLabel9 -->
		</tr>
	</tbody>
</table>
```

Unless you enable the layout's [FillEmptySpaceColumns](../reference/engine/classes/UITableLayout.md) or [FillEmptySpaceRows](../reference/engine/classes/UITableLayout.md) properties, the size of the sibling [GuiObjects](../reference/engine/classes/GuiObject.md) determines the dimensions of the cells. For example, a [TextLabel](../reference/engine/classes/TextLabel.md) of size [UDim2.new(0.25, 0, 0.1, 0)](../reference/engine/datatypes/UDim2.md) will create a table cell of 25% width and 10% height inside the parent container.



Once you insert a [UITableLayout](../reference/engine/classes/UITableLayout.md), it either overrides or influences the [Position](../reference/engine/classes/GuiObject.md) and/or [Size](../reference/engine/classes/GuiObject.md) of all sibling UI objects, so changes to those properties within the [Properties](../studio/properties.md) window or within a script will not have the normal effect.





[UITableLayout](../reference/engine/classes/UITableLayout.md) respects and is responsive to any [UISizeConstraint](../reference/engine/classes/UISizeConstraint.md) you place on objects within the table. For example, if an object has a [UISizeConstraint](../reference/engine/classes/UISizeConstraint.md) with a [MinSize](../reference/engine/classes/UISizeConstraint.md) property within a header cell, the rest of the cells within the column will be the same size as the header cell.
  
Note that if the [MaxSize](../reference/engine/classes/UISizeConstraint.md) property restricts a cell's size from filling the allotted space of a row or column that is wider than the cell, the object aligns to the top‑left of the cell.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
