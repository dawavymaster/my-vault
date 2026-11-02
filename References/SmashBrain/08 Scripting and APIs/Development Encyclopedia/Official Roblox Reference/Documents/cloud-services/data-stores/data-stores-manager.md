---
title: Data Stores Manager — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud-services/data-stores/data-stores-manager.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud-services/data-stores/data-stores-manager.md
license: CC-BY-4.0 prose; MIT code samples
---

# Data Stores Manager

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud-services/data-stores/data-stores-manager.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

With the Data Stores Manager, you can browse and monitor your data stores, their key entries, and their storage usage directly on the Creator Hub.

## Access the Data Stores Manager



If you're the owner of a game or the group owner of a group-owned game, you already have full access to the Data Stores Manager by default.

To give members of your group access to the Data Stores Manager, you can [grant them one of the following permissions](../../projects/groups.md#roles-and-permissions):

- **<Translation keyName='Universe.DataStoresViewer.Label' />** lets them view the Data Stores Manager page in the Creator Hub.
- **<Translation keyName='Universe.DataStoresEditor.Label' />** lets them delete keys.
- **<Translation keyName='Universe.DataStoresDeleter.Label' />** lets them delete data stores.
- **<Translation keyName='Group.UniverseEditor.Label' />** gives them full access to all of the functionality of the Data Stores Manager.




To access the Data Stores Manager:

1. Select a game on the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
2. Go to **Configurations** > **Data stores manager**.

[Upstream media: Overview of Data Stores Manager page displaying the Summary section, the Data Stores list, and the Keys list.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/data/data-store/Data-Stores-Manager-Page.png)






The **Summary** section of the Data Stores Manager page includes the **Total Size** and the **Storage Limit** of your data stores. Total Size is calculated by adding the number of bytes consumed by all existing keys in your game, and Storage Limit is calculated based on your game's lifetime user count. For more information about storage limits, see [Limits](error-codes-and-limits.md#limits).

If your Total Size exceeds your Storage Limit, your **Est. Monthly Costs** will populate in your Summary and show an estimation of the impact of the usage that has gone over your quota. For tips on how to reduce your storage consumption, see [Best practices](best-practices.md).

## View data stores and keys



  If your game has more than 100 data stores, the data store size and number of keys won't be available in the Data Stores list.



The **Data Stores** list displays the name, size, and number of keys for all data stores in your game. You can filter this list by entering a prefix in the search bar.

To further drill down into each specific data store, you can:

- Select a data store from the data store list to display a list of all keys in that data store.
- Enter a prefix in the search bar to filter the list of keys. The prefix must start with the scope name.
- Select a key entry to display that key's value, metadata, version history, status, and when it was last updated.
- Select both a key entry and a version, and click **Compare versions** to compare the current key entry version with the version you selected.
- Select a previous version of a key and click **Revert** to go back to that version. You must have Edit permissions to do this. Reverting to a previous version conditionally updates the list and writes a new version with the value of the version you have previously selected.

[Upstream media: Comparison of two key entries in a data store.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/data/data-store/Data-Stores-Manager-Compare-Versions.png)

## Delete data stores and keys



When you schedule a data store for permanent deletion, that data store immediately becomes inaccessible. Any attempts to read or write to its entries will fail.



To schedule a data store or key for permanent deletion:

1. Select a game on the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
2. In the left-hand navigation, go to **Configurations** > **Data stores manager**.
3. Click the **Action** menu next to the item you want to delete.
4. Click **Mark for Deletion**.

There is a cooldown period between when you delete a data store or key and when that item is actually deleted. During this cooldown period, you can undo the deletion and restore the item to its normal state.

To restore a data store, click the **Action** menu next to the data store you want to restore and then click **Restore**, or call the [`UndeleteDataStore`](https://create.roblox.com/docs/cloud/reference/DataStore#Cloud_UndeleteDataStore) method from the Open Cloud API.

To restore a key, call the [UpdateAsync](../../reference/engine/classes/GlobalDataStore.md) method from the Engine API or the [`UpdateDataStoreEntry`](https://create.roblox.com/docs/cloud/reference/DataStoreEntry#Cloud_UpdateDataStoreEntry__Using_Universes_DataStores) method from the Open Cloud API.

Related: [Subject index](../../../Indexes/cloud-services.md) · [Reference home](../../../INDEX.md)
