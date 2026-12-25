# Windows desktop companion — research deliverables

**Track:** [NDP-011 / Issue #13](https://github.com/RenatBogdanov/emo-ai-research/issues/13)  
**Snapshot:** 2026-12-25  
**Status:** exploratory v0.1; owner review required

This package translates the target application into testable research artefacts. It does not assert that the proposed architecture works or that the product category is novel.

## Contents

- [Product landscape](product-landscape.md) — preliminary public-feature scan of Windows companions/desktop pets; vendor claims are not treated as validation.
- [Behavioural specification](behavioural-spec-v0.1.md) — observable requirements, non-goals, and failure modes.
- [Architecture hypotheses](architecture-hypotheses-v0.1.md) — separable state, memory, curiosity, context, and interruption mechanisms.
- [Pilot protocol](pilot-protocol-v0.1.md) — staged offline evaluation before any human-facing field study.
- [NDP-011 research protocol](../../docs/research-tracks/NDP-011-autonomous-windows-companion.md) — questions, hypotheses, search plan, evidence boundaries, and stop rules.

## Central design principle

Do not try to get a personality by putting more adjectives into a system prompt. Treat agent identity as explicit, revisable state; memory as attributed evidence; curiosity as a testable search-and-integration loop; and proactivity as a decision under attention and privacy constraints.

This is a research hypothesis. The artefacts below are starting specifications, not validated engineering prescriptions.
