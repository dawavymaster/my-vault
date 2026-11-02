> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame Space

> [!success] Checked 2026-10-22
> [CFrame:ToWorldSpace](https://create.roblox.com/docs/reference/engine/datatypes/CFrame#ToWorldSpace) and [CFrame:ToObjectSpace](https://create.roblox.com/docs/reference/engine/datatypes/CFrame#ToObjectSpace). Each method takes one or more `CFrame` values and returns them transformed. The page does not say the two methods are inverses. Orientation order stays on [[CFrame Orientation]].

`ToWorldSpace` transforms those `CFrame` values from object space into world space. The page says that is equivalent to multiplying the calling `CFrame` by the argument: `CFrame * cf`. The parameter table calls the arguments object space, and also local space. The sample starts at `CFrame.new(5, 10, 0)`, passes `CFrame.new(0, 2, 0)`, and prints `5, 12, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1`. That sample is one call, not a limit. The page does not say what a call with no arguments returns.

`ToObjectSpace` transforms those `CFrame` values from world space into object space. The page says that is equivalent to `CFrame:Inverse() * cf`. The parameter table calls the arguments world space. The return line calls the result object space, and also local space. This section has no sample. The page does not say what a call with no arguments returns.

The page does not say that applying one method and then the other returns the original `CFrame`. `Inverse()` appears only inside the `ToObjectSpace` formula.

## Links
[[CFrame Orientation]] · [[CFrame Basics]] · [[Building and Physics]] · [[Roblox Wiki]]
