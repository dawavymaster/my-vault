"""One-time original study authoring for engineering session008."""
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parent.parent
studies={
57:('Temporary camera ownership must survive interrupted handoffs',"""
## Narrow primary evidence

The Camera reference says Scriptable prevents the default camera scripts from updating the camera, while CameraSubject cannot be set to nil. Workspace.CurrentCamera is the authoritative local camera reference; its documentation describes destructive consequences when replacing it with another camera in Workspace. These details make camera identity and restoration important, not merely the last saved CFrame. [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera), [CurrentCamera](https://create.roblox.com/docs/reference/engine/classes/Workspace#CurrentCamera).

## Original failure scenario

A cinematic temporarily controls the camera. A second cinematic, respawn transition or accessibility flow acquires control before the first finishes. The first completion callback restores its cached camera values. The newer sequence suddenly loses framing, and a stale subject can leave the camera tracking a destroyed character. A beautiful isolated preview does not reveal this overlap.

The current project already has approved movement, flying and UI behavior. Treat temporary cinematic control as an agreement with those owners. Do not replace the entire camera system from a research example. Inspect who currently controls CameraType, CameraSubject, CFrame, Focus and FOV, and which properties the sequence genuinely needs. A controller that changes one property should not indiscriminately restore every camera property.

## Ownership is stronger than value equality

Use an explicit activation identity and camera-generation identity through the existing control coordinator. A saved CFrame matching the present value does not prove ownership. Another controller might have moved the camera away and back, or intentionally chosen the same frame. Likewise, naming two activations identically does not make them the same lifetime.

A valid release must know whether its activation still owns the relevant state. If an external controller or a new character generation replaces the baseline, old releases must become harmless. Restoring a cached Humanoid pointer from before respawn is not equivalent to restoring the current gameplay camera. This is a design requirement, not a new Roblox ownership API.

## Actual offline handoff evidence

The new Python witness models a baseline and an ordered stack of active camera tickets. Releasing the older ticket while a newer ticket is active leaves the newer view unchanged. Releasing the newer ticket returns to the older one only if it still exists. Once both are gone, the baseline returns. A separate external-replacement operation invalidates all earlier tickets, preventing an old release or sample from altering the replacement.

The model also checks duplicate release, ticket identity despite repeated shot names, top-owner-only publication and copied state rather than shared mutable aliases. These are real executed tests of an invented synchronous registry. They do not manipulate Camera instances, prove compatibility with Roblox default scripts or establish that the current game's camera protocol is correct.

One camera test also enumerates ninety valid three-owner begin/release orderings at seven external-replacement positions. Its independent event-history oracle checks the expected visible owner after each step. The resulting 630 synthetic runs belong to one test method; they are bounded coverage, not hundreds of separate research tests or a proof of every engine schedule.

A production stack needs more than saved values. If an underlying cinematic resumes after being covered, evaluate its current intended phase or terminate it according to direction. Returning to a frozen historical pose can create a new jump even though the ownership test passes. The small witness deliberately does not animate or evaluate that resumed pose.

## Restore behavior, not an obsolete object

Prefer the existing handoff route for returning to gameplay. A temporary director may release its layer and let the baseline controller resume rather than writing a stale complete snapshot. Where explicit restoration is required, validate the current camera identity, live subject and property ownership immediately before applying it. Do not create replacement Camera objects simply to make a cleanup example convenient.

Handle cancellation, death, respawn, skip, menu interruption and natural completion as distinct causes sharing an idempotent release mechanism. A natural completion can advance a planned cinematic beat. A cancellation should not impersonate that success. Retain the project's approved camera and movement choices through all paths.

## Acceptance and Claude task prompt

Trace two overlapping sequences, out-of-order completion, external camera replacement, respawn and duplicate cleanup. Capture owner identity alongside the visible view. Verify that the older cleanup cannot override the newer owner and that return to gameplay uses the current character. Then review intended-speed footage for jumps during handoff. Report the offline ownership checks separately from actual destination playback; this research includes no new rendered or audio review.
""",[58,60,18]),
58:('Render-step dependencies need explicit order and bounded work',"""
## Primary scheduling boundary

BindToRenderStep is client-side, orders callbacks by integer priority and does not guarantee a stable order between equal-priority bindings. Rendering waits for render-step work to finish. Roblox's task-scheduler guidance recommends reserving this phase for work that must occur between input and rendering, such as camera movement. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService#BindToRenderStep), [Task scheduler](https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler).

## Original failure case

A camera director, recoil layer and screen-space effect each bind independently. All use the same priority because each author copied a working sample. In one run the overlay reads the final camera; in another it reads the pre-recoil camera. The effect appears to shimmer or lag despite stable animation keys. Moving every function to an earlier priority hides one case and breaks another.

Describe dependencies before choosing numbers. For a particular existing pipeline, input interpretation might feed a desired camera pose, then a director composes framing, then a permitted shake layer modifies presentation, then a projection-dependent cue reads the result. That ordering is an example to inspect, not a universal sequence for every game. A camera override can legitimately suppress or absorb a separate shake layer.

## Read ownership and write ownership

For each callback, list the state it reads and writes, the required phase, and its reason for running every render step. A projection calculation that reads the camera has a dependency even if it writes no camera property. A background catalog scan has no such dependency and should not occupy the render-critical path merely because a convenient loop exists there.

Keep the approved R6 motion owners intact. Render order is not permission to add a second Motor6D writer or to rewrite the BZ1 locomotion layer. If visible twitch comes from competing pose authors, an arbitrary priority change can make the fight deterministic while leaving the underlying ownership defect. Resolve the intended owner and destination phase first.

## Binding identity is a resource lifetime

A cleanup call unbinds by name. If activations reuse one global binding name without a coordinating owner, a late cleanup can target a newer binding. Give the current registry enough information to distinguish generations, or use unique owned names under a deliberate naming policy. Names should be stable enough for diagnosis and bounded enough to avoid endless registrations.

The offline camera and pooled-lease tests demonstrate the general stale-owner problem, but they do not call BindToRenderStep. A later isolated Studio test should count actual active bindings through the project's own instrumentation, not infer them from the number of objects still visible. A destroyed visual does not prove that its separate frame callback was removed.

## Separate a dependency fix from an optimization

Record a baseline with callback names, order, owner identities and relevant visible state. Then change only the ownership or ordering defect. If optional expensive work also needs relocation, measure that as a separate candidate. Otherwise a frame-time improvement can conceal a new one-frame visual lag, and a smoother camera can obscure unchanged CPU cost.

Use render-step delta as elapsed callback cadence, not as the duration of the callback itself. Measure the relevant code region with a suitable local clock or profiler label. Keep the capture device, visual load, camera route and concurrent effects comparable. No render cost or improvement was measured in this session.

## Failure signatures and acceptance

A dependency defect often changes when two layers are enabled together, when a shot is skipped, or when cleanup arrives late. A cost defect grows with work performed in the callback and can stall rendering regardless of correct order. They can coexist, so preserve separate evidence for both.

Acceptance requires explicit order where needed, no stale unbinding, no unrelated work added to the critical path, and stable final framing across interruption. Validate visual continuity at intended speed as well as the callback trace. A numerically ordered list alone cannot show that the chosen order looks right.

## Claude task prompt

Inspect the actual render callbacks for one cinematic. Produce a dependency table with reads, writes, owner, phase and binding lifetime. Identify equal-priority dependencies and work that does not need the render-critical phase. Propose the smallest correction, with a controlled overlap/skip test and separate timing capture. Do not change approved locomotion or claim a performance gain from callback rearrangement alone.
""",[57,59,61]),
59:('Deferred callbacks can survive visual destruction',"""
## Narrow source anchor

Roblox's deferred-event documentation distinguishes explicit connection disconnection, which drops pending handler invocations, from disconnection caused by destroying an Instance, which can leave already pending handlers to run. Instance.Destroying also changes timing with SignalBehavior; a script listening to its own destruction can miss its callback under deferred behavior. [Deferred events](https://create.roblox.com/docs/scripting/events/deferred), [Instance.Destroying](https://create.roblox.com/docs/reference/engine/classes/Instance#Destroying).

## Original failure scenario

A cutscene effect listens for a readiness or marker event. The event is queued, then the effect's visible object is destroyed during skip. Later, the queued callback creates a replacement flare, plays an impact or advances the cinematic. The developer sees that the object was destroyed and assumes the activation ended. The callback still carries enough references and intent to produce a new side effect.

This differs from a simply forgotten connection. Even correct destruction of the event source is not a universal guarantee that every already scheduled consequence disappears. Trace when the event was emitted, when its handler was resumed, when activation validity ended and when the handler attempted to act. Those are separate moments.

## Invalidate intent before disposing presentation

Give the activation a state that can be checked at the point a callback would publish an effect. Close that state before destroying visuals or releasing pooled resources. A callback that resumes after closure should recognize that its intent is no longer valid, even if its referenced object still exists.

Use explicit connection handles for owned subscriptions and disconnect them through the existing lifecycle owner. Do not assume that destroying a child visual disconnects subscriptions owned by a long-lived service or manager. A callback attached to RunService or another persistent source has a different source lifetime from the object it updates.

## Actual bounded witness

The new offline DeferredSignal model isolates the documented pending-event distinction. A queued callback disappears when its specific connection is explicitly disconnected. In a negative control, destroying the source leaves the previously queued callback to run. A guard based on an already closed activation blocks that callback's side effect. Disconnecting one listener preserves another listener's queued invocation.

These four executed tests are a small logical witness, not a full implementation of Roblox's event scheduler. The model does not reproduce all resumption points, script destruction, re-entrancy limits or ordering between engine systems. It demonstrates why disposal and intent validity require separate assertions.

A test that only checks whether the visual object exists would pass the negative control and miss the problem. The acceptance trace must inspect attempted side effects after cancellation, not merely resource counts at the moment cleanup starts.

## Place finalization where it can run

A cleanup owner should outlive the resources it manages long enough to finish its responsibilities. Do not make an object's only release path depend on a callback in a script that is itself being destroyed. The precise deployed architecture matters: an external controller can observe the activation state and release its subscriptions without relying on self-destruction behavior.

Likewise, Parent becoming nil is not always destruction. Streaming, pooling and editor actions can change ancestry for other reasons. Use the actual lifecycle contract to decide whether a departure means suspension, cancellation or permanent disposal. Do not turn a generic ancestry event into a global delete policy.

## Failure evidence and acceptance

Rehearse event queued before skip, event queued before destruction, explicit disconnect, repeated cancellation and source replacement. Confirm no old activation can publish after invalidation. Confirm a new activation is still allowed to run, since a broad global cancelled flag can incorrectly suppress all later effects.

Record connection owner, activation generation and handler decision. Avoid logging every property change in production merely to discover one race; use a bounded capture with a reproducible trigger. This session did not change SignalBehavior or inspect live connections.

## Claude task prompt

For one effect's marker/readiness callback, draw the emit, queue, invalidate, disconnect, destroy and resume timeline. Identify which operation actually prevents which consequence. Add an activation-validity check at the existing publication boundary in a proposed design, then specify a queued-before-cancel reproduction. Keep the model result separate from the still-required engine test.
""",[58,60,17]),
60:('Cleanup must continue after one disposer fails',"""
## Primary API boundary

Instance.Destroy disconnects connections on the destroyed object and destroys its children; the instance cannot be reused afterwards. RBXScriptConnection provides an explicit Disconnect operation. task.cancel prevents future thread resumption, but its documented limitations mean it is not a general-purpose reversal of already performed actions. [Instance.Destroy](https://create.roblox.com/docs/reference/engine/classes/Instance#Destroy), [Connection](https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptConnection), [task library](https://create.roblox.com/docs/reference/engine/libraries/task).

## Original production failure

An activation owns a camera layer, a render callback, two sounds, a pooled effect and a pending preparation task. Its cleanup function executes a list of releases. The first release throws because an object or API state changed. The rest never run. The visible scene looks mostly finished, but the camera binding and sound remain active.

Another implementation catches the exception and prints cleanup complete. That is also misleading: continuing cleanup is useful, but a failed resource release still needs an explicit unresolved record. Closed intent and fully reclaimed resources are different outcomes.

## Original cleanup contract

Invalidate the activation before attempting resource disposal, so callbacks cannot publish new work during teardown. Take ownership of the pending cleanup list and clear it from the active scope before running callbacks. This makes repeated close harmless and limits re-entrant cleanup from executing the same release twice.

Attempt each owned synchronous disposer independently, recording its label and failure. Reverse acquisition order is a useful default when later resources depend on earlier ones, but it is not an excuse to ignore explicit dependency requirements. If one resource requires an asynchronous shutdown, represent its completion separately instead of pretending a returned coroutine handle means it finished.

The current project already has lifecycle helpers and effect APIs. Apply this contract by inspecting their actual behavior, not by installing a replacement cleanup library or assuming every Destroy method has identical semantics.

## Executed witness and negative control

The new Python Scope fixture verifies that invalidation occurs before reverse-order disposal, one throwing disposer does not skip remaining resources, and repeated close does not run disposers twice. A resource arriving after closure is disposed immediately rather than adopted by an inactive owner. Re-entrant adoption during teardown follows the same rule.

A pooled-slot test captures an old lease in cleanup, releases that lease, reacquires the slot and then runs the old cleanup. The new generation remains owned. This adds executable evidence to the earlier pooled-lifetime discussion without claiming a real ParticleEmitter pool was exercised.

A separate negative case deliberately makes a disposer fail while its resource remains allocated. The scope becomes inactive and records an error, but the test confirms that the resource is still present. Thus success of the close control flow is not proof of complete reclamation. All callbacks in this witness are synchronous invented Python functions.

## Late preparation and task cancellation

Cancelling a waiter does not necessarily cancel shared preparation, undo an external operation, or reclaim a resource that finishes later. The resource producer and consumer need an adoption boundary: if the consumer is still valid, ownership transfers; otherwise the produced resource follows its declared release policy.

Do not destroy shared cached content simply because one cancelled consumer no longer needs it. Distinguish shared data, shared in-flight work and activation-specific presentation objects. A late result can be useful to another consumer while forbidden from reviving the cancelled activation.

Keep task handles only where they represent a specific owned lifetime. A task cancellation attempt must not replace idempotent finalization. If cancellation itself fails or races with completion, the activation-validity check still needs to protect publication.

## Acceptance and Claude task prompt

Inventory the resources owned by one cutscene activation and name each release operation. Inject one failure at each cleanup position. Require remaining independent releases to be attempted, stale leases to leave newer owners alone, and unresolved failures to remain visible in the result. Test late preparation and duplicate close. Report active intent, attempted cleanup and confirmed reclamation separately. Do not call these offline fixtures a memory benchmark or production leak fix.
""",[59,57,8]),
61:('Nested profiler spans are not additive frame costs',"""
## Narrow primary evidence

The MicroProfiler guide explains that labels below a parent represent work within that parent and that multiple threads can perform work concurrently. Custom labels delimit script regions with debug.profilebegin and debug.profileend; profileend closes the most recent label. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [debug library](https://create.roblox.com/docs/reference/engine/libraries/debug).

## Original misleading report

Claude exports a list of profiler labels, sums their durations and announces that the frame costs thirty milliseconds. The list includes an outer combat update, its query child, the query's sorting child and work on a parallel thread. The sum counts some time several times and mixes elapsed duration with aggregate thread work. The apparent bottleneck can be an accounting artifact.

Preserve hierarchy, thread, start/end times, unit and capture identity before calculating totals. A flat table of label names and durations is insufficient to reconstruct nesting or concurrency reliably. If the format omits those relationships, state that limitation rather than inventing parent links from similar names.

## Actual synthetic accounting witness

The executed fixture contains a main-thread parent from zero to ten milliseconds, a child from two to six and a grandchild from three to four. Summing inclusive durations yields fifteen. Exclusive attribution yields six for the parent, three for the child and one for the grandchild, conserving the ten milliseconds of observed main-thread work.

A worker interval from one to eight adds seven milliseconds of aggregate thread work while overlapping the main-thread interval. Aggregate thread busy time becomes seventeen, but the union of observed intervals remains ten. Neither number automatically equals displayed frame time. The fixture does not include presentation waits, unobserved gaps, other work or a real GPU capture.

A second test uses two disjoint intervals spanning zero to two and eight to ten. Their union is four, not the ten-millisecond distance between first start and last end. This matters when an incomplete trace is mistaken for a complete frame. Missing coverage must remain visible.

## Reject incompatible input instead of inventing precision

The small report function requires explicit parent identity, same-thread ancestry, finite nonnegative intervals and containment. It rejects missing parents, parent cycles, cross-thread parentage and overlapping same-thread intervals without a declared ancestor relationship. These are restrictions of its synthetic complete-span schema, not a universal validator for every profiler's asynchronous trace format.

It is not a MicroProfiler dump parser. A real import adapter must preserve the actual dump's semantics, including asynchronous events and clock domains. Do not feed arbitrary trace rows into the helper merely because their fields can be renamed start and end.

## Professional-tool comparison without API substitution

Epic's Timing Insights documentation separately investigates one slow frame and aggregates many frames. It distinguishes inclusive from exclusive duration and exposes callers, callees and invocation counts. This corroborates the accounting questions above, but its UEFN interface and capture format are not Roblox APIs. [Epic Timing Insights](https://dev.epicgames.com/documentation/fortnite/timing-insights-in-fortnite).

For an original comparison exercise, contrast one eight-millisecond invocation with eight one-millisecond invocations over an equivalent observed interval. Equal aggregate work does not imply the same optimization. The former invites examination of one expensive operation; the latter may reward eliminating redundant calls at the caller. Verify the semantic need for each invocation before reducing frequency. In a combat sequence, removing repeated projection updates can change tracking quality even when the total cost looks attractive.

Keep the selected time range and frame population attached to every aggregate. Comparing a quiet range against a contact-heavy range is not evidence that a candidate improved. This extension adds a professional interpretation reference; no Epic application or real profiler capture was operated.

## Instrument useful boundaries

Choose labels around a small number of meaningful phases: validation, candidate gathering, presentation preparation or camera composition. Keep label cardinality bounded. An operation ID belongs in a separate trace field where supported, not in thousands of unique label names that make comparison impossible.

Review early returns and error paths so a region cannot accidentally leave the intended label pairing unclear. Avoid interpreting elapsed time across an unexamined yield as CPU execution time. Measure instrumentation overhead with an appropriate controlled capture if the added work is material.

## From attribution to a decision

Find the critical path and the operation that must finish before the frame can proceed. A long worker task may matter because the main thread waits for it, or may overlap harmlessly. A short task repeated many times can dominate total work. The report needs both invocation counts and timing relationships.

After a candidate change, compare equivalent captures and preserve visual acceptance. Fewer measured milliseconds do not justify losing the opponent's telegraph, simplifying an important pose or changing approved locomotion. No real frame timings or optimization improvements were collected in this session.

## Claude task prompt

Audit a proposed performance total for double counting. Separate inclusive labels, exclusive work, per-thread busy time, observed wall-time coverage and actual frame duration. Include a nested-span and parallel-thread counterexample. Refuse unsupported conclusions from missing hierarchy or incomplete coverage. Only then propose a bounded real capture to identify the critical path.
""",[58,21,48]),
62:('Clock domains must be explicit in cinematic diagnostics',"""
## Primary clock distinctions

Roblox's os.clock returns elapsed time from an arbitrary baseline and is suitable for durations on the same computer. Workspace.GetServerTimeNow gives a smoothed client estimate of server Unix time for synchronization; its documentation recommends os.clock for higher-precision benchmarking and warns that client timing is not secure reward authority. [os.clock](https://create.roblox.com/docs/reference/engine/libraries/os#clock), [Server-time estimate](https://create.roblox.com/docs/reference/engine/classes/Workspace#GetServerTimeNow).

## Original failure case

A client records an animation marker using os.clock. The server records an accepted ability using a Unix timestamp. A report subtracts them and concludes that the animation is years late, then clamps the result to zero and declares synchronization fixed. A less obvious variant subtracts arbitrary-baseline clocks from two machines and produces a plausible but meaningless delay.

Every timestamp needs a domain, unit, origin or epoch, and sampling location. Every duration needs compatible endpoints. Preserve whether the value is local monotonic time, estimated server time, media position, simulation phase or wall-clock date. A common numeric type does not make these values interchangeable.

## Choose the clock for the question

For a local operation's elapsed duration, subtract two samples from the same suitable local monotonic clock. For a shared scheduled presentation, use the project's established server-time mapping and tolerate its uncertainty. For animation pose evaluation, use the clip's declared timebase and playback mapping. For audio position, use the relevant player's media position and speed contract.

A cinematic can legitimately use several clocks. The mistake is silently treating one as all of them. A paused cutscene may stop media progression while wall time continues. A retimed clip changes its relationship to elapsed seconds. A delayed callback executes after a scheduling boundary, not necessarily at the exact requested timestamp.

The task library documents delay as resumption on a Heartbeat after the minimum requested duration; it suggests comparing actual local clock samples to determine elapsed time. That is a scheduling contract, not a sample-accurate media clock. [task library](https://create.roblox.com/docs/reference/engine/libraries/task).

## Mapping and uncertainty

When the architecture requires mapping a local event into a shared timeline, store the mapping evidence and its validity interval. A stale offset estimate should not be used indefinitely through a long session without evaluating drift and correction policy. Do not infer a one-way network delay from a round-trip measurement without the assumptions required to separate the directions.

Keep synchronization correction separate from artistic timing. Abruptly moving the camera to compensate for a small estimated drift may look worse than a bounded smooth correction, while delaying a critical combat cue can harm fairness. The policy depends on whether the event is gameplay authority, opponent information or optional cinematic presentation.

The current work did not perform network clock measurements or capture actual drift. Any proposed tolerance is therefore a test parameter to validate, not a measured platform guarantee or an approved game setting.

## Trace fields that make errors diagnosable

Use activation identity, event identity, actor generation, local sample time, declared clock domain, mapped shared time when available, clip position, playback state and the decision taken. Keep raw values alongside derived offsets so a later audit can detect a unit or origin mistake.

Record uncertainty or unavailable data explicitly. A missing shared timestamp must not become zero, and a failed clock sample must not silently borrow the previous activation's value. Compare event order where absolute timing is unavailable, but do not turn order alone into a latency measurement.

## Acceptance and Claude task prompt

Given a cutscene timing report, classify every timestamp by domain and unit. Reject cross-domain subtraction without a documented mapping. Rehearse pause, resume, speed changes, delayed callbacks, stale synchronization and a missing sample. Distinguish measured local duration from estimated cross-client alignment and authoritative server decisions. Preserve the clip's directed rhythm while defining a falsifiable capture for any proposed synchronization correction.
""",[61,27,63]),
63:('Seek and resume need explicit cue replay policies',"""
## Narrow API anchor

For legacy Sound, TimePosition is local, changes with PlaybackSpeed and can be assigned before or during playback. Pause preserves position, Resume continues from it and Stop resets it. Loaded is an event that may already have fired, so readiness must also inspect IsLoaded. Ended does not fire for a manually stopped or looping sound. [Sound reference](https://create.roblox.com/docs/reference/engine/classes/Sound).

These facts apply to the cited legacy Sound API. They are not blanket claims about every newer audio graph object or every installed cutscene plugin.

## Original synchronization problem

A director seeks forward through a cinematic. Its event loop notices that several cue times lie between the old and new positions and plays every skipped impact, footstep and dialogue line at once. A different implementation suppresses all cues after any seek, so a resumed section remains silent. Both may pass a simple uninterrupted playback test.

Define cue policy by semantic role. A transient impact sound usually belongs to a narrow contact moment and should not be replayed long after that moment was skipped. A persistent ambience or charge loop may need to be reconstructed at the current phase. Dialogue may need a deliberate resume, restart or omission policy based on the actual player and direction. These are original design choices requiring review, not inferred engine defaults.

## Separate traversal from reconstruction

Normal forward playback crosses a timeline interval and can dispatch eligible one-shot cues once per activation. Seeking is a state transition that reconstructs the intended state at the destination. Reusing the same interval-crossing routine for both operations creates the skipped-cue burst.

Give each one-shot cue a stable identity within the activation. A small backward correction should not create another identical hit sound unless the directed policy explicitly allows replay. Starting a new take or preview pass can reset cue state under a new playback generation. Global forever-played flags are equally wrong because they suppress later legitimate activations.

For loops, compute whether the destination lies in the loop's active region and which owned playback instance should represent it. Do not accumulate another loop instance on every seek. The loop's teardown belongs to the activation even when normal Ended will never occur.

## Readiness and late arrival

If a sound is not ready at its intended contact, decide whether to omit it, use an approved fallback or begin an ongoing layer at a meaningful position. Waiting for readiness and then replaying an old impact can make a precise animation feel disconnected. A loading event should not automatically advance the cinematic or revive a cancelled sequence.

Inspect readiness before waiting for an event that may already have happened, and keep the waiting lifetime bounded by the current activation. Recheck validity before publication. A shared loaded asset may remain useful for future activations even when the original requester has ended.

## Pause is not completion

Pause, stop, natural completion, seek and cancellation should have distinct trace reasons. A paused sequence retains enough owned state to resume coherently. A stopped sequence may need to release loops and invalidate queued one-shots. A cancellation must not trigger the next successful beat just because a sound ceased playing.

Likewise, audio position is not automatically the authority for every visual event. If a soundtrack is the master clock for a trailer, document that choice and its drift/seek behavior. If the server controls an ability's gameplay phase, optional audio must follow the accepted phase rather than redefining it.

## Engineering acceptance and limits

Create a cue ledger with type, active interval, one-shot identity, seek policy, readiness policy and cleanup owner. Review uninterrupted playback, pause/resume before contact, forward seek over contact, backward correction, restart, late readiness and cancellation while a loop is active. Confirm that no skipped one-shot burst occurs and no duplicated loop survives.

This session did not play or hear audio, operate Eclipse, inspect a live cue dispatcher or test a media API. The new offline lifecycle witness supports ownership reasoning only; it does not establish audible synchronization. Audio direction and mixing remain separate review tasks.

## Claude task prompt

For one existing cutscene, classify every audio/VFX cue as a transient crossing event or reconstructible state. Specify forward/backward seek, pause, resume, restart and cancellation behavior. Preserve intended contact timing and avoid late impact replay. Produce a bounded destination test plan with visual and audible evidence, and label any untested implementation clearly.
""",[62,59,60])
}
for number,(title,body,related) in studies.items():
    name=f'EP{number} {title}'
    links=[]
    for n in related:
        path=next(ROOT.glob(f'EP{n:02d} *.md'),None)
        if path is None:
            peer_title=studies[n][0];path=ROOT/f'EP{n} {peer_title}.md'
        links.append(f'[{path.stem}]({quote(path.name)})')
    links.extend(['[Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md)','[INDEX](INDEX.md)'])
    text=f'---\ntitle: "{name}"\ndate: 2026-10-25\ntags: [smashbrain, engineering, lifecycle, session008]\nreview_state: primary-source-synthesis-with-isolated-witness\n---\n\n# {name}\n'+body.strip()+'\n\nRelated: '+', '.join(links)+'\n'
    (ROOT/f'{name}.md').write_text(text,encoding='utf-8')
print(f'Wrote {len(studies)} original studies.')

