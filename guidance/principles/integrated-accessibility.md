# Integrated accessibility

Document ID: `PSDS-DOC-0004`

Build accessibility checks into decisions about design, content and implementation. Finding a barrier while the team can still change the design or component reduces avoidable rework. Everyone contributes to accessibility, and each check and fix needs a named owner.

Use this guide with the repository’s principles, component checks and journey patterns. The design principles explain the outcomes to work towards. The pattern and component guides give checks for a particular journey or part of the interface. This guide helps a team decide who runs those checks, where they run them and what evidence to keep. [Design principles](design-principles.md#embrace-accessibility) · [Using a design system](using-a-design-system.md)

A public-service example is the early GOV.UK team’s approach. Léonie Watson described accessibility as a shared delivery responsibility, alongside following accessibility guidance and testing with older and disabled people. [GOV.UK accessibility: beyond box-ticking](https://gds.blog.gov.uk/2013/02/11/beyond-box-ticking/)

## Areas of responsibility

The roles below are examples. One person may cover several areas in a small team. Agree who owns each check at the level of the actual feature. The service owner or delegated release owner is accountable for decisions about unresolved barriers and evidence gaps.

### Implementation checks

**Typical leads:** Software developers and QA engineers. Check the markup, styling, scripts and integration that deliver the feature.

- Inspect names, roles, states and relationships in the rendered interface. Verify that labels, instructions, errors and status updates are available to the people who need them.
- Confirm keyboard operation and focus behaviour for the implemented controls. Test relevant supported browser, device and assistive technology combinations.
- Run automated checks in existing component and journey tests, including meaningful interaction states. Manually verify findings that need context.
- Check the agreed behaviour when an enhancement or dependency fails. Use the service’s support commitments to decide which restricted environments to include.

### Usability checks

**Typical leads:** Interaction designers and user researchers, with developers and testers. Check whether people can complete a meaningful task through the assembled service.

- Try the task using relevant input and output modes, such as keyboard, touch, speech input, magnification or a screen reader. Check that focus and navigation give users a clear way to move forwards, back or out.
- Include mistakes, interruptions and recovery. Check that people can understand the issue, return to the right field or step and continue with valid work intact.
- Observe disabled users carrying out representative tasks. Record completion, errors, recovery, effort and time where useful. Agree success measures before testing and interpret results in light of the tasks and participants. [W3C guidance on involving users in evaluation](https://www.w3.org/WAI/test-evaluate/involving-users/)

### Interface checks

**Typical leads:** UI and interaction designers, with implementation support. Check that people can identify and understand controls, feedback and changes through the modes the service supports.

- Review focus visibility, reading order, contrast, reflow, text enlargement and the relevant display settings. Check that colour or position alone carries no essential instruction or status.
- Verify that controls have clear names, that any visible text label is included in the accessible name, and that feedback is understandable without sight, sound or motion where the task calls for an alternative. [WCAG 2.2 Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html)
- Check that people can manage timing and moving content where required. Assess flashing content against the applicable flash limits. [WCAG 2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) · [WCAG 2.2 Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)

### Content checks

**Typical leads:** Content designers, editors, information architects and publishers. Check authored content, media and the content management system’s published output.

- Check that the page title identifies the page, headings reflect its structure, links make sense when read separately and the page and its language changes are marked up where required.
- Review instructions, labels and errors for clarity and consistency. Check that words and images avoid stereotypes and work for the people using the service.
- Check essential meaning in each applicable format, including image alternatives, captions, transcripts and text descriptions. Review the actual authored content to determine whether the alternative conveys what the user needs.
- Check representative live layouts with realistic content lengths and supported languages. Review templates and publishing controls that could reintroduce barriers. Use readability tools as prompts for editorial review.

## Plan checks across delivery

Use [Strategies in accessibility testing](strategies-in-accessibility-testing.md) to choose task-based user profiles, test scenarios and priorities.

1. **Define the outcome and scope.** Describe the user task and what successful completion looks like. Agree the accessibility baseline, the service environments in scope, the states to test and the owner of each check. Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) to identify applicable web criteria where it is the adopted baseline.
2. **Check decisions early.** Review the prototype, content and semantics before implementation. Use component and pattern guidance to write observable checks. Record which checks need a working build or representative content.
3. **Verify the integrated journey.** Run applicable automated checks, manual checks and user research on a representative build. Include normal, error, recovery and completion states. A component test is evidence for that component in the conditions tested. Whole pages and complete processes need assessment when making a WCAG conformance claim. [WCAG 2.2 conformance requirements](https://www.w3.org/TR/WCAG22/#conformance-reqs)
4. **Resolve and retest.** Record the barrier and its effect, name a fix owner and retest the affected journey after the fix. Escalate unresolved barriers and coverage gaps to the release owner. Add a regression check where it can reliably detect a recurrence.

## Combine automated checks, manual evaluation and user research

Automate stable, repeatable checks on selected pages and states. Examples include checking for a missing page language or an unnamed input. Review warnings and uncertain results. Use manual evaluation for questions that depend on meaning, context or interaction, such as whether focus moves to a sensible location or an error explains how to recover. Use research with disabled people to understand how barriers affect real tasks. Record the three kinds of evidence so that each result can be interpreted in scope. [W3C guidance on evaluating web accessibility](https://www.w3.org/WAI/test-evaluate/)

Coverage figures depend on the pages, rules and measures used. In a 2017 public-sector experiment, all ten tools missed 42 of the 143 deliberately added barriers on a test page. Deque reported 57% coverage in its separate analysis of issue occurrences across its audit dataset. Use these as examples of different methods and results. Estimate automation coverage for your own service from the checks, states and journeys you actually exercise. [Public-sector tool comparison](https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/) · [Deque audit analysis](https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/)

## Worked example for a form error

**User outcome:** After submitting an incomplete application, the user can identify the affected field, understand what to change and complete the form with valid answers retained. Apply this example using the [Form component](../components/form.md) and the [Complete a complex form pattern](../patterns/complete-a-complex-form.md).

| Area | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0566"></a>`PSDS-TEST-0566` Implementation | Submit with one required field empty. Inspect the summary link, field and error association in the rendered interface. Activate the summary link using the keyboard. | <a id="psds-req-0536"></a>`PSDS-REQ-0536` The link takes the user to the affected field. The error message is available from the field and the other answers remain in place. |
| <a id="psds-test-0567"></a>`PSDS-TEST-0567` Usability | Ask a participant to correct the error and finish the task using their preferred way of interacting. Observe any assistance, loss of place or repeated entry. | <a id="psds-req-0537"></a>`PSDS-REQ-0537` The participant can find the relevant field, understand the error and continue. Record barriers and assistance observed. |
| <a id="psds-test-0568"></a>`PSDS-TEST-0568` Interface | Repeat with keyboard, at enlarged text sizes and with colour overrides where supported. Inspect the summary, the affected field and focus. | <a id="psds-req-0538"></a>`PSDS-REQ-0538` The summary and error are easy to locate, the affected field is identifiable without colour alone and focus is visible. |
| <a id="psds-test-0569"></a>`PSDS-TEST-0569` Content | Read the message in the summary and beside the field. Check its wording against the label and the information the service actually needs. | <a id="psds-req-0539"></a>`PSDS-REQ-0539` Both messages identify the same problem and provide a specific correction in plain language. |

For this form error, the content designer revises the message and the developer fixes the link, focus and error association. The tester repeats the whole correction and submission journey with the revised wording and interaction together. The service owner follows up any remaining barrier.

## Record evidence and hand off findings

For each check, record the guide and acceptance outcome, the build and test state, the browser, device, input method or assistive technology as applicable, the method used and the result. If the check maps to a standard, include the criterion. Record whether it passed, failed, was not run, was blocked or was inapplicable. Include the reason for a blocked or inapplicable check.

For a failure, record the expected and observed behaviour, reproduction steps and effect on the user’s task. Link the finding to its owner, fix and retest evidence. Keep test findings separate from representative user research observations and from any conformance or release conclusion. Use synthetic data in fixtures and omit personal identifiers from evidence intended for shared guidance or training.
