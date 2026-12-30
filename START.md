# Start your own tracker

[Overview](README.md) · [Methodology](METHOD.md) · [License](LICENSE)

Use this Apache-2.0 template to keep a public record of your own improvements. Python 3.10 or newer is all you need. The tool runs offline and has no third-party dependencies.

## Make an empty copy

From a local copy of this project, run

```sh
python3 -B tracker.py --init-fork ../my-tracker
```

This creates a **new directory** with empty records, fresh pages, the tool, tests and license. It refuses an existing destination. It leaves the source and its Git history alone. You can also use an unused sibling directory when working from a GitHub fork. Review the empty copy before bringing its files into your own branch. Remove any inherited project-specific package notes from that branch.

```sh
cd ../my-tracker
python3 -B tracker.py --check
python3 -B -m unittest -v
```

## Add a contribution

Edit [contributions.json](contributions.json). Start with an object keyed by the upstream repository and pull request number. Replace every placeholder below with a verified public value before writing the pages.

```json
{
  "owner/project#42": {
    "title": "Public pull request title",
    "pull_request": "https://github.com/owner/project/pull/42",
    "head_commit": "full lowercase Git commit ID",
    "status": "open",
    "merge_commit": null,
    "release": null,
    "deployment": "unverified"
  }
}
```

Use `open`, `draft`, `closed` or `merged`. Record the actual merge commit for a merge. A release check adds `tag`, `url`, `tag_commit`, `comparison` and a boolean `included` inside `release`. Leave it null until checked. Optional `measurements` on a merged change are a list of records like this illustrative example.

```json
{
  "workload": "Complete CLI check",
  "measured_pairs": 20,
  "median_cpu_time": {"unit": "ms", "before": 50, "after": 44, "reduction_percent": 12},
  "limitations": "One input and one machine."
}
```

```sh
python3 -B tracker.py --write
python3 -B tracker.py --check
```

The renderer refreshes the overview, register, benchmarks, releases, diagram and pending impact summary. Edit the JSON source instead of those pages. If you add a `PACKAGES.md` with public package evidence, the release page links it. Check every upstream source and preview the diff yourself. Local checks cannot verify remote facts. Extend the evidence model and tests before recording deployment or electricity credit.

## Use spare AI capacity responsibly

AI assistance is optional. Nothing here schedules work, contacts maintainers, pushes code or merges changes. If you opt in, set a budget within your existing allowance. Stop when it runs out. Never buy overages or use alternate accounts to evade limits.

Take one invited issue at a time. Check for active claims and duplicate work. Follow project rules and disclose assistance. Keep credentials away from builds and tests. Avoid bulk reports, repeated comments and unsolicited outreach.

Require explicit owner approval before publishing each change. Review the author and committer identities, files, metadata and links for personal information and secrets. Never auto-merge. Keep private notes and estimates out of the public record.
