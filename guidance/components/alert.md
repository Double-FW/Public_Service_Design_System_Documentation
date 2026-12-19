# Alert

Document ID: `PSDS-DOC-0008`

An alert keeps users informed of important and sometimes time-sensitive changes.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Standard alerts</h3>
<div class="ds-alert ds-alert--info">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Informative status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
<div class="ds-alert ds-alert--warning">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Warning status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
<div class="ds-alert ds-alert--success">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Success status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
<div class="ds-alert ds-alert--error" role="alert">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Error status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
<div class="ds-alert ds-alert--emergency" role="alert">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Emergency status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
<h3 class="site-preview-heading">Slim alert</h3>
<div class="ds-alert ds-alert--info ds-alert--slim">
  <div class="ds-alert__body">
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
<h3 class="site-preview-heading">Alert with no icon</h3>
<div class="ds-alert ds-alert--info ds-alert--no-icon">
  <div class="ds-alert__body">
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Standard alerts</h3>

<div class="ds-alert ds-alert--info">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Informative status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>

<div class="ds-alert ds-alert--warning">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Warning status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>

<div class="ds-alert ds-alert--success">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Success status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>

<div class="ds-alert ds-alert--error" role="alert">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Error status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>

<div class="ds-alert ds-alert--emergency" role="alert">
  <div class="ds-alert__body">
    <h4 class="ds-alert__heading">Emergency status</h4>
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>

<h3 class="site-preview-heading">Slim alert</h3>

<div class="ds-alert ds-alert--info ds-alert--slim">
  <div class="ds-alert__body">
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>

<h3 class="site-preview-heading">Alert with no icon</h3>

<div class="ds-alert ds-alert--info ds-alert--no-icon">
  <div class="ds-alert__body">
    <p class="ds-alert__text">
      Lorem ipsum dolor sit amet,
      <a class="ds-link" href="/example">consectetur adipiscing</a>
      elit, sed do eiusmod.
    </p>
  </div>
</div>
```

## Guidance

### When to use the alert component

- **System status messages.** An alert may be a notification that keeps people informed of the status of the system and may or may not require the user to respond. Such notifications may be errors, warnings, and general updates.
- **Validation messages.** An alert may be a validation message that informs a user they just took an action that needs to be corrected or a confirmation that a task was completed successfully.

### When to consider something else

- **Long forms.** On long forms, always include in-line validation in addition to any error messages that appear at the top of the form.
- **Destructive actions.** If an action will result in destroying a user’s work (for example, deleting an application) use a more intrusive pattern, such as a confirmation modal dialogue, to allow the user to confirm that this action is what they want.

### Usability guidance

- **Create short and clear alert titles.** The alert heading should include the alert type and can provide more about the alert, but shouldn’t include more than one line of text. Add any additional alert details in the body text of the alert.
- **Consider next steps.** When the user is required to do something in response to an alert, let them know what they need to do, and make that task as easy as possible. Think about how much context to provide with your message. For example, a system status message may require more contextual information than a validation message. Write the message in concise, human-readable language; avoid jargon and computer code.
- **Be polite.** Be polite in error messages — don’t blame the user.
- **Alerts are an opportunity.** Users will read a message that helps them resolve an error even if they generally won’t read documentation; include some educational material in your error message.
- **Don’t overdo it.** Too many notifications will either overwhelm or annoy the user and are likely to be ignored.
- **Allow a user to dismiss a notification whenever appropriate.**  You can follow our progress on GitHub.
- **Understand the user’s context.** Don’t include notifications that aren’t related to the user’s current goal.

### Accessibility guidance

Test the alert component in your own project.

The design system tested the alert component for accessibility. You should test your implementation, too.

[Use alert accessibility tests](#accessibility-tests)

- **Start the alert’s text with a word describing the alert type.** Specify the type of alert in the first word of its text. Depending on the type of alert component (informative, warning, etc.), that text may be set as heading or body copy. Users should be able to understand the purpose of the alert without relying solely on its colour or the shape of its icon. If leading with the alert type makes the alert itself unclear, consider including it in the body text.
- **Use the appropriate alert type.**
  - **Informative:** Non-critical information, such as status. For informative alert types, consider using “Announcement” or a more precise term as the first word.
  - **Warning:** Potentially critical information that might impact the experience or require action.
  - **Success:** Information that indicates an action was successful.
  - **Error:** Information that indicates an action failed.
  - **Emergency:** Critical, high-priority information that will impact the experience and might require immediate action.
- **Don’t visually hide alert messages and then make them visible when they are needed.** Users of older assistive technologies may still be able to perceive the alert messages even if they are not currently applicable.
- **Use the proper ARIA role.** The ARIA `role` attribute can notify assistive technologies of time-sensitive and important messages. To elevate the importance of the alert, choose the appropriate `role` from the [ARIA roles table](#alert-aria-roles) and add it to the `.ds-alert` element.

#### Alert ARIA roles

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th scope="col">Attribute</th>
<th scope="col">Use Case</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td data-title="Attribute"><code>role="alert"</code></td>
<td data-title="Use Case">Important messages that demand the user's immediate attention.<br />
Example: Error or emergency alert</td>
</tr>
<tr class="even">
<td data-title="Attribute"><code>role="status"</code></td>
<td data-title="Use Case">Messages that provide advisory information but do not have the same urgency as alerts.<br />
Example: Success alert</td>
</tr>
<tr class="odd">
<td data-title="Attribute"><code>role="region"</code></td>
<td data-title="Use Case">Messages that provide information the user would want to be able to easily find, but are not important enough to interrupt user workflow.<br />
Example: Informative or warning alert<br />
<a id="psds-req-0003"></a>`PSDS-REQ-0003` Note: you must add an appropriate <code>aria-label</code> or <code>aria-labelledby</code> attribute when using this role.</td>
</tr>
</tbody>
</table>

Reference: [WAI-ARIA](https://www.w3.org/TR/wai-aria-1.1/#alert)

### Using the alert component

#### Alert settings

| Variable                            | Description                                                                                             |
|-------------------------------------|---------------------------------------------------------------------------------------------------------|
| ` $theme-alert-bar-width `          | Width of the colored bar to the left of the alert.                                                      |
| ` $theme-alert-font-family `        | Font family of the alert.                                                                               |
| ` $theme-alert-icon-size `          | Size of the alert icon.                                                                                 |
| ` $theme-alert-padding-x `          | Padding on the left and right of the alert.                                                             |
| ` $theme-alert-padding-y `          | Padding on the top and bottom of the alert.                                                             |
| ` $theme-alert-text-color `         | Text colour on light backgrounds. `Default` uses text colour set in `$theme-text-color`.                |
| ` $theme-alert-link-color `         | Link colour on light backgrounds. `Default` uses text colour set in `$theme-text-color`.                |
| ` $theme-alert-text-reverse-color ` | Text colour on dark backgrounds. `Default` uses reverse text colour set in `$theme-text-reverse-color`. |
| ` $theme-alert-link-reverse-color ` | Link colour on dark backgrounds. `Default` uses reverse link colour set in `$theme-link-reverse-color`. |

#### Alert variants

| Variant                | Description                             |
|------------------------|-----------------------------------------|
| `.ds-alert--emergency` | Display an emergency status alert.      |
| `.ds-alert--error`     | Display an error status alert.          |
| `.ds-alert--info`      | Display an informational status alert.  |
| `.ds-alert--no-icon`   | Display an alert without an icon.       |
| `.ds-alert--slim`      | Display a slimmer version of the alert. |
| `.ds-alert--success`   | Display an success status alert.        |
| `.ds-alert--warning`   | Display an warning status alert.        |

## Package

- **Package usage:** `@forward "ds-alert";`
- **Dependencies:** `service-design-system-fonts`, `ds-icon`

## Design and governance extensions

- Specify equivalent cues, actions and state across modalities. Use structural semantics and test the supported input and output paths. [Design Thinking: multimodal design (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

## Component semantics contract

Version 1.0 for web services. **Task:** Understand a change to an application. Source: PSDS-DOC-0008 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a status message for routine feedback. Reserve an alert for an urgent change. Include the consequence in text.

| Trigger | Expected experience | Verification |
|---|---|---|
| Trigger a status update | Show and announce the new information once while focus stays on the task. | Exercise this scenario in the host service and compare the observed result. |
| Review the message later | The person can find the consequence and any recovery action in reading order. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0033](#psds-test-0033) — Screen reader announces role values.
- [PSDS-TEST-0034](#psds-test-0034) — Status alerts are announced by screen readers.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0026"></a>`PSDS-TEST-0026` <a id="psds-req-0056"></a>`PSDS-REQ-0056` **Colour alone is not used to convey meaning.** When viewing an alert, you never have to rely on colour alone to determine part of its meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0027"></a>`PSDS-TEST-0027` <a id="psds-req-0057"></a>`PSDS-REQ-0057` **Alert content meets colour contrast requirements.** When you use ANDI colour contrast analyzer on the alert, the contrast between the text and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0028"></a>`PSDS-TEST-0028` <a id="psds-req-0058"></a>`PSDS-REQ-0058` **All headings are clear and descriptive.** When you view the alert, the heading is clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0029"></a>`PSDS-TEST-0029` <a id="psds-req-0059"></a>`PSDS-REQ-0059` **Each alert and alert icon has a consistent meaning across pages.** When you use a screen reader or view the page, the alert icon and layout mean the same thing across all pages where an alert is used. No other alert or element uses the same icon or layout. For example, when you see a “warning” alert, the exclamation point icon and yellow design, supporting ARIA labels, headings and alt text are solely used to show a warning on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the alert component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0030"></a>`PSDS-TEST-0030` <a id="psds-req-0060"></a>`PSDS-REQ-0060` **Alert remains visible and functional when screen is magnified.** When you zoom to 400%, you can still read content in the alert and surrounding area easily.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the alert component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0031"></a>`PSDS-TEST-0031` <a id="psds-req-0061"></a>`PSDS-REQ-0061` **Screen reader announces the alert in logical order.** When you use a screen reader and navigate to the alert, the content in the alert follows the visual location on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0032"></a>`PSDS-TEST-0032` <a id="psds-req-0062"></a>`PSDS-REQ-0062` **Screen reader announces alert region.** When using a screen reader to access an alert, you hear the role of the region or landmark announced.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.6 Identify purpose](https://www.w3.org/TR/WCAG21/#identify-purpose)

- <a id="psds-test-0033"></a>`PSDS-TEST-0033` <a id="psds-req-0063"></a>`PSDS-REQ-0063` **Screen reader announces role values.** When you use a screen reader to access an alert, you hear the appropriate role announced. For example, time-sensitive alerts with `role="alert"` will announce “alert”.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0034"></a>`PSDS-TEST-0034` <a id="psds-req-0064"></a>`PSDS-REQ-0064` **Status alerts are announced by screen readers.** When triggered, assertive alert (i.e., warning status) content and status message is announced to screen reader users.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.3 Status Messages](https://www.w3.org/TR/WCAG21/#status-messages)
