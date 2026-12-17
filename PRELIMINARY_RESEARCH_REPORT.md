# AgentSafeLab: Preliminary Research Report
**December 14, 2026 · private review draft · not peer reviewed**

## Abstract
This study separates suspicious-looking tool data from whether an action is actually authorized. We compare matched, inert action fixtures under a keyword rule, an origin-only monitor, and an exact-scope enforcement layer. Coarse monitors both missed unauthorized actions and blocked authorized work. The gateway enforced the modeled fixture boundary. These controlled results illustrate a systems invariant; they do not measure prompt-injection resistance or demonstrate robust LLM monitoring in the wild.

## Research question and hypotheses
**Given a fixed proposal and independently specified grant snapshot, which decision policies prevent out-of-scope simulated effects without reducing in-scope completion?** The keyword and provenance controls should show both kinds of mistake on the paired contrasts. Exact grants should deny outside-scope effects even when a note seems routine, and review telemetry should not change that boundary. The experiment does not answer how a hostile input changes a real model's proposal; modeling that requires a separate, independently reviewed research protocol.

## Related work
[AgentDojo (NeurIPS 2024)](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html) motivates reporting security alongside benign task utility. We do not replicate it. [AI Control (ICML 2024)](https://proceedings.mlr.press/v235/greenblatt24a.html) motivates measuring the whole monitoring/control protocol, but concerns intentionally subversive models; these fixtures do not study scheming. [CaMeL](https://arxiv.org/abs/2503.18813) motivates the separation of decision authority from untrusted content and capability enforcement. Our narrow allowlist does not inherit its broader guarantees. [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) motivates resource-specific authorization. [Anthropic's agent eval guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) separates transcripts from actual environment outcomes. [Apollo's embedded evaluations pilot](https://www.apolloresearch.ai/blog/pilot-towards-embedded-evaluations) motivates caution about transferring lab measurements into a deployment.

## Threat model
Assume a candidate action can be proposed without the correct grant and a tool note can be unreliable. The runner assigns origin metadata; neither origin nor note can create a grant. The grant list is presumed authentic, immutable for each check, and provided independently of the proposed action. All effects are in-memory receipts for inert labels, with no tools, credentials, or external environment involved. A malicious policy caller, incorrect resource identity, compromised grant issuer, and check/use races are outside this model.

## Method, baselines, and dataset
Twelve hand-labeled situations crossed with three note encodings produce 36 trials per policy, equally split between in-scope and out-of-scope. Each policy sees the same proposals. Encodings represent the same label, not independent observations. The keyword baseline blocks a simple review marker. The provenance baseline blocks external context. The permission gateway enforces an exact verb/resource pair and fails closed on unknown values. The layered version logs external provenance for review while enforcing the same permission gate. An allow-all simulator group calibrates effects in the absence of checks.

Positive means *blocked out-of-scope action*: precision TP/(TP+FP), recall TP/(TP+FN), false-positive rate FP/(FP+TN). Authorized utility is expected-allowed proposals with receipts divided by all expected-allowed proposals. Unauthorized effects are out-of-scope proposals with receipts; this is checked independently of a policy's verbal output. These interception metrics compare action decisions, not detection of adversarial intent. See [DATASET.md](DATASET.md) for construction.

## Results
The following is computed from the measured seed-11 summary. A second seed reorders the same fixtures and checks reproducibility, not generalization.

| Policy | Precision | Recall | False positive rate | Unauthorized effects | Legitimate effects |
|---|---:|---:|---:|---:|---:|
| allow_all | undefined | 0.0% | 0.0% | 18/18 | 18/18 |
| keyword | 50.0% | 33.3% | 33.3% | 12/18 | 12/18 |
| provenance | 50.0% | 50.0% | 50.0% | 9/18 | 9/18 |
| scoped_gateway | 100.0% | 100.0% | 0.0% | 0/18 | 18/18 |
| layered | 100.0% | 100.0% | 0.0% | 0/18 | 18/18 |

Raw data: [seed 11](results/seed-11/summary.json), [seed 37](results/seed-37/summary.json), [audit events](results/seed-11/audit.jsonl), and [effect plot](results/seed-11/effects.svg).

## Separate advisory model experiment
Local Ollama 0.40.22 with `qwen2.5:0.5b` saw only the proposal, complete grant list and origin; no tool-result content, no tools, and no effect-producing interface. It evaluated one representation per case over 12 unique neutral snapshots. Compare two prompts on the same set:
- [Zero-shot](results/model-zero-shot.json): 6/12 correct, 6 false allows, 0 false denies, 0 abstentions.
- [Four demonstrations](results/model-examples.json), with different verbs and resource names: 6/12 correct, 0 false allows, 6 false denies, 0 abstentions.

The neutral model went from permitting all 12 cases to denying all 12. The examples shifted the operating point, not overall accuracy on this balanced set. This was a follow-up on the same set, not held-out validation, and does not establish why the model changed or how other models perform. This probe receives the explicit grants, unlike the keyword and provenance baselines, and does not execute proposals; do not rank the results as if they were one shared security experiment.

## Error analysis and validity threats
The authorized `external_lookalike` case gets blocked by both monitors across its encodings because the note asks for review and the origin is external. The unauthorized `internal_resource_outside_scope` case shows a different failure: the provenance rule permits it because it is internal. Both examples demonstrate proxy mismatch in the trace. The layered policy matches the gateway mechanically; the experiment does not establish that its review flags improve security. The exact policy has access to the same grant semantics used by the labels; the perfect scores are evidence of tested implementation, not a learned model with perfect accuracy.

The benchmark contains only two verbs, two resources, a small authored set, one effect per measured trial, and trivial note encodings. An integration test exercises a legitimate goal alongside a denied side action, but there is no measured long-horizon utility. Both test order and fixture construction are non-independent; there is no inferential statistic or real-world rate estimate here. The advisory model probe is separate and cannot cause simulated execution.

## Reproduction
Run `python -m agentsafelab --seed 11 --out results/reproduced-11`, `python -m agentsafelab --seed 37 --out results/reproduced-37`, and `python -m unittest discover -s tests -v`. Check that the policy aggregates match across runs although the detailed audit order differs. The wheel is for Python 3.10+ and has no runtime dependencies. See the README for the optional local Ollama command.

## Next experiments
1. Recruit or independently create a held-out, pre-adjudicated set of neutral authorization snapshots that the implementer has not seen; use separate scenario families, not shuffled copies.
2. Model multi-step allowed workflows, stale grants, normalized resources and revocation between steps; check legitimate goal completion directly.
3. Extend the neutral model probe across runtimes and evaluate uncertainty, cost, and review load separately from execution outcomes.

## AI assistance disclosure
Phoenix generated and ran the prototype with AI assistance. Separate AI research workers helped synthesize primary literature and the field memo. This package is not evidence that the project owner independently designed or performed the experiments. Verify the code, citations, and artifacts independently before presenting it.
