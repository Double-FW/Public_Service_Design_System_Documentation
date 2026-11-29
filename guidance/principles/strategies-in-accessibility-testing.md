# Strategies in accessibility testing

Document ID: `PSDS-DOC-0005`

Start with the task people need to complete and the barriers the service could put in their way. Use this guide to choose scenarios, test environments and evidence. Use [Integrated accessibility](integrated-accessibility.md) to assign the checks to delivery roles and record the results. Use [Testing techniques](testing-techniques.md) for sampling, manual checks and assistive technology combinations.

## Start with the service and its users

The delivery team is responsible for making the interface usable. Describe a failure in terms the team can act on. For example, write “The application gives only a colour cue when a field is invalid.” That identifies a design decision and gives the team something to change and retest.

The social model of disability directs attention to barriers in the environment, including barriers created by a service and its interface. Use that perspective to ask what the team can change and how to verify the improvement. [Scope’s social model of disability](https://www.scope.org.uk/social-model-of-disability)

### Create task-based user profiles

Describe the user’s goal, stage of the journey, ways of perceiving information and operating the service, and relevant environmental or device constraints. Draw these descriptions from user research, support evidence and the service’s context. Mark assumptions as such. A diagnosis alone tells you little about how someone will navigate, read or recover from an error. For testing, collect the access needs and context required for the question you are trying to answer.

For example, someone may use a screen reader with Braille output, need clear error messages and use a phone on an intermittent connection. Test those needs together on an application journey. Other useful combinations include magnification with speech input, or text enlargement with forced colours. Choose combinations that reflect your audience and the task. A profile is a planning aid. Include disabled people in research and report who, what and which conditions the study covered. [How people with disabilities use the web](https://www.w3.org/WAI/people-use-web/) · [Involving users in accessibility evaluation](https://www.w3.org/WAI/test-evaluate/involving-users/)

## Use access needs to design checks

Use the four groups below as prompts. Each person may draw on several of them during the same task. Map the resulting checks to the applicable success criteria and the service’s chosen baseline. Use the examples to plan coverage.

| Access need | Perceivable | Operable | Understandable | Robust |
|---|---|---|---|---|
| **Access to text** | Verify that essential information is available as text or an equivalent appropriate to the media. | Reach the alternative and use any controls associated with it. | Check the alternative gives the information or function needed for this task. | Verify that the content and relationships are exposed to the supported screen reader or Braille setup. |
| **Flexible presentation and interaction** | Apply zoom, text spacing or forced colours and check that information remains available. | Use keyboard, touch or an alternative input without precision pointing where applicable. Check the timing controls the task requires. | Check that errors and status still make sense without colour, position or motion cues. | Check that user settings work across the supported environments and through changes of state. |
| **Assistive technology compatibility** | Check that names, states and messages are available through the relevant output. | Complete the task with the relevant screen reader, speech input, switch access or other input route. | Check that instructions, controls and outcomes can be understood in the order encountered. | Verify the behaviour with relevant supported browser, device and assistive technology combinations. |
| **Clarity and predictability** | Read headings, instructions and labels in context and through the navigation available to the user. | Find the next action, go back and recover from a mistake. | Check that wording explains what to do, what happened and how to continue. | Verify semantic headings, labels, language and status so reading tools can present the content coherently. |

Image alternatives depend on purpose. Check that informative images convey their meaning, functional images identify their action, and decorative images can be skipped by assistive technology. On a slow connection or with images unavailable, verify that essential service information and actions still work as intended. [W3C alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/)

## Turn the profile into a test scenario

1. **Pick a task and an observable outcome.** For example, a user can correct an error, submit an application and find the confirmation. Use the component checks for individual controls and the journey guidance for the full flow. [Form](../components/form.md) · [Complete a complex form](../patterns/complete-a-complex-form.md)
2. **Choose conditions and states.** Include the relevant access needs, supported environments and changes in state, such as invalid input, interrupted loading, save and return, or session expiry. For a time limit, check the applicable requirements and any relevant exception. [WCAG 2.2 Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html)
3. **Match the method to the question.** Use automated checks for repeatable signals, manual checks for behaviour and context, and research with disabled people for how the task works in practice. Use readability scores as editorial prompts and review actual comprehension through tasks. Record limitations in the evidence, including what a small qualitative study can tell you about the people and tasks observed.
4. **Test the combination.** For a user who reads through a screen reader and Braille output on an intermittent connection, submit an incomplete form, correct the error and retry after an interrupted response where the service supports recovery. Check that the error identifies the field and correction, valid answers are retained, and the user can tell whether the submission succeeded. Record the conditions, observed result and barriers. [Integrated accessibility](integrated-accessibility.md#record-evidence-and-hand-off-findings)

### Plan a shared-device reminder test

A person using a shared phone wants to save an application and return without receiving a reminder. Treat an unwanted message as a priority because it could disclose contact with the service. Use a fictional application and a test delivery channel. The person must be able to decline, return and recognise the next step, and the service must honour their choice. Record any channel or assisted route outside the sample. [Check a declined reminder](testing-techniques.md#check-a-declined-reminder)

## Prioritise barriers and coverage

Start with essential journeys and their failure and recovery states. Include valuable routes that are seldom used, such as a time-sensitive appeal or a way to recover an account. Prioritise the effect on the task, the consequences, who encounters the barrier and whether a usable alternative exists. When time is limited, record untested scenarios and the implication for the release. Automated results can help find regressions. Triage them using the effect on people alongside findings from manual testing and research.

When preferences differ, test the available choices and user overrides instead of making one presentation mandatory. For example, test the default theme’s contrast and check that user-selected colours preserve instructions, focus and control boundaries. Choose a stable native interaction where it meets the need, and retest any change made for one assistive technology against other relevant supported combinations.

Bring the product or service owner, developer and tester together to agree priorities, with design, content and accessibility expertise as needed. For an unresolved barrier, record the affected task, the known impact, an accessible alternative where available, the fix owner, and when it will be reviewed and retested. Escalate essential routes that remain blocked to the release owner. Keep any release decision and any conformance conclusion distinct. WCAG conformance applies to full pages and complete processes at the stated level. [WCAG 2.2 conformance requirements](https://www.w3.org/TR/WCAG22/#conformance-reqs) · [WCAG evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/)
