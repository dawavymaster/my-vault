> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Step Animations

> [!success] Checked 2026-10-22
> [Animator:StepAnimations](https://create.roblox.com/docs/reference/engine/classes/Animator/StepAnimations).

`StepAnimations` takes one `deltaTime`. That argument is seconds. The parameter text says it is the amount of time, in seconds, that playback is incremented. The method increments `TimePosition` on every playing track loaded onto this `Animator`, then applies those offsets to the model.

The page does not say the call replaces the engine's normal animation step. It says the method is for the command bar or a plugin, and that it is typically called in a loop to preview an animation's length. The page does not publish a warning about calling it every frame, and it does not name a frame rate. The sample passes the number returned by `Heartbeat:wait()` and does not name a rate.

After the tracks stop, the page says the model's joints have to be reset by hand. The sample calls `StepAnimations(0)` after `Stop`, then sets each `Motor6D` `CurrentAngle` to `0` and `Transform` to a new `CFrame`.

The access section says the method needs plugin-level security. A `Script` or a `LocalScript` cannot call it. The command bar and a plugin can. The same method lists security `None`, thread safety Unsafe, and the capabilities `Animation` and `PluginOrOpenCloud`.

Loading a track is on [[Load Animation]]. `TimePosition` is on [[Animation Track]].

The security line says `None`. The access section says plugin-level security and that a regular script cannot call the method.

## Links
[[Load Animation]] · [[Animation Track]] · [[AnimationController]] · [[Animator and AnimationTrack]] · [[Building and Physics]]
