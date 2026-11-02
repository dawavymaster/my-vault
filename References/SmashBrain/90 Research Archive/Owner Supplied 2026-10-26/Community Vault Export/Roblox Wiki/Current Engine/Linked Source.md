> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Linked Source

> [!warning] BaseScript.LinkedSource
> Checked 2026-10-22. [BaseScript](https://create.roblox.com/docs/reference/engine/classes/BaseScript). Deprecated. The page says packages replace it. The [Script](https://create.roblox.com/docs/reference/engine/classes/Script) class page lists the property as inherited and does not repeat this body.

`LinkedSource` is a `ContentId` on `BaseScript`. A `Script` inherits it. It is the content ID of an uploaded script. Setting it binds that uploaded code to the script's `Source`. Who can read or write `Source` stays on [[Script Source]].

- The default is the string `[Embedded]`. That means the script is not linked to an uploaded script, and the code is written in the script.
- The property loads and saves. The dump says ReadWrite. Read security and write security are both `None`. Thread safety is `ReadSafe`. The capabilities list is `LoadUnownedAsset`.
- The page does not say a `Script` or a `LocalScript` write errors. The sample assigns an `http://www.roblox.com/asset/?id=` URL.
- The page says to remove a linked source through the Properties window, rather than setting the property to `[Embedded]`.
- The same page points at `ModuleScript.LinkedSource` for a module. It does not name an asset type beyond an uploaded script.

The deprecation line says this property is replaced by packages, which have greater functionality. That stays on [[Packages and PackageLink]].

## Links
[[Script Source]]
[[Packages and PackageLink]]
