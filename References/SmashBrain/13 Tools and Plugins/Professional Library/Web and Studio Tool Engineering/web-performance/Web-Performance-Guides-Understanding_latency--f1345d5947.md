---
title: MDN — Understanding latency
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Understanding_latency
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 181fd7f494a17831b4f7f8cfe86e87ed26df38d0ebf354dea6de2252dd0cf201
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 890
---

# MDN — Understanding latency

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Understanding_latency) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/understanding_latency/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/understanding_latency/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Latency** is the time it takes for a packet of data to travel from source to a destination. In terms of performance optimization, it's important to optimize to reduce causes of latency and to test site performance emulating high latency to optimize for users with lousy connections. This article explains what latency is, how it impacts performance, how to measure latency, and how to reduce it.

## What is Latency?

Latency is generally considered to be the amount of time it takes from when a request is made by the user to the time it takes for the response to get back to that user. On a first request, for the first 14Kb bytes, latency is longer because it includes a [DNS](https://developer.mozilla.org/en-US/docs/Glossary/DNS) lookup, a [TCP handshake](https://developer.mozilla.org/en-US/docs/Glossary/TCP%20handshake), the secure [TLS](../glossary/Glossary-TLS--e0a20952b0.md) negotiation. Subsequent requests will have less latency because the connection to the server is already set.

Latency describes the amount of delay on a network or Internet connection. Low latency implies that there are no or almost no delays. High latency implies that there are many delays. One of the main aims of improving performance is to reduce latency.

The latency associated with a single asset, especially a basic HTML page, may seem trivial. But websites generally involve multiple requests: the HTML includes requests for multiple CSS, scripts, and media files. The greater the number and size of these requests, the greater the impact of high latency on user experience.

On a connection with low latency, requested resources will appear almost immediately. On a connection with high latency, there will be a discernible delay between the time that a request is sent, and the resources are returned. We can determine the amount of latency by measuring the speed with which the data moves from one network location to another.

Latency can be measured one way, for example, the amount of time it takes to send a request for resources, or the length of the entire round-trip from the browser's request for a resource to the moment when the requested resource arrives at the browser.

## Network throttling

To emulate the latency of a low bandwidth network, you can use developer tools and switch to a lower end network connection.

[Source image: Emulate latency by emulating throttling](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Understanding_latency/emulate_latency.png)

In the developer tools, under the network table, you can switch the throttling option to 2G, 3G, etc. Different browser developer tools have different preset options, the characteristics emulated include download speed, upload speed, and minimum latency, or the minimum amount of time it takes to send a packet of data. The approximate values of some presets include:

| Selection      | Download speed | Upload speed | Minimum latency (ms) |
| -------------- | -------------- | ------------ | -------------------- |
| GPRS           | 50 kbps        | 20 kbps      | 500                  |
| Regular 2G     | 250 kbps       | 50 kbps      | 300                  |
| Good 2G        | 450 kbps       | 150 kbps     | 150                  |
| Regular 3G     | 750 kbps       | 250 kbps     | 100                  |
| Good 3G        | 1.5 Mbps       | 750 kbps     | 40                   |
| Regular 4G/LTE | 4 Mbps         | 3 Mbps       | 20                   |
| DSL            | 2 Mbps         | 1 Mbps       | 5                    |
| Wi-Fi          | 30 Mbps        | 15 Mbps      | 2                    |

## Network Timings

Also, on the network tab, you can see how long each request took to complete. We can look at how long a 267.5Kb SVG image asset took to download.

[Source image: The time it took for a large SVG asset to load.](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Understanding_latency/latencymlw.png)

When a request is in a queue, waiting for a network connection it is considered **blocked**. Blocking happens when there are too many simultaneous connections made to a single server over HTTP. If all connections are in use, the browser can't download more resources until a connection is released, meaning those requests and resources are blocked.

**DNS resolution** is the time it took to do the [DNS](https://developer.mozilla.org/en-US/docs/Glossary/DNS) lookup. The greater the number of [hostnames](https://developer.mozilla.org/en-US/docs/Web/API/URL/hostname), the more DNS lookups need to be done.

**Connecting** is the time it takes for a [TCP handshake](https://developer.mozilla.org/en-US/docs/Glossary/TCP%20handshake) to complete. Like DNS, the greater the number of server connections needed, the more time is spent creating server connections.

The **[TLS](../glossary/Glossary-TLS--e0a20952b0.md) handshake** is how long it took to set up a secure connection. While a TLS handshake does take longer to connect than an insecure connection, the additional time needed for a secure connection is worth it.

**Sending** is the time taken to send the HTTP request to the server.

**Waiting** is disk latency, the time it took for the server to complete its response. Disk latency used to be the main area of performance concern. However, server performance has improved as computer memory, or CPU, has improved. Depending on the complexity of what is needed from the server, this can still be an issue.

**Receiving** is the time it takes to download the asset. The receiving time is determined by a combination of the network capacity and the asset file size. If the image been cached, this would have been nearly instantaneous. Had we throttled, receiving could have been 43 seconds!

## Measuring latency

**Network latency** is the time it takes for a data request to get from the computer making the request, to the computer responding. Including the time it takes for a byte of data to make it from the responding computer back to the requesting computer. It is generally measured as a round trip delay.

**Disk latency** is the time it takes from the moment a computer, usually a server, receives a request, to the time the computer returns the response.
