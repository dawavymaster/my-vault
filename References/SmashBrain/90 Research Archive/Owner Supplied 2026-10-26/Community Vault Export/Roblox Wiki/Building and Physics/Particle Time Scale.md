> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Time Scale

> [!warning] Checked 2026-10-22
> [ParticleEmitter.TimeScale](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#TimeScale). The opening says a value between 0 and 1. The next sentence uses 0 and 1.

`TimeScale` is a float. A script can read and write it, and it saves. Read and write security are both `None`. Thread safety is `ReadSafe`. The page does not publish a default.

It controls the speed of the particle effect. The page says the value is between 0 and 1. At 1 the effect runs at normal speed. At 0.5 it runs at half speed. At 0 it freezes in time. The page does not say a value outside that span is clamped.

The page does not say whether a change leaves particles that are already alive on their previous speed. It also does not say the new speed applies only to particles emitted after the write. `Emit` stays on [[Particle Emit]].

## Links

[[Particle Emit]] · [[Building and Physics]]
