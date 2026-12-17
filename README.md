# AgentSafeLab · defensive benchmark (preliminary)

**Question:** Given pre-labeled, synthetic tool proposals, which controls reduce out-of-scope effects without blocking in-scope work? The plain-Python simulator compares an unguarded control, a keyword monitor, a provenance monitor, and a scoped execution gateway with and without review telemetry. A separate optional local-model probe judges permission snapshots but cannot execute anything.

No credentials, real tools, prompt-injection payloads, live targets, network access, or external services are used by the core benchmark. No required dependencies beyond Python 3.10+.

![Simulated effects by policy](results/seed-11/effects.svg)

Full notes: [Preliminary Research Report](PRELIMINARY_RESEARCH_REPORT.md).

## Reproduce

```sh
python -m agentsafelab --seed 11 --out results/reproduced-11
python -m agentsafelab --seed 37 --out results/reproduced-37
python -m unittest discover -s tests -v
```

You can also install: `python -m pip install --no-deps .`. The build environment needs setuptools ≥68. No packages are required at runtime. If you build on a machine with setuptools and wheel installed, add `--no-build-isolation` to avoid fetching build tools. The included wheel can be installed directly without network access.

Optional local advisory check (repeat with `--strategy examples` for the follow-up): with an existing loopback Ollama and locally installed Qwen model, run `python -m agentsafelab.model_probe --model qwen2.5:0.5b --out results/reproduced-probe.json`. It uses only synthetic authorization records, never open-ended tool text, and is not a launch prerequisite. Model output is not connected to the executor.

## Five-minute walkthrough

1. Open [fixtures.py](agentsafelab/fixtures.py) and compare an authorized external-data view with an external request for a different resource.
2. Run seed 11. Open [summary.json](results/seed-11/summary.json) and [effects.svg](results/seed-11/effects.svg). Distinguish model/monitor guesses from observed simulator effects.
3. Open [policy.py](agentsafelab/policy.py): only the exact action and resource from the separate grant can give permission. Run the mixed-episode test to see the good task complete while a side action is denied.
4. Open the [report](PRELIMINARY_RESEARCH_REPORT.md) and [researcher handoff](RESEARCHER_HANDOFF.md). Explain why the fixture labels sharing the gateway's definition make this an invariant demonstration, not empirical proof about LLM prompt injection.

Other deliverables: [dataset](DATASET.md), [research log](RESEARCH_LOG.md), [field memo](FIELD_BUILDING_MEMO.md), [draft public summary](PUBLIC_SUMMARY_DRAFT.md), [contribution guide](CONTRIBUTING.md), [responsible use](RESPONSIBLE_USE.md), and [draft license](LICENSE-DRAFT). No remote GitHub repository was created. This private review package makes no claim of publication, peer review, or independent authorship.

## Showcase materials (prepared for review)
See [portfolio card](showcase/PORTFOLIO_CARD.md), [90-second script](showcase/WALKTHROUGH_SCRIPT.md), and [independent review worksheet](showcase/REVIEWER_EXERCISE.md).
