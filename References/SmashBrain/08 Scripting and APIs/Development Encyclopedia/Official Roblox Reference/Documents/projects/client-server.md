---
title: Client-server runtime — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: projects/client-server.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/client-server.md
license: CC-BY-4.0 prose; MIT code samples
---

# Client-server runtime

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/client-server.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

## Server

Roblox games are multiplayer by default and run in a client-server model.
The Roblox **server** is the ultimate authority for maintaining the game's
state, and is responsible for keeping all connected clients in sync with the
server.



  [Upstream media: A server grouping with connections to three client devices.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Client-Server-Model.png)
  
Server with connections to three client devices




## Client

When a game runs, Roblox copies a version of the "edit" data model that
you built and published from Studio and runs it on Roblox servers as the
"runtime" data model.

Connected clients also receive a copy of the runtime data model and any
initialization of the player occurs, such as initializing a player's backpack
(inventory) or local user interface. When a game has
[Workspace.StreamingEnabled](../reference/engine/classes/Workspace.md) set to true, the server initially only sends
a subset of content under [Workspace](../reference/engine/classes/Workspace.md) that is closest to the client. The
client then renders the 3D world and begins running any
applicable scripts.



  [Upstream media: A diagram that maps objects between ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Data-Model-Mapping.png)
  





## Replication

The server constantly updates connected clients, keeping everything in sync
across the server and clients through a process called **replication**, which
synchronizes the data model, physics simulation, and chat messages. Replication
logic exists on both the client and server to ensure synchronization.





### Data


Data model changes can occur in a variety of cases, such as when something in the 3D
world is created or a property of the 3D world changes. This typically occurs
when a script on the server or client makes a change that needs to be reflected
on the other side of the client-server boundary. The following diagrams show
common scenarios for data replication.

<GridContainer numColumns="3">


<Chip label="Client &rarr; Server" size="large" color="primaryBrand" variant="outlined"
style={{fontSize:"110%", width:"100%"}}/>


[Upstream media: A diagram of one client communicating with the server.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Remote-Flow-Client-Server.png)

Communication from any client to the server. For example, a client presses the <kbd>P</kbd> key to drink an invisibility potion, and tells the server to make that player's character invisible to all other players.





<Chip label="Server &rarr; Client" size="large" color="success" variant="outlined"
style={{fontSize:"110%", width:"100%"}}/>


[Upstream media: A diagram of the server communicating with one client.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Remote-Flow-Server-Client.png)

Communication from the server to one specific client. For example, a player joins the game and the server populates that player's inventory with a set of items.





<Chip label="Server &rarr; All Clients" size="large" color="secondary" variant="outlined"
style={{fontSize:"110%", width:"100%"}}/>


[Upstream media: A diagram of the server communicating with all connected clients.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Remote-Flow-Server-All-Clients.png)

Communication between the server and all connected clients. For example, displaying a countdown timer to all participants in a race.



</GridContainer>




### Physics


Roblox uses a rigid body physics engine, which is responsible for
calculating the movement and interactions of parts in the 3D world. By default,
all parts in Roblox are rigid bodies and participate in simulated physics,
unless otherwise specified. You can also group multiple parts together into
assemblies, which the physics engine treats as a single rigid body.





  

    [Upstream media: A single block part in the shape of a cube that represents a single assembly.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Block.png)
    
1&nbsp;assembly; 1&nbsp;part

  

  

    [Upstream media: A player character that represents a single assembly of 18 individual parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Avatar.png)
    
1&nbsp;assembly; 18&nbsp;parts

  

  

    [Upstream media: A pirate ship mesh that represents a single assembly of 179 individual parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Ship.png)
    
1&nbsp;assembly; 179&nbsp;parts

  






Roblox replicates physics simulation data between the server and clients when
necessary. To assist with simulation performance, Roblox can assign ownership of
assemblies to a specific client or server. This means that the client or server
can be responsible for simulating the physics of that assembly. Other clients
receive updates about the assembly's position and movement from the owning
client or server. Ownership typically happens automatically, but you can assign
it directly for fine-tuned responsiveness.



  [Upstream media: A player character walks around collecting glowing objects on the floor. Part ownership is indicated with colored outlines.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/network-ownership/Visualization-Demo.mp4)

  
Part ownership indicated through colored outlines







### Chat


Roblox replicates chat messages between the server and client. The server is
responsible for filtering chat messages and deciding which messages to replicate
to other clients. For example, the server may filter out messages that contain
profanity or are too long.

[Upstream media: Two characters talk to each other through chat bubbles above their heads in a spooky blue environment.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Player-Conversation-Bubbles.mp4)








Most players on Roblox game between 100–300 milliseconds of network latency. Roblox Studio playtesting runs with a default of no latency, but you can change **Network&nbsp;Simulation** settings in the **Network** section of [Studio Settings](../studio/setup.md#customization) (<kbd>Alt</kbd><kbd>S</kbd> on Windows; <kbd>⌥</kbd><kbd>S</kbd> on Mac). Use a minimum delay of 50–150 milliseconds in both the inbound and outbound directions to better simulate how network latency will affect your game.

Related: [Subject index](../../Indexes/projects.md) · [Reference home](../../INDEX.md)
