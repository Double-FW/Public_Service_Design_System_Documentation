# Agent instructions

Use the [human-readable catalogue](RAG%20Server%20Documentation/Human_Readable_Catalogue/README.md) to select owning guides and verification routes. It is a generated navigation aid, not independent evidence, and is excluded from RAG ingestion and dataset export. Follow the canonical sources at the same revision.

Document ID: `PSDS-DOC-0098`

## Start here

Identify the requested output, user goal, service or journey step, host platform, and variant or states in scope. If the request spans several routes, carry the same source revision, local decisions and evidence through each handoff. Use British English (en-GB).

| Task | Start with | Return |
|---|---|---|
| Design or adapt a journey | [Find a guide](README.md#find-a-guide), then the most specific pattern and its dependencies | Intended behaviour, observable user outcomes, variants, assumptions and decisions for the service owner |
| Implement a component or pattern | The relevant guide and [component contract directory](guidance/templates/component-semantics-contract.md#component-contract-directory) | One [component semantics contract](guidance/templates/component-semantics-contract.md) for each behaviourally distinct variant, mapped to the host implementation and verification scenarios |
| Plan or run accessibility QA | [Strategies in accessibility testing](guidance/principles/strategies-in-accessibility-testing.md), [Testing techniques](guidance/principles/testing-techniques.md) and the applicable checks in the guide | A test plan when a representative build is unavailable. When testing is possible, return the observed results and remaining gaps for the build assessed. |
| Import a decision or review delivery evidence | [Import principle decisions](#import-principle-decisions) or [Procurement and delivery workflows](#procurement-and-delivery-workflows) | Local applicability, evidence scope, decision owner and any draft tickets or report entries requested |
| Maintain this repository | [Stable identifiers and repository checks](#stable-identifiers-and-repository-checks) | The revised guidance and, where affected, updated registers or export allowlist with check results |

For implementation, agree the intended behaviour through the contract. Record visible and accessible names, semantics, focus, supported input and output methods, states, error recovery and data requirements. Prefer native elements when they meet the contract. Map example HTML, styling, assets and routes to the host framework. Account for interaction dependencies, event and state handling, and focus transitions.

## Scope and retrieval

1. Pin the GitHub commit. Use the [README](README.md) and this file for routing and governance. Start with the most specific guide under `guidance/`, then follow relevant links for dependencies. A topic overview such as [Create a user profile](guidance/patterns/create-a-user-profile.md) introduces its matching subguides. Classify guides as principle, component, pattern, template, utility or workflow.
2. Look up a known `PSDS-DOC-…`, `PSDS-REQ-…` or `PSDS-TEST-…` by exact `id` in `records` in the [repository identifier register](guidance/identifier-register.json). Open the row's `path` and, where present, `anchor` at the pinned commit. For a requirement, find all rows whose `verifies` field matches that requirement ID, then read the applicable tests.
3. Carry the document ID, commit, resolved path, H1 and section heading into the result. For a test anchor inside a table, retrieve the column headings, the whole matching row and any surrounding setup or applicability. Keep each procedure with its expected result, conditions and WCAG criteria where stated. Keep fenced examples complete and retain their variant heading and dependencies.
4. If a reference fails to resolve, record the ID, path or anchor and commit, and raise the gap with its owner. Leave the affected conclusion pending and continue with independently verifiable work.

## Decisions and human handoffs

- Continue with a named, reversible assumption when it supports a useful draft. Record what depends on the assumption and when it needs confirmation.
- Ask the service owner and relevant host team to confirm supported platforms and assistive technology, workflow or recovery promises, data collection and retention, the applicable compliance baseline, and any risk acceptance or release decision. Pause the action or claim that depends on an unresolved decision.
- Use synthetic data and approved test accounts. When the relevant device, assistive technology, representative build or participant evidence is unavailable, record the gap, proposed method and owner. Route research with disabled people through the service's approved research process. Keep live participant data in the approved evidence system and refer to it by access-controlled reference.
- Draft tickets and report entries within the permissions granted for the task. Route external claims, release decisions and unresolved conflicts to the accountable human reviewer.

## Import principle decisions

Read the [governance map](guidance/principles/governance-map.json) when importing principles into a service governance system. Version 1 covers the shared-device reminder pilot. Resolve paths from the repository root at the revision being imported. Match records by stable ID, record the source commit and map the suggested role to a local decision owner. Keep local approvals and observed test results in the service’s records. An import creates guidance with verification pending. Revisit the local decision when its source or applicability changes.

## Resolve a test and its evidence

Apply the test to the actual journey, configuration and variant in scope. Confirm whether its expected outcome is part of the local baseline. Run the applicable checks in the relevant states of the representative build. Record the method and what was observed directly.

Use one row per scenario, build and test environment. For a proposed local check, record its local identifier and how it relates to any repository requirement.

| Test or local check ID | Journey, variant and state | Build and environment | Procedure and expected outcome | Observation and evidence | Status and next action |
|---|---|---|---|---|---|
| Repository test ID or local reference | User task, step and relevant state | Build or fixture, OS and browser, input method, assistive technology and versions where applicable | Source commit and reference, test conditions, applicability and expected outcome | Actual result and evidence reference, if observed | Status, reason where needed and owner of the next action |

- `pass` means the expected outcome was observed in the stated environment.
- `fail` means the check ran and the observed outcome differed from the expected one.
- `not run` means the check is applicable and still pending.
- `blocked` means a prerequisite prevented execution or a reliable observation. Record the blocker.
- `not applicable` requires a reason tied to the agreed service, variant or baseline.

Use the [reminder decision](guidance/principles/governance-map.json) to find `PSDS-REQ-0002`. Match it to `PSDS-TEST-0002` in the register and read the [draft recovery procedure](guidance/principles/testing-techniques.md#psds-test-0002-verify-draft-recovery). The [pilot observations](pilots/save-draft/observations.json) show recovery after declining the reminder on build A and failure on build B. Keep each observation attached to its fixture and build. For a new service, record `not run` until its test is performed, or `blocked` if a prerequisite is missing. Collect a fresh result on the adopting service's build. Use [Integrated accessibility](guidance/principles/integrated-accessibility.md#record-evidence-and-hand-off-findings) to hand off a finding.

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

## Stable identifiers and repository checks

The [repository identifier register](guidance/identifier-register.json) incorporates the [principles pilot register](guidance/principles/identifier-register.json). Keep identifiers through renames and clarifications. Allocate the next unused ID of the appropriate kind for a materially different obligation or outcome. Retain the retired source entry with a retirement note and successor ID. Maintain applicable test-to-requirement mappings in [guidance/test-requirements.json](guidance/test-requirements.json). Requirements from the reminder pilot apply when the service adopts the decision. Resolve historical evidence at its recorded revision and record the local adoption decision and baseline separately.

When a change affects registered IDs, titles, paths, anchors or relationships, regenerate the registers from the repository root in this order.

```sh
node scripts/principle-ids.mjs
node scripts/repository-ids.mjs
```

When adding, moving or retiring an exported guide, check the approved paths in [huggingface/export-config.json](huggingface/export-config.json) alongside the document register. The exporter checks that the configured Markdown paths match the registered document paths. Run the repository checks from the root and report their actual results.

```sh
node scripts/principle-ids.mjs --check
node scripts/repository-ids.mjs --check
python3 scripts/check-agent-routes.py
```

If the change affects a published ID or relationship, also run the [CI check against the base register](.github/workflows/identifier-checks.yml). These checks cover documentation integrity and representative retrieval routes. Service verification runs against the actual host.

## Retrieve from Hugging Face

Use a pinned [dataset revision](https://huggingface.co/datasets/GarethFW/Public_Service_Design_System) and read its `provenance.json` for the GitHub `source_commit`. Search `knowledge_chunks` using `document_id` and the heading path. Follow the source link at that commit or read the complete guide from `documents` when applicability, a dependency or a surrounding test procedure matters. Treat full-document and section records as overlapping representations of the same source. Resolve evidence and linked files outside the export, including pilot observations, in GitHub at the recorded commit. GitHub is the authoring source. The [sync setup](huggingface/SETUP.md) documents publication.

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for a pinned, reproducible source selection, chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Use the original committed source and applicable IDs for citations, keep guidance and evidence separate, and follow the existing instructions above. The package does not deploy a server or certify a service.
