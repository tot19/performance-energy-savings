# Issue reports

[Overview](README.md) · [Contributions](CONTRIBUTIONS.md) · [Methodology](METHOD.md)

These reports describe reproducible problems. The linked pull requests identify who worked on each fix. Only [govex #478](https://github.com/govex-go/govex/pull/478) also appears in this tracker’s contribution count. Reports carry no electricity credit.

## Merged fixes

| Closed report | Problem | Fix |
|---|---|---|
| [Go Micro #5171](https://github.com/micro/go-micro/issues/5171) | Looking up a single RPC header copies the entire metadata map. | [#5174](https://github.com/micro/go-micro/pull/5174) · External contributor |
| [govex #465](https://github.com/govex-go/govex/issues/465) | The checker formats Go code it discards. | [#478](https://github.com/govex-go/govex/pull/478) · This project |
| [mcp-go #1669](https://github.com/mark3labs/mcp-go/issues/1669) | An empty cursor stops pagination early. | [#1683](https://github.com/mark3labs/mcp-go/pull/1683) · External contributor |
| [oapi-codegen #2776](https://github.com/oapi-codegen/oapi-codegen/issues/2776) | Generated clients bind fallback headers to a response that declares none. | [#2777](https://github.com/oapi-codegen/oapi-codegen/pull/2777) · External contributor |

## Open reports

All linked proposals below come from other contributors. Follow each link for the current review status.

| Report | Problem | Open proposal |
|---|---|---|
| [ARA #692](https://codeberg.org/ansible-community/ara/issues/692) | The latest hosts API runs nine extra SQL queries per host. | None verified |
| [Bubbles #1174](https://github.com/charmbracelet/bubbles/issues/1174) | Scrolling scans every search match for each visible line. | [#1175](https://github.com/charmbracelet/bubbles/pull/1175) |
| [code-review-graph #1398](https://github.com/tirth8205/code-review-graph/issues/1398) | Python caller queries miss a call through a package when `__all__` omits the function. | None verified |
| [Config File Validator #770](https://github.com/Boeing/config-file-validator/issues/770) | Formatting JSONC can move a value into a line comment and leave the file unreadable. | None verified |
| [Gin #5123](https://github.com/gin-gonic/gin/issues/5123) | With method checks enabled, Gin allocates an unused list of allowed methods when no route matches. | None verified |
| [isort #2938](https://github.com/PyCQA/isort/issues/2938) | File discovery resolves paths twice during skip checks. | [#2942](https://github.com/PyCQA/isort/pull/2942) |
| [kin-openapi #1555](https://github.com/getkin/kin-openapi/issues/1555) | Conversion to OpenAPI 3 makes a required upload optional. | [#1557](https://github.com/getkin/kin-openapi/pull/1557) |
| [kin-openapi #1561](https://github.com/getkin/kin-openapi/issues/1561) | Request validation writes an object filter default in Go map syntax or skips it when another query parameter is present. | None verified |
| [Lip Gloss #838](https://github.com/charmbracelet/lipgloss/issues/838) | Filtered tables scan from the first row for every cell. | [#841](https://github.com/charmbracelet/lipgloss/pull/841) |
| [Mongoose #17033](https://github.com/Automattic/mongoose/issues/17033) | Hydrating undeclared top-level fields triggers repeated checks for parent paths. | [#17036](https://github.com/Automattic/mongoose/pull/17036) |
| [rueidis #1117](https://github.com/redis/rueidis/issues/1117) | Cached GET and MGET can confuse nil and WRONGTYPE for a hash. | [#1126](https://github.com/redis/rueidis/pull/1126) |
| [tox #4862](https://github.com/tox-dev/tox/issues/4862) | Adding a dependency group can break an earlier version constraint. | [#4863](https://github.com/tox-dev/tox/pull/4863) |
| [zerolog #894](https://github.com/rs/zerolog/issues/894) | Logging an array of objects allocates memory for each element. | [#895](https://github.com/rs/zerolog/pull/895) |
| [zerolog #907](https://github.com/rs/zerolog/issues/907) | Logging multiline SQL repeats a redundant UTF-8 check for each ASCII byte after a newline. | [#909](https://github.com/rs/zerolog/pull/909) |

## Work merged through a maintainer PR

The coverage.py team closed [#2484](https://github.com/coveragepy/coveragepy/pull/2484) and [carried its three commits](https://github.com/coveragepy/coveragepy/pull/2488/commits) into [the maintainer’s replacement, #2488](https://github.com/coveragepy/coveragepy/pull/2488). The maintainer added a revision and [merged the keyboard accessibility fix](https://github.com/coveragepy/coveragepy/commit/15ed32a17132486bd14c57bd00f2578348569333). The register counts #2484 as closed. The maintainer’s PR is excluded from submission and merge totals.
