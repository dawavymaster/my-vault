> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Root Priority

> [!warning] Checked 2026-10-22
> [BasePart.RootPriority](https://create.roblox.com/docs/reference/engine/classes/BasePart#RootPriority). The opening sentence says this integer takes precedence over all other root-part sort rules. The next sentence limits that comparison to parts that are not anchored and share the same `Massless` value.

`RootPriority` is an `int`. It is ReadWrite. Read and write security are both None. It loads and it saves. Thread safety is ReadSafe. The page does not publish a default.

The page says the value is an integer between `-127` and `127`. It does not say what a value outside that span does.

The first sentence says the property takes precedence over all other rules for root part sort. The next sentence says that, among parts that are not `Anchored` and share the same `Massless` value, a higher `RootPriority` takes priority over a lower one. Both stay.

The page says the property can choose which part of an assembly is the root part, and can keep that root stable if size changes.

An unset `PrimaryPart` stays on [[Primary Part]]. Assembly sorting stays on [[Physics Assemblies]].

## Links
[[Primary Part]] · [[Physics Assemblies]] · [[Anchored Property]] · [[Part Mass and AssemblyMass]] · [[Building and Physics]]
