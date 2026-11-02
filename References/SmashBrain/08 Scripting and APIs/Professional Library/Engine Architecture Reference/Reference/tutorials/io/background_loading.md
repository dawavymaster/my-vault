---
title: "Godot 4.7 - Background loading"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "io"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/io/background_loading.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/io/background_loading.rst) · [Unmodified local source](../../../Source%20Files/tutorials/io/background_loading.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Background loading


Commonly, games need to load resources asynchronously.
When switching the main scene of your game (e.g. going to a new
level), you might want to show a loading screen with some indication
that progress is being made, or you may want to load additional resources
during gameplay.

The standard load method
([ResourceLoader.load](../../classes/class_resourceloader.md) or GDScript's simpler
thread, making your game appear unresponsive while the resource is being loaded.

One way around this is using `ResourceLoader` to load resources asynchronously
in background threads.


## Using ResourceLoader


Generally, you queue requests to load resources for a path using
which will then be loaded in threads in the background.

You can check the status with
Progress can be obtained by passing an array variable via progress which will return
a one element array containing the percentage.

Finally, you retrieve loaded resources by calling

Once you call `load_threaded_get()`, either the resource finished loading in
the background and will be returned instantly or the load will block at this point like
`load()` would. If you want to guarantee this does not block,
you either need to ensure there is enough time between requesting the load and
retrieving the resource or you need to check the status manually.


## Example


This example demonstrates how to load a scene in the background.
We will have a button spawn an enemy when pressed.
The enemy will be `Enemy.tscn` which we will load on `_ready` and instantiate when pressed.
The path will be `"Enemy.tscn"` which is located at `res://Enemy.tscn`.

First, we will start a request to load the resource and connect the button:


```gdscript
const ENEMY_SCENE_PATH : String = "Enemy.tscn"

func _ready():
    ResourceLoader.load_threaded_request(ENEMY_SCENE_PATH)
    self.pressed.connect(_on_button_pressed)
```


```csharp
using Godot;

public partial class MyButton : Button
{
    private const string EnemyScenePath = "Enemy.tscn";

    public override void _Ready()
    {
        ResourceLoader.LoadThreadedRequest(EnemyScenePath);
        Pressed += OnButtonPressed;
    }
}
```

Now `_on_button_pressed` will be called when the button is pressed.
This method will be used to spawn an enemy.


```gdscript
func _on_button_pressed(): # Button was pressed.
    # Obtain the resource now that we need it.
    var enemy_scene = ResourceLoader.load_threaded_get(ENEMY_SCENE_PATH)
    # Instantiate the enemy scene and add it to the current scene.
    var enemy = enemy_scene.instantiate()
    add_child(enemy)
```


```csharp
private void OnButtonPressed() // Button was pressed.
{
    // Obtain the resource now that we need it.
    var enemyScene = (PackedScene)ResourceLoader.LoadThreadedGet(EnemyScenePath);
    // Instantiate the enemy scene and add it to the current scene.
    var enemy = enemyScene.Instantiate();
    AddChild(enemy);
}
```

Related: [Io hub](../../../Topic%20Hubs/Io.md) · [Library index](../../../INDEX.md) · [ResourceLoader](../../classes/class_resourceloader.md) · [@GDScript](../../classes/class_@gdscript.md)
