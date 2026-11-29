# Testing techniques

Document ID: `PSDS-DOC-0006`

Use this guide to run accessibility checks on a public-service website, inspect the results and record what you observed. Use [Strategies in accessibility testing](strategies-in-accessibility-testing.md) to choose tasks and test conditions, and [Integrated accessibility](integrated-accessibility.md) to assign checks and manage findings.

## Set the baseline and sample

Record the standard and level that apply to the service. This repository uses WCAG 2.2 as the technical reference for web checks. Where the agreed target is WCAG 2.2 AA, assess all applicable Level A and AA criteria. Component checks, automated results and brief manual checks provide evidence for the parts they cover. For a conformance evaluation, follow a documented methodology and include full pages and complete processes. [WCAG 2.2 conformance requirements](https://www.w3.org/TR/WCAG22/#conformance-reqs) · [WCAG Evaluation Methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/)

Choose a structured sample before starting:

- Include common templates and frequently used pages, such as the home page, section pages and search results.
- Include essential tasks from start to finish, such as sign-in, applying, submitting evidence and receiving confirmation. Check the errors, empty results and recovery routes. Include infrequent but important routes, such as an appeal or an account recovery.
- Include representative forms, navigation, overlays, tables, media, translated content and documents that people need to use. Include privacy, consent or other notices where they affect use of the service.
- Use additional randomly selected pages or views to test the coverage of your structured sample. Extend the sample if the random selection reveals a content type, state or barrier the structured sample did not cover.

Record what was sampled, what was left out and why. On a representative build, exercise relevant states that an initial page load cannot show, such as validation errors, expanded menus and confirmation messages. Use synthetic data and approved test accounts.

## Check markup as an early diagnostic

Use the [Nu HTML Checker](https://validator.w3.org/nu/) to find markup errors in representative pages or local fixtures. Prioritise defects that change structure or behaviour, such as invalid nesting or broken references between labels and fields. Inspect the rendered DOM after scripts run, including any state that adds or replaces controls. A browser’s accessibility inspector can show the names, roles and states exposed by that browser. Inspecting a tree and using assistive technology answer different questions. [Firefox Accessibility Inspector](https://firefox-source-docs.mozilla.org/devtools-user/accessibility_inspector/) · [Chrome DevTools accessibility features](https://developer.chrome.com/docs/devtools/accessibility/reference)

HTML validation is a diagnostic step. WCAG 2.2 removed the obsolete Parsing criterion. Evaluate the actual accessibility outcome and map any failure to the applicable criterion, such as a control whose name or state is unavailable. Review the headings a user can actually navigate and how they describe the page. Use an approved local checker or a sanitised fixture for material that cannot be shared with an external tool. [What’s new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)

## Run basic manual checks

Run the checks on the sampled pages and task states. Use the detailed checks in the relevant component and pattern guides for specialised behaviours.

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0570"></a>`PSDS-TEST-0570` **Keyboard** | Set aside the mouse. Use Tab and Shift+Tab to move through controls, and use the activation and navigation keys appropriate to each control. Open and close overlays and trigger an error. | <a id="psds-req-0540"></a>`PSDS-REQ-0540` Users can reach and operate every control needed for the task. Focus is visible, follows a meaningful order and has a predictable destination when the interface changes. Users can leave interactive regions by keyboard. |
| <a id="psds-test-0571"></a>`PSDS-TEST-0571` **Touch and pointer** | On a supported touchscreen, complete the task with single taps where a gesture or drag alternative is required. Check small or adjacent targets. | <a id="psds-req-0541"></a>`PSDS-REQ-0541` Users can operate the necessary controls and complete the task using the available alternatives. Targets and any applicable spacing meet the agreed baseline. [Pointer Gestures](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html) · [Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) |
| <a id="psds-test-0572"></a>`PSDS-TEST-0572` **Contrast and visual alternatives** | Measure relevant text, control boundaries and focus states against their actual backgrounds. Try forced colours where supported and inspect information that uses colour or graphics. | <a id="psds-req-0542"></a>`PSDS-REQ-0542` Applicable contrast requirements are met. Users can identify controls, focus, errors and status without relying on colour alone. |
| <a id="psds-test-0573"></a>`PSDS-TEST-0573` **Resize, reflow and text spacing** | Enlarge text to 200%, check reflow at 320 CSS pixels wide for horizontally written content, and separately apply the applicable text-spacing overrides. Navigate and submit with these settings. | <a id="psds-req-0543"></a>`PSDS-REQ-0543` Content and controls remain available. Ordinary text and controls reflow without horizontal page scrolling. Any content that needs a two-dimensional layout is checked within the applicable exception. [Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) · [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) |
| <a id="psds-test-0574"></a>`PSDS-TEST-0574` **Structure and content** | Read the page title, headings, field labels, link names and error messages. Inspect headings and links both in context and in an assistive technology’s navigation list. Confirm that image alternatives match the image’s purpose. | <a id="psds-req-0544"></a>`PSDS-REQ-0544` The page and next action are identifiable. Labels and errors make sense, and image alternatives convey the relevant meaning or function. Decorative images can be skipped. [W3C alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) |
| <a id="psds-test-0575"></a>`PSDS-TEST-0575` **Media** | Check the player controls and verify the alternatives that apply to the media type and target level. Play the media while checking synchronisation and completeness. | <a id="psds-req-0545"></a>`PSDS-REQ-0545` Users can operate the player and obtain the relevant information through appropriate captions, transcripts or audio description. [Planning accessible audio and video](https://www.w3.org/WAI/media/av/planning/) |
| <a id="psds-test-0576"></a>`PSDS-TEST-0576` **Restricted conditions** | Simulate a slow connection, missing images or failure of an enhancement where relevant. Temporarily disabling CSS or JavaScript can help isolate a dependency. | <a id="psds-req-0546"></a>`PSDS-REQ-0546` Essential information and the agreed recovery or fallback route remain available where the service promises them. Record dependencies and failures that affect the task. |

### Check a declined reminder

#### PSDS-TEST-0001 Verify reminder delivery

Verifies `PSDS-REQ-0001`.

Save a fictional draft, decline the optional reminder and leave the service. Advance the test to the end of the reminder delivery window. Check the test delivery log for that draft. Confirm that no reminder was sent.

Use a separate fictional draft that opts in to confirm the delivery path ran. If the positive check fails or the log is unavailable, record reminder delivery as unverified. Record the delivery outcome.

#### PSDS-TEST-0002 Verify draft recovery

Verifies `PSDS-REQ-0002`.

Save a fictional draft, decline the reminder and leave. Return using the instructions given when saving. Check that the saved answers are present, the draft is clearly marked as unsubmitted and the next step is identifiable. [Record evidence and hand off findings](integrated-accessibility.md#record-evidence-and-hand-off-findings)

## Use automation for repeatable checks

Use a browser extension for a quick scan or a rules engine such as [axe-core](https://github.com/dequelabs/axe-core) in a supported browser test to detect regressions. Run checks after the states they need to inspect are visible. Use linting for code-level patterns and an inspector to diagnose specific results.

Record which rule set, pages and states were exercised. Triage warnings and ambiguous results by checking the interface and the rule’s applicability. A passing scan reports the result of the rules that ran. Evaluate context-dependent issues manually, and combine conformance evidence with findings from research with disabled users. [W3C guidance on evaluating web accessibility](https://www.w3.org/WAI/test-evaluate/)

## Test with screen readers and other assistive technology

Choose combinations based on supported platforms, evidence about the service’s audience and the risks of the task. Record the operating system, browser and assistive technology versions, along with relevant settings or output modes. Survey responses can help identify combinations to investigate. [WebAIM Screen Reader User Survey #11](https://webaim.org/projects/screenreadersurvey11/)

The table gives example starting combinations. Adjust it to the service’s scope and record any untested combinations.

| What to check | Example combinations | Test focus |
|---|---|---|
| Windows screen reader | JAWS with Chrome or Edge. NVDA with Chrome or Firefox. | Headings, forms, dynamic states, error recovery and confirmation. |
| Apple screen reader | VoiceOver with Safari on macOS and separately on iOS. | Reading and keyboard navigation on macOS. Swipe navigation and activation on iOS. |
| Android screen reader | TalkBack with Chrome on a supported Android device. | Reading order, touch exploration and operation of controls. |
| Magnification and display preferences | Browser zoom, operating-system magnification or ZoomText in a supported Windows browser. Include forced colours where supported. | Reflow, focus tracking, visible labels and navigation at enlarged sizes. |
| Other input and output | Speech input, switch access or a refreshable Braille display with a supported screen reader, as relevant to the user profiles. | Control names and activation, efficient navigation and access to messages through the chosen output. |

Learn and practise the navigation commands for each configuration. On desktop, use the reader’s reading or browse mode where appropriate to inspect headings, landmarks and content. Use its interaction mode for form fields and custom controls as required. On mobile, use the reader’s touch exploration and swipe navigation. Check the task outcome, including focus movement and whether notifications and errors can be found again. Keep an independent keyboard-only check because assistive technology can intercept keys or offer alternative navigation.

A trained tester can reproduce problems and check a supported configuration. Include people who use assistive technology in their daily lives to learn how the task works in practice. Screen-reader output can include speech and refreshable Braille. Where Braille use is in scope, verify that output directly. [How people with disabilities use the web](https://www.w3.org/WAI/people-use-web/) · [Involving users in accessibility evaluation](https://www.w3.org/WAI/test-evaluate/involving-users/)

## Record and retest

Capture the build, page or step, state, environment, method, expected outcome and observed result. Include the applicable criterion or requirement, and record blocked, untested or inapplicable checks with the reason. Give verified failures an owner and repeat the affected checks after the fix, including the complete task where needed. [Integrated accessibility evidence guidance](integrated-accessibility.md#record-evidence-and-hand-off-findings)
