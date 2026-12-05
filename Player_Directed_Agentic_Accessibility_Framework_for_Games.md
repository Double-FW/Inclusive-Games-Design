# Player-directed agentic accessibility framework for games

**Double FW Ltd · Version 0.1 · 5 December 2026 · Hypothetical first draft for discussion**

A game agent could help a player perceive a clue, coordinate with friends, or carry out a chosen action. The design challenge is to give the player more ways to take part while protecting the qualities they want from play, such as suspense, mastery, creative expression, belonging or a satisfying sense of achievement. Sometimes the player will want the agent to take over a whole activity. Sometimes they will want it to do one small thing and stay quiet. Both are legitimate starting points.

This draft proposes ways to design and investigate those experiences. The examples are fictional and the methods and checks are proposed. No gameplay, participant or field evaluation was conducted for this draft. Use it alongside the [Inclusive Game Design policy](AGENTS.md) and the [technology selection and routing guide](Accessible_Game_Technology_Selection_and_Agent_Routing_Guide.md).

## 1. Start with LGIR+S and the player's purpose

Here, a **game agent** is a system that uses the current game context to choose what to say, recommend or do within a role. It may use rules, a learned model or both. A scripted cue or a remappable control can be valuable comparison designs. A character that improvises dialogue, a teammate that takes actions and an assistant that describes the game raise different questions about authority, reliability and player experience.

Begin with a sentence in the player's terms. “I want to work out the route with my friends without having to follow their voice chat” gives the team something to design for and evaluate. “Add an accessible AI companion” gives the team a feature without an outcome.

| LGIR+S principle | What it means during play | What to investigate |
| --- | --- | --- |
| Legible | I can tell what the agent can see, remember and do. I know when it is waiting, suggesting, acting or finished. | Can I perceive a time-sensitive handover through my usual controls and output? Can I tell an agent suggestion from an actual change in the game? |
| Governable | I choose what kind of help I want and when it can act. I can stop it and understand what can still be undone. | Can I revoke a one-action permission in play? What happens to a move already under way? Can I mute speech while keeping other support? |
| Interpretable | I can understand a consequential suggestion or action and get an error put right. | Can I find out which observed clue informed a hint? If the agent missed an event, can I correct it or get the underlying record? |
| Robust | I can depend on the experience when inputs, access needs, game state or connectivity change. | Can I continue when the microphone fails, a clue is stale or the service goes offline? Does switching controller or output preserve control and progress? |
| Satisfactory | I have a fair opportunity to enjoy the part of the game that matters to me, at a pace and level of effort I choose. | Do I still feel able to contribute, discover or compete? Does the supported route cost more time, money, privacy or effort? What can I newly take part in? |

Use the [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) as draft design guidance. Particularly relevant criteria cover scope and memory (1.7), current state (1.8), bounded authority (2.6), stop and handover (2.8), another route (2.9), failure and recovery (4.8), and useful outcomes, effort, choice and dignity (5.6–5.9). Include other people affected by the agent, such as teammates whose messages it handles. Use functional access needs to broaden research coverage across sensory, motor, speech and cognitive demands and their combinations. Record where the evaluation has gaps.

An equivalent route should achieve the substantive outcome without relying on the agent. Compare access, choice, cost, delay, privacy and quality. In a detective game built around an improvising character, a conventional route could offer the same evidence and opportunity to reach a verdict while providing different dialogue. If improvisation is central to why people play and the alternative excludes them from it, record that shortfall explicitly.

## 2. Work from good game design

**Design for the experience created by the mechanic.** The Mechanics–Dynamics–Aesthetics model connects rules and tools to what happens in play and how that feels. Adding a teammate that points to the right door changes a mechanic. Players may then stop comparing routes, changing the dynamics and weakening discovery. The same character could instead repeat only cues the player has already encountered. Trace the effect from mechanic to experience and back again. Ask players whether your prediction holds. See [Hunicke, LeBlanc and Zubek, MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).

**Describe the skill you want players to practise.** In a rhythm game, keeping time may be central, while hearing an audio-only beat or pressing two buttons together may be incidental to that goal. A visual or haptic beat track and an alternative control may preserve the intended skill. Automatic timing could serve a different purpose, such as letting someone perform a song socially or continue the story. Document which experience each route supports and let players decide what they value.

**Treat feedback, pacing and recovery as part of the loop.** Follow the cycle of perceiving, deciding, acting and seeing the result. Put help where the barrier occurs. A cue that arrives after the decision window is lost even when the caption itself is accurate. A recap between rounds might support learning while protecting concentration. Consider how the player discovers the option, practises it, fails and tries again. GameFlow offers prompts about challenge, skill, feedback, control and social interaction. Its original evaluation used expert reviews of two real-time strategy games, so use the model to ask questions and test them in the game at hand. See [Sweetser and Wyeth, GameFlow](https://doi.org/10.1145/1077246.1077253).

**Keep choice, competence and relationships visible.** A shortcut can preserve the satisfaction of making a plan or having a real role in a team. It can also reduce the chances to learn, express a play style or help others. Ask what the player wanted to do and what they felt responsible for. In four studies applying self-determination theory to games, autonomy and competence were associated with enjoyment, and relatedness also mattered in the multiplayer study. See [Ryan, Rigby and Przybylski](https://doi.org/10.1007/s11031-006-9051-8).

**Design the conventional route early.** Remapping, captions, narrated menus, adjustable timing, clear objectives, input alternatives and save or retry options can make a mechanic accessible with predictable behaviour. An agent may add value when a player wants to query a complex evolving situation, put several facts together, or coordinate chosen actions. Treat conventional options as a design baseline with equal attention to quality. See the [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).

## 3. What the research gives us to work with

| Research or deployment | What was observed or demonstrated | Design question to investigate |
| --- | --- | --- |
| *Generative Agents* (Park and colleagues, 2023) | In a Sims-inspired research sandbox, 25 agents could use memory and planning to produce social behaviour such as spreading invitations and coordinating a gathering. Demonstration and evaluation concerned simulated behaviour. | How can a player follow significant events in a world that changes while they are away, without an exhaustive recap or an unwanted spoiler? |
| *Office Whispers* (Zargham and colleagues, 2026) | Players in an exploratory VR study appreciated expressive freedom when spoken NPC replies felt believable. Inconsistent, incorrect or unhelpful replies disrupted play. | Can players question a character through authored choices, text or speech and still reach the same evidence? How do they distinguish a character's intentional deception from a system error? |
| *What Can I Do for You?* (Zhang, Zhao and Simeone, 2026) | In a VR puzzle study with 24 participants, assistance reduced workload. Fully autonomous puzzle completion yielded the lowest workload and a poorer player experience in that setting. | Which parts would this player like to direct, share, delegate or do alone? Does the answer change across a session? |
| *Game AI Assistant for Players with Disabilities* (2026) | In exploratory interviews with seven disabled players shown a prototype, participants valued some help during preparation and described unsolicited intervention during concentrated play as disruptive. | Can players set when help is welcome using explicit preferences and game events? What should still be conveyed immediately, and through which channel? |
| *The Double-Edged Sword of Open-Ended Interaction* (2026 preprint) | A 130-participant prototype comparison found higher cognitive load for language-model NPCs and no statistically significant overall improvement in game experience, alongside some gains in perceived autonomy. | When would a small set of discoverable prompts or an authored route offer more usable freedom than an empty text box? |
| *PUBG Ally* (KRAFTON and NVIDIA, two-week beta in June 2026) | The developers describe a teammate combining conventional behaviour for fast actions with models for context and communication. This is developer evidence of a deployed experiment. | Which parts of an assist need predictable game rules and timings? Which can tolerate improvisation? |

See the [sources](#sources) for the studies and the beta description. These findings motivate the proposals below. Different games, access methods, cohorts and sessions may produce different experiences. Test the design with players and judge the observed result at the level of the activity and access route.

## 4. Explore roles, authority and interaction

### Roles the player might want

| Role | A possible use | Boundary to explore |
| --- | --- | --- |
| Describe or translate | A blind player asks what changed in a room. A Deaf player gets an equivalent cue for an approaching sound. | Derive detail from information already available to the player. Match timing, avoid masking other cues and keep authored critical signals available. |
| Help me re-enter | A player returning after a break requests a brief account of their last decision and unresolved objectives. | Use the player's observed event history and mark uncertainty. Keep summaries short by default and let the player choose how much detail to revisit. |
| Help me learn | A player asks for the next smallest hint, a repeatable demonstration or a rehearsal at a chosen pace. | Give the player control over spoiler level and whether the game returns control after a demonstration. |
| Carry out a choice | The player chooses the destination and asks the agent to perform a demanding traversal sequence. | Authorise a destination, valid actions and expiry. Tell the player when control returns and what changed if the sequence stopped part-way. |
| Collaborate in the world | A companion operates one part of a cooperative mechanism or joins the player in discussing a plan. | Agree who may take initiative. Make room for the player's contribution and let them choose human or AI partners where supported. |
| Relay communication | A player converts a typed, selected or AAC-composed message into a team message or listens to a private summary. | Preserve authorship, show the recipient, confirm before sending when needed, and respect whose communications can be processed. AAC means augmentative and alternative communication. |
| Support expressive play | A player directs a companion character's pose in a photo mode or iterates on dialogue in a role-playing scene. | Let the player edit, reject or keep creative contributions. Explore which interactions feel like self-expression and which feel like the agent speaking for them. |

### Give the player separate choices

1. **What the agent can do.** Separate describing, suggesting, rehearsing and acting. Allow different settings for navigation, puzzles, communication and social play. A single “amount of help” slider hides those choices.
2. **Who initiates.** Offer request-only help, player-selected triggers or suggestions at agreed moments. A player might ask for recaps at checkpoints but want silence during active play.
3. **How long permission lasts.** Distinguish this action, this scene, this session and a preference the player chooses to save. Show what is active and how to revoke it while playing.
4. **How interaction happens.** Offer suitable equivalents such as controller shortcuts, keyboard or switch access, text, speech, captions and supported audio. Short responses, repeat and accessible history can matter as much as the initial input.
5. **How control returns.** Make takeover available through the same access routes used for play. Acknowledge the request immediately through an available channel and signal actual cessation separately. State what already changed and offer recovery where the game permits it.

For actions, prototype a short **permission record** with who authorised the action, the role, target, scope, expiry, mode and stop behaviour. Enforce it in the game independently of model output. Use the engine's accepted events for action confirmation. Handle stale targets, changed modes, timeouts and partial completion. Where a confirmation would arrive too late to be usable, test a scoped standing instruction or move the decision to a controllable moment. Set hard rules for spending, public messages, deletion and irreversible progress choices.

For information, give each role a view limited to what the player is entitled to perceive in that mode. Keep unseen rooms, opponents' private information and unrevealed solutions outside that view. Carry forward which facts are verified, when they were observed and whether the agent is inferring anything. A game system can render an essential warning directly and allow the agent to explain it after the event. Re-evaluate after updates to the model, content, controls or game rules.

## 5. Sketch three different kinds of play

### An exploration game that protects discovery

A player wants to map an abandoned observatory. The essential challenge is deciding where to explore and putting clues together. A clue is conveyed by a brief flash and an echo coming from a particular direction. Prototype an authored spatial cue through appropriate visual, audio and haptic routes and an on-demand description. The description can tell the player the direction and change they could have perceived. The player chooses whether to ask for a hint about what it means.

Test on first encounter and after a break. Introduce an incorrect or stale observation and test correction. Ask whether descriptions made discovery possible, arrived in time, spoiled a reveal, masked another cue or disrupted suspense. How different can the presentation be while preserving the same opportunity to investigate?

### A cooperative puzzle that protects contribution

Two plates must be held while another object moves. A player wants to work out and execute the plan but finds simultaneous sustained inputs tiring. Prototype a toggle, a directed companion and joint planning. For directed action, the player specifies which plate to hold and for how long. The companion signals when it is in place. A handover tells the player which plate is still held if their connection drops.

Compare the player's ability to plan, execute, revise and recover, along with effort and the contribution they felt they made. Include a player who prefers a whole step delegated to conserve energy. Would the option allow them to enjoy the rest of the game? Could the mechanic itself make room for different contributions in human co-op?

### A ranked team mode that protects access and shared rules

A player wants to follow team calls and contribute through text. Prototype team captions, private concise recaps and player-reviewed messages. Describe which channels each feature reads and what other players are told. Keep public disclosure limited to what shared rules need, such as whether a squad member is AI or what gameplay capabilities are available. Protect the player's private access choices.

Test whether assistance changes the information, timing, execution or coordination available relative to the mode's rules. Check assistive hardware and software in the anti-cheat environment and provide an accessible appeal route. Separate ordinary input equivalence from capabilities that can make tactical decisions or execute actions independently. How could competitive rules be defined in terms of actual capability and advantage rather than device type or access settings? See [Microsoft's accessibility guidance for gaming AI](https://learn.microsoft.com/en-us/gaming/accessibility/accessibility-of-gaming-ai).

## 6. Protect dignity and privacy

Design around a **chosen support preference** and necessary game context. “Short recaps on request” can be stored as a setting without interpreting slower reactions, voice patterns, controller type or gaze as evidence of a condition. Access choices may still be sensitive. Give players private settings and make any saved preference or memory inspectable, correctable and deletable where applicable. Explain how long it lasts and whether it follows them across devices or games.

Map data from access to processing, transmission, retention, sharing and deletion. For each field, record the purpose, recipient, retention and alternative if the player declines optional processing. Use game events or local processing where feasible. If voice, screen information or another person's messages leave the device, check the actual flows including logs, vendor settings and onward use. Separate feature operation, quality measurement and model training. Keep research and optional analytics independent from access to play. Use aggregates only where small groups and linked records are adequately protected from identification.

Consult [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability), its [data-flow review guidance](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Assistive_Technology_Data_Flows_Risks_and_Review.md) and [Nothing About Us Without Us](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Nothing_About_Us_Without_Us.md). Ask players what support would feel private and welcome in their actual play situations, including shared screens and streaming. Include teammates and affected players in data and social design decisions.

## 7. Design and research methods

| Stage | How to work | What to record |
| --- | --- | --- |
| Co-design the goal | Include Deaf, disabled and neurodivergent players in mainstream play research and specialist studies. Recruit people with differing play styles and combinations of access needs, including people previously excluded. Budget fair pay, breaks, accessible materials and access support. Let players help set questions and challenge interpretations. | Intended player outcomes, circumstances, whose views changed a decision and gaps in participation. |
| Walk the core loop | Map perceive, decide, act, feedback and recover. Include settings, onboarding, live play, return after a break and social interaction. Use play-throughs, observation and barrier replay with willing participants. | For each barrier, record which demand mattered, which part of the experience it affected and which parts players want to retain. |
| Make competing prototypes | Compare the best feasible authored route, bounded agent assistance and a hybrid. Use paper, scripted interactions or a disclosed human-operated prototype before investing in a live model. Hold game objectives and content comparable where possible. | Hypotheses and trade-offs, including when players prefer each option and what their choices depend on. |
| Test shifts in control | Practise enabling help, changing input, stopping, resuming and correcting it under representative timing. Seed stale clues, misrecognition, partial action and service loss. In multiplayer, test mode changes and effects on other players. | Event and notice times, incorrect or unauthorised actions, what players perceived, recovery steps, unresolved effects and working fallback routes. |
| Observe repeated play | Where practical, use matched tasks or vary the order to reduce learning effects. Avoid think-aloud during high-concentration play if it changes the task. Follow up after players have learned the feature and after a gap. | Learnability, timing, role and preference changes, accumulated effort, repeat use, and whether players felt in control and able to contribute. |
| Review with players | Compare functional, informational and emotional outcomes. Discuss findings and disagreements with participants. Agree what needs redesign, who owns it and when to repeat the test. | Evidence by tested need and route, examples of exclusion or harm, limits of the study and decisions with named owners. |

### Define success before playtesting

Use measures matched to the experience. Completion, error counts and elapsed time can help. Pair them with players' accounts of enjoyment, challenge, privacy, control and ownership, and with whether they could participate at all. Inspect setup time, wait time, interruptions, missed cues, correction effort, fatigue and reliance on unwanted help. A faster completion provides weak evidence if the player lost their chance to make the interesting decision.

Write thresholds against the specific activity and jointly agree them before data collection. For example, check whether a player receives a cue in enough time to make the same meaningful decision through their chosen route. In a scene that permits pausing, a different presentation with more time may preserve the decision. Record how timing was set and whose experience it reflects. For authority, expect every tested out-of-scope action to be blocked. For recovery, observe whether play can resume from truthful state through the alternative route.

Use the repository's scoped evidence labels where useful. Identify each hypothesis, participant context, build and mode, finding and limitation. Mark missing evidence as unknown. A serious barrier for one tested group remains a shortfall even when a pooled average looks good. Obtain the responsible human's decision before accepting a remaining design limit. Use [LGIR+S evaluation guidance](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/docs/evaluation-and-claims.md) for the wider distinction between results and claims.

### Copyable design brief

- **Player goal and setting** — What does the person want to do or enjoy, with whom and under what game rules?
- **Essential experience and demand** — Which choices, skills, emotions or relationships should survive the design change? Who decided?
- **Barrier and baseline** — Where is access lost and what authored or conventional routes already address it?
- **Proposed role and authority** — What can the agent see, say or do? Who initiates, for how long, and how is control returned?
- **Access and reliability** — How can help be invoked, understood, corrected, stopped and used after a failure?
- **Privacy and shared play** — What data and other people are affected? What changes with mode or audience?
- **Comparisons and evidence** — Which alternatives, scenarios, thresholds and player experiences will guide a decision?

## Sources

- Double FW Ltd. [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) and [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability).
- Hunicke, LeBlanc and Zubek (2004). [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).
- Sweetser and Wyeth (2005). [GameFlow: A Model for Evaluating Player Enjoyment in Games](https://doi.org/10.1145/1077246.1077253).
- Ryan, Rigby and Przybylski (2006). [The Motivational Pull of Video Games](https://doi.org/10.1007/s11031-006-9051-8).
- Park and colleagues (2023). [Generative Agents: Interactive Simulacra of Human Behavior](https://doi.org/10.1145/3586183.3606763).
- Zargham and colleagues (2026). [Dialogs with GenAI NPCs](https://doi.org/10.1080/10447318.2026.2620647).
- Zhang, Zhao and Simeone (2026). [“What Can I Do for You”: How Should AI Companions Provide Assistance to Players in Virtual Reality Games](https://doi.org/10.1145/3822518.3830043).
- [Design Principles of Game AI Assistant (GAIA) for Players with Disabilities](https://doi.org/10.1145/3742413.3789155) (2026).
- [The Double-Edged Sword of Open-Ended Interaction](https://arxiv.org/abs/2604.10107) (2026 preprint).
- NVIDIA (2026). [PUBG Ally Duo Mode beta](https://www.nvidia.com/en-us/geforce/news/pubg-ally-ai-teammate-beta-available-now/), a developer description.
- Microsoft. [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines) and [Accessibility of Gaming AI Experiences](https://learn.microsoft.com/en-us/gaming/accessibility/accessibility-of-gaming-ai).
