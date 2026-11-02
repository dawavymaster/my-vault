> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BindToSimulation

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

`RunService:BindToSimulation(function(deltaTime) end)` is where server-authoritative gameplay logic goes. Roblox re-runs those functions during rollback, so the client and server stay on the same rules.

- Put the module in ReplicatedStorage and `Initialize` it on both client and server.
- Inside the bound function: read inputs, step physics you own, write [[Simulation Attributes]].
- Only properties and methods tagged with simulation access may be used in that function. `BasePart.CFrame` is one of them.
- `task.spawn` from inside the bind still counts as simulation, because it resumes immediately. `task.defer` leaves the simulation and its restrictions.
- Do not play sounds, particles, or animation from the bind. Read the simulated result from `RenderStepped` and play effects there. See [[Server Authority Effects]].
- Use [[Simulation Time]] (`time()`) for anything time-based inside the bind. `tick`, `os.clock`, and `os.time` do not rewind.

## Links
[[Server Authority Model]] · [[Simulation Attributes]] · [[Simulation Time]] · [[Server Authority Inputs]] · RunService · [[Current Engine]]
