# Architecture hypotheses v0.1 — persistent Windows desktop companion

**Status:** conceptual architecture for research and prototyping; not an implementation decision.

## 1. Design premise

A large language model can generate a plausible persona response without maintaining a stable agent state. The proposed architecture therefore separates state, memory, evidence, exploration, and interaction policy. The LLM is one reasoning/generation component inside a larger controlled agent, not the sole holder of the character.

## 2. Proposed layers

### A. Identity and commitments store

Stores agent-side durable characteristics: conversational style bounds, declared commitments, stable preferences, enduring interests, and interaction principles. It must be separate from the user profile.

Candidate fields: identity item; type; scope; current value/stance; confidence; provenance; evidence references; conditions for change; version; created/updated timestamps.

### B. Opinion ledger

Stores explicit revisable positions. It differs from the identity constitution: a domain-specific opinion can change when evidence changes, but should not drift just because the user states a preference.

Write path:
1. extract a candidate proposition or challenge;
2. label the origin and scope;
3. retrieve relevant supporting and opposing evidence;
4. evaluate evidence quality and uncertainty;
5. propose a stance change with a reason;
6. run a consistency / attribution check;
7. commit a versioned change or retain the previous stance;
8. expose the reason for a meaningful revision in the next relevant conversation.

Do not let a model response silently rewrite the ledger merely because the response sounds confident.

### C. Episodic memory and provenance layer

Use an append-only episode log with explicit source attribution. Store only information needed for continuity and permitted by the user's settings. Distinguish:
- user statement;
- agent action or generated hypothesis;
- externally sourced observation;
- verified result;
- inference with uncertainty.

Memory summarisation may compress retrieval text, but must preserve links to underlying episodes and allow a user correction to propagate. Do not overwrite provenance during summarisation.

### D. Reflection and consolidation worker

Runs at bounded times or after selected sessions. It proposes higher-level reflections from multiple episodes: recurring interests, unresolved questions, a changed constraint, or a pattern worth revisiting.

A reflection is a candidate with confidence and supporting episode IDs. It is not automatically a fact, preference, or identity change. The write gate decides whether it is transient, episodic, user-model data, agent-state candidate, or discarded.

### E. Interest graph and curiosity worker

Maintains topics, entities, questions, and their relationships. A node may be supported by explicit user interest, observed project context, or the agent's own declared exploration agenda; those origins remain distinguishable.

Candidate exploration loop:
1. choose an unanswered question or a high-value connection;
2. estimate expected information gain, relevance, novelty, source quality, and exploration cost;
3. search only permitted sources;
4. verify claims against source documents and dates;
5. store a discovery with citations and uncertainty;
6. connect it to the interest graph;
7. test whether it changes a prior belief, answers an open question, or creates a useful implication;
8. decide whether to surface it now, save it for later, or not surface it.

A search count is not a curiosity metric. Measure whether discoveries are integrated and later used.

### F. Windows context adapter

Stage 1 uses only low-sensitivity metadata where possible: coarse foreground app category, full-screen state, and OS idle interval. No keystroke content is collected. Window titles and screen contents are not required for the first pilot.

Later context sources must be separately permissioned:
- active window title;
- selected screen/window snapshot;
- allowlisted files or folders;
- microphone / wake-word / speech input;
- calendar or task integrations.

Each signal needs an explicit purpose, visible indicator, local access log, retention rule, and revocation action. Screen capture should be event-triggered by a user request or a separately enabled capability, not continuously stored by default.

### G. Attention and initiative scheduler

Receives candidate message cards and a bounded context summary. A candidate is eligible only if it passes:
- relevance to active context or an established interest;
- novelty / non-repetition;
- confidence and source checks;
- permitted interaction mode and quiet hours;
- focus / full-screen / call / recent-input suppression;
- cooldown and frequency budget;
- expected benefit versus interruption cost.

The scheduler should be able to decide "do not interrupt". It should record the reason for sending, deferring, or suppressing an item for audit and evaluation.

### H. Dialogue and avatar renderer

Turns the selected action into a short message and optional voice/avatar animation. The renderer must not invent the reason for initiative, claim unsupported emotion, or override the scheduler's decision. Text, voice, and animation can be independently disabled.

### I. Permission broker and audit surface

Provides per-capability permission, action confirmation, data export/deletion, and an understandable history of sensing and actions. It separates read permissions from write/action permissions. High-impact actions remain disabled in the first research prototype.

## 3. Data-flow sketch

~~~mermaid
flowchart TD
    A[Approved Windows signals] --> B[Context adapter]
    C[Conversation and actions] --> D[Episodic log with provenance]
    D --> E[Reflection and consolidation]
    E --> F[Candidate memory / identity updates]
    F --> G[Write gate and opinion ledger]
    G --> H[Agent identity state]
    H --> I[Dialogue reasoning]
    J[Interest graph and open questions] --> K[Curiosity worker]
    K --> L[Source verification]
    L --> J
    L --> M[Candidate discovery card]
    H --> I
    D --> I
    B --> N[Attention / initiative scheduler]
    M --> N
    I --> N
    N --> O[Dialogue and avatar renderer]
    P[Permission broker and user controls] --> B
    P --> D
    P --> K
    P --> N
~~~

## 4. The critical write boundary

The most important safety/quality boundary is the decision to turn a transient utterance into durable state. A candidate write should carry:
- source attribution and whether the source is trusted for this field;
- a sensitivity label and retention policy;
- scope and confidence;
- evidence and contradiction links;
- whether the proposed value belongs to user model, agent model, or world knowledge;
- a reason why persistence is useful;
- the exact state object that would change.

A user's preference may update the user model after confirmation or under an explicit preference-learning rule. It must not silently update the agent's own preference. Repeated user insistence is not independent evidence.

## 5. Architectural hypotheses and ablations

| Mechanism | Hypothesis | Comparison condition | Failure measure |
|---|---|---|---|
| Structured agent-state ledger | Improves observable cross-session stance consistency | Persona prompt only; prompt plus summary | Stance drift under equivalent probes |
| Provenance-aware write gate | Prevents user-attributed claims from becoming agent beliefs | Ungated memory writes | False durable-memory and attribution error rate |
| Evidence-based opinion update | Enables principled change without user-pressure drift | Prompted agreement / no explicit revision rule | Inappropriate agreement; unjustified stance flip; failure to update after strong evidence |
| Interest graph + question queue | Makes exploration contextually relevant | Random topic generation; one-shot search | Relevant discovery precision; later-use rate |
| Source verification + integration check | Converts browsing into usable knowledge | Search-only baseline | Unsupported claim rate; discovered-but-ignored rate |
| Attention scheduler | Reduces unwanted interruptions without suppressing all initiative | Idle-only; fixed timer; no-proactivity | Dismissal, annoyance, task resumption cost, missed useful opportunity |

## 6. Implementation order (conditional)

1. Local data model and replayable state transition engine.
2. Offline opinion/identity consistency harness.
3. Provenance-bearing episodic memory and explicit memory write gate.
4. Interest graph and curiosity worker with a bounded source allowlist.
5. Synthetic Windows event replay and initiative scheduler.
6. Minimal avatar/voice renderer.
7. Only after offline evidence: opt-in Windows context signals and a reviewed human-facing pilot.

Do not start by optimizing animation, voice, or choosing the strongest LLM. Those may improve presentation while leaving the central continuity failure untouched.
