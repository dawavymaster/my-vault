> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Remote Events: Delivery, Order and Argument Rules
Skills: [[skill_scripting_luau]] (+ [[skill_roblox_api]] [[skill_bug_fixing]])
Source: `creator-docs/content/en-us/scripting/events/{remote,deferred}.md, scripting/attributes.md`
- RemoteEvent: reliable + ordered per connection direction, even across different RemoteEvent instances (A,B,A arrives A,B,A).
- Order is when handlers START; a yielding handler lets the next message run first.
- No handler connected yet: messages queue (count + memory limited) then drop with "Remote event invocation" error. Connect early.
- UnreliableRemoteEvent: may drop or reorder, drops if no handler; add a sequence number/timestamp and ignore stale. Use for cursor/aim/positions.
- RemoteFunction: InvokeClient yields forever if client never returns -> avoid server->client invoke; no order guarantee vs RemoteEvents.
- Client rate limit is shared by all instances of a remote type; reliable excess is delayed, unreliable excess dropped.
- Args: functions become nil; metatables stripped; no mixed numeric/string keys; no nil holes; instances only visible to sender (ServerStorage, client-made parts) arrive as nil.
- Replication order is not guaranteed: a property change may land before or after a FireAllClients; use WaitForChild on client.
- Deferred signals (Workspace.SignalBehavior = Deferred, will become default): handlers run at next resumption point; re-entrancy depth limit 10; Destroy still runs pending handlers. Use :Once() for one-shot.
- Client startup order: ReplicatedFirst scripts -> PlayerScripts + client scripts in ReplicatedStorage -> StarterCharacterScripts.
Related: [[j_server_security_validation]] · [[j_task_scheduler_parallel_actors]] · [[f_core_scripting_patterns]]
