---
title: Rate limits and throttling — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud/guides/data-stores/throttling.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/data-stores/throttling.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rate limits and throttling

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/data-stores/throttling.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The below limits apply only to [Open Cloud v1](https://create.roblox.com/docs/cloud/reference/features/storage#Datastores_ListDatastoresAsync) endpoints. For [Open Cloud v2](https://create.roblox.com/docs/cloud/reference/features/storage#Cloud_ListDataStores) rate limits, see [Data store error codes and limits](../../../cloud-services/data-stores/error-codes-and-limits.md#access-limits).



The [Data Stores API](https://create.roblox.com/docs/cloud/reference/features/storage) enforces two types of throttling: **requests per minute** and **throughput**. Each game allows a certain number of requests per minute and a certain amount of data per minute. These limits are enforced for the universe (experience / game) regardless of the number of API keys used.

Unlike the Engine API, these limits do **not** scale based on user count. Exceeding either one causes the endpoint to return `429 Too Many Requests`.

## Legacy standard data stores throttling limits

These limits apply to the legacy `/datastores/v1/` endpoints.

<table>
  <thead>
    <tr>
      <th>Request type</th>
      <th>Method</th>
      <th>Throttle limits</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Write</td>
      <td>
        <ul>
          <li>Create Data Store Entry</li>
          <li>Delete Data Store Entry</li>
          <li>Update Data Store Entry</li>
          <li>Increment Data Store Entry</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>10 MB/minute/universe write throughput</li>
          <li>300 requests/minute/universe</li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>Read</td>
      <td>
        <ul>
          <li>List Data Stores</li>
          <li>List Data Store Entries</li>
          <li>Get Data Store Entry</li>
          <li>List Data Store Entry Revisions</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>20 MB/minute/universe read throughput</li>
          <li>300 requests/minute/universe</li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>Delete</td>
      <td>
        <ul>
          <li>Delete Data Store</li>
          <li>Undelete Data Store</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>300 requests/minute/universe</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## Legacy ordered data stores throttling limits

These limits apply to the legacy `/ordered-data-stores/v1/` endpoints.

<table>
  <thead>
    <tr>
      <th>Request type</th>
      <th>Method</th>
      <th>Throttle limits</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Write</td>
      <td>
        <ul>
          <li>Create Ordered Data Store Entry</li>
          <li>Delete Ordered Data Store Entry</li>
          <li>Update Ordered Data Store Entry</li>
          <li>Increment Ordered Data Store Entry</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>300 requests/minute/universe</li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>Read</td>
      <td>
        <ul>
          <li>List Ordered Data Store Entries</li>
          <li>Get Ordered Data Store Entry</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>300 requests/minute/universe</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

Related: [Subject index](../../../../Indexes/cloud.md) · [Reference home](../../../../INDEX.md)
