# Supplier checklist for third-sector procurement

Document ID: `PSDS-DOC-0100`

Use this checklist when a charity, non-profit or public-service partner asks for evidence about a product. The bid lead owns the response, the product owner owns remediation and an authorised reviewer approves claims. Agree those roles with the buyer at intake.

## Connect the workflow

1. Give the AI system read access to the tender, approved legal profile, source register, component contracts, build inventory and test results. Limit write access to draft tickets, proposed report rows and review queues. Keep issued reports and signed decisions in a versioned store.
2. Pin the repository revision and the buyer’s standard, edition, clause and requested deliverable. Separate law, contract and local policy in the mapping. Record products, platforms, third-party components and exclusions. Obtain the buyer’s interpretation of ambiguous terms. [Jurisdiction and reporting profiles](jurisdiction-and-reporting.md)
3. Join the tender line to one or more external criteria, then link applicable PSDS requirement and test IDs. Record why each link applies, what the tests cover and which parts need a manual assessment. Preserve many-to-many links. A test title or matching number alone gives insufficient evidence.
4. Key each ticket by procurement, clause, product and variant so repeated sprint imports update the same item. Include affected user task, implementation approach, acceptance conditions, supported environments, owner, dependencies, tests and required artefact. A new standard edition creates a review item before it changes the agreed baseline.
5. Capture evidence after each run. Restrict raw evidence to authorised staff. Use synthetic records in examples and remove names, disability disclosures and contact details from reporting extracts.

## Shared evidence record

Use the same fields when handing evidence to the buyer. Keep a separate observation for each environment and outcome.

| Record | Minimum fields |
|---|---|
| Scope | Procurement ID, clause, jurisdiction, legal or contractual basis, standard and edition, criterion, feature, variant and exclusions |
| Source and delivery | Source commit, PSDS IDs, ticket ID, proposed approach, expected outcome, product version, build and configuration |
| Observation | Test ID or local procedure, method, environment and assistive technology, date, observed result, pass/fail/blocked/untested, restricted evidence reference, tester |
| Assessment | Criterion, covered and uncovered scope, limitations, confidence with reason, applicability rationale, reviewer, review date and retest trigger |
| Publication | Report edition and row, approved wording, evidence IDs, release version, approval and superseded report |

## Draft and review the report

- [ ] Select the buyer’s required format. Record the template version and evaluation methods. For an ACR, use the edition’s own definitions and permitted conformance terms. Write remarks that identify evaluated features, limitations and affected tasks.
- [ ] Aggregate relevant observations at criterion level. One component pass can coexist with a barrier elsewhere in the product. Record evidence gaps explicitly and request evaluation before proposing a positive claim. Ask the reviewer to substantiate any proposed “Not Applicable”.
- [ ] Route **moderate confidence** to a technical reviewer when evidence is partial, indirect or covers only some variants. Route **low confidence** to compliance and the evidence owner when evidence is missing, contradictory, stale or tied to a different build. Give each review a question, owner, due date and evidence needed. Keep the row pending while unresolved.
- [ ] A named approver checks scope, remarks, exceptions and the accessible report itself before issue. Archive the approved snapshot with its evidence and release. Produce a separate remediation roadmap with barrier, impact, owner, workaround, target milestone and retest.

## Sprint pilot — a changed Save draft button

A fictional tender requires keyboard operation for saving an application. Map the clause to the buyer’s specified edition of WCAG criterion 2.1.1. The Button contract and PSDS-TEST-0080 help check focus movement. Add a local check for activation because freedom from a focus trap alone cannot establish keyboard operation.

On the candidate build, tab to Save draft, activate with the keyboard, confirm one save request and return to the saved answers. Record browser, key, confirmation and outcome. Suppose desktop passes and the supported mobile keyboard route is untested. Draft a limited observation, mark the proposed criterion assessment moderate confidence and assign mobile testing to QA. Give design the feedback issue if the saved state is unclear. The product manager schedules the fix or missing coverage. Compliance reviews the revised evidence before releasing a buyer-facing claim.

At sprint close, compare changed components, dependencies and journeys against the last approved scope. Reopen affected evidence, carry outstanding barriers forward and show new requirements, stale claims and accepted fixes separately. Send the buyer the approved report, scope, known barriers and roadmap for [local acceptance](../internal-delivery/service-workflow.md).

## Executed pilot — supplier to charity handoff

This fictional UK charity procurement uses one contractual criterion, WCAG 2.2 Level A, 2.1.1 Keyboard. The charity requests a WCAG-edition ACR. This worked row stays in draft pending coverage review. The [captured observations](../../pilots/save-draft/observations.json) identify the source revision, fixture hash and browser version.

### Tender and delivery ticket

**Clause KBD-01.** An applicant using a keyboard must be able to save a draft. The buyer separately requires the deployed service to honour a declined reminder and allow the applicant to return to saved answers.

**Ticket CHARITY-01/KBD-01/draft-web.** The supplier product manager owns delivery. Use a native Save draft button with visible confirmation. Starting at the top of the page, tab to the reference field, enter a fictional reference, leave the reminder unchecked, tab to Save draft and press Enter. Expect one save event and a visible confirmation. PSDS-DOC-0012 supplies the Button guidance. PSDS-TEST-0080 covers focus trapping. The local activation test adds evidence about the save action. Desktop and mobile keyboard routes are in scope.

### Supplier evidence and draft report row

| Criterion | Assessment for review | Draft remarks | Outstanding action |
|---|---|---|---|
| WCAG 2.2, 2.1.1 Keyboard | Moderate confidence. Conformance level pending reviewer decision. | Headless desktop Chromium reached and activated Save draft with the keyboard. Each run recorded one save and displayed confirmation. Mobile keyboard and the remainder of the product were unevaluated. | QA to test the supported mobile configuration and assess other applicable functionality. Compliance reviewer to determine the criterion-level claim before issue. |

### Buyer acceptance and second sprint

| Observation | Build A | Build B |
|---|---|---|
| PSDS-TEST-0001, reminder choice | Declining recorded zero reminder events. Opting in recorded one. | The same positive and negative controls passed. |
| PSDS-TEST-0002, draft recovery | The return link reached simulated sign-in, then an unsubmitted draft showing SYN-42 and the next step. | The changed link reached “Start a new application”. The buyer could neither review the saved reference nor identify the next step through this route. |
| Buyer disposition | Desktop fixture journey met the tested conditions. Mobile remains open. | Hold local acceptance. Engineering owns the return-link correction. QA must repeat recovery on the fixed build. Procurement retains the supplier’s successful save observation with its original scope. |

The runs used an immediate in-memory reminder event and a simulated sign-in. They exercised keyboard interaction and route behaviour. Identity assurance, actual email delivery, assistive technology and production storage require separate evidence. The acceptance record is an agent-prepared assessment for buyer review. Independent charity and compliance review remain outstanding.

### Reproduce the pack

From the repository root, use Python 3 with Playwright installed and a Chromium executable on PATH. Run `python pilots/save-draft/run.py` and compare its output with the captured observations. The runner starts its own loopback service and tests both builds, each with a declined reminder and an opted-in control. The deliberate recovery failure in B is the expected regression.

Run `python pilots/save-draft/replay.py` to import the captured observations for A, B and B again. The [sprint history](../../pilots/save-draft/sprint-history.json) shows one ticket, two build snapshots and a new recovery action on the existing ticket. The script checks that repeating B leaves A's record intact. A live tracker and formal approval workflow were outside the fixture.

For a future evidence schema, keep the stable ticket key separate from the build-specific observation, identify the supplier or buyer scope, record each coverage gap and retain the decision owner and approval state. These distinctions let a buyer reopen recovery while preserving valid supplier evidence for saving.
