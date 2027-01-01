# Impact and benchmarks

[Overview](README.md) · [Impact data](impact.json) · [How we measure](METHOD.md) · [Release checks](RELEASES.md)

**0 MWh credited · Actual savings unknown**

We have workload measurements for 8 merged changes and verified release inclusion for 4 changes. Deployment, execution frequency and net electricity use remain unverified. Modeled potential and metered net savings are both unknown.

Each link leads to the upstream measurements. Times are medians for the same operation before and after the change. A negative change means the operation used less CPU time.

| Source | Workload | CPU time | Pairs | Limits and controls |
|---|---|---|---:|---|
| [ast-grep #3247](https://github.com/ast-grep/ast-grep/pull/3247) | Query over pre-parsed TypeScript compiler sources | 300.6 → 249.6 ms (−17.0%) | 50 | CLI results including parsing were inconclusive. |
| [fiber #5305](https://github.com/gofiber/fiber/pull/5305) | Fixed redirect handler, /map to /static/map.html | 1,006.1 → 781.9 ns (−22.3%) | 32 | Two fewer allocations per call. Including in-memory HTTP processing, elapsed time fell 7.6%. |
| [fiber #5305](https://github.com/gofiber/fiber/pull/5305) | Fixed redirect handler, / to /meta | 950.0 → 717.3 ns (−24.5%) | 32 | In-memory HTTP elapsed time fell 7.8%. Wildcard redirects may cost slightly more. |
| [fiber #5329](https://github.com/gofiber/fiber/pull/5329) | Fixed rewrite of the root path in a single-rule GET handler | 465 → 337 ns (−27.5%) | 22 | In 44 pairs with a longer list, the first wildcard cost 17 ns more. Rule order matters. |
| [fiber #5330](https://github.com/gofiber/fiber/pull/5330) | In-process GET matching api.example.com | 441 → 335 ns (−24.0%) | 44 | No network I/O. A separate test binary showed 9 ns more CPU for requests without domains. |
| [govex #478](https://github.com/govex-go/govex/pull/478) | Website CLI check, 37 files | 149.86 → 72.95 ms (−51.3%) | 28 | Includes startup and exit. The invalid one-file control showed no reliable change. |
| [govex #478](https://github.com/govex-go/govex/pull/478) | Icons CLI check, 2,200 files | 5,136.28 → 3,850.66 ms (−25.0%) | 28 | Includes startup and exit. Retained heap was not measured. |
| [Archy #2097](https://github.com/hslee16/Archy/pull/2097) | Django 5.2.9 CLI check with contracts | 8.949 → 5.072 s (−43.33%) | 12 | Standalone control timings varied on a shared host. |
| [Archy #2098](https://github.com/hslee16/Archy/pull/2098) | Django CLI module move | 12.216 → 8.36 s (−31.57%) | 10 | Add-only calls may cost slightly more. No MCP speedup established. |
| [itertools #1185](https://github.com/rust-itertools/itertools/pull/1185) | 128×128 planar RGB to luma, three planes of borrowed rows | 78.34 → 51.57 µs (−34.2%) | 26 | Per tile on itertools 0.16.0 with the patch. Allocations matched. Contiguous slices and chaining only the second plane showed no clear benefit. The latest tag checked, v0.16.1, predates the merge. |
