from author import add

add(31,'Protect combat space while replacing blockout with finished art',['S31'],r'''
## Primary anchor

Riot environment artist Lydia Zanotti describes building art over an established greybox, checking collision and character visibility during production, and controlling detail around important combat views. The article was read in full as text. Its Unreal-specific optimization explanation is not adopted as a Roblox implementation recipe. [Primary production account](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/).

## Original production problem

A blockout can pass its encounter test and then quietly become a different map during art production. A doorway acquires a projecting frame, a balcony gains plants, and a decorative beam divides an already narrow view. Each change looks small in isolation. Together they can remove the approach, target visibility or camera clearance that justified the layout.

Create a combat-space preservation sheet before the art replacement. It should name the relevant passage, surface, silhouette backdrop and camera sweep, along with the behavior that depends on them. Record the current asset revision and approved movement assumptions. The sheet is not a universal clearance standard: dimensions must come from the actual game and intended action, not a number copied from a different shooter.

Separate three envelopes. The **movement envelope** describes where the avatar and permitted action travel. The **visibility envelope** describes which opponent and environmental cues must remain visible from a selected viewpoint. The **camera envelope** describes the positions the actual camera may occupy or sweep through. An object can respect one while breaking another. A thin non-colliding plant may leave movement intact yet conceal a contact pose.

## A replacement experiment

Choose one hypothetical courtyard passage rather than an entire city. Capture the accepted blockout from entry, middle and exit views, and record the intended approach and retreat. Add the planned facade, trim and foreground dressing in a separate candidate. Compare both at the same view and lighting conditions first; later review the intended dramatic lighting. A beauty camera that never passes the corner cannot validate this replacement.

Use a change ledger with four columns: new visible mass, collision implication, visibility implication and camera implication. Mark each as unchanged, deliberately changed or unresolved. “Decorative” is not an exemption. If a column is unresolved, choose the smallest check that can settle it. A static image may show an occluded silhouette but cannot establish collision behavior or continuous camera recovery.

For SMASH, include approved ground locomotion, existing fliers and a representative rigid R6 attack pose. Do not make the camera or movement more forgiving merely to preserve a troublesome prop. That would turn an art revision into a gameplay change. If the owner genuinely wants a different space, surface the tradeoff and treat it as a new layout decision rather than silently passing the old gate.

## Worked revision options

Suppose a hanging sign occupies the opponent's upper-body backdrop at a common corner. Compare moving it above the relevant action view, simplifying its value pattern, and moving it to a noncombat approach. The aim is to preserve the location's identity while protecting the information needed at that corner. Removing every memorable feature is not the only remedy.

Next inspect a column base whose bevel projects into a retreat line. Ask whether the visible shape accurately signals the collision boundary and whether the intended move actually reaches it. Keep authoring geometry, collision proxy and delivered behavior separately identified. A successful Blender preview does not prove the imported asset has the same bounds or material response.

For an FPS adaptation, prioritize sightline and cover-boundary meaning. For a melee arena, also preserve full-body action silhouettes, contact areas and turning space. For an exploration scene, a foreground branch may be acceptable composition until it obscures an interaction cue. The review follows the local decision, not a blanket rule that all details belong at one height.

## Failure signatures and acceptance

- **Blockout inheritance is assumed:** the art version is approved without comparing the changed masses. Review the replacement ledger.
- **Collision-only approval:** movement works but the opponent disappears into decoration. Inspect the visibility envelope.
- **Aerial beauty approval:** the map looks coherent from above while normal play views fail. Use actual camera positions.
- **Art fixes by movement edits:** accepted locomotion is changed to accommodate decoration. Reopen scope instead.

Pass the authored comparison only for the views and conditions inspected. Delivered collision, camera and device performance remain separate checks. This study performed no art replacement or gameplay run.

**Claude prompt:** “List the movement, visibility and camera promises inherited from the accepted blockout. For each new art mass, identify which promise it might change. Compare matching views, preserve approved movement and return one bounded repair to the first demonstrated conflict.”
''',[5,9,12,13,16,32,36])

add(32,'Treat moving doors and changing routes as encounter state',['S32'],r'''
## Primary anchor and inspected concept

Riot's Lotus account links its rotating and breakable doors to movement decisions and describes iterative greybox testing. The full article was read. The [official door concept](Records/References/Lotus-Door-Concept.jpg) was viewed at 1555×875: a vertical central slab sits within a circular floor assembly, surrounded by architectural framing, with a small greybox comparison inset. This is concept evidence, not observed runtime motion. [Primary account](https://playvalorant.com/en-gb/news/dev/lotus-unearthing-valorant-s-lost-city/).

## Original production problem

A door that changes a route is also changing the encounter. Treating it as an animated prop leaves important questions unanswered: who can start the transition, who can understand it, what happens to someone already crossing, and what information the transition gives another player. A compelling mechanical silhouette does not answer these questions by itself.

Define the route as a sequence of states: available, requested, moving, temporarily passable, settling and unavailable, using only states appropriate to the design. For each state, record traversal, line of sight, collision, interaction availability and presentation. These are proposed design fields, not assertions about Lotus or a Roblox API. If two fields change at different moments, explain the intended interval rather than assuming one animation marker resolves everything.

## A two-sided scenario table

Build a hypothetical moving gate between a courtyard and a flank route. Review an approaching player, a player already inside the opening, an opponent on the far side and a third observer outside the route. Each needs a meaningful prediction. A distant sound might indicate that something changed without revealing the exact actor; a nearby visual cue might communicate imminent closure. Decide the intended information explicitly.

Include simultaneous requests, a request during movement, a departing player, an interruption and a crowded crossing. The goal is to expose missing policy before implementation. Do not invent actual network behavior from a design sketch. Engineering must later confirm the delivered authority, timing, collision and cleanup contract in the current environment.

Compare a stable open route with the same route changing. Keep the rest of the encounter fixed so reviewers can identify what the transition contributes. Does it create a readable commitment, a useful alternative or an arbitrary delay? If the only interesting property is that it occasionally traps someone without warning, the mechanism may be producing frustration rather than tactical depth.

## Match the visual mechanism to the spatial change

The inspected concept suggests a useful authoring question: what volume does the visible mechanism imply it occupies? A rotating slab demands consideration of its swept space. A retracting barrier makes a different promise. The artwork cannot establish the final collision, but it can reveal where players may expect an obstruction or opening.

For an original SMASH proposal, show the gate from ordinary ground and approved flying viewpoints. Fliers may bypass a horizontal restriction or see a hidden transition earlier. That is a matchup design issue to study, not permission to remove existing flight. Likewise, a wide ability effect crossing the gate needs a clear visual and behavioral boundary; more particles cannot resolve contradictory obstruction rules.

Use separate acceptance records for the action, the mechanism and the information. A door can animate beautifully while closing too ambiguously to understand. It can behave correctly while its sound comes from the wrong side. It can communicate well in an empty scene but vanish beneath several simultaneous effects. Those are different repair paths.

## Failure signatures and review gates

- **Animation defines gameplay accidentally:** the route becomes available wherever the mesh happens to be. Specify intended state boundaries.
- **One-sided clarity:** the activator understands the change but another entrant cannot. Review both approaches.
- **Unspecified occupancy:** a player occupies the transition space and no policy exists. Resolve the design before claiming safety or fairness.
- **Informational overreach:** a cue reveals more location information than intended. Review observer knowledge, not just volume or brightness.
- **Stale-state evidence:** a still of the open gate is offered as proof of all transitions. Request the relevant delivered sequence.

A design packet passes when each selected scenario has an expected outcome and a visible evidence gap. Actual acceptance requires recorded transitions and current-game checks. No moving gate was created, animated or tested here.

**Claude prompt:** “Describe changing connectivity as encounter states. Include traversal, visibility, occupancy, simultaneous requests and each observer's knowledge. Match the visible mechanism to its spatial promise, preserve approved movement profiles and leave runtime claims untested until inspected.”
''',[2,13,16,24,31,36])

add(33,'Make landmarks promise useful orientation without implying false access',['S33'],r'''
## Primary anchor and inspected still

Joanna Wang's Tsushima article describes deliberate environmental identity and exploration direction. This source already anchors earlier vault biome notes; it was reread here, not counted as a globally new discovery. The [official featured still](Records/References/Tsushima-Environment-Featured.jpg) was newly inspected: a pale tree crowns a tall dark rock at left, foreground blossoms frame it, and a bright warm horizon separates distant wooded layers. No route or motion was tested. [Primary article](https://blog.playstation.com/2020/07/09/crafting-the-world-of-tsushima/).

## Original production problem

A landmark can tell a player where they are without being a destination. Another can invite approach, and a third can signal a playable objective. Confusing these roles creates a beautiful but misleading environment. A conspicuous tower may attract repeated attempts to enter even when it is only scenery. A subtle objective may be technically marked yet disappear within a visually dominant background.

Write the landmark's promise in one sentence: orientation anchor, reachable destination, encounter objective, route confirmation or background scale reference. Allow more than one role only when they are compatible. Then list the cues that create that promise: silhouette, lighting, repeated framing, path alignment, interactive signs, motion or nearby activity. A designer's private intention does not override the cues the scene presents.

## A recognition and access exercise

Choose a hypothetical arena with a distant observatory and a playable central platform. Show the arrival view without explaining the layout. Ask a future participant what they think they can reach, where a fight might happen and how they would return to the start. These are proposed questions; no participant answers are invented here. Compare their predictions with the actual intended access.

Next change the viewpoint after a turn, an elevation change and a combat displacement. The observatory may remain useful for orientation even when temporarily occluded, but it should not require an uninterrupted view from every point. Look for local confirmation cues that reconnect the player's mental map. Repeating the same tower everywhere would remove the distinction it was meant to provide.

Test the approach to the supposed destination. A visible path that terminates in an invisible boundary is a stronger broken promise than a clearly distant skyline. If access is intentionally unavailable, communicate that through coherent spatial design and the actual project contract. Do not promise universal reachability because a different studio used it as an exploration goal.

## Use composition to support a decision

The inspected still demonstrates a visible hierarchy of large contrasting masses, but it does not establish player comprehension. For an original design, compare how the landmark reads at normal camera height, relevant elevated views and an active combat view. A landmark that only works in a trailer can still serve promotional composition; it has not yet proven gameplay orientation.

Separate art identity from navigational instruction. A warm horizon may establish mood without saying where to go. A repeated architectural shape might identify a district while a unique opening identifies the exit. Record which relationship is intended and test the first wrong turn. Making every destination equally bright can erase hierarchy and compete with attacks or UI.

SMASH must preserve the owner's existing movement and flight. A landmark behind a boundary can look reachable to a flyer even when ground routes make its scenery role obvious. Include that viewpoint in the proposal and ask whether the world boundary communicates consistently. Do not change the flyer to avoid reviewing the scene.

The earlier [biome study](../../Studio%20Practice%20Expansion%202026-10-24/Second%20Pass/Art%20and%20World%20Production/09%20Biome%20identity%20and%20terrain%20transitions.md) owns vegetation and material-transition guidance. This note instead tests the promise created by a landmark and the relationship between recognition, orientation and access.

## Failure signatures and acceptance

- **Attraction without access explanation:** players repeatedly pursue scenery that looks like a destination. Review the conflicting cues.
- **Identical landmarks:** several areas use the same dominant silhouette and cannot be distinguished. Establish meaningful local identity.
- **Beauty-view dependence:** the landmark disappears from useful play views. Evaluate the intended route and camera.
- **Color-only certainty:** recognition is assumed from one hue. Examine form, placement and relevant access needs.

Pass a composition review when its role and visual hierarchy are inspectable. Claims about orientation or discoverability require actual player behavior and the delivered map. No such test occurred here.

**Claude prompt:** “Name the landmark's promise and the cues creating it. Distinguish orientation from invitation and access. Review arrival, turning, displacement and flying views, then propose the smallest experiment that could expose a false destination.”
''',[5,9,11,13,31,35,36])

add(34,'Design horror routes around resource choices and readable consequences',['S34'],r'''
## Primary anchor and sampled frame

Thomas Grip's Bunker article describes open-ended tool use, door properties and consequences such as noise, alongside planning and power management. Its main body was read. One frame from the officially embedded administration-room GIF was inspected: a lit wall map above a chest, dark shelving at left and a descending opening at right. Only frame 0 of 98 was reviewed; no playback or audio analysis occurred. [Primary account](https://blog.playstation.com/2023/06/01/amnesia-the-bunker-launches-june-6/).

## Original production problem

Horror routes become meaningful when the player can form a plan and understand the risks of departing from it. Darkness alone does not create a decision. A route can trade travel, exposure, noise or resource use, but those consequences need enough clarity that an unexpected event changes the plan rather than revealing that there never was one.

Draw a hypothetical planning room connected to two objective approaches and a return route. Describe what the player can know at the planning point, what they must discover outside and what can change while they are away. Keep knowledge about controls and basic interactions dependable. Reserve uncertainty for the intended threat or world state instead of making every door's behavior arbitrary.

## A resource-state encounter exercise

Create three proposed inventory states: the expected equipment, depleted equipment and an unusual but legal combination. For each, trace whether the objective is reachable and what consequences follow. This is a design audit, not a guarantee that every resource combination should be equally easy. A meaningful constrained route can be difficult while remaining understandable and possible under the intended game rules.

For a blocked passage, compare a quiet tool route, a noisy force route and a longer alternative. State what information allows the player to distinguish them. If an action produces noise, the visual and sound treatment should communicate the action's character, while the exact threat response follows the game's specified system. Do not invent an enemy hearing model from a cinematic reference.

Include the return journey. A player may have spent the resource that made the outward path easy, or the world may have changed. Ask whether they have evidence to revise their plan. If the only escape requires an item that can be permanently consumed elsewhere, identify the potential dead end before decorating the room. The correct remedy depends on the intended failure model; it is not automatically an invisible rescue.

## Spatial presentation and breathing room

The sampled administration frame supports only a composition observation: the illuminated map is a clear focal object within a much darker room. It cannot prove the room is always safe, explain the player's route, or establish tension. Use it to ask where an original scene places planning information and how competing detail affects that moment.

A planning space can give players time to compare clues, manage resources and choose the next risk. Its function should be expressed through actual rules and presentation. Avoid promising safety merely through a warm lamp if the design routinely violates that expectation without a meaningful reason. Conversely, a deliberate threat to a familiar refuge needs preparation and consequence, not just surprise.

For a future Roblox horror prototype, review the same route under its intended light states and actual device conditions. A compressed or small display may erase the clue a high-resolution render makes obvious. Do not solve that uncertainty with a blanket brightness increase before identifying the missing information. No prototype, lighting revision or device test is performed in this note.

## Boundaries for SMASH adaptation

SMASH is an arena fighter, so this study does not add survival-horror rules to its live matches. Transfer the planning principle selectively to optional challenge or cinematic encounter design: let a player understand a route choice and its visible consequence. Preserve current combat timings, movement and approved UI. An environmental scene is not permission to introduce stun or control restrictions beyond the current scoped rules.

## Failure signatures and acceptance

Fail on resource states that accidentally remove every intended route, decorative clues that imply unsupported interactions, and repeated surprise that prevents useful planning. Also fail when a reviewer calls a still “tense gameplay” without seeing the sequence or hearing its audio.

A design review passes when the chosen resource states have explicit paths, consequences and remaining unknowns. Actual tension and comprehension require observed play. [Inspected frame](Records/References/Amnesia-Administration-Frame000.png) remains a single-frame reference.

**Claude prompt:** “Trace outward and return routes for several legal resource states. Separate dependable interaction knowledge from intended threat uncertainty. Identify dead ends, false affordances and consequences the player cannot anticipate. Do not claim fear or safety from a still.”
''',[4,14,15,23,30,32])
