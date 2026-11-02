> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance Name Rules

> [!success] Checked 2026-10-22
> [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).

`Instance.Name` is at most **100 characters**. It does not have to be unique.

Dot access (`workspace.Baseplate`) only works when the name starts with a letter or `_`, and the rest is letters, digits, or `_`. A name with a space, a hyphen, or a leading digit still exists. You reach it with `FindFirstChild` or `parent["name"]`.

Attribute names are a different rule. They allow `.`, `-`, and `/`, and they also stop at 100 characters. See [[Instance Attributes]].

## Links
[[Instance Attributes]] · [[FindFirstChild and WaitForChild]] · [[Luau Language]]
