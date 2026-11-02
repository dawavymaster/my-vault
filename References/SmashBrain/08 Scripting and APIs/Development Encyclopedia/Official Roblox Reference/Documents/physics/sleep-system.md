---
title: Sleep system — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/sleep-system.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/sleep-system.md
license: CC-BY-4.0 prose; MIT code samples
---

# Sleep system

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/sleep-system.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Each [assembly](assemblies.md) in the Roblox Engine corresponds to a single **rigid body**. The position and velocity of each rigid body describe where it's located and how fast it's moving, and one of the primary engine tasks is to update the positions and velocities of each assembly.

Assemblies can be connected together with [mechanical constraints](mechanical-constraints.md) and [mover constraints](mover-constraints.md) to form mechanisms such as cars or airplanes. As the number of assemblies and constraints in a mechanism increases, the time required to simulate the mechanism also increases. Fortunately, this increase is offset when the **sleep system** determines that the engine can skip simulation of non‑moving assemblies.

## Sleep states

Each assembly can be in one of three states: [awake](#awake), [sleeping](#sleeping), or [sleep‑checking](#sleep-checking).

### Awake

An **awake** assembly is moving or accelerating, and is therefore simulated. Assemblies enter this state from situations outlined in [sleeping](#sleeping) and [sleep‑checking](#sleep-checking), as well as [additional wake situations](#additional-wake-situations).

### Sleeping

A **sleeping** assembly is neither moving nor accelerating, and is therefore not simulated.

An assembly is determined to be non-moving by checking its **linear velocity** and **rotational velocity**. If its linear velocity is less than the [Linear&nbsp;Velocity](#threshold-reference) threshold and its rotational velocity is less than the [Rotational&nbsp;Velocity](#threshold-reference) threshold, the assembly is considered to be non-moving.

In some cases, simply checking for non-movement would cause an assembly to incorrectly enter the sleeping state. For example, if a ball is thrown straight up, its velocity approaches zero as it reaches its maximum height, making it a candidate to sleep and never fall back down. To handle such cases, the engine considers an assembly to be accelerating if its **linear acceleration** or **rotational acceleration** are greater than the [Linear&nbsp;Acceleration](#threshold-reference) and [Rotational&nbsp;Acceleration](#threshold-reference) thresholds, respectively, and will prevent the assembly from falling asleep.



If an assembly falls asleep when you expect it to remain awake, it's commonly because the assembly is moving too slowly. In addition to automatic checks outlined in [sleep‑checking](#sleep-checking) and [sleeping](#sleeping), you can forcibly wake up an assembly through the conditions outlined in [additional wake situations](#additional-wake-situations).



### Sleep-checking

A non-moving assembly that shares a constraint with at least one [awake](#awake) neighboring assembly is put into the **sleep-checking** state and is not simulated. On each worldstep, a sleep-checking assembly checks whether:

- Its **linear acceleration** is greater than the [Wake&nbsp;Linear&nbsp;Acceleration](#threshold-reference) threshold.
- Its **rotational acceleration** is greater than the [Wake&nbsp;Rotational&nbsp;Acceleration](#threshold-reference) threshold.
- A neighboring assembly's **linear velocity** is greater than the [Neighbor&nbsp;Linear&nbsp;Velocity](#threshold-reference) threshold.
- A neighboring assembly's **rotational velocity** is greater than the [Neighbor&nbsp;Rotational&nbsp;Velocity](#threshold-reference) threshold.

If any of these conditions is true, or under any of the [additional wake situations](#additional-wake-situations), the sleep-checking assembly enters the [awake](#awake) state.

## Threshold reference

The following table provides the various velocity and acceleration thresholds used to determine if an assembly is moving or accelerating.

<table>
<thead>
	<tr>
		<th>Threshold</th>
		<th>Value</th>
		<th>State change</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Linear Velocity</td>
		<td>0.33 studs/s</td>
		<td>[awake](#awake) &rang; [sleeping](#sleeping)</td>
	</tr>
	<tr>
		<td>Rotational Velocity</td>
		<td>0.42 studs/s</td>
		<td>[awake](#awake) &rang; [sleeping](#sleeping)</td>
	</tr>
	<tr>
		<td>Linear Acceleration</td>
		<td>0.24 studs/s&sup2;</td>
		<td>[awake](#awake) &rang; [sleeping](#sleeping)</td>
	</tr>
	<tr>
		<td>Rotational Acceleration</td>
		<td>0.24 studs/s&sup2;</td>
		<td>[awake](#awake) &rang; [sleeping](#sleeping)</td>
	</tr>
	<tr>
		<td>Neighbor Linear Velocity</td>
		<td>0.48 studs/s</td>
		<td>[sleep-checking](#sleep-checking) &rang; [awake](#awake)</td>
	</tr>
	<tr>
		<td>Neighbor Rotational Velocity</td>
		<td>0.59 studs/s</td>
		<td>[sleep-checking](#sleep-checking) &rang; [awake](#awake)</td>
	</tr>
	<tr>
		<td>Wake Linear Acceleration</td>
		<td>16.9 studs/s&sup2;</td>
		<td>[awake](#awake) &rang; [sleeping](#sleeping)</td>
	</tr>
	<tr>
		<td>Wake Rotational Acceleration</td>
		<td>16.9 studs/s&sup2;</td>
		<td>[awake](#awake) &rang; [sleeping](#sleeping)</td>
	</tr>
</tbody>
</table>

Rotational velocity and acceleration thresholds reflect the velocity and acceleration of a point located on the assembly bounding sphere (a sphere that contains all of the parts in an assembly) that moves rigidly with the assembly.



For a given angular velocity, the rotational velocity of an assembly is proportional to the assembly bounding sphere radius. This means that larger assemblies can rotate at a lower angular velocity without falling asleep.



## Actuated joints

Sometimes developers want to move parts very slowly using an **actuated joint**, a constraint that applies force or motion to drive connected parts, such as a [HingeConstraint](../reference/engine/classes/HingeConstraint.md) using a [Motor](../reference/engine/enums/ActuatorType.md). To support these scenarios, assemblies connected to actuated joints use a stricter sleep velocity threshold. This delays when those assemblies fall asleep, allowing slow, controlled motion without the physics system prematurely putting them to sleep.

The following are considered actuated joints:

<table>
	<thead>
		<tr>
			<th>Constraint</th>
			<th>Configuration</th>
			<th>Required nonzero properties</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>[AlignOrientation](../reference/engine/classes/AlignOrientation.md)</td>
			<td>[RigidityEnabled](../reference/engine/classes/AlignOrientation.md) = `false`</td>
			<td>
				<ul>
					<li>[MaxAngularVelocity](../reference/engine/classes/AlignOrientation.md)</li>
					<li>[MaxTorque](../reference/engine/classes/AlignOrientation.md)</li>
					<li>[Responsiveness](../reference/engine/classes/AlignOrientation.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[AlignPosition](../reference/engine/classes/AlignPosition.md)</td>
			<td>[RigidityEnabled](../reference/engine/classes/AlignPosition.md) = `false`</td>
			<td>
				<ul>
					<li>[MaxVelocity](../reference/engine/classes/AlignPosition.md)</li>
					<li>[Responsiveness](../reference/engine/classes/AlignPosition.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[AngularVelocity](../reference/engine/classes/AngularVelocity.md)</td>
			<td>—</td>
			<td>
				<ul>
					<li>[AngularVelocity](../reference/engine/classes/AngularVelocity.md)</li>
					<li>[MaxTorque](../reference/engine/classes/AngularVelocity.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[AnimationConstraint](../reference/engine/classes/AnimationConstraint.md)</td>
			<td>[IsKinematic](../reference/engine/classes/AnimationConstraint.md) = `false`</td>
			<td>
				<ul>
					<li>[MaxForce](../reference/engine/classes/AnimationConstraint.md)</li>
					<li>[MaxTorque](../reference/engine/classes/AnimationConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td rowspan="2">[CylindricalConstraint](../reference/engine/classes/CylindricalConstraint.md)</td>
			<td>[ActuatorType](../reference/engine/classes/CylindricalConstraint.md) = [Motor](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[Velocity](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[MotorMaxAcceleration](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[MotorMaxForce](../reference/engine/classes/CylindricalConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[ActuatorType](../reference/engine/classes/CylindricalConstraint.md) = [Servo](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[Speed](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[ServoMaxForce](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[Responsiveness](../reference/engine/classes/CylindricalConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td rowspan="2">[CylindricalConstraint](../reference/engine/classes/CylindricalConstraint.md)</td>
			<td>[AngularActuatorType](../reference/engine/classes/CylindricalConstraint.md) = [Motor](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[AngularVelocity](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[MotorMaxAngularAcceleration](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[MotorMaxTorque](../reference/engine/classes/CylindricalConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[AngularActuatorType](../reference/engine/classes/CylindricalConstraint.md) = [Servo](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[AngularSpeed](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[ServoMaxTorque](../reference/engine/classes/CylindricalConstraint.md)</li>
					<li>[Responsiveness](../reference/engine/classes/CylindricalConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td rowspan="2">[HingeConstraint](../reference/engine/classes/HingeConstraint.md)</td>
			<td>[ActuatorType](../reference/engine/classes/HingeConstraint.md) = [Motor](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[AngularVelocity](../reference/engine/classes/HingeConstraint.md)</li>
					<li>[MotorMaxAcceleration](../reference/engine/classes/HingeConstraint.md)</li>
					<li>[MotorMaxTorque](../reference/engine/classes/HingeConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[ActuatorType](../reference/engine/classes/HingeConstraint.md) = [Servo](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[AngularSpeed](../reference/engine/classes/HingeConstraint.md)</li>
					<li>[ServoMaxTorque](../reference/engine/classes/HingeConstraint.md)</li>
					<li>[Responsiveness](../reference/engine/classes/HingeConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td rowspan="3">[LinearVelocity](../reference/engine/classes/LinearVelocity.md)</td>
			<td>[VelocityConstraintMode](../reference/engine/classes/LinearVelocity.md) = [Line](../reference/engine/enums/VelocityConstraintMode.md)</td>
			<td>
				<ul>
					<li>[LineVelocity](../reference/engine/classes/LinearVelocity.md)</li>
					<li>If [ForceLimitsEnabled](../reference/engine/classes/LinearVelocity.md), also [MaxForce](../reference/engine/classes/LinearVelocity.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[VelocityConstraintMode](../reference/engine/classes/LinearVelocity.md) = [Plane](../reference/engine/enums/VelocityConstraintMode.md)</td>
			<td>
				<ul>
					<li>[PlaneVelocity](../reference/engine/classes/LinearVelocity.md)</li>
					<li>
						<span>If [ForceLimitsEnabled](../reference/engine/classes/LinearVelocity.md):</span>
						<ul>
							<li>[Magnitude](../reference/engine/enums/ForceLimitMode.md): [MaxForce](../reference/engine/classes/LinearVelocity.md)</li>
							<li>[PerAxis](../reference/engine/enums/ForceLimitMode.md): [MaxPlanarAxesForce](../reference/engine/classes/LinearVelocity.md)</li>
						</ul>
					</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[VelocityConstraintMode](../reference/engine/classes/LinearVelocity.md) = [Vector](../reference/engine/enums/VelocityConstraintMode.md)</td>
			<td>
				<ul>
					<li>[VectorVelocity](../reference/engine/classes/LinearVelocity.md)</li>
					<li>
						<span>If [ForceLimitsEnabled](../reference/engine/classes/LinearVelocity.md):</span>
						<ul>
							<li>[Magnitude](../reference/engine/enums/ForceLimitMode.md): [MaxForce](../reference/engine/classes/LinearVelocity.md)</li>
							<li>[PerAxis](../reference/engine/enums/ForceLimitMode.md): [MaxAxesForce](../reference/engine/classes/LinearVelocity.md)</li>
						</ul>
					</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td rowspan="2">[PrismaticConstraint](../reference/engine/classes/PrismaticConstraint.md)</td>
			<td>[ActuatorType](../reference/engine/classes/PrismaticConstraint.md) = [Motor](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[Velocity](../reference/engine/classes/PrismaticConstraint.md)</li>
					<li>[MotorMaxAcceleration](../reference/engine/classes/PrismaticConstraint.md)</li>
					<li>[MotorMaxForce](../reference/engine/classes/PrismaticConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[ActuatorType](../reference/engine/classes/PrismaticConstraint.md) = [Servo](../reference/engine/enums/ActuatorType.md)</td>
			<td>
				<ul>
					<li>[Speed](../reference/engine/classes/PrismaticConstraint.md)</li>
					<li>[ServoMaxForce](../reference/engine/classes/PrismaticConstraint.md)</li>
					<li>[Responsiveness](../reference/engine/classes/PrismaticConstraint.md)</li>
				</ul>
			</td>
		</tr>
		<tr>
			<td>[RopeConstraint](../reference/engine/classes/RopeConstraint.md)</td>
			<td>[WinchEnabled](../reference/engine/classes/RopeConstraint.md) = `true`</td>
			<td>
				<ul>
					<li>[WinchForce](../reference/engine/classes/RopeConstraint.md)</li>
					<li>[WinchSpeed](../reference/engine/classes/RopeConstraint.md)</li>
				</ul>
			</td>
		</tr>
	</tbody>
</table>

## Additional wake situations

In addition to situations outlined in [sleep‑checking](#sleep-checking) and [sleeping](#sleeping), an assembly enters the [awake](#awake) state when:

- It collides with another assembly moving faster than 1 studs/s.
- Any physics-related property of any [BasePart](../reference/engine/classes/BasePart.md) within the assembly changes, including:

  - [Anchored](../reference/engine/classes/BasePart.md)
  - [AssemblyLinearVelocity](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29/%5BAssemblyAngularVelocity%5D%28../reference/engine/classes/BasePart)
  - [CanCollide](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29/%5BCanTouch%5D%28../reference/engine/classes/BasePart)
  - [CustomPhysicalProperties](../reference/engine/classes/BasePart.md)
  - [EnableFluidForces](../reference/engine/classes/BasePart.md)
  - [Massless](../reference/engine/classes/BasePart.md)
  - [RootPriority](../reference/engine/classes/BasePart.md)

- A non-zero impulse is applied to any [BasePart](../reference/engine/classes/BasePart.md) within the assembly via [ApplyImpulse()](../reference/engine/classes/BasePart.md), [ApplyImpulseAtPosition()](../reference/engine/classes/BasePart.md), or [ApplyAngularImpulse()](../reference/engine/classes/BasePart.md).

- Any physics-related property changes on the [Workspace](../reference/engine/classes/Workspace.md) that would affect the assembly, including:

  - [Gravity](../reference/engine/classes/Workspace.md)
  - [FluidForces](../reference/engine/classes/Workspace.md)
  - [GlobalWind](../reference/engine/classes/Workspace.md)
  - [AirDensity](../reference/engine/classes/Workspace.md)

- A new [Constraint](../reference/engine/classes/Constraint.md) is created with an [Attachment](../reference/engine/classes/Attachment.md) that is parented to a [BasePart](../reference/engine/classes/BasePart.md) within the assembly.

- Any property changes for a [Constraint](../reference/engine/classes/Constraint.md) with an [Attachment](../reference/engine/classes/Attachment.md) that is parented to a [BasePart](../reference/engine/classes/BasePart.md) within the assembly.

- The [CurrentAngle](../reference/engine/classes/Motor.md) property changes for a [Motor](../reference/engine/classes/Motor.md) that is connected to a [BasePart](../reference/engine/classes/BasePart.md) within the assembly.

- The assembly contains a [VehicleSeat](../reference/engine/classes/VehicleSeat.md) with a seated player character.

- The assembly is within the [BlastRadius](../reference/engine/classes/Explosion.md) of an [Explosion](../reference/engine/classes/Explosion.md).

## Debug visualization

During playtesting, you can visualize assembly sleep states by toggling on **Awake&nbsp;parts** from the [Visualization&nbsp;Options](../studio/ui-overview.md#visualization-options) widget in the upper‑right corner of the 3D viewport.

[Upstream media: A close up view of the 3D viewport with the Visualization Options button indicated in the upper-right corner.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Visualization-Options.png)

Once enabled, simulated parts will be outlined by their current sleep state, with [awake](#awake) parts outlined in red, [sleep‑checking](#sleep-checking) parts outlined in orange, and [sleeping](#sleeping) parts un‑outlined.



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Sleep-Demo.mp4)

  
Simulated parts outlined by the color representing their current sleep state

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
