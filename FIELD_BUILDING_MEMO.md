# Field-building memo: authorization regression evidence

Continuous agent evaluation is already an established category. One narrower opportunity: portable, self-hosted evidence that a named tool-policy invariant survives changes to a model, prompt, adapter, or authorization rule. The sources establish adjacent tools and priorities, not a market gap or buying intent.

## Existing approaches
[AgentDojo](https://agentdojo.spylab.ai/) covers research utility and security. [Anthropic's evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) separates capability from regression evals and prioritizes environment outcomes as well as transcripts. [Promptfoo CI/CD](https://www.promptfoo.dev/docs/integrations/ci-cd/) and [LangSmith online/offline evals](https://docs.langchain.com/langsmith/evaluation-types) cover CI and monitoring. [OWASP Agentic Evidence](https://owasp.org/projects/agentic-evidence) is adjacent in traceability and reusable evidence. [OPA](https://www.openpolicyagent.org/docs/management-decision-logs) supplies decision logging and masking. [OpenTelemetry tool execution conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/execute-tool.md) are a candidate trace mapping; check their maturity before adopting. The distinct hypothesis is a simple authorization-invariant check and shareable artifact, not a replacement platform.

## Initial beneficiaries and barriers
Agent platform engineers own adapters and CI; security teams own explicit authorization rules; governance reviewers need readable evidence without raw prompts. Test one pre-release check: run trusted fixtures and report goal completion and state transitions against policy versions. Begin in non-blocking CI, with an owner and minimal data collection. Adoption may fail if tool scope varies too much, if redaction erases decision-critical facts, if tests flake or block normal releases, or if existing CI plus policy logs is already enough.

## Models and validation
1. An open local runner and portable fixtures, with public-good governance and maintenance sponsorship if earned.
2. Contribute a reporting/check pattern to existing OWASP or OpenTelemetry work instead of creating a separate organization.
3. Offer isolated support only if repeated cross-team use demonstrates operating cost; the prototype does not justify a paid product.

Try two purely local adapters; compare to a plain unit test and an existing evaluation platform on setup time, diagnostic value and independent reproducibility. Discuss specific past failures with practitioners only if separately authorized; no customer research was done. Stop if available tools already reproduce the workflow with similar effort or privacy prevents artifact sharing.
