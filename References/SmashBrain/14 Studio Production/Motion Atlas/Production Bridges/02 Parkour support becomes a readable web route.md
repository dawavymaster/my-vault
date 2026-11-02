---
title: "Parkour support becomes a readable web route"
date: 2026-10-17
tags: [research, r6, production-bridge, evidence]
status: original-synthesis-and-proposed-exercise
implementation: false
---

# Parkour support becomes a readable web route

[Parkour](../../../02%20R6%20Animation/Motion%20Atlas/Real%20Motion/05%20Parkour%20trajectories%20and%20changing%20support%20for%20rigid%20avatars.md) · [Spider](../../../04%20Characters%20and%20Pop%20Culture/Motion%20Atlas/Character%20Combat%20Profiles/Spider-Man%20-%20elastic%20routes%20and%20readable%20acrobatics.md) · [Landing](../../../02%20R6%20Animation/Motion%20Atlas/Real%20Motion/04%20Landing%20and%20deceleration%20as%20contact%20then%20settling.md) · [Beams](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/effects/beams.md) · [Owner R6 Standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

## Two references with different jobs

The Torhall parkour samples show transitions between visible supports; the Spider-Man gameplay samples show an airborne route framed against a bridge and water. The parent reviewer inspected the Torhall 27–29-second sheet and the Spider-Man 430–442/558–572 sheet. Their purpose here is not to reconstruct either route in world coordinates. The cameras, obstacles and performers differ, and sparse images cannot establish continuous travel.

Use the competition footage to ask where support changes. Use the game footage to ask what environmental anchor makes a fantastic route intelligible. Do not import Miles's electricity into Peter's ordinary moveset, or treat symbiote Peter's attack vocabulary as universal Peter behavior. The profile identifies those adaptation boundaries. A proposed SMASH route must select its own identity explicitly.

## Build a route card before a flashy animation

The original exercise is a single offline route: leave a platform, present a web anchor, change travel direction, release and arrive on a clearly introduced surface. Draw a top view and side view with labeled surfaces. A route card should state the initial support, takeoff region, anchor, intended line direction, release region and landing region. These are design choices in a known scene, not measurements extracted from the source camera.

Give the route a readable cause. If the line is supposed to motivate travel, the body must respond consistently to the visible anchor. A line extending backward while the actor changes course toward an unrelated destination reads as a decorative stroke. This is a visual causality test, not a demand that the final game simulate a physically accurate pendulum. The authored path can exaggerate flight as long as the chosen explanation remains coherent.

Separate root position, body orientation and limb presentation. A body can rotate around its overall route without sending the route into a zigzag. A clear travel path can also coexist with poor limb clearance, so test both. Record where a rigid arm presents the line and whether its end stays plausibly associated with the strand as the torso rotates. R6 cannot add a wrist or finger pose to rescue an unclear silhouette.

## Contact windows and intentional overlap

For a hand-supported variant inspired by the parkour study, specify contact entry, support, and release. The arm block end is a visual proxy for the hand. Check whether the chosen ledge point is reachable from the shoulder through the planned torso motion. If two arms cannot maintain their proposed contacts, alter the staging or use one clear support. Stretching an arm or creating an invisible elbow changes the rig contract and is not an acceptable silent workaround.

The owner's tucked crouch allows upper-leg overlap into the torso. Use that intentional overlap to produce compact preparation and landing shapes, with the root lowered and the legs pitched. It does not license feet passing through a platform or the opposite leg. A good silhouette from one promotional angle may still fail in an arena view. Inspect clearance in fixed diagnostic views and then judge appeal from the actual gameplay camera.

Mark the exact transition from contact to flight in the authored ledger. A foot cannot remain logically planted after takeoff. Conversely, a landing needs more than the root reaching an endpoint; the feet must arrive in an organized relationship to the support, followed by a controlled settle. A camera cut can cover a spatial discontinuity, so perform an uncut diagnostic version before selecting cinematic cuts.

## A non-mesh strand is still a production decision

Roblox's Beam guide describes a connection between attachments, while Trail records movement behind moving attachments. For a currently taut web-like connection, a Beam is a candidate representation; a residual motion accent has a different job. This is an original carrier choice, not a claim that the sampled Spider-Man game uses Roblox objects. Follow the linked engine reference for actual properties and runtime limitations.

Start with one thin visible connection. Add strand texture or secondary particles only after the anchor-to-actor relationship reads. A dense fan can make the route look stronger while hiding which endpoint owns it. Keep visual line attachment separate from damage and control authority. The normal actor route must not become a device for dragging an opponent outside G.

## Review a route as a sequence of explanations

Ask reviewers to pause at preparation, departure, the most open airborne pose, release and landing. At each pause, they should be able to point to the next relevant surface or anchor. If the intended surprise hides that destination, the preceding shot should at least establish a coherent direction and the next shot should resolve the space. Surprise is a staging choice; arbitrary teleportation is a continuity failure.

Compare a plain route and a stylized route with identical camera settings. Increase one exaggeration at a time: body extension, an airborne hold, or a sharper direction change. State which property was altered and how it affects readability. Do not claim a longer freeze was observed in the source, and do not silently translate a visual hold into multiplayer input lock.

Claude task: use both linked references, make an explicit route card, name every support transition, and create one feasible R6 interpretation with a clear exit. Show the plain diagnostic first. Report clearance failures, uncertain observations, and untested controller integration. No complete source playback, native collision test or shipped movement change is established by this note.

[Production bridge index](INDEX.md)
