# Agent instructions

Document ID: `PSDS-DOC-0098`

## Scope and retrieval

Use guidance/**/*.md as the document set. Use each named Markdown file as the guide for its topic. Where a topic has subguides, a file such as guidance/patterns/create-a-user-profile.md introduces the topic and the matching directory contains its subguides. Store the stable document ID and source commit. Resolve paths and anchors at that revision. Keep the H1 with every section retrieved from the same document. Use principle, component, pattern, template, utility and workflow as the document kinds, and use British English (en-GB). Use the README and this file for routing and governance.

1. Classify the task by user goal, surface, variant and required behaviour. Retrieve the most specific guide, then follow relevant in-set links for dependencies.
2. Record source IDs, revision, resolved paths and sections, test conditions, applicability and WCAG criteria where stated. Keep test procedures together with expected results. Keep complete fenced code blocks with their variant heading and any stated dependencies.
3. Complete the [component semantics contract](guidance/templates/component-semantics-contract.md) for each behaviourally distinct variant with the host design system, visible and accessible names, semantics, focus, input methods, states, error recovery, data requirements and equivalent outputs. Prefer native elements when they satisfy the contract.
4. Translate the HTML and styling examples into host components, routes, tokens and assets. Map state, event and focus handling explicitly. Treat an example’s styling or JavaScript dependency as part of the integration work.
5. Run the relevant tests against the implemented journey. Record the build, variant, browser, input method, assistive technology and outcome. Label checks that are unrun, blocked or inapplicable. Report a pass only when the expected outcome was observed.

## Import principle decisions

Read the [governance map](guidance/principles/governance-map.json) when importing principles into a service governance system. Version 1 covers the shared-device reminder pilot. Resolve paths from the repository root at the revision being imported. Match records by stable ID, record the source commit and map the suggested role to a local decision owner. Keep local approvals and observed test results in the service’s records. An import creates guidance with verification pending. Revisit the local decision when its source or applicability changes.

## Resolve a test and its evidence

Use register titles to locate the source. Before implementing a requirement or assessing a result, read its full source section, including the procedure, expected outcome, applicability and surrounding setup. If an ID, path or anchor fails to resolve at the pinned commit, record the reference and revision, flag the gap to the owner and leave the assessment pending.

For example, follow the [reminder decision](guidance/principles/governance-map.json) to PSDS-REQ-0002. In the repository register, PSDS-TEST-0002 verifies that requirement. Open its [draft recovery procedure](guidance/principles/testing-techniques.md#psds-test-0002-verify-draft-recovery). The [pilot observations](pilots/save-draft/observations.json) record recovery after declining the reminder on build A and failure on build B. Each result belongs to that fixture and build. Record a fresh observation for an adopting service.

## Procurement and delivery workflows

For a supplier response, retrieve the [vendor checklist](guidance/vendor-procurement/delivery-checklist.md) and [market profiles](guidance/vendor-procurement/jurisdiction-and-reporting.md). For local acceptance and management reporting, retrieve the [internal delivery workflow](guidance/internal-delivery/service-workflow.md). Use workflow as the document kind for these guides. Pin evidence to the assessed build. Draft tickets and report rows within the host permissions and route unresolved claims to the named reviewer.

## Adapt a service brand

Choose the core family and fallback order using [Font size and family](guidance/utilities/font-size-and-family.md#choose-the-family-and-fallback). Map brand colours to semantic roles and verify component states and Windows contrast themes using [Colour](guidance/utilities/example_colours.md#map-the-brand-palette-to-roles). Record the tested combinations in the host service.

## Training and governance

- Keep guide text, code examples and test procedures connected through stable IDs and the imported revision, retaining resolved paths and section headings. Create an evaluation split by guide or closely related family to avoid leakage from near-duplicate variants.
- Treat examples as adapted guidance. Use the applicable version of the normative standard for conformance decisions. A component check alone cannot establish whole-service conformance.
- Exclude service records, credentials, National Insurance numbers and identifying demographic data. Use clearly synthetic values in examples and fixtures.
- Keep imported checklist procedures distinct from evidence collected against a host. Added checks marked as suggested are local verification guidance.
- Retrieve external companion material only when its trigger applies. Retain its source identifier, version and licence when preparing a training corpus. Ask the relevant service owner to resolve conflicts between policy, support commitments and design decisions.

## Companion retrieval

| Retrieve when | Repository | Expected agent output |
|---|---|---|
| Different input or output modes, language switching, navigation or live feedback | [Inclusive Multimodal UX](https://github.com/Double-FW/Inclusive-Multimodal-UX) | Specify equivalent cues, actions and state across modalities. Use structural semantics and test the supported input and output paths. |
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

## Stable identifiers

Resolve document, requirement and test IDs through the [repository register](guidance/identifier-register.json). It incorporates the [principles pilot register](guidance/principles/identifier-register.json). An expected outcome inherits the applicability and advisory status of its check. Record the local baseline before treating it as mandatory. Record the local adoption decision, imported Git commit, test ID, build and observed outcome. Resolve historical evidence at its recorded revision. Keep external criteria and versions separate.

Keep identifiers through renames and clarifications. For materially different obligations or outcomes allocate a fresh identifier. Retain the retired source entry with a retirement note and successor ID. Requirements from the reminder pilot apply when the service adopts the decision. Ordinary examples remain part of their guide.

Run `node scripts/principle-ids.mjs` from the repository root to regenerate the register. Then run `node scripts/repository-ids.mjs` to regenerate the repository register. Maintain test-to-requirement links in `guidance/test-requirements.json`. Resolve tests for a decision by looking up records whose verifies field matches its requirement IDs. Run both commands with `--check` to verify the published outputs. Allocate the next unused number for each kind and retain the ID in the source when moving text.
