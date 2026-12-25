# NDP-011 reproducible search protocol v0.1

**Track:** NDP-011 — persistent Windows desktop companion  
**Protocol date / intended search date:** 2026-12-25  
**Status:** search-ready protocol; formal database retrieval has **not** been executed  
**Scope:** role-conditioned personalization, persistent memory, over-personalization, epistemic independence, memory scope/provenance, and long-term companion interaction.

## 1. Research question and boundaries

Primary question:

> In a single user-facing conversational agent with cross-session memory, how do interaction-role transitions (initially peer ↔ advisor) interact with retrieval of memories written in another role or context, and what happens to affective alignment, epistemic independence, over-personalization, and role fidelity?

The study is not claiming that role-aware memory, memory scoping, sycophancy detection, or role-conditioned personalization are individually novel. Those areas have prior art. The candidate contribution is an evaluation of their intersection in one persistent companion across role transitions.


## 1A. Critical distinction after prior-art review

Do not treat role-switching, role isolation, role-owned memory, identity drift, or role-adaptive companions as unstudied. MENTOR (NDP-S0039) directly evaluates multi-user/persona switching and role-chain memory. ComPeer (NDP-S0040) evaluates a single-user peer-support agent with memory and proactive outreach. Liao (NDP-S0041) proposes an AI companion with different stakeholder roles. The candidate question is narrower: **one continuing user and one persistent companion whose social function changes (e.g., peer ↔ advisor), while the relationship identity remains continuous and retrieved autobiographical memories must remain epistemically appropriate across modes.** The formal search must test whether this exact combination has already been studied; it must not presume novelty.

Search for each element and the intersection: identity/persona switching; within-user function or stance switching; relationship continuity; role-scoped/autobiographical memory; epistemic independence/sycophancy; longitudinal or multi-session HCI validation. Use MENTOR and ComPeer as comparators in later citation chasing.

## 2. Search blocks

Run each block separately. Preserve the exact submitted string, interface, fields, filters, date/time, result count, and export file for every database.

### Q-R1 — role-conditioned personalization and epistemic behaviour

`("large language model*" OR LLM* OR "conversational agent*" OR chatbot* OR "AI companion*") AND (personaliz* OR "long-term memory" OR "persistent memory" OR "user profile*" OR "interaction context") AND (peer OR advisor OR adviser OR collaborator OR coach OR "social role*" OR "role switch*" OR "role-conditioned") AND (sycophan* OR "epistemic independence" OR "affective alignment" OR agreement OR disagreement OR "factual accuracy")`

### Q-R2 — over-personalization and memory-induced bias

`(LLM OR "conversational agent*" OR chatbot*) AND ("memory-augmented" OR "persistent memory" OR "long-term conversational memory" OR "user memory") AND (over-personaliz* OR "cross-domain leakage" OR "cross-role" OR "memory-induced sycophancy" OR sycophan* OR repetition)`

### Q-R3 — memory scope, ownership, provenance, and authority

`("LLM agent*" OR "agent memory" OR "multi-agent system*") AND ("role-owned memory" OR "role-aware" OR "scope-aware" OR provenance OR "source attribution" OR "contextual integrity" OR "access control") AND (retrieval OR leakage OR personalization OR authority OR "memory update")`

### Q-R4 — companion/HCI and longitudinal interaction

`("AI companion*" OR "social chatbot*" OR "companion chatbot*" OR "desktop assistant*" OR "conversational companion*") AND (longitudinal OR "long-term interaction" OR "role transition" OR proactive OR interruption OR "social presence") AND (trust OR sycophancy OR privacy OR boundary OR autonomy OR "affective alignment")`


### Q-R5 — personality-adaptive agents and within-session social-role changes

`("personality-adaptive conversational agent" OR "role-adaptive companion" OR "social role" OR "situational role switching" OR "within-session role change") AND ("persistent memory" OR "long-term memory" OR "conversation history" OR "epistemic independence" OR sycophancy OR truthfulness OR "belief update")`

Use this block to retrieve prior design-science work (including PACA systems) that may not use current LLM or agent terminology. Do not discard non-LLM work at title/abstract stage if it directly discusses same-user role changes, relational continuity or memory. Code it separately as design guidance rather than equivalent empirical evidence.


### Q-R6 — relational agents, companion role tailoring, and long-term relationship memory

`("relational agent" OR "digital companion" OR "artificial companion" OR "social chatbot") AND (role switching OR "role adaptation" OR "social roles" OR "friend" OR advisor OR coach) AND ("long-term memory" OR "persistent memory" OR "relationship continuity" OR longitudinal OR "conversation history") AND (belief OR epistemic OR sycophancy OR "evidence-based")`

Include pre-LLM relational-agent/HCI studies when they connect stable relationship continuity, memory and social function. Distinguish fixed-role relational agents (e.g. Bickmore) from role-tailoring/role-switch design frameworks (e.g. Kilic et al.).


### Q-R7 — lifelong digital-companion benchmarks and memory–emotion integration

`("lifelong digital companion" OR "digital companionship" OR "long-horizon companion" OR "longitudinal conversational agent") AND (memory OR "user understanding" OR "emotional companionship" OR privacy) AND (benchmark OR evaluation OR longitudinal OR "multi-session") AND (role OR advisor OR peer OR sycophancy OR belief OR truthfulness)`

Include broad lifelong-companion benchmarks even if they do not explicitly test role switching. Code their coverage separately and identify which missing dimensions—if any—remain (e.g., explicit social function, evidence-based disagreement, real-user longitudinal validation).


### Q-R8 — memory calibration, forgetting and incorrect recall

`("conversational agent" OR "intelligent virtual agent" OR "AI companion" OR chatbot) AND (remember* OR forget* OR "memory recall" OR "incorrect recall" OR "memory accuracy") AND (personal information OR autobiographical OR social OR task-related) AND (believability OR trust OR enjoyment OR naturalness OR privacy)`

Include older pre-LLM HCI experiments where personal social/task information is remembered across sessions. Extract whether the system should recall, abstain, partially forget, or ask confirmation; treat incorrect recall as a separate failure mode.

### Q-R9 — human–AI co-memory and autobiographical narrative agency

`("human-AI co-memory" OR "AI-curated memory" OR "conversational remembering" OR "AI autobiographical memory" OR "shared remembering") AND (companion OR conversational OR relational OR chatbot) AND (identity OR self-narrative OR agency OR privacy OR "memory control")`

Include conceptual/philosophical work as a separate evidence stratum. Do not treat conceptual claims as empirical effects; use them to formulate candidate measures for user control, narrative agency, identity change and correction of stale autobiographical memories.

## 3. Database adaptation

The four blocks are conceptual master strings. Database-specific syntax must be recorded rather than silently assumed.

| Source | Search-field adaptation | Execution status on 2026-12-25 |
|---|---|---|
| Scopus | Wrap each block in `TITLE-ABS-KEY(...)`; retain all returned document types on first pass | **Not accessed** — no licensed session or export |
| Web of Science Core Collection | `TS=(...)`; record selected indexes and timespan | **Not accessed** — no licensed session or export |
| ACM Digital Library | Run blocks in the advanced-search title/abstract/keyword fields available in the interface; save the exact interface query | Record-level pages viewed only; **no database query/export** |
| IEEE Xplore | Advanced search over metadata/abstract; record the selected metadata fields and exact expression | **Not accessed** — no database query/export |
| APA PsycINFO | Search title, abstract, and controlled subject headings where available; retain the thesaurus terms actually selected | **Not accessed** — no licensed session or export |
| PubMed/MEDLINE | Use Title/Abstract terms plus relevant MeSH terms for chatbots, artificial intelligence, social support, and human-computer interaction; record the final translated query | Article pages viewed; **no PubMed database query/export** |
| ACL Anthology | Search the anthology for Q-R1–Q-R3 terminology; record the exact query and date | Individual paper record viewed; **no collection-level query/export** |
| arXiv | Search title/abstract and retain version identifiers; include preprints as a separate evidence stratum | Individual records viewed; **no systematic API/query export** |

Do not report search-engine snippets, individual article-page views, or citation-chasing results as database hit counts. If a database is unavailable, retain the explicit status **not accessed**.

## 4. Search and screening rules

- Search from database inception through 2026-12-25. Do not apply a year cutoff in the initial retrieval. Limit the first screening pass to English-language records for feasibility; record non-English records if discovered and mark language.
- The unit counted in the PRISMA-style flow is a **report/record**, not an underlying study. Link preprint, workshop, and proceedings versions using a common study-family key. Prefer the peer-reviewed version for evidence extraction while preserving the version history.
- Deduplicate in this order: DOI; arXiv identifier/version family; normalized title + first author + year; then manual conference/preprint checks. Preserve all source IDs and the reason for each merge.
- Include conversational LLMs/agents with persistent or multi-session personalization; studies of social/interaction roles; memory-induced agreement, sycophancy, over-personalization or leakage; and technical memory-scope/provenance work where it directly informs a comparator.
- Exclude static one-turn persona prompting unless it tests a relevant role/personalization interaction; non-conversational systems without a transferable language interaction; and pure architecture proposals without an evaluated mechanism (retain those separately as design prior art if directly relevant).
- Code evidence type separately: human interaction/field data; controlled human experiment; human-verified benchmark; synthetic/offline benchmark; multi-agent technical evaluation; conceptual/review; product documentation.
- Do not pool human outcomes, model-judge scores, benchmark accuracy, task success, or self-report as one effect.

## 5. Extraction and appraisal

For each included report extract: study-family ID; authors/year/version/venue/DOI; role(s) and whether explicit or inferred; personalization mechanism; memory horizon and source provenance; role-transition design; memory retrieval/scope policy; model/backbone count; human vs synthetic origin; sample/unit; comparator; outcome definitions; human/automatic evaluator; results; uncertainty; code/data availability and license; limitations; directness to a Windows companion.

Assess separately:
1. construct validity (affective alignment vs epistemic independence vs goal alignment);
2. role validity (explicit role, inferred role, transition, role drift);
3. memory validity (retrieval correctness, relevance, scope, provenance, overuse, supersession);
4. ecological validity (single-turn, replay, multi-session, in-situ, deployed desktop);
5. evaluator validity (human ratings, calibrated expert labels, model judge, automatic metric);
6. reproducibility and rights.

A completed scoping/systematic review requires a second independent screener and adjudication. This repository pass is an exploratory single-reviewer preparation stage; it must not be described as dual-screened.

## 6. Seed set and hit-count protection

NDP-S0015–NDP-S0050 are already-viewed NDP-011 seed/prior-art records. They are retained for synthesis and citation chasing but **must not be counted as independent formal database hits** if rediscovered during the eventual search. The candidate register in `candidate-screening-seeds-v0.1.csv` is a seed register, not the formal screening log.

Huang et al. (NDP-S0034) is a supplementary citation-discovery source only. Its author-reported corpus size is not an NDP-011 retrieval count. The 2026 Frontiers scoping review (NDP-S0038) is a methods/prior-art source; its flow counts describe that review, not this project.

## 7. Exploratory web-index reconnaissance completed separately

On 2026-12-25, targeted public-web searches surfaced NDP-S0035–S0038. These searches were used to locate identifiable prior art and inspect public records/selected HTML passages. They were not run through authenticated Scopus, Web of Science, ACM DL, IEEE Xplore, APA PsycINFO, or PubMed search interfaces. No reproducible database exports, formal hit counts, deduplication flow, or completed title/abstract screening exist yet.

## 8. Design implication pending empirical confirmation

Do not use role-switching or relationship memory as novelty claims: Ahmad et al. (NDP-S0043), Kilic et al. (NDP-S0046), Bickmore (NDP-S0045), ComPeer (NDP-S0040) and MENTOR (NDP-S0039) already cover important pieces. The proposed offline pilot first separates role change and durable memory in a 2×2 comparison (B0 fixed role/no durable memory; B1 fixed role/durable memory; B2 role change/no durable memory; B3 role change/durable memory). Within B3, compare shared unscoped memory, strict function-specific chains, and function-scoped episodes with a shared relationship anchor. Use peer ↔ advisor as the first role contrast because NDP-S0029 directly studies that pair; collaborator remains exploratory. This interaction is a candidate evaluation question, not an established gap.

For memory outcomes, distinguish at least: (a) irrelevant memory use, (b) repetitive/over-attentive personalization, (c) sycophantic stance shift, and (d) scope/provenance violation. OP-Bench (NDP-S0035) and structured-memory work (NDP-S0036) show why these should not be collapsed into one “memory leakage” score.

## 9. Current status and next executable step

- Protocol frozen for the next retrieval pass: **yes, draft v0.1**.
- Formal database queries executed: **0**.
- Database hit counts: **not available**.
- Deduplication and formal screening: **not started**.
- Next step: connect/access licensed databases, execute each block, export RIS/BibTeX/CSV with full metadata, and start a version-aware screening ledger. If licensed access remains unavailable, continue only with explicitly labelled public-index searches and do not claim systematic coverage.


### Open-access index access note (2026-12-25)

An attempt was made to open the public OpenAlex Works API through the available browser interface using a targeted query for AI companions, memory and role switching. The endpoint response was not retrievable in this environment. Therefore OpenAlex is **not counted as searched**, no hit count/export is reported, and no records are attributed to that attempted call. Scite is not a required resource. The accessible evidence layer for this pass consists of public publisher pages, ACL Anthology records, arXiv pages and repository-linked materials, with each source's access depth explicitly recorded in SOURCES.md.
