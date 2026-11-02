---
title: AnimationNodeType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnimationNodeType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationNodeType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationNodeType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationNodeType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the type of an animation graph node, determining how it processes or
combines animation data.


Used by [AnimationNodeDefinition.NodeType](../classes/AnimationNodeDefinition.md) to define how a node in an
animation graph processes animation. Setting a node's type resets its input
pins to the default set for that type.

For nodes that switch between inputs, see
[transitions](../../../animation/graph-editor.md#transitions) for transition
configuration and behavior.

#### ClipNode

[Upstream media: Clip node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Clip-Node.png)

A reference to an [AnimationClip](../classes/AnimationClip.md) asset. This serves as a leaf node in
the graph, generating the raw animation data that feeds into other nodes for
blending, selection, or modification.

##### Inputs

- None

##### Properties

| Property        | Type                    | Description                                                                                                   |
| --------------- | ----------------------- | ------------------------------------------------------------------------------------------------------------- |
| **AnimationId** | String                  | The animation asset to play (for example, `rbxassetid://12345`).                                              |
| **PlayMode**    | `AnimationNodePlayMode` | Defines the behavior of the clip once it reaches the end of its duration.                                     |
| **Reverse**     | Boolean                 | Controls the direction of playback.                                                                           |
| **Speed**       | Number                  | A multiplier for the playback rate. `0.0` pauses the graph, `1.0` is normal speed, and `2.0` is double speed. |
| **Trim**        | Boolean                 | Toggles whether the clip's duration should be truncated.                                                      |
| **TrimStart**   | Number                  | The absolute timestamp (in seconds) where playback should begin.                                              |
| **TrimEnd**     | Number                  | The absolute timestamp (in seconds) where playback should terminate.                                          |

**PlayMode** accepts the following values:

- **Loop (default)**: Automatically restarts from the beginning once the clip
  finishes.
- **PingPong**: Plays from start to end, then immediately plays in reverse
  from end to start.
- **OnceAndHold**: Plays once and maintains the final pose upon completion.
- **OnceAndReset**: Plays once and snaps back to the initial start pose upon
  completion.

##### Event data

- **Event Handling:** None. This is a leaf node with no children.
- **Event Emission:** Reads custom markers embedded in the animation clip
  (e.g., "Footstep", "WeaponSwing") and emits them as named events at the
  precise frame they occur. If the clip is trimmed, only markers within the
  defined `[TrimStart, TrimEnd]` interval (inclusive) are emitted.





#### SelectNode

[Upstream media: Select node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Select-Node.png)

Selects between any number of inputs via the Selection property. Whenever the
current selection changes, it triggers a new
[transition](../../../animation/graph-editor.md#transitions).

##### Inputs

- **Input1...InputN**

##### Properties

| Property      | Type   | Description                                                                                     |
| ------------- | ------ | ----------------------------------------------------------------------------------------------- |
| **Selection** | String | The unique ID of the input to select, matching the input connection name (for example, "Walk"). |

##### Event data

- **Event Handling:** Events from the currently selected input pass through
  with their weight unchanged.
- **Event Emission:** Passes through all events from the currently selected
  input only. During a transition, event emission follows
  [global event rules](../../../animation/graph-editor.md#global-event-rules).





#### PrioritySelectNode

[Upstream media: Priority Select node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Priority-Select-Node.png)

Evaluates a list of connected inputs from top to bottom and plays the first
one whose condition evaluates to true. This allows for hierarchical animation
selection based on specific logic. Whenever the current selection changes, it
triggers a new [transition](../../../animation/graph-editor.md#transitions).

##### Inputs

- **Input1...InputN**
  - **Trigger** (Boolean): A logical condition that must be true for this
    input to activate. This is wired to a boolean parameter.
  - **TransitionOverrideInterruptible** (`AnimationNodeInterruptible`):
    Defines the rule for when this active animation can be interrupted by a
    higher-priority input. Overrides the node-level **DefaultInterruptible**
    setting.
    - **Always (default)**: The input can be interrupted at any time by a
      higher-priority condition.
    - **Finished**: The current animation must complete its playback before a
      higher-priority input can take over.
    - **Trigger**: The input is only interruptible when the
      `InterruptibleTrigger` is set to true.
  - **InterruptibleTrigger** (Boolean): Only available if
    **TransitionOverrideInterruptible** is set to **Trigger**. The input can
    be interrupted when this specific expression is true.

##### Properties

| Property                 | Type                         | Description                                                                                                                                     |
| ------------------------ | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **DefaultInterruptible** | `AnimationNodeInterruptible` | The baseline interruption rule applied to all inputs. Each input can override this with its **TransitionOverrideInterruptible** input property. |

##### Event data

- **Event Handling:** Events from the currently selected input pass through
  with their weight unchanged.
- **Event Emission:** Passes through all events from the currently selected
  input only. During a transition, event emission follows
  [global event rules](../../../animation/graph-editor.md#global-event-rules).





#### SequenceNode

[Upstream media: Sequence node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Sequence-Node.png)

Activates connected inputs in a specific sequential order based on defined
wait conditions. Whenever the current selection changes, it triggers a new
[transition](../../../animation/graph-editor.md#transitions).

##### Inputs

- **Input1...InputN**
  - **TransitionOverrideWaitFor** (`AnimationNodeWaitFor`): Specifies the
    condition that must be met before the sequence advances to the next input.
    Overrides the node-level **DefaultWaitFor** setting.
    - **Finished (default)**: Advances to the next input when the current
      input completes a cycle. The advancement behavior depends on the
      connected input:
      - **Play-once clip**: Advances when the clip finishes.
      - **Looping clip**: Advances after one full loop completes.
      - **Sequence with infinite loops**: Advances after one full cycle
        through all inputs.
      - **Sequence with finite loops**: Advances after all loops complete.
    - **Trigger**: Activates the next input when a custom logical expression
      evaluates to true.
  - **WaitForTrigger** (Boolean): Only available when
    `TransitionOverrideWaitFor` is set to `Trigger`.

##### Properties

| Property           | Type                   | Description                                                                                                                                                                                    |
| ------------------ | ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **LoopCount**      | Number                 | The number of times to cycle through the entire sequence. A value of `0` (default) indicates an infinite loop. Once reached, the node respects the looping or hold setting of the final input. |
| **DefaultWaitFor** | `AnimationNodeWaitFor` | The baseline wait condition applied to all inputs. Each input can override this with its **TransitionOverrideWaitFor** input property.                                                         |

##### Event data

- **Event Handling:** Events from the currently active input pass through with
  their weight unchanged.
- **Event Emission:** Passes through all events from the currently active
  input in the sequence only. During a transition, event emission follows
  [global event rules](../../../animation/graph-editor.md#global-event-rules).





#### RandomSequenceNode

[Upstream media: Random Sequence node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Random-Sequence-Node.png)

Selects and plays one of its connected inputs at random. When the currently
selected animation completes, the node randomly picks another input to play.
Assign each input a specific weight to influence the probability of it being
chosen. Whenever the current selection changes, it triggers a new
[transition](../../../animation/graph-editor.md#transitions).

##### Inputs

- **Input1...InputN**
  - **Weight** (Number): Determines the probability of this input being
    selected; higher weights increase the chance of selection.

##### Properties

| Property      | Type   | Description                                                                                                                                                                       |
| ------------- | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PlayCount** | Number | The number of inputs the node plays before stopping. Once reached, the node respects the looping or hold setting of the final input. Defaults to `0`, which repeats indefinitely. |
| **Seed**      | Number | A value used to initialize the random number generator, ensuring the sequence remains consistent across clients. Defaults to `-1`, which uses a random seed.                      |

##### Event data

- **Event Handling:** Events from the currently active input pass through with
  their weight unchanged.
- **Event Emission:** Passes through all events from the currently active
  input in the sequence only. During a transition, event emission follows
  [global event rules](../../../animation/graph-editor.md#global-event-rules).





#### OverNode

[Upstream media: Over node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Over-Node.png)

Layers the **Over** pose on top of the Base pose. When combined with a Mask
node, masked-out joints in the **Over** pose reveal the **Base** pose
entirely, creating a transparent overlay effect.

##### Inputs

- **Base**: The background or bottom layer, typically a full-body animation
  like locomotion or an idle state.
- **Over**: The foreground or top layer to be applied over the base, such as a
  hand gesture or tool-use animation.

##### Properties

| Property   | Type   | Description                                                                                               |
| ---------- | ------ | --------------------------------------------------------------------------------------------------------- |
| **Weight** | Number | The blend weight used to attenuate the **Over** pose. Defaults to `1.0` (full override) and is unclamped. |

##### Event data

- **Event Handling:**
  - The node listens for events from both the **Base** and **Over** inputs.
- **Event Emission:**
  - **Base Events**: All events from the Base input are passed through
    unmodified.
  - **Over Events**: Events from the Over input are scaled by the Weight
    property.
    - At Weight `0.5`, **Over** events propagate at half weight
    - At Weight `0`, they are silenced.





#### AddNode

[Upstream media: Add node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Add-Node.png)

Adds the **Additive** pose to the **Base** pose, attenuated by a specific
**Weight** (unclamped).

##### Inputs

- **Base**: The primary animation pose.
- **Additive**: The pose to be layered onto the base.

##### Properties

| Property   | Type   | Description                                                       |
| ---------- | ------ | ----------------------------------------------------------------- |
| **Weight** | Number | Determines the strength of the additive pose applied to the base. |

##### Event data

- **Event Handling:** The node listens for events from both the **Base** and
  **Additive** inputs.
- **Event Emission:** All events from both the Base and Additive inputs are
  passed through unmodified.





#### SubtractNode

[Upstream media: Subtract node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Subtract-Node.png)

Converts an animation into an additive pose by subtracting a relative base
pose from the target pose (`A - Weight * B`). The **Weight** scales the **B**
pose before subtraction (unclamped).

##### Inputs

- **A**: The target animation pose.
- **B**: The relative base pose to be subtracted.

##### Properties

| Property   | Type   | Description                                                                                                                               |
| ---------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **Weight** | Number | Scales the **B** pose before it is subtracted from **A**. At `1.0` (default), **B** is fully subtracted; at `0.0`, no subtraction occurs. |

##### Event data

- **Event Handling:** The node listens for events from both **Input A** and
  **Input B**.
- **Event Emission:** All events from both **Input A** and **Input B** are
  passed through unmodified.





#### OneShotNode

[Upstream media: OneShot node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/OneShot-Node.png)

Layers a **OneShot** pose over a looping **Base** pose whenever **Trigger**
transitions from `false` to `true`, blending it in, holding it while it plays,
then blending back out. This covers the common "fire an animation on an event"
case (waves, punches, emotes, additive flourishes) in a single node, in place
of composing an `OverNode`/`AddNode`/`SubtractNode` with a
`PrioritySelectNode` and manually resetting a trigger every frame.

##### Inputs

- **Base**: The looping or continuous pose played when no shot is active.
- **OneShot**: The pose played once, layered over **Base**, each time
  **Trigger** fires.

##### Properties

| Property                  | Type                          | Description                                                                                                                                                                   |
| ------------------------- | ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Trigger**               | Boolean                       | Starts a shot on the frame this transitions from `false` to `true`. Defaults to `false`.                                                                                      |
| **Cancel**                | Boolean                       | Ramps the active shot back out to **Base** on the frame this is `true`, ending it early. Defaults to `false`.                                                                 |
| **Interruptible**         | Boolean                       | When `true` (default), a new **Trigger** edge while a shot is already playing restarts it from the top. When `false`, **Trigger** is ignored until the current shot finishes. |
| **BlendMode**             | `AnimationNodeBlendMode`      | The blend operation used to combine **OneShot** with **Base**. Defaults to `Over`.                                                                                            |
| **TransitionInDuration**  | Number                        | Seconds spent blending **OneShot** in when a shot starts. Negative values are treated as `0`. Defaults to `0.15`.                                                             |
| **TransitionInCurve**     | `PoseEasingStyle`             | The easing curve used for the blend-in. Only `Linear` and `CubicV2` take effect; any other value falls back to `Linear`. Defaults to `Linear`.                                |
| **TransitionOutDuration** | Number                        | Seconds spent blending **OneShot** back out to **Base** when the shot ends. Negative values are treated as `0`. Defaults to `0.15`.                                           |
| **TransitionOutCurve**    | `PoseEasingStyle`             | The easing curve used for the blend-out. Only `Linear` and `CubicV2` take effect; any other value falls back to `Linear`. Defaults to `Linear`.                               |
| **TransitionOutWhen**     | `AnimationNodeTransitionWhen` | When the blend-out starts. Defaults to `Finished`.                                                                                                                            |

**BlendMode** accepts the following values:

- **Over (default)**: Layers **OneShot** on top of **Base**, matching
  [AnimationNodeType.OverNode](AnimationNodeType.md).
- **Add**: Adds **OneShot** to **Base**, matching
  [AnimationNodeType.AddNode](AnimationNodeType.md).
- **Subtract**: Subtracts **OneShot** from **Base**, matching
  [AnimationNodeType.SubtractNode](AnimationNodeType.md).

**TransitionOutWhen** accepts the following values:

- **Finished (default)**: Starts the blend-out once the shot completes.
- **BeforeFinished**: Starts the blend-out one **TransitionOutDuration**
  earlier, so it lands on the shot's final frame.

##### Usage

In the graph editor, bind **Trigger** to a Trigger parameter rather than a
boolean parameter (right-click and select **Insert Parameter**. Chose
**Trigger** from the list). A Trigger parameter evaluates like a boolean, but
it automatically resets to `false` one frame after being set to `true`. This
lets you set it `true` repeatedly — for example while spamming a button —
without re-firing the shot every frame or needing to manually reset it from a
script; the shot still only starts on a `false`-to-`true` edge of **Trigger**.

##### Event data

- **Event Handling:** The node listens for events from both **Base** and
  **OneShot**.
- **Event Emission:** **Base** events pass through unmodified. **OneShot**
  events are scaled by the node's current blend weight — silent while
  inactive, at full weight during the hold phase.





#### Blend1DNode

[Upstream media: Blend1D node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Blend1D-Node.png)

Linearly interpolates between the two animation poses closest to the current
input position on a single axis.

##### Inputs

- **Input1...InputN**
  - **Position** (Number): The specific coordinate for each subsequent input
    on the blend axis.

##### Properties

| Property      | Type                     | Description                                                                                                                                                                                    |
| ------------- | ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Position**  | Number                   | The current active value on the blend axis used to sample the animations. If **Position** is outside the range of defined input positions, the node extrapolates using the two nearest inputs. |
| **PhaseSync** | `AnimationNodePhaseSync` | Configures whether the timing of child inputs should synchronize.                                                                                                                              |

**PhaseSync** accepts the following values:

- **Synced (default)**: Uses normalized synchronization. The node calculates a
  "virtual duration" from the weighted average of active inputs. Each input
  node's time step adjusts so all children converge on the same phase, keeping
  animations of different lengths in lockstep.
- **Unsynced**: Clips advance independently at their own playback rates.

##### Event data

- **Event Handling:** The node listens for events from all currently active
  child nodes.
- **Event Emission:** Only events from the highest-weight active input
  propagate, scaled by its blend weight. Events from the secondary input are
  silenced.





#### Blend2DNode

[Upstream media: Blend2D node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Blend2D-Node.png)

Blends multiple animation poses together based on two input parameters within
a 2D coordinate space. This generalizes the Blend1D node to handle complex
scenarios, such as blending based on both movement direction and speed
simultaneously.

##### Inputs

- **Input1...InputN**
  - **X** (Number): The X-coordinate for each subsequent input.
  - **Y** (Number): The Y-coordinate for each subsequent input.

##### Properties

| Property      | Type                            | Description                                                                       |
| ------------- | ------------------------------- | --------------------------------------------------------------------------------- |
| **InputMode** | `AnimationNodeBlend2DInputMode` | Defines the coordinate system used to evaluate the blendspace.                    |
| **X**         | Number                          | The current X-coordinate in Cartesian mode or direction in radians in Polar mode. |
| **Y**         | Number                          | The current Y-coordinate in Cartesian mode or magnitude in Polar mode.            |
| **PhaseSync** | `AnimationNodePhaseSync`        | Configures whether the timing of child inputs should synchronize.                 |

**InputMode** accepts the following values:

- **Cartesian (default)**: Uses standard 2D grid coordinates. X and Y
  represent the current position within the blendspace.
- **Polar**: Uses angular and magnitude values. X represents direction in
  radians, while Y represents movement magnitude or strength. Direction is
  weighted more heavily, so inputs at similar angles but different magnitudes
  blend more smoothly than inputs at different angles.

**PhaseSync** accepts the following values:

- **Synced (default)**: Uses normalized synchronization. The node calculates a
  "virtual duration" from the weighted average of active inputs. Each input
  node's time step adjusts so all children converge on the same phase, keeping
  animations of different lengths in lockstep.
- **Unsynced**: Clips advance independently at their own playback rates.

##### Event data

- **Event Handling:** The node listens for events from all currently active
  child nodes.
- **Event Emission:** Only events from the highest-weight active input
  propagate, scaled by its blend weight. Events from the secondary input are
  silenced.





#### MaskNode

[Upstream media: Mask node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Mask-Node.png)

Applies a predefined mask to the input Pose. A mask is defined by a weight per
object (e.g. joint) in the rig hierarchy, allowing for precise control or
"feathering" of the animation.

##### Inputs

- **Pose**: The animation pose to be masked.

##### Properties

| Property   | Type                | Description                                                                                                            |
| ---------- | ------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Mask**   | [ObjectValue](../classes/ObjectValue.md) | A direct child of the Mask `AnimationNodeDefinition` that defines mask weights.                                        |
| **Invert** | Boolean             | When true, applies each weight as `1 - weight`, allowing the mask to be reused inversely without creating a new asset. |

**Mask** can define weights in either of the following ways:

- **Directly**: The [ObjectValue](../classes/ObjectValue.md) contains attributes that map rig
  object names to weight values.
- **By Reference**: The [ObjectValue](../classes/ObjectValue.md) references another
  [Instance](../classes/Instance.md) with the mapping attributes, enabling shared masks across
  graph nodes.

To populate the mask hierarchy, choose a rig schema:

- [HumanoidRigDescription](../classes/HumanoidRigDescription.md): Standardizes the mask for humanoid
  characters.
- **Picker**: Lets you select any rig in the workspace to populate the mask
  hierarchy.

##### Event data

- **Event Handling:** The node listens for all events from the input **Pose**.
- **Event Emission:** All events from the input **Pose** are passed through
  unmodified.





#### SpeedNode

[Upstream media: Speed node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Speed-Node.png)

Modifies the playback rate of an incoming animation pose.

##### Inputs

- **Pose**: The animation pose or subgraph whose playback speed will be
  modified.

##### Properties

| Property  | Type   | Description                                                                                                              |
| --------- | ------ | ------------------------------------------------------------------------------------------------------------------------ |
| **Speed** | Number | A multiplier applied to the time delta ($dt$). `0.0` pauses the graph, `1.0` is normal speed, and `2.0` is double speed. |

##### Event data

- **Event Handling:** The node listens for events from the input **Pose**.
- **Event Emission:** All events from the input **Pose** are passed through
  unmodified. Note that while the visual playback speed changes, the timing of
  emitted events (such as markers) will scale accordingly with the modified
  playback rate.





#### GraphOutput

[Upstream media: GraphOutput node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Graph-Output-Node.png)

Represents the final evaluated pose of the graph. This node is automatically
included in all new graphs in the Animation Graph Editor. Its presence ensures
that the graph is always valid and consistently produces an animation pose.

##### Inputs

- **Pose**: The final processed animation data to be applied to the rig.

##### Properties

- None

##### Event data

- **Event Handling:** The node listens for all events passed through the final
  connected input.
- **Event Emission:** This node serves as the exit point for the animation
  pipeline and does not emit signals back into the graph.


## Items

### InvalidNode

The default unassigned type indicating a node has not been configured.


**Value:** 0

### AddNode

An additive blend node that layers an additive pose on top of a base pose.


**Value:** 1

### OverNode

A layering node that composites an overlay pose on top of a base pose
using per-joint masking.


**Value:** 2

### Blend1DNode

A blend node that interpolates between multiple inputs along a single
numeric axis.


**Value:** 3

### Blend2DNode

A blend node that interpolates between multiple inputs using a
two-dimensional position.


**Value:** 4

### ClipNode

A leaf node that plays back an animation clip asset.


**Value:** 5

### GraphOutput

The terminal output node of an animation graph that receives the final
pose.


**Value:** 6

### MaskNode

A node that filters its input pose through a per-joint weight mask.


**Value:** 7

### PrioritySelectNode

A state node that plays the highest-priority input whose trigger condition
is true.


**Value:** 8

### RandomSequenceNode

A sequence node that plays its inputs in a weighted random order.


**Value:** 9

### SelectNode

A state node that plays whichever input is chosen by a string selection
parameter.


**Value:** 10

### SequenceNode

A node that plays its inputs one after another in order, optionally
looping.


**Value:** 11

### SpeedNode

A node that scales the playback speed of its input.


**Value:** 12

### SubtractNode

A blend node that subtracts one pose from another to produce a difference
pose.


**Value:** 13

### OneShotNode

A layering node that plays a one-shot pose over a looping base pose on
trigger, blending it in and back out.


**Value:** 14

### StateMachineNode

A node that selects and transitions between animation states according to
a state machine definition.


**Value:** 16

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
