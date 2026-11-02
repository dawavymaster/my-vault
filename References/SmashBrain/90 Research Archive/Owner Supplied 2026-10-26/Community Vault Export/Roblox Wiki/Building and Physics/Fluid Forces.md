> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Fluid Forces

> [!warning] Experimental
> Checked 2026-10-22. [FluidForces](https://create.roblox.com/docs/reference/engine/enums/FluidForces) and [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace). The Experimental item says the force model may change during the beta.

These are aerodynamic forces, not water buoyancy. See [[Buoyancy Sensor]] for terrain water.

`Workspace.FluidForces` defaults to `Default`, which calculates nothing. `Experimental` calculates forces only on parts whose `EnableFluidForces` is true. A script cannot set `Workspace.FluidForces`. Turn it on in Studio.

`Workspace.AirDensity` is the ground-level density in RMU per stud cubed, used while fluid forces are Experimental. The default is sea-level air, 0.00129. Density falls with height and is 5 percent of the ground value at 100,000 studs. Below Y of 0 it stays at the value you set.

A `FluidForceSensor` on a part reports the last physics frame as `Force`, `Torque`, and `CenterOfPressure` in world coordinates. `EvaluateAsync` yields and computes those three from a linear velocity, an angular velocity, and a CFrame you pass in.

## Links
[[Buoyancy Sensor]] · [[Terrain Water]] · [[CustomPhysicalProperties and Friction]] · [[Roblox Physics]] · [[Building and Physics]]
