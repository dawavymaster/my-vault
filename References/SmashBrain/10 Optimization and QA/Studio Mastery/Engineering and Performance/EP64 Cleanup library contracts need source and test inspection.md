---
title: "EP64 Cleanup library contracts need source and test inspection"
date: 2026-10-25
tags: [smashbrain, engineering, lifecycle, toolchain, session008]
review_state: pinned-primary-source-inspection-not-library-execution
---

# EP64 Cleanup library contracts need source and test inspection

## Exact inspected source

The RbxUtil Trove module was inspected at commit `31f9120fca021e3dec275b42bc7047d626962082`. Clean documents no guaranteed cleanup order. Its helper spawns function disposers, protects thread cancellation with pcall, and calls object cleanup methods directly. Clean clears its collection and resets its cleaning flag after iterating. Destroy delegates to Clean. These are source observations, not a claim about a version installed in SMASH. [Pinned Trove implementation](https://github.com/Sleitnick/RbxUtil/blob/31f9120fca021e3dec275b42bc7047d626962082/modules/trove/init.luau).

## Original integration question

A team chooses a familiar cleanup helper and assumes that returning from Destroy proves every owned resource has finished releasing. That assumption can be wrong even when the helper behaves exactly as designed. The caller may need ordered disposal, completion of yielding work, error aggregation or a permanent closed state; the library may promise a different subset.

Before adopting or changing a helper, write the needed contract. A disposable cutscene activation is different from a reusable collection that can be cleaned and filled again. A shared asset cache is different from an owned camera layer. Classify these lifetimes rather than selecting a package name and forcing every resource through it.

No package was installed or run during this study. The project's existing lifecycle implementation remains authoritative until inspected in an implementation task.

## Source-derived questions for a bounded pilot

Because function disposers use task.spawn, a yielding disposer can continue beyond the synchronous call that initiates it. Because object cleanup methods are called directly, a thrown error can interrupt the loop before its trailing reset statements. The module does not promise reverse acquisition order. These are narrow control-flow inferences to test against the pinned implementation, not measured failures in the user's game.

A pilot should distinguish function, thread, connection, instance and custom-object cleanup. Give each a declared outcome and trace whether cleanup was requested, started, failed or completed. Do not infer all object types share one timing or error contract merely because Add accepts them.

If the application needs ordered cleanup, encode the dependency deliberately through an owned composite or a supported wrapper. If it needs confirmed asynchronous completion, track that completion explicitly. Do not globally monkey-patch a library to impose a different policy without evaluating its existing consumers.

## Test names are not coverage evidence

The inspected upstream test file contains ordinary construction and cleanup cases. Its case named for refusing removal during cleanup registers a callback and checks a flag, but its test body does not call Clean before that assertion. The later shared teardown occurs after the assertion. Therefore that specific assertion does not demonstrate the named removal-during-cleanup behavior. This is a source-review finding, not an assertion that the entire upstream suite is ineffective. [Pinned tests](https://github.com/Sleitnick/RbxUtil/blob/31f9120fca021e3dec275b42bc7047d626962082/modules/trove/init.test.luau).

When reviewing evidence, locate the trigger, observation and assertion in temporal order. A test can pass because the risky callback never ran. Require a witness that the failure condition was reached before trusting the final invariant. A negative control that intentionally violates the desired policy should be detected; otherwise a green result may only reflect missing stimulus.

## Compare against the original local witness honestly

Session008's Python Scope deliberately uses a different contract: invalidate first, attempt synchronous disposers independently in reverse order, record failures and reject late adoption by immediately disposing it. Its tests demonstrate that chosen contract, not Trove compatibility. A passing Python test cannot certify the upstream Luau module or an installed version.

The comparison is useful because it makes assumptions visible. The intended production contract may match the existing helper already, or require a small activation-level adapter. It may also reveal that the application was treating a reusable cleanup collection as a permanently closed lifetime. Solve that mismatch where ownership belongs.

## Executed falsification of our own witness

To check that this lesson applies to the new research artifact, five intentionally altered copies of the original Python model were run against the same test-method identities. The variants restore an obsolete camera baseline, abort cleanup on its first error, discard late-adopted resources, misrepresent pending callbacks after destruction, or sum nested spans as elapsed time. All five were detected, with the full twenty-five-method suite reached in each run. These are five negative-control checks, not 125 additional unique tests.

The preserved variants are deliberately unsuitable implementation examples. They validate selected detector sensitivity, not the completeness of the unmodified model and not Trove's runtime behavior. The deferred-event variant specifically tests whether the model preserves its documented source contract.

## Acceptance and Claude task prompt

For the actual cleanup helper in a future authorized task, pin its bytes and inspect the relevant methods and tests. State ordering, error propagation, cancellation, yielding completion and reuse behavior. Trigger one failure in each supported resource category and prove the trigger ran. Compare the observed contract to the activation's requirements. Recommend the smallest justified adaptation, preserving existing consumers and reporting untested platform behavior explicitly.

Related: [EP60 Cleanup must continue after one disposer fails](EP60%20Cleanup%20must%20continue%20after%20one%20disposer%20fails.md), [EP59 Deferred callbacks can survive visual destruction](EP59%20Deferred%20callbacks%20can%20survive%20visual%20destruction.md), [EP56 Validation commands may execute callback setup](EP56%20Validation%20commands%20may%20execute%20callback%20setup.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)

