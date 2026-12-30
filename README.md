# Performance and Energy Savings

**0 MWh credited in verified electricity savings.** Actual savings remain unknown. Two changes have shipped, but we still need evidence of how often the affected workloads run and how their electricity use changed.

## Goal

Reduce unnecessary computation, allocations and data movement in widely used open-source software. We look for small changes that maintainers welcome, especially in operations that repeat across requests, nodes or clients. We check correctness and maintainability alongside speed and resource use.

## Electricity savings and evidence

| Evidence stage | Current status |
|---|---|
| Measured workload performance | Four merged contributions with published benchmarks and limitations |
| Released versions containing changes | Two changes in [Archy v0.73.0](https://github.com/hslee16/Archy/releases/tag/v0.73.0). The other two are absent from the latest releases checked. |
| Deployment and use of affected workloads | Unverified |
| Verified realized electricity savings credited | **0 MWh** pending evidence |

Net electricity savings are the primary measure of success. The [impact summary](impact.json) records the amount credited separately from actual savings, which remain unknown. The [machine-readable register](contributions.json) links each change to its upstream evidence, including exact merge commits and release comparisons where available.

### Archy package provenance

[PyPI’s publication records for Archy 0.73.0](https://pypi.org/project/archy/0.73.0/#files) link both packages to [the release commit](https://github.com/hslee16/Archy/commit/04a3d6a169d93a470f2709c049c83cc5e38d681a) containing #2097 and #2098. They establish which files were published. Installation and workload frequency remain unknown.

| File | SHA-256 |
|---|---|
| [Wheel](https://pypi.org/integrity/archy/0.73.0/archy-0.73.0-py3-none-any.whl/provenance) | `2ccda1a6d7a8d00c0f893c6285da88e0c5b11370e42fd0186697fcb1406269c0` |
| [Source distribution](https://pypi.org/integrity/archy/0.73.0/archy-0.73.0.tar.gz/provenance) | `46e56cc2c5695bbaed148659c1b6ce1c37edb09cccf06d4a99be7c24ae6b8946` |

## Selected merged performance results

These measurements come from the linked pull requests. Each row compares median CPU time for the same workload before and after the change.

| Upstream change | Workload | Median CPU time | Scope and limitations |
|---|---|---|---|
| [govex #478](https://github.com/govex-go/govex/pull/478) | Website and Icons CLI checks | Website 149.86 → 72.95 ms (−51.3%). Icons 5,136.28 → 3,850.66 ms (−25.0%). | 28 alternating pairs per workload, including startup and exit. The invalid one-file control showed no reliable change. |
| [Archy #2097](https://github.com/hslee16/Archy/pull/2097) | Django 5.2.9 combined check and contracts | 8.949 → 5.072 s (−43.33%) | 12 measured pairs. Standalone control timings varied. |
| [Archy #2098](https://github.com/hslee16/Archy/pull/2098) | Django CLI module move | 12.216 → 8.360 s (−31.57%) | 10 measured pairs. Add-only calls may cost slightly more. No MCP speedup established. |
| [ast-grep #3247](https://github.com/ast-grep/ast-grep/pull/3247) | Query over pre-parsed TypeScript compiler sources | 300.6 → 249.6 ms (−17.0%) | 50 measured pairs. End-to-end CLI results including parsing were inconclusive. |

## Contribution activity

These counts describe work in progress. They carry no electricity credit.

| Metric | Verified count |
|---|---:|
| Contributions submitted | 28 |
| Upstream projects | 17 |
| Merged | 4 |
| Open for review | 22 |
| Draft | 2 |

## Contribution register

The register includes every submission in this effort, including regression tests, accessibility improvements and other changes with no performance claim. Each entry links to the upstream pull request. Release checks cover the named versions.

| Project | Pull request | Status | Release | Deployment |
|---|---|---|---|---|
| ast-grep/ast-grep | [#3247: perf(config): skip stopBy checks and recursion on leaves in has](https://github.com/ast-grep/ast-grep/pull/3247) | merged | Absent from [0.51.4](https://github.com/ast-grep/ast-grep/releases/tag/0.51.4) | unverified |
| ast-grep/ast-grep | [#3250: perf(core): borrow the empty capture environment during find](https://github.com/ast-grep/ast-grep/pull/3250) | open | Awaiting merge | unverified |
| ast-grep/ast-grep | [#3255: perf(config): stop nthChild scans once the position is decided](https://github.com/ast-grep/ast-grep/pull/3255) | open | Awaiting merge | unverified |
| avajs/ava | [#3548: Make the watch mode delay after file changes configurable](https://github.com/avajs/ava/pull/3548) | draft | Awaiting merge | unverified |
| avajs/ava | [#3550: Allow snapshotDir to select a directory per test file](https://github.com/avajs/ava/pull/3550) | draft | Awaiting merge | unverified |
| commitizen-tools/commitizen | [#2171: feat(changelog): support sorting entries by scope](https://github.com/commitizen-tools/commitizen/pull/2171) | open | Awaiting merge | unverified |
| coveragepy/coveragepy | [#2484: Make the HTML report keyboard help toggle focusable](https://github.com/coveragepy/coveragepy/pull/2484) | open | Awaiting merge | unverified |
| coveragepy/coveragepy | [#2487: Expose coverage status on HTML line numbers for screen readers](https://github.com/coveragepy/coveragepy/pull/2487) | open | Awaiting merge | unverified |
| danger/danger-js | [#1580: Preserve nonzero subprocess exit codes when reporting failures](https://github.com/danger/danger-js/pull/1580) | open | Awaiting merge | unverified |
| danger/danger-js | [#1581: Use the reviewed Bitbucket Server head in the comment footer](https://github.com/danger/danger-js/pull/1581) | open | Awaiting merge | unverified |
| gofiber/fiber | [#5305: 🧹 chore: skip repeated target processing for redirects without captures](https://github.com/gofiber/fiber/pull/5305) | open | Awaiting merge | unverified |
| govex-go/govex | [#478: perf(cli): skip formatting discarded Go in govex check](https://github.com/govex-go/govex/pull/478) | merged | Absent from [v0.4.0](https://github.com/govex-go/govex/releases/tag/v0.4.0) | unverified |
| hslee16/Archy | [#2097: perf(check): reuse the layer graph for derived contracts](https://github.com/hslee16/Archy/pull/2097) | merged | [v0.73.0](https://github.com/hslee16/Archy/releases/tag/v0.73.0) | unverified |
| hslee16/Archy | [#2098: perf(simulate): reuse the CLI scan for module moves](https://github.com/hslee16/Archy/pull/2098) | merged | [v0.73.0](https://github.com/hslee16/Archy/releases/tag/v0.73.0) | unverified |
| less/less.js | [#4595: perf: avoid splitting the source prefix for every source map entry](https://github.com/less/less.js/pull/4595) | open | Awaiting merge | unverified |
| less/less.js | [#4596: fix: preserve selector locations in source maps for nested media queries](https://github.com/less/less.js/pull/4596) | open | Awaiting merge | unverified |
| markedjs/marked | [#4597: perf: skip reference checks for text without an opening bracket](https://github.com/markedjs/marked/pull/4597) | open | Awaiting merge | unverified |
| markedjs/marked | [#4617: perf: skip repeated padding checks in table cells](https://github.com/markedjs/marked/pull/4617) | open | Awaiting merge | unverified |
| Myriad-Dreamin/tinymist | [#2830: feat(textmate): highlight Typst term lists](https://github.com/Myriad-Dreamin/tinymist/pull/2830) | open | Awaiting merge | unverified |
| neul-labs/fast-litellm | [#160: fix: preserve component names in performance CSV exports](https://github.com/neul-labs/fast-litellm/pull/160) | open | Awaiting merge | unverified |
| prettier/prettier | [#20924: Split Markdown text on whitespace and CJK characters in one pass](https://github.com/prettier/prettier/pull/20924) | open | Awaiting merge | unverified |
| prettier/prettier | [#20926: Avoid redundant child and sibling lookups in the HTML printer](https://github.com/prettier/prettier/pull/20926) | open | Awaiting merge | unverified |
| prettier/prettier | [#20927: Skip PostCSS metadata when calculating CSS source locations](https://github.com/prettier/prettier/pull/20927) | open | Awaiting merge | unverified |
| psf/black | [#6012: Test root-anchored force-exclude when formatting a nested package](https://github.com/psf/black/pull/6012) | open | Awaiting merge | unverified |
| reviewdog/reviewdog | [#3088: cli: exit with code 2 for invalid reporter, format, and diff options](https://github.com/reviewdog/reviewdog/pull/3088) | open | Awaiting merge | unverified |
| sharkdp/bat | [#4373: Speed up escape sequence searches in long ASCII text](https://github.com/sharkdp/bat/pull/4373) | open | Awaiting merge | unverified |
| sveltejs/language-tools | [#3381: feat: offer `$state` quick fixes for `non_reactive_update`](https://github.com/sveltejs/language-tools/pull/3381) | open | Awaiting merge | unverified |
| sveltejs/language-tools | [#3382: feat(svelte-check): support --preserve-watch-output](https://github.com/sveltejs/language-tools/pull/3382) | open | Awaiting merge | unverified |

## Evidence and energy accounting

1. **Verify behavior.** Reproduce the workload on the upstream baseline and candidate. Check output parity, edge cases, common controls and regression tests.
2. **Measure the complete operation.** Compare paired runs after warmup. Report CPU time, latency, allocations, memory, sample counts and uncertainty where available.
3. **Verify release inclusion.** Record the exact merge commit and the first tagged release verified to contain it. Check the commit history and release notes.
4. **Establish actual use.** Look for evidence that the affected versions and workloads run in practice. Downloads and stars alone cannot establish execution frequency.
5. **Credit net electricity savings.** Require workload frequency and a defensible energy measurement or model. State the period, assumptions and uncertainty. Include regressions and avoid double-counting overlapping improvements.

## Direction

Prioritize high-frequency operations in infrastructure and developer tools. Follow accepted changes through releases and deployment, updating this register as evidence changes. We credit upstream projects and maintainers and disclose AI assistance in contributions.
