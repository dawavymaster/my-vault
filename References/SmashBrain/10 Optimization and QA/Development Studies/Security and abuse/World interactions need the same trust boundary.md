---
title: "World interactions need the same trust boundary"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# World interactions need the same trust boundary

## SMASH production guidance

A shop prompt or clickable world object can feel more trustworthy than a remote because the engine presents the interaction. The consequence still needs server validation. Check the player's current actor, distance or interaction context, required entitlement and the object's membership in the active world before awarding anything or changing shared state.

Use a common service operation behind both UI and world interactions so one path cannot bypass the other's rules. A prompt should request purchase or entry; it should not directly mutate Credits, queue state or inventory in its event handler. Keep the approved automatic match flow intact: a new prompt design must not reintroduce the removed testing spawn option.

A failure occurs when an interaction references an object from an inactive pre-placed arena, allowing a player in the lobby to activate it remotely. Another is a destroyed or retagged object retaining a callback that still grants its old reward. Validate current membership and generation at the time of consequence, not only when the listener was attached.

Proposed tests should invoke the handler with an out-of-range actor, dead actor, wrong map, missing entitlement and retired object. Also test legitimate rapid interactions during a map transition. The expected result is a bounded rejection with no partial state change. This is an audit method; no current prompt was inspected or changed.

Basis: Client-triggered world interactions also need server validation. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [A trust map for every consequential action](A%20trust%20map%20for%20every%20consequential%20action.md), [Tag-driven components with validated contracts](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Tag-driven%20components%20with%20validated%20contracts.md), [Release and entitlement gates on the server](Release%20and%20entitlement%20gates%20on%20the%20server.md), [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)
