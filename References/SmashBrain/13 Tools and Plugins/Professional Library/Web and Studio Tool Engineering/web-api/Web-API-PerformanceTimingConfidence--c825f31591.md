---
title: MDN — PerformanceTimingConfidence
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 042d87151a8425e241476c9a3a95e45a14804eacc4be8ba1d7204455b40dfebb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 748
upstream_status:
- experimental
---

# MDN — PerformanceTimingConfidence

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) · [PerformanceNavigationTiming: confidence property](Web-API-PerformanceNavigationTiming-confidence--2590d889e4.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancetimingconfidence/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancetimingconfidence/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceTimingConfidence`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence)

The **`PerformanceTimingConfidence`** interface provides access to information that indicates whether a performance record reflects typical application performance, or is likely affected by external factors.

The `PerformanceTimingConfidence` object for each navigation timing entry is accessed via the [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) interface's [confidence](Web-API-PerformanceNavigationTiming-confidence--2590d889e4.md) property.

## Instance properties

- [PerformanceTimingConfidence.randomizedTriggerRate](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/randomizedTriggerRate) *[read-only]* *[experimental]*
  - : A number indicating how often noise is applied when exposing the `value`.
- [PerformanceTimingConfidence.value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value) *[read-only]* *[experimental]*
  - : An enumerated value indicating a broad confidence measure of whether a performance record reflects typical application performance, or is likely affected by external factors.

## Instance methods

- [PerformanceTimingConfidence.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `PerformanceTimingConfidence` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

If a website has loaded after a browser "cold start" or session restore, its pages may load more slowly as a result.
This can cause a significant difference between real-world dashboard metrics and performance observations in page profiling tools, making it hard for a developer to understand whether a performance issue is a legitimate concern or an outlier caused by external factors.

The `PerformanceTimingConfidence` interface allows developers to compensate for this problem by returning a browser estimate (in the [value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value) property) of the likelihood that a returned performance record represents typical application performance.
This is a value of either `"low"` or `"high"`, indicating the browser's confidence in the measurement.

> [!NOTE]
> Device factors such as CPU do not contribute to the performance assessment. Other factors than browser "cold start" and session restore may be taken into account in future updates.

To reduce the possibility of using the value for fingerprinting, noise is added to the estimate, meaning the `value` will deliberately be wrong for some proportion of results.
The trigger rate for the noise is given in the [randomizedTriggerRate](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/randomizedTriggerRate) property.

Since this can vary across records, per-record weighting is needed to recover unbiased aggregates, to improve data consistency, reduce the number of compound errors, and generally to produce a baseline against which the measured results can be evaluated.

### Using the data

You should use the data as follows to extract meaningful information from the randomized values:

1. When collecting [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) records, collect [randomizedTriggerRate](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/randomizedTriggerRate) and [value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value) for each record.
2. When computing statistics such as 75th-percentile [Largest contentful paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest_contentful_paint) or mean [page load time](https://developer.mozilla.org/en-US/docs/Glossary/page%20load%20time), apply the weighting formulas explained below instead of a plain average — this gives you separate, corrected metrics for "typical" loads vs. "degraded" loads.
3. Use the "high" confidence mean/percentile as your "real" performance baseline, and use the "low" one to understand what typical data looks like in cold-start scenarios.

The procedures below illustrate how weighting based on `value` can be applied before computing summary statistics based on the confidence data.

#### Computing debiased means

To compute debiased means for both [`high` and `low` values](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value#value):

1. For each record:
   - Let `p` be the record's [randomizedTriggerRate](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/randomizedTriggerRate).
   - Let `c` be the record's [value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value).
   - Let `R` be `1` when `c` is `high`, otherwise `0`.
2. Compute per-record weight `w` based on `c`:
   - For estimating the `high` mean: `w = (R - (p / 2)) / (1 - p)`.
   - For estimating the `low` mean: `w = ((1 - R) - (p / 2)) / (1 - p)`.
     > [!NOTE]
     > `w` may be negative for some records; you should keep every record.
   - Let `weighted_duration = duration * w` (see [duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md)).
3. Let `total_weighted_duration` be the sum of the `weighted_duration` values across all records.
4. Let `sum_weights` be the sum of the `w` values across all records.
5. Let `debiased_mean = total_weighted_duration / sum_weights`, provided `sum_weights` is not near zero.

#### Computing debiased percentiles

To compute debiased percentiles for both `high` and `low`:

1. Follow the [computing debiased means](#computing_debiased_means) steps to compute a per-record weight `w`.
2. Let `sum_weights` be the sum of the `w` values across all records.
3. Let `sorted_records` be all records sorted by duration in ascending order.
4. For a desired percentile (0-100), compute `q = percentile / 100.0`.
5. Walk `sorted_records` and for each record:
   - Compute cumulative weight `cw` per-record: `cw = sum_{i: duration_i <= duration_j} w_i`.
   - Compute debiased cumulative distribution function per-record: `cdf = cw / sum_weights`.
6. Find the first index `idx` where `cdf >= q`.
   - If `idx` is `0`, return `duration` for `sorted_records[0]`.
   - If no such `idx` exists, return `duration` for `sorted_records[n]`.
7. Compute interpolation fraction:
   - Let `lower_cdf` be `cdf` for `sorted_records[idx-1]`.
   - Let `upper_cdf` be `cdf` for `sorted_records[idx]`.
   - if `lower_cdf = upper_cdf`, return `duration` for `sorted_records[idx]`.
   - Otherwise:
     - Let `ifrac = (q - lower_cdf) / (upper_cdf - lower_cdf)`.
     - Let `lower_duration` be `duration` for `sorted_records[idx-1]`.
     - Let `upper_duration` be `duration` for `sorted_records[idx]`.
     - Return `lower_duration + (upper_duration - lower_duration) * ifrac`.

## Examples

### Basic usage

This example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) to retrieve confidence data from observed [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) entries.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    console.log(
      `${entry.name} confidence: ${entry.confidence.value}`,
      `Trigger rate: ${entry.confidence.randomizedTriggerRate}`,
    );
  });
});

observer.observe({ type: "navigation", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence)

## See also

- [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md)
