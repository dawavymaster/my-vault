> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RunContext

> [!warning] Doc conflict
> Checked 2026-10-22. [RunContext](https://create.roblox.com/docs/reference/engine/enums/RunContext). [Script](https://create.roblox.com/docs/reference/engine/classes/Script). [BaseScript.RunContext](https://create.roblox.com/docs/reference/engine/classes/BaseScript). [Scripts](https://create.roblox.com/docs/scripting/scripts). [Script types and locations](https://create.roblox.com/docs/scripting/locations). [Data model](https://create.roblox.com/docs/projects/data-model).

`RunContext` is a property of a `Script`. A `LocalScript` cannot use it. The default is `Legacy`. The property loads and saves.

The enum items are `Legacy`, `Server`, `Client`, and `Plugin`. None of those pages say the enum value itself is what replicates. Replication follows the container.

- **Legacy** runs with the old container rule. A `Script` runs on the server, and only in a server container such as ServerScriptService or Workspace. A `LocalScript` still runs on the client from its own location. Scripts in ServerScriptService are never replicated to clients. The pages do not say a Legacy script in Workspace is withheld from clients.
- **Server** runs only on the server. The locations page says it can also run in ReplicatedStorage. That container's contents replicate to clients, which is why the page calls it a poor place for a server script. The scripts guide says this mode ignores the parent. The locations table says scripts do not run in ServerStorage.
- **Client** runs only on the client. It can run in ReplicatedStorage, and that container replicates. It can also run in `StarterCharacterScripts` and `StarterPlayerScripts`. Those starter containers are copied to the client, and both the original and the copy run.
- **Plugin** runs as a descendant of a `Plugin`. The enum description also says plugin code runs regardless of container placement. No fetched page says whether a Plugin script replicates.

Changing `RunContext` while the script is running starts a fresh run under the new context if that is possible. The property page says the engine drops its references, and a thread that is still executing continues until it next yields or returns. The enum page says the change terminates any active threads.

The `Script` class page still says a script runs on the server, and only while it is a descendant of Workspace or ServerScriptService. The data model page still says a `Script` can only run on the server. The scripts guide says there are three run contexts and does not name `Plugin`.

## Links
ReplicatedStorage · ServerScriptService · ServerStorage · Workspace · [[ModuleScripts]] · [[RunContext Property]] · [[Script vs LocalScript vs ModuleScript]] · [[Script Containers and Where Code Runs]] · [[Studio Plugins]]
