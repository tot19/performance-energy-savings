# How we verify impact

[Overview](README.md) · [Benchmarks](EVIDENCE.md) · [Release checks](RELEASES.md) · [Start your own tracker](START.md)

## Choose work that repeats

A parser can run on every edit. A server can repeat the same work for every request or connected client. Look for evidence that people use the particular path, then rank candidates by CPU time saved per operation, execution frequency and adoption of affected versions. Record which inputs are unknown. A project's popularity alone tells us little about the traffic on one path.

We look for small changes that maintainers welcome in widely used developer tools and infrastructure. Removing redundant computation, allocations or data movement should keep the code understandable. Confirm the license, contribution and AI rules, a current invitation, and the absence of another active solution. Credit upstream maintainers and disclose AI assistance.

## Test the whole operation

1. Reproduce the behavior on current upstream. Add regression tests. Check outputs, supported interfaces, edge cases and common workloads.
2. Profile the hot path before editing and after. Use the shipped build or its release configuration. Keep input, dependencies, flags and hardware fixed.
3. Warm up both builds. Alternate baseline and candidate order. Report paired CPU and elapsed times, sample count, spread and absolute and relative changes. Check controls and repeat surprises.
4. Separate cumulative allocation, temporary peak and retained memory. Include regressions and costs in the decision. For a performance change we require a reliable reduction of at least 10% in the complete affected operation. A helper benchmark alone cannot establish this.

For example, a query over an existing syntax tree can get faster while parsing still dominates a fresh CLI invocation. State which operation the benchmark timed. Keep tests, accessibility work and features in the register without assigning them an energy benefit.

## Follow the change into use

Check the merge commit against the first release tag verified to include it. Inspect the merge base, release notes and relevant files for reversions or backports. Link the exact comparison and package provenance when available. A published archive establishes availability. To establish use, find evidence of the version, workload, operation count and observation period. Downloads and stars cannot supply that count.

## Keep three quantities separate

| Quantity | Evidence needed |
|---|---|
| CPU time per operation | Reproducible matched runs of the named workload |
| Modeled potential | Explicit low, central and high scenarios for workload frequency and energy per operation, with assumptions and uncertainty |
| Metered net savings | Comparable baseline and candidate energy readings, a defined measurement boundary, and verified use over the period |

A watt measures power. A joule measures energy. For a matched workload, subtract candidate joules per operation from baseline joules per operation, multiply by verified operations and divide by 3.6 billion to convert joules to MWh. Include extra work, regressions and uncertainty. Keep overlapping improvements from counting the same operation twice.

Compare equivalent work on the same release tree with only the relevant change reversed. Include unchanged runs to estimate measurement noise. Distinguish whole-host readings from CPU package readings. A processor's power rating cannot substitute for measured energy.

The [impact summary](impact.json) keeps the amount credited separate from actual net savings. We require evidence of deployment and frequency plus defensible energy measurements or a validated model for the observed period. Identify modeled results separately from metered results. The starter tracks pending evidence only. It never awards credit automatically.
