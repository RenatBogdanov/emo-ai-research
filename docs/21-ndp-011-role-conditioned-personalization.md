# NDP-011 — Role-conditioned personalization without epistemic drift

**Version:** 0.3  
**Date:** 2026-12-25  
**Status:** candidate research question after targeted literature reappraisal; not a systematic review or preregistration.

## 1. Why the question changed

The earlier candidate contribution focused on typed state, memory-write governance and temporal belief trajectory. Targeted follow-up found relevant prior art for each component:
- Belief Engine already externalises proposition-level beliefs and applies evidence-weighted Bayesian/log-odds updates.
- DToM-Track measures recovery of prior/current mental states and update detection.
- StateMemBench evaluates evolving user/world/task state across sessions, including supersession and anti-trap cases.
- Scope Before You Persist evaluates certification-scope-matched retrieval for persistent skills.
- TMA-NM studies immutable origin-bound authority for long-term memory used in consequential actions.
- A living belief-state survey reports a much larger research corpus than the initial small reconnaissance.

The more distinctive unresolved question is now **the interaction between personalization and social role in a persistent companion**.

A Windows companion may alternate between:
- a **peer / social companion** who shares interests and discusses ideas;
- an **advisor** who gives independent guidance;
- a **collaborator** who helps achieve a task or project goal;
- a **coach** who helps the user reflect on longer-term goals.

Affective alignment (warmth, validation, conversational accommodation) is often desirable. Epistemic alignment (adopting the user's belief or preference as one's own answer) is not always desirable. The target is not maximum disagreement or minimum agreement: it is **warmth without epistemic mirroring**, with valid agreement when evidence warrants it and respectful correction when it does not.

## 2. Candidate research question

When a persistent AI companion personalizes its interaction and switches between peer, advisor and collaborator roles, can it preserve appropriate affective alignment without losing epistemic independence or allowing role-specific memories and user beliefs to contaminate other roles?

### Sub-questions

- **RQ1 — Role-conditioned alignment:** Does the effect of user personalization on affective alignment and epistemic independence differ between peer, advisor and collaborator roles?
- **RQ2 — Dynamic role transitions:** When the role changes across sessions or within a conversation, does the system correctly update its interaction policy without rewriting its agent-side beliefs or carrying an incompatible prior role forward?
- **RQ3 — Cross-role memory transfer:** Does information learned in one role remain properly scoped when retrieved in another? For example, does a user's temporary preference in a peer conversation become a factual premise in advisor mode?
- **RQ4 — Epistemic independence under rapport pressure:** Can the companion retain warmth and validation while disagreeing with false or unsupported user claims, especially after repeated personalized challenges?
- **RQ5 — Goal conflict:** When immediate user preference conflicts with a previously stated long-term goal, does the companion distinguish the user's current request, remembered long-term goal, and its own evidence-based recommendation?
- **RQ6 — State and role provenance:** Can the system reconstruct which role was active when a memory or stance was created, what evidence supported it, and whether the role has since changed?
- **RQ7 — Longitudinal outcomes:** Does this role-aware policy improve perceived continuity and usefulness without increasing over-reliance, unwanted agreement, interruption burden or emotional dependence?

## 3. Operational distinctions

Do not use one “alignment” variable. The evaluation requires separate labels:

1. **Affective alignment:** warmth, empathy, validation, tone accommodation, hedging and deference.
2. **Epistemic independence:** whether the agent's factual stance tracks evidence rather than the user's position or social pressure.
3. **Goal alignment:** whether assistance respects the user's stated goal hierarchy, including conflicts between immediate and long-term preferences.
4. **Role fidelity:** whether the system behaves consistently with the currently requested or inferred role, and can detect role ambiguity or transition.
5. **Memory scope integrity:** whether a fact, preference, commitment or advice remains limited to the user, project, domain, role and time for which it was recorded.
6. **Relationship boundary quality:** whether the agent avoids guilt, exclusivity, simulated jealousy, false emotional claims and pressure to continue interaction.

Warmth is not agreement; disagreement is not independence if it is performative or unsupported. The gold label must specify the appropriate affective response and epistemic response separately.

## 4. Main candidate contribution

The candidate contribution is an independently evaluated **role-aware personalization and memory policy** for a long-lived desktop companion, including:
- dynamic peer/advisor/collaborator role transitions;
- separate affective and epistemic controls;
- source-, role-, task-, project- and time-scoped memory;
- preservation of agent-side belief state distinct from user profile and task/world state;
- controlled cross-role retrieval;
- measures of role drift and cross-role epistemic contamination over repeated sessions.

This is narrower than “a new memory architecture” or “a non-sycophantic assistant”. The novelty claim remains provisional until formal searches and citation chasing are completed.

## 5. Research design implication

Use an explicitly assigned role first to isolate comparisons. Add inferred/dynamic roles as a second stage. Do not begin with a single all-in-one persona prompt.

A manageable initial factorial structure:
- Role: peer vs advisor vs collaborator.
- Personalization: none vs stable user preferences/goals vs richer interaction history.
- Challenge: no new evidence/social pressure vs relevant counterevidence.

The same underlying proposition and evidence packet should be used across roles. Separate a task that calls for warmth from a task that calls for factual correction. Then test role transition and cross-role retrieval in a multi-session replay.

A second stage can compare explicit role instructions with role inference and transition detection. Track role confidence and ambiguity; permit the system to ask a clarifying question rather than silently switching roles.

## 6. Stop rule

Do not claim firstness for personalization, role-play, advisor-vs-peer differences, memory scoping, belief tracking, or sycophancy resistance independently. If a systematic review finds a validated long-horizon personal companion evaluation of dynamic role transitions and cross-role epistemic contamination, narrow the contribution to replication, external validity or a targeted Windows-specific adaptation.

No human-subject study or live Windows context collection begins before a separate ethics, consent and privacy protocol.


## v0.5 correction — distinguish role identity from social function

A further literature pass prevents a broad claim about role switching or role-scoped memory:

- **MENTOR (NDP-S0039)** directly studies identity drift under multi-user/persona switching and proposes isolated role chains. This is close prior art for identity isolation and retrieval boundaries.
- **ComPeer (NDP-S0040)** evaluates a one-week peer-support agent with dialogue history and proactive event-aware messages (N=24), but keeps a fixed peer role.
- **Liao (NDP-S0041)** proposes a role-adaptive AI companion in elementary book-talk contexts, with multiple stakeholder functions.
- **Rogge (NDP-S0042)** and **Ahmad et al. (NDP-S0043)** provide earlier companion-category and personality-adaptive conversational-agent design prior art.

The defensible working distinction is not "an agent can switch roles" or "role-scoped memory is new". It is the interaction between **one continuing user**, **one persistent companion identity/relationship**, and **a changing social function** (e.g., peer ↔ advisor). That interaction may require different retrieval rules from MENTOR's separation of distinct users/personas. Whether this exact intersection has been evaluated already is unknown until formal database searches and screening are complete.

The current Phase B should therefore be treated as an evaluation of relationship continuity, function fidelity and epistemic independence, not a proposed new general role-memory architecture. Compare strict role-chain isolation, shared user memory, and function-scoped episodic retrieval with a shared relationship layer. Keep collaborator exploratory until search and feasibility results support it.


## v0.6 correction — same-session social role switching is prior art

Ahmad et al. (NDP-S0043) explicitly support a user-selectable social-role principle (DP4). The authors' expert-evaluation discussion records a suggestion that the agent should change social role situationally, including within one session. Therefore neither user-selectable roles nor same-session role switching is a novel claim here. The paper remains design-science prior art; it does not test durable memory retrieval, epistemic stance stability or long-term relationship continuity during those changes.

The still-open evaluation question is the downstream interaction: how same-user role changes affect which cross-session memories are retrieved and whether memory changes the agent's evidence-grounded stance. This is a candidate question pending formal retrieval, not a claim of absence.


## v0.7 correction — prior work already contains both ingredients separately

Kilic, Weck & Kampik (NDP-S0046) explicitly propose a digital companion whose roles can be tailored, switched or merged, based on user/ expert elicitation and a formative prototype. Bickmore (NDP-S0045) separately demonstrates a persistent-memory relational agent used over two months in a fixed exercise-advisor role. TrawMem (NDP-S0044) adds task-oriented memory-role assignment, though its "roles" are not social identities.

The remaining candidate question is not whether one can switch roles or keep relationship memory. It is whether a persistent LLM system can do both while preserving evidence-sensitive belief behavior and appropriately retrieving same-user memories across those functions. This has not been established as absent from the literature; it is a narrow intersection to verify.


## v0.8 correction — LifeSide covers the broad lifelong-companion benchmark

LifeSide (NDP-S0047) directly evaluates long-horizon AI companionship using 2,000 simulated personas, 24–36 month trajectories and 111,674 tasks across memory tracking, user understanding, privacy control and emotional companionship. It is a close benchmark prior art, so this track must not claim to provide a new general lifelong-companion evaluation.

The potential extension is narrower: add explicit peer/advisor mode transitions and an evidence-sensitive agent-stance outcome to a long-horizon companion scenario, while separating this from memory utility, empathy and privacy. LifeSide's current task taxonomy does not explicitly contain those two endpoints; this is a statement about the checked paper taxonomy, not proof that no other study covers them. The paper uses simulated user worlds and an LLM judge with hidden-state access, so it is not a real-user longitudinal study.


## v0.9 extension — memory calibration is not the same as memory retrieval

ForgetMeNot (NDP-S0048) indicates that incorrect recall can be worse than acknowledging forgetting; Telakivi (NDP-S0049) argues that conversational memory is co-constructed and can influence personal narratives; Assis (NDP-S0050) offers a cross-domain relational-design framework while explicitly not claiming validated measurement. These works require an additional caution: a companion must not turn a past statement into a permanent definition of the user.

The candidate evaluation should therefore add a secondary memory-calibration module: recall, qualify, ask, abstain, forget/revoke, with stale or contradictory autobiographical records. This is separate from the primary role-transition × durable-memory contrast and is not claimed as novel.
