# Public service design system documentation

Use the [human-readable catalogue](RAG%20Server%20Documentation/Human_Readable_Catalogue/README.md) to select owning guides and verification routes. It is a generated navigation aid, not independent evidence, and is excluded from RAG ingestion and dataset export. Follow the canonical sources at the same revision.

Document ID: `PSDS-DOC-0097`

Design guidance and accessibility checks for public-service websites and applications. Each guide has a stable document ID. Resolve its path at the revision you are using. Component test pages are incorporated into the corresponding guides. The examples use synthetic content and British English.

## Acknowledgements

The [U.S. Web Design System (USWDS)](https://designsystem.digital.gov/) provided the foundation for the component, pattern and utility guidance in this repository.

Thank you to the people at 18F and the U.S. Digital Service who created USWDS, and to the maintainers at the U.S. General Services Administration and the wider open-source community who have built, tested and documented it over the years. You can read more about the [project’s history](https://designsystem.digital.gov/about/) and the [USWDS community](https://designsystem.digital.gov/about/community/).

Double FW maintains this independent adaptation. We have adapted the examples for a wider public-service context and added accessibility testing and guidance for design, implementation and vendor assurance.

## Start here for agents

1. Pin the repository commit and use the [agent instructions](AGENTS.md) to select the task and scope.
2. Resolve the stable ID in the [repository identifier register](guidance/identifier-register.json). Open the recorded path and anchor at that same commit.
3. Read the complete source section. For a component, follow the [component contract directory](guidance/templates/component-semantics-contract.md#component-contract-directory). For verification, retrieve the applicable test procedure, expected outcome and conditions.
4. Record the observed result against the host build and environment. The [supplier-to-buyer pilot](guidance/vendor-procurement/delivery-checklist.md#executed-pilot--supplier-to-charity-handoff) shows how a result changes between builds.

## From a decision to evidence

For a shared-phone application, the service owner records whether to offer an optional reminder. The designer and developer use the [component semantics contract](guidance/templates/component-semantics-contract.md) to agree how saving works and what feedback the person receives. QA follows the reminder decision to PSDS-TEST-0001 for delivery and PSDS-TEST-0002 for draft recovery. The adopting service records each result with its build, source commit and local decision.

## Procurement and internal delivery

Suppliers can use the [vendor checklist](guidance/vendor-procurement/delivery-checklist.md) and [jurisdiction profiles](guidance/vendor-procurement/jurisdiction-and-reporting.md) to prepare tender responses and maintain release evidence. Service owners can use the [internal workflow](guidance/internal-delivery/service-workflow.md) to assess the deployed journey and route sprint findings.

## Adapt a service brand

Choose the core family and fallback order using [Font size and family](guidance/utilities/font-size-and-family.md#choose-the-family-and-fallback). Map brand colours to semantic roles and verify component states and Windows contrast themes using [Colour](guidance/utilities/example_colours.md#map-the-brand-palette-to-roles). Record the tested combinations in the host service.

## Find a guide

### Which guide do I need?

| When you need to… | Use this guide |
|---|---|
| Agree what a good service experience should deliver | [Design principles](guidance/principles/design-principles.md) |
| Adopt or adapt a pattern for a service | [Using a design system](guidance/principles/using-a-design-system.md) |
| Support someone under pressure or dealing with sensitive information | [Trauma-informed and cognitive design](guidance/principles/trauma-informed-and-cognitive-design.md) |
| Assign responsibility for checks and handoffs | [Integrated accessibility](guidance/principles/integrated-accessibility.md) |
| Choose journeys, conditions and priorities for testing | [Strategies in accessibility testing](guidance/principles/strategies-in-accessibility-testing.md) |
| Run a check and interpret the result | [Testing techniques](guidance/principles/testing-techniques.md) |

### Components, patterns and other guidance

- [Components](guidance/components/overview.md)
- [Patterns](guidance/patterns/intro.md) with guides for [creating a profile](guidance/patterns/create-a-user-profile.md), [completing a complex form](guidance/patterns/complete-a-complex-form.md) and [selecting a language](guidance/patterns/select-a-language.md)
- [Utilities](guidance/utilities.md)
- [Templates](guidance/templates/form-templates.md) and the [404 page](guidance/templates/404-page.md)

## Use with a design or implementation agent

Start with the user’s task and select the relevant guide. Use the guidance to specify expected behaviour, the code to understand structure, and the tests to verify a representative build. For automated retrieval or dataset assembly, use [AGENTS.md](AGENTS.md).

The examples depend on the host for routes, assets, tokens and interaction code where indicated. Verify the implementation in its service journey, including the applicable legal baseline and supported browsers, devices and assistive technologies.

## Companion repositories

| Retrieve when | Repository | Expected agent output |
|---|---|---|
| Different input or output modes, language switching, navigation or live feedback | [Design Thinking: multimodal design (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md) | Specify equivalent cues, actions and state across modalities. Use structural semantics and test the supported input and output paths. |
| Research coverage, prioritisation or functional access needs | [Accessibility Demographics](https://github.com/Double-FW/Accessibility_Demographics) | Select outcome-based participant segments and document coverage gaps. Keep population estimates separate from evidence about this service. |
| AI influences a public-service outcome | [EU AI Act accessibility, disability rights and delivery](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery) | Identify the system role, applicable duties, oversight and evidence owners. Escalate rights-impacting or unresolved decisions to the service owner. |
| The service operates across jurisdictions | [Global accessibility regulatory requirements](https://github.com/Double-FW/Global_Accessiblity_Regulatory_Requirements) | Map jurisdictions, service scope and evidence obligations. Verify applicability and current rules against primary sources. |
| European public-sector web or mobile services, procurement or monitoring | [EU Web Accessibility Directive and EN 301 549](https://github.com/Double-FW/EU-Web-Accessibility-Directive_EN301549) | Map obligations to the relevant technical tests, evidence and reporting duties. Confirm the applicable edition and local requirements. |
| Charts, maps or complex graphics convey information | [Accessible charts, graphs and maps](https://github.com/Double-FW/Accessible_Charts_Graphs_and_Maps) | Determine the visual insight, then provide equivalent summaries, values and interactions. Validate that all representations use the same data and filter state. |
| Type tokens, font fallbacks or brand typography | [Accessible typography for UX and brand systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems) | Check character distinction, script coverage, fallback metrics, line length and user overrides before setting tokens. Test with service content at the smallest and largest supported sizes. |
| Conversational routing, assistance or an automated service entry point | [Accessible chatbots](https://github.com/Double-FW/Accessible-Chatbots) | Apply conversation semantics, status announcements, interruption recovery and a usable handoff to a person. |
| Long forms, interruption, confirmation or task recovery | [Cognitive UX design](https://github.com/Double-FW/Cognitive-UX-Design) | Reduce recall demands with plain instructions, visible progress, review and recoverable state. Evaluate whether returning users can resume confidently. |
| Confirmations, invitations, recovery or notifications delivered by email | [Accessible email design](https://github.com/Double-FW/Accessible-Email-Design) | Specify meaningful subject, text and links, accessible reading order and equivalent instructions on the service. Test the handoff in supported email clients. |
| Personal attributes, disability information, identifiers or training evidence | [Data ethics and disability](https://github.com/Double-FW/Data_Ethics_and_Disability) | Record purpose, minimisation, access and retention. Use synthetic data for fixtures and keep disclosures, raw identifiers and live user records out of training. |

## Licence

See [LICENSE](LICENSE) for the MIT licence covering Double FW’s original contributions. Material adapted from the U.S. Web Design System documentation retains its [CC0 1.0 Universal public-domain dedication](https://github.com/uswds/uswds-site/blob/main/LICENSE.md).

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for a pinned, reproducible source selection, chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Use the original committed source and applicable IDs for citations, keep guidance and evidence separate, and follow the existing instructions above. The package does not deploy a server or certify a service.
