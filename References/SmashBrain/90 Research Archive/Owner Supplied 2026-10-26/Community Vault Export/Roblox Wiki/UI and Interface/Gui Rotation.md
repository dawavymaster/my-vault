> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gui Rotation

> [!warning] Checked 2026-10-22
> [GuiObject.Rotation](https://create.roblox.com/docs/reference/engine/classes/GuiObject#Rotation). The same class page's [ClipsDescendants](https://create.roblox.com/docs/reference/engine/classes/GuiObject#ClipsDescendants) section does not repeat that sentence.

`Rotation` is a float: the number of degrees a `GuiObject` is rotated. It is ReadWrite, read and write security are both None, and it loads and saves. The page does not publish a default, and it does not publish a degree clamp.

The rotation is around the center of the object, not `AnchorPoint`. The page says that point cannot be changed. Anchor rules stay on [[Anchor Point]].

The `Rotation` description says the property is not compatible with `ClipsDescendants`. The `ClipsDescendants` section says that when `StarterGui.ClipsDescendantsSupportsRotation` is enabled, clipping works for rotated shapes. Clipping by a rotated parent, or by a `UICorner`, is still not supported. When that `StarterGui` property is off and this object or any ancestor has a non-zero `Rotation`, `ClipsDescendants` is ignored.

## Links

[[Anchor Point]] · [[UI and Interface]]
