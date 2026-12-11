# Inclusive game purchases and player-directed assistance

**Status:** proposed guidance for review. The scenarios and expected outcomes are fictional hypotheses, not evidence of a tested game, store, chatbot or agent. Start with what a player wants: to find a game, understand an offer, buy something deliberately, keep playing, get help or decide not to spend. A purchase must not be necessary to escape an avoidable accessibility barrier.

Use this guide for game and platform stores, in-game shops and conversational or chatbot-led buying, whether the experience is digital, physical or mixed. It complements the [inclusive play guide](Inclusive_Play_Coverage_and_Practical_Design.md), [player-directed agentic framework](Player_Directed_Agentic_Accessibility_Framework_for_Games.md) and [Fair Trade UX design system](https://github.com/Double-FW/Fair_Trade_UX_design_system). The checkout owner, platform, device, store, payment provider, age and local rules determine actual capabilities and duties. Do not imply a setting, API, legal obligation or purchase protection exists until it is verified for the real environment.

## What a player should be able to expect

- I can discover and compare games or content, including information about accessibility, without first paying or disclosing a diagnosis.
- I can understand what I will receive, the full cost and constraints, and whether a purchase is needed, optional, recurring, randomised or consumable.
- I can make, change or decline a decision using interaction methods and accessible presentation that work for me. I can take the time I need.
- My existing accessibility choices carry through where supported and authorised. If they cannot, I can choose an accessible alternative without losing my place.
- An assistant helps only within the role and authority I choose. It is clear whether it is explaining, recommending, preparing or placing an order.
- I can tell whether an order is only proposed, submitted, pending, confirmed, failed or unknown; I can retrieve what I bought, question a charge and seek support.
- I can use an accessible route without an agent, and a positive rating or a completed sale cannot erase exclusion, unwanted spending or a privacy breach.

## 1. Map the complete purchase journey

| Moment | Player intention and game-specific questions | Design and evaluation |
| --- | --- | --- |
| Discover a game or item | Will this game, downloadable content, skin, expansion, currency or service work for me and give me what I expect? | Give usable, current accessibility information by platform and game version, including known gaps, controller support and how settings interact. Distinguish developer claims from independently tested outcomes; avoid guarantees without evidence. Preserve trailers, screenshots and important descriptions across suitable visual and nonvisual routes. |
| Compare and choose | Can I see the same meaningful options, quality and conditions without being rushed? | Show item purpose, compatibility, ownership or licence, availability, age suitability, region and device restrictions, online requirements, installation space and whether play or progress is affected. Make sponsored rankings or commercial incentives identifiable. |
| Review price and commitment | What will I really pay, receive and be able to undo? | Show local-currency price where available, taxes and fees when known, subscriptions and renewal, account requirements, refund limits, irreversible consumption and the actual seller. Explain randomised rewards and odds where supplied; flag unknown odds. Do not imply a reward or game outcome is guaranteed. |
| Authorise payment | Can I review, change, decline and confirm without leaving my supported interaction? | Preserve accessible choices through game, console or platform overlay, payment provider and return. Show whether an adult, account holder or other authorised person must approve. Do not infer the authority of a supporter or assistant. |
| Fulfil and return to play | Did I receive the correct item, entitlement or currency and can I use it? | Distinguish payment, entitlement, download, installation and activation. Verify the actual state, explain pending or unavailable items, preserve the player’s game and settings, and allow the person to resume without losing progress. |
| Recover and leave | Can I challenge a charge, cancel a subscription or get support? | Offer usable receipt and transaction history, accessible refund and complaint paths, meaningful human help and status tracking. Explain the consequences of cancellation and any expiry; do not require a new purchase to reach support. |

Use the [customer lifecycle shopping guidance](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Inclusive_Shopping_and_Fair_Trade_Guidance.md) for journey and emotional outcomes, and [Fair Trade's journey index](https://github.com/Double-FW/Fair_Trade_UX_design_system/blob/main/Agent_Journey_Routing_Index.md) for detailed search, basket, payment, confirmation and error routes. Adapt web examples to the actual console, mobile, native or physical host; the HTML examples do not implement those hosts.

## 2. Three purchase routes

### Game and platform stores

Support finding, filtering and comparing games, editions, accessibility information, downloadable content and platform compatibility. Present complete conditions before commitment: base game requirements, subscription or online access, total cost, entitlement, region, account and supported versions. Accessible product summaries must preserve material meaning from visual promotional content, ratings and trailers; allow players to get equivalent detail without watching or hearing a trailer.

Make add-to-basket, wish list, purchase, download, installation and refund states distinguishable. Provide usable authentication and payment-provider handoffs; maintain the player's chosen accessibility modes and privacy where supported. A store's description or a label is not evidence that a particular player can use or enjoy a game.

### In-game purchases

Explain whether an item is cosmetic, functional, consumable, randomised, required to progress or time-limited. Identify whose account and wallet is charged and whether the item is available only to a character, platform or account. Show real-world currency and all material terms before a financial commitment; where virtual currency is used, make the exchange rate, bundle amount, leftover balance and actual cash spend understandable. If an exact cash equivalent cannot be determined, explain the reason and show the best available breakdown rather than inventing one.

A player should be able to inspect, decline or postpone an offer without losing progress. Avoid timers that deny time to understand, controls that resemble gameplay actions, repeated prompts after refusal, confusing defaults, and purchases initiated by an accidental tap or voice command. Separate access adjustments from purchasable advantages: an optional paid cosmetic is different from making a necessary access feature available only through payment. Review the effect of paid assistance on autonomy, fairness and the experience of other players; do not assume all paid support is either harmless or disallowed.

Do not expose a player to unavoidable sensory effects or alerts when entering a store. Pause or provide a usable return point when an overlay interrupts play; communicate effects on a live multiplayer session honestly and preserve choice where pausing the game itself is impossible.

### Chatbot and conversational purchases

A chatbot may answer questions, compare offers, prepare a basket or, if technically supported and specifically authorised, place an order. Make the distinction and the seller or operator clear at the point it matters. Offer accessible text and controls alongside any voice route; let the player review and correct the transcript, inspect product details and prices, decline and reach a human or non-chat route.

Identify sponsored recommendations, affiliate relationships, omitted suppliers and uncertain, stale or incomplete information. Do not invent accessibility support, availability, refunds, odds or an order confirmation. A conversational suggestion is not a purchase, and a player's request for information is not authorisation to spend. For detail use [Accessible Chatbots](https://github.com/Double-FW/Accessible-Chatbots/blob/main/LGIR_S_Design_Thinking_for_Accessible_Chat.md) and [agentic shopping](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Agentic_Shopping_and_Delegation.md).

## Purchase and account communications by email

Use [Double FW's email accessibility guidance](https://github.com/Double-FW/Accessible-Email-Design/blob/main/Email_Accessibility.md) when a game, platform, store or chatbot journey sends email. Consider sign-in confirmation, verification and one-time codes, password reset, offers and game information, purchase receipts, virtual-currency or entitlement confirmation, parental approval requests, subscription renewal, delivery, refunds, cancellations and support. Identify who sends each message and what the player or authorised adult must do next.

Keep the item, real-world price and material conditions, approval or transaction status, relevant deadline, next action and support route understandable in the actual delivered message. Preserve essential meaning in accessible HTML and any supplied plain-text version. Do not reveal a player's accessibility settings, diagnosis, credentials, one-time code or purchase details to an unauthorised person. Family and shared-account messages need particular care; an adult approval request is not confirmation that a purchase occurred.

Test final messages in supported email clients and with relevant assistive technology. Follow the verification link, approval, receipt or support route through to the game, store, provider or chatbot, including expired or delayed messages and a usable way to recover. Respect player communication choices where supported, but do not assume a game or platform setting is available to an email client or external provider. Offer an appropriate supported alternative where email cannot be used. A prepared, queued, sent or delivered message does not prove an order, entitlement or player outcome.

## 3. Respect existing accessibility choices

A player may have chosen platform, operating-system, game, controller or assistive-technology settings such as captions, text size, contrast, motion reduction, audio mix, nonvisual output, button remapping, timing or communication preferences. Settings may be local to a device or account, accessible to some applications but not others, and may change. A game setting does not automatically grant another service or agent the technical ability or permission to read it.

1. **Identify the actual boundary.** Record which game, platform, overlay, browser, store, provider or agent owns each setting; check documented capability and the player's actual authorisation. Do not claim automatic inheritance across a handoff without integration evidence.
2. **Respect what is available.** Apply supported settings within their scope and preserve them through changes of game state, controller and device. A store should also offer accessible baseline interaction before any preference can be selected.
3. **Explain gaps and offer choice.** When a setting cannot be read or carried across, say what is unavailable in a usable way. Let the player choose or adjust relevant preferences in the new context, continue without sharing or use another suitable route. Do not block a purchase simply because a profile is unavailable.
4. **Share only what is needed.** Ask the player to choose whether to share the specific preference with a named receiving service when the actual basis and context require it. Explain purpose, recipients and duration; let the player inspect, change or withdraw the choice. Use the smallest useful setting, not an accessibility profile, diagnosis or gameplay history by default.
5. **Handle conflicts and changes.** Explain when a platform setting and a game or store setting differ; allow the player to resolve the conflict for the context, or state the governing restriction. Avoid silent overrides. Make temporary changes reversible and preserve the game setting when returning from a store.
6. **Confirm the experience.** Test whether captions, focus, remapping, speech, audio mix, reading order, timing and privacy actually work through the whole handoff. An accessible menu or a settings flag alone does not prove the payment overlay or receipt is accessible.

Do not infer disability, age, vulnerability, financial situation or purchase intent from a setting, behaviour or chosen device. Never use access needs to target pressure, withhold choices or charge more. Distinguish a player-stated preference from an inference, and provide a way to correct or remove it. Apply privacy and security controls appropriate to the actual data and service; see [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability).

## 4. Apply LGIR+S when an agent helps

[LGIR+S](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) is draft guidance for the entire agentic experience. A normal settings feature or scripted checkout does not automatically become an agent; use these questions where a system interprets a goal, makes choices, adapts or acts.

| Principle | Purchase question | Design and evidence |
| --- | --- | --- |
| Legible | Can I tell whether the assistant is searching, suggesting, waiting for me, acting or finished? | Present source, seller, sponsorship, current state, price, permissions and material warnings through the player's available modes; do not describe a proposal as a completed order. |
| Governable | Can I choose the help, spending limit and actions, then pause, change or withdraw authority? | Separate explanation, search, basket, payment and recurring purchases. Enforce actual limits at action boundaries. Explain any action already submitted and what remains reversible. |
| Interpretable | Can I understand and question the factors behind a recommendation or action? | Explain material features, compatibility, missing information, sources and commercial influence. Permit correction and challenge without exposing private data unnecessarily. |
| Robust | Can I depend on the journey through handoffs, changing settings and errors? | Preserve supported preferences and progress. If payment outcome is unknown, check the payment and entitlement records before retrying; never blindly repeat a potentially charged action. |
| Satisfactory | Did the assistance help me achieve what mattered, with comparable choice, quality, effort and privacy? | Ask about independence, enjoyment, confidence, cost and work needed to supervise, correct or recover. Consider the account holder, recipient, teammates and other affected people. |

Offer understandable choices to use, adjust or turn off assistance. Clearly separate customer-directed assistance from a retailer-controlled sales bot. The agent must not infer authority to buy from gameplay consent, account sign-in, prior settings or a request to explain an item. Authorisation may be bounded in advance where actually supported; do not require redundant confirmation for each action within valid, explicit authority. Reconfirm or stop when the action exceeds it. Avoid requesting passwords, full payment credentials or sensitive information in chat.

## 5. Interaction and handoff checks

Test each relevant state—normal, loading, no results, invalid input, price change, expired offer, declined, cancelled, pending, interrupted, unknown and confirmed—on real supported hosts and combinations.

| Route or output | Questions for the team |
| --- | --- |
| Keyboard, controller, switch and other assistive input | Can the person reach named items and every action, move predictably through overlays, edit choices, refuse and return to play without a trap? Are remappings respected where supported? |
| Pointer and touch | Are targets identifiable and usable at the supported scale? Can people correct accidental input and complete an action without a required drag or precision gesture where an alternative is needed? |
| Voice control and conversational input | Can people distinguish repeated controls by name, correct recognition and navigate without speaking secrets aloud? Is there a non-vocal route? |
| Visual-only presentation | Are price, currency, timing, choices, warnings, errors, progress and confirmation visible in text or other usable visual forms without relying on sound or colour alone? Can players adjust size and contrast where supported? |
| Audio-only and nonvisual access | Are product identity, cost, offer conditions, relevant changes and transaction status available in a useful order through supported nonvisual technology? Can people request details without a forced long monologue? Consider braille or tactile routes, not only speech. |
| Combined or changing needs | Can a player switch input or output, control captions and audio, and resume after interruption? Check deafblind, limited reach and cognition, limited hearing or vision, reduced manipulation and photosensitive risk as relevant, including overlapping needs. |

Use all 11 functional perspectives in [EAA Annex I, Section VII](https://eur-lex.europa.eu/eli/dir/2019/882/oj) as a starting lens, including privacy when using accessibility features. This is not a claim that the Act applies to every game or purchase. Apply [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [EN 301 549](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/03.02.01_60/en_301549v030201p.pdf) where appropriate to the actual scope and edition; legal applicability requires a separate assessment.

## 6. Children, shared accounts and spending safeguards

Consider age-appropriate language, safeguarding, privacy, family settings and the actual authority of account holders, parents or chosen supporters. Do not assume every player is an adult or that a supporter can approve all actions. Make parental controls and approvals accessible to both the player and authorised adult, without exposing sensitive details unnecessarily. Show the player when a request is awaiting an approval and what happens if it is refused.

Clearly disclose real costs, recurring charges, virtual-currency conversions and randomised purchases. Do not use manipulative pressure, accidental purchase paths, targeted exploitation of inferred vulnerability or an inaccessible route as a reason to push a child or disabled player to spend. Check applicable platform and legal requirements separately.

## 7. Worked scenarios

These are proposed tests, not observed results.

### A. A console store and an accessible purchase overlay

A player uses large text, captions and remapped controls in a game and wants to buy an expansion. The game opens a platform-owned purchase overlay. The team verifies which settings are actually available to the overlay, rather than assuming game settings transfer. Where remapping does not carry through, the player can identify and use a supported alternative, inspect the full price, decline or confirm, and return to the same game state. Test supported devices, focus, settings conflict, failed payment and entitlement delivery with relevant players.

### B. An in-game currency purchase

A player wants a cosmetic item priced in virtual coins. The in-game shop shows the coin price, available coin bundles and their actual cash prices, how many coins will remain and whether the item is account- or character-specific. The player can leave without buying. An accidental selection or interrupted payment does not silently complete a second transaction. Test whether players understand total spending and can recover using their chosen interaction, including a screen reader, controller and touch where supported.

### C. A chatbot prepares a purchase

A player asks a chatbot to find games with captions and a certain control option. The assistant reports the source, version and any uncertainty; it does not assume the player's diagnosis or that a matching label proves usability. It asks to use a relevant setting only when the actual context requires player permission, and offers a way to state the preference without sharing the original setting. The player may allow comparison and basket preparation while retaining purchase approval. Test an inaccessible payment handoff, conflicting preferences, price changes, withdrawal and unknown payment status.

### D. A child requests a purchase

A young player asks for an item. The service clearly shows its real cost and any randomised content, preserves accessible controls and sends a request to an authorised adult where the platform requires approval. It reports the request as pending, not purchased; refusal or absence of an adult does not trigger a purchase. Test privacy, accessible adult approval and a return to play without repeated prompts.

## 8. Evidence and research record

- Player goal, game/store version, jurisdiction, platform, account and actual authority:
- Purchase type, seller, real and virtual prices, entitlement, subscriptions, refund conditions and affected people:
- Inputs, outputs, assistive technology, game/platform settings, which preferences actually transferred and any unsupported gaps:
- Agent role, operator, relevant commercial influence, authorised actions, spending boundary, handoffs and revocation:
- Test scenarios, environment, data and transaction safeguards; use test accounts and sandbox payments, never real credentials in records.
- Expected and observed information, choice, timing, completion, cost, privacy, recovery, return to play and player-reported confidence, enjoyment or satisfaction:
- Evidence type, relevant customer or player participation, accessibility and consent arrangements, comparison route, limitations and who was unable to take part:
- Result for the stated scope: observed pass, fail, unknown or not applicable with a reason; owner, correction and retest. Do not turn an untested assumption into a pass.

Recruit and compensate people with relevant lived experience and include different needs, combinations and chosen support. Compare actual choice, quality, time, effort, cost, privacy and ability to participate when it matters; check whether the reference route is itself adequate. Automated checks, a successful purchase and satisfaction alone do not prove accessibility or consent. Record safety or access failures separately, not as an average.
