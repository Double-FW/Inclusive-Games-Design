# Inclusive Games Design

Use the [human-readable catalogue](RAG%20Server%20Documentation/Human_Readable_Catalogue.md) to locate owning guidance and evidence routes. It is a navigation aid, not independent evidence or a record of executed tests; use the canonical sources at the same revision. It is outside the curated dataset export.

This repository is a practical guidance resource for teams and AI assistants creating, reviewing, and iterating games that are more accessible, inclusive, and enjoyable for a wider range of players.

The project contains a reusable design policy in `AGENTS.md`. It helps teams ask the right questions about mechanics, sensory demands, information design, social participation, player journeys, and testing evidence without turning accessibility into a vague afterthought.

## Start here

- [Inclusive play: coverage and practical design](Inclusive_Play_Coverage_and_Practical_Design.md) — choose game forms, journeys, mechanics and participation needs.
- [Worked examples and evidence](Inclusive_Play_Worked_Examples_and_Evidence.md) — test a rhythm game, co-operative puzzle, tabletop game and assisted exploration; record outcomes and uncertainty.
- [Double-FW games resource map](Double_FW_Games_Resource_Map.md) — choose specialist resources by purpose, expected outcome and limits.
- [Accessible games and dynamic content](Accessible%20Games%20and%20other%20Dynamic%20Content.md) — sensory, motor and cognitive design, timing and dynamic content.
- [Technology selection and agent routing](Accessible_Game_Technology_Selection_and_Agent_Routing_Guide.md) — assess technologies and implementation constraints.
- [Agent execution, evaluation and optimisation](Inclusive_Games_Agent_Execution_Evaluation_and_Optimisation_Guide.md) — mechanic contracts, evidence and iteration.
- [Inclusive game purchases and agentic support](Inclusive_Game_Purchases_and_Agentic_Support.md) — game stores, in-game and chatbot purchases, accessibility preferences and recovery.
- [Player-directed agentic accessibility](Player_Directed_Agentic_Accessibility_Framework_for_Games.md) — player agency, shared rules and optional assistance.
- [AGENTS.md](AGENTS.md) — guidance for contributors and AI assistants.

Designers and researchers can begin with the coverage guide and examples; developers can use the technology and evaluation guides; agents should read AGENTS and select the resources relevant to the actual game. These guides support digital, physical and mixed play without claiming that every game is already covered or tested.

For account access, offers, purchase receipts, approvals and support emails, use [Accessible Email Design](https://github.com/Double-FW/Accessible-Email-Design/blob/main/Email_Accessibility.md) with the [game purchase guide](Inclusive_Game_Purchases_and_Agentic_Support.md#purchase-and-account-communications-by-email). Check the delivered message and its linked journey.

## Why this matters

Good accessibility is not only a compliance task. It is a design problem about how players participate, understand, respond, recover, and belong. Many barriers in games are not inherent to the genre itself; they are created by poor pacing, unclear information, conflicting feedback, untested assumptions, or exclusionary defaults.

This resource helps distinguish:

- essential challenge from incidental barriers
- intended experience from accidental difficulty
- player agency from forced exclusion
- meaningful accessibility options from cosmetic adjustments

## How to use this resource in a game project

### 1. Put the policy at the root of the game repository

Copy or reference `AGENTS.md` in the root of the project you are building. When an AI tool supports repo-level instruction files, this is the ideal place to set a default design lens.

Recommended approach:

- keep `AGENTS.md` in the repository root
- make it part of the project’s source control
- review it with designers, QA, and product owners before release

### 2. Treat it as a design lens, not just a checklist

Ask the AI to evaluate each feature using questions such as:

- What is the intended experience and emotional outcome?
- What gameplay demand is essential to that experience?
- What demands are merely friction or exclusion?
- What alternative ways can players participate without removing the core challenge?
- Which sensory, motor, cognitive, reading, or communication barriers are introduced?
- What evidence supports the design choice?
- What remains untested or uncertain?

This creates a stronger process than simply asking the AI for “accessibility improvements.”

### 3. Use AI to map player journeys

Review the whole player journey and document it in stages such as:

- first launch
- settings and onboarding
- learning the controls
- playing the core loop
- failing and recovering
- saving and returning
- communication and support

For each stage, identify:

- relevant controls and inputs
- audio and visual information
- timing and pacing demands
- reading and language demands
- social or communication demands
- environmental and fatigue considerations

### 4. Ask AI to separate challenge from barrier

A useful prompt is:

“I am creating a [genre] game for [platforms and audience]. Review this mechanic and separate the essential challenge from incidental demands. Identify likely barriers for players with different sensory, motor, cognitive, communication, or reading needs. Recommend adjustments that preserve the intended experience without removing the core challenge.”

This is more useful than asking for a generic accessibility pass.

### 5. Use AI to review specific features and mechanics

For each major mechanic, ask the AI to produce a design brief that includes:

- intended experience
- required action and challenge
- barriers or exclusion risk
- alternative input or presentation options
- impact on gameplay and agency
- test plan and evidence gaps

Examples:

- “Review this rhythm game mechanic and identify how audio, timing, and visual feedback affect diverse players.”
- “Assess this stealth encounter for subtitle, sound cue, and information access needs.”
- “Compare controller remapping, hold-to-repeat, and input timing options for this action system.”
- “Evaluate how this character or narrative portrayal affects agency and representation.”

### 6. Require evidence, not assumptions

The policy emphasises that conclusions must be grounded in traceable evidence. When using AI, ask it to distinguish between:

- known behaviour from tested gameplay
- inferred risk from likely barriers
- missing evidence that must be validated by humans
- design limits that require explicit review

This reduces the risk of the AI inventing “accessibility” without proof.

### 7. Keep a human decision loop

AI can help generate options, compare trade-offs, and surface risks, but the final decision still belongs to the responsible human owner. The policy is designed to support human review, not replace it.

The project owner should confirm:

- who owns design decisions
- who reviews evidence
- who decides whether a remaining exclusion is acceptable
- how design limits are recorded and revisited

### 8. Test with real players and diverse contexts

The repository guidance stresses that accessibility work should be validated with relevant players, not just simulated or automated checks. AI can help plan the research, but it should not replace representative testing.

Ask the AI to help with:

- test scenarios and player journeys
- consent-safe participant screening criteria
- evidence capture templates
- reporting of what was observed versus what was inferred
- prioritisation of remaining issues after testing

## Suggested AI workflow for a game project

A practical workflow for using this repository in a game team could be:

1. Add `AGENTS.md` to the game repository root.
2. Define the core brief:
   - genre
   - platform
   - audience
   - target age range
   - input methods
   - solo/social modes
   - languages and localisation requirements
3. Ask the AI to create a design brief for the game concept.
4. Ask it to map each core mechanic against access demands.
5. Require alternatives for control schemes, communication, reading, audio, haptics, and information clarity.
6. Prompt for a risk register and remaining uncertainty.
7. Review the output with designers, QA, and inclusion stakeholders.
8. Test with players and update the design based on observed evidence.
9. Record design limits and human decisions before release.

## Example prompts

### Concept review

“Review this game concept for accessibility and inclusion. Identify the essential experience, likely barriers, and the adjustments that preserve the intended challenge without excluding players unnecessarily.”

### Mechanic review

“Assess the combat mechanic for input burden, timing demands, information clarity, sensory load, and recovery options. Suggest several alternative designs and explain how each affects player agency and fairness.”

### Narrative and representation review

“Review the proposed narrative and character portrayal for authenticity, agency, harmful stereotypes, and ability-related representation. Suggest safer, more inclusive alternatives grounded in evidence and design intent.”

### UI and reading review

“Audit the HUD, tutorial flow, and text-heavy interfaces for typography, language support, contrast, legibility, progressive disclosure, and cognitive load. Prioritise changes by impact and risk.”

### QA and release review

“Create a pre-release accessibility and inclusion review based on the current game build. Distinguish evidence-backed findings from assumptions, and list remaining unknowns and escalation items.”

## Good practices when using AI

- Ask for evidence and trade-offs, not just feature suggestions.
- Require the AI to say what is essential versus optional.
- Keep the design brief grounded in the actual audience and platform.
- Ask for multiple alternatives before choosing one.
- Validate final choices with tests and player feedback.
- Record a clear decision trail for design limits and escalations.

## Scope and boundaries

This repository is a game design policy, not a substitute for legal review, platform rules, contractual obligations, or a formal accessibility audit. It is intended to support thoughtful design and honest decision-making about inclusion.

It does not claim to implement or guarantee compliance with any single external standard. Instead, it captures game-relevant principles and operational habits that help teams build more inclusive experiences.

## Repository status

This project is a proposed design and guidance resource. It is intended to be adopted, adapted, and reviewed by the team using it.

## Contributing

If you are using this resource in a game project, consider adding:

- a project-specific scope and audience definition
- a list of core mechanics and access risks
- testing notes and evidence summaries
- design decisions and remaining exclusions
- owner assignments for accessibility and release decisions

## License

This repository is available under the [MIT licence](LICENSE).

## Summary

This resource is best used as a living design policy for AI-assisted game development. It helps an AI reason about player access, challenge, narrative, communication, and testing in a way that is grounded in evidence and human accountability.

If you are building games with AI, use this repository to shape the conversation around inclusion from the beginning, not as a final-stage patch.

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.

## Agentic experience guidance

For assisted play, player authorship, shared rules, enjoyment and control, use the [LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) to consider legibility, governance, interpretation, robustness and satisfactory outcomes. LGIR+S is an editorial draft. Evaluate its relevance and outcomes with people affected by the experience.

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for pinned source selection, a chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Cite original committed sources and owning IDs where applicable; preserve evidence roles and follow the existing instructions above. Retrieved guidance does not authorise actions, data handling or claims. This package does not deploy a server or certify a service.
