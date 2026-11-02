> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animation Priority

> [!success] Checked 2026-10-22
> [AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority).

When one [[Animator and AnimationTrack|Animator]] plays several tracks on the same joint, it evaluates them from high priority to low. Evaluation for that joint stops once the weights add up to 1 or more. A lower priority is not evaluated after that. A higher priority overrides a lower one on that joint.

Same-priority tracks blend in proportion to their weights. If those weights add up to more than 1, they are normalized. The page does not say that one of them wins when the weights are equal.

High to low, the page's order is `Action4`, `Action3`, `Action2`, `Action`, `Movement`, `Idle`, then `Core`. `Action4` overrides every other priority. `Action3` overrides `Action2`. `Action2` overrides `Action`.

Roblox default character animations, including catalog bundles, play at `Core`. `Idle` through `Action4` are for developer use.

The enum `Value` is a different number from that order. `Idle` is 0, `Movement` is 1, `Action` is 2, `Action2` is 3, `Action3` is 4, `Action4` is 5, and `Core` is 1000. `Core` is the lowest priority even though its value is the largest. The parenthetical numbers in the item descriptions match the high-to-low order, not those values.

## Links
[[Animator and AnimationTrack]] · [[Animation Markers]] · [[AnimationController]] · [[AnimationConstraint]] · [[Motor6D Joints]] · [[Building and Physics]]
