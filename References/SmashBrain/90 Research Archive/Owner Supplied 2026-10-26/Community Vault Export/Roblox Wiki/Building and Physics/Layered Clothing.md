> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Layered Clothing

> [!success] Released
> Checked 2026-10-22. [WrapTarget](https://create.roblox.com/docs/reference/engine/classes/WrapTarget). [WrapLayer](https://create.roblox.com/docs/reference/engine/classes/WrapLayer).

`WrapTarget` is the cage on the body. The page calls that body a target, and a target has only an outer surface, the Outer Cage. Layered accessories are applied onto that target.

`WrapLayer` is not the body cage. It belongs to one 3D accessory and stores that accessory's Inner Cage and Outer Cage. The page compares those surfaces to collision boxes: they are where other accessories can sit without clipping. The inner cage is `ReferenceMeshContent`. The outer cage is `CageMeshContent`. A `WrapLayer` is valid only after both are set. The cages' UV layout is what deforms the accessory onto a different body and onto the accessories underneath.

Neither class page calls either object a clothing shell. `ShrinkFactor` talks about the resulting render mesh as something separate from the cages.

`Order` controls which garment is on top. A higher value appears above a lower value. The default is 1. Two items with the same order have no defined composition order. It follows serialization order.

`ShrinkFactor` is marked deprecated, and the page still states its range. Valid values are -1 to 1. -1 expands the render mesh as far as the property allows. 1 shrinks it as far as the property allows. 0, the default, does nothing. The change affects that item's render mesh only, not the other layers. The page does not publish a vertex cap.

`Puffiness` is a different deprecated control, also -1 to 1. -1 compresses this clothing, the body, and every underlying layer so the clothing takes the body's shape. 0 fits this item as if it were worn alone and compresses what is underneath. 1, the default, does not compress, and the page says it inflates without a limit over the clothing underneath.

## Links
[[WrapLayer]] · [[MeshParts]]
