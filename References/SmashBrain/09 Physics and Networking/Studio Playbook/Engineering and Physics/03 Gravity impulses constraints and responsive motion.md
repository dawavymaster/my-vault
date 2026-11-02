---
title: Gravity impulses constraints and responsive motion
tags: [studio-playbook, physics, gravity, movement, r6, engineering]
date: 2026-10-17
status: researched-decision-guidance
implementation: false
---

# Gravity impulses constraints and responsive motion

## Choose what the motion is supposed to control

Start with a motion contract: initial velocity change, sustained acceleration, maintained velocity, orientation or purely visual displacement. These are different problems. An impulse fits a one-time momentum change. Continuous force fits acceleration over time. A velocity constraint fits maintaining a requested velocity subject to its configured force capability. A visual arc can be drawn independently when no physical movement is needed. Avoid selecting a constraint because a tutorial happened to use it.

For SMASH, apply the G-only permission gate before any proposed force on another actor. An impulse, a moving collision box or a constraint can deny control without setting a variable named stunned. Ordinary damage effects must not create unauthorized physical displacement or trapping. Preserve the separate, specifically approved short-tail punch slowdown; it does not authorize adding physical knockback or sustained denial. Self-movement also needs the approved locomotion owner's contract. This guide supplies calculations and decision tests; it does not authorize altering current movement.

## Keep units explicit

Use native quantities consistently: position in studs, velocity in studs per second, acceleration in studs per second squared, mass in Roblox mass units, force in mass-units times studs per second squared, and impulse in mass-units times studs per second. Roblox documents standard conversions of one stud to 0.28 meters and one mass unit to 21.952 kilograms, while explaining that the engine does not internally perform unit conversion for a creator's chosen interpretation. [Roblox units](https://create.roblox.com/docs/physics/units).

Do not insert an SI gravity number into a stud-based design simply because it is familiar. `Workspace.Gravity` is measured in studs per second squared; the documented default is 196.2. Read the actual value for the fixture. Its existence in the API does not establish that the current place uses the default. [Workspace.Gravity](https://create.roblox.com/docs/reference/engine/classes/Workspace#Gravity).

For a simplified free-flight model with constant acceleration `a`, use `v(t) = v0 + a*t` and `x(t) = x0 + v0*t + 0.5*a*t²`. These equations exclude collisions, controller forces, constraint limits and moving platforms. A mismatch with a character is a reason to inspect those assumptions before changing the math.

## Calculate an impulse from the desired change

For assembly mass `m` and desired velocity change `Δv`, the original design calculation is `J = m*Δv`. The impulse `J` has units of mass-units times studs per second. If the intended motion is a target velocity `vTarget`, calculate the change relative to the relevant current velocity rather than adding the full target repeatedly. Decide whether horizontal momentum should be preserved; that is a move-design choice requiring authorization.

`ApplyImpulse` acts at the assembly center of mass and produces linear motion. `ApplyImpulseAtPosition` can also rotate the assembly when applied away from that center. `AssemblyMass` excludes qualifying massless non-root parts and is considered infinite for an anchored assembly. The API documents execution restrictions based on ownership: a client call on a server-owned part has no effect; automatically client-owned parts permit calls from either side under the documented contract. [BasePart API](https://create.roblox.com/docs/reference/engine/classes/BasePart).

Therefore reject an unavailable, anchored or nonfinite-mass assembly before calculating a proposed impulse. Apply a one-time impulse once per accepted action identity. Multiplying `m*Δv` by frame duration again changes its units and gives the wrong operation. By contrast, approximating a constant force with repeated impulses would use `Jstep = F*Δt`; that is a different integration scheme and should not be mixed accidentally with a continuous constraint.

## Global gravity and assembly compensation are different decisions

Changing `Workspace.Gravity` changes the workspace's gravitational setting. A local presentation trick is not proof of shared simulation behavior. Any actual change must be made by the appropriate authority and verified on the server and relevant clients under the running architecture. A hero-specific float should not change the arena's global gravity merely because it is convenient.

For a proposed unanchored assembly with world gravity vector `gw = (0, -G, 0)` and desired gravitational acceleration vector `gd`, a compensation force is `F = m*(gd - gw)`. For zero net gravitational acceleration, this becomes `(0, m*G, 0)`. This cancels gravity only within the simplified model; it does not cancel velocity, collisions or other forces. Recompute or invalidate the calculation when mass, assembly membership or gravity changes.

`VectorForce` applies force continuously. Its attachment-relative default can rotate the force with the object; a world-relative choice is relevant for a world-up compensation force. Applying at the center of mass avoids introducing unwanted torque from an offset attachment. Constant force can keep accelerating an object rather than limiting its speed. [VectorForce](https://create.roblox.com/docs/reference/engine/classes/VectorForce).

`LinearVelocity` instead applies force to maintain a configured velocity, with vector, line or plane modes. Its reference frame is configurable. Review the actual force-limit properties and selected mode when implementing; a desired velocity is not a guarantee that a force-limited assembly reaches it immediately. [LinearVelocity](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity). Never stack both systems without explaining which component each owns.

## A numerical sanity check for a jump-like arc

Under downward acceleration magnitude `G > 0`, a desired apex height `h > 0` above takeoff gives `v0y = sqrt(2*G*h)` and `tApex = v0y/G`. Return to the same height takes `2*tApex` only without obstacles or other forces. With illustrative values `G = 196.2 studs/s²` and `h = 10 studs`, the result is approximately `62.64 studs/s`, `0.319 seconds` to apex and `0.639 seconds` back to takeoff height. These are calculation examples, not approved SMASH jump settings.

Clamp authored height, speed and duration before square roots or divisions; reject nonfinite values and zero or negative denominators. The formula says nothing about ceiling clearance or a floor that changes height. Sweep or otherwise validate the intended space using the project's established collision policy. Do not suppress collision merely to make a reference trajectory match.

## R6 pose motion and root motion need separate owners

R6 limbs are rigid segments. A pose can imply compression with torso angle and hip pitch without inventing knee or ankle joints. It cannot make a physically sliding root look planted in every view. First determine whether unwanted foot movement comes from the root trajectory, a competing locomotion track, pose timing or camera motion. Preserve approved locomotion while diagnosing.

Record who controls root translation and orientation during startup, active movement, recovery and interruption. Avoid a Humanoid/controller, a constraint and a per-frame CFrame writer competing for the same degree of freedom. Cleanup must release only the owning action's constraints and leases. Do not force a fixed rotation every frame as a cure for animation twitch unless the motion contract actually requires that restriction.

## Competency scenarios and failure diagnosis

In a future isolated assembly fixture, measure velocity immediately before and after one impulse, with gravity accounted for over the sampling interval. Repeat with two finite masses and the same desired `Δv`. Pass requires the measured change to match the declared tolerance and no duplicate impulse. A mass-dependent error suggests using the wrong mass or a fixed impulse. A frequency-dependent error suggests repeated application or an extra `Δt` factor. Tolerance must be declared before the run and include sampling limitations.

Next rotate the assembly while applying world-up compensation, then change its mass and remove the effect. Pass requires the intended acceleration behavior within the fixture's tolerance, no unexplained spin, bounded speed and normal gravity after release. Sideways acceleration suggests attachment-relative force. Spin suggests an offset force or another torque source. Continued floating suggests leaked ownership or a surviving constraint.

Finally repeat the representative motion with the real controller, an observer and documented network settings. Compare takeoff, apex, landing, control recovery and interruption. A clean isolated result does not pass this integration gate. Save the formulas, inspected properties and measured trace together. All scenarios here remain unexecuted proposals.

Related: [Index](INDEX.md) · [Network mode gate](02%20Network%20authority%20prediction%20and%20trust.md) · [Movement ownership](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Movement%20ownership%20leases%20across%20combat%20systems.md) · [Collision fidelity contract](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Physics%20collision%20fidelity%20as%20a%20contract.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
