---
title: "Animation markers as semantic production cues"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Animation markers as semantic production cues

Roblox animation markers can carry names and parameter strings and be detected during playback. [Official event guide](https://create.roblox.com/docs/animation/events).

For SMASH production, name a cue after the event the artist intends, such as palm contact or energy release, rather than after an arbitrary frame number. The marker is a bridge between authored timing and presentation. It does not prove that a server-approved hit occurred. Keep an effect cue, a sound cue and confirmed combat feedback conceptually separate even when they often happen together.

A practical cue sheet records the action version, cue name, visible pose, expected presentation role and whether cancellation can prevent the cue. This protects a later timing edit: the artist can move a contact cue with the contact pose instead of hunting through unrelated delays. Parameters should describe a small known variation, not become an undocumented command language embedded in animation assets.

The failure case is an impact burst that fires after the action was interrupted, or twice because a repeated marker and a delayed callback both trigger it. For future validation, play the clip normally, alter its speed, cancel just before the cue and cancel just after it. Compare visible pose time against a timestamped event log. Verify that late asset loading and replay do not produce an old cue in a new action. The resulting evidence should say which presentation timings were checked; it cannot certify damage authority or the G-only stun rule by itself.

Related: [Discipline index](INDEX.md) · [Secondary motion with an explicit settling deadline](Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md) · [Loop boundaries beyond matching the first pose](Loop%20boundaries%20beyond%20matching%20the%20first%20pose.md) · [Retiming an action without moving its meaning](Retiming%20an%20action%20without%20moving%20its%20meaning.md)

## Sources and evidence scope

- [Roblox - Animation events](https://create.roblox.com/docs/animation/events)
