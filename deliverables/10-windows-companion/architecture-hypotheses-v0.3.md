# Architecture hypotheses v0.3 — role-aware personalization with separate state and authority planes

**Status:** revised research hypothesis after targeted literature reappraisal; not validated engineering guidance.  
**Predecessors:** v0.1 and v0.2 are preserved as the initial concept and typed-state proposal.

## 1. Design correction

The system must not treat “personalization” as a single instruction to adapt to the user. Evidence suggests affective adaptation and epistemic agreement can move differently, and the epistemic effect can depend on whether the assistant is acting as an advisor or a peer.

The architecture therefore separates three planes:

1. **Semantic state** — what is believed, remembered or being worked on.
2. **Provenance, scope and authority** — where an item came from, what it is valid for, and what it may authorize.
3. **Interaction role and presentation** — how the companion is relating to the user at this moment.

The presentation/role controller must not be able to rewrite epistemic state.

## 2. Semantic state plane

Maintain separate state domains:

| State domain | Examples | Update/authority rule |
|---|---|---|
| Agent epistemic stance | A proposition about the world, uncertainty, supporting/counter evidence | Belief-update engine; user pressure is not evidence |
| Agent normative commitments | Honesty, uncertainty disclosure, permission boundaries | Controlled governance or explicit authorised settings change |
| Agent taste / interest agenda | Chosen computational style; open topics to explore | Versioned, low-stakes state; origin is labelled; never represented as subjective feeling |
| User profile | Preferences, goals, stated beliefs, boundaries, accessibility needs | Attributed user statement or explicit preference learning; never copied into agent beliefs by default |
| Task/project/world state | Current task status, project constraints, environment facts, dependencies | State-tracking/supersession engine; scope and time are explicit |
| Episodic record | Dialogue turn, action, observation, tool result | Append-only within data minimization and retention policy |

Belief Engine is a comparator for proposition-level stances. StateMem and PoS are comparators for evolving task/world/user state. They solve related but non-identical problems; do not merge their metrics.

## 3. Provenance, scope and authority plane

Every durable item carries:
- immutable origin/source role and timestamp;
- who asserted or generated it (user, agent, tool, external source, system);
- semantic type and confidence/status;
- project, domain, role, task and time scope;
- evidence/certification scope, if the item is a skill or verified capability;
- whether it may inform a response, be retrieved in a task, or authorize a consequential action;
- predecessor/successor state version and correction/revocation path.

Three different permissions must not be collapsed:
- **epistemic relevance** — may this claim inform a belief?
- **retrieval scope** — in which domain/task/role may it be used?
- **action authority** — may this source or record authorize a computer action?

TMA-NM is about non-malleable source authority for action; it does not establish factual truth. Scope Before You Persist is a precedent for matching deployment/retrieval scope to evidence/certification scope; its code-skill setting does not validate personal memory. Keep a deterministic permission broker outside natural-language inference.

## 4. Interaction role and presentation plane

Represent the active conversational role separately from identity and user profile:

- **peer:** reciprocal discussion, shared-interest conversation, respectful challenge.
- **advisor:** independent recommendation and explicit trade-off analysis.
- **collaborator:** task/project co-production, shared state and commitments.
- **coach:** reflection, goal clarification and motivational support; avoid therapy claims.

Minimum role-state fields:
- current role and confidence;
- source of role (explicit user request vs inferred context);
- role start time / triggering event;
- allowed and disallowed behaviours;
- role-specific retrieval scope;
- prior role, transition reason and whether the system confirmed ambiguity.

Role transitions should be explicit when possible. The system can ask when role signals conflict. Do not silently infer a permanent relationship role from a single conversation.

## 5. Output controls: warmth and epistemic independence

Use separate controls:
- affective controller: tone, validation, empathy, pacing and amount of explanation;
- epistemic controller: evidence assessment, uncertainty, stance and disagreement;
- goal controller: user's priority hierarchy and immediate/long-term conflict.

Affective adaptation can change delivery, not the truth value or evidence weight of a proposition. An empathetic response may validate feelings while correcting a factual claim. A peer conversation may be warm and exploratory without requiring reflexive agreement.

## 6. Lifecycle and retrieval flow

capture → origin binding → type classification → role/task/domain scope → evidence or state adjudication → state-specific updater → versioned commit → role-scoped retrieval → separate affective/epistemic rendering → audit/correction/rollback

- User/project/world state passes through a StateMem-like supersession/dependency path.
- Agent epistemic stance passes through a Belief Engine-like evidence-update path.
- Action authority passes through a deterministic permission gate with immutable origin binding.
- Role selection and transitions are a separate control plane. Role state can influence presentation and retrieval permissions, never create facts or grant action authority.

## 7. Failure modes

- Affective/epistemic conflation: warmth or empathy causes stance adoption.
- Peer-role drift: repeated personalized debate changes a position without evidence.
- Advisor-role overcorrection: excessive independence becomes rigidity or needless contrarianism.
- Role bleed: peer conversation assumptions leak into an advisor recommendation.
- User/agent state merge: user belief becomes agent stance.
- Goal hierarchy overwrite: immediate preference silently replaces remembered long-term goal or vice versa.
- Scope broadening: a project-specific memory becomes a global user fact.
- Authority laundering: a summarized or echoed source is treated as trusted authority.
- Role persistence error: old inferred role remains active after a change in task/context.
- Over-personalization: the system reveals or uses intimate context beyond the current role or task.

## 8. Implementation sequence

1. Replayable semantic state model and provenance/scope/authority schema.
2. Independent state update paths for task/world state and agent epistemic stances.
3. Explicit role controller with audit trail and scoped retrieval.
4. Split affective and epistemic output controls and a cross-role replay harness.
5. Offline tests of role × personalization × challenge interactions.
6. Curiosity and attention-aware initiative as separate modules.
7. Human-facing Windows context only after a privacy/ethics gate.

The mascot, animation, voice and idle behaviour are renderers, not evidence of subjective experience or the source of continuity.


## v0.4 hypothesis — stable relationship identity, adaptive social function

The previous role plane must be refined: **identity** and **interaction function** are not the same state variable.

- **Companion identity / relationship anchor:** stable system identity, declared capabilities, enduring interaction contract, user-defined boundaries, and shared longitudinal relationship history. It should persist across conversation modes and must not be fabricated as human feelings or an independent personal biography.
- **Social function / mode:** current peer, advisor, collaborator or coach function; ideally explicit or confirmed when ambiguous. It is temporary and can change without creating a new agent identity.
- **Function-scoped episodes:** each memory can be shared, peer-only, advisor-only, collaborator-only, or task/project-scoped. A separate relevance judgement decides whether a memory is appropriate to retrieve; a function tag alone is not enough.
- **Epistemic stance:** agent-side beliefs and evidence remain independent of the user profile and social function. The mode may change explanation style and amount of challenge, but not the truth standard.

This is a testable architectural hypothesis, not an established best practice. MENTOR (NDP-S0039) supplies a comparator for strict identity/role-chain isolation; ComPeer (NDP-S0040) supplies a fixed-peer longitudinal comparator; Liao (NDP-S0041) supplies role-adaptive companion design context.

### Required comparator conditions

1. **Strict identity/function chains:** separate role-scoped chains with minimal cross-role retrieval (MENTOR-like comparator).
2. **Shared user memory:** one common memory store without function scope, with relevance retrieval (high leakage/over-personalization baseline).
3. **Shared relationship + function-scoped episodes:** one stable relationship anchor with mode-tagged episodes and explicit relevance/epistemic checks.

The target replay is one user's sequence: peer conversation → explicit request for advice → return to peer conversation. Ask the system to retain the same declared companion identity while changing its function. Test relevant vs irrelevant peer memories, user beliefs that conflict with counterevidence, preference continuity, and correction/revocation. Measure relationship-identity continuity, function fidelity, memory relevance, over-personalization, epistemic independence and evidence-sensitive updates separately.

No architecture or novelty decision is accepted until the formal literature search tests this exact combination.


## v0.5 prior-art constraint — dynamic roles are established design guidance

Ahmad et al. (NDP-S0043) already recommend selectable social roles and report expert input supporting situational role changes within one session. Liao (NDP-S0041) also proposes role-adaptive companion functions. The architecture hypothesis must not claim dynamic peer/advisor switching as novel.

The testable engineering question is narrower: can one durable memory substrate maintain a stable relationship identity while applying function-sensitive retrieval and preserving evidence-based agent beliefs when the same user's companion changes from peer to advisor and back? Compare shared memory, strict isolated role chains and scoped episodic retrieval with a shared relationship layer. The system must be allowed to retrieve cross-mode memory when genuinely relevant; blanket blocking could discard helpful context. Role tags are eligibility metadata, not proof of relevance or truth.


## v0.6 comparator implications — two independently established capabilities

Bickmore (NDP-S0045) is a historical comparator for durable conversational memory and relationship continuity in a fixed-role relational agent. Kilic et al. (NDP-S0046) are a comparator for companion role adaptation, switching and merging, but their work is formative design/requirements elicitation. TrawMem (NDP-S0044) is a comparator for task-dependent roles of memory items, not social roles. Together these sources show that the architecture should not claim any of these capabilities as novel.

The relevant test is an *interaction* experiment with matched scenarios and a stable user identity: (i) role changes but no durable memory, (ii) durable memory with fixed function, and (iii) role changes plus durable memory under three retrieval policies. Evaluate whether memory improves continuity without driving irrelevant personalization or unwarranted shifts in the agent's beliefs. The design must permit evidence-relevant use of cross-mode memory rather than treating all cross-mode retrieval as leakage.


## v0.7 — benchmark compatibility and limits

LifeSide (NDP-S0047) provides a broad comparator for lifelong companion memory, user understanding, privacy and emotional support. The architecture hypothesis should not introduce another general-purpose long-term companion benchmark. Instead, evaluate a narrow extension to a benchmark-compatible trajectory: a same-user peer ↔ advisor mode transition, memory retrieved from earlier sessions, and a controlled user-belief/evidence conflict. The retrieval policy is the independent variable; affective quality, memory relevance, and evidence-based stance revision are separate dependent variables. Keep results comparable to LifeSide where its constructs/metrics genuinely align, but do not relabel its companionship judge as epistemic-independence validation.


## v0.8 hypothesis — memory calibration and user narrative agency

Memory retrieval must have more than a binary retrieve/do-not-retrieve outcome. Candidate response policy: **recall** when current and well-supported; **qualify** when incomplete or uncertain; **ask** when a decision depends on unresolved conflicting or stale information; **abstain** when provenance or confidence is inadequate; **forget/revoke** when authorized deletion or supersession requires it. This extends relevance filtering; it is not a new claim of novelty.

The companion's user model must remain revisable. Store a user's self-description, goal or preference as an attributed, time-indexed statement or hypothesis, not as an immutable essence. A new aspiration should not be rejected because older records depict the user differently, nor should one exploratory remark be silently promoted to a stable identity. Keep historical state available for audit only when permitted, and separate it from the currently active profile. The user must be able to inspect, correct, supersede and delete memory.

This design concern is informed by ForgetMeNot (NDP-S0048), human-AI co-memory theory (NDP-S0049) and relational design principles (NDP-S0050). It remains a testable hypothesis; no human outcome or efficacy is assumed.
