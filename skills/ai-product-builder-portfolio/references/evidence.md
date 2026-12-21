# Evidence and publication integrity

## Claim-level evidence ladder

These labels are an editorial framework, not an empirical certification or a requirement to have quantitative data.

| Tier | Basis | Appropriate wording |
|---|---|---|
| 0 | Idea, roadmap, unimplemented hypothesis | "proposed", "intended to" |
| 1 | Self-report, notes, unsupported assertion | "reported", "described"; seek corroboration |
| 2 | Inspectable implementation/demo/design artifact | "implemented", "demonstrates"; no deployment claim |
| 3 | Executed tests, documented eval/benchmark, controlled demo | "passed X of Y cases under [conditions]", "observed in testing" |
| 4 | Verified release/pilot/production deployment or real usage evidence | "shipped", "used by", only with confirmed scope/time |
| 5 | Measured operational/product outcome with definition and window; no reliable comparator | "recorded", "observed", "reported"; no inferred uplift |
| 6 | Measured comparison with baseline, comparable cohort/period and limitations | "increased/decreased from X to Y during...", "associated with", "contributed to" if supported |
| 7 | Credible causal identification, such as a valid controlled experiment, with assumptions and limitations | "caused" only to the extent the design supports |

Use a tier for each substantive claim rather than imposing the best tier on a whole project. For a strong artifact with no usage, publish the concrete delivered capability, stage and verification; do not conceal lack of data. If users or metrics are only reported by the author, attribute clearly until validated.

## Evidence ledger (private)

| Claim ID | Proposed wording | Source and locator | Observed/reported/estimated | Tier | Author vs team | Metric definition, baseline, window, n | Public permission | Action |
|---|---|---|---|---:|---|---|---|---|

Sources can be authorized PRs, commit identifiers and diffs, actual test output, trace excerpts, release or pilot confirmation, analytics export with dates, demo video, written customer feedback (permission required), award announcement, research paper, or the user's own explicit account. Mark direct evidence vs indirect. Track contradictions, version mismatches and duplicated records; avoid counting the same users/events from multiple source systems.

## Metrics and interpretation

For every number, establish what was measured, source, scope, time window, denominator/unit, baseline if comparing, method, data quality, and ownership. Explicitly label an estimate (assumptions and formula) and distinguish it from realized impact. Never use made-up numbers as placeholders. If evidence does not support a public claim, omit it; use a private follow-up.
- Usage: unique users ≠ sessions ≠ requests ≠ successful tasks; clarify time scope; cumulative events ≠ retained users.
- Adoption: installs/downloads ≠ active users; repo stars ≠ adoption; API calls ≠ customers; hackathon demo ≠ deployed product.
- Efficiency: time saved estimate = eligible task volume × defensible savings per task minus review/rework/maintenance overhead. State observed vs modeled and aggregation boundaries. Never multiply unverified assumptions and publish as realized savings.
- Reliability: use successful tasks / eligible attempts, interventions, failures, retry and recovery definitions. State evaluation dataset, conditions, model/config/version and sampling when known. No invented pass counts or confidence.
- Financial outcomes: bookings, contract value, revenue, ARR, pipeline and cost savings are different. Do not claim a team/company total as personal generated revenue. Avoid sensitive financial claims without written permission.
- Voice: include end-to-end latency vs model response latency, speech/noise conditions, interruption recovery, task completion and safe transfers when relevant.
- Research: distinguish hypothesis from results; describe evaluation design, limitations and generalizability. Do not claim real-world effectiveness solely from simulation.
- Qualitative outcomes: verified usability feedback, completed demo, reduced process steps evident in observation, validated integrations, documented feasibility, accepted contribution or clearly described learning. Do not imply customer sentiment without evidence.

## Publishability and attribution

Use three statuses: public-confirmed, authorized-anonymized, private/not-cleared. Default unknown to private. Anonymization does not replace contractual permission; remove detailed identifiers or unique incident combinations that could re-identify an organization or person. Do not quote private logs, customer names, staff messages, credentials, schema mappings, PHI, internal costs or endpoints. Avoid disclosing proprietary code or architecture; create a safe conceptual diagram only when authorized. Keep evidence ledger and review notes out of public pages.

For team work, explicitly distinguish "I owned/led/built" (verified responsibility), "our team delivered" (shared work), and "the product recorded" (outcome at product level). Avoid taking credit for coworkers, open-source maintainers or AI-generated work. Preserve contribution distinctions such as authored, co-authored, reviewed, proposed, merged, released, or deployed. A raised PR is not an accepted contribution.

Resolve contradictions before writing strong claims. Prioritize relevant artifacts over marketing copy, but do not assume code is live or that git history establishes personal responsibility. If evidence is missing, ask targeted questions or write a smaller honest claim. Keep an internal list of facts to validate and suggested measurement steps; do not publish unresolved placeholders.
