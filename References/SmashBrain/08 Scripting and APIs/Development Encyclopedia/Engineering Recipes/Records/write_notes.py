from pathlib import Path
from urllib.parse import quote
import json,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
NOTES=[]
def add(title,body,source,peers,old):
    NOTES.append(dict(title=title,body=body.strip(),source=source,peers=peers,old=old))

add('01 Secure ability requests and a measurable rejection budget',r'''
## The boundary being designed

A combat request is a proposal from a player, not a command to mutate the shared game. For SMASH, the proposed contract is a small action identifier, a sequence identifier and only the aim information required by that action. The server resolves hero ownership, equipped move, cooldown and target eligibility from its own current records. Do not accept an arbitrary damage value, an arbitrary effect asset, or a path to an instance that the server should alter. This is research guidance; the current game's handlers were not inspected or replaced during this pass.

The most useful question is not whether a remote has a debounce. Ask what maximum work a malformed packet can cause before rejection. An oversized list that triggers a character search, several raycasts and a formatted log is already costly even when the attack is ultimately rejected. Design the cheap rejection path first. Check the outer type, count permitted fields without recursively traversing unknown content, enforce string and collection bounds, and reject unsupported operation versions. Only then resolve server objects and evaluate spatial plausibility.

## Evidence and transport distinction

The official security guide requires server validation of client data and describes permission, structure, value and rate checks. The UnreliableRemoteEvents announcement by LittleWing1122 explicitly distinguishes unreliable, unordered cosmetic messages from reliable events. Its March 2025 update raises the documented payload limit to 1000 bytes; the original lower-limit paragraph remains visible below it. This is a concrete example of why the latest dated update must be read rather than copying the first old snippet. Neither transport choice proves that a request is authorized.

## Original integration proposal

Use three separate budgets: a low-cost intake budget, the authored ability cooldown and an effect fan-out budget. The first controls how much validation work a player can request. The second protects game rules. The third limits accepted actions that would ask many clients to create expensive presentation. These budgets have different units and should not be collapsed into one boolean named debounce. A legitimate player can legitimately exhaust a visual budget during a crowded fight while retaining valid input; the fallback might reduce decorative effects without cancelling the attack.

The accompanying TokenBucket module is deliberately smaller than a complete security layer. Construct one bucket per trusted identity, inject a server monotonic timestamp, and charge a positive authored cost. Remove the containing player entry when that player leaves. Never use the payload's user identifier or client clock to select or refill the bucket. The module rejects backwards time, nonfinite inputs, and a timestamp difference that overflows despite finite endpoints. A rejected difference changes neither the saved clock nor tokens. A finite positive refill that exceeds capacity saturates safely. Its returned permission means only that this budget allows the operation. Authorization, target validation and cooldown ownership remain external.

For example, create a three-token bucket refilling two tokens per second for a diagnostic command in an isolated fixture. Spend three at time zero, deny a fourth immediately, and allow one after half a second. Those numbers demonstrate arithmetic; they are not proposed production combat limits. Choose live capacities from accepted input rates, device variation and measured rejection cost. A malicious client should not be able to increase the capacity by reconnecting a UI or rebuilding its local controller.

## Abuse-resistant consequence design

Do not forward the original request directly to every client after a superficial type check. Construct a fresh accepted presentation record using approved effect identifiers, a server action ID, a bounded location and necessary timing. This prevents unknown payload fields from becoming unintended capabilities in a downstream effect helper. The receiving client should still reject unknown versions and tolerate absent streamed targets. Cosmetic transport failure must not determine health, rewards or persistent ownership.

An important SMASH-specific rule is that G owns the approved stun, knockdown and other control denial. A generic remote wrapper must not grant every accepted ability permission to anchor an opponent. Represent control permissions in the server action definition, and include a regression fixture where an X, C or V request carries a field named stun. The field should be rejected or ignored under an explicit schema, and the target should retain its authorized control behavior.

## Acceptance and failure investigation

Build a fixture matrix containing missing fields, wrong primitives, nonfinite numbers, stale sequence IDs, unknown heroes, dead actors, teammates where prohibited, implausible range, blocked paths and rapid repeated requests. For each row, record rejection category and whether expensive operations were reached. Avoid recording the full hostile payload. Use bounded reason codes and counters instead. Test plausible requests under simulated latency so security does not become a machine for rejecting normal players.

The offline bucket tests establish only arithmetic and contract handling. They do not establish remote delivery behavior, actual server load, exploit resistance of the existing game, or the fairness of a chosen tolerance. The engine acceptance step is a multi-client test with a server-owned action ledger and an observed count of authorized consequences. A pass requires no unintended health changes, no unauthorized control denial, bounded handler work and useful diagnostic reasons. A gate that silently drops every request is not correct merely because no unauthorized hit occurred.
''',[('Security boundary','https://create.roblox.com/docs/scripting/security/client-server-boundary'),('UnreliableRemoteEvents announcement','https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155/')],[2,7,9,12],['10 Optimization and QA/Development Studies/Security and abuse/Structural validation before expensive work.md','10 Optimization and QA/Development Studies/Security and abuse/Rate limits that reflect operation cost.md'])

add('02 Persistence retries that preserve intent and dirty revisions',r'''
## What must survive a retry

A retry is safe only when repeating the operation preserves its intended meaning. Saving an immutable profile revision is different from adding currency again. A transport timeout may leave the caller uncertain whether the server accepted a write. Consequently, retry design begins with an operation identifier, the desired durable state and a policy for duplicate execution. Adding a pcall around a write is error containment, not a persistence architecture.

For SMASH, keep authoritative progression separate from cinematic presentation. A cutscene completion should not create a second reward because its last camera event was received twice. Do not infer durable completion from an effect finishing on one client. The owning server service decides the state transition and retains the information needed to resolve an uncertain write. This note proposes a fixture for that service; it does not claim that the existing game's profile library was audited.

## Evidence and changing limits

The Roblox Services team's DataStores Access and Storage Updates post includes later changes to request categories and experience-level limits. The current error-codes-and-limits documentation is the operational reference, while the announcement explains the migration. GlobalDataStore documentation specifies that UpdateAsync can rerun its transformation after a conflict and that the callback cannot yield. Therefore the transform must not perform an external grant, remote notification or network call whose repetition would be harmful. Specific quota numbers should be retrieved for the current API family rather than memorized from an old forum guide.

## An original revision discipline

Maintain latest revision and acknowledged durable revision separately. When the player earns approved progress, increment latest revision and capture a serializable immutable snapshot. If revision seven is being saved while revision eight is created, acknowledgement of seven must leave the profile dirty. The accompanying RevisionBuffer module demonstrates this accounting. It does not copy the profile, lock a key, resolve competing servers or write a datastore. Its small scope is intentional: test the bookkeeping without pretending it guarantees an entire persistence system.

A single writer should own each profile's local save queue. Coalesce superseded snapshots when the operation is state replacement, but do not silently discard ordered financial or inventory transitions. A saving function receives the snapshot and revision together. On successful confirmation it acknowledges that exact revision. On failure it leaves the state dirty and schedules another attempt according to the operation's classification. Calling acknowledge with whatever revision happens to be latest after the request returns is an important race to prohibit.

## Bounded retry scheduling

The RetrySchedule module calculates a delay from attempt number, base delay, ceiling and injected random value. It performs no yielding and makes no service call. The result grows exponentially until capped, with equal jitter inside the upper half of the current interval. This distribution avoids a zero-delay retry while still separating clients or profiles that failed together. It is an original choice for the fixture, not a Roblox requirement or a magic response to every service error.

The caller must additionally enforce a maximum attempt count, an absolute deadline, cancellation and a global concurrency limit. Waiting longer is useful for a transient quota problem but pointless for an invalid schema or oversized value. Preserve the original failure category rather than retrying every exception identically. Before each attempt, check whether the profile is still owned by this server session and whether a newer suitable snapshot supersedes it. Do not keep a departed player's obsolete closure alive indefinitely.

## Shutdown and ambiguous outcomes

Treat shutdown as a bounded drain of already-understood work. Stop taking new consequential operations, capture dirty revisions and coordinate leave handling with the global shutdown path. Two concurrent final saves can undermine otherwise sound revision accounting. A final callback is not a guarantee against crashes or forced termination. Periodic durable progress and an explicit session ownership design must carry the loss model.

If a write times out, avoid immediately presenting a false success or a false permanent failure. A recovery view can say that progress is still syncing while gameplay policy restricts dependent transactions. The exact player-facing text belongs to the approved UI system. Recovery must not create a fresh default profile over an unread existing profile. Separate failed load, known empty profile and successful load into distinct states with distinct write permission.

## Evidence that would justify adoption

The offline tests prove that an older acknowledgement leaves newer edits dirty, acknowledgement cannot move durable revision backwards, future and malformed revisions are rejected, and delay calculations obey their bounds. They do not simulate Roblox throttling, cross-server contention or uncertain completion. Required engine fixtures include two writers competing for the same test key, a transform called more than once, a player leaving during an in-flight write, and shutdown during retry backoff.

Record the durable final value and revision after every fixture, not simply the absence of errors. Add an operation trace that distinguishes scheduled, started, returned, acknowledged and superseded. A useful failure artifact lets the reviewer determine whether the operation was safe to repeat. Only then consider integration into the current profile system, after comparing its existing locking and retry behavior to this proposal. Replacing a mature library with a short illustrative snippet would lose essential guarantees.
''',[('DataStore changes','https://devforum.roblox.com/t/datastores-access-and-storage-updates/3597255/'),('Current service limits','https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits'),('GlobalDataStore contract','https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore')],[1,9,10,12],['09 Physics and Networking/Development Studies/Data and services/Shutdown draining and the limits of final saves.md','09 Physics and Networking/Development Studies/Data and services/Session leases and stale-writer fencing.md'])

add('03 Streaming readiness for distant cinematic stages',r'''
## A camera cut is a readiness dependency

A cinematic camera can point at a distant stage before the receiving client has its environment. The result looks like an artistic failure: missing ground, empty skyline, floating effects or an opponent crossing a void. The correct diagnosis may be residency rather than modeling. Treat entering a cinematic stage as a transition with explicit readiness, ownership and fallback, not as a CFrame change followed by hope.

SMASH's long superhero sequences are particularly exposed because the camera, actor and source of effects may occupy different regions. A camera following a beam can move far from the original fighter. A server object may exist while a client lacks its counterpart. A reference held by a local script can become unusable as surroundings stream away. A sound and a bright flash can conceal this only briefly; they cannot make the missing geometry participate in occlusion or collision.

## Source finding and its limit

CorvusCoraxx's Multiple Replication Foci announcement states that additional foci are server-managed and that arrival is not instantaneous. It distinguishes a persistent focus from a transient prefetch request and warns that more foci increase server work and client memory demand. The official streaming documentation remains the contract for model streaming modes and client availability. This note does not convert the announcement's examples into a recommendation to keep every cinematic set loaded for every player.

## A stage transition proposal

Give every cinematic a small stage descriptor: identifier, allowed participants, required anchors, optional scenery, residency strategy and maximum preparation interval. Resolve the descriptor from server-owned content. The client cannot ask the server to add a focus at any arbitrary position. If the design uses a replicated distant stage, the owning server creates or selects an approved focus and associates its lifetime with the cinematic session. Remove it when its purpose ends, including cancellation and participant departure.

Separate required and optional readiness. Required anchors include surfaces used for actor placement, beam destinations and intended camera subjects. Optional objects include distant skyline variations or decorative clutter. A ready signal should describe the required set rather than asserting that the entire region has fully loaded. If the required set is unavailable, use a deliberately authored fallback or delay within the allowed transition. Do not begin the main animation and then decide whether the floor exists.

## Local presentation and collision assumptions

A client-created stage can reduce dependence on remote replication, but it still requires asset loading and a memory budget. It also does not automatically receive unrestricted physics behavior everywhere. Choose kinematic presentation for purely authored scene props when appropriate, and explicitly evaluate any physics-dependent debris in the intended streamed region. The origin and lifetime of each local stage should be isolated from the real arena so cleanup cannot remove live geometry.

For R6 actors, use a stable stage coordinate frame. Do not rescale exported motion based on whichever streamed bounding box happens to arrive first. Camera, actors, contact markers and effect anchors should derive from the same authoritative stage transform. If an optional building arrives late, it must not move the origin. A candidate fixture deliberately withholds that building and checks that body contact remains unchanged.

## Missing-instance policy

An event naming a target may arrive before the target is available. Resolve by stable session and entity identifiers into a client registry; if the instance is missing, choose a bounded wait, a positional fallback or a skip according to the visual layer. A beam with no destination should not point to world zero. A cosmetic spark may be omitted; a required camera subject cannot be silently omitted while declaring the scene ready. Avoid unbounded WaitForChild calls for optional world objects.

Reappearance requires care too. Do not connect duplicate handlers each time a model returns. Maintain an attachment generation or registry owner and release the previous generation when the visual binding changes. Separate disappearance of a streamed representation from actual death or deletion of the authoritative entity. Those events may need very different gameplay responses.

## Test plan and acceptance

Run a client with constrained streaming conditions, enter the cinematic from different distances, cancel during preparation, and repeat with two simultaneous sessions. Observe required-anchor availability, preparation duration, peak memory and focus cleanup. Inspect the scene at normal speed, then use a diagnostic camera to find missing surfaces. A successful stage transfer must show the intended actor and contact surfaces before the first irreversible presentation beat.

Add a deliberate timeout test. The fallback should preserve camera ownership and controls, avoid a black screen that never ends, and release any requested focus. Record the reason code and stage ID in bounded telemetry. Test a respawn while waiting so an old readiness callback cannot start a scene for a new character. GenerationScope can guard that callback, but the actual instance-streaming behavior still requires Roblox testing.

The expected deliverable is a residency diagram, a required-anchor checklist and a recording from the intended low-memory scenario. There was no live streaming test in this research pass. A page saying a feature exists is not proof that this game's map, assets and client budget can support it. Keep a small number of meaningful foci, measure their cost and remove them promptly rather than making every hero's full world permanently resident.
''',[('Multiple Replication Foci','https://devforum.roblox.com/t/new-instance-streaming-feature-multiple-replication-foci/3848736'),('Instance streaming','https://create.roblox.com/docs/workspace/streaming')],[4,6,7,8],['09 Physics and Networking/Development Studies/Networking/INDEX.md','10 Optimization and QA/Development Studies/Performance and profiling/INDEX.md'])

add('04 Profiling an effect burst without hiding its worst frame',r'''
## Begin with a reproducible workload

The performance question is specific: what work causes the worst frame when several approved abilities overlap in a representative arena view? An average frame rate from an empty baseplate cannot answer it. Define the hero combination, camera distance, quality level, device, number of clients, effect phase and repetition interval. Save the workload alongside the capture so the next iteration can be compared to the same conditions.

For SMASH, separate body animation, camera evaluation, effect creation, transparent rendering, sound startup and cleanup. A single total labeled ultimate cost hides which phase failed. It also hides whether the same visual is cheap at a distance but fills the screen up close. A non-mesh effect can still be expensive because of transparent screen coverage, while a small solid mesh can be cheap. Technique labels are not performance measurements.

## Primary tool evidence

ZenMa1n's MicroProfiler announcement describes memory-allocation overlays, summary flame graphs and comparison of dumps. Machinamentum's ScriptProfiler update describes sampling-frequency choices and warns indirectly through its averaging behavior that displayed durations depend on the selected presentation. These tools answer different questions: whole-frame scheduling and allocations versus sampled script execution. The official MicroProfiler modes documentation explains available views. No profile of the current live game was taken in this pass.

## Original capture protocol

Create a cold-start run and a warm repeated run. In the cold run, record loading and first-use stalls instead of discarding them. In the warm run, begin from a documented idle period and trigger the same overlap several times. Capture before, during and after the burst. Record the full frame-time series or exported profiler range, not just a chosen attractive frame. Retain the first run even if it looks bad; it may represent the real first match experience.

Use explicit phase labels such as effect clone, attachment binding, burst emission, camera sample and resource release. Labels should describe bounded work rather than wrapping the entire frame in one giant scope. A profile label around a yielding operation can be misleading if interpreted as continuous CPU work. Match the tool's semantics and use measured elapsed time separately when the question concerns user-visible delay.

## Compare one hypothesis at a time

Suppose the visible slowdown happens at a blast contact. Candidate causes include a large number of emitter instances, texture loading, overdraw, allocation churn or expensive object lookup. Do not simultaneously halve particle count, change textures, pool every object and rewrite the camera. A faster result would not identify the cause, and visual damage might go unnoticed. Change one targeted variable, keep the reference capture and compare the same interval.

An example experiment replaces per-frame descendant searches with a prevalidated anchor table while leaving effects unchanged. If script time falls but the frame remains slow, the renderer or another subsystem may dominate. Another experiment reduces the area of the brightest transparent layer while retaining the important contour. That tests a different hypothesis. Preserve semantic readability in every performance variant; a blank effect is trivially cheap but not an acceptable optimization.

## Memory and pooling decisions

Count retained objects after the effect finishes and after repeated cycles. A pool intentionally retains objects, so a nonzero baseline is not automatically a leak. Instead record its capacity, live count, free count and total texture/material dependencies. If capacity grows on every repetition, the release contract is suspect. If memory stabilizes but the budget is unacceptable, the pool may be functioning correctly while retaining too much.

Pooling can trade startup work for steady memory. Make that trade visible to the reviewer. A warm desktop profile cannot establish a good mobile memory outcome. Define a maximum capacity and a policy for overflow, such as dropping optional motes or creating a bounded one-shot fallback. Never allow a saturated pool to reuse an object that still belongs to an active effect without first invalidating its old generation.

## Reporting and interpretation

Report typical and high-percentile frame times, peak or worst observed frames and the number of samples. Avoid claiming a percentile from a handful of hand-picked screenshots. Separate client CPU, server work, graphics and network evidence where the capture supports that distinction. State the tool mode and sampling frequency because observation itself has overhead. A percentage improvement without absolute times can exaggerate a tiny change.

For acceptance, compare the final visual to its intended reference and inspect normal-speed motion with the chosen quality tier. Check whether reduced particle lifetime removed the readable aftermath, whether lower trail detail introduced corner pops, and whether delayed initialization shifted contact. Performance and visual quality are coupled constraints, not separate pass stamps. Keep the approved locomotion and UI unchanged while testing effects in an isolated fixture.

The handoff should include capture files, workload recipe, device context, hypothesis, change and remaining bottleneck. If only a code path was benchmarked offline, describe it as such. The local Luau tests in this pack do not measure rendering, loading, physics, replication or real-frame scheduling. They support small algorithm contracts; the profiler plan is the required next stage before any claim that a VFX system is optimized for the game.
''',[('MicroProfiler improvements','https://devforum.roblox.com/t/introducing-microprofiler-memory-profiling-flame-graphs-diffs-and-much-more/3226910'),('ScriptProfiler features','https://devforum.roblox.com/t/new-features-in-scriptprofiler/2838140'),('MicroProfiler modes','https://create.roblox.com/docs/performance-optimization/microprofiler/modes')],[3,7,9,12],['10 Optimization and QA/Development Studies/Performance and profiling/INDEX.md','03 VFX/Non-mesh Production/Expansion 02/INDEX.md'])
add('05 Cross-device actions and mobile cancellation semantics',r'''
## Preserve intent across devices

The action is primary attack, dodge, camera orbit or ultimate; a key is one possible way to express that action. Build the gameplay-facing contract around intent so that keyboard, gamepad and touch do not each invent a separate ability implementation. For SMASH, this does not authorize replacing the approved movement controller or Theme089/Inked Steel UI. It establishes a migration and testing method for a future scoped change.

The common failure is subtle: one device sends a press and release, another sends repeated activation while held, and a mobile button sends only activation. A charged effect then behaves differently even though all three controls look correct. Write the state transition first. Define began, updated, ended and cancelled, including what happens when a menu opens, a finger leaves a button, focus is lost or the character respawns. Cancellation must be a genuine transition that terminates charging and removes temporary visuals.

## What the current forum evidence changes

Missmandypanda's June 2026 IAS announcement describes full release and a staged migration of default player scripts. The rendered post currently lists later migration phases as 2027 estimates and warns about code relying on internal legacy PlayerModule methods. The earlier client-beta topic records changes to binding exclusivity and input sinking. These are migration warnings, not evidence that the current place has adopted IAS. Inspect the actual project settings before generating an adapter.

The August 2026 InputActionLabel topic separately marks the label instance as a non-publishable Studio beta in the viewed post, while distinguishing live preferred-binding APIs. Do not turn a beta-only UI convenience into a production dependency simply because search results call IAS fully released. The status belongs to the particular class or feature. Confirm the current API and release state again when implementation begins.

## Original adapter design

Put a narrow action adapter between input instances and gameplay services. It normalizes intent into a versioned local record containing action ID, phase, local sequence and only the value shape the action expects. The server still validates consequential requests. An input adapter should not own damage, cooldown authority or the right to anchor another player. The same action identifier can map to several devices without granting extra activations when two bindings fire in the same frame.

Maintain a single owner for each held action. If a gamepad is unplugged while charging, cancellation releases its ownership. If touch input takes over, decide whether the held action ends or transfers; do not silently continue a stale hardware state. A hero switch, cutscene entry or UI context change should explicitly invalidate the old action generation. This is the same lifetime principle used for effects and camera tracks.

## Mobile is a spatial design problem too

A touch layout must allow movement, camera control and the important attack actions simultaneously. Evaluate actual thumb reach and occlusion using the approved UI art. A button can pass a desktop click test and still cover the target or force the player to stop aiming. Treat the size, safe-area placement and stacking of controls as a designed configuration, not values generated from an arbitrary percentage of the screen.

Keep hints synchronized with the available action and preferred binding, but avoid rebuilding the entire HUD on every input change. A change from controller to keyboard should update the relevant glyph or text while preserving cooldown and focus state. Confirm what happens when a connected device is idle and the player uses another. The display should describe the input currently useful to the player, not merely the first device detected at startup.

## Conflicts and priority

Inventory, chat, character selection and cinematics create different contexts. Write a priority table before binding shortcuts. Opening a text field should not also fire an attack because the same key is being typed. Exiting a cinematic should restore the previous authorized context, not enable every control indiscriminately. The G-only control-denial rule concerns game mechanics; it does not justify disabling unrelated UI indefinitely when a cinematic is cancelled.

When inspecting legacy code, list every control binding and its owner. A duplicated binding can create a twitchy apparent animation defect because two requests or state changes arrive from one physical press. Diagnose that before smoothing animation curves. Record local input sequence, accepted server action and animation start so the reviewer can distinguish a doubled input from a doubled playback callback.

## Acceptance fixture

Test press, hold, release and cancel for each action on keyboard, controller and touch. Include simultaneous movement and aiming, switching devices while held, opening a menu, focusing chat, changing hero, respawning and cancelling G. Observe one accepted action for one intended activation and zero lingering charge, web or beam after cancellation. Check the existing locomotion and UI visually as regression targets.

This research did not run those engine tests or alter workspace flags. The associated generation and logging helpers can support a test harness, but they do not reproduce operating-system input, touch arbitration or Roblox context priority. A production adoption report should name the device, client build, input API, tested context and observed result. If a platform remains untested, preserve that gap rather than treating a successful mouse click as cross-platform acceptance.
''',[('IAS full release','https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416'),('IAS migration updates','https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979'),('InputActionLabel beta boundary','https://devforum.roblox.com/t/studio-beta-no-code-hotkey-hints-with-inputactionlabel/4779420/1')],[1,6,8,11],['11 UI and UX/Development Studies/UI and accessibility/Input glyphs that follow actual context.md','11 UI and UX/SMASH UI/UI direction - Inked Steel.md'])

add('06 Camera leases and recovery when cinematics overlap',r'''
## Camera control is a resource

The camera can have several legitimate clients: normal gameplay, a G cinematic, spectating, a menu preview and a death transition. If each writes its preferred CFrame every frame, the result can resemble bad animation even when the actors are stable. A reliable design names one active owner and makes transitions explicit. It must also define what happens when a stronger owner appears before a weaker one has finished cleaning up.

For SMASH, preserve the approved gameplay camera and existing letterbox and subtitle presentation. This note proposes ownership rules around those systems, not a new visual style. The question is whether a cancelled sequence can restore exactly the authorized state without overwriting a newer sequence. Saving the camera at start and blindly restoring it forty-five seconds later is insufficient if the character has died or another camera mode has taken over.

## API basis

Camera documentation describes the Scriptable mode used when scripts control camera behavior. RunService documentation provides named render-step bindings and priorities. The task-library announcement also makes clear that scheduled code runs through engine timing rather than an exact independent stopwatch. Together these support an explicit owner with a current-generation check before every delayed or per-frame write. The sources do not prescribe the lease design below; it is an original application architecture.

## Original lease contract

Represent acquisition as a request with owner ID, priority, session generation and restore policy. The arbiter grants a token, stores the relevant prior mode and exposes a narrow update operation. Updates from old tokens are ignored. Releasing a token removes only that token's bindings and temporary presentation. It does not reset the camera if another active owner has already acquired it. A single function computes the effective owner so priorities do not become scattered comparisons across hero scripts.

Distinguish interruption from ordinary completion. Completion may ease back toward the live character. Interruption may need immediate recovery to a new character or spectator target. If the old subject no longer exists, restoring its saved reference is invalid. Resolve the authorized current gameplay subject through the existing controller rather than keeping an old character alive solely because a cleanup closure captured it.

## Timing and transform composition

Evaluate camera position from a shared cinematic clock and authored shot track. Do not advance it by repeatedly adding a presumed frame duration. Separate the base authored transform from optional shake or accessibility offsets. Compose the offsets in a documented order so turning shake off does not change the base path. A camera-facing VFX layer should not become the clock owner for the scene.

Use named bindings unique to the session or a single persistent arbiter binding. Every binding must have an owner and a matching release path. Avoid creating an anonymous render connection inside each attack without recording it. If the timeline stops, the connection should stop writing even before the associated model is destroyed. GenerationScope demonstrates invalidation-before-cleanup for callbacks; a camera adapter still needs actual Roblox state management and priority tests.

## Recovery sequence

At cancellation, first invalidate the session so already scheduled work becomes harmless. Then stop its animation and camera producers, remove overlays that belong to it, release temporary visibility changes and ask the arbiter to select the next owner. This order avoids a late callback reapplying letterboxing after cleanup. Do not globally delete every effect or GUI with a common name; another valid cinematic or player interface may share that category.

Visibility restoration also needs ownership. If two systems temporarily hide the same character, the first one ending should not reveal it while the second still has a legitimate reason. Use the existing visibility mechanism if it already tracks owners; otherwise propose an isolated owner-counted adapter for review. Never assume a final transparency value of zero is always the right prior state.

## Diagnostic method

Record owner changes and rejected stale writes in a bounded local trace. When a camera twitches, compare the authored base sample, effective owner and final applied transform. If two owners alternate in a frame window, fix the ownership problem before adding easing. If there is one owner but the base samples jump, inspect timeline data or time mapping. If the base is smooth and final output jumps, inspect shake composition or an external controller.

## Acceptance tests

Start a cinematic, cancel it halfway, immediately start a second and allow the first one's scheduled end time to pass. The second should keep its camera. Repeat with death, respawn, lost target, streaming delay, UI opening and server cancellation. End each run by checking camera mode, subject, render bindings, visibility and controls. Record both final state and a normal-speed capture; a static final screenshot cannot reveal a one-frame stale write.

No live camera change or runtime test was made for this research. The offline scope test verifies stale-token rejection and cleanup error isolation, not camera motion. Adoption requires comparison with the current controller and tests inside an isolated place copy. The desired result is a coherent handoff with preserved approved behavior, rather than a new universal camera framework added merely because an example exists.
''',[('Camera contract','https://create.roblox.com/docs/reference/engine/classes/Camera'),('RunService scheduling','https://create.roblox.com/docs/reference/engine/classes/RunService'),('Task library announcement','https://devforum.roblox.com/t/task-library-now-available/1387845/1/')],[3,5,7,8],['14 Studio Production/Workflows/Reference-first creation and visual acceptance.md','01 Cutscenes/Development Studies/Cinematography/INDEX.md'])

add('07 Effect pooling with generation-safe lifetimes',r'''
## Reuse changes the failure model

Destroying a one-shot effect and returning it to a pool are different lifecycle operations. With destruction, a late callback may encounter an absent object. With pooling, the same reference may now belong to an entirely different attack. A delayed fade from the old attack can make a new beam disappear; an old cleanup can return an active emitter to the free list. This is why pooling needs ownership and generation checks, not merely a table of reusable instances.

For SMASH's non-mesh production, the pooled object may include attachments, emitters, trails, beams, lights and diagnostic metadata. Each component has state that can survive reuse. A trail may retain a visible history, a beam may still reference the previous destination, and an emitter may retain the previous color or time scale. Define what checkout resets and what release clears before measuring whether pooling is worthwhile.

## Evidence boundary

The task-library announcement explains that delayed work resumes through the scheduler after elapsed time and that actual delay can vary. The current task API documents cancellation facilities, while Instance and signal APIs define engine object and connection lifetimes. These facts support guarding delayed work, but no source guarantees that cancelling one thread reverses mutations already applied by another. The proposed GenerationScope is a small original guard around cleanup callbacks, not a replacement for engine scheduling.

## The original ownership contract

Each checked-out pool slot has a monotonically increasing generation and one session owner. Every deferred callback captures both slot identity and generation. Before mutation it confirms that the generation is still current. Release first invalidates the generation, then disconnects handlers, clears active effects, restores template values and returns the slot to the free list. Returning it before invalidation creates a window in which old work can touch a new owner.

GenerationScope in this pack invalidates before running cleanup callbacks and invokes them in reverse registration order. A cleanup failure is collected while other callbacks continue. Non-primitive error values receive a type-only description, so an error object's custom formatter cannot throw or yield during cleanup. The declared cleanup argument is a function; engine adapters register closures that disconnect their own connection or clear their own effect. Those closures must not yield or recursively replace the scope. Registering a stale token returns false; the caller still owns the unregistered resource and must dispose of it immediately.

## Reset is a checklist, not a vague helper

For a beam, reset both attachment references, widths, color, transparency, curve values, texture settings and enabled state as required by the template. For an emitter, reset the explicitly customized fields and distinguish disabling future emission from clearing particles already alive. For a trail, release must prevent history from appearing across unrelated positions. For a light, restore authored range and brightness rather than leaving a previous high-intensity contact flash.

Do not use reflection to overwrite every property on every checkout. That can be costly and can erase intentionally shared configuration. Instead maintain a template-specific reset contract, version it and test each mutable field. A new artistic parameter added to the effect must update that contract. The code reviewer and artist should be able to identify whether a parameter is immutable template data, per-activation state or a live quality override.

## Capacity and degradation

Choose a maximum pool capacity from representative simultaneous demand and memory measurements. If no slot is available, select a documented fallback. An optional dust mote can be dropped; a required beam origin might use a smaller complete effect. Never silently steal the oldest active slot if that would remove the only visual warning for a valid attack. Quality policy should preserve source, direction and contact before secondary decoration.

Pools can be separated by effect family or compatibility class. Reusing an ice burst object as a missile wake may require so many resets that the abstraction becomes fragile. Prefer a few clear families with measured reuse patterns. Keep large textures and rare cinematic objects out of an always-resident pool unless measured first-use benefits justify their memory cost. A pool's free objects still consume resources.

## Failure-oriented fixture

Trigger effect A, release it early, reuse the same slot as B, then advance past A's delayed callbacks. B should retain its state. Inject a cleanup error and verify that all other registered releases occur. Saturate capacity, cancel the owning cinematic, remove a destination attachment and respawn the character. Observe live and free counts, generation IDs and rendered output. A table count alone cannot detect a beam still attached to the wrong wrist.

The offline GenerationScope tests pass for reverse cleanup, stale rejection, primitive error reporting, and an error object whose custom formatter would itself throw. That formatter is never invoked. They do not test ParticleEmitter clearing, Trail history, Roblox signal disconnection or actual memory stability. Those engine acceptance checks remain required. Preserve a visual capture of repeated checkout and release because a brief residual flash can be missed by final object counts. Do not call a pool production-ready until both state and appearance return to the intended baseline.
''',[('Task scheduling announcement','https://devforum.roblox.com/t/task-library-now-available/1387845/1/'),('Task API','https://create.roblox.com/docs/reference/engine/libraries/task')],[1,3,4,6,12],['03 VFX/Non-mesh Production/Expansion 02/INDEX.md','08 Scripting and APIs/Development Studies/Luau architecture/INDEX.md'])

add('08 Multiplayer fixtures separate simulation from platform behavior',r'''
## Start with claims, not a test count

The useful test question is what claim an observation supports. A pure function test can establish interval arithmetic. A two-client Studio session can reveal ownership and replication mistakes. A real mobile session can reveal touch behavior and rendering limits. None of these automatically proves the others. A report that says all tests passed without stating the layer invites false confidence and makes later defects harder to classify.

For SMASH, establish a claim ledger for a feature before implementation. An ability may need correct damage, permitted control denial, local animation, remote observer presentation, cancellation, device input and cleanup. List the minimum evidence for each claim. A G cinematic additionally requires normal-speed review and return to approved controls. Static snapshots and a successful generator are insufficient evidence of fluid R6 animation.

## What the forum example actually proves

The Roblox User Team's Party Simulator announcement describes a Studio tool for testing party-dependent logic with Server and Clients. It explicitly separates that simulation from live experiences and notes limits in the viewed version. This is useful because it demonstrates a bounded simulator contract. It does not establish that every platform service, network condition or production session can be reproduced in Studio. The official testing-modes documentation is the practical reference for the supported execution modes.

## An original fixture ladder

First isolate deterministic logic: budget arithmetic, version handling, timeline interval selection and revision bookkeeping. Run those tests with controlled inputs and no live services. Second, test adapters against fake dependencies that can return failures, delayed completions and stale objects. Third, use an isolated Studio place with actual instances, multiple clients and controlled test assets. Finally, use the intended device and a private authorized test environment for behavior that depends on platform conditions.

Move a claim up the ladder only when the preceding layer cannot answer it. There is little value in launching a full place to test that a bounded ring buffer returns the last three strings. Conversely, no amount of pure testing can prove that a world-space trail remains readable at the intended camera angle. This separation saves time while keeping the evidence meaningful.

## Design fixtures around transitions

Steady-state success is usually the easiest path. Place tests at the boundaries: immediately before contact, during a target change, after an asset request but before completion, while a menu opens and at character removal. For a forty-five-second G sequence, cancellation near the start, middle and end can expose different cleanup paths. Include a second activation before the first cleanup deadline to reveal stale callbacks.

Use two observers as well as the acting player when studying presentation. An effect can look correct to its creator because it uses a local attachment that other clients never receive. A spectator can reveal that missing reference. Keep health and control authority in the server trace, and compare each client's cosmetic state separately. Do not infer server damage timing from a bright flash recorded on one device.

## Fault injection should be reversible

Inject failure through explicit fixture seams rather than permanently changing the live game. A content provider adapter can return a timeout, a stage registry can omit an optional anchor, and an effect factory can fail after allocating one resource. Document the fault and its expected recovery. Do not connect destructive test code to public remotes or production data keys. This research pass creates local examples only and authorizes no live-game edits.

For persistence, use dedicated test keys and a clear owner-approved environment before engine testing. For network validation, send malformed fixtures from a controlled test client and observe rejection without exposing an unrestricted debugging endpoint. For UI, keep the approved art and compare behavior under input changes rather than inventing a new interface for convenience.

## Determinism and useful artifacts

Record seed, start state, action sequence, relevant versions and expected invariant. Save the smallest trace needed to reproduce a failure. A thirty-minute recording without timestamps can be less useful than a ten-second marked excerpt plus the exact triggering sequence. Conversely, a single screenshot cannot prove that no flicker occurred between frames. Match the artifact to the claim.

The Luau pack preserves its original fourteen executed offline contract cases and adds four independent-review regressions under the same existing Lune runtime. The test file uses local imports; it is not directly a Roblox TestService harness. To adopt it in Studio, map imports to ModuleScripts and add adapter fixtures without changing the algorithm under test. Keep the original test results so the translation itself can be reviewed.

## Acceptance language

Use specific language: offline algorithm passed; Studio two-client fixture passed; visual motion reviewed at normal speed; device behavior unverified. If an API simulator is unavailable, retain the fixture steps as a pending requirement. A test skipped because a dependency is missing is not a pass. A reproducible failure is useful progress, provided the note records its consequence and next diagnostic step. The goal is trustworthy evidence that can guide implementation, not an impressive but ambiguous total.
''',[('Party Simulator announcement','https://devforum.roblox.com/t/beta-studio-party-simulator-play-test-your-party-based-logic/4037049'),('Studio testing modes','https://create.roblox.com/docs/studio/testing-modes')],[2,5,6,9,12],['14 Studio Production/Workflows/Reference-first creation and visual acceptance.md','14 Studio Production/Knowledge/Development/Testing and QA/INDEX.md'])
add('09 Bounded observability that explains a bad cinematic',r'''
## A trace should answer a production question

When a player reports that an ultimate looked wrong, a generic error log rarely explains whether the cause was rejected input, missing stage data, a stale camera owner, failed asset loading or late cosmetic delivery. Design a trace around the lifecycle of one accepted action. The objective is to connect evidence across systems without dumping personal data or every property of every instance.

For SMASH, useful trace events include request accepted, stage preparation started, required anchors ready, animation started, contact cue reached, cancellation requested, cleanup completed and camera released. Each event needs a bounded action ID, session generation, phase, outcome category and local time from the appropriate clock. Do not label client time as server time or combine the two without a stated synchronization method. A visually late flash can result from several different clocks being confused.

## Tool evidence and separation

ScriptProfiler and MicroProfiler announcements provide evidence for inspecting execution and frame behavior, but a profiler capture is not a semantic action log. A long scope can show where time was spent without showing which hero session owned it. Conversely, a sequence of lifecycle events can explain ownership while saying little about graphics cost. Use both when diagnosing a complex defect. The proposed trace schema is original guidance, not an undocumented Roblox analytics API.

## Original bounded recorder

RingLog in this pack stores a fixed number of bounded strings and returns an independent copy in chronological order. It intentionally performs no network transmission and persists nothing. Callers must construct small structured summaries and redact before appending. The byte limit can split a UTF-8 sequence, so the illustrative implementation is suitable for ASCII diagnostic fields; a production user-text logger would need a different encoding policy. Do not feed arbitrary chat, names, secrets or complete remote payloads into it.

Use stable reason codes such as stage_timeout, stale_generation or missing_target instead of repeatedly formatting huge exception tables. A fixed capacity prevents a long session from retaining an unlimited history. It also means early evidence eventually disappears, so define when a local failure snapshot is retained in an authorized debugging workflow. Automatic uploading to a third party is outside this research scope and must not be added merely because logging exists.

## Correlation without false certainty

Create an action ID when the server accepts a consequential operation. Cosmetic messages can carry that ID and a sequence appropriate to the effect. The client records receipt and presentation under the same identifier. This establishes a relationship, not necessarily a precise shared timestamp. If the client clock is offset, compare durations within one clock first. Record uncertainty explicitly before blaming network delay for an apparent phase mismatch.

Generation IDs solve a different problem. They distinguish repeated local use of the same pooled object or controller. A new effect can share an action type but must not share the old generation. Log both if a stale callback is rejected. This makes a diagnostic statement precise: the callback for generation twelve arrived after slot generation thirteen began. It is more actionable than saying the effect randomly disappeared.

## Sampling and overhead

Do not emit a verbose trace every render frame for every effect. Record state transitions and sample continuous values only during a bounded diagnostic window. If a foot slides, capture root and support marker data for the relevant phrase rather than permanently recording all transforms for every player. The instrumentation should have its own measured cost and capacity. A diagnostic mode that creates the hitch it reports can mislead the entire investigation.

Use counters for common rejected conditions and detailed records for rare transitions or the first instance of a repeated failure. Keep a dropped-record count if saturation occurs. Silence caused by a full buffer is not evidence that nothing happened. For sensitive operations, avoid using a cosmetic client trace as the authoritative record; it can be absent or manipulated. Server state owns consequential outcomes.

## Example investigation

Suppose Iron Man's beam starts at the old chest position after a rapid restart. The trace should reveal the accepted action ID, actor generation, anchor binding generation, camera owner and beam start cue. If the actor generation changed but the anchor generation did not, investigate binding cleanup. If all ownership matches but the visual starts after a large frame hitch, compare the profiler interval and timeline catch-up policy. If only one observer fails, inspect local readiness and receipt timing rather than rewriting the shared choreography immediately.

## Acceptance and limits

The offline RingLog tests establish wrap order, fixed capacity, byte truncation and copy isolation. They do not prove that a live trace is complete, private, synchronized or inexpensive. Engine acceptance should run repeated actions, deliberate failures and cancellation while checking recorder size and diagnostic usefulness. Ask a reviewer unfamiliar with the implementation to reconstruct the failure from the saved packet. If they cannot identify owner, phase and consequence, more raw text is unlikely to help.

Keep the trace packet beside the visual defect record and specific reference excerpt. This connects technical failure to the intended production result without pretending that a timestamp alone proves artistic quality. A good diagnostic archive makes the next iteration faster and more accurate. It should remain narrow, bounded and understandable rather than becoming another large unstructured transcript.
''',[('ScriptProfiler features','https://devforum.roblox.com/t/new-features-in-scriptprofiler/2838140'),('MicroProfiler modes','https://create.roblox.com/docs/performance-optimization/microprofiler/modes')],[1,2,4,8,11],['10 Optimization and QA/Development Studies/Security and abuse/Security telemetry that supports investigation.md','07 Game Design and Combat/Development Studies/Analytics and live operations/INDEX.md'])

add('10 Luau types express contracts but do not validate hostile data',r'''
## The distinction that prevents a common failure

A Luau type annotation helps the author and editor reason about code. It does not transform an untrusted remote payload into a safe runtime value. A parameter annotated as number may still need explicit runtime checks at a boundary, including finite-value and range checks. A cast asserting that an instance is a particular class is not evidence that the server should grant permission to use it.

For SMASH, types should express meaningful action states, not just reduce red underlines. Distinguish a requested move from an accepted server action, an authored cue from an executed cosmetic event, and a profile snapshot from a confirmed durable revision. These distinctions make it harder for a helper to accidentally pass unvalidated information into a privileged operation. The type system supports the design; it does not replace the validation and ownership rules.

## Current source finding

The Luau team’s general-release announcement describes a new type solver, project settings and a staged path for strict-mode users. It explicitly says the type system runs at edit time and records known migration issues. The official Luau type introduction describes a gradual structural type system and the available checking modes. A successful Lune execution in this pack is therefore not a claim that Studio's current strict analyzer accepted every module under the project's selected solver.

## Original contract patterns

Use a discriminated result for operations that can fail for expected reasons. A result such as ok with a validated value or rejected with a bounded reason lets callers handle both paths deliberately. Do not return nil sometimes, false elsewhere and a string error on another path unless the union is clear and every consumer handles it. For a stage preparation call, distinguish timeout, cancelled, missing asset and ready. These outcomes imply different player-facing recovery and diagnostic behavior.

Separate units in names and interfaces. A duration in seconds, an authored frame index and a normalized progress value are all numbers, but they are not interchangeable. Prefer fields such as durationSeconds and authoredFrame over a generic t. Document the reference frame rate and endpoint policy when converting authored data. Many twitchy or rushed sequences arise from a unit mismatch that ordinary numeric annotations cannot catch.

Keep immutable template configuration separate from mutable session state. An effect template describes color sequences, layer names and default timing. An activation stores owner, generation, source and expiry. If a runtime helper modifies the shared template to scale one effect, the next activation may inherit that change. A read-only convention, freeze where appropriate and explicit cloning policy can prevent this class of cross-session contamination, but they require tests and careful treatment of nested data.

## Narrow the unknown boundary

At a remote or serialized-file boundary, begin from unknown data and validate into a specific contract. Do not cast the entire incoming table through any merely to silence errors. Validate only the allowed fields, reject or explicitly ignore unknown fields, and create a fresh validated record. This also prevents retaining attacker-controlled nested structures in authoritative state. The implementation should have bounded work even for malformed input.

At an engine-instance boundary, check actual class, expected ancestry and current lifetime where those conditions matter. A Camera reference from an earlier character session may still have a valid type while belonging to the wrong owner. Types express shape and availability, while generation and session checks express time and authority. Use both rather than expecting one mechanism to solve every category of correctness.

## Migration without a broad rewrite

When a solver change reveals errors, classify them: genuine bug, missing annotation, ambiguous API usage, changed inference or possible tool defect. Preserve a small reproduction for the last case. Do not globally disable checking or add broad casts before understanding the category. Likewise, do not rewrite approved locomotion because a new solver prefers a different helper signature. A migration should preserve runtime behavior unless a separately justified defect is being repaired.

Start with small pure modules and public interfaces, then work inward. Add explicit exported types where they clarify ownership and expected results. Avoid excessively clever generic abstractions that obscure a simple effect lifecycle. The user needs reliable production behavior and understandable handoffs; a type-level puzzle is not automatically an improvement.

## Acceptance evidence

The six original modules in this pack execute under an existing Lune runtime, but no standalone static analyzer was run. Their strict directives and annotations are authoring intent, not an analyzer certificate. Before adopting in Studio, run Script Analysis under the project's actual solver and review diagnostics without hiding them. Then execute the engine adapters and their failure fixtures.

For a meaningful review, ask whether a future author can tell which data is trusted, which object owns mutation, whether a function yields and what cancellation means. Add examples of valid and invalid calls. Test boundary values and stale ownership separately from ordinary successful examples. The resulting contract should reduce accidental misuse while retaining explicit runtime checks wherever external input, engine state or asynchronous lifetime can invalidate assumptions.
''',[('New type solver release','https://devforum.roblox.com/t/general-release-luau%E2%80%99s-new-type-solver/4084991'),('Luau type introduction','https://luau.org/types/'),('Runtime boundary validation','https://create.roblox.com/docs/scripting/security/client-server-boundary')],[1,2,7,12],['08 Scripting and APIs/Development Studies/Luau architecture/Versioned schemas for shared payloads.md','08 Scripting and APIs/Development Studies/Luau architecture/INDEX.md'])

add('11 Timeline intervals keep R6 contact and VFX on one clock',r'''
## Exact equality loses short events

An authored contact cue may lie between two rendered samples. If the code asks whether current time equals the cue timestamp, the event can be missed entirely. Increasing the frame rate does not make equality a reliable event policy. Instead define how a playback interval crosses authored events, and separately define how continuous tracks are sampled. This distinction is essential when an animation, camera, particle burst and sound share a contact.

For SMASH, the goal is readable R6 motion supported by effects. The clock must not become a way to conceal poor poses or footwork. First author the actual support changes and contact in Blender, then export their timing into one reviewed schedule. VFX cannot establish a contact that the rigid limbs do not make. Preserve approved locomotion and keep gameplay consequences under the existing server authority.

## Scheduler evidence

The task-library announcement states that waits and delays resume through engine scheduling after elapsed duration; they are not exact animation-keyframe triggers. RunService documentation provides the frame events used by adapters. These sources support avoiding long chains of independent waits for a scene timeline. They do not prescribe the interval policy below, which is an original small model for cosmetic cue selection.

## Original interval contract

CueWindow collects authored cue IDs in the half-open interval previous less than cue time less than or equal to current. The left boundary is excluded so a cue selected on the previous update is not selected again merely because the next update begins at that same timestamp. The right boundary is included so an exact arrival is recognized. A forward jump can select several cues; their authored list order is preserved by the illustrative module.

The input cue list must be validated by the authoring pipeline: finite nonnegative times, unique IDs where required and deliberate order for simultaneous events. The module is not an untrusted-payload parser and does not sort arbitrary input. A cue at zero requires an explicit start event or a defined initial interval. These are contract choices that must be written down rather than left to an accidental first frame.

## Seeking, late arrival and catch-up

Backward seeking returns no cues in the supplied module. The caller must reset state and decide whether replayed cosmetic cues should fire after a seek. An editor scrubber may suppress audio and bursts while evaluating continuous transforms. A normal replay may intentionally rearm cues. Neither policy should cause server damage to be reapplied. Keep an independent authoritative action ledger for consequences.

Late network arrival creates another choice. If a client receives a scene after several decorative cues have passed, spawning all of them at once can create an unreadable flash and a performance spike. Classify cue importance and expiry. A persistent beam can be reconstructed at its current phase, an old spark can be skipped, and a required stage transition may need a fallback. CueWindow selects crossed IDs; a higher-level policy decides whether each is still useful to display.

## One time source, several outputs

Evaluate root motion, joint poses, camera, source attachments and continuous VFX parameters against the same scene time where they belong to the same authored performance. If a particle layer uses accumulated local frame deltas while the actor uses a synchronized start time, their phase relationship can drift. Document any intentionally independent simulation, such as decorative debris, and prevent it from becoming the source of truth for contact.

Treat time scaling as a composition decision. A brief localized impact accent should not slow the entire forty-five-second sequence by accident. If an authored segment changes playback rate, map all dependent outputs through the same segment-time transform or deliberately specify exceptions. Do not independently stretch the sound, beam release and camera cut until each looks acceptable in isolation; the contact must work as one event.

## R6 diagnostic application

Record the root transform, supporting foot region, target contact marker and relevant cue ID around a known twitch. First inspect the body with effects disabled and a stable camera. If the body is smooth but the flash jumps, inspect attachment sampling and cue catch-up. If both jump at the same time, inspect the exported timeline or ownership handoff. This order prevents adding extra keys or smoothing to compensate for a scheduling defect.

## Acceptance and limitations

Offline tests verify that a forward interval catches a skipped exact timestamp, boundary equality does not repeat a cue, rewind selects nothing and nonfinite times are rejected. They do not establish frame pacing, animation blending, audio timing or server synchronization. Required engine fixtures run the same short phrase at varying frame rates, with an intentional hitch, a late start, a cancellation and a replay.

Inspect complete motion at normal speed and then the known failure interval. Record whether the contact, sound and effect peak remain coherent and whether a catch-up produces unwanted simultaneous bursts. The visual acceptance criteria remain stricter than passing interval arithmetic: the audience must understand the attack, the feet must behave intentionally and the effect must originate where the body actually performs the action. This timing helper is one component of that production discipline.
''',[('Task scheduler announcement','https://devforum.roblox.com/t/task-library-now-available/1387845/1/'),('RunService API','https://create.roblox.com/docs/reference/engine/classes/RunService')],[4,6,7,9,12],['90 Research Archive/Campaigns/R6 Animation and Non-mesh VFX 2026-10-17/INDEX.md','03 VFX/Non-mesh Production/Expansion 02/Lab/Atlas integrity and temporal sampling counterexamples.md'])

add('12 Six reusable Luau helpers with explicit adoption limits',r'''
## The pack and the evidence

This folder contains six original small Luau modules and eighteen executed offline contract tests: the original fourteen plus four review regressions. The existing Lune 0.11.0 executable in the workspace ran them successfully; no installation or live Roblox change was performed. The code is intentionally independent of engine instances so important arithmetic and ownership behavior can be exercised deterministically. It is a research pack for reviewed adoption, not a replacement for the game's current architecture.

The six modules are TokenBucket, RetrySchedule, GenerationScope, RevisionBuffer, RingLog and CueWindow. Each has a narrow responsibility. Their combination is useful because a cinematic system needs bounded requests, asynchronous recovery, object ownership, reliable accounting, diagnostic evidence and coherent time. They are not presented as a complete networking library, persistence framework, camera controller or VFX runtime. Such systems require additional engine integration and domain policies.

## TokenBucket example and contract

Construct TokenBucket.new with positive capacity and a nonnegative refill rate. Call take with a trusted monotonic timestamp and positive cost. The return contains a boolean permission and remaining tokens. A bucket with capacity three and rate two accepts cost three at time zero, rejects another cost immediately and regains one token after half a second. The contract rejects nonfinite values, backwards time, and an overflowing difference between finite timestamps without advancing its clock. Positive refill overflow saturates at capacity; it cannot create a refill in a zero-rate bucket. The caller owns one bucket per trusted identity and must remove departed identities from its containing registry.

This helper does not validate a remote payload, enforce an ability cooldown or grant gameplay permission. Those are separate responsibilities. The tests cover burst capacity, fractional refill, backward time and invalid values. Before engine adoption, verify that the handler uses the server's clock and identity and does not let a client choose a cheaper operation cost.

## RetrySchedule and RevisionBuffer

RetrySchedule.delay receives attempt, base, cap and a random scalar between zero and one. It returns equal-jitter exponential delay capped at the provided ceiling. The caller owns waiting, error classification, deadline, cancellation and concurrency. For example, attempt three with base one, cap eight and random one returns four seconds. No service call is performed and no datastore success is implied.

RevisionBuffer tracks latest and durable local revisions. Call changed after a meaningful mutation, capture snapshotRevision alongside an immutable snapshot, then acknowledge the captured revision only after appropriate durable confirmation. If a newer change occurs during saving, an older acknowledgement leaves the buffer dirty. The helper does not serialize data, resolve concurrent servers or supply session locking. Its tests expose the common mistake of treating any completed write as proof that the newest state is saved.

## GenerationScope

Call replace to invalidate old work, run registered cleanups and obtain a new token. Register cleanup functions with add and guard asynchronous writes with isCurrent. Close invalidates the active generation and runs cleanup. Callbacks execute in reverse registration order and errors are returned while remaining cleanup continues. Cleanup functions must not yield or recursively replace the scope. Error reporting preserves strings and primitive values, while non-primitive values receive a type-only description without invoking custom formatting. A rejected stale registration leaves disposal responsibility with the caller.

An engine adapter can register a closure that disconnects a particular connection, clears one effect or releases one camera binding. Do not register a broad closure that destroys all effects in Workspace. The module does not own resources it was never told about, and it cannot reverse a mutation already performed by an unguarded callback. Tests cover stale rejection, cleanup order, repeated closing, primitive errors, and continued cleanup after an error object with a throwing formatter.

## RingLog and CueWindow

RingLog.new accepts record capacity and maximum bytes per string. Append bounded, redacted ASCII diagnostic rows and read an independent chronological copy. When full, the oldest row is overwritten. The illustrative truncation is byte-based and can split non-ASCII text; do not use it for arbitrary player messages. It performs no persistence or transmission. Tests verify order, truncation, empty reads and copy isolation.

CueWindow.collect selects authored cue IDs crossed during a forward playback interval. The cue list is trusted validated authoring data, not an arbitrary network table. The previous endpoint is excluded and current endpoint included. Backward seeking returns an empty list; the caller owns replay, start-at-zero, sorting, late-cue policy and any deduplication beyond contiguous intervals. Never connect its output directly to repeatable server damage. The tests establish interval behavior, not animation quality.

## Import and review procedure

The test runner uses filesystem-relative require paths supported by Lune. Roblox adoption requires ModuleScripts and engine-relative imports, with adapters appropriate to the current project. Preserve the pure functions during translation so the original test cases remain meaningful. Run Script Analysis under the actual selected Luau solver; execution here did not run a standalone type analyzer. Then add isolated Roblox fixtures for real signals, render scheduling, streamed objects, remote validation and service failures.

Review every public call for ownership, units, yielding and failure behavior. Keep the modules small enough that the next author can inspect them fully. Extend only when a real fixture requires the change, then add a test that would fail without it. Do not install this pack in the live game merely because the tests pass. The correct deliverable is a tested foundation plus clearly marked engine acceptance work, preserving approved locomotion, UI and the G-only control-denial rule.
''',[('Luau language and type contracts','https://luau.org/types/'),('Studio testing modes','https://create.roblox.com/docs/studio/testing-modes')],[1,2,7,8,10,11],['08 Scripting and APIs/Development Studies/Luau architecture/INDEX.md','10 Optimization and QA/Development Studies/Quality assurance/INDEX.md'])

# Sort by stable numeric prefix regardless of edit order.
NOTES.sort(key=lambda n:n['title'])
vault=ROOT.parents[2]
for n in NOTES:
    n['old']=[p.replace('Performance and profiling/','Performance/').replace('Testing and QA/','Quality assurance/') for p in n['old']]
    related=['[Engineering index](INDEX.md)']
    related += [f"[{NOTES[i-1]['title'][3:]}]({quote(NOTES[i-1]['title']+'.md')})" for i in n['peers']]
    related += [f"[{Path(p).stem}]({quote('../../../'+p)})" for p in n['old']]
    links='\n'.join(f'- [{label}]({url})' for label,url in n['source'])
    text=f'''---
title: {json.dumps(n['title'])}
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# {n['title']}

{n['body']}

## Sources evaluated

{links}

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Related: {' · '.join(related)}
'''
    (ROOT/(n['title']+'.md')).write_text(text,encoding='utf-8')
    prose=re.sub(r'^#+.*$','',n['body'],flags=re.M)
    n['body_words']=len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b",prose))
index='''---
title: "Engineering recipes and tested Luau contracts"
tags: [index, engineering, roblox]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Engineering recipes and tested Luau contracts

Twelve production playbooks, eleven rendered DevForum original-post studies, current primary documentation, and six original reusable Luau helpers. Eighteen offline contract cases passed under the existing Lune 0.11.0 runtime: the original fourteen and four review regressions. No Studio changes, engine tests, installation or live-service calls were made.

## Playbooks

'''
index+='\n'.join(f"- [{n['title']}]({quote(n['title']+'.md')}) — {n['body_words']} body words." for n in NOTES)
index+='''

## Code and evidence

'''
index+='\n'.join(f'- [{p.stem}]({quote("Code/"+p.name)})' for p in sorted((ROOT/'Code').glob('*.luau')))
index+='''

- [Module usage and adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md)
- [Test results](Records/luau-tests.txt)
- [Source receipts and acquisition limitations](Records/source-receipts.json)
- [Machine-readable manifest](Records/manifest.json)

Read a specific playbook and its relevant earlier notes before implementation. This collection samples engineering topics; it is not a complete archive of all DevForum posts. Source excerpts are summarized conservatively and distinguished from original production proposals. Runtime effects, networking, streaming, persistence and input behavior still require the listed engine fixtures.

Related: [Research library](../../INDEX.md) · [Luau architecture](../../../Knowledge/Development/Luau%20architecture/INDEX.md) · [Non-mesh production](../../Non-mesh%20VFX%20Production%202026-10-16/INDEX.md)
'''
(ROOT/'INDEX.md').write_text(index,encoding='utf-8')
manifest={'date':'2026-10-17','scope':'Engineering Recipes only','notes':[{k:v for k,v in n.items() if k!='body'} for n in NOTES],'substantive_notes':len(NOTES),'body_words':sum(n['body_words'] for n in NOTES),'modules':6,'offline_test_cases':18,'original_offline_test_cases':14,'review_regression_cases':4,'offline_runtime':'Lune 0.11.0','engine_tested':False,'live_changes':False,'source_review':'11 rendered original DevForum posts; not all replies or media','code_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'Code').glob('*.luau')}}
(ROOT/'Records/manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps({'notes':len(NOTES),'body_words':manifest['body_words'],'minimum_body_words':min(n['body_words'] for n in NOTES),'per_note':[(n['title'],n['body_words']) for n in NOTES]},indent=2))
