> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Stats Service

> [!warning] Checked 2026-10-22
> [Stats](https://create.roblox.com/docs/reference/engine/classes/Stats). The class page does not mark the service deprecated. Two memory sentences disagree, and one method's security line disagrees with its description.

Stats reads performance for the current running instance. It also stores a tree of StatsItem values that plugins can read. The page does not say the service replicates.

- `FrameTime` is only available in client scripts. It is seconds for the most recent frame. Divide 1 by it for that frame's rate.
- `DataReceiveKbps`, `DataSendKbps`, `PhysicsReceiveKbps`, and `PhysicsSendKbps` are the current instance's rate. On the server, each total covers every connected client. On the client, each total is traffic with the server.
- `HeartbeatTime` is seconds for the server task-scheduler update. `HeartbeatTimeMs` is deprecated. Use `HeartbeatTime`. `PhysicsStepTimeMs` is deprecated. Use `PhysicsStepTime`.
- `InstanceCount` counts instances still in memory, including ones created with `Instance.new` that have not been removed. The description calls it read-only. The property dump says ReadWrite. These properties do not save.
- `GetTotalMemoryUsageMb` is the operating system's figure for this session, in megabytes. Paged-out memory can be missing, so it can differ from the sum of the developer memory tags. The page says it should be close to Task Manager or Activity Monitor.
- `MemoryTrackingEnabled` does not change from one experience to another. It can change only after the Roblox client application restarts. While it is false, category memory calls warn.
- `GetHarmonyQualityLevel`, `GetMemoryCategoryNames`, `SetHarmonyMemoryTarget`, and `ResetHarmonyMemoryTarget` require InternalTest and are not callable from ordinary scripts. The quality score runs from 0 to 100.

The `MemoryTrackingEnabled` description says `GetMemoryUsageMbForTag` and `GetMemoryUsageMbAllCategories` both return 0 while tracking is off. The `GetMemoryUsageMbForTag` method agrees and returns 0. The `GetMemoryUsageMbAllCategories` method says it returns an empty array. That method's security line also lists InternalTest. Its description does not say an ordinary script cannot call it.

## Links
[[Engine Services]] · [[LogService]] · [[Roblox Wiki]]
