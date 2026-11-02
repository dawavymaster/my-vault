> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Emit

> [!warning] Checked 2026-10-22
> [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) for `Emit` and `Enabled`. `Enabled` false is said to stop further particles from spawning, and the same section says to call `Emit` on that disabled emitter. The burst sample waits 2 seconds, and its expected output says every 10 seconds.

`Emit(particleCount)` instantly emits that many particles. `particleCount` is an optional integer. The parameter table defaults it to `16`. The method returns nothing. Security is `None`. Thread safety is `Unsafe`. The page publishes no count cap. The samples that pass `10`, or a count computed from distance, are examples.

Automatic emission is the `Enabled` path. `Rate`, `Lifetime`, and `Speed` stay on [[Particle Lifetime]].

`Enabled` is a boolean. A script can read and write it, and it saves. Thread safety is `ReadSafe`. The page does not publish a default. The scratch sample sets it to `true`, and that sample is not a stated default. Setting it to `false` stops further particles from spawning. Particles that are already alive stay until they expire. The same section then says to call `Clear`, and if desired `Emit`, on that disabled emitter so it emits and renders particles. The distance sample sets `Enabled` to `false` and still calls `Emit`.

The burst sample under `Emit` uses `task.wait(2)`. Its expected output says a burst of 10 particles every 10 seconds. Both stay.

## Links

[[Particle Lifetime]]
