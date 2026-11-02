> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Model Scale

> [!warning] Checked 2026-10-22
> [Model](https://create.roblox.com/docs/reference/engine/classes/Model). `Scale` is a property. The dump says a script can write it. The description says a `Script` or `LocalScript` that uses it throws.

`Scale` is a float. A new model starts at a canonical scale of `1`. Setting `Scale` in the Properties window scales the model as though `ScaleTo` was called, so the model ends at that factor relative to its original size. The property does not load and does not save. The description says it is only available in Studio and throws if a `Script` or a `LocalScript` uses it. Use `ScaleTo` and `GetScale` from a script.

`ScaleTo` scales around the pivot, relative to how the model looks at a factor of `1`. It does two things: it stores that factor, and it resizes and repositions every descendant. The argument must be a positive non-zero number. `1` is the original size. The page publishes no other minimum and no maximum.

The first `ScaleTo` in a session caches the precise original sizes of the descendants. `ScaleTo` with some factor, then `ScaleTo(1)`, returns that original with no floating-point drift. `GetScale` returns the stored factor. That stored number does not by itself resize the descendants. It is applied to the joint offsets of animations played on an [[AnimationController]] under the model.

Geometric properties that `ScaleTo` changes include part sizes, the length of a [[Weld and WeldConstraint]] or a [[RopeConstraint and SpringConstraint]], velocities and forces such as those on a [[HingeConstraint and PrismaticConstraint]], sizes of [[ParticleEmitters]], and other lengths such as `Sound.RollOffMinDistance` on [[Sound RollOff]].

## Links
[[PivotTo and Model Pivots]] · [[Models and PrimaryPart]] · [[AnimationController]] · [[Weld and WeldConstraint]] · [[RopeConstraint and SpringConstraint]] · [[HingeConstraint and PrismaticConstraint]] · [[ParticleEmitters]] · [[Sound RollOff]] · [[Building and Physics]]
