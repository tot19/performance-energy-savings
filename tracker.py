"""Build a small offline tracker from reviewed public contribution records."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import shutil


ROOT = Path(__file__).resolve().parent
TEMPLATE = ("LICENSE", "NOTICE", "START.md", "METHOD.md", "tracker.py", "test_tracker.py")
HOME = "[Overview](README.md)"
CREDIT = "verified_realized_electricity_savings_credited_mwh"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate JSON key")
    return result


def commit(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", value)


def text(value):
    # These fields appear in Markdown table cells. Keep them on one line.
    return (isinstance(value, str) and value.strip() and value.isprintable()
            and not re.search(r"[<>|\[\]\\]", value))


def validate(records):
    require(isinstance(records, dict), "Expected a register object")
    require(len({k.lower() for k in records}) == len(records), "Duplicate pull request")
    for key, item in records.items():
        require(re.fullmatch(r"[\w-]+/[\w.-]+#[1-9]\d*", key, re.ASCII), "Invalid PR key")
        fields = {"title", "pull_request", "head_commit", "status", "merge_commit", "release", "deployment"}
        require(isinstance(item, dict) and set(item) - {"measurements"} == fields, f"{key} fields")
        repo, number = key.split("#")
        url = f"https://github.com/{repo}"
        require(item["pull_request"] == f"{url}/pull/{number}", f"{key} URL mismatch")
        require(text(item["title"]) and commit(item["head_commit"]), f"{key} title or head")
        require(item["deployment"] == "unverified", "Deployment needs a reviewed evidence model")
        status = item["status"]
        require(status in ("draft", "open", "closed", "merged"), f"{key} status")
        merge, release = item["merge_commit"], item["release"]
        samples = item.get("measurements", [])
        require(isinstance(samples, list), f"{key} measurements")
        if status != "merged":
            require(merge is None and release is None and not samples, f"{key} is unmerged")
            continue
        require(commit(merge), f"{key} merge commit")
        if release is not None:
            require(isinstance(release, dict) and set(release) == {
                "tag", "included", "url", "tag_commit", "comparison"
            }, f"{key} release fields")
            tag, sha = release["tag"], release["tag_commit"]
            require(commit(sha) and type(release["included"]) is bool, f"{key} release")
            require(re.fullmatch(r"[\w./+-]+", tag, re.ASCII)
                    and release["url"] == f"{url}/releases/tag/{tag}"
                    and release["comparison"] == f"{url}/compare/{merge}...{sha}",
                    f"{key} release links")
        for sample in samples:
            require(isinstance(sample, dict) and set(sample) == {
                "workload", "measured_pairs", "median_cpu_time", "limitations"
            }, f"{key} measurement fields")
            pairs = sample["measured_pairs"]
            cpu = sample["median_cpu_time"]
            require(isinstance(cpu, dict) and set(cpu) == {
                "unit", "before", "after", "reduction_percent"
            }, f"{key} timing fields")
            before, after, percent = (cpu[k] for k in ("before", "after", "reduction_percent"))
            require(text(sample["workload"]) and text(sample["limitations"]), f"{key} scope")
            require(type(pairs) is int and pairs > 0 and cpu["unit"] in ("s", "ms", "µs", "ns"),
                    f"{key} units or pairs")
            require(all(type(x) in (int, float) and math.isfinite(x) for x in (before, after, percent))
                    and before > 0 and after >= 0
                    and abs(100 * (1 - after / before) - percent) <= 0.06, f"{key} CPU arithmetic")


def diagram(measured, shipped):
    stages = [("Benchmarked", f"{measured} merged"), ("Released", f"{shipped} shipped"),
              ("Workload use", "Unknown"), ("Net electricity", "Unknown")]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="896" height="146" '
             'viewBox="0 0 896 146" role="img" aria-labelledby="title desc">',
             '<title id="title">From code to electricity evidence</title>',
             '<desc id="desc">' + ". ".join(f"{k} {v}" for k, v in stages) + '.</desc>',
             '<rect width="896" height="146" rx="16" fill="#101e30"/>',
             '<path d="M112 30H784" stroke="#53697e" stroke-width="2" stroke-dasharray="4 5"/>',
             '<g font-family="system-ui, sans-serif" text-anchor="middle">']
    for i, (label, value) in enumerate(stages):
        ink = "#64ebc0" if i < 2 else "#ffcf8c"
        parts.extend([
            f'<g transform="translate({112 + 224*i} 30)">',
            f'<rect x="-22" y="-13" width="44" height="26" rx="13" fill="{ink}"/>',
            f'<text y="5" fill="#101e30" font-size="15" font-weight="700">0{i+1}</text>',
            f'<text y="47" fill="#d7e3ef" font-size="22">{label}</text>',
            f'<text y="88" fill="{ink}" font-size="30" font-weight="700">{value}</text></g>'])
    return "\n".join(parts + ["</g></svg>", ""])


def render(records, packages=False, reports=False):
    validate(records)
    counts = Counter(item["status"] for item in records.values())
    projects = len({k.split("#")[0].lower() for k in records})
    measured = sum(bool(x.get("measurements")) for x in records.values())
    shipped = sum(bool(x["release"] and x["release"]["included"]) for x in records.values())
    impact = {
        CREDIT: 0,
        "realized_electricity_savings_mwh": None,
        "evidence_status": "Insufficient evidence to credit savings. Actual net electricity savings are unknown.",
        "deployment_and_workload_use": "unverified",
        "merged_changes_with_workload_measurements": measured,
        "changes_in_verified_releases": shipped,
        "evidence": "contributions.json",
    }
    register, checks, results, highlights = [], [], [], {}
    for key, item in records.items():
        repo, num = key.split("#")
        pr = item["pull_request"]
        link = f"[{repo.split('/')[1]} #{num}]({pr})"
        state, release = item["status"], item["release"]
        version = {"closed": "Closed", "merged": "Unchecked"}.get(state, "Awaiting merge")
        if release:
            tag = f"[{release['tag']}]({release['url']})"
            verdict = "Included" if release["included"] else "Absent"
            version = tag if release["included"] else f"Absent from {tag}"
            checks.append(f"| {link} | {tag} | {verdict} | [Compare commits]({release['comparison']}) |")
        register.append(f"| {repo} | [#{num}: {item['title']}]({pr}) | {state} | {version} | unverified |")
        for sample in item.get("measurements", []):
            cpu = sample["median_cpu_time"]
            duration = f"{cpu['before']:,} → {cpu['after']:,} {cpu['unit']}"
            change = f"{-cpu['reduction_percent']:+}%".replace("-", "−")
            workload = sample["workload"]
            results.append(f"| {link} | {workload} | {duration} ({change}) | "
                           f"{sample['measured_pairs']} | {sample['limitations']} |")
            # Keep one example from each of the first three measured projects.
            highlights.setdefault(repo, f"| {link} · {workload} | {duration} | **{change}** |")

    landing = f"""# Less electricity for the same work

We help maintainers remove repeated work from open-source software and track how much electricity that saves.

**0 MWh credited · Actual savings unknown**

![{measured} merged changes with benchmarks, {shipped} changes released. Workload use and net electricity savings remain unknown.](impact.svg)

**[Start your own tracker →](START.md)** · [Impact & benchmarks](EVIDENCE.md) · [Contributions](CONTRIBUTIONS.md) · [Methodology](METHOD.md) · [Releases](RELEASES.md)

We track each fix from release to real use. To credit savings, we need a verified run count and the energy saved per run.
"""
    if highlights:
        landing += """
## CPU time on real workloads

| Workload | Median CPU time | Change |
|---|---:|---:|
""" + "\n".join(list(highlights.values())[:3]) + """

CPU time alone cannot tell us how much electricity a workload saved. [See controls, sample sizes and limits](EVIDENCE.md).
"""
    activity = f"{len(records)} contribution{'s' if len(records) != 1 else ''}"
    activity += f" across {projects} project{'s' if projects != 1 else ''}"
    landing += f"\n[{activity}](CONTRIBUTIONS.md) · [Apache-2.0](LICENSE)\n"
    require(len(landing.split()) <= 350 and landing.count("\n## ") <= 2, "Overview too long")
    reports_link = " · [Issue reports](REPORTS.md)" if reports else ""
    contributions = f"""# Contributions

{HOME} · [Public register as JSON](contributions.json) · [Release checks](RELEASES.md){reports_link}

**{activity}** · {counts['merged']} merged · {counts['open']} open for review · {counts['draft']} drafts · {counts['closed']} closed without merging

This register includes regression tests, accessibility improvements and other work with no performance claim. Submission and merge counts carry no electricity credit. The JSON register includes exact head and merge commits.

| Project | Pull request | Status | Release | Deployment |
|---|---|---|---|---|
"""
    evidence = f"""# Impact and benchmarks

{HOME} · [Impact data](impact.json) · [How we measure](METHOD.md) · [Release checks](RELEASES.md)

**0 MWh credited · Actual savings unknown**

We have workload measurements for {measured} merged changes and verified release inclusion for {shipped} changes. Deployment, execution frequency and net electricity use remain unverified. Modeled potential and metered net savings are both unknown.

Each link leads to the upstream measurements. Times are medians for the same operation before and after the change. A negative change means the operation used less CPU time.

| Source | Workload | CPU time | Pairs | Limits and controls |
|---|---|---|---:|---|
"""
    releases = f"""# Release checks

{HOME} · [Exact commits and source links](contributions.json) · [Methodology](METHOD.md)

Each comparison starts at the merge commit and ends at the commit for the named release. Check the history for reversions and backports. An absence applies only to the checked tag. Inclusion establishes availability. Installed versions and actual usage remain unknown.

| Change | Checked release | Result | Evidence |
|---|---|---|---|
"""
    release_page = releases + "\n".join(checks) + "\n"
    if packages:
        release_page += "\n[Package provenance and file digests →](PACKAGES.md)\n"
    return {
        "README.md": landing,
        "impact.json": json.dumps(impact, indent=2) + "\n",
        "impact.svg": diagram(measured, shipped),
        "CONTRIBUTIONS.md": contributions + "\n".join(register) + "\n",
        "EVIDENCE.md": evidence + "\n".join(results) + "\n",
        "RELEASES.md": release_page,
    }


def update(root, check):
    data = (root / "contributions.json").read_text(encoding="utf-8")
    pages = render(
        json.loads(data, object_pairs_hook=unique_object),
        packages=(root / "PACKAGES.md").is_file(),
        reports=(root / "REPORTS.md").is_file(),
    )
    static = ("METHOD.md", "START.md", "PACKAGES.md", "REPORTS.md")
    for name in static:
        if name in TEMPLATE or (root / name).is_file():
            pages[name] = (root / name).read_text(encoding="utf-8")
    for name, body in pages.items():
        require(not (root / name).is_symlink(), f"Refusing symlink {name}")
        if name.endswith(".md"):
            for target in re.findall(r"\]\(([^)]+)\)", body):
                if not target.startswith("https://"):
                    known_file = target in ("LICENSE", "contributions.json") and (root / target).is_file()
                    require(target in pages or known_file, f"Broken link in {name}: {target}")
    summary = root / "impact.json"
    if summary.exists():
        previous = json.loads(summary.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        require(isinstance(previous, dict), "Expected an impact object")
        expected = json.loads(pages["impact.json"])
        for field in ("merged_changes_with_workload_measurements", "changes_in_verified_releases"):
            previous.pop(field, None)
            expected.pop(field)
        require(previous == expected, "Review existing energy evidence before regenerating")
    for name, body in pages.items():
        path = root / name
        if check:
            require(path.read_text(encoding="utf-8") == body, f"Out of date: {name}")
        elif name not in static:
            path.write_text(body, encoding="utf-8")


def init_fork(destination):
    destination.mkdir()
    for name in TEMPLATE:
        shutil.copyfile(ROOT / name, destination / name)
    (destination / "contributions.json").write_text("{}\n", encoding="utf-8")
    update(destination, check=False)
    update(destination, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--init-fork", type=Path, metavar="NEW_DIRECTORY")
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--write", action="store_true")
    args = parser.parse_args()
    try:
        if args.init_fork:
            init_fork(args.init_fork)
        else:
            update(ROOT, args.check)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print("Tracker verified" if args.check else "Pages ready")
