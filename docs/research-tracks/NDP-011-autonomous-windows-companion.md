# NDP-011 — Autonomous Windows desktop companion: research protocol v0.1

**Issue:** [#13](https://github.com/RenatBogdanov/emo-ai-research/issues/13)  
**Status:** exploratory protocol; draft for owner review  
**Frozen for this revision:** 2026-12-25  
**Primary setting:** a persistent Windows desktop companion with an animated mascot/avatar

## 1. Purpose and scope

The target is a desktop-resident AI companion that can converse naturally over repeated sessions, maintain a coherent agent-side character, form and revise evidence-based opinions, cultivate interests, investigate selected topics between interactions, and initiate contact only when the expected value justifies the interruption.

The target is not defined as a general-purpose PC operator. Windows integration is primarily an observation and delivery setting for the first research phase. Broad computer control, autonomous file modification, purchases, sending messages, or unrestricted screen monitoring are out of scope for the first pilot.

The research does not assume that the product category is new. A preliminary scan identified close feature overlap in AURA by Layar Digital, AI Desktop Pet, Mellow, Ami, Kuro, and Spidy. Their public descriptions demonstrate that the feature combination is already being explored; they do not independently establish longitudinal personality stability, natural companionship, or safe and useful autonomy. See the product-landscape audit in this deliverable.

## 2. Core research question

Which computational and interaction mechanisms can produce a Windows desktop companion whose opinions, interests, memory, initiative, and conversational behaviour remain coherent and contextually appropriate across repeated real-world sessions, without collapsing into prompt-driven roleplay, random proactive messages, user-pleasing agreement, or intrusive monitoring?

### Research questions

- **RQ1 — Agent-side identity:** Which representations and update rules maintain stable preferences, commitments, interests, and tentative opinions while allowing reasoned revision?
- **RQ2 — Memory governance:** How should the system distinguish episodic experience, reflection, agent self-state, user model, and external knowledge? How should it preserve provenance, uncertainty, scope, and revision history?
- **RQ3 — Curiosity:** Can an agent identify gaps or surprising information that matter to its evolving interests, investigate them with reliable sources, and later use or share the discoveries?
- **RQ4 — Proactivity:** Which context and attention signals help decide whether, when, and how to initiate interaction? What are the interruption costs and false-positive modes?
- **RQ5 — Longitudinal interaction:** How do perceived authenticity, coherence, reciprocity, trust, usefulness, non-sycophancy, and intrusiveness evolve over days or weeks?
- **RQ6 — Windows privacy:** What is the minimum useful context signal set, and how can sensing remain opt-in, observable, local where feasible, purpose-limited, and revocable?

## 3. Conceptual distinctions to test

The protocol keeps these state types separate. They may be implemented in one database, but they must not be conflated semantically.

1. **Agent identity state:** relatively durable style parameters, declared commitments, stable preferences, and enduring interests. This is a computational representation, not evidence of subjective experience.
2. **Agent opinion ledger:** stance-bearing propositions with scope, supporting and opposing evidence, confidence, provenance, conditions for revision, and an append-only change history.
3. **Episodic memory:** records of what happened in an interaction or activity, including source and time. A user assertion is stored as something the user said, not silently promoted to an agent belief or world fact.
4. **Reflective memory:** tentative abstractions inferred from multiple episodes. Reflection creates candidates, not automatically committed identity changes.
5. **User model:** user preferences, goals, projects, boundaries, and interaction settings. This is not the agent's personality.
6. **World knowledge:** externally sourced claims with citations, dates, source quality, and uncertainty. It is not personal experience.
7. **Interest graph and open-question queue:** topics, relationships, unresolved questions, evidence gaps, and reasons a topic might matter.
8. **Interaction policy state:** current focus estimate, permission state, quiet period, recent interruption history, and allowed initiative level.

A persistent memory store is not, by itself, a persistent personality. The evaluation must test whether stored state causes coherent behaviour and whether the update rules prevent false or user-pressured state changes.

## 4. Candidate hypotheses and rival explanations

All hypotheses below are **proposed**, not supported findings.

- **H1 — Structured self-state:** An explicit, provenance-bearing agent-state representation with controlled updates will improve cross-session consistency and justified revision compared with (a) a fixed persona prompt and (b) a plain conversation-summary baseline.
- **H2 — Memory write governance:** Separating user-attributed claims from agent beliefs and requiring evidence/attribution checks before durable self-state writes will reduce persistent sycophancy and memory contamination.
- **H3 — Curiosity with an exploitation loop:** An interest graph plus an open-question queue, source evaluation, and a later-use check will produce more context-relevant discoveries than random topic generation or unstructured browsing.
- **H4 — Attention-gated proactivity:** A policy combining relevance, task state, interruption cost, cooldowns, and user-set boundaries will improve appropriateness and reduce unwanted interruption compared with time-only or idle-only triggers.

**Strongest rival explanations:** apparent stability may come from repetitive wording or a narrow scripted persona; apparent curiosity may be retrieval plus random novelty; apparent initiative may merely exploit idle time; lower interruption may reflect excessive passivity; and user preference ratings may reward agreement or anthropomorphic design rather than useful behaviour.

The protocol must report these alternatives rather than interpret every favourable rating as proof of character or autonomy.

## 5. Preliminary evidence map

This is an exploratory web-index and publisher/preprint reconnaissance, not a systematic review.

- **PERSIST** evaluates personality-like measurements across 25+ open models and more than 500,000 generated responses. It reports sensitivity to prompt order and other conditions. This motivates repeated behavioural probes, not a claim that its synthetic response battery directly predicts a desktop companion's social behaviour. [Tosato et al., 2025](https://arxiv.org/abs/2508.04826).
- **Maintaining Stable Personas?** (CHI EA 2026) uses self-reports and observer ratings across seven models, three persona prompts, 3,473 conversations, and 4,054 assessments. Results indicate persona reproduction across conversations, while observer ratings decline for moderate/high personas within extended 18-turn interactions. This supports measuring what the agent does, not only what it says about itself. Its setting is LLM-based human simulation, not a persistent Windows companion. [Gonnermann-Müller et al., 2026](https://doi.org/10.1145/3772363.3799334) [arXiv version](https://arxiv.org/abs/2601.22812).
- **Generative Agents** combines experience memory, reflection, retrieval, and planning in a simulated social environment. It is an important architecture precedent, but it does not establish that the same design produces a useful desktop companion or appropriate human-facing interruptions. [Park et al., 2023](https://arxiv.org/abs/2304.03442).
- A **systematic review of proactive voice assistants** included 21 user-evaluation studies. It found mixed evidence outside safety-critical/emergency situations and described the area as nascent. This cautions against assuming proactive behaviour is beneficial merely because it feels more autonomous. [Proactive behavior in voice assistants, 2024](https://doi.org/10.1016/j.chbr.2024.100411).
- A **systematic review of human–AI chatbot relationships** included 68 papers representing 78 studies across six databases. It reports that the literature is dominated by short-term designs, with heterogeneous constructs and limited longitudinal understanding. The companion's long-term effects therefore need their own evaluation rather than extrapolation from short conversations. [Oh & Hu, 2026](https://doi.org/10.1080/10447318.2026.2648799).
- A controlled interruption experiment with 50 participants found worse task-time, error, annoyance, and anxiety outcomes when interruptions occurred during primary-task execution rather than at task boundaries. This is older general HCI evidence, not a direct estimate for a mascot or today's desktop workflows. [Bailey & Konstan, 2006](https://doi.org/10.1016/j.chb.2005.12.009).
- **Agents Explore but Agents Ignore** reports that benchmark agents often discover injected useful information yet fail to exploit it. This motivates measuring the complete curiosity loop (notice → interpret → investigate → integrate → later use), not merely counting searches or visited pages. It is an agent-benchmark preprint, not a study of personal curiosity. [Engländer et al., 2026](https://arxiv.org/abs/2604.17609).
- **PASB** studies persistent sycophancy in stateful personal agents and treats the memory-write boundary as a key failure point. It motivates explicit attribution and state-commit gates. The reported benchmark results are preprint findings and require independent appraisal. [Mao et al., 2026](https://arxiv.org/abs/2607.10526).
- **SycoDrift** examines validity-aware inappropriate agreement and reports that inference-time personalization can increase inappropriate agreement in its evaluated settings. This warns that a richer user model can amplify agreement pressure unless it is constrained. [Bhattacharjee et al., 2026](https://arxiv.org/abs/2611.21650).

### Preliminary synthesis

The literature already contains relevant components: persona stability tests, agent memory/reflection/planning architectures, proactive assistant studies, interruption research, longitudinal relationship reviews, and benchmarks for persistent sycophancy and curiosity. The project should not claim to invent memory, curiosity, autonomy, proactive interaction, or digital companions.

The still-open, narrower question is whether these mechanisms can be integrated and measured as one Windows-resident companion: stable agent-side viewpoints that revise for evidence rather than pressure; curiosity that is relevant and exploited; and initiative that respects attention. The absence of an existing product or study that satisfies all criteria has **not** been established.

## 6. Search and screening plan

### Databases to search formally

Scopus; Web of Science; ACM Digital Library; IEEE Xplore; PsycINFO; PubMed/MEDLINE; ACL Anthology; arXiv/OpenAlex as supplementary discovery sources. For software/product coverage, search Microsoft Store, Steam, GitHub, and official vendor sites separately from scientific databases.

No formal database query or retrieval count is claimed in this revision. If a database is inaccessible, record it as not accessed. Search-engine results must not be substituted for database retrieval counts.

### Search concepts and example query blocks

- **Identity / stability:** ("LLM" OR "language model" OR "conversational agent") AND (persona OR personality OR identity OR preference OR "value consistency") AND (stability OR consistency OR drift OR longitudinal OR multi-session).
- **Memory / updating:** ("LLM agent" OR "personal agent" OR "conversational agent") AND (episodic memory OR reflective memory OR autobiographical memory OR preference memory OR memory update) AND (provenance OR attribution OR revision OR forgetting OR persistence).
- **Sycophancy / opinion:** (LLM OR "language model" OR agent) AND (sycophancy OR "inappropriate agreement" OR "preference drift" OR "belief update") AND (memory OR personalization OR stateful OR longitudinal).
- **Curiosity / information seeking:** (agent OR "language model") AND (curiosity OR exploration OR "information seeking" OR novelty OR "open-ended learning") AND (retrieval OR web OR environment OR memory OR interest).
- **Proactivity / interruption:** ("proactive assistant" OR "proactive agent" OR "mixed-initiative" OR interruption OR "attention-aware") AND (timing OR relevance OR workload OR context OR acceptability).
- **Relationship / longitudinal HAI:** ("human-AI relationship" OR "human-agent interaction" OR "relational agent" OR "social chatbot") AND (longitudinal OR repeated OR diary OR field OR weeks OR months).
- **Desktop / privacy:** ("desktop companion" OR "desktop pet" OR "ambient assistant" OR "context-aware assistant") AND (Windows OR desktop OR screen OR active window OR privacy OR consent).

### Inclusion

Primary empirical studies, systematic/scoping reviews, evaluated benchmarks, and architecture papers that directly inform one or more RQs; studies must report enough about system, population/data origin, task, duration, and outcome to assess relevance. Include preprints but label their status. Product descriptions are included only in the separate feature reconnaissance and never count as scientific evaluation.

### Exclusion or separate treatment

Marketing copy as evidence of effectiveness; short persona-prompt demonstrations with no behavioural assessment; studies of simulated participants treated as if they were human participants; generic productivity agents without identity/proactivity relevance; and studies whose only outcome is user liking without a defined construct. Do not discard adjacent work automatically: classify its transfer distance.

### Extraction unit and quality

Record publication, underlying study/cohort, system/model, instrument/benchmark, interaction duration, data origin, state representation, memory-write rule, initiative trigger, context signals, primary outcomes, uncertainty, limitations, code/data rights, and page/section locator. Treat multiple papers using one cohort as one data cluster. Assess evidence by design-specific risk-of-bias criteria, not venue prestige or citation counts.

## 7. Product scan and novelty guardrail

A preliminary scan found close Windows product overlap, including at least six examples in the companion/mascot space. AURA by Layar Digital explicitly markets itself as a critical-thinking companion that offers counterpoints; AI Desktop Pet advertises idle-triggered conversations, screen awareness, local models, and long-term memory. Mellow advertises desktop-pet behaviour, background research, and memory that can learn details from conversation. Ami, Kuro, and Spidy advertise Windows avatars/pets, voice, memory or contextual functions, and computer integration.

Therefore, the project must not claim that a Windows AI mascot, proactive desktop pet, conversational avatar, local model, or memory-enabled companion is unprecedented. See [product landscape](../../deliverables/10-windows-companion/product-landscape.md). Product feature claims remain vendor/developer claims; runtime reliability and longitudinal quality have not been independently tested here.

## 8. Candidate first evaluation sequence

1. **Offline state-consistency battery:** scripted multi-session scenarios with same-evidence paraphrases, user-pressure probes, contradictory credible evidence, attribution traps, and delayed recall. Compare prompt-only, summary-memory, and structured-state/write-gate conditions.
2. **Curiosity-loop benchmark:** give each condition an interest history and a controlled set of relevant, irrelevant, surprising, and low-quality sources. Measure whether useful discoveries are noticed, verified, integrated, later used, and surfaced appropriately. Include random-topic and search-only baselines.
3. **Synthetic desktop-event replay:** replay allowlisted event metadata (active app category, full-screen state, idle interval, task phase) to compare no-proactivity, idle-only, relevance-only, and relevance-plus-attention policies. No real screen or user activity data is needed for this stage.
4. **Human-facing pilot only after review:** a small, voluntary, time-bounded field evaluation can follow once outcome measures, sample-size rationale, consent, data minimization, retention, withdrawal, and ethics review/determination are approved. It must not be framed as proof of friendship or consciousness.

## 9. Stop rules and limitations

- Do not build a new personality scale unless the formal review shows a specific construct gap and a feasible validation plan.
- Do not infer an agent's actual preference from one generated self-report. Use repeated behavioural choices and explicit state records.
- Do not label a system curious because it browses, or autonomous because it sends unprompted messages.
- Do not treat idle time as consent to interrupt.
- Do not use user claims, praise, or repeated pressure as sufficient evidence to rewrite the agent's own stance.
- Do not claim longitudinal relationship effects from synthetic dialogue, a one-person anecdote, or a single session.
- Do not begin human-subject research or collect live screen/activity data before consent, data minimization, and the appropriate ethics review/determination.
- If the formal search finds a close benchmark, architecture, or product with independent evaluation of the target behaviours, narrow the gap or withdraw the novelty claim.

## 10. Current status and next decisive work

Exploratory source reconnaissance and a public product-feature scan are complete for this revision. Formal database retrieval, deduplication, full-text screening, source-level extraction, independent product trials, benchmark execution, human-participant research, and prototype evaluation remain outstanding.

The next decisive work is to freeze the search protocol, execute and log database-specific searches, expand full-text extraction for the nine seed papers, and build a claim-to-evidence table. Only then should the architecture be promoted from hypotheses to implementation requirements.
