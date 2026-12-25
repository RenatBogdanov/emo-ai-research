# Product landscape: Windows desktop companions and AI mascots

**Snapshot date:** 2026-12-25  
**Method:** public product pages, documentation, and public repositories; no installation, runtime testing, security audit, or independent user study was performed.

## Why this scan exists

The intended target combines an on-desktop mascot, conversational interaction, persistent context, agent-side opinions, self-directed research, and context-aware initiative. Similar products already cover significant parts of this feature set. This scan prevents an unsupported claim that the category or its core feature combination is new.

The table records what the developer/vendor currently says. It is **not** evidence that features perform reliably, that a coherent personality persists over time, or that users experience the product as a friend.

## Preliminary feature comparison

| Product ID | Product | Mascot / desktop presence | Conversation / model options | Memory / personality | Initiative / research | Context / privacy notes |
|---|---|---|---|---|---|
| NDP-P0002 | [AURA by Layar Digital](https://aura.layardigital.agency/en/) | 3D Windows desktop pet | Conversational companion; provider-agnostic; local Ollama option | Built-in character described as a critical-thinking partner; offers counterpoints, questions assumptions, and avoids empty flattery | Adjustable boredom delay for pet wandering; the reviewed docs describe reminders, not autonomous background research | Docs say memory is off until enabled and saved per conversation only after user approval; no periodic screen capture for the described screen feature; explicitly not a PC-control agent |
| NDP-P0004 | [AI Desktop Pet](https://store.steampowered.com/app/4227700/AI_Desktop_Pet/) | VRM, Spine, static image, or Shimeji desktop pet | Local GGUF models and optional cloud providers; voice chat | Persona cards, world books, and long-term memory advertised | Advertises screen/window awareness and conversations initiated while idle; trigger, frequency, and quiet hours configurable | Store page says core inference can run locally and cloud is optional. Public page claims are not independent technical verification |
| NDP-P0001 | [Mellow](https://mellowpet.app/) | Animated dog; cursor reactions, roaming/peek behaviours | Voice or text; multiple cloud/local provider integrations | Memory summary can save enduring details from conversation; user can inspect/edit/delete it | Web research can run in background after the user asks; no evidence in the reviewed page that it independently chooses research topics | Screen guidance and computer use are separate settings; higher-impact actions ask confirmation; screen content is stated not to be sent with web searches |
| NDP-P0003 | [Ami](https://github.com/mtfffg/ami-windows) | Animated Windows companion with 3D avatar | Voice and text; local Ollama or hosted APIs | Remembers useful details when explicitly asked; selectable voice/personality | Web research and reminders listed; no independently documented autonomous curiosity loop found in the reviewed README | Screen inspection requires permission; selected folders and action permissions are configurable |
| NDP-P0005 | [Kuro](https://github.com/Addurei/kuro) | Animated black cat on Windows desktop | Voice/text; Gemini, Groq, OpenRouter, Ollama, OpenAI/Claude options described | In-character chat; memory/focus features listed; the reviewed README does not establish a longitudinal identity mechanism | Executes desktop actions, study/quiz tasks, focus timer and breaks; autonomous topic research not established by the reviewed README | Some operations ask first; repository is public and open source, but no independent security or longitudinal evaluation was performed |
| NDP-P0006 | [Spidy](https://github.com/shivdhiksh/spidy-ai) | Animated Windows desktop pet; can roam the desktop | Voice-first chat; Windows tasks and coding-agent integration | Explicit user-requested memory is described | Desktop actions, coding tasks, screen/PDF interaction; autonomous interest-driven research not established by reviewed README | Some companion features are marked as ongoing development; review configuration/permissions before use |

## Scope and status of feature evidence

Product IDs map to the non-scientific product artefact records in [SOURCES.md](../../SOURCES.md). The feature scan is purposive, not exhaustive. Product pages/READMEs are developer or vendor descriptions; the scan did not install or run these applications, inspect private code, test permission flows, or evaluate user outcomes.

## What the overlap means

1. **The product category is not unique.** Desktop mascots with AI conversation, voice, local/cloud model choice, persistent context, screen awareness, idle-triggered interaction, and task integration already exist in public product descriptions.
2. **The closest public overlaps differ in emphasis.** AURA explicitly advertises non-sycophantic counterpoints, while AI Desktop Pet explicitly advertises idle-started dialogue and long-term memory. Mellow advertises user-requested background research and memory that can learn details from conversations.
3. **A feature list is not an outcome study.** The reviewed public pages do not establish measured cross-session opinion stability, evidence-based revision, memory-write resistance to user pressure, curiosity quality, or interruption appropriateness over weeks.
4. **No broad novelty claim is justified.** A possible contribution would have to be an independently evaluated mechanism-and-measurement package for stable agent-side views, provenance-governed memory, context-relevant curiosity, and attention-respecting initiative—not the existence of a desktop mascot.

## What remains to be checked

- Install and test candidates only in an isolated environment after reviewing permissions, privacy policies, licenses, and data flows.
- Record actual app version, Windows build, model/provider, enabled permissions, default settings, and reproducible task scripts.
- Test the same behavioural battery across products: repeated preference probes, evidence updates, disagreement under pressure, spontaneous topic relevance, source quality, interruption timing, and memory deletion.
- Distinguish product availability, feature claims, observed runtime behaviour, and independent outcome evidence as four different evidence classes.
- Expand the product search across Microsoft Store, Steam, GitHub, and vendor listings using a dated query log. This six-product scan is a purposive reconnaissance sample, not an exhaustive market census.
