# Less electricity for the same work

We help maintainers remove repeated work from open-source software and track how much electricity that saves.

**0 MWh credited · Actual savings unknown**

![5 merged changes with benchmarks, 2 changes released. Workload use and net electricity savings remain unknown.](impact.svg)

**[Start your own tracker →](START.md)** · [Impact & benchmarks](EVIDENCE.md) · [Contributions](CONTRIBUTIONS.md) · [Methodology](METHOD.md) · [Releases](RELEASES.md)

We track each fix from release to real use. To credit savings, we need a verified run count and the energy saved per run.

## CPU time on real workloads

| Workload | Median CPU time | Change |
|---|---:|---:|
| [ast-grep #3247](https://github.com/ast-grep/ast-grep/pull/3247) · Query over pre-parsed TypeScript compiler sources | 300.6 → 249.6 ms | **−17.0%** |
| [fiber #5305](https://github.com/gofiber/fiber/pull/5305) · Fixed redirect handler, /map to /static/map.html | 1,006.1 → 781.9 ns | **−22.3%** |
| [govex #478](https://github.com/govex-go/govex/pull/478) · Website CLI check, 37 files | 149.86 → 72.95 ms | **−51.3%** |

CPU time alone cannot tell us how much electricity a workload saved. [See controls, sample sizes and limits](EVIDENCE.md).

[43 contributions across 23 projects](CONTRIBUTIONS.md) · [Apache-2.0](LICENSE)
