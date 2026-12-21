# Choose the appropriate AI product lens

Pick the lenses actually applicable; avoid forcing every project into the same AI stack. Explain the product flow in plain language first, then the architecture and decision trade-offs. Never present a model-generated conclusion as observed product evidence.

## Cross-cutting AI systems

- User job, why AI (vs deterministic rules, keyword search, forms or manual process), non-AI alternatives, scope and exclusions.
- Input/context → model/decision → tool or retrieval → orchestration/state → output or external effect → feedback. Name what runs where only when confirmed. Separate model behavior from application behavior and external service behavior.
- What the system can read, choose, execute and modify; permission boundaries; risk classification; confirmation before sensitive actions; when humans override, interrupt, reject, approve or roll back.
- Outputs and user-visible explanation, sources, uncertainty and status. Show a normal path and exception path. Do not expose hidden chain-of-thought; use observable action summaries, provenance, test output and authorized redacted traces.
- Failure modes: incorrect facts/tool parameters, missing or stale context, prompt injection, data access, cost, latency, model outages, partial execution, retries/idempotence, state recovery, escalation. Show only controls actually built or tested; label desired controls as future work.
- Evaluation: define success at task level, not only model accuracy; include dataset/test scenario, failures, evaluation coverage, versions, latency and operating cost where available. Distinguish offline eval, demo, pilot, and real-world observed performance.
- Business: adoption, retention, value per task, willingness to pay, integration/deployment costs, onboarding, operational support, and scale limits when supported. Anchor to the buyer/user problem, not generic AI trends.

## Voice AI and real-time assistants
Describe the interaction (call/session initiation, turn detection, streaming ASR/LLM/TTS or direct speech model, tool invocation, completion, handoff), interruption/barge-in and replay, endpointing, latency budgets, voice quality, multilingual or noisy environments, identity/consent and privacy. Explain why a decision improved the experience or enabled responsiveness. Evidence may include timed traces, actual call task completions, interruption recovery, or demo clips. Do not claim clinical effectiveness or operational deployment from a prototype.

## Agentic systems and enterprise copilots
Explain planner/orchestration vs specialist agent boundaries, tool contracts, shared context or memory, authorization, approval thresholds, write vs read operations, execution traces, idempotency, rollback and human recovery. Show a real workflow before and after and a failure scenario. Define eligible tasks, outcomes, intervention/rework, adoption and cost; separate automation potential from measured savings and individual ownership from group output.

## Retrieval, search, applied/public-interest AI
Explain sources and freshness, indexing/retrieval/ranking, grounding/citations, localization, ambiguity, answer abstention, evaluation queries and public impact. Verify access to source data and usage scope; distinguish number of questions from users or accurate answers. Avoid claiming civic/health outcomes without supporting evidence. Show example questions with redacted or public answers and quality limitations.

## Developer tools and open source
Explain friction for a specific developer, API design, integration time, compatibility, tests, docs/examples, release process, maintainability, license and contribution status. Separate package downloads, installs, stars, forks and active usage. A PR or demo is credible proof of creation but not market traction. Show before/after code or a small reproducible safe example; do not claim upstream adoption unless verified.

## Enterprise product and platform integrations
Even when AI is not central, demonstrate business process discovery, scope boundaries, prioritization, data contracts, distributed-system reliability, interoperability, UAT and rollout, customer communication and measurable operations. Show safe conceptual flows only; distinguish own responsibility from team engineering; aggregate or anonymize with permission. Do not portray confidential customer incidents, commercial terms or implementation details as public portfolio content.

## Research, evaluation and safety prototypes
Explain research question, why it matters, method, baseline/comparator, ablations, failure examples, evaluation protocol, limitations, reproducibility and practical implications. Distinguish experiment or paper publication from actual product deployment, peer-review status from performance, and safety mechanisms designed from efficacy actually tested. Use available paper/code/evals rather than padding with market claims.

## Decision record (2–3 per story where actually available)
- Problem or constraint and the stakes.
- Viable alternatives genuinely considered; note if history unavailable.
- Choice and supporting evidence; author responsibility and who else decided.
- Consequence, downside, cost, risk, who bore it and mitigation.
- What happened and what has not been validated; what would change the decision.
