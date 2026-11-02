---
title: Animation Graph Editor — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: animation/graph-editor.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/graph-editor.md
license: CC-BY-4.0 prose; MIT code samples
---

# Animation Graph Editor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/graph-editor.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Animation Graph Editor** is a visual, node-based tool that empowers technical artists and animators to build complex animation logic directly within Roblox Studio. By providing a streamlined interface for creating behaviors like blend trees, it removes the traditional dependency on manual scripting for character motion.

This system works in tandem with your existing animation workflow:

- **Animation Editor**: Continue using the [Animation Editor](editor.md) as your primary tool for authoring individual clips and fine-tuning keyframes and curves.
- **Animation Graph Editor**: Use this tool to take those clips and organize them into a logic tree to drive sophisticated gameplay behavior.

Designed to enhance collaboration, the visual graph allows developers to quickly inspect, debug, and understand the logic created by animators. While artists focus on refining interactive motion, developers can still access animation graph nodes programmatically for direct control over blended animations and states.

## Build a graph





To begin building logic for an animatable character, access the Animation Graph editor via the Avatar tab in the Studio ribbon. The following steps demonstrate how to initialize a rig and construct a basic node network using default walking and waving animations.

For a deeper dive into practical applications, you can explore the [Animation Graph Reference File](https://www.roblox.com/games/92493993350916/Animation-Graph-Editor-Simple-Demo), which contains both foundational and complex implementation examples.

To create your own animation graph, similar to the basic example provided in the reference, use the following steps:

1. In Studio, add an animatable rig by navigating to the **Avatar** tab and selecting **Character** ⟩ **My Avatar**.

   [Upstream media: Character button highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Character.png)

2. Open the Animation Graph Editor by navigating to **Graph Editor** in the **Avatar** tab.

   [Upstream media: Animation Graph Editor indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Graph-Editor.png)

3. Select the animatable rig in the 3D viewport. In the graph edtior view, select **Graph** in the top left corner and select **New** to create a new graph.
4. In the Graph Editor, right-click and select **Insert Node** ⟩ **Clip**.

   [Upstream media: List of nodes in a right-click menu](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Node-List.png)

5. In the new Clip node, set the Animation ID.
   1. Select the **Animation ID** dropdown.
   2. To submit a specific animation asset ID, click **Import**.

      [Upstream media: Indicated a field on the animation import module to add Animation ID](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Import-AnimationID.png)

   3. In the **Animation ID** field, add the default Walk animation: `507777826`.
   4. Select **Import**.

6. Add another clip node by repeating steps 4-5 using the default Wave animation: `507770239`.

   [Upstream media: Two clip nodes with a populated Animation ID](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Clip-Nodes-With-IDs.png)

7. In the Graph Editor, right-click and select **Add**.

   [Upstream media: Add node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Add-Node.png)

8. **Connect the Clip nodes to the Add node** by dragging the top-right output connector to the appropriate port:
   1. Connect the **Clip** node with the Walking animation to the **Base** port.
   2. Connect the **Clip** node with the Waving animation to the **Additive** port.

     [Upstream media: Both clip nodes attached to add node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Connect-To-Add.png)

9. From the Add node, connect the top-right output connector to the Graph Output **Pose** port.

   [Upstream media: All nodes connected to a final output node](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Connect-The-Clip-Nodes.png)

10. <Chip label="OPTIONAL" size="small" variant="outlined" /> Assign a parameter to your `Speed` variable.
    1. Click and drag the green Speed port to an empty area. A new parameter node displays.
       [Upstream media: Click and dragging connector from Speed port of Clip node.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Parameter-Noodle.png)

    2. In the top left of the graph editor, use the parameter pane to quickly modify parameters in your nodes. You can also access this [programmatically](#api-integration).
       [Upstream media: Parameter pane, parameter node, and clip node showing shared values.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Parameter-Pane.png)

11. Test the animation by pressing the **play button**.

    [Upstream media: Play button icon for previewing animations](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Play-Preview-Button.png)

12. Try testing various weights, speeds, playmodes, and other animations. For more information on individual nodes, see the [Node reference](#node-reference).



Check out the [reference place](https://www.roblox.com/games/92493993350916/Animation-Graph-Editor-Simple-Demo) for different examples of various animation graph configurations.



## API integration

Creating and deploying an Animation Graph follows the standard Roblox animation pipeline. After selecting a rig in the Animation Graph Editor, a new `AnimationGraphDefinition` asset is created. This asset serves as the container for your nodes, connections, and parameters. Once your logic is finalized, you publish the graph to receive a standard Asset ID.

In your scripts, you interact with these graphs by loading them onto an [Animator](../reference/engine/classes/Animator.md) as you would a traditional animation. To drive the graph's internal logic, use [AnimationTrack:SetParameter](../reference/engine/classes/AnimationTrack.md) to pass real-time values—such as movement speed or state booleans—directly into the graph's variables.

```lua
local animation = Instance.new("Animation")
animation.AnimationId = "rbxassetid://123456789" -- Your Published Graph ID

local animationTrack = animator:LoadAnimation(animation)
animationTrack:Play()

-- Dynamic parameter updates via RunService
game:GetService("RunService").Stepped:Connect(function(_, dt)
    local currentSpeed = humanoidRootPart.AssemblyLinearVelocity.Magnitude
    animationTrack:SetParameter("humanoidSpeed", currentSpeed)
end)
```

## Node reference



For details about each node type, see [AnimationNodeType](../reference/engine/enums/AnimationNodeType.md).



### Global event rules

For all nodes and [transitions](#transitions), the following rules apply by default:

- Events propagate upward from their source node through the graph. Each event carries a weight representing its source's influence in the final blend. If the weight reaches zero at any point, the event is silenced.
- Nodes without custom event logic pass all events through unchanged; nodes that blend or select between inputs may scale the weight or block events from non-primary inputs (see per-node Event section).
- Marker events that reach the top of the graph can be observed via [AnimationTrack:GetMarkerReachedSignal](../reference/engine/classes/AnimationTrack.md).

## Transitions

Several nodes in the Animation Graph (such as **Select**, **Priority Select**, **Sequence**, and **Random Sequence**) manage how animations blend when switching between active inputs. To prevent redundancy in the node reference, these behaviors are defined by standardized transition property groups.

### Default transition

[Upstream media: Default Transition](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Transition-Default.png)

The baseline blending behavior applied to the node whenever it switches to a new active input.

- **DefaultTransitionDuration** (number): The time (in seconds) it takes to fully blend into the new pose.
- **DefaultTransitionCurve** ([PoseEasingStyle](https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle.md%29): The easing function applied during the blend. Currently only supports [PoseEasingStyle.Linear](../reference/engine/enums/PoseEasingStyle.md) and [PoseEasingStyle.CubicV2](../reference/engine/enums/PoseEasingStyle.md).

### Transition override

[Upstream media: Transition Override](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/graph-editor/Transition-Override.png)

Input-specific link properties that supersede the default transition. Duration and curve overrides apply when the node transitions **to** that input, except for **BeforeFinished** transitions, which use the outgoing input's overrides.

- **TransitionOverrideDuration** (number): Overrides the default transition duration.
- **TransitionOverrideCurve** ([PoseEasingStyle](https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle.md%29): Overrides the default transition curve. Currently only supports [PoseEasingStyle.Linear](../reference/engine/enums/PoseEasingStyle.md) and [PoseEasingStyle.CubicV2](../reference/engine/enums/PoseEasingStyle.md)

### Transition timing

For sequence node types, the following settings control when the sequence advances to the next input:

- **WaitFor** (`AnimationNodeWaitFor`): Sets the condition for advancing. Use `Finished` (default) to wait for the current input to finish or complete a loop, or `Trigger` to advance when **WaitForTrigger** is `true`. Set the node-level default with **DefaultWaitFor**, or override it for an input with **TransitionOverrideWaitFor**.
  - **When** (`AnimationNodeTransitionWhen`): Applies when **Wait For** is `Finished`. Set the node-level default with **DefaultTransitionWhen**, or override it for the outgoing input with **TransitionOverrideWhen**.
    - `Finished` (default): Begins blending after the current input finishes.
    - `BeforeFinished`: Begins blending one transition duration before the current input finishes, so the blend overlaps the end of its animation. For example, a 0.2-second transition starts during the final 0.2 seconds of the animation.

[RandomSequenceNode](../reference/engine/enums/AnimationNodeType.md) also supports **DefaultTransitionWhen** and **TransitionOverrideWhen** to control when blending begins.

For state machine transitions, see [Transition properties](graph-editor-state-machine.md#transition-properties).

## Replication

Animation graph parameters and internal node state replicate automatically. The replication mode is determined by [Workspace.AuthorityMode](../reference/engine/classes/Workspace.md) at the time the Animate script is created:

- **In [AuthorityMode.Automatic](../reference/engine/enums/AuthorityMode.md)**: Parameters set via [AnimationTrack:SetParameter](../reference/engine/classes/AnimationTrack.md) replicate automatically to other peers.
- **In [AuthorityMode.Server](../reference/engine/enums/AuthorityMode.md)**: The server drives the full graph simulation. All node states, such as elapsed time for [AnimationNodeType.ClipNode](../reference/engine/enums/AnimationNodeType.md), and graph parameters replicate automatically from server to clients. The owning player's client uses prediction for smooth local playback.

### Sample Animate Scripts

To generate example scripts to drive an animation graph for a rig, use **Graph -> Create Animate script** in the Animation Graph Editor. This produces a script hierarchy placed under [StarterCharacterScripts](../reference/engine/classes/StarterCharacterScripts.md) (for player characters) or directly on the rig (for NPCs):

```text
Animate (ModuleScript)
├── RunClient (LocalScript)
└── RunServer (Script, RunContext = Legacy)
```

The **Animate** [ModuleScript](../reference/engine/classes/ModuleScript.md) contains the graph-loading logic. The **RunClient** and **RunServer** scripts invoke it in the appropriate context. Which scripts are included depends on the use case:

<table><thead>
  <tr>
    <th>Use Case</th>
    <th>Scripts Included</th>
    <th>Behavior</th>
  </tr></thead>
<tbody>
  <tr>
    <td>**NPC** (any mode)</td>
    <td>RunServer</td>
    <td>Server loads and plays the graph. State replicates to all clients automatically.</td>
  </tr>
  <tr>
    <td>**Player + [AuthorityMode.Server](../reference/engine/enums/AuthorityMode.md)**</td>
    <td>RunServer + RunClient</td>
    <td>Server drives the graph authoritatively. The owning client enables [PredictionMode](../reference/engine/enums/PredictionMode.md) for rollback-based local prediction.</td>
  </tr>
  <tr>
    <td>**Player + [AuthorityMode.Automatic](../reference/engine/enums/AuthorityMode.md)**</td>
    <td>RunClient</td>
    <td>Owning client loads and plays the graph. Parameters replicate automatically to the server and other clients.</td>
  </tr>
</tbody></table>

The following attributes are stored on the Animate script and configure its behavior:

<table><thead>
  <tr>
    <th>Attribute</th>
    <th>Type</th>
    <th>Description</th>
  </tr></thead>
<tbody>
  <tr>
    <td>**GraphName**</td>
    <td>String</td>
    <td>Name of the animation graph asset.</td>
  </tr>
  <tr>
    <td>**CharacterName**</td>
    <td>String</td>
    <td>Name of the rig the graph targets.</td>
  </tr>
  <tr>
    <td>**SourceAssetId**</td>
    <td>String</td>
    <td>The published Asset ID of the graph. Used at runtime in published games.</td>
  </tr>
  <tr>
    <td>**IsServerAuthority**</td>
    <td>Boolean</td>
    <td>Whether the script was created with [Workspace.AuthorityMode](../reference/engine/classes/Workspace.md) set to **Server**. Determines the replication strategy.</td>
  </tr>
  <tr>
    <td>**PreviewInStudio**</td>
    <td>Boolean</td>
    <td>When true (default), Studio play-testing loads the unpublished graph locally so you can iterate without publishing. Set to false to test the published asset in Studio. Note that this is currently not supported in [AuthorityMode.Server](../reference/engine/enums/AuthorityMode.md).</td>
  </tr>
</tbody></table>

### Parameter replication in Automatic mode

When [Workspace.AuthorityMode](../reference/engine/classes/Workspace.md) is **Automatic**:

- The **owning client** drives player character graphs; the **server** drives NPC graphs.
- Parameters set via [AnimationTrack:SetParameter](../reference/engine/classes/AnimationTrack.md) are automatically replicated to other peers. Multiple `SetParameter` calls within a single frame are coalesced (last-writer-wins).
- No additional scripting is needed for parameter transport — the engine handles replication internally.
- Other clients see parameter updates with a small delay (one send interval plus network latency).

### Server authority

When [Workspace.AuthorityMode](../reference/engine/classes/Workspace.md) is **Server**:

- The **server** is authoritative for all graphs — it runs the simulation and replicates the full graph state.
- **What is replicated**: Both parameters and internal node state, including elapsed time, current selections, transition progress, loop counts, and RNG seeds. This ensures all clients see identical animation behavior.
- **Player characters**: The server drives the graph. The owning client's **RunClient** script automatically enables [PredictionMode](../reference/engine/enums/PredictionMode.md) on the [Animator](../reference/engine/classes/Animator.md), so the local player sees smooth, predicted animation that reconciles with the server on mismatch.
- **NPCs**: The server drives the graph exclusively; clients observe the replicated state with no local simulation.

### Driving parameters

Use [AnimationTrack:SetParameter](../reference/engine/classes/AnimationTrack.md) from every script that runs the graph:

- **NPC (any mode)**: Call `SetParameter` from **RunServer** (or any server [Script](../reference/engine/classes/Script.md) with access to the [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack.md%29).
- **Player character in [AuthorityMode.Server](../reference/engine/enums/AuthorityMode.md)**: Call `SetParameter` from **both** **RunServer** and **RunClient**. The server needs parameters to drive the authoritative simulation, and the owning client needs the same parameters to drive its local prediction.
- **Player character in [AuthorityMode.Automatic](../reference/engine/enums/AuthorityMode.md)**: Call `SetParameter` from **RunClient** (or any client [LocalScript](../reference/engine/classes/LocalScript.md) with access to the [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack.md%29).

The generated Animate script includes a commented-out `SetParameter` block as a starting point. Uncomment and modify it to drive parameters from gameplay state (movement speed, humanoid state, input direction, etc.).

Related: [Subject index](../../Indexes/animation.md) · [Reference home](../../INDEX.md)
