> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Fire Smoke and Sparkles

> [!success] Checked 2026-10-22
> [Fire](https://create.roblox.com/docs/reference/engine/classes/Fire), [Smoke](https://create.roblox.com/docs/reference/engine/classes/Smoke), and [Sparkles](https://create.roblox.com/docs/reference/engine/classes/Sparkles).

These three classes are still documented. None of the class pages marks them deprecated. Each page says a [[ParticleEmitters|ParticleEmitter]] is the better tool for a detailed effect.

They emit from the center of a part, or from an attachment if you need to move the origin. `Enabled` false leaves particles that are already alive. Setting `Parent` to nil removes those particles immediately. Smoke and Sparkles have no `Clear` method. Parenting them to nil and back does the same thing.

Fire emits no light. Add a [[Light Objects PointLight SpotLight SurfaceLight|PointLight]] if the flame should glow. `Heat` is -25 to 25 and does not save. `Size` is 2 to 30, is smaller than the same number of studs, and does not save. Inner particles use full light emission, so a black `SecondaryColor` stops them rendering. `TimeScale` is 0 to 1.

Smoke `Opacity` is 0 to 1, and 0 is invisible. That is the opposite of part transparency. `RiseVelocity` is -25 to 25. `Size` is 0.1 to 100, does not change particles already alive, and is not one stud per unit. Those three smoke properties do not save.

`SparkleColor` is the color to set. Dark colors render more transparent. `TimeScale` is 0 to 1.

## Links
[[ParticleEmitters]] · [[Light Objects PointLight SpotLight SurfaceLight]] · [[Debris Service]] · [[Building and Physics]]
