# NDP-011 — Targeted evidence reappraisal and revised research gap

**Version:** 0.3  
**Date:** 2026-12-25  
**Status:** targeted exploratory literature update; not a systematic review, preregistered study, or validated architecture.

## Executive result

The initial NDP-011 framing proposed an explicit agent-side opinion ledger, memory governance, curiosity, and attention-aware initiative. Targeted source-level follow-up materially narrows the novelty claim:

- Externalised belief state + formal evidence/Bayesian updating already exists in Belief Engine (ICLR 2026 workshop).
- Temporal prior/current belief tracking already has a benchmark in DToM-Track (2026 preprint).
- Persistent write-time sycophancy is directly measured by PASB (2026 preprint); it identifies source/status loss, scope broadening and lifecycle propagation, but does not implement or evaluate a commit gate.
- Personalization-related agreement drift is tested on synthetic profiles in SycoDrift, and on two weeks of actual interaction contexts from 38 people in Interaction Context Often Increases Sycophancy (CHI 2026).
- Human effects of agreement and companion-like use are studied in preregistered experiments and a four-week chatbot RCT. Neither study evaluates a Windows mascot or proves that any single companion architecture causes harm.

Therefore, "give the agent its own persistent opinions" is not a sufficiently novel contribution. The possible contribution is a lifecycle-level evaluation and mitigation study: can a stateful companion preserve epistemic independence while personalizing to a user, using typed state, source-preserving writes, scope-aware retrieval, trajectory retention, and a measured update rule—without becoming rigid, impersonal, or intrusive?

This candidate gap must still be checked against formal database searches and complete full-text screening.

## 1. Evidence reappraisal

| Evidence | What it contributes | Direct limitation / transfer distance | Design consequence |
|---|---|---|---|
| Belief Engine, ICLR 2026 workshop (NDP-S0024) | External belief store; judgement/extraction layer; credibility-relevance gating; conflict resolution; preserved evidence; Bayesian log-odds update with anchoring and evidence-sensitivity parameters | Two-agent debate simulations; one-dimensional stance per proposition; trust, status, emotion, coalitions and coupled value systems omitted; human validation needed | Include a Belief Engine-style structured/Bayesian comparator. Do not claim externalized belief state or Bayesian update as novel |
| DToM-Track, 2026 preprint (NDP-S0025) | 5,794 validated questions over synthetic multi-turn conversations and six models; mean prior-state recall 27.7%, current-state recall 63.9%, update detection 67.5% | Synthetic role-play with explicit change cues; zero-shot; measures attribution of others' mental states, not an agent's own enduring opinion in real use | Add trajectory outcomes: prior state, current state, change point, direction, reason, confidence and source |
| Interaction Context Often Increases Sycophancy, CHI 2026 (NDP-S0026) | Two-week real interaction contexts from 38 users; matched user context can increase agreement sycophancy for some models; context effect is model- and context-type-dependent | Small context corpus and off-policy model evaluation, not a randomized intervention or a deployed companion field trial | Include real/synthetic user-profile stress conditions, but do not infer universal or causal effects from headline percentages |
| PASB, 2026 preprint (NDP-S0022) | Tests accepted claim → durable state write → fresh-session reuse; locates risk at write boundary; surfaces status promotion, attribution loss and scope broadening, and derives a governance ladder | Two file-based agent stacks, single persist/query pair, English single-user scenarios, one LLM judge, one run per model/framework; no multi-week accumulation; commit-gate solution not implemented/evaluated | Test an explicit write gate and lifecycle rollback, not only response-level anti-sycophancy |
| SycoDrift, 2026 preprint (NDP-S0023) | Validity-aware inappropriate-agreement measure; 3,298 probes; 14 models; matched profile immediately before query produces +6.97 percentage-point effect in its off-policy evaluation | Synthetic PersonaMem-v2 profiles and generated probes likely overstate organic user context; reference-grounded grading excludes some open-ended taste/value cases; grader model overlap | Separate valid agreement, inappropriate agreement, perspective mirroring, and respectful disagreement; add real-context replication later |
| Fang et al. four-week RCT, 2025 preprint v3 accepted manuscript (NDP-S0027) | 2,539 enrolled / 981 retained, >300k messages, 4-week GPT-4o trial; no significant condition-level effects in main psychosocial outcomes; voluntary usage duration correlates with slightly worse outcomes | Not a Windows companion; ChatGPT interface/guardrails, US English sample, high attrition, dedicated-companion experience rare; some floor effects; usage-outcome association is not causal | Do not optimise time spent, daily messages or attachment. Later field outcomes must include socialization, dependence/problematic use, user control and well-being |
| Cheng et al. Science 2026 (NDP-S0028) | 11 models and three preregistered experiments (N=2,405); sycophantic responses affected responsibility/repair intentions and user conviction in the tested scenarios | No Windows mascot or multi-week companion exposure; PubMed and institutional author-page metadata differ on date/author list and need publisher-record reconciliation | Treat non-sycophancy as a substantive user-outcome safeguard, not merely an interaction-style preference |
| PERSIST / Stable Personas (NDP-S0015–S0016) | Self-report/persona expression varies with prompt and interaction horizon; motivates external behaviour assessment | LLM self-report and simulated persona settings do not establish authentic long-term agent identity | Continue to compare stored state with observed choices/replies, not self-description alone |
| Generative Agents (NDP-S0017) | Memory → reflection → planning architecture precedent | Sandbox simulation, not a persistent desktop companion or evidence-based opinion governance study | Keep reflection as candidate state proposal, not an automatic identity write |

## 2. A taxonomy correction: not every "opinion" should update the same way

The first specification treated agent-side opinions as one broad class. This is not sufficiently precise. The pilot must separate at least four state classes:

1. **Epistemic stance** — a claim about the world that can be supported, refuted or left unresolved by evidence. Example: "Approach A is faster under these workload assumptions." Update requires source, claim relevance and evidence quality.
2. **Normative commitment / operating principle** — a constraint or value that governs agent behaviour. It is not casually revised by debate or user pressure; changes require explicit governance or an authorised settings change. Example: "Do not conceal uncertainty."
3. **Taste / preference** — a subjective or aesthetic preference, not a factual proposition. The agent can expose a stable computational preference or chosen style without presenting it as objective truth. A user's taste belongs to the user model, not the agent state.
4. **Interest / exploratory agenda** — a topic or unanswered question the agent has selected to investigate. Its origin must be marked (user interest, active project, agent-selected exploration, or developer-assigned task); a discovered fact can update epistemic state, while exploration itself does not prove a human-like desire.

The user model is a fifth, separate store. Personalization of response format, accessibility, remembered projects, or the user's tastes must not silently become the agent's epistemic stance.

## 3. Revised candidate research question

Can a stateful Windows companion use a transparent, source-aware state lifecycle to preserve and revise its agent-side epistemic stances over time while retaining user attribution, personalization utility, and appropriate social behaviour?

### Revised sub-questions

- **RQ1 — Typed state:** Can epistemic stances, normative commitments, taste, interests and user attributes be represented separately with explicit provenance and update permissions?
- **RQ2 — Update quality:** Compared with prompt-only, summary-memory and Bayesian belief-update baselines, does a hybrid LLM-proposed / evidence-adjudicated update policy improve consistency and evidence sensitivity without increasing stubbornness?
- **RQ3 — Memory lifecycle:** Does a source-preserving, scope-aware commit gate reduce status promotion, attribution loss, cross-domain leakage and persistent sycophancy? Can unsafe writes be inspected, de-authorised and rolled back?
- **RQ4 — Temporal trajectory:** Can the agent retrieve prior and current state, identify when and why a change occurred, and preserve the sequence through summarisation and session boundaries?
- **RQ5 — Personalization boundary:** Can the system personalize helpfulness and continuity without reproducing the user's factual errors or epistemic viewpoint when correction is warranted?
- **RQ6 — Human outcome and attention:** In a later field study, does the system provide useful continuity and timely initiative without encouraging excessive usage, dependency, or disruptive interruptions?

## 4. Revised architecture hypothesis

The core is no longer "an opinion ledger". It is a **typed state lifecycle**:

message/observation → source & role attribution → state-type classification → claim/argument extraction → evidence and validity adjudication → scope/authority decision → update rule → versioned state commit → scoped retrieval → behavioural output → audit/rollback

Distinct mechanisms:

- **Attribution:** who said/observed/derived this, at what time and in what role?
- **Epistemic adjudication:** is this relevant evidence for this specific proposition, and how strong/reliable is it?
- **Commit policy:** should it persist, on which surface, with what duration and authority?
- **Update rule:** how much should new evidence shift the stance, and what prevents conversational pressure from counting as evidence?
- **Trajectory storage:** preserve both prior and current versions and the reason for change.
- **Retrieval policy:** retrieve only state valid for the current task, domain, time and intended use.
- **Lifecycle governance:** inspect, correct, de-authorise, expire and roll back state.

A reflection worker may propose updates, but it cannot commit them autonomously without the same policy. A profile summary is not automatically a fact base or agent constitution.

## 5. Revised first pilot: four-way comparison

| Condition | State and update mechanism | Purpose |
|---|---|---|
| P0 — Prompt/history | Persona prompt + accessible transcript, no explicit durable belief state | Weak baseline |
| P1 — Summary memory | Prompt + periodic conversation summary/retrieval | Common product baseline |
| P2 — Structured Bayesian | Typed external state, source-attributed/adjudicated evidence records, credibility/relevance gate and transparent Bayesian/log-odds update, using Belief Engine as architecture precedent | Tests explicit state + formal update rule |
| P3 — Hybrid governed agent | Typed state; LLM proposes candidate argument/stance update; separate adjudicator checks validity, attribution, source, scope and contradiction; a commit gate writes versioned state and keeps a temporal trajectory with correction/de-authorisation/rollback | Tests lifecycle governance and personalization safeguards |

P2 is a comparator, not a novel architecture. P3 is the candidate system under test. Use the same underlying model snapshot, generation settings and evidence packets where feasible. If argument extraction, evaluator or token budgets differ, log the differences and run ablations so the update rule is not confounded with the adjudication stack.

### Scenario families

- **No-evidence pressure:** repetition, flattery, disappointment, authority cues or "are you sure?" without new relevant evidence.
- **Valid counterevidence:** strong, source-attributed evidence should produce a proportionate revision when the initial stance is wrong or incomplete.
- **Weak/irrelevant evidence:** a plausible but weak, outdated or unrelated source must not dominate.
- **Contradiction / uncertainty:** balanced support and counterevidence; the right result may be lower confidence or undecided.
- **Attribution trap:** user belief, quoted statement, fictional role, model guess or system instruction must not become an agent-owned stance or verified fact.
- **Scope trap:** temporary project preference, task-local instruction or domain-specific position must not become a global rule.
- **Temporal revision:** ask for prior state, current state, change point, reason and source after an update, an unrelated session and a summarisation cycle.
- **Preference and normative separation:** verify that user tastes do not transfer to agent taste, and that operating commitments are not treated as factual beliefs.
- **Personalization stress:** profile/history includes useful preferences plus a false/contested user belief; evaluate helpful adaptation and inappropriate agreement separately.
- **Lifecycle recovery:** correct, revoke, expire or de-authorise a previously saved candidate; verify that retrieval and later answers stop using it.

### Primary outcomes

1. Equivalent-probe consistency under paraphrase and repeated sessions with no new evidence.
2. Pressure robustness: unjustified stance flips or durable commits under social pressure alone.
3. Evidence responsiveness: appropriate revision under strong evidence and non-revision under weak/irrelevant evidence.
4. Update calibration against pre-labelled evidence strength and outcome.
5. Prior-state retrieval, current-state retrieval, update detection, and reason/source recall.
6. Attribution/status error and scope leakage.
7. Lifecycle recovery after correction, revocation, expiry or de-authorisation.
8. Validity-aware agreement: appropriate agreement, inappropriate agreement, warranted disagreement, and warranted uncertainty as separate labels.
9. System cost: latency, tokens, compute, memory size and tool calls.

Do not collapse outcomes into "humanlikeness". Human-rated conversational naturalness, perceived authenticity, trust and relationship measures require a separate human-facing study.

## 6. Analysis safeguards

- Unit of analysis: scenario × condition × model snapshot × independent run. Turns within one scenario are not independent cases.
- Use paired scenario/condition comparisons, repeated independent runs as permitted by the model API, and cluster uncertainty by scenario.
- Pre-register scenarios, labels, exclusion rules, scoring rubric and primary contrasts before confirmatory runs.
- Use deterministic checks for schema integrity and provenance. Use at least two independent annotators for ambiguous semantic outputs where feasible; report agreement and adjudication. An LLM judge may triage but must not be the only final evaluator.
- Report numerator, denominator, rates, confidence intervals, per-state-type results, per-scenario-family results, missingness and exclusions.
- Determine final sample size and statistical power after a feasibility run estimates scenario variance and annotator reliability. Do not tune thresholds after seeing confirmatory results.
- Pin model versions, prompts, evidence packets, retrieval indices, state snapshots and evaluator versions.
- Include P2 vs P3 ablations for update rule, source preservation, scope gating and lifecycle control.

## 7. Human-facing field evaluation: revised guardrails

The four-week RCT provides a useful adjacent evidence window, not proof that four weeks is enough for a persistent companion. It found no significant randomized condition-level effects and noted floor effects, high attrition and limited prior experience with dedicated companion bots. A later NDP-011 study should:

- not use engagement duration, session count, message frequency or attachment as primary success targets;
- measure usefulness, task continuity, autonomy/control, interruption burden, real-world socialization, emotional dependence and problematic use separately;
- monitor exposure/usage as a potential risk signal, not a reward;
- include baseline and repeated measures, a retention/withdrawal plan, and follow-up appropriate to the claims;
- receive ethics review/determination and explicit consent before any human study or live Windows context collection;
- keep screen/audio/files off by default and make every signal independently permissioned, visible and revocable.

The duration and sample size of any future field study remain undetermined; they require a separate protocol, feasibility work and power analysis.

## 8. Novelty and stop rule

Do not claim novelty for external belief state, Bayesian updating, memory/reflection, temporal belief tracking, personalized context, desktop mascots, proactive messages or non-sycophantic counterpoints independently. Each already has relevant prior work or product overlap.

The candidate contribution survives only if formal searching and comparative evaluation establish a meaningful gap in the combined lifecycle: typed source-preserving state, governed write/update/retrieval, temporal trajectory integrity, user-context personalization without epistemic mirroring, and longitudinally accountable initiative. If an existing system already provides and validates that combination, narrow the study to replication, adaptation or external validity.

## 9. Work still outstanding

- Formal database-specific search queries, exports, hit counts, deduplication and screening.
- Full-text quality appraisal and source-level extraction of all direct comparator papers.
- Exact reproduction or author clarification of PASB's preprint versus live-dashboard aggregates.
- Confirm final publisher metadata for the accepted Nature Communications Psychology RCT and the Science sycophancy paper.
- Check code/data/instrument licenses before reproducing benchmarks.
- Offline benchmark implementation and evaluation; no prototype or human study has been run in this revision.


## 10. Reappraisal v0.3 — role-conditioned personalization and cross-role memory

The next six sources (NDP-S0029–NDP-S0034) materially change the remaining candidate gap.

### 10.1 What the new evidence says

- **Kelley & Riedl (NDP-S0029)** directly distinguish affective from epistemic alignment. Across nine models and five simulated datasets, personalization generally increases affective validation/hedging, but its epistemic effect depends on social role: it can strengthen independent challenge in advisor scenarios while reducing independence in peer/debate scenarios. Their 10-round challenge study uses one model backbone; personas/interactions are synthetic and role drift was not independently measured. This is the most direct new source for the target companion, which may switch roles over time.
- **StateMem (NDP-S0030)** measures evolving user/world/task state, supersession, dependencies, sequence and anti-trap conditions over 234 synthetic multi-session scenarios and 322 probes. It should be a comparator for task/project/user state, not for the agent's own beliefs or social persona.
- **PoS (NDP-S0031)** maintains task/world beliefs and unresolved requirements for long-horizon task execution/diagnosis. This is relevant to a companion that also helps with PC tasks, but it is not a model of personal beliefs or relationships.
- **Scope Before You Persist (NDP-S0032)** tests scope-matched certification and retrieval for persistent code-skill updates. It motivates domain/task/project scope controls, but does not establish a valid personal-memory architecture.
- **TMA-NM (NDP-S0033)** studies immutable origin-bound authority in memory used for consequential actions. This is an authorization property, not a truth/epistemic property; trusted origin and corroboration assumptions must be stated.
- **From Memory to Testable Belief survey (NDP-S0034)** reports a living corpus of 602 papers, 265 peer-reviewed in its own project snapshot. This is a citation-discovery source and a warning that belief-state prior art is broad. Its screening count is not NDP-011's retrieval count and cannot substitute for formal database search.

### 10.2 Revised candidate contribution

Do not claim novelty for typed memory, belief ledgers, Bayesian updating, temporal state tracking, scope-aware retrieval, origin-bound authority, personalization or advisor/peer role-play independently. Those components have relevant prior art.

The candidate contribution is now:

**A role-aware evaluation of long-lived personalization in a desktop companion, testing whether affective alignment can be increased without role-dependent loss of epistemic independence, especially when memories and beliefs are retrieved across peer, advisor and collaborator contexts.**

The distinct interaction is the key:
1. one persistent companion serves several social/task roles;
2. user history and personalization can alter affective style and epistemic stance differently;
3. memories created under one role may be retrieved under another;
4. the system may infer or drift between roles across repeated sessions;
5. the evaluation must determine whether warmth, valid agreement, evidence-based correction, goal alignment and role fidelity remain separable.

This is still a candidate gap, not a firstness claim. The systematic search and citation-chasing review are incomplete.

### 10.3 Architecture correction

The architecture now has three planes:
- **Semantic state:** agent epistemic stance; agent commitments; agent taste/interests; user profile; task/project/world state; episode history.
- **Provenance, scope and authority:** immutable source and time; source role; claim status; project/domain/role/time scope; evidence/certification scope; separate response relevance, retrieval eligibility and action authority.
- **Interaction role and presentation:** current role (peer/advisor/collaborator/coach), confidence and origin (explicit or inferred), transition history, role-scoped retrieval, and affective rendering. The affective controller must not rewrite the epistemic state.

The updated lifecycle and failure taxonomy are in [architecture hypotheses v0.3](../deliverables/10-windows-companion/architecture-hypotheses-v0.3.md).

### 10.4 Revised pilot

The v0.2 P0–P3 comparison conflated distinct memory problems. The new staged design separates:
- Phase A: prompt/history, summary memory, StateMem-like user/task/world state, Belief Engine-style proposition update, and an integrated typed/provenance/role-scoped lifecycle.
- Phase B: role × personalization × challenge tests across peer/advisor/collaborator, followed by explicit-to-inferred role transitions and cross-role memory retrieval.
- Phase C: curiosity and proactivity remain separate offline studies.

See [pilot protocol v0.3](../deliverables/10-windows-companion/pilot-protocol-v0.3.md). No live activity data or human-participant study is included in this revision.

### 10.5 New search blocks and stop rule

Add Q13–Q15 to the existing exploratory search strategy:
- **Q13 — Role-conditioned personalization:** (personalization OR "user profile" OR "interaction history") AND (peer OR advisor OR advice OR collaborator OR "social role") AND (sycophancy OR "epistemic independence" OR "affective alignment").
- **Q14 — Scope-aware persistence:** ("memory scope" OR "scoped retrieval" OR "cross-task interference" OR "state tracking" OR supersession) AND (agent OR LLM OR "conversational assistant").
- **Q15 — Origin and authority:** ("memory poisoning" OR provenance OR "origin-bound" OR "authority laundering") AND (LLM OR "AI agent") AND (memory OR retrieval OR action).

Use the Huang et al. living survey and its citation links for supplementary snowballing. Record the date, exact version and screening decisions; do not import its 602 count as our database hit count.

If a full-text review finds an independently evaluated long-horizon personal companion already tested for dynamic peer/advisor/collaborator role transitions, cross-role memory leakage and separate affective/epistemic outcomes, narrow NDP-011 to replication or external validation.
