from pathlib import Path
import json,re,hashlib,datetime

ROOT=Path(__file__).parent
notes=[]
def add(slug,title,source_ids,body):
    notes.append(dict(slug=slug,title=title,source_ids=source_ids,body=body.strip()))

add('01 Clock domains and contact evidence','Clock domains and contact evidence',['riot-clock'],r'''
## Evidence and scope

Rick Hoskinson's **Determinism in League of Legends: Unified Clock** (Riot Games, 2017-10-10) documents failures caused by incompatible time systems and ambiguous clock APIs. The team also found that introducing pause and rewind affected dependent systems. Its historical implementation is evidence for making timing assumptions explicit, not a Roblox engine prescription. [Primary article](https://www.riotgames.com/en/news/determinism-league-legends-unified-clock).

Review mode: article text reviewed; embedded footage not watched; no SMASH runtime test. The following procedures are original SMASH production guidance.

## Original SMASH adaptation: identify every timeline

A twitchy punch can be an animation defect, a playback restart, a root correction, or two systems measuring different elapsed times. Before smoothing curves, make a small clock inventory. Record the clock used for input admission, cooldown expiry, animation playback, hit eligibility, camera cues, particle emission, and cleanup. Each row needs units, origin, pause behavior, speed scaling, and which machine owns its meaning. A variable called `time` does not answer those questions.

Use names that reveal the domain: `clipLocalSeconds`, `serverActionStart`, `renderDeltaSeconds`, and `requestSequence`. Do not subtract one machine's process-local timer from another's. A sequence number establishes ordering, not duration. A frame index is meaningful only alongside the authored frame rate and start convention. Blender frame 1 at a specified scene rate and an imported clip's time zero need an explicit mapping. Avoid silently treating a 30-frame clip as one second when its source scene was authored at another rate.

For a reference study, retain both the original source timestamp and the normalized shot-local time. Normalized time is convenient for comparison; original time is necessary to find the source again. Store the source frame rate when known, and label variable-rate or unknown-rate footage rather than inventing precision. A screenshot selected by a video player's approximate seek cannot establish a one-frame contact claim.

## Concrete diagnostic: the doubled contact

Suppose a local swing begins immediately, its confirmation arrives later, and confirmation starts the same animation again. The wrist seems to recoil before the real hit. A curve edit may make the symptom less obvious while leaving the duplicate start intact. Record input sequence, accepted action identity, animation instance identity, animation start and seek operations, phase changes, and the contact cue identity. Plot those events against one diagnostic timeline with conversion uncertainty stated.

The proposed pass requires one coherent swing presentation associated with the accepted action. Confirmation may reconcile the provisional presentation, but should not blindly replay its beginning. A rejected action needs an authored cancellation behavior. A late cosmetic cue may be skipped or reconstructed according to its own policy; it must not create a late second damage commitment.

For Blender-to-Eclipse work, create a short calibration action before the hero cutscene. Give it unmistakable poses at start, midpoint, contact, and recovery. Export, reopen or import through the actual supported path, and compare the same four moments. Log file identity and clip range. This isolates timing conversion from artistic quality without requiring a full cinematic rebuild.

## Failure signatures

- Every cue drifts progressively: inspect frame-rate conversion or speed multiplication.
- Only the first play is late: inspect loading and initialization before changing keyframes.
- A pose snaps backward on confirmation: inspect repeated starts or incompatible origins.
- Cleanup fires after a replay seek: inspect tasks tied to elapsed wall time rather than action lifetime.
- Contact agrees in a still but misses in motion: inspect the interval swept between samples, not only the chosen key.

## Acceptance checks and efficient prompting

Run the same isolated action at several render rates, with a delayed confirmation and an interrupted playback. Compare the ordered contact and cleanup events, not merely final poses. Record each observer's viewpoint. Do not claim the complete physics simulation is deterministic because the authored clip time matches.

Ask Claude: “Identify which clock owns this behavior, show the conversion into clip time, and produce a before/after trace for one affected action. Preserve the approved locomotion controller and current scoped control permissions. Do not edit animation curves until the trace distinguishes playback errors from authored motion defects.” The answer should include the smallest useful evidence packet, not the entire vault.

Related: [Diagnostic replay](02%20First%20divergence%20and%20causal%20journals.md) · [Prediction and contact](03%20Prediction%20without%20false%20contact.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
''')

add('02 First divergence and causal journals','First divergence and causal journals',['riot-determinism'],r'''
## Evidence and scope

Riot Games' **Determinism in League of Legends: Implementation** (2017-06-20) distinguishes useful gameplay determinism from reproducing every implementation detail. It describes recording external influences and warns that a random seed alone cannot repair differences in random-call ordering. [Primary article](https://www.riotgames.com/en/news/determinism-league-legends-implementation).

Review mode: relevant implementation sections and conclusion read; code examples inspected as text; no replay system implemented. This note proposes a smaller diagnostic method for SMASH, not a claim that Roblox physics can be reproduced bit-for-bit.

## Original SMASH adaptation: replay decisions before replaying worlds

Begin with a causal journal for one action. Capture a compact initial state, ordered admitted commands, externally supplied outcomes, definition version, actor generation, and the reasons for decisions. A useful first target is “why was this ability rejected?” rather than “reconstruct every collision in the match.” The former can often be replayed through a pure decision function; the latter depends on engine state that the project may neither capture nor control.

Separate four evidence levels: recorded observation, deterministic decision replay, approximate scene reconstruction, and visual reenactment. A video demonstrates what an observer saw. It does not prove what the server evaluated. A reenactment in Blender is an artistic reconstruction unless its inputs and transformations are traceable. Label these levels in both filenames and review reports so a convincing render does not become accidental evidence of correct gameplay.

The journal should include immutable move-definition identity, input sequence, authoritative action identity, current actor generation, evaluated phase, candidate target identity, policy version, admission result, and commitment result. Record bounded summaries of validation failures rather than entire untrusted payloads. Avoid collecting chat, unrelated player data, or persistent identifiers where an ephemeral diagnostic identity is sufficient.

## Concrete example: hit accepted in one run and rejected in another

Compare both runs at the earliest point where their normalized state differs. Perhaps both begin with equal distance and health, but one evaluates the contact window before a cancellation event while the other evaluates it afterward. The relevant difference is event ordering. A final health mismatch occurs later and is less useful for locating the cause.

Make ordering explicit with a monotonic journal sequence assigned by the recorder, alongside the original timestamps. When simultaneous inputs need a tie policy, record that policy rather than relying on table iteration order. Keep visual randomness in a separate stream from gameplay decisions; adding three decorative sparks should not change a later gameplay lottery. This is a design proposal requiring comparison with the actual implementation before use.

For Blender work, the analogous journal is an export receipt. Record source `.blend` identity, scene, action, frame range, rig identity, export settings, applied transforms, and the produced file hash. If two imports differ, compare the first differing stage: authored pose, evaluated pose, exported transform, imported transform, or runtime playback. Re-exporting repeatedly without those identities destroys the opportunity to isolate the first disagreement.

## Failure signatures and acceptance checks

A replay that fails only after a random branch suggests different draw order or an unrecorded outcome. A replay that fails immediately suggests incompatible definitions or initial state. A playback that agrees until respawn suggests actor identity reuse. A Blender export that changes after an unrelated edit suggests hidden scene dependencies, selection-dependent export, or an unrecorded modifier state.

Acceptance requires that the decision harness reproduces the intended subset on the recorded fixtures and clearly rejects incompatible versions. Alter one recorded input deliberately and confirm that the report points to the first affected decision. Verify that two actor generations sharing a player identity remain distinct. Record unsupported fields as gaps rather than silently replacing them with defaults. Hash matches identify bytes; they do not prove artistic quality, legitimacy, or semantic correctness.

## Claude handoff

Ask for a short causal argument: “Show the earliest divergence, the preceding common state, and the smallest input or ordering difference that explains it. State what was recorded versus reconstructed. Propose one fix and one counterexample that could disprove the fix.” This avoids spending context on hundreds of downstream symptoms. Keep the diagnostic adapter narrow and removable; it should not become a parallel gameplay engine whose behavior slowly diverges from the real one.

Related: [Clock domains](01%20Clock%20domains%20and%20contact%20evidence.md) · [Security evidence](07%20Remote%20validation%20and%20bounded%20evidence.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
''')

add('03 Prediction without false contact','Prediction without false contact',['riot-netcode'],r'''
## Evidence and scope

Matt deWet and David Straily's **Peeking into VALORANT's Netcode** (Riot Games, 2020-07-28) explains the tension between local responsiveness, server correction, buffering, and clear combat feedback. Its hit-registration discussion places limits on historical reconciliation. Those engine-specific techniques are not automatically available or appropriate in SMASH. [Primary article](https://www.riotgames.com/en/news/peeking-valorants-netcode).

Review mode: article text, design goals, buffering, divergence, and combat-resolution discussion reviewed. Embedded footage was not watched. No networking settings changed and no client/server implementation tested.

## Original SMASH adaptation: separate intention from confirmed consequence

Build a presentation contract with three meanings: the player attempted an action, the server admitted it, and a consequence was committed. A swing anticipation can communicate the attempt immediately. A strong victim reaction, damage number, or kill cue should correspond to the appropriate confirmed outcome. Do not let a dramatic camera or large flash hide uncertainty about whether contact was legal.

The implementation strategy depends on the current project networking mode. Inspect that mode and the existing locomotion ownership before considering prediction changes. In classic distributed physics, avoid pretending that a custom visual timeline supplies server-authoritative movement. In an engine-supported server-authority workflow, follow its actual input, prediction, and resimulation contracts. This note authorizes neither migration nor replacement of the approved movement system.

A predicted visual needs a stable correlation key. Associate the local input sequence with the eventual accepted action identity and the current character generation. Confirmation should reconcile that object, not create an unrelated copy. If rejection occurs, end the provisional action with a readable release and restore only resources it still owns. Never unwind a newer action because an older confirmation arrived late.

## Concrete example: an R6 punch that looks twitchy online

Review the clip offline first at normal speed with a fixed camera and no effects. If the authored shoulder and torso already reverse direction without intent, the defect is animation. If offline motion is stable but network playback snaps, compare the root and visual-body transforms separately. Check whether local prediction, replicated animation, and a procedural pose layer all write to the same joints. An interpolation constant cannot fix two simultaneous owners.

For a delayed hit confirmation, consider a restrained local swing trail followed by a server-confirmed impact cue. The exact cue design is artistic work, but the distinction prevents false contact feedback. Do not add a long pause to every punch just to wait for the network; that can damage responsiveness. Instead, define what may be shown provisionally and which irreversible cues require confirmation. Test rejected hits as carefully as accepted ones.

Historical validation, if already supported, needs an explicit bounded policy. Decide which state is sampled historically, how timestamp claims are constrained, and which current conditions still invalidate an action. Do not accept an arbitrary client timestamp as permission to damage a target in a long-past position. The tradeoff must be judged from attacker and defender views, not only the local player's most flattering recording.

## Failure signatures

- Two impact sounds for one hit: predicted and confirmed cues are not deduplicated.
- Camera snaps while body motion is smooth: camera correction has a different owner or timeline.
- Victim reacts although health is unchanged: provisional feedback is presented as confirmed damage.
- Only remote spectators see a duplicate swing: replication and explicit broadcasts may both start playback.
- Correction after respawn affects the new body: correlation omitted actor generation.

## Acceptance checks and prompting

Use an isolated two-observer scenario with normal latency, delayed confirmation, duplicate delivery, and rejection. Record the accepted action and the visible cue ledger for each observer. One accepted single-hit action must not become two consequences or two main impacts. A rejected action must leave no camera, movement, or effect ownership behind. Preserve the current scoped M1, parry, and X/C/V exceptions rather than importing a blanket control policy from an older note.

Ask Claude to produce an observer table before the patch: what the attacker sees immediately, what the defender sees on admission, what both see on confirmed contact, and what each sees on cancellation. Require evidence from both viewpoints. This is a concrete engineering review that supports animation quality without pretending netcode can supply good poses.

Related: [Clock domains](01%20Clock%20domains%20and%20contact%20evidence.md) · [Resource lifetimes](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Physics ownership](08%20Assembly%20physics%20and%20ownership%20transitions.md) · [Index](INDEX.md).
''')

add('04 Performance budgets and worst moments','Performance budgets and worst moments',['riot-128'],r'''
## Evidence and scope

Brent Randall's **VALORANT's 128-Tick Servers** (Riot Games, 2020-08-31) describes dividing performance work into measured subsystems and checking production-like conditions. It also gives examples where previously beneficial hardware choices stopped being beneficial after the workload changed. Roblox creators cannot assume access to Riot's operating-system controls or server tick configuration. [Primary article](https://www.riotgames.com/en/news/valorants-128-tick-servers).

Review mode: article performance-budget sections and production-environment conclusion read. No SMASH profiler capture collected. All budgets and scenarios below are proposals to measure, not benchmark results.

## Original SMASH adaptation: budget the moment players actually experience

The useful performance question is not whether an empty arena runs smoothly. It is whether the game remains readable and responsive during its expensive legitimate moments: several ultimates overlapping, a respawn, new assets arriving, UI feedback, and spectators looking toward the same combat area. Build a scene matrix that deliberately combines those demands without pretending every feature always reaches its maximum simultaneously.

Separate client render cost, client script cost, server decision cost, physics cost, network traffic, and memory retention. A faster server script cannot remove GPU overdraw from a full-screen transparent effect. A lower particle count may not repair a repeated expensive spatial query. Record where a capture was taken and what device or simulation it represents. A desktop Studio window is not evidence for the weakest supported phone.

Assign provisional budgets from an observed baseline and a target device tier. Label them as provisional until measured. For example, a 60-fps presentation target implies approximately 16.7 milliseconds per presented frame, but it does not grant every subsystem that entire amount or prove a server tick budget. Keep headroom for variability. Report median, slow-tail distribution, and the longest stalls with their event context; an average can conceal a visible hitch on every respawn.

## Concrete decision: preserve the telegraph while reducing optional expense

Suppose an ultimate contains a core danger boundary, an attacker silhouette, several ornamental shock rings, drifting sparks, camera shake, and background debris. If the frame fails its target, identify the dominant expense. Propose a quality ladder that preserves the danger boundary and the essential motion silhouette while scaling optional layers. Do not shorten the actual threat window as a graphics optimization, and do not remove the only cue that tells the opponent where the attack will land.

For imported Blender models, distinguish triangle count from total scene expense. Material splits, texture residency, transparency, collision representation, and repeated unique exports can matter as much as a headline polygon count. Compare the imported result with the source model using the same camera and lighting where possible. A performance simplification needs evidence that the silhouette or contact surfaces still satisfy the reference, not merely a smaller file.

Measure before and after under the same scenario and record the artifact identities. If an optimization changes both geometry and lighting, the comparison cannot isolate which change helped. Prefer one meaningful variable per experiment unless the change is intentionally a bundled production decision, in which case state that limitation.

## Failure signatures

A periodic hitch suggests recurring work or a growing queue. A one-time first-use hitch suggests initialization or loading. A cost that grows with total session history suggests retained objects or unbounded collections. A cost that grows only with visible screen coverage suggests rendering pressure. A cost that grows with actor pairs suggests a potentially quadratic interaction path. These are diagnostic hypotheses, not conclusions without a trace.

## Acceptance checks and Claude handoff

Keep a reproducible stress scene with a fixed action schedule and a record of device, quality tier, resolution, active actors, and warm/cold loading state. Verify that the important contact and danger cues remain visible in the reduced tier. Repeat only enough to distinguish normal variation from the expected change, and retain a representative capture plus summary instead of dumping every frame into the vault.

Ask Claude: “Identify the largest measured contributor, propose the smallest change, predict the specific metric that should improve, and state which visual or gameplay promise could regress.” Require the same scenario afterward. Reject claims such as optimized, mobile-ready, or AAA solely because a script was shortened. Performance is a property of the observed workload and environment.

Related: [Load scenarios](09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md) · [Resource lifetimes](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
''')

add('05 Resource leases and stale callbacks','Resource leases and stale callbacks',['roblox-improve'],r'''
## Evidence and scope

Roblox's **Improve performance** documentation identifies retained event connections and tables as memory risks, recommends explicit cleanup, and discusses pooling frequently recreated objects. These observations support auditing lifetimes; they do not establish that a particular cleanup library is installed or correct. [Official documentation](https://create.roblox.com/docs/performance-optimization/improve).

Review mode: script-memory, cleanup, and frequent-instantiation sections read. No new plugin installed, no live cleanup code run, and no memory leak claimed without a measurement. The design below is original SMASH guidance.

## Original SMASH adaptation: ownership must outlive neither action nor actor

An ability temporarily owns more than instances. It can own a camera override, input context, animation track, sound, effect object, target indicator, connection, scheduled callback, and a pending resource request. Keep those responsibilities in one action lifetime record even when the objects live in different containers. A successful finish and an interruption should both reach a well-defined release path.

Use an actor generation and an action generation to distinguish a current resource from one that merely has the same name. A callback must verify the generation immediately before applying a mutation, especially after a yield. Checking only when work starts is insufficient: the actor may die, the action may be cancelled, or a pooled effect may be reassigned while the callback waits.

Treat temporary overrides as leases. A lease has an owner, acquisition identity, intended scope, and release operation. Releasing an expired camera lease should not reset a camera now owned by a newer cutscene. Likewise, an old move must not restore a saved movement value over the approved locomotion controller's current state. Integration must use the existing ownership system where one exists; adding another independent owner would worsen the problem.

## Concrete scenario: pooled lightning with an old timer

Effect A is borrowed from a pool for a short attack. The attack cancels and A returns. A second action borrows the same object. The first action's delayed callback then disables A, cutting off the second action's lightning. This failure is possible even though the instance count stays perfectly bounded.

The proposed remedy is a borrow generation. Every callback captures the generation associated with its borrow. Before changing or returning the object, it compares that generation with the current one. A mismatch makes the callback inert. Reset the object's mutable properties before reuse, including attachments, enabled state, transparency, animation state, sound position, and custom attributes that affect behavior. Pooling without reset discipline trades allocation cost for state contamination.

The same concept applies to Blender automation jobs. A completed background render should not overwrite a newer preview with the same generic filename. Give each job a unique artifact identity, then promote the chosen result intentionally. Retain a clear link from the selected preview to the scene and settings that produced it. A stale output is an evidence problem even when no game object is involved.

## Failure signatures and measurements

Steadily increasing connection or table-entry counts suggest missing release paths. Constant instance count with intermittent visual corruption suggests pooled state or stale callbacks. A camera that resets after an unrelated action ends suggests unconditional cleanup. A defect that only occurs after several respawns suggests generation reuse or lingering subscriptions.

Measure a bounded cycle: acquire, run, cancel, release, idle. Repeat it enough to reveal a trend while distinguishing expected caches from leaks. Record owned resource counts and pending tasks, not only total memory. Garbage collection and engine caches can make total memory fluctuate, so a single higher reading is not proof of a leak. A stable total also does not prove every connection is correct.

## Acceptance checks and Claude handoff

Test normal completion, cancellation before load finishes, cancellation after contact, actor replacement, double release, and reuse before an old timer fires. A valid pass requires no mutation of the replacement owner and no abandoned resource. Cleanup should be safe to call more than once without creating a second consequence.

Ask Claude for the ownership table and one adversarial event ordering before implementation. Require that every asynchronous continuation names its validity condition. When the code uses an existing cleaner or promise library, inspect its actual semantics rather than assuming cancellation destroys all spawned work. This is targeted engineering that prevents twitchy playback and cutscene contamination while preserving current gameplay contracts.

Related: [Prediction](03%20Prediction%20without%20false%20contact.md) · [Performance](04%20Performance%20budgets%20and%20worst%20moments.md) · [Streaming](11%20Streaming%20absence%20and%20cinematic%20readiness.md) · [Index](INDEX.md).
''')

add('06 Save fencing and durable awards','Save fencing and durable awards',['roblox-data'],r'''
## Evidence and scope

Roblox's **Implement player data and purchasing systems** explains per-key request ordering, session locking, and recording a purchase before acknowledging completion. It explicitly labels its sample implementation as reference code requiring extensive testing. [Official documentation](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing).

Review mode: retries, session-locking, receipt-processing, and player-data sections read. No store, purchase, receipt, or saved player record was touched. This note is original engineering guidance for reviewing the existing system rather than installing a replacement.

## Original SMASH adaptation: model the right to write

A save is not simply a table and a retry loop. The writer must still be entitled to update that player's current session. Represent profile status explicitly: loading, active, read-only fallback, releasing, or closed. Associate active status with an ownership token and the loaded schema version. Keep a clear distinction between data displayed for temporary play and data authorized for durable storage.

When an earlier server resumes after a delay, it must not overwrite a newer session. Review ownership at the actual update boundary, not only when loading. A missing lock is not automatically evidence that an old writer is allowed to save: another session may have acquired and released ownership in the meantime. This is the failure that a fencing-style identity check is intended to prevent. The exact strategy must be evaluated against the deployed datastore wrapper before changing it.

Do not let a fallback profile silently become a valid source of truth. If loading fails, any temporary default state must carry an unsaveable status. UI messaging and purchase availability should follow that status. Hiding the error may preserve a clean screen for a moment but can create an irreversible-looking loss when defaults later overwrite real progression.

## Concrete scenario: one reward, three delivery attempts

Suppose a match reward is submitted, the storage operation may have succeeded, and the response is lost. The caller cannot safely infer failure from the missing response. Retrying the same durable operation identity should converge to one award, while a genuinely different match reward remains eligible. Define the deduplication scope and retention policy rather than using one global “already rewarded” boolean.

Keep the durable award and its processed identity in a consistency boundary that the existing storage approach can enforce. A visual celebration can be retried or suppressed separately; it must not be the source of truth for currency. A developer-product receipt has platform-specific semantics and must use the supported server callback. Do not generalize a cosmetic button's success animation into purchase proof.

When migrating schemas, preserve the ability to identify old and new fields. A rollback plan needs to consider data already written by the new version. Rolling code back while leaving an incompatible profile format can make recovery worse. Prefer additive, versioned transitions where feasible, and create an isolated migration fixture from representative synthetic records. Never test a migration against live player data merely to see whether it works.

## Failure signatures

Progress reverts after a fast rejoin: investigate stale session writes. Duplicate rewards after a retry: investigate missing durable operation identity. Data loss after a loading error: investigate saveable defaults. Failures clustered on shutdown: investigate queue depth and finalization deadlines. A migration that passes only on new profiles: investigate old-schema fixtures and absent fields.

## Acceptance checks and efficient prompting

Use a fake storage adapter with controlled outcomes: success, failure before commitment, unknown outcome after commitment, ownership change, and delayed response. Verify both safety and liveness: no unauthorized overwrite or duplicate award, and a valid new session can eventually proceed according to the chosen policy. Record which guarantees the fake adapter models and which real platform behaviors remain untested.

Ask Claude: “Show the profile state machine, durable operation identity, and behavior after an ambiguous write result. Include a fast-rejoin timeline and a rollback compatibility table. Reuse the current persistence system unless a demonstrated defect requires a focused change.” The goal is evidence that player trust survives interruption, not a larger collection of generic retry helpers.

Related: [Causal journals](02%20First%20divergence%20and%20causal%20journals.md) · [Security](07%20Remote%20validation%20and%20bounded%20evidence.md) · [Review gates](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
''')

add('07 Remote validation and bounded evidence','Remote validation and bounded evidence',['roblox-security'],r'''
## Evidence and scope

Roblox's **Securing the client-server boundary** requires contextual, structural, value, and rate validation. It treats nonfinite numbers and client-triggered instance events as relevant risks, and warns against arbitrary client-directed server mutations. [Official documentation](https://create.roblox.com/docs/scripting/security/client-server-boundary).

Review mode: remote validation, targeting, rate limiting, client-triggered instances, and client-relay sections read. No exploitation of a public game, live attack traffic, or security test was performed. The following is an original review protocol for authorized isolated development.

## Original SMASH adaptation: validate a small request, derive the consequence

The client should request a known action in a known context. The server resolves the permitted definition, actor, timing, resource state, and consequence. Prefer a compact move identifier and bounded intent fields over a caller-supplied damage amount, target list, animation path, or arbitrary instance to delete. A strict type annotation helps developers but does not validate untrusted runtime data.

Make the validator reject cheaply before expensive work. Begin with payload shape and size, permitted identifiers, finite numeric components, current actor identity, and a coarse request budget. Then evaluate contextual eligibility and any necessary geometric checks. Do not run a costly world query merely to discover that the move identifier was invalid. Avoid logging an entire malicious payload, which can turn rejection into another resource problem.

Check every component of spatial values, not only one coordinate. A Vector3 can have a valid X component and an invalid Y or Z. Reject impossible magnitudes before normalizing direction vectors; define what happens for a zero vector. Bound nested data rather than recursively traversing arbitrarily deep caller structures. The most secure accepted payload is often smaller than the broad generic interface an assistant initially proposes.

## Concrete scenario: a valid move identifier in the wrong life

An attacker sends an ability request while alive, then respawns before a delayed continuation runs. The move identifier is legitimate, the player is legitimate, and the payload types are correct. The request is still stale for the new actor. Carry the actor generation through admission, asynchronous work, and commitment. Revalidate the relevant state immediately before consequences rather than treating the first check as permanent authorization.

Now repeat the same request identity. The system needs a defined duplicate policy. A single-hit action should not gain an extra commitment because delivery was duplicated. A legitimately repeated move needs a fresh admitted action and must satisfy its normal conditions. Preserve the project's current scoped M1, parry, and X/C/V control permissions; neither a generic anti-cheat template nor an old blanket G-only note determines today's legal behavior.

Cosmetic relays need validation too. A server that simply rebroadcasts arbitrary effect requests can let one client impose camera shake, sound, or expensive particles on everyone. Resolve effects from approved definitions, select relevant recipients, and enforce a bounded frequency. This protects visual readability and client performance even when no health value is involved.

## Evidence that helps without becoming noise

Use reason codes such as unknown move, stale actor, invalid value, unavailable resource, duplicate request, or rate budget exceeded. Aggregate counts over a bounded interval. Preserve a small sample sufficient to diagnose a defect, with sensitive fields omitted. A spike in rejections can indicate a broken client version rather than malicious behavior, so do not automatically equate a validation failure with a cheating verdict.

Failure signatures include rejected traffic consuming more CPU than accepted traffic, errors only on one coordinate axis, old-character requests affecting a new spawn, repeated visual impacts without extra damage, and a feature becoming unavailable after normal rapid input. Each points toward a different boundary problem and should not be addressed with an indiscriminate global cooldown.

## Acceptance checks and Claude handoff

Build an isolated request matrix covering malformed shape, oversize values, nonfinite components, stale generations, duplicate identities, valid boundary values, and legitimate bursts. Verify both rejection and acceptance. The server should remain responsive and the correct legitimate move should still work after the rejected request.

Ask Claude to show the accepted schema, the order of checks, and a table of rejection reasons before adding code. Require a concise explanation of what the server derives independently. Security should be reviewable from the interface and evidence, rather than inferred from a function named `ValidateEverything`.

Related: [Save fencing](06%20Save%20fencing%20and%20durable%20awards.md) · [Causal journals](02%20First%20divergence%20and%20causal%20journals.md) · [Physics ownership](08%20Assembly%20physics%20and%20ownership%20transitions.md) · [Index](INDEX.md).
''')

add('08 Assembly physics and ownership transitions','Assembly physics and ownership transitions',['roblox-assemblies','roblox-ownership'],r'''
## Evidence and scope

Roblox's **Assemblies** documentation describes connected parts as a physical assembly, with impulses affecting the assembly and anchoring altering its behavior. **Network ownership** explains distributed simulation and warns that client-owned physics is not trustworthy proof of a combat hit. [Assemblies](https://create.roblox.com/docs/physics/assemblies) · [Network ownership](https://create.roblox.com/docs/physics/network-ownership).

Review mode: both documentation bodies read. No live gravity, ownership, collision, or locomotion settings changed. The following examples are original proposed fixtures, not measured SMASH results.

## Original SMASH adaptation: write the physical promise first

A move's visual force and its gameplay displacement are separate decisions. A heavy-looking strike can use torso compression, recoil, sound, and ground-aligned effects without granting permission to launch an opponent. Start by identifying the authorized mechanic, target, duration, and recovery behavior. Consult the current scoped control permissions; older notes with blanket G-only wording are not sufficient authority for a new implementation.

For any permitted physical movement, record which assembly is affected, its current mass, root, anchored state, collision policy, and network owner. Inspect the complete connected mechanism rather than the visible part alone. A decorative attachment can unexpectedly change mass or collision. An imported weapon may appear harmless while becoming part of the character's physical assembly. Diagnose that before compensating with a stronger impulse.

Use a unit contract. State whether a quantity is position, velocity, acceleration, impulse, or duration, and which coordinate frame it uses. For an ideal instantaneous change, the conceptual relationship is impulse equals mass times velocity change. That is a starting model, not a guarantee of the observed trajectory in a colliding humanoid simulation. Existing velocity, gravity, constraints, controller forces, and contacts all affect the result.

## Concrete fixture: the same authorized self-motion on two rigs

Create an isolated synthetic rig pair with different attached prop masses, then apply the same authored self-motion intent through the proposed implementation. Record desired and observed displacement, velocity, ground contact, and recovery. If one travels farther, determine whether the design wants equal velocity change, equal impulse, or equal visible distance. Those are different contracts, and tuning one constant cannot satisfy all three automatically.

For a gravity study, compare an uncluttered reference trajectory with a grounded scenario and a collision scenario. Record the gravity actually configured in the test rather than assuming a terrestrial value. Do not change global gravity to make one cinematic look good; a local presentation or an explicitly owned permitted motion may be the appropriate design. Keep R6 limbs rigid and do not invent knee bending as a physics solution to poor foot placement.

Ownership transitions need a deliberate restore policy. Anchoring and unanchoring can affect ownership behavior, so restoring only a transform is not a complete cleanup plan. Decide whether the prior owner remains valid and whether automatic ownership should resume. A departed player is not a valid long-term owner. Test the transition from both the acting client's view and an observer's view.

## Failure signatures

Different movement with different cosmetics suggests assembly mass or collision changes. A stable server view with a jittery local view suggests ownership or correction behavior. An object that remains frozen after a move suggests an unreleased anchor or constraint. A target damaged without server-observed contact suggests excessive trust in a client-owned touch signal. A foot sliding only while the root is moving suggests an animation/controller mismatch rather than a missing force.

## Acceptance checks and prompting

Require an assembly inspection record, a before/after ownership record, and the current motion contract. Test cancellation, actor replacement, contact with geometry, and restoration after an interrupted action. Verify that decorative VFX do not unexpectedly collide, query as hit candidates, or become authoritative physical evidence.

Ask Claude: “Explain the units and reference frame of every motion quantity, identify the assembly and owner, and show how cancellation restores the current legitimate controller. Distinguish observed physics from the artistic motion of a presentation proxy.” This makes a physics change reviewable while retaining the approved locomotion and the legal move behavior.

Related: [Prediction](03%20Prediction%20without%20false%20contact.md) · [Resource leases](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Remote validation](07%20Remote%20validation%20and%20bounded%20evidence.md) · [Index](INDEX.md).
''')

add('09 Scenario load tests and trustworthy gates','Scenario load tests and trustworthy gates',['riot-load','riot-bvs'],r'''
## Evidence and scope

Keith Gunning's **Scalability and Load Testing for VALORANT** (Riot Games, 2020-12-15) separates platform-load simulation from game-server simulation and organizes virtual users around realistic scenarios. Jim Merrill's **Automated Testing for League of Legends** (Riot Games, 2016-02-26) describes conditional waits and a staging process for test reliability. [Load-testing article](https://www.riotgames.com/en/news/scalability-and-load-testing-valorant) · [Automated-testing article](https://www.riotgames.com/en/news/automated-testing-league-legends).

Review mode: both article bodies read. No test farm, paid load service, public traffic generator, or live test was created. The scenarios below are original SMASH proposals.

## Original SMASH adaptation: test a journey, not random noise

A random ability spammer can reveal some crashes, but it does not reproduce the important sequence of joining, selecting a character, loading assets, entering combat, dying, respawning, and receiving rewards. Define a small set of legitimate player journeys and their expected outcomes. Keep abuse testing separate so its traffic distribution does not masquerade as normal demand.

Distinguish three test layers. Pure decision tests exercise small deterministic logic without a world. Integration scenarios exercise real components and event ordering. Visual reviews judge silhouette, rhythm, contact, camera, and clarity. Passing one layer does not substitute for the others. A scripted test can prove that an animation started, but cannot by itself prove that the animation looks grounded or matches the reference.

For every scenario, define setup, action sequence, expected state, timeout, cleanup, and evidence capture. A conditional wait should name the condition being observed. A timeout is a diagnostic boundary, not an instruction to declare success after enough seconds. If a fixture cannot establish its setup, report setup failure distinctly from a failed gameplay assertion.

## Concrete scenario pack

The first proposed journey is a cold join followed by a single short ability and a clean exit. The second is repeated legal combat across several respawns, looking for stale actors and resource growth. The third joins during an existing cinematic and verifies that the newcomer receives a coherent current presentation rather than every past cue. The fourth combines overlapping effects with UI and a respawn to expose realistic peak contention.

A separate persistence fixture should simulate ambiguous write outcomes without making real purchases. A separate invalid-request fixture should prove bounded rejection cost. These scenarios share a report format but should not all require launching a full multiplayer place. Keeping their scope small makes failures faster to interpret and cheaper for Claude to review.

For Blender work, use a corresponding artifact journey: open the saved scene, resolve the intended action, evaluate the reference frames, export the named selection, reopen or import the output, and compare the resulting contact sheet. A successful export process is only one stage. Missing textures, changed axes, clipped camera framing, or a different active action can still make the delivered result wrong.

## A trustworthy gate must earn its authority

New tests should initially report without blocking unrelated work until their own reliability is understood. When a test fails intermittently, classify the cause as a product defect, test defect, environmental problem, or unresolved. Do not quietly rerun until green and erase the first failure. Also do not leave a known noisy test as a permanent gate that teaches everyone to ignore the suite.

Attach every result to a candidate identity and test version. A pass from yesterday's export does not validate today's modified rig. Record skipped tests as skipped and unsupported environments as untested. The gate should express a specific promise, such as no stale camera owner after interruption, rather than an unmeasurable label such as professional quality achieved.

## Acceptance checks and Claude handoff

Demonstrate that a deliberate small defect causes the relevant fixture to fail with a useful reason, then restore the fixture. This checks that the test is actually sensitive to its intended failure. Verify teardown after a failed assertion so one scenario cannot contaminate the next. Keep a compact failure packet containing build identity, scenario, first failed expectation, relevant trace, and representative visual evidence.

Ask Claude to choose the smallest scenario that could disprove its change, then explain what remains outside that scenario. This keeps usage focused while preserving engineering honesty. The strongest test report is specific enough for another developer to reproduce without reconstructing a long conversation.

Related: [Performance](04%20Performance%20budgets%20and%20worst%20moments.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Save fencing](06%20Save%20fencing%20and%20durable%20awards.md) · [Index](INDEX.md).
''')

add('10 Blender artifact identity and review gates','Blender artifact identity and review gates',['riot-pipeline'],r'''
## Evidence and scope

Guy Kisel's **Running an Automated Test Pipeline for the League Client Update** (Riot Games, 2016-10-25) describes testing a candidate component against a known-good manifest, progressively broader checks, and keeping tests close to the feature they cover. Its tooling is historical and specific to that client. [Primary article](https://www.riotgames.com/en/news/running-automated-test-pipeline-league-client-update).

Review mode: article body read. This note adapts the candidate-identity principle to SMASH's Blender and Roblox content workflow. No Blender scene, export, importer, Eclipse animation, or live game was changed or tested in this study.

## Original SMASH adaptation: a preview must identify what it proves

A beautiful screenshot is weak production evidence if nobody can identify the scene, action, camera, frame, materials, and export that produced it. Create a compact artifact receipt for each candidate. Include a stable candidate ID, source file hash, relevant application version, scene and action names, frame range and rate, rig identity, reference IDs, output files, and review status. Include export options and any preprocessing that changes transforms or topology.

Do not treat “latest” as an identity. A preview can remain on disk after the source changes, or a render can finish after a newer request has already started. Keep versioned outputs and explicitly select the candidate under review. The receipt should point to the chosen output, and the review should point back to the receipt. This creates a short evidence chain that Claude can retrieve without reading every failed experiment.

Record what the reference comparison controls. If the reference is perspective artwork and the model is an orthographic turntable, explain that the comparison tests silhouette or proportions rather than pixel equality. Match camera angle, pose, crop, and lighting when making a stronger similarity claim. Mark obscured or unseen surfaces as design inference; they cannot honestly be described as exact reconstruction.

## Concrete gate sequence for a hero prop and animation

First, check source integrity: the file opens, the intended objects and action exist, and dependencies resolve. Second, check authored shape: compare front, side, and three-quarter silhouettes, prominent landmarks, and scale against selected references. Third, check motion: review contact, support changes, arcs, anticipation, recovery, and the effect of the real R6 joint structure. Fourth, check export/import parity: compare the delivered result with the authored candidate at the same key moments.

Finally, review runtime integration separately for authority, cancellation, performance, and the approved movement system. Do not let a Blender render imply those runtime checks passed. Conversely, a technically valid import does not establish that the design resembles the reference or that its animation feels good. These are different gates with different evidence.

For an R6 punch, require a normal-speed clip with no camera shake or VFX, a fixed-camera contact sheet, and a short explanation of planted versus moving support. If the animation is twitchy, compare consecutive evaluated poses around the first unwanted reversal. More keyframes are not automatically an improvement. Make the next revision answer one specific observed defect, such as a premature root rise or an unexplained shoulder reversal.

## Failure signatures and rollback

An accepted screenshot with a mismatched file hash indicates stale evidence. A correct source and incorrect import indicate a pipeline transformation problem. A correct import and unstable runtime indicate integration or playback ownership. A model that resembles one view but fails others indicates overfitting to a single projection. A reviewer who cannot reproduce the view lacks enough receipt information.

Retain the last accepted candidate and its receipt before promoting a replacement. Rollback should restore a compatible set of model, textures, action, and definitions, not only one file from that set. If a later candidate changes interfaces or data formats, document the compatibility boundary. This is a reversible workflow proposal, not permission to publish or overwrite approved assets.

## Claude handoff with lower context cost

Ask Claude for the current receipt, the three strongest relevant references, the current defect list, and the next review gate. Require an explicit comparison: observed defect, proposed change, evidence that would confirm it, and possible regression. Load broad research only when the defect needs it. The vault is a retrieval system supporting skilled work; it does not automatically retrain a model or guarantee expert output.

Related: [Causal journals](02%20First%20divergence%20and%20causal%20journals.md) · [Clock domains](01%20Clock%20domains%20and%20contact%20evidence.md) · [Test gates](09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md) · [Index](INDEX.md).
''')

add('11 Streaming absence and cinematic readiness','Streaming absence and cinematic readiness',['roblox-streaming'],r'''
## Evidence and scope

Roblox's **Instance streaming** documentation distinguishes a streamed-out instance from a destroyed one, explains model streaming modes, and notes the cost of extra replication foci. It also states that client physics simulation is limited to streamed areas. [Official documentation](https://create.roblox.com/docs/workspace/streaming).

Review mode: technical behavior, model controls, replication focus, and debugging sections read. Current API availability must still be checked in the target Studio version before implementation. No streaming settings or live camera were modified.

## Original SMASH adaptation: absence is a state, not an outcome

A client that cannot currently see an actor or stage object does not know that it died, despawned permanently, or stopped participating in an action. Keep authoritative entity state separate from the local representation. A cinematic controller should be able to say “the action exists, but this representation is not ready” without manufacturing a new gameplay result.

Use stable entity and action identities, then bind available local instances to those identities. A reappearing representation must not replay every old one-shot cue. Persistent cues, such as a still-active beam, may need reconstruction from current action phase. Expired cues, such as an opening spark, should remain expired. The correct policy depends on the effect and must be authored rather than inferred from whichever instance arrived last.

Do not solve every missing reference with an unbounded wait. A camera waiting forever for a prop can strand the player. Define readiness criteria, a bounded wait, cancellation, and a fallback composition. A fallback should preserve gameplay information and return control safely; it should not grant damage or move participants simply because a decorative set is unavailable.

## Concrete scenario: camera cut to a distant finishing shot

Suppose an authored camera moves to a distant stage while the player remains elsewhere. Before the cut, identify which content is essential: the attacker representation, victim representation if allowed, contact surface, and a small set of composition anchors. Decorative skyline detail is a different tier. Determine whether the current project's streaming approach can make the essentials available within the expected preparation window.

If a temporary additional focus is appropriate and supported, give it an owner and lifetime. Remove it when the shot ends or cancels. Do not leave a focus behind after every ultimate, since that can accumulate a cost unrelated to what the player currently sees. A focus request is not itself proof that all desired assets have arrived; the controller still needs observable readiness conditions.

If essentials are late, prefer a closer fallback shot using already available content. For a competitive action, do not delay the authoritative threat until a low-memory client finishes loading decoration. Design the presentation to follow the actual gameplay state and clearly record any intentionally skipped cosmetic beat. This is one reason cinematic direction must include recovery and fallback behavior, not only the ideal camera path.

## Failure signatures

A cutscene works near spawn but fails at a distant location: inspect content availability and focus. A beam disconnects after leaving and returning: inspect rebinding and persistent-cue reconstruction. An opening flash repeats each time an actor streams in: inspect cue identity and phase. Memory grows after repeated ultimates: inspect retained focus owners and references. A missing prop causes permanent input lock: inspect unbounded readiness waits and cancellation.

## Acceptance checks

Test early entry, late entry, temporary absence, actor replacement, cancellation while waiting, and a low-detail fallback. Capture the action's authoritative phase alongside local readiness. Verify that visual reconstruction creates no second damage event and that cleanup releases only resources owned by the current action. Record both the successful ideal shot and at least one constrained fallback.

For Blender-authored sets, classify exported pieces by cinematic necessity and visibility rather than making one enormous inseparable object by default. The actual import and streaming structure must be verified after delivery. A complete source scene does not prove that every client has the same scene at the moment the camera cuts.

## Claude handoff

Ask: “List the essential shot dependencies, how their availability is observed, the maximum preparation policy, and the exact fallback if they are missing. Show how a late observer reconstructs the current phase without replaying expired cues.” Preserve the accepted UI style and locomotion behavior during all exits. This turns loading uncertainty into a directed production decision rather than a random cinematic bug.

Related: [Resource leases](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Performance](04%20Performance%20budgets%20and%20worst%20moments.md) · [Prediction](03%20Prediction%20without%20false%20contact.md) · [Index](INDEX.md).
''')

add('12 Accessibility as an input contract','Accessibility as an input contract',['xag107'],r'''
## Evidence and scope

Microsoft's **Xbox Accessibility Guideline 107: Input** discusses action remapping, alternatives to prolonged or repeated inputs, digital navigation, and keeping prompts consistent with remapped controls. It distinguishes essential immediate gameplay input from ordinary interface activation. [Primary guideline](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107).

Review mode: goal, background, implementation, and mobile-input sections read. Embedded examples were not played. This study applies the principles to SMASH without claiming a formal accessibility audit or changing competitive rules.

## Original SMASH adaptation: bind meaning before physical buttons

Separate semantic actions from device inputs. The action is primary attack, ability slot, confirm, cancel, or open settings; the keyboard key or controller button is one binding. The same semantic identity should drive input handling, UI prompts, tutorial text, and test scenarios. Otherwise a remap may change gameplay while leaving the instructions wrong, or update a label while the old key still activates the action.

Keep input contexts explicit. A confirmation in the character menu should not also trigger an attack behind the menu. A cutscene cancellation or settings interaction must not leak through to a newly restored combat context in the same input event. Define what happens when focus changes while a button is held, when the device disconnects, and when the actor respawns. Release stale held state deliberately.

Preserve the approved Theme089/Inked Steel visual direction. Accessibility improvements can live within that style: clearer focus indication, readable state labels, consistent selected states, and alternatives to information conveyed only by animation or color. This note does not authorize a broad UI redesign or a change to the current controls without the appropriate implementation task.

## Concrete scenario: one held input crosses three states

A player holds a control during combat, opens a menu, and returns after a respawn. A poorly scoped system may continue the old action, queue a surprise ability, or require another press to clear an invisible held state. The proposed contract associates the held state with the input context and actor generation. Context transition explicitly cancels or transfers only the states that the design permits.

Offer accessible alternatives where they do not secretly alter competitive semantics. A hold-to-toggle option needs a clear state indicator and a reliable cancel path. It should not bypass cooldowns, automate targeting, or grant an unapproved combo. If a proposed option affects competitive timing, document that design tradeoff for review rather than hiding it as an implementation detail. Menu navigation and settings access can often be improved independently of combat balance.

For touch controls, test simultaneous movement and an ability without assuming a large hand or a particular device shape. Check whether the important camera and threat area remain visible. Scale and placement options need bounds that keep controls reachable and provide an easy reset. A screenshot of a comfortable desktop layout is not evidence that a phone layout is usable.

## Cutscene and animation implications

Optional camera shake, flashes, and decorative motion should not be the sole channel for essential gameplay information. When a reduced-motion presentation is offered, preserve contact timing, danger boundaries, and recovery information through other readable cues. Do not simply remove the entire cinematic layer and leave an unexplained period of lost control. If the action remains interactive, its input and cancellation prompts must remain understandable.

Review animation quality from a fixed camera as well as the directed shot. This helps distinguish genuine body readability from camera motion doing all the explanatory work. The accessibility review and the animation critique support one another, but neither replaces the other: a readable pose can still be mechanically inaccessible, and an operable control can still trigger poor motion.

## Acceptance checks and Claude handoff

Test the complete journey with each supported input family: launch into the experience, navigate settings, choose a character, act, recover, and exit the menu. Include remapping, focus loss, held-input transitions, and device switching. Verify every displayed prompt after rebinding. Record which platforms were actually exercised; unsupported or unavailable devices remain gaps.

Ask Claude for a semantic action map, a context-transition table, and one end-to-end input journey before editing controls. Require that it explain how an alternative preserves the intended game rule. This produces a useful engineering artifact and avoids assuming that a generic statement such as accessible UI proves actual playability.

Related: [Test gates](09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md) · [Streaming readiness](11%20Streaming%20absence%20and%20cinematic%20readiness.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
''')

sources=[
 {'id':'riot-clock','title':'Determinism in League of Legends: Unified Clock','url':'https://www.riotgames.com/en/news/determinism-league-legends-unified-clock','publisher':'Riot Games','author':'Rick Hoskinson','published':'2017-10-10','review_mode':'article body text reviewed','review_scope':'clock domains, clock API design, synchronization, rollout and dependent systems'},
 {'id':'riot-determinism','title':'Determinism in League of Legends: Implementation','url':'https://www.riotgames.com/en/news/determinism-league-legends-implementation','publisher':'Riot Games','author':None,'published':'2017-06-20','review_mode':'relevant article sections reviewed','review_scope':'gameplay determinism, recorded inputs, time, random ordering, startup state, asynchronous processing, nondeterministic state and conclusion'},
 {'id':'riot-netcode','title':"Peeking into VALORANT's Netcode",'url':'https://www.riotgames.com/en/news/peeking-valorants-netcode','publisher':'Riot Games','author':'Matt deWet and David Straily','published':'2020-07-28','review_mode':'relevant article sections reviewed','review_scope':'design goals, buffering, prediction, correction, combat resolution and client-side diagnostics'},
 {'id':'riot-128','title':"VALORANT's 128-Tick Servers",'url':'https://www.riotgames.com/en/news/valorants-128-tick-servers','publisher':'Riot Games','author':'Brent Randall','published':'2020-08-31','review_mode':'relevant article sections reviewed','review_scope':'subsystem budgets, instrumentation, workload changes, production environment and conclusion'},
 {'id':'roblox-improve','title':'Improve performance','url':'https://create.roblox.com/docs/performance-optimization/improve','publisher':'Roblox','author':None,'published':None,'review_mode':'relevant documentation sections reviewed','review_scope':'script computation, memory, connection cleanup, physics and frequent model instantiation'},
 {'id':'roblox-data','title':'Implement player data and purchasing systems','url':'https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing','publisher':'Roblox','author':None,'published':None,'review_mode':'documentation body reviewed','review_scope':'retry ordering, session locking, purchase processing, player data lifecycle and sample-code limitation'},
 {'id':'roblox-security','title':'Securing the client-server boundary','url':'https://create.roblox.com/docs/scripting/security/client-server-boundary','publisher':'Roblox','author':None,'published':None,'review_mode':'documentation body reviewed','review_scope':'validation, targeting, rate limiting, client-triggered instances, relays and persistence boundary'},
 {'id':'roblox-assemblies','title':'Assemblies','url':'https://create.roblox.com/docs/physics/assemblies','publisher':'Roblox','author':None,'published':None,'review_mode':'documentation body reviewed','review_scope':'assembly properties, root and anchoring behavior'},
 {'id':'roblox-ownership','title':'Network ownership','url':'https://create.roblox.com/docs/physics/network-ownership','publisher':'Roblox','author':None,'published':None,'review_mode':'documentation body reviewed','review_scope':'ownership assignment, assemblies, visualization and security concerns'},
 {'id':'riot-load','title':'Scalability and Load Testing for VALORANT','url':'https://www.riotgames.com/en/news/scalability-and-load-testing-valorant','publisher':'Riot Games','author':'Keith Gunning','published':'2020-12-15','review_mode':'article body reviewed','review_scope':'platform separation, simulated users, scenarios, player pools, monitoring and scaling lessons'},
 {'id':'riot-bvs','title':'Automated Testing for League of Legends','url':'https://www.riotgames.com/en/news/automated-testing-league-legends','publisher':'Riot Games','author':'Jim Merrill','published':'2016-02-26','review_mode':'article body reviewed','review_scope':'BVS architecture, conditional waits, test staging and functional verification'},
 {'id':'riot-pipeline','title':'Running an Automated Test Pipeline for the League Client Update','url':'https://www.riotgames.com/en/news/running-automated-test-pipeline-league-client-update','publisher':'Riot Games','author':'Guy Kisel','published':'2016-10-25','review_mode':'article body reviewed','review_scope':'test ownership, reliability staging, known-good manifests, staged gates and reproducible environments'},
 {'id':'roblox-streaming','title':'Instance streaming','url':'https://create.roblox.com/docs/workspace/streaming','publisher':'Roblox','author':None,'published':None,'review_mode':'documentation body reviewed','review_scope':'stream-in/out semantics, assemblies, foci, model modes and debugging'},
 {'id':'xag107','title':'Xbox Accessibility Guideline 107: Input','url':'https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107','publisher':'Microsoft','author':None,'published':None,'review_mode':'relevant guideline sections reviewed','review_scope':'goal, background, input implementation and mobile-input guidance'}
]

for s in sources:
    s.update(accessed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),embedded_video_reviewed=False,audio_reviewed=False,implementation_tested=False)

from urllib.parse import quote,unquote
metadata=[]
for n in notes:
    front='---\ntitle: '+json.dumps(n['title'])+'\ntags: [studio-practice, engineering, reliability, original-synthesis]\ndate: 2026-10-24\nstatus: researched-production-guidance\nimplementation: false\n---\n\n'
    content=front+'# '+n['title']+'\n\n'+n['body']+'\n'
    name=n['slug']+'.md'
    (ROOT/name).write_text(content,encoding='utf-8')
    words=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",n['body']))
    metadata.append(dict(file=name,title=n['title'],body_words=words,sha256=hashlib.sha256((ROOT/name).read_bytes()).hexdigest(),source_ids=n['source_ids'],evidence='primary-source text review plus original production guidance',runtime_tested=False))

index='''---
title: Engineering and Reliability - Studio Practice Expansion
tags: [studio-practice, engineering, reliability, index]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Engineering and Reliability

Twelve original studies connect professional studio engineering practices to SMASH's concrete failures: twitchy playback, false contact, stale callbacks, weak evidence, unreliable saves, and confusing cutscene recovery. The set extends the existing broad engineering playbook with narrow diagnostic scenarios and acceptance checks.

The research reads 14 primary technical articles or documentation pages. It includes no newly downloaded video, continuous footage review, audio review, or live implementation. Proposed tests remain unexecuted. Historical Riot engine decisions are explicitly separated from Roblox adaptation. No model training or expert-level performance is claimed.

## Current project boundaries

Use current owner preferences and actual code when implementing. The 2026-10-21 owner decision replaces the older Loco190 default with the purchased BZ1 Studios Movement Animation Pack; stylistic heroes rebase on it and flying characters remain unchanged. Preserve Theme089/Inked Steel. Respect the newer scoped M1, parry, and X/C/V control decisions rather than applying stale blanket G-only wording from older notes. R6 limbs remain rigid. Eclipse Animator and VFX Forge remain the named authoring tools; these studies do not install or configure them. E-RIDE is outside this track.

## Reading routes

- For twitchy animation: read clock domains, prediction, resource lifetimes, then artifact review gates. Establish whether the defect is authored motion, export transformation, or runtime ownership before editing curves.
- For a new ability: read validation, physics, and the focused load-test journey. Require current control permissions and observable cancellation behavior.
- For a Blender deliverable: read artifact identity and first-divergence diagnosis. A render, an export, an import, and a runtime test establish different facts.
- For release confidence: read persistence, streaming, performance, and accessibility. Preserve evidence of what was tested and what remains unavailable.

## Studies

'''
for n in metadata:
    index+=f"- [{n['title']}]({quote(n['file'])}) — {n['body_words']} body words.\n"
index+='''
## Source and validation records

The local `source_registry.json` records exact URLs, authors and dates when visible, review scope, and the absence of video/runtime review. `manifest.json` records study identities and hashes. `validation.json` records local link and metadata checks; it does not claim that proposed engineering fixtures ran.

Related: [Existing engineering playbook](../../../Knowledge/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) · [Owner preferences](../../../Rules/Owner%20preferences.md) · [Movement pack 322](../../../Knowledge/Development/Animation%20and%20rigging/Movement%20pack%20322.md).
'''
(ROOT/'INDEX.md').write_text(index,encoding='utf-8')
(ROOT/'source_registry.json').write_text(json.dumps(sources,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
manifest=dict(track='Engineering and Reliability',date='2026-10-24',study_count=len(notes),study_body_words=sum(n['body_words'] for n in metadata),primary_sources=len(sources),new_videos=0,new_images=0,implementation_tested=False,studies=metadata,limitations=['No live-game or Blender implementation tests','No continuous video or audio review','No claim of doubling the full vault','No claim of permanent model training','Primary sources concentrated in Riot, Roblox and Microsoft; other studios not claimed'],source_registry='source_registry.json')
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
broken=[]
for path in ROOT.glob('*.md'):
    txt=path.read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)]+)\)',txt):
        if target.startswith(('https://','http://','#')):continue
        resolved=(path.parent/unquote(target.split('#')[0])).resolve()
        if not resolved.exists():broken.append(dict(file=path.name,target=target))
source_ids={s['id'] for s in sources}
frontmatter_checks=[]
for n in metadata:
    text=(ROOT/n['file']).read_text(encoding='utf-8')
    fields=text.split('---',2)[1] if text.startswith('---\n') else ''
    frontmatter_checks.append(all(re.search(r'^'+key+r':',fields,re.M) for key in ['title','tags','date','status','implementation']))
validation=dict(validated_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),markdown_files=len(list(ROOT.glob('*.md'))),studies_have_frontmatter=all(frontmatter_checks),studies_reachable_from_index=all(quote(n['file']) in index for n in metadata),source_ids_valid=all(set(n['source_ids'])<=source_ids for n in metadata),study_hashes_match=all(hashlib.sha256((ROOT/n['file']).read_bytes()).hexdigest()==n['sha256'] for n in metadata),broken_local_links=broken,study_word_range=[min(n['body_words'] for n in metadata),max(n['body_words'] for n in metadata)],runtime_tests_performed=False)
(ROOT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'manifest':{k:v for k,v in manifest.items() if k!='studies'},'validation':validation,'word_counts':[(n['file'],n['body_words']) for n in metadata]},indent=2))
