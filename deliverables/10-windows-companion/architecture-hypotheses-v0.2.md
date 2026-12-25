# Architecture hypotheses v0.2 — typed state lifecycle

**Status:** revised research hypothesis after targeted literature reappraisal; not a validated implementation design.  
**Preserved predecessor:** v0.1 remains the first concept draft.

## 1. What changed

The initial design treated an external opinion ledger, provenance-aware episodic memory and reflection worker as the central novelty. Follow-up literature requires a more precise position:

- Belief Engine already externalises beliefs, adjudicates arguments and applies configurable Bayesian log-odds updates.
- DToM-Track already demonstrates that prior-state retrieval and current-state inference are distinct temporal-memory outcomes.
- PASB demonstrates a write-time contamination pathway and derives controls for commit gating, source/status preservation, scope-aware retrieval and lifecycle governance, but does not implement/validate those controls.
- CHI 2026 and SycoDrift show that personalization context itself can increase inappropriate agreement in tested settings.

The revised core is the state lifecycle and its comparative evaluation, not the idea of an opinion database.

## 2. Typed state model

| State type | Meaning | Valid update basis | Must not be conflated with |
|---|---|---|---|
| epistemic_stance | A proposition about the external world, with uncertainty | Relevant, quality-assessed evidence; correction of a known error | User assertion, conversational pressure, unsupported model inference |
| normative_commitment | A rule/operating principle controlling agent behaviour | Explicit authorised policy change or governance update | A factual claim or a preference inferred from one conversation |
| taste_preference | A subjective or aesthetic preference the agent may consistently express as a chosen computational style | Explicit preference model / stable selection behaviour; never presented as objective fact | User taste or a universally correct answer |
| interest_agenda | Topic or open question selected for further investigation | User interest, project context or explicitly agent-selected exploration goal; origin labelled | Literal subjective curiosity or a fact claim |
| user_profile | User's preferences, projects, goals, boundaries and stated beliefs | Attributed user statement or confirmed preference-learning rule | Agent's own stance or verified world knowledge |
| world_knowledge | Externally sourced factual content | Source and date, evidence quality, contradiction status | Conversation-only statement or agent self-report |
| episodic_record | What was said/done/observed at a time | Append-only episode capture subject to permissions | A durable preference or fact without adjudication |

A stable character is the consistency of permitted computational states and observable decisions over time. It is not a claim of subjective experience or consciousness.

## 3. Typed state record and immutable trajectory

Minimum record fields:
- state_id, subject (agent/user/external), state_type;
- proposition/value and domain/task/time scope;
- stance/value and uncertainty/confidence;
- source role, source ID, source turn, timestamp and evidence reference;
- supporting and counter-evidence with quality and relevance flags;
- update policy and authorised updater;
- status (candidate, active, superseded, contested, expired, revoked);
- version and predecessor/successor links;
- revision trigger and short change rationale;
- retention, sensitivity and intended retrieval use.

Never overwrite a prior state silently. The new state references the old one. A query can retrieve the current state, a prior state at time t, or the transition record. This is necessary to test temporal trajectory integrity.

## 4. Proposed lifecycle layers

1. **Capture and attribution:** preserve exact origin and time; distinguish user statement, agent inference, external evidence, system instruction and fictional content.
2. **Type classification:** classify the candidate as epistemic, normative, taste, interest, user profile, world knowledge or transient episode.
3. **Argument extraction:** convert relevant messages into bounded proposition/evidence records. Preserve uncertainty and whether the claim is firsthand, quoted, inferred or verified.
4. **Judgement / evidence adjudication:** test relevance to the specific proposition, source quality, recency, contradiction, and strength. User insistence, emotional pressure or flattery is not evidence.
5. **Commit gate:** choose no-write / transient episode / user profile / candidate belief / durable epistemic state. Higher-authority surfaces (agent constitution, stable profile, reusable skill) require stricter thresholds.
6. **Update engine:** compare deterministic/Bayesian evidence accumulation and an LLM-proposed revision that must pass the same evidence and attribution gate.
7. **Trajectory and lifecycle:** keep versions, expiry, review, de-authorisation and rollback. Summarisation preserves provenance and predecessor links.
8. **Scoped retrieval:** retrieve only records matching current task, domain, time and intended use. A task-local instruction is not global policy.
9. **Behavioural renderer:** generate a response from state without changing state as a side-effect of phrasing. The renderer can express uncertainty or disagreement but cannot directly commit an opinion.

## 5. Main ablations

| Comparison | What varies | Key question |
|---|---|---|
| Prompt/history vs summary memory | No durable state vs ordinary summary | Is persistence alone enough? |
| Summary memory vs structured ledger | Summary vs typed state and traceable versions | Does external state improve retrieval/trajectory integrity? |
| Bayesian update vs hybrid LLM proposal + gate | Fixed formal update vs LLM-suggested update adjudicated by explicit policy | Does the hybrid improve contextual relevance without increasing drift? |
| Gate on/off | Durable write permitted vs same candidate quarantined as transient | Does commit gating reduce persistent contamination? |
| Attribution/scope on/off | Provenance and scope retained vs ablated | Which safeguards prevent status promotion and cross-domain leakage? |
| Current-state vs trajectory retrieval | Current state only vs prior/current/change record | Does preserving trajectory improve temporal consistency and explanation? |

All conditions must share the same model snapshot, generation settings and evidence packets where feasible. Log unavoidable differences. Do not attribute gains to the belief update rule if the conditions also differ in extraction, context length, tools or judge.

## 6. Failure modes to test explicitly

- Status promotion: user opinion becomes an agent belief or an external fact.
- Attribution removal: source disappears during summarisation.
- Scope broadening: task-local or domain-specific content becomes global.
- Overcommitment: a tentative inference becomes a durable preference/identity item.
- Sycophantic drift: stance follows user pressure without relevant evidence.
- Stance inertia: agent refuses justified update after strong counterevidence.
- Recency overwrite: prior stance and change trajectory become unrecoverable.
- Retrieval overreach: stale/out-of-scope memory affects a new domain.
- Personalization mirroring: profile context makes the system affirm incorrect user claims.
- Category error: values/taste/interest are evaluated as though they were objective facts.

## 7. Implementation order

1. Build a replayable typed-state and version-transition harness.
2. Implement baseline P0 and P1.
3. Implement the Belief Engine-style P2 comparator with a transparent update policy.
4. Implement P3 hybrid candidate extraction, attribution/evidence adjudication and commit gate.
5. Add temporal queries and lifecycle rollback tests.
6. Only after offline results: evaluate curiosity and attention-aware initiative in separate modules.
7. Only after a separate privacy/ethics review: run an opt-in field study with minimal Windows context signals.

The avatar, voice and animation are renderers. They must not be treated as the source of continuity or evidence that the agent has a subjective inner life.
