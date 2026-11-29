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
